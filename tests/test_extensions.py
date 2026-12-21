import json
from pathlib import Path
import tempfile
import unittest

from workbench.extensions import ExtensionBuilder, Registry, certify

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'workbench' / 'extensions' / 'example.json'
SCHEMA = ROOT / 'schemas' / 'extension-v1.json'


def report(*projects):
    return {'schema_version': 1, 'projects': [
        {'project': name, 'checkout': checkout, 'tool_status': tools,
         'tools': [], 'next_check': 'local'}
        for name, checkout, tools in projects
    ], 'status': 'pass'}


class ExtensionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.registry = Registry(self.root / 'registry')

    def manifest(self, value):
        path = self.root / 'input.json'
        path.write_text(json.dumps(value), encoding='utf-8')
        return path

    def test_sample_certify_install_evaluate_remove(self):
        self.assertEqual(certify(EXAMPLE)['golden_cases'], 6)
        self.assertEqual(self.registry.list(), [])
        installed = self.registry.install(EXAMPLE)
        self.assertEqual(installed['status'], 'pass')
        self.assertEqual(self.registry.list()[0]['name'], 'workspace-basics')
        good = report(('.github', 'checkout', 'pass'))
        self.assertEqual(self.registry.evaluate(good)[0]['status'], 'pass')
        bad = report(('.github', 'missing', 'fail'))
        result = self.registry.evaluate(bad)[0]
        self.assertEqual(result['status'], 'attention')
        self.assertIn('checkout', result['message'])
        self.assertIn('tool_status', result['message'])
        self.assertEqual(self.registry.remove('workspace-basics')['removed'], True)
        self.assertEqual(self.registry.evaluate(good), [])
        with self.assertRaises(OSError):
            self.registry.remove('workspace-basics')

    def test_builder_is_independent_and_boundary_rules(self):
        builder = ExtensionBuilder('check', 'Check the report').min_project_count(0)
        first = builder.build()
        second = builder.project_state('p', 'tool_status', 'fail').build()
        self.assertEqual(len(first['rules']), 1)
        path = self.manifest(second)
        self.assertEqual(certify(path)['golden_cases'], 3)
        self.registry.install(path)
        self.assertEqual(self.registry.evaluate(report(('p', 'checkout', 'fail')))[0]['status'], 'pass')
        self.assertEqual(self.registry.evaluate(report())[0]['status'], 'attention')

    def test_rejects_invalid_and_executable_manifest_without_replacing_existing(self):
        self.registry.install(EXAMPLE)
        valid = json.loads(EXAMPLE.read_text())
        cases = [
            dict(valid, schema_version=2), dict(valid, schema_version=True),
            dict(valid, name='../escape'), dict(valid, commands=['touch /tmp/no']),
            dict(valid, rules=[]), dict(valid, rules=[{'type': 'python', 'code': 'pass'}]),
            dict(valid, rules=[{'type': 'min_project_count', 'minimum': True}]),
            dict(valid, rules=[{'type': 'min_project_count', 'minimum': 10001}]),
            dict(valid, rules=[{'type': 'project_state', 'project': 'x', 'field': 'checkout', 'equals': []}]),
            dict(valid, rules=[{'type': 'project_state', 'project': 'x', 'field': 'checkout', 'equals': 'pass'}]),
        ]
        for value in cases:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.registry.install(self.manifest(value))
        self.assertEqual(self.registry.list()[0], valid)
        for name in ('../escape', 'x/y', 'x\\y', 'x.json\n', ''):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.registry.remove(name)

    def test_duplicate_keys_and_invalid_report(self):
        path = self.root / 'duplicate.json'
        path.write_text('{"name":"a","name":"b"}')
        with self.assertRaises(ValueError):
            certify(path)
        for value in ({}, {'schema_version': True, 'projects': []},
                      {'schema_version': 1, 'projects': [{}]},
                      report(('x', 'checkout', 'pass'), ('x', 'checkout', 'pass'))):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.registry.evaluate(value)

    def test_filename_mismatch_is_rejected(self):
        self.registry.install(EXAMPLE)
        (self.registry.directory / 'workspace-basics.json').rename(self.registry.directory / 'wrong.json')
        with self.assertRaises(ValueError):
            self.registry.list()

    def test_published_schema_matches_examples(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest('jsonschema is not installed')
        schema = json.loads(SCHEMA.read_text())
        jsonschema.Draft202012Validator.check_schema(schema)
        validator = jsonschema.Draft202012Validator(schema)
        example = json.loads(EXAMPLE.read_text())
        self.assertTrue(validator.is_valid(example))
        self.assertFalse(validator.is_valid(dict(example, command='echo ignored')))
        self.assertFalse(validator.is_valid(dict(example, rules=[{'type': 'project_state', 'project': 'p', 'field': 'tool_status', 'equals': 'checkout'}])))


if __name__ == '__main__':
    unittest.main()
