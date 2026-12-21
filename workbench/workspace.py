"""Report local project readiness and, optionally, a live read-only CI snapshot."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import sys

from . import doctor, readiness


def checkout_status(workspace, project):
    """Identify checkouts without invoking git or reading their contents."""
    path = workspace / project
    if not path.exists():
        return 'missing'
    if not path.is_dir():
        return 'not-directory'
    marker = path / '.git'
    return 'checkout' if marker.is_dir() or marker.is_file() else 'not-checkout'


def dashboard(workspace, live_ci=False):
    probe = lru_cache(maxsize=None)(doctor.available)
    projects = []
    for name in doctor.PROJECTS:
        tools = doctor.check([name], probe=probe)
        projects.append({
            'project': name,
            'checkout': checkout_status(workspace, name),
            'tools': tools['checks'],
            'tool_status': tools['status'],
            'next_check': tools['next'][name],
        })
    report = {'schema_version': 1, 'projects': projects}
    if live_ci:
        report['ci'] = [
            {'project': project, 'workflow': workflow, 'main_sha': sha, 'status': status}
            for project, workflow, sha, status in readiness.snapshot()
        ]
    report['status'] = ('pass' if all(
        item['checkout'] == 'checkout' and item['tool_status'] == 'pass'
        for item in projects
    ) and all(item['status'] == 'pass' for item in report.get('ci', [])) else 'attention')
    return report


def render(report):
    lines = [f"Workspace: {report['status']}"]
    for item in report['projects']:
        lines.append(f"\n{item['project']}: checkout {item['checkout']}; tools {item['tool_status']}")
        for tool in item['tools']:
            minimum = f" (minimum {tool['minimum']})" if tool['minimum'] else ''
            lines.append(f"  {tool['tool']}: {tool['status']}{minimum}")
        if item['checkout'] != 'checkout':
            lines.append('  Checkout: add the project checkout to the workspace.')
        if item['tool_status'] != 'pass':
            lines.append('  Tools: install or update the missing or old tools listed above.')
        lines.append(f"  Next check (run from this checkout): {item['next_check']}")
    if 'ci' in report:
        lines.append('\nLive CI snapshot (observed main push):')
        for item in report['ci']:
            lines.append(f"  {item['project']} / {item['workflow']}: {item['status']} ({item['main_sha']})")
    for item in report.get('extensions', []):
        lines.append(f"\n{item['name']} · {item['status']}: {item['message']}")
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workspace', type=Path, help='directory containing project checkouts')
    parser.add_argument('--json', action='store_true', help='emit machine-readable JSON')
    parser.add_argument('--live-ci', action='store_true', help='query GitHub read-only using gh')
    args = parser.parse_args(argv)
    if not args.workspace.is_dir():
        parser.exit(2, 'error: workspace must be an existing directory\n')
    report = dashboard(args.workspace, live_ci=args.live_ci)
    print(json.dumps(report, indent=2) if args.json else render(report))
    return int(report['status'] != 'pass')


if __name__ == '__main__':
    sys.exit(main())
