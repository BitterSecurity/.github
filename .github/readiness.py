"""Check push workflows at the observed main SHA. Never run sibling repository code."""
import json
import re
import subprocess
import sys

WORKFLOWS = {
    '.github': ('profile.yml',),
    'AutoBot': ('ci.yml',),
    'Cybertron': ('assurance.yml',),
    'GaaS': ('simulation.yml',),
    'docs': ('docs-ci.yml',),
    'portage': ('native.yml', 'distribution.yml'),
    'purpleailab.com': ('ci.yml',),
    'quantum-agent': ('ci.yml', 'sdk.yml'),
}


def api(path):
    result = subprocess.run(['gh', 'api', path], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            timeout=12, check=True)
    return json.loads(result.stdout)


def verdict(run, sha):
    if not run:
        return 'missing'
    if (run['head_sha'] != sha or run['event'] != 'push' or run['head_branch'] != 'main'):
        return 'mismatch'
    if run['status'] != 'completed':
        return 'pending'
    return 'pass' if run['conclusion'] == 'success' else 'failed'


def snapshot(fetch=api):
    for project, workflows in WORKFLOWS.items():
        base = 'repos/BitterSecurity/' + project
        try:
            sha = fetch(base + '/git/ref/heads/main')['object']['sha']
            if not re.fullmatch('[0-9a-f]{40}', sha):
                raise ValueError('invalid revision')
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
            yield project, 'main', '-', 'unavailable'
            continue
        for workflow in workflows:
            path = (f'{base}/actions/workflows/{workflow}/runs?event=push&branch=main'
                    f'&head_sha={sha}&per_page=1')
            try:
                runs = fetch(path)['workflow_runs']
                if not isinstance(runs, list):
                    raise ValueError('invalid runs')
                state = verdict(runs[0] if runs else None, sha)
            except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
                state = 'unavailable'
            yield project, workflow, sha, state


def main():
    print('| Project | Workflow | Observed main | Result |\n|---|---|---|---|')
    blocked = False
    for project, workflow, sha, state in snapshot():
        print(f'| {project} | {workflow} | `{sha}` | {state} |')
        blocked |= state != 'pass'
    return int(blocked)


if __name__ == '__main__':
    sys.exit(main())
