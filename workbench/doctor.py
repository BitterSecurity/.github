"""Check local tools for a selected contribution without installing or changing anything."""
import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys


# Only version probes from the operator's PATH. Never invoke a project's own scripts.
TOOLS = {
    'python': (3, 11), 'node': (20,), 'bun': (1,), 'cargo': (1, 88), 'rustc': (1, 88),
    'git': (2,), 'bash': (3,), 'ssh-keygen': (), 'jq': (1, 6),
}
PROJECTS = {
    'AutoBot': ('python', 'rustc', 'cargo'),
    'Cybertron': ('python', 'ssh-keygen'),
    'GaaS': ('python',),
    'docs': ('node',),
    'portage': ('rustc', 'cargo'),
    'purpleailab.com': ('bun',),
    'quantum-agent': ('python', 'bash', 'rustc', 'cargo', 'jq'),
    '.github': ('python',),
}
CHECKS = {
    'AutoBot': 'cd rust/autobot-local-rule-view && cargo test --locked --test review --test trends',
    'Cybertron': 'python3 -m unittest discover',
    'GaaS': 'python3 -m unittest discover -s tests',
    'docs': 'node --test scripts/check-parity.test.mjs && node scripts/check-parity.mjs',
    'portage': 'cargo test --locked --test doctor --test omp --test roundtrip --test integrity --test history',
    'purpleailab.com': 'bun run typecheck && bun test',
    'quantum-agent': 'bash tools/check.sh --only sdk-contracts,sdk-reference',
    '.github': 'python3 .github/check_profile.py',
}


def available(tool):
    if tool == 'python':
        return sys.version_info[:3]
    path = shutil.which(tool)
    if not path:
        return None
    if tool == 'ssh-keygen':
        return () if os.name == 'posix' else None
    try:
        result = subprocess.run([path, '--version'], stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=5,
                                env={**os.environ, 'RUSTUP_AUTO_INSTALL': '0'})
    except (OSError, subprocess.TimeoutExpired):
        return None
    version = re.search(rb'\b[v]?(\d+)\.(\d+)(?:\.(\d+))?', result.stdout)
    if result.returncode or not version:
        return None
    return tuple(map(int, version.groups(b'0')))


def check(projects, probe=None):
    if probe is None:
        probe = available
    required = {'git': TOOLS['git']}
    for project in projects:
        for name in PROJECTS[project]:
            required[name] = TOOLS[name]
    if 'quantum-agent' in projects:
        required.update(python=(3, 11), cargo=(1, 100), rustc=(1, 100))
    results = []
    for name, minimum in sorted(required.items()):
        version = probe(name)
        state = 'missing' if version is None else 'old' if version < minimum else 'pass'
        results.append({'tool': name, 'minimum': '.'.join(map(str, minimum)), 'status': state})
    if '.github' in projects:
        for name in ('PIL', 'markdown_it'):
            results.append({'tool': name, 'minimum': '',
                            'status': 'pass' if importlib.util.find_spec(name) else 'missing'})
    return {'schema_version': 1, 'checks': results,
            'status': 'pass' if all(x['status'] == 'pass' for x in results) else 'fail',
            'next': {name: CHECKS[name] for name in projects}}


def configure(parser):
    parser.add_argument('project', nargs='?', default='all', choices=[*PROJECTS, 'all'])
    parser.add_argument('--json', action='store_true')
    parser.set_defaults(handler=run)


def run(args):
    report = check(list(PROJECTS) if args.project == 'all' else [args.project])
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for item in report['checks']:
            minimum = ' >= ' + item['minimum'] if item['minimum'] else ''
            print(f"{item['status']:7} {item['tool']}{minimum}")
        print('From the respective checkout after installing dependencies:')
        for name, command in report['next'].items():
            print(f'{name}: {command}')
    return int(report['status'] != 'pass')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    configure(parser)
    sys.exit(run(parser.parse_args()))
