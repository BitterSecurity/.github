"""Inspect developer workspaces without running projects or installing tools."""
import argparse
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

from . import __version__, benchmark, distribution, doctor, extensions, workspace
from .journal import Journal


def _view(args):
    journal = Journal(args.state, args.workspace)

    def load(identifier=None):
        if identifier is not None:
            return journal.replay(identifier)
        if not args.workspace.is_dir():
            raise ValueError('workspace must be an existing directory')
        report = workspace.dashboard(args.workspace, args.live_ci)
        checks = extensions.Registry(args.state / 'extensions').evaluate(report)
        if checks:
            report['extensions'] = checks
            if any(c['status'] != 'pass' for c in checks):
                report['status'] = 'attention'
        if args.record:
            print(f'Observation #{journal.record(report)}', file=sys.stderr)
        return report

    if args.command == 'history':
        rows = journal.history()
        if args.json:
            print(json.dumps([{'id': i, 'observed_at': date, 'status': state} for i, date, state in rows]))
        else:
            print('\n'.join(f'#{i}  {date}  {state}' for i, date, state in rows) or 'No saved observations.')
        return 0
    if args.command == 'desktop':
        try:
            from . import desktop
        except ImportError as error:
            raise ValueError('desktop requires Tk for this Python installation') from error
        try:
            return desktop.run(load, journal.history)
        except desktop.tk.TclError as error:
            raise ValueError(f'cannot open Tk desktop: {error}') from error
    if args.command == 'terminal':
        from . import terminal
        return terminal.run(load, journal.history)
    report = load(args.identifier if args.command == 'replay' else None)
    if args.json:
        print(json.dumps(report, indent=2))
    elif args.command == 'projects':
        for row in report['projects']:
            print(f"{row['project']:18} {row['checkout']:15} tools: {row['tool_status']}")
    elif args.command == 'status':
        print(f"Workspace: {report['status']}")
        for row in report.get('ci', []):
            print(f"{row['project']} / {row['workflow']}: {row['status']}")
    else:
        if args.command == 'replay':
            print(f'Saved observation #{args.identifier} · no live probes')
        print(workspace.render(report))
    return int(report['status'] != 'pass')


def _extensions(args):
    registry = extensions.Registry(args.state / 'extensions')
    match args.operation:
        case 'list':
            result = registry.list()
        case 'example':
            result = json.loads(Path(extensions.__file__).with_name('example.json').read_text(encoding='utf-8'))
        case 'certify':
            result = extensions.certify(args.path)
        case 'install':
            result = registry.install(args.path)
        case 'remove':
            result = registry.remove(args.name)
        case _:
            raise ValueError('unknown extension operation')
    print(json.dumps(result, indent=2))
    return 0


def _documents(args):
    if args.command == 'docs':
        print('Workbench: https://github.com/BitterSecurity/.github#bittersecurity-workbench')
        print('Project documentation: https://github.com/BitterSecurity/docs')
        return 0
    # Read only Cybertron summaries. Do not execute producers or display arbitrary details.
    with args.path.open('rb') as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise ValueError('quality report exceeds 64 KiB')
    report = json.loads(raw)
    ids = ['release', 'sdk', 'docs', 'install', 'benchmark']
    if not isinstance(report, dict) or type(report.get('schema_version')) is not int or report['schema_version'] != 1:
        raise ValueError('unsupported quality schema')
    checks = report.get('checks')
    if not isinstance(checks, list) or len(checks) != len(ids):
        raise ValueError('invalid quality report')
    states = []
    for name, check in zip(ids, checks):
        if (not isinstance(check, dict) or check.get('id') != name or
                check.get('status') not in ('pass', 'warn', 'fail', 'untested', 'missing') or
                not isinstance(check.get('detail'), str) or not check['detail']):
            raise ValueError('invalid quality check')
        states.append(check['status'])
    outcome = 'fail' if 'fail' in states else 'pass' if all(s == 'pass' for s in states) else 'incomplete'
    if report.get('status') != outcome:
        raise ValueError('inconsistent quality report')
    print(f'Quality: {outcome} (reported results, not release approval)')
    for name, state in zip(ids, states):
        print(f'{name:12} {state}')
    return int(outcome != 'pass')


def _snapshot(args):
    command = ['portage', 'history', args.command, '--store', str(args.store.absolute()), '--']
    if args.command == 'restore':
        command.append(args.identifier)
    command.append(str(args.path.absolute()))
    return subprocess.run(command, check=False).returncode


def _verify(args):
    distribution._verify(args.wheel.resolve(), args.revision)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog='bitter', description=__doc__)
    parser.add_argument('--version', action='version', version=f'bitter {__version__}')
    parser.add_argument('--state', type=Path, default=Path.home() / '.bitter-workbench',
                        help='trusted private directory for reports and extensions')
    commands = parser.add_subparsers(required=True, dest='command')
    doctor.configure(commands.add_parser('doctor', help='check tools for one project or all'))
    for name, help_text in [('workspace', 'full workspace health and suggested checks'),
                            ('projects', 'list checkouts and their tool health'),
                            ('status', 'compact workspace and optional CI summary'),
                            ('terminal', 'interactive terminal dashboard'), ('desktop', 'native Tk dashboard'),
                            ('history', 'list the latest 200 saved workspace reports'),
                            ('replay', 'view a saved report without probing again')]:
        command = commands.add_parser(name, help=help_text)
        if name == 'replay':
            command.add_argument('identifier', type=int)
        command.add_argument('workspace', type=Path, nargs='?', default=Path.cwd())
        if name not in ('history', 'replay'):
            command.add_argument('--record', action='store_true', help='save each live report locally')
            command.add_argument('--live-ci', action='store_true', help='query GitHub via gh')
        if name not in ('desktop', 'terminal'):
            command.add_argument('--json', action='store_true')
        command.set_defaults(handler=_view)
    for name in ('backup', 'restore'):
        command = commands.add_parser(name, help=f'{name} an explicit file using installed portage history')
        command.add_argument('--store', type=Path, required=True)
        if name == 'restore':
            command.add_argument('identifier')
        command.add_argument('path', type=Path)
        command.set_defaults(handler=_snapshot)
    bench = commands.add_parser('benchmark', help='measure and compare report replay')
    bench.add_argument('--baseline', type=Path)
    bench.add_argument('--tolerance', type=float, default=0.25, help='allowed relative slowdown; default 0.25')
    bench.set_defaults(handler=benchmark.run)
    plugins = commands.add_parser('extensions', help='manage local data-only rules')
    plugins.set_defaults(handler=_extensions)
    operations = plugins.add_subparsers(dest='operation', required=True)
    for name in ('list', 'example', 'certify', 'install', 'remove'):
        operation = operations.add_parser(name)
        if name in ('certify', 'install'):
            operation.add_argument('path', type=Path)
        elif name == 'remove':
            operation.add_argument('name')
    commands.add_parser('docs', help='show documentation links').set_defaults(handler=_documents)
    reports = commands.add_parser('reports', help='inspect a Cybertron quality report')
    reports.add_argument('path', type=Path)
    reports.set_defaults(handler=_documents)
    verify = commands.add_parser('verify', help='verify Workbench release provenance')
    verify.add_argument('kind', choices=['release'])
    verify.add_argument('wheel', type=Path)
    verify.add_argument('--revision', required=True)
    verify.set_defaults(handler=_verify)
    distribution.add_parser(commands)
    args = parser.parse_args(argv)
    try:
        return args.handler(args)
    except (OSError, ValueError, sqlite3.Error, subprocess.SubprocessError) as error:
        parser.exit(2, f'bitter: {error}\n')
