import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from workbench import doctor, workspace


class WorkspaceTests(unittest.TestCase):
    def test_partial_workspace_is_safe_and_reports_project_specific_requirements(self):
        with tempfile.TemporaryDirectory(prefix='private-workspace-') as directory:
            root = Path(directory)
            (root / 'AutoBot').mkdir()
            (root / 'AutoBot' / '.git').mkdir()
            (root / 'portage').mkdir()
            (root / 'GaaS').write_text('not a directory')
            # A worktree marker is recognized without reading or executing it.
            (root / 'docs').mkdir()
            (root / 'docs' / '.git').write_text('gitdir: /private/location')
            versions = {'python': (3, 11), 'git': (2, 1), 'cargo': (1, 90),
                        'rustc': (1, 90), 'node': (20, 0)}
            with patch.object(doctor, 'available', side_effect=versions.get) as probe, \
                    patch.object(workspace.readiness, 'snapshot') as snapshot:
                report = workspace.dashboard(root)
            snapshot.assert_not_called()
            self.assertEqual(probe.call_count, len({call.args[0] for call in probe.call_args_list}))
            items = {item['project']: item for item in report['projects']}
            self.assertEqual(items['AutoBot']['checkout'], 'checkout')
            self.assertEqual(items['docs']['checkout'], 'checkout')
            self.assertEqual(items['portage']['checkout'], 'not-checkout')
            self.assertEqual(items['GaaS']['checkout'], 'not-directory')
            self.assertEqual(items['Cybertron']['checkout'], 'missing')
            self.assertEqual(items['AutoBot']['tool_status'], 'pass')
            self.assertEqual(items['quantum-agent']['tool_status'], 'fail')
            self.assertEqual(next(t['status'] for t in items['quantum-agent']['tools']
                                  if t['tool'] == 'cargo'), 'old')
            self.assertEqual(report['status'], 'attention')
            for output in (json.dumps(report), workspace.render(report)):
                self.assertNotIn(directory, output)
                self.assertNotIn('/private/location', output)
            self.assertIn('Next check', workspace.render(report))

    def test_cli_json_and_explicit_live_ci(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(workspace.readiness, 'snapshot', return_value=iter([
                    ('GaaS', 'simulation.yml', 'a' * 40, 'failed')])) as snapshot, \
                patch.object(doctor, 'available', return_value=(100, 0)), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            result = workspace.main([directory, '--json', '--live-ci'])
        snapshot.assert_called_once_with()
        report = json.loads(output.getvalue())
        self.assertEqual(result, 1)
        self.assertEqual(report['ci'][0]['status'], 'failed')
        self.assertEqual(report['ci'][0]['main_sha'], 'a' * 40)
        self.assertNotIn(directory, output.getvalue())

    def test_invalid_workspace_error_does_not_echo_path(self):
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stderr(io.StringIO()) as error:
            with self.assertRaises(SystemExit) as raised:
                workspace.main([str(Path(directory) / 'private-missing')])
        self.assertEqual(raised.exception.code, 2)
        self.assertNotIn(directory, error.getvalue())


if __name__ == '__main__':
    unittest.main()
