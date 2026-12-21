"""Verify GitHub-attested wheels and maintain independent local installations.

The caller must obtain the wheel and trusted source revision out of band.  A
current GitHub CLI with attestation support and network access is required.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import venv

REPOSITORY = 'BitterSecurity/.github'
WORKFLOW = 'BitterSecurity/.github/.github/workflows/distribution.yml'
WHEEL = re.compile(r'bitter_workbench-(\d+\.\d+\.\d+)-py3-none-any\.whl\Z')
REVISION = re.compile(r'[0-9a-f]{40}\Z')
INSTALL_ID = re.compile(r'[0-9a-f]{32}\Z')


def _run(command):
    subprocess.run([str(part) for part in command], check=True)


def _verify(wheel, revision):
    if not REVISION.fullmatch(revision):
        raise ValueError('revision must be a full lowercase 40-character commit SHA')
    _run(['gh', 'attestation', 'verify', wheel, '--repo', REPOSITORY,
          '--signer-workflow', WORKFLOW, '--source-ref', 'refs/heads/main',
          '--source-digest', revision, '--signer-digest', revision, '--deny-self-hosted-runners'])


def _python(directory):
    return directory / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')


def _executable(directory):
    return directory / ('Scripts/bitter.exe' if os.name == 'nt' else 'bin/bitter')


def _digest(path):
    digest = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def _inventory(directory):
    # Bytecode is generated on demand and is not part of the installation.
    return {path.relative_to(directory).as_posix():
            ('link:' + os.readlink(path) if path.is_symlink() else _digest(path))
            for path in sorted(directory.rglob('*'))
            if path.is_symlink() or (path.is_file() and path.suffix != '.pyc')}


def _read_state(root):
    path = root / 'state.json'
    if not path.exists():
        return {'current': None, 'previous': None}
    state = json.loads(path.read_text(encoding='utf-8'))
    if set(state) != {'current', 'previous'}:
        raise ValueError('invalid installation state')
    for entry in state.values():
        if entry is not None and (not isinstance(entry, str) or not INSTALL_ID.fullmatch(entry)):
            raise ValueError('invalid installation identifier')
    return state


def _write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix='.state-', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as output:
            json.dump(value, output, sort_keys=True)
            output.write('\n')
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def _validate_install(root, identifier):
    directory = root / 'installs' / identifier
    metadata = json.loads((directory / 'installation.json').read_text(encoding='utf-8'))
    wheel = directory / metadata['wheel']
    if not WHEEL.fullmatch(wheel.name) or wheel.parent != directory:
        raise ValueError('invalid stored wheel name')
    if _inventory(directory / 'venv') != metadata['inventory']:
        raise ValueError('installed files failed integrity check')
    _verify(wheel, metadata['revision'])
    return directory


def install(root, wheel, revision, update=False):
    root = Path(root).expanduser().resolve()
    wheel = Path(wheel).resolve()
    match = WHEEL.fullmatch(wheel.name)
    if not match:
        raise ValueError('expected bitter_workbench-X.Y.Z-py3-none-any.whl')
    state = _read_state(root)
    if update and state['current'] is None:
        raise ValueError('no current installation; use install first')
    if not update and state['current'] is not None:
        raise ValueError('already installed; use update instead')
    if state['current']:
        _validate_install(root, state['current'])
    identifier = uuid.uuid4().hex
    directory = root / 'installs' / identifier
    directory.mkdir(parents=True)
    try:
        stored_wheel = directory / wheel.name
        shutil.copyfile(wheel, stored_wheel)
        _verify(stored_wheel, revision)
        environment = directory / 'venv'
        venv.EnvBuilder(with_pip=True).create(environment)
        _run([_python(environment), '-I', '-m', 'pip', '--isolated', 'install', '--no-index', '--no-deps', stored_wheel])
        _run([_python(environment), '-I', '-m', 'workbench', '--version'])
        _run([_executable(environment), '--version'])
        _write_json(directory / 'installation.json', {'wheel': wheel.name,
                    'revision': revision, 'inventory': _inventory(environment)})
        _write_json(root / 'state.json', {'current': identifier, 'previous': state['current']})
    except BaseException:
        shutil.rmtree(directory, ignore_errors=True)
        raise
    return _executable(environment)


def rollback(root):
    root = Path(root).expanduser().resolve()
    state = _read_state(root)
    if state['previous'] is None:
        raise ValueError('no previous installation to roll back to')
    directory = _validate_install(root, state['previous'])
    _write_json(root / 'state.json', {'current': state['previous'], 'previous': state['current']})
    return _executable(directory / 'venv')


def status(root):
    root = Path(root).expanduser().resolve()
    state = _read_state(root)
    if state['current'] is None:
        raise ValueError('no current installation')
    return _executable(_validate_install(root, state['current']) / 'venv')


def _handle(args):
    try:
        if args.operation in ('install', 'update'):
            path = install(args.root, args.wheel, args.revision, args.operation == 'update')
        elif args.operation == 'rollback':
            path = rollback(args.root)
        else:
            path = status(args.root)
        print(path)
        return 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, subprocess.CalledProcessError) as error:
        print(f'distribution: {error}', file=sys.stderr)
        return 1


def add_parser(subparsers):
    parser = subparsers.add_parser('distribution', help='manage verified local installations')
    commands = parser.add_subparsers(dest='operation', required=True)
    for name in ('install', 'update', 'rollback', 'status'):
        command = commands.add_parser(name)
        command.add_argument('--root', required=True, help='private installation directory')
        if name in ('install', 'update'):
            command.add_argument('wheel', type=Path, help='local attested Workbench wheel')
            command.add_argument('--revision', required=True, help='trusted full main-branch commit SHA')
        command.set_defaults(handler=_handle)
    return parser
