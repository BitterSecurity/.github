import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from workbench import distribution as dist


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / 'installations'
        self.wheel = self.base / 'bitter_workbench-0.1.0-py3-none-any.whl'
        self.wheel.write_bytes(b'wheel')
        self.revision = 'a' * 40
        self.commands = []
        self.fail = None
        self.verifier = patch.object(dist, '_run', side_effect=self.run_command)
        self.verifier.start()
        self.addCleanup(self.verifier.stop)
        builder = patch.object(dist.venv.EnvBuilder, 'create', self.create_environment)
        builder.start()
        self.addCleanup(builder.stop)

    def create_environment(self, path):
        (path / 'lib').mkdir(parents=True)
        (path / 'lib' / 'installed').write_text('original', encoding='utf-8')

    def run_command(self, command):
        self.commands.append([str(part) for part in command])
        if self.fail and self.fail(command):
            raise subprocess.CalledProcessError(1, command)

    def state(self):
        return json.loads((self.root / 'state.json').read_text(encoding='utf-8'))

    def install(self):
        return dist.install(self.root, self.wheel, self.revision)

    def test_verify_pins_workflow_ref_and_source_revision(self):
        self.install()
        command = self.commands[0]
        self.assertEqual(command[:3], ['gh', 'attestation', 'verify'])
        for option, value in [('--repo', dist.REPOSITORY), ('--signer-workflow', dist.WORKFLOW),
                              ('--source-ref', 'refs/heads/main'), ('--source-digest', self.revision),
                              ('--signer-digest', self.revision)]:
            self.assertEqual(command[command.index(option) + 1], value)

    def test_update_then_rollback_restores_previous_and_can_redo(self):
        first = self.install()
        second = dist.install(self.root, self.wheel, self.revision, update=True)
        self.assertNotEqual(first, second)
        self.assertEqual(dist.rollback(self.root), first)
        self.assertEqual(dist.rollback(self.root), second)
        self.assertEqual(dist.status(self.root), second)

    def test_failed_update_never_changes_active_or_previous(self):
        self.install()
        before = self.state()
        self.fail = lambda command: '-m' in command and 'pip' in command
        with self.assertRaises(subprocess.CalledProcessError):
            dist.install(self.root, self.wheel, self.revision, update=True)
        self.assertEqual(self.state(), before)
        self.assertEqual(len(list((self.root / 'installs').iterdir())), 1)

    def test_failed_attestation_cannot_install(self):
        self.fail = lambda command: command[0] == 'gh'
        with self.assertRaises(subprocess.CalledProcessError):
            self.install()
        self.assertFalse((self.root / 'state.json').exists())
        self.assertEqual(list((self.root / 'installs').iterdir()), [])

    def test_corrupt_previous_refuses_rollback_without_state_change(self):
        self.install()
        dist.install(self.root, self.wheel, self.revision, update=True)
        before = self.state()
        damaged = self.root / 'installs' / before['previous'] / 'venv/lib/installed'
        damaged.write_text('modified', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'integrity'):
            dist.rollback(self.root)
        self.assertEqual(self.state(), before)

    def test_reverify_wheel_on_rollback(self):
        self.install()
        dist.install(self.root, self.wheel, self.revision, update=True)
        before = self.state()
        self.fail = lambda command: command[0] == 'gh'
        with self.assertRaises(subprocess.CalledProcessError):
            dist.rollback(self.root)
        self.assertEqual(self.state(), before)

    def test_invalid_input_and_missing_previous_fail_closed(self):
        with self.assertRaises(ValueError):
            dist.install(self.root, self.wheel, 'main')
        with self.assertRaises(ValueError):
            dist.rollback(self.root)
        with self.assertRaises(ValueError):
            dist.install(self.root, self.wheel, self.revision, update=True)

    def test_cli_contract_and_failure_result(self):
        parser = argparse.ArgumentParser()
        dist.add_parser(parser.add_subparsers(required=True))
        args = parser.parse_args(['distribution', 'status', '--root', str(self.root)])
        self.assertEqual(args.handler(args), 1)


if __name__ == '__main__':
    unittest.main()
