#!/usr/bin/env python3
"""GROK-EFFICIENCY offline pre-model gate. Stdlib only, never calls a model."""
import argparse
import hashlib
import json
import os
import secrets
import sqlite3
import sys
import time
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY,
  scope TEXT NOT NULL, source TEXT NOT NULL, subject TEXT NOT NULL,
  event_id TEXT NOT NULL, fingerprint TEXT NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('pending','leased','done','failed')),
  created INTEGER NOT NULL, lease_until INTEGER, lease_hash TEXT,
  UNIQUE(scope, source, event_id)
);
CREATE INDEX IF NOT EXISTS ix_jobs_queue ON jobs(state, created);
CREATE INDEX IF NOT EXISTS ix_jobs_content ON jobs(scope, source, subject, fingerprint, state);
CREATE INDEX IF NOT EXISTS ix_jobs_lease ON jobs(state, lease_until);
CREATE TABLE IF NOT EXISTS baseline (
  scope TEXT NOT NULL, source TEXT NOT NULL, subject TEXT NOT NULL,
  fingerprint TEXT NOT NULL, updated INTEGER NOT NULL,
  PRIMARY KEY(scope, source, subject)
);
"""

def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()

def compact(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)

def allowed_sources(allow_sources):
    if isinstance(allow_sources, (str, bytes)) or not isinstance(allow_sources, (set, frozenset, list, tuple)):
        raise ValueError('allow_sources must be a list or set of source IDs')
    allowed = set(allow_sources)
    if not allowed or any(not isinstance(item, str) or not item.strip() for item in allowed):
        raise ValueError('allow_sources must be a list or set of nonempty source IDs')
    return allowed

def validate_event(event):
    if not isinstance(event, dict):
        raise ValueError('event must be an object')
    for key in ('scope', 'source', 'subject', 'event_id'):
        value = event.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > 200:
            raise ValueError(f'{key} must be a nonempty string <= 200 chars')
    fields = event.get('fields')
    if not isinstance(fields, dict) or not fields:
        raise ValueError('fields must be a nonempty object of material values')
    if len(compact(fields).encode('utf-8')) > 32768:
        raise ValueError('fields exceed 32 KiB; provide selected material fields')
    return digest(compact(fields))

def connect(db_path):
    db = sqlite3.connect(db_path, timeout=5, isolation_level=None)
    db.execute('PRAGMA busy_timeout=5000')
    db.execute('PRAGMA journal_mode=WAL')
    db.executescript(SCHEMA)
    return db

def ingest(db, event, allow_sources, now=None):
    fp = validate_event(event)
    src = event['source']
    if src not in allowed_sources(allow_sources):
        return {'decision': 'REFUSED_SOURCE', 'model_invocations': 0}
    t = int(time.time() if now is None else now)
    scope, subject, eid = (event[x] for x in ('scope', 'subject', 'event_id'))
    db.execute('BEGIN IMMEDIATE')
    try:
        if db.execute('SELECT 1 FROM jobs WHERE scope=? AND source=? AND event_id=?', (scope, src, eid)).fetchone():
            result = {'decision': 'DUPLICATE_EVENT', 'model_invocations': 0}
        elif db.execute('SELECT 1 FROM baseline WHERE scope=? AND source=? AND subject=? AND fingerprint=?', (scope, src, subject, fp)).fetchone():
            result = {'decision': 'UNCHANGED', 'model_invocations': 0}
        elif db.execute("SELECT 1 FROM jobs WHERE scope=? AND source=? AND subject=? AND fingerprint=? AND state IN ('pending','leased')", (scope, src, subject, fp)).fetchone():
            result = {'decision': 'ALREADY_QUEUED', 'model_invocations': 0}
        else:
            cursor = db.execute('INSERT INTO jobs(scope,source,subject,event_id,fingerprint,state,created) VALUES(?,?,?,?,?,?,?)', (scope, src, subject, eid, fp, 'pending', t))
            result = {'decision': 'QUEUED', 'job_id': cursor.lastrowid, 'model_invocations': 0}
        db.execute('COMMIT')
        return result
    except Exception:
        db.execute('ROLLBACK')
        raise

def claim(db, lease_seconds=300, now=None):
    if not 1 <= lease_seconds <= 3600:
        raise ValueError('lease_seconds must be 1..3600')
    t = int(time.time() if now is None else now)
    db.execute('BEGIN IMMEDIATE')
    try:
        # Surface expired leases before new claims so a busy queue cannot hide
        # work that still needs external reconciliation (GE02).
        stale = db.execute("SELECT id FROM jobs WHERE state='leased' AND lease_until < ? ORDER BY lease_until, id LIMIT 1", (t,)).fetchone()
        if stale:
            db.execute('COMMIT')
            return {'decision': 'RECOVERY_REQUIRED', 'job_id': stale[0], 'model_invocations': 0}
        row = db.execute("SELECT j.id,j.scope,j.source,j.subject,j.event_id,j.fingerprint FROM jobs AS j WHERE j.state='pending' AND NOT EXISTS (SELECT 1 FROM jobs AS a WHERE a.state='leased' AND a.scope=j.scope AND a.source=j.source AND a.subject=j.subject) ORDER BY j.created,j.id LIMIT 1").fetchone()
        if row is None:
            db.execute('COMMIT')
            return {'decision': 'EMPTY', 'model_invocations': 0}
        token = secrets.token_urlsafe(32)
        db.execute("UPDATE jobs SET state='leased',lease_until=?,lease_hash=? WHERE id=?", (t + lease_seconds, digest(token), row[0]))
        db.execute('COMMIT')
        return {'decision': 'CLAIMED', 'job_id': row[0], 'scope': row[1], 'source': row[2], 'subject': row[3], 'event_id': row[4], 'fingerprint': row[5], 'lease_token': token, 'lease_until': t + lease_seconds, 'model_invocations': 0}
    except Exception:
        db.execute('ROLLBACK')
        raise

def settle(db, job_id, token, success, now=None):
    t = int(time.time() if now is None else now)
    db.execute('BEGIN IMMEDIATE')
    try:
        row = db.execute('SELECT scope,source,subject,fingerprint,state,lease_until,lease_hash FROM jobs WHERE id=?', (job_id,)).fetchone()
        if not row or row[4] != 'leased' or row[5] < t or not secrets.compare_digest(row[6] or '', digest(token)):
            db.execute('COMMIT')
            return {'decision': 'STALE_OR_INVALID_LEASE', 'model_invocations': 0}
        if success:
            db.execute('INSERT INTO baseline(scope,source,subject,fingerprint,updated) VALUES(?,?,?,?,?) ON CONFLICT(scope,source,subject) DO UPDATE SET fingerprint=excluded.fingerprint, updated=excluded.updated', (row[0], row[1], row[2], row[3], t))
        db.execute('UPDATE jobs SET state=?,lease_until=NULL,lease_hash=NULL WHERE id=?', ('done' if success else 'failed', job_id))
        db.execute('COMMIT')
        return {'decision': 'ACKED' if success else 'FAILED', 'job_id': job_id, 'model_invocations': 0}
    except Exception:
        db.execute('ROLLBACK')
        raise

def recover(db, job_id, safe_to_replay, now=None):
    if not safe_to_replay:
        return {'decision': 'RECONCILIATION_REQUIRED', 'job_id': job_id, 'model_invocations': 0}
    t = int(time.time() if now is None else now)
    db.execute('BEGIN IMMEDIATE')
    try:
        updated = db.execute("UPDATE jobs SET state='pending',lease_until=NULL,lease_hash=NULL WHERE id=? AND state='leased' AND lease_until < ?", (job_id, t)).rowcount
        db.execute('COMMIT')
        return {'decision': 'RECOVERED' if updated else 'NOT_RECOVERABLE', 'job_id': job_id, 'model_invocations': 0}
    except Exception:
        db.execute('ROLLBACK')
        raise

def status(db):
    return {'jobs': dict(db.execute('SELECT state,COUNT(*) FROM jobs GROUP BY state').fetchall()), 'baselines': db.execute('SELECT COUNT(*) FROM baseline').fetchone()[0], 'model_invocations': 0}

def _error_payload(exc):
    message = str(exc).strip().replace('\n', ' ')
    if len(message) > 200:
        message = message[:197] + '...'
    payload = {'decision': 'ERROR', 'error_type': type(exc).__name__}
    if message:
        payload['error'] = message
    return payload

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', required=True, help='SQLite state path (must be access-controlled)')
    commands = parser.add_subparsers(dest='command', required=True)
    p = commands.add_parser('ingest')
    p.add_argument('--event-file', required=True, help='JSON file containing one admitted event')
    p.add_argument('--allow-source', action='append', required=True, help='Exact source ID; repeat as needed')
    p = commands.add_parser('claim')
    p.add_argument('--lease-seconds', type=int, default=300)
    for verb in ('ack', 'fail'):
        p = commands.add_parser(verb)
        p.add_argument('--job-id', required=True, type=int)
        p.add_argument('--lease-token', required=True)
    p = commands.add_parser('recover')
    p.add_argument('--job-id', type=int, required=True)
    p.add_argument('--reconciled-safe-to-replay', action='store_true')
    commands.add_parser('status')
    args = parser.parse_args(argv)
    db_path = Path(args.db)
    if not db_path.parent.is_dir():
        parser.error('database parent directory must already exist')
    # Prevent read/write by other users for newly created state files.
    old_umask = os.umask(0o077)
    db = None
    try:
        db = connect(db_path)
    finally:
        os.umask(old_umask)
    try:
        if args.command == 'ingest':
            with open(args.event_file, 'r', encoding='utf-8') as handle:
                event = json.load(handle)
            result = ingest(db, event, set(args.allow_source))
        elif args.command == 'claim':
            result = claim(db, args.lease_seconds)
        elif args.command in ('ack', 'fail'):
            result = settle(db, args.job_id, args.lease_token, args.command == 'ack')
        elif args.command == 'recover':
            result = recover(db, args.job_id, args.reconciled_safe_to_replay)
        else:
            result = status(db)
        print(compact(result))
        return 0
    except (ValueError, OSError, json.JSONDecodeError, sqlite3.Error) as exc:
        print(compact(_error_payload(exc)), file=sys.stderr)
        return 2
    finally:
        if db is not None:
            db.close()

if __name__ == '__main__':
    sys.exit(main())
