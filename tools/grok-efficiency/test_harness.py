"""Offline tests; no xAI account, network, or model invocation required."""
import tempfile
import unittest
from pathlib import Path
from harness import claim, connect, ingest, recover, settle, status, validate_event

BASE = {'scope': 'example-tenant', 'source': 'permitted-feed', 'subject': 'item-1', 'event_id': 'e1', 'fields': {'price': 100, 'status': 'open'}}

class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = connect(str(Path(self.temp.name) / 'queue.sqlite'))
    def tearDown(self):
        self.db.close()
        self.temp.cleanup()
    def test_refused_source_precedes_all_writes(self):
        r = ingest(self.db, BASE, {'other-feed'}, 100)
        self.assertEqual(r['decision'], 'REFUSED_SOURCE')
        self.assertEqual(status(self.db)['jobs'], {})
    def test_change_gate_ack_and_dedup(self):
        self.assertEqual(ingest(self.db, BASE, {'permitted-feed'}, 100)['decision'], 'QUEUED')
        self.assertEqual(ingest(self.db, BASE, {'permitted-feed'}, 100)['decision'], 'DUPLICATE_EVENT')
        changed_id = dict(BASE, event_id='e2')
        self.assertEqual(ingest(self.db, changed_id, {'permitted-feed'}, 101)['decision'], 'ALREADY_QUEUED')
        item = claim(self.db, now=102)
        self.assertEqual(item['decision'], 'CLAIMED')
        self.assertEqual(claim(self.db, now=103)['decision'], 'EMPTY')
        self.assertEqual(settle(self.db, item['job_id'], 'wrong', True, now=103)['decision'], 'STALE_OR_INVALID_LEASE')
        self.assertEqual(settle(self.db, item['job_id'], item['lease_token'], True, now=103)['decision'], 'ACKED')
        self.assertEqual(ingest(self.db, changed_id, {'permitted-feed'}, 104)['decision'], 'UNCHANGED')
        next_event = dict(BASE, event_id='e3', fields={'price': 80, 'status': 'open'})
        self.assertEqual(ingest(self.db, next_event, {'permitted-feed'}, 105)['decision'], 'QUEUED')
        self.assertEqual(status(self.db)['baselines'], 1)
    def test_same_subject_claims_are_serialized(self):
        ingest(self.db, BASE, {'permitted-feed'}, 100)
        later = dict(BASE, event_id='e2', fields={'price': 80, 'status': 'open'})
        ingest(self.db, later, {'permitted-feed'}, 101)
        one = claim(self.db, now=102)
        self.assertEqual(one['event_id'], 'e1')
        self.assertEqual(claim(self.db, now=103)['decision'], 'EMPTY')
        self.assertEqual(settle(self.db, one['job_id'], one['lease_token'], True, now=104)['decision'], 'ACKED')
        two = claim(self.db, now=105)
        self.assertEqual(two['event_id'], 'e2')
        self.assertEqual(settle(self.db, two['job_id'], two['lease_token'], True, now=106)['decision'], 'ACKED')
        self.assertEqual(ingest(self.db, dict(BASE, event_id='e3'), {'permitted-feed'}, 107)['decision'], 'QUEUED')
    def test_fail_does_not_advance_baseline(self):
        ingest(self.db, BASE, {'permitted-feed'}, 100)
        item = claim(self.db, now=101)
        self.assertEqual(settle(self.db, item['job_id'], item['lease_token'], False, now=102)['decision'], 'FAILED')
        self.assertEqual(status(self.db)['baselines'], 0)
        self.assertEqual(ingest(self.db, dict(BASE, event_id='e2'), {'permitted-feed'}, 103)['decision'], 'QUEUED')
    def test_expired_lease_is_reclaimable(self):
        ingest(self.db, BASE, {'permitted-feed'}, 100)
        first = claim(self.db, lease_seconds=2, now=101)
        self.assertEqual(claim(self.db, now=104)['decision'], 'RECOVERY_REQUIRED')
        self.assertEqual(recover(self.db, first['job_id'], False, now=104)['decision'], 'RECONCILIATION_REQUIRED')
        self.assertEqual(recover(self.db, first['job_id'], True, now=104)['decision'], 'RECOVERED')
        second = claim(self.db, now=104)
        self.assertEqual(first['job_id'], second['job_id'])
        self.assertNotEqual(first['lease_token'], second['lease_token'])
        self.assertEqual(settle(self.db, first['job_id'], first['lease_token'], True, now=104)['decision'], 'STALE_OR_INVALID_LEASE')
        self.assertEqual(settle(self.db, second['job_id'], second['lease_token'], True, now=105)['decision'], 'ACKED')
    def test_validates_minimum_payload(self):
        with self.assertRaises(ValueError):
            validate_event(dict(BASE, fields={}))
        with self.assertRaises(ValueError):
            validate_event(dict(BASE, scope=''))

if __name__ == '__main__':
    unittest.main()