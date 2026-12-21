"""Exercise the real, trusted sibling producers and Cybertron's aggregator.

Run with Python 3.11+ and jsonschema installed. By default sibling checkouts
are sought next to this repository; --workspace and --portage override them.
Build portage separately before running this script.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from workbench.workspace import dashboard


def run(*args, **kwargs):
    return subprocess.run(args, text=True, capture_output=True, **kwargs)


class IntegrationTests(unittest.TestCase):
    def test_real_producers_and_quality_contract(self):
        docs = self.workspace / 'docs'
        cybertron = self.workspace / 'Cybertron'
        binary = self.portage.resolve()
        parity = run('node', str(docs / 'scripts/check-parity.mjs'), str(docs), '--json')
        self.assertEqual(parity.returncode, 0, parity.stderr or parity.stdout)
        parity_report = json.loads(parity.stdout)
        self.assertEqual((parity_report['schema_version'], parity_report['status'], parity_report['errors']),
                         (1, 'pass', 0))

        # Isolate PATH so doctor examines the built binary, not an unrelated installation.
        env = dict(os.environ, PATH=str(binary.parent))
        doctor = run(str(binary), 'doctor', env=env)
        self.assertEqual(doctor.returncode, 0, doctor.stderr or doctor.stdout)
        doctor_report = json.loads(doctor.stdout)
        self.assertEqual(doctor_report['status'], 'pass', doctor.stdout)
        self.assertEqual({check['id']: check['status'] for check in doctor_report['checks']},
                         {'running-binary': 'pass', 'path-selection': 'pass', 'sqlite-memory': 'pass'})

        schema = json.loads((ROOT / 'schemas/quality-v1.json').read_text(encoding='utf-8'))
        jsonschema.Draft202012Validator.check_schema(schema)
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            docs_file = directory / 'docs.json'
            install_file = directory / 'install.json'
            docs_file.write_text(parity.stdout, encoding='utf-8')
            install_file.write_text(doctor.stdout, encoding='utf-8')
            command = (sys.executable, str(cybertron / 'quality.py'), '--json',
                       '--docs', str(docs_file), '--install', str(install_file))
            result = run(*command)
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(result.stdout)
            jsonschema.validate(report, schema)
            self.assertEqual(report['status'], 'incomplete')
            self.assertEqual({c['id']: c['status'] for c in report['checks']},
                             {'release': 'missing', 'sdk': 'missing', 'docs': 'pass',
                              'install': 'pass', 'benchmark': 'missing'})

            # A reported producer failure must take precedence over missing inputs.
            docs_file.write_text(json.dumps({'schema_version': 1, 'status': 'fail', 'errors': 1}),
                                 encoding='utf-8')
            failed = run(*command)
            self.assertEqual(failed.returncode, 1, failed.stderr)
            failure_report = json.loads(failed.stdout)
            jsonschema.validate(failure_report, schema)
            self.assertEqual(failure_report['status'], 'fail')
            self.assertEqual(next(c['status'] for c in failure_report['checks'] if c['id'] == 'docs'), 'fail')

            docs_file.write_text('{invalid', encoding='utf-8')
            invalid = run(*command)
            self.assertEqual(invalid.returncode, 2)
            self.assertEqual(invalid.stdout, '')

    def test_workspace_report_contract(self):
        schema = json.loads((ROOT / 'schemas/workspace-v1.json').read_text(encoding='utf-8'))
        jsonschema.Draft202012Validator.check_schema(schema)
        report = dashboard(self.workspace)
        jsonschema.validate(report, schema)
        projects = {project['project']: project for project in report['projects']}
        for name in ('docs', 'portage', 'Cybertron'):
            self.assertEqual(projects[name]['checkout'], 'checkout')
        self.assertIn(report['status'], ('pass', 'attention'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, default=ROOT.parent)
    parser.add_argument('--portage', type=Path)
    options = parser.parse_args()
    IntegrationTests.workspace = options.workspace.resolve()
    IntegrationTests.portage = (options.portage or options.workspace / 'portage/target/debug/portage').resolve()
    unittest.main(argv=[sys.argv[0]], verbosity=2)
