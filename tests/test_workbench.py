import contextlib
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from workbench import benchmark, cli, journal


class WorkbenchTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.state = self.root / 'state'
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()

    def invoke(self, *argv, code=0):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
            result = cli.main(['--state', str(self.state), *map(str, argv)])
        self.assertEqual(result, code)
        return output.getvalue()

    def test_recording_is_opt_in_and_replay_never_queries_live_state(self):
        live = self.invoke('workspace', self.workspace, '--json', code=1)
        self.assertFalse(self.state.exists())
        self.assertNotIn(str(self.workspace), live)
        manifest = self.root / 'example.json'
        manifest.write_text(self.invoke('extensions', 'example'), encoding='utf-8')
        self.invoke('extensions', 'install', manifest)
        saved = json.loads(self.invoke('workspace', self.workspace, '--record', '--json', code=1))
        self.assertEqual(saved['extensions'][0]['status'], 'attention')
        self.invoke('extensions', 'remove', 'workspace-basics')
        (self.workspace / 'GaaS' / '.git').mkdir(parents=True)
        self.invoke('workspace', self.workspace, '--record', code=1)
        rows = json.loads(self.invoke('history', self.workspace, '--json'))
        self.assertEqual([r['id'] for r in rows], [2, 1])
        with patch('workbench.workspace.dashboard', side_effect=AssertionError('live query')):
            replay = self.invoke('replay', 1, self.workspace, '--json', code=1)
            self.assertEqual(json.loads(replay), saved)
            self.assertNotIn('extensions', json.loads(self.invoke('replay', 2, self.workspace, '--json', code=1)))
            self.assertEqual(json.loads(self.invoke('history', self.root, '--json')), [])
            with self.assertRaises(SystemExit) as error:
                self.invoke('replay', 1, self.root)
            self.assertEqual(error.exception.code, 2)

    def test_corruption_does_not_return_an_incorrect_report(self):
        log = journal.Journal(self.state, self.workspace)
        identifier = log.record({'schema_version': 1, 'status': 'attention', 'projects': []})
        with contextlib.closing(sqlite3.connect(log.path)) as db, db:
            db.execute("UPDATE observations SET payload='{}'")
        with self.assertRaisesRegex(ValueError, 'corrupt'):
            log.replay(identifier)

    def test_regression_threshold_and_incompatible_baselines(self):
        previous = dict(benchmark.measure(), median_ns=100)
        self.assertEqual(benchmark.compare(dict(previous, median_ns=125), previous, .25)['status'], 'pass')
        self.assertEqual(benchmark.compare(dict(previous, median_ns=126), previous, .25)['status'], 'regression')
        for change in ({'runtime': []}, {'workload': 'other'}, {'median_ns': 0},
                       {'median_ns': True}, {'median_ns': float('nan')}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                benchmark.compare(previous, dict(previous, **change), .25)

    def test_report_summary_rejects_false_success_and_hides_untrusted_text(self):
        path = self.root / 'quality.json'
        checks = [{'id': name, 'status': 'pass', 'detail': 'private information'}
                  for name in ['release', 'sdk', 'docs', 'install', 'benchmark']]
        checks[0]['status'] = 'missing'
        for status in ('incomplete', 'pass'):
            path.write_text(json.dumps({'schema_version': 1, 'status': status, 'checks': checks}))
            if status == 'incomplete':
                self.assertNotIn('private information', self.invoke('reports', path, code=1))
            else:
                with self.assertRaises(SystemExit) as error:
                    self.invoke('reports', path)
                self.assertEqual(error.exception.code, 2)
