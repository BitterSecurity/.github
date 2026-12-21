"""Data-only workspace report extensions, version 1.

An extension is a JSON object with ``schema_version``, ``name``, ``description``
and a nonempty ``rules`` array. Rules are either ``min_project_count`` (with
``minimum``) or ``project_state`` (with ``project``, ``field`` and ``equals``).
Only the workspace report's project list, checkout and tool_status are inspected;
there is no executable code, interpolation, file reference, or network access.
Use :class:`ExtensionBuilder` to construct manifests and :class:`Registry` to
install and evaluate them. All public results are JSON-serializable.
"""

import json
import os
from pathlib import Path
import re
import tempfile

_NAME = re.compile(r'[a-z0-9]+(?:[._-][a-z0-9]+)*\Z', re.ASCII)
_STATES = {'checkout': {'checkout', 'missing', 'not-directory', 'not-checkout'},
           'tool_status': {'pass', 'fail'}}


def _object(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('invalid extension object fields')


def _text(value, field, maximum=256):
    if not isinstance(value, str) or not value or len(value) > maximum:
        raise ValueError(f'invalid {field}')


def _name(value):
    _text(value, 'name', 64)
    if not _NAME.fullmatch(value):
        raise ValueError('invalid extension name')
    return value


def _validate(manifest):
    _object(manifest, ('schema_version', 'name', 'description', 'rules'))
    if type(manifest['schema_version']) is not int or manifest['schema_version'] != 1:
        raise ValueError('unsupported extension schema version')
    _name(manifest['name'])
    _text(manifest['description'], 'description', 1024)
    rules = manifest['rules']
    if not isinstance(rules, list) or not 1 <= len(rules) <= 100:
        raise ValueError('rules must contain between 1 and 100 entries')
    for rule in rules:
        if not isinstance(rule, dict):
            raise ValueError('invalid rule')
        kind = rule.get('type')
        if kind == 'min_project_count':
            _object(rule, ('type', 'minimum'))
            if type(rule['minimum']) is not int or not 0 <= rule['minimum'] <= 10000:
                raise ValueError('invalid minimum')
        elif kind == 'project_state':
            _object(rule, ('type', 'project', 'field', 'equals'))
            _text(rule['project'], 'project', 256)
            field = rule['field']
            if (not isinstance(field, str) or field not in _STATES
                    or not isinstance(rule['equals'], str) or rule['equals'] not in _STATES[field]):
                raise ValueError('invalid project state')
        else:
            raise ValueError('unknown rule type')
    return manifest


def _unique_pairs(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError('duplicate JSON key')
        obj[key] = value
    return obj


def _load(path):
    try:
        with Path(path).open('rb') as source:
            data = source.read(65537)
        if len(data) > 65536:
            raise ValueError('manifest exceeds 64 KiB')
        return _validate(json.loads(data.decode('utf-8'), object_pairs_hook=_unique_pairs))
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError('invalid extension JSON') from exc


def _report(report):
    if not isinstance(report, dict) or type(report.get('schema_version')) is not int or report['schema_version'] != 1:
        raise ValueError('unsupported workspace report')
    projects = report.get('projects')
    if not isinstance(projects, list):
        raise ValueError('invalid workspace projects')
    names = set()
    for item in projects:
        if not isinstance(item, dict) or not isinstance(item.get('project'), str) or not item['project']:
            raise ValueError('invalid workspace project')
        if item['project'] in names:
            raise ValueError('duplicate workspace project')
        names.add(item['project'])
        for field, states in _STATES.items():
            if not isinstance(item.get(field), str) or item[field] not in states:
                raise ValueError('invalid workspace project state')
    return projects


def _evaluate(manifest, report):
    projects = _report(report)
    by_name = {item['project']: item for item in projects}
    failures = []
    for rule in manifest['rules']:
        if rule['type'] == 'min_project_count':
            if len(projects) < rule['minimum']:
                failures.append(f"expected at least {rule['minimum']} projects; found {len(projects)}")
        else:
            item = by_name.get(rule['project'])
            if item is None or item[rule['field']] != rule['equals']:
                failures.append(f"project {rule['project']!r} must have {rule['field']}={rule['equals']}")
    return {'name': manifest['name'], 'status': 'attention' if failures else 'pass',
            'message': '; '.join(failures)[:512] if failures else 'All extension rules passed.'}


class ExtensionBuilder:
    """Build a version-1 manifest with explicit, non-executable rules.

    ``ExtensionBuilder(name, description).min_project_count(2).build()``
    returns a JSON-serializable manifest. ``project_state(project, field,
    equals)`` supports checkout and tool_status workspace report fields.
    """

    def __init__(self, name, description):
        self._manifest = {'schema_version': 1, 'name': name, 'description': description, 'rules': []}

    def min_project_count(self, minimum):
        self._manifest['rules'].append({'type': 'min_project_count', 'minimum': minimum})
        return self

    def project_state(self, project, field, equals):
        self._manifest['rules'].append({'type': 'project_state', 'project': project, 'field': field, 'equals': equals})
        return self

    def build(self):
        _validate(self._manifest)
        return dict(self._manifest, rules=[dict(rule) for rule in self._manifest['rules']])


def certify(path: Path):
    """Validate a manifest and exercise its rules against synthetic golden reports.

    Each rule is checked in isolation against a passing and failing report. A
    minimum of zero has no possible failing count, so its passing case is tested.
    Returns certification details; invalid or incompatible manifests raise ValueError.
    """
    manifest = _load(path)
    cases = 0
    for rule in manifest['rules']:
        single = dict(manifest, rules=[rule])
        if rule['type'] == 'min_project_count':
            project = {'project': 'golden', 'checkout': 'checkout', 'tool_status': 'pass'}
            threshold = rule['minimum']
            passing = [dict(project, project=f'golden-{i}') for i in range(threshold)]
            failing = passing[:-1] if threshold else None
        else:
            project = {'project': rule['project'], 'checkout': 'checkout', 'tool_status': 'pass'}
            project[rule['field']] = rule['equals']
            passing = [project]
            failing = []
        for projects, expected in ((passing, 'pass'), (failing, 'attention')):
            if projects is None:
                continue
            result = _evaluate(single, {'schema_version': 1, 'projects': projects})
            if result['status'] != expected:
                raise ValueError('extension failed golden report evaluation')
            cases += 1
    return {'name': manifest['name'], 'schema_version': 1, 'status': 'pass', 'golden_cases': cases}


class Registry:
    """Local registry of certified JSON manifests stored under safe names.

    ``install(path)`` certifies and atomically installs a manifest, replacing an
    existing manifest of the same name. ``list()`` returns manifests ordered by
    name; ``remove(name)`` returns the removed name. ``evaluate(report)`` returns
    one pass/attention result per installed extension. Missing files raise OSError;
    malformed manifests and reports raise ValueError.
    """

    def __init__(self, directory: Path):
        self.directory = Path(directory)

    def install(self, path: Path):
        # Load once; certify the exact bytes installed, even if source changes.
        manifest = _load(path)
        self.directory.mkdir(parents=True, exist_ok=True)
        data = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
        fd, temp = tempfile.mkstemp(prefix='.extension-', suffix='.tmp', dir=self.directory)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as output:
                output.write(data)
            certification = certify(Path(temp))
            os.replace(temp, self.directory / (manifest['name'] + '.json'))
        finally:
            if os.path.exists(temp):
                os.unlink(temp)
        return certification

    def remove(self, name: str):
        name = _name(name)
        (self.directory / (name + '.json')).unlink()
        return {'name': name, 'removed': True}

    def list(self):
        if not self.directory.exists():
            return []
        manifests = []
        for path in sorted(self.directory.glob('*.json')):
            if path.is_symlink() or not path.is_file() or len(manifests) >= 256:
                raise ValueError('unsafe or oversized registry')
            manifest = _load(path)
            if path.name != manifest['name'] + '.json':
                raise ValueError('registry filename does not match extension name')
            manifests.append(manifest)
        return manifests

    def evaluate(self, report: dict):
        _report(report)
        return [_evaluate(manifest, report) for manifest in self.list()]
