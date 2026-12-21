import unittest
from unittest.mock import patch

from workbench import doctor, readiness


class ReadinessTests(unittest.TestCase):
    def test_only_completed_success_on_pinned_push_passes(self):
        sha = 'a' * 40
        good = dict(head_sha=sha, head_branch='main', event='push', status='completed', conclusion='success')
        self.assertEqual(readiness.verdict(good, sha), 'pass')
        for change in (dict(head_sha='b' * 40), dict(head_branch='topic'), dict(event='pull_request'),
                       dict(status='queued'), dict(conclusion='skipped'), dict(conclusion='cancelled')):
            self.assertNotEqual(readiness.verdict({**good, **change}, sha), 'pass')

    def test_missing_or_unavailable_runs_do_not_hide_other_results(self):
        def fetch(path):
            if '/git/ref/' in path:
                return {'object': {'sha': 'a' * 40}}
            if '/ci.yml/' in path:
                raise OSError()
            return {'workflow_runs': []}
        with patch.object(readiness, 'WORKFLOWS', {'test': ('ci.yml', 'docs.yml')}):
            self.assertEqual([row[-1] for row in readiness.snapshot(fetch)], ['unavailable', 'missing'])

    def test_local_preflight_is_scoped_and_does_not_echo_tool_output(self):
        versions = {'node': (19, 0), 'python': (3, 11), 'git': (2, 1)}
        with patch.object(doctor, 'available', versions.get):
            self.assertEqual(doctor.check(['GaaS'])['status'], 'pass')
            report = doctor.check(['docs', 'portage'])
            self.assertEqual(report['status'], 'fail')
            states = {item['tool']: item['status'] for item in report['checks']}
            self.assertEqual(states['node'], 'old')
            self.assertEqual(states['cargo'], 'missing')
            self.assertNotIn('bun', states)
