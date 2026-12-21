import io
import os
import pty
import select
import subprocess
import sys
import unittest
from unittest.mock import patch

from workbench import terminal


REPORT = {
    'status': 'attention',
    'projects': [{'project': 'Example', 'checkout': 'checkout',
                  'tool_status': 'attention', 'next_check': 'make check',
                  'tools': [{'tool': 'python', 'status': 'missing', 'minimum': '3.11'}]}],
    'ci': [{'project': 'Example', 'workflow': 'tests', 'status': 'pass', 'main_sha': 'abc123'}],
    'extensions': [{'name': 'Extra', 'status': 'attention', 'message': 'Needs review'}],
}


class TerminalTests(unittest.TestCase):
    def test_non_tty_is_plain_and_never_reads_history(self):
        output = io.StringIO()
        with patch('sys.stdin', io.StringIO()), patch('sys.stdout', output):
            result = terminal.run(lambda: REPORT, lambda: self.fail('history requested'))
        text = output.getvalue()
        self.assertEqual(result, 1)
        self.assertNotIn('\x1b', text)
        self.assertIn('Project | Example | attention', text)
        self.assertIn('CI | Example / tests | pass', text)
        self.assertIn('Extension | Extra | attention', text)
        self.assertIn('Next check (run manually', text)

    def test_untrusted_report_controls_are_not_rendered(self):
        report = {'status': 'pass', 'projects': [], 'extensions': [
            {'name': 'unsafe\x1b[2J', 'status': 'pass', 'message': 'one\ntwo'}]}
        output = io.StringIO()
        with patch('sys.stdin', io.StringIO()), patch('sys.stdout', output):
            self.assertEqual(terminal.run(lambda: report, lambda: []), 0)
        self.assertNotIn('\x1b', output.getvalue())
        self.assertIn('one two', output.getvalue())
        self.assertIn('CI: not included', output.getvalue())

    def test_interactive_session_with_pty(self):
        # All snapshots are in-memory fixtures; this never accesses real history.
        script = '''
from workbench.terminal import run
current = %r
old = {'status': 'pass', 'projects': [], 'extensions': [{'name': 'Old', 'status': 'pass', 'message': 'Snapshot detail'}]}
def load(ident=None):
    return current if ident is None else old
def history():
    return [(7, '2026-01-02T00:00:00Z', 'pass')]
raise SystemExit(run(load, history))
''' % REPORT
        master, slave = pty.openpty()
        process = subprocess.Popen([sys.executable, '-B', '-c', script],
                                   stdin=slave, stdout=slave, stderr=slave,
                                   close_fds=True)
        os.close(slave)
        output = bytearray()
        try:
            def expect(text):
                target = text.encode()
                while target not in output:
                    ready, _, _ = select.select([master], [], [], 5)
                    self.assertTrue(ready, 'terminal output timed out: ' + repr(bytes(output)))
                    output.extend(os.read(master, 65536))
                output.clear()

            expect('Current workspace')
            os.write(master, b'x\n')
            expect('filter: attention')
            os.write(master, b'\n')
            expect('Next check (run manually')
            os.write(master, b'h\n')
            expect('#7  2026-01-02T00:00:00Z')
            os.write(master, b'\n')
            expect('Historical snapshot #7')
            os.write(master, b'a\n')
            expect('Old')
            os.write(master, b'\n')
            expect('Snapshot detail')
            os.write(master, b'r\n')
            expect('Current workspace')
            os.write(master, b'q\n')
            self.assertEqual(process.wait(timeout=5), 0)
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
            os.close(master)


if __name__ == '__main__':
    unittest.main()
