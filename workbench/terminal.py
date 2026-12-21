"""A read-only, line-oriented terminal dashboard for workspace reports."""
import sys


def _text(value):
    """Keep report data from injecting terminal controls or extra lines."""
    return ''.join(c if c.isprintable() else ' ' for c in str(value))


def _status(value):
    return 'pass' if value == 'pass' else 'attention'


def _entries(report):
    entries = []
    for item in report.get('projects', []):
        status = ('pass' if item['checkout'] == 'checkout' and
                  item['tool_status'] == 'pass' else 'attention')
        lines = [f"Checkout: {_text(item['checkout'])}",
                 f"Tools: {_text(item['tool_status'])}"]
        for tool in item.get('tools', []):
            minimum = f" (minimum {_text(tool['minimum'])})" if tool.get('minimum') else ''
            lines.append(f"  {_text(tool['tool'])}: {_text(tool['status'])}{minimum}")
        lines.append(f"Next check (run manually from this checkout): {_text(item['next_check'])}")
        entries.append(('Project', _text(item['project']), status, lines))
    for item in report.get('ci', []):
        entries.append(('CI', f"{_text(item['project'])} / {_text(item['workflow'])}",
                        _status(item['status']),
                        [f"Status: {_text(item['status'])}", f"Observed main SHA: {_text(item['main_sha'])}"]))
    for item in report.get('extensions', []):
        entries.append(('Extension', _text(item['name']), _status(item['status']),
                        [f"Status: {_text(item['status'])}", _text(item['message'])]))
    return entries


def _static(report):
    lines = [f"Workspace: {_text(report['status'])}"]
    if 'ci' not in report:
        lines.append('CI: not included in this report')
    for kind, name, status, details in _entries(report):
        lines.append(f"\n{kind} | {name} | {status}")
        lines.extend(f"  {line}" for line in details)
    return '\n'.join(lines)


def run(load, history):
    """Display reports without executing commands; return a process exit code.

    Input is line-oriented for portability: type a key and press Enter.  When
    either stream is not a terminal, print one plain-text report and return.
    """
    report = load()
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print(_static(report))
        return int(report['status'] != 'pass')

    source = None
    view = 'dashboard'
    filter_name = 'all'
    selected = 0
    records = []
    while True:
        entries = _entries(report)
        visible = [entry for entry in entries if filter_name == 'all' or entry[2] == filter_name]
        choices = records if view == 'history' else visible
        selected = min(selected, max(len(choices) - 1, 0))
        title = 'Current workspace' if source is None else f"Historical snapshot #{_text(source)}"
        lines = ['\x1b[2J\x1b[H', '  WORKSPACE  /  READ-ONLY DASHBOARD',
                 f"  {title}  |  Overall: {_text(report['status'])}", '  ' + '─' * 60]
        if view == 'history':
            lines.append('  HISTORY  •  newest first')
            if not records:
                lines.append('  No saved snapshots.')
            for index, (ident, date, status) in enumerate(records):
                marker = '›' if index == selected else ' '
                lines.append(f"  {marker} #{_text(ident)}  {_text(date)}  [{_text(status)}]")
            lines.append('\n  j/k: move  Enter: open snapshot  b: back  r: refresh current  q: quit')
        elif view == 'detail':
            if visible:
                kind, name, status, details = visible[selected]
                lines.append(f"  {kind.upper()}  /  {name}  [{status}]")
                lines.extend(f"    {line}" for line in details)
            lines.append('\n  b: back  r: refresh current  h: history  q: quit')
        else:
            lines.append(f"  ITEMS  •  filter: {filter_name}  •  {len(visible)} shown")
            if 'ci' not in report:
                lines.append('  CI not included in this report')
            if not visible:
                lines.append('  No items match this filter.')
            for index, (kind, name, status, _) in enumerate(visible):
                marker = '›' if index == selected else ' '
                lines.append(f"  {marker} [{status.upper():9}] {kind:9} {name}")
            lines.append('\n  j/k: move  Enter/d: details  a: all  p: pass  x: attention')
            lines.append('  h: history  r: refresh current  b: back  q: quit')
        lines.append('\n  Type a key, then press Enter: ')
        sys.stdout.write('\n'.join(lines))
        sys.stdout.flush()
        command = sys.stdin.readline()
        if not command:
            return 0
        command = command.strip().lower()
        if command == 'q':
            return 0
        if command == 'r':
            report = load()
            source, view, selected = None, 'dashboard', 0
        elif command == 'h':
            records = list(history())
            view, selected = 'history', 0
        elif command == 'b':
            if view == 'detail':
                view = 'dashboard'
            elif view == 'history':
                view, selected = 'dashboard', 0
            elif source is not None:
                records = list(history())
                view, selected = 'history', 0
        elif view == 'history':
            if command in ('', 'd') and records:
                source = records[selected][0]
                report = load(source)
                view, selected = 'dashboard', 0
            elif command == 'j' and selected + 1 < len(records):
                selected += 1
            elif command == 'k' and selected:
                selected -= 1
        elif view == 'dashboard':
            if command in ('', 'd') and visible:
                view = 'detail'
            elif command == 'j' and selected + 1 < len(visible):
                selected += 1
            elif command == 'k' and selected:
                selected -= 1
            elif command in ('a', 'p', 'x'):
                filter_name = {'a': 'all', 'p': 'pass', 'x': 'attention'}[command]
                selected = 0
