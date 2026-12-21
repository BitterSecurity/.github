"""Integration tests for the real Tk dashboard (requires a display)."""
import copy
import os
from pathlib import Path
import sys
import threading
import time
import tkinter as tk
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from workbench.desktop import Dashboard


REPORT = {
    'schema_version': 1,
    'status': 'attention',
    'projects': [
        {'project': 'Alpha', 'checkout': 'checkout', 'tool_status': 'pass',
         'tools': [{'tool': 'python', 'status': 'pass', 'minimum': '3.11'}],
         'next_check': 'python -m unittest'},
        {'project': 'Beta', 'checkout': 'missing', 'tool_status': 'attention',
         'tools': [{'tool': 'node', 'status': 'missing', 'minimum': '20'}],
         'next_check': 'npm test'},
    ],
    'ci': [{'project': 'Alpha', 'workflow': 'checks', 'main_sha': 'abc123', 'status': 'pass'}],
}


@unittest.skipUnless(os.environ.get('DISPLAY'), 'requires an isolated Tk display')
class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.app = None

    def tearDown(self):
        if self.root.winfo_exists():
            if self.app is not None:
                self.app.close()
            else:
                self.root.destroy()

    def pump_until(self, predicate):
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            self.root.update()
            if predicate():
                return
            time.sleep(0.01)
        self.fail('dashboard did not reach expected state')

    def test_live_filter_drilldown_and_history_replay(self):
        historic = copy.deepcopy(REPORT)
        historic['status'] = 'pass'
        historic['projects'][0]['next_check'] = 'historic check'
        del historic['ci']
        calls = []

        def load(*args):
            calls.append(args)
            return copy.deepcopy(historic if args else REPORT)

        app = self.app = Dashboard(self.root, load, lambda: [(42, '2026-12-20T12:00:00Z', 'pass')])
        self.pump_until(lambda: len(app.entries) == 1)
        self.assertIn('Live workspace', app.summary.get())
        self.assertIn('python: pass', app.details.get('1.0', 'end'))
        self.assertIn('checks: pass', app.details.get('1.0', 'end'))
        self.assertIn('abc123', app.details.get('1.0', 'end'))
        app.filter.set('missing')
        self.assertEqual(len(app.table.get_children()), 1)
        self.assertIn('Beta', app.details.get('1.0', 'end'))
        self.assertIn('npm test', app.details.get('1.0', 'end'))
        app.filter.set('does-not-exist')
        self.assertIn('No projects match', app.details.get('1.0', 'end'))
        app.filter.set('')
        app.history_box.current(0)
        app.replay_button.invoke()
        self.pump_until(lambda: 'Historical report #42' in app.summary.get())
        self.assertIn('historic check', app.details.get('1.0', 'end'))
        self.assertNotIn('CI snapshot', app.details.get('1.0', 'end'))
        app.live_button.invoke()
        self.pump_until(lambda: len(calls) >= 3 and 'Live workspace' in app.summary.get() and len(app.entries) == 1)
        self.assertEqual(calls, [(), (42,), ()])
        self.assertIn('python -m unittest', app.details.get('1.0', 'end'))
        self.assertEqual(app.history_choice.get(), '')

    def test_slow_load_does_not_block_and_old_result_cannot_replace_new(self):
        release = threading.Event()
        entered = threading.Event()
        old_finished = threading.Event()
        count = 0
        history_count = 0

        def load():
            nonlocal count
            count += 1
            current = count
            if current == 1:
                entered.set()
                release.wait(3)
            report = copy.deepcopy(REPORT)
            report['status'] = 'old' if current == 1 else 'new'
            return report

        def history():
            nonlocal history_count
            history_count += 1
            if history_count == 2:
                old_finished.set()
            return []

        try:
            app = self.app = Dashboard(self.root, load, history)
            self.assertTrue(entered.wait(1))
            app.filter.set('Beta')
            app.refresh()
            self.pump_until(lambda: 'NEW' in app.summary.get())
            self.assertIn('Beta', app.details.get('1.0', 'end'))
            release.set()
            self.assertTrue(old_finished.wait(1))
            self.pump_until(lambda: app.results.empty())
            self.root.update()
            self.assertIn('NEW', app.summary.get())
        finally:
            release.set()

    def test_load_and_history_errors_are_visible_and_preserve_report(self):
        attempts = 0

        def load():
            nonlocal attempts
            attempts += 1
            if attempts > 1:
                raise ValueError('offline')
            return copy.deepcopy(REPORT)

        def history():
            raise ValueError('history locked')

        app = self.app = Dashboard(self.root, load, history)
        self.pump_until(lambda: 'history locked' in app.message.get())
        self.assertIn('Alpha', app.details.get('1.0', 'end'))
        app.refresh()
        self.pump_until(lambda: 'offline' in app.message.get())
        self.assertIn('Alpha', app.details.get('1.0', 'end'))


if __name__ == '__main__':
    unittest.main()
