"""Offline router regression cases. No provider is contacted."""
from datetime import datetime, timezone, timedelta
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from model_router import main, select

NOW = datetime(2026, 11, 30, 10, tzinfo=timezone.utc)
BASE = {'task_id': 'test-1', 'runtime_surface': 'grok_bot', 'difficulty': 'low', 'data_class': 'public', 'quality_floor': 0.8, 'required_capabilities': ['code'], 'external_egress_authorized': True, 'weekly_pool_authorized': True}
def route(id, surface, billing_class='zero_cost', **options):
    base = {'id': id, 'surface': surface, 'billing_class': billing_class, 'available': True,
            'owner_authorized': True, 'verified_until': (NOW + timedelta(hours=1)).isoformat(),
            'runtime_surfaces': ['grok_bot'], 'capabilities': ['code'], 'approved_data_classes': ['public'],
            'evaluated': True, 'quality_score': 0.89, 'quota_remaining': 10,
            'no_out_of_pocket': True, 'host_dispatch_guard': True, 'hard_credit_cap': True,
            'router_exposed': True, 'auto_mode': 'cost'}
    base.update(options)
    return base

class RouterTests(unittest.TestCase):
    def test_verified_free_before_cursor_weekly_pool(self):
        x = [route('cursor','cursor_auto','weekly_pool'), route('pf-sw','free_swarm')]
        r = select(BASE, {'routes': x}, now=NOW)
        self.assertEqual(r['route_id'], 'pf-sw')
        self.assertEqual(r['model_calls'], 0)
        self.assertFalse(r['dispatched'])
        self.assertEqual(r['swarm_policy']['default_workers'], 1)
    def test_cursor_auto_cost_when_no_free_eligible(self):
        x = [route('free-weak','free_swarm', quality_score=0.6),route('cursor','cursor_auto','weekly_pool')]
        r = select(BASE, {'routes': x}, now=NOW)
        self.assertEqual(r['route_id'], 'cursor')
        self.assertEqual(r['cursor_auto']['optimize_for'], 'cost')
    def test_balance_and_intelligence_do_not_silently_use_prepaid(self):
        for mode in ('balanced', 'intelligence'):
            r = select(BASE, {'routes': [route('cursor','cursor_auto','prepaid',auto_mode=mode)]}, now=NOW)
            self.assertEqual(r['decision'], 'HOLD_NO_ELIGIBLE_ROUTE')
            self.assertIn(r['rejections']['cursor'], ('PREPAID_SPEND_NOT_AUTHORIZED','CURSOR_AUTO_MAY_BILL_PREPAID'))
    def test_unknown_or_stale_free_not_used(self):
        x = [route('stale', 'free_swarm', verified_until=(NOW-timedelta(seconds=1)).isoformat()), route('unknown','free_swarm','unknown')]
        r = select(BASE, {'routes': x}, now=NOW)
        self.assertEqual(r['decision'], 'HOLD_NO_ELIGIBLE_ROUTE')
        self.assertEqual(len(r['rejections']), 2)
    def test_internal_source_cannot_egress_without_permission(self):
        t = dict(BASE, data_class='internal',external_egress_authorized=False)
        r = select(t, {'routes':[route('free','free_swarm',approved_data_classes=['public','internal'])]}, now=NOW)
        self.assertEqual(r['decision'], 'HOLD_NO_ELIGIBLE_ROUTE')
    def test_included_credit_requires_hard_cap(self):
        r=select(BASE, {'routes':[route('credit','free_swarm','capped_included',hard_credit_cap=False)]}, now=NOW)
        self.assertEqual(r['rejections']['credit'], 'INCLUDED_CREDIT_NOT_HARD_CAPPED')
    def test_weekly_pool_requires_separate_authorization(self):
        t = dict(BASE, weekly_pool_authorized=False)
        r=select(t, {'routes':[route('cursor','cursor_auto','weekly_pool')]}, now=NOW)
        self.assertEqual(r['decision'], 'HOLD_NO_ELIGIBLE_ROUTE')
    def test_deterministic_goes_to_code_without_model(self):
        t = dict(BASE, operation='hash', deterministic=True)
        r=select(t, {'routes':[]}, now=NOW)
        self.assertEqual(r['decision'], 'LOCAL_CODE')
        self.assertEqual(r['model_calls'], 0)
    def test_high_complexity_prefers_best_verified_quality_within_no_cost(self):
        t=dict(BASE, difficulty='high',quality_floor=0.92)
        r=select(t, {'routes':[route('weak','free_swarm',quality_score=0.89), route('better','free_swarm',quality_score=0.96)]}, now=NOW)
        self.assertEqual(r['route_id'],'better')
    def test_low_complexity_prefers_cheapest_adequate_model(self):
        r=select(BASE, {'routes':[route('stronger','free_swarm',quality_score=0.97), route('adequate','free_swarm',quality_score=0.81)]}, now=NOW)
        self.assertEqual(r['route_id'], 'adequate')
    def test_string_capability_lists_are_invalid_manifests(self):
        with self.assertRaises(ValueError):
            select(BASE, {'routes':[route('bad','free_swarm', capabilities='code')]}, now=NOW)
        with self.assertRaises(ValueError):
            select(BASE, {'routes':[route('bad','free_swarm', runtime_surfaces='grok_bot')]}, now=NOW)
    def test_free_provider_without_host_gate_is_held(self):
        r=select(BASE, {'routes':[route('missing-guard','free_swarm',host_dispatch_guard=False)]}, now=NOW)
        self.assertEqual(r['decision'], 'HOLD_NO_ELIGIBLE_ROUTE')
    def test_grok_chat_does_not_assume_cursor_downstream(self):
        t=dict(BASE, runtime_surface='grok_chat')
        r=select(t, {'routes':[route('cursor','cursor_auto','weekly_pool')]}, now=NOW)
        self.assertEqual(r['decision'], 'HOLD_NO_ELIGIBLE_ROUTE')
    def test_invalid_manifest_rejected(self):
        with self.assertRaises(ValueError):
            select(BASE, {'routes':[route('x','free_swarm'),route('x','free_swarm')]}, now=NOW)
        with self.assertRaises(ValueError):
            select(dict(BASE, quality_floor='0.8'), {'routes':[]}, now=NOW)
    def test_cli_invalid_input_includes_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            task = root / 'task.json'
            manifest = root / 'routes.json'
            task.write_text(json.dumps(dict(BASE, quality_floor='0.8')), encoding='utf-8')
            manifest.write_text(json.dumps({'routes': []}), encoding='utf-8')
            buf = StringIO()
            old = sys.stderr
            try:
                sys.stderr = buf
                code = main(['--task-file', str(task), '--manifest-file', str(manifest)])
            finally:
                sys.stderr = old
            self.assertEqual(code, 2)
            payload = json.loads(buf.getvalue())
            self.assertEqual(payload['decision'], 'INVALID_INPUT')
            self.assertEqual(payload['error_type'], 'ValueError')
            self.assertIn('quality_floor', payload['error'])

if __name__ == '__main__':
    unittest.main()
