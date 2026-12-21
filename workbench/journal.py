"""Opt-in immutable workspace observations. Replay never calls live producers."""
from contextlib import closing
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
import sqlite3


def encode(report):
    return json.dumps(report, ensure_ascii=True, sort_keys=True, allow_nan=False, separators=(',', ':'))


def decode(payload, digest):
    if sha256(payload.encode()).hexdigest() != digest:
        raise ValueError('saved observation is corrupt')
    report = json.loads(payload)
    if not isinstance(report, dict) or report.get('schema_version') != 1:
        raise ValueError('unsupported observation schema')
    return report


class Journal:
    def __init__(self, state, workspace):
        self.path = state / 'observations.db'
        self.scope = sha256(os.fsencode(os.path.normcase(workspace.resolve()))).hexdigest()

    def _open(self, mode):
        if self.path.is_symlink():
            raise ValueError('refusing a linked journal')
        return sqlite3.connect(self.path.absolute().as_uri() + '?mode=' + mode, uri=True)

    def record(self, report):
        payload = encode(report)
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with closing(self._open('rwc')) as db, db:
            db.execute('''CREATE TABLE IF NOT EXISTS observations (
                id INTEGER PRIMARY KEY, scope TEXT NOT NULL, observed_at TEXT NOT NULL,
                status TEXT NOT NULL, payload TEXT NOT NULL, digest TEXT NOT NULL)''')
            db.execute('CREATE INDEX IF NOT EXISTS history ON observations(scope, id)')
            return db.execute('''INSERT INTO observations(scope, observed_at, status, payload, digest)
                VALUES (?, ?, ?, ?, ?)''', (self.scope, datetime.now(timezone.utc).isoformat(),
                report['status'], payload, sha256(payload.encode()).hexdigest())).lastrowid

    def history(self):
        if not self.path.exists():
            return []
        with closing(self._open('ro')) as db:
            return db.execute('''SELECT id, observed_at, status FROM observations
                WHERE scope=? ORDER BY id DESC LIMIT 200''', (self.scope,)).fetchall()

    def replay(self, identifier):
        if self.path.exists() and 0 < identifier <= 2**63 - 1:
            with closing(self._open('ro')) as db:
                row = db.execute('SELECT payload, digest FROM observations WHERE scope=? AND id=?',
                                 (self.scope, identifier)).fetchone()
            if row:
                return decode(*row)
        raise ValueError('no such observation in this workspace')
