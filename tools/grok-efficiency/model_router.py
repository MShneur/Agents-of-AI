#!/usr/bin/env python3
"""Offline, side-effect-free model selection. Does not invoke providers or spend quota.

Inputs MUST come from a trusted host capability/quota manifest; model-authored
manifests are untrusted. Provider free status and quota must be rechecked by the
host's actual pre-dispatch guard. Routing decisions are not dispatch permissions.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

ALLOWED_SURFACES = frozenset({'free_swarm', 'cursor_auto', 'cursor_fixed', 'grok_bot', 'xai_api'})
BILLING = frozenset({'zero_cost', 'capped_included', 'weekly_pool', 'prepaid', 'unknown'})
TASK_LEVELS = frozenset({'low', 'medium', 'high'})
DATA_CLASSES = frozenset({'public', 'internal', 'restricted'})
CODE_OPERATIONS = frozenset({'arithmetic', 'schema_validate', 'hash', 'diff', 'sort', 'deduplicate'})

def _datetime(value):
    if not isinstance(value, str):
        raise ValueError('verification time must be an RFC3339 string')
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('verification time must include timezone')
    return dt.astimezone(timezone.utc)

def _yes(value):
    return value is True

def select(task, manifest, *, now=None):
    """Return a single proposal; never call a provider, mutate state, or fallback automatically."""
    if not isinstance(task, dict) or not isinstance(manifest, dict):
        raise ValueError('task and manifest must be objects')
    for field in ('task_id', 'runtime_surface'):
        if not isinstance(task.get(field), str) or not task[field].strip():
            raise ValueError(f'missing {field}')
    difficulty = task.get('difficulty')
    data_class = task.get('data_class')
    if difficulty not in TASK_LEVELS or data_class not in DATA_CLASSES:
        raise ValueError('unsupported difficulty or data_class')
    quality_floor = task.get('quality_floor')
    if type(quality_floor) not in (float, int) or not 0 <= quality_floor <= 1:
        raise ValueError('quality_floor must be numeric in 0..1')
    requirements = task.get('required_capabilities', [])
    if not isinstance(requirements, list) or any(not isinstance(x, str) for x in requirements):
        raise ValueError('required_capabilities must be an array of strings')
    if task.get('operation') in CODE_OPERATIONS and _yes(task.get('deterministic')):
        return {'decision': 'LOCAL_CODE', 'task_id': task['task_id'], 'executor': 'host_allowlisted_code', 'model_calls': 0, 'dispatched': False}
    routes = manifest.get('routes')
    if not isinstance(routes, list):
        raise ValueError('routes must be an array')
    seen = set()
    eligible = []
    rejected = {}
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError('now must be timezone-aware')
    for route in routes:
        if not isinstance(route, dict) or not isinstance(route.get('id'), str) or not route['id'] or route['id'] in seen:
            raise ValueError('each route needs a unique nonempty ID')
        rid = route['id']
        seen.add(rid)
        reason = None
        surface, billing = route.get('surface'), route.get('billing_class')
        if surface not in ALLOWED_SURFACES or billing not in BILLING:
            reason = 'UNRECOGNIZED_ROUTE_OR_BILLING'
        elif not _yes(route.get('available')) or not _yes(route.get('owner_authorized')):
            reason = 'NOT_AVAILABLE_OR_APPROVED'
        else:
            try:
                until = _datetime(route.get('verified_until'))
            except (ValueError, TypeError):
                reason = 'UNVERIFIED_OR_STALE'
            else:
                if until <= now:
                    reason = 'UNVERIFIED_OR_STALE'
        if reason is None and task['runtime_surface'] not in route.get('runtime_surfaces', []):
            reason = 'HOST_CAPABILITY_MISSING'
        if reason is None and not set(requirements).issubset(set(route.get('capabilities', []))):
            reason = 'CAPABILITY_MISMATCH'
        if reason is None and data_class not in route.get('approved_data_classes', []):
            reason = 'DATA_EGRESS_NOT_APPROVED'
        if reason is None and surface == 'free_swarm' and (not _yes(task.get('external_egress_authorized')) or not _yes(route.get('host_dispatch_guard'))):
            reason = 'FREE_SWARM_EGRESS_OR_GUARD_MISSING'
        if reason is None and surface in {'xai_api', 'cursor_fixed', 'cursor_auto'} and data_class != 'public' and not _yes(task.get('external_egress_authorized')):
            reason = 'EXTERNAL_EGRESS_NOT_AUTHORIZED'
        if reason is None and (not _yes(route.get('evaluated')) or type(route.get('quality_score')) not in (int, float) or not 0 <= route['quality_score'] <= 1 or route['quality_score'] < quality_floor):
            reason = 'QUALITY_FLOOR_NOT_MET'
        if reason is None and (type(route.get('quota_remaining')) is not int or route['quota_remaining'] <= 0):
            reason = 'QUOTA_UNAVAILABLE'
        if reason is None and billing in {'zero_cost', 'capped_included'} and (not _yes(route.get('no_out_of_pocket')) or not _yes(route.get('host_dispatch_guard'))):
            reason = 'NO_COST_GUARD_MISSING'
        if reason is None and billing == 'capped_included' and not _yes(route.get('hard_credit_cap')):
            reason = 'INCLUDED_CREDIT_NOT_HARD_CAPPED'
        if reason is None and billing == 'weekly_pool' and not _yes(task.get('weekly_pool_authorized')):
            reason = 'WEEKLY_POOL_NOT_AUTHORIZED'
        if reason is None and billing == 'prepaid' and not _yes(task.get('paid_credit_authorized')):
            reason = 'PREPAID_SPEND_NOT_AUTHORIZED'
        if reason is None and billing == 'unknown':
            reason = 'UNKNOWN_BILLING'
        if reason is None and surface == 'cursor_auto':
            mode = route.get('auto_mode')
            if not _yes(route.get('router_exposed')) or mode not in ('cost', 'balanced', 'intelligence'):
                reason = 'CURSOR_AUTO_NOT_EXPOSED'
            elif mode in ('balanced', 'intelligence') and not _yes(task.get('paid_credit_authorized')):
                # Some team routes can select third-party models. No silent prepaid debit.
                reason = 'CURSOR_AUTO_MAY_BILL_PREPAID'
            elif mode == 'cost' and billing != 'weekly_pool':
                reason = 'CURSOR_COST_POOL_MISMATCH'
        if reason:
            rejected[rid] = reason
            continue
        tier = {'zero_cost': 0, 'capped_included': 0, 'weekly_pool': 1, 'prepaid': 2}[billing]
        # Among eligible routes, avoid expensive pool first; preserve quality floor.
        # Higher-quality high-difficulty tasks prefer stronger verified score.
        quality_order = -float(route['quality_score']) if difficulty == 'high' else float(route['quality_score'])
        latency = route.get('estimated_latency_ms', 10**12)
        if type(latency) not in (int, float) or latency < 0:
            latency = 10**12
        eligible.append(((tier, quality_order, latency, rid), route))
    if not eligible:
        return {'decision': 'HOLD_NO_ELIGIBLE_ROUTE', 'task_id': task['task_id'], 'rejections': rejected, 'model_calls': 0, 'dispatched': False}
    eligible.sort(key=lambda item: item[0])
    choice = eligible[0][1]
    result = {
        'decision': 'ROUTE_PROPOSED', 'task_id': task['task_id'],
        'route_id': choice['id'], 'surface': choice['surface'],
        'billing_class': choice['billing_class'],
        'model_calls': 0, 'dispatched': False,
        'execution_contract': 'Host MUST revalidate admission, fresh quota, pricing, egress and approvals before dispatch; persist stable request ID; no implicit fallback.',
        'verification_required': True,
        'rejections': rejected,
    }
    if choice['surface'] == 'cursor_auto':
        result['cursor_auto'] = {'mode': choice['auto_mode'], 'sdk_model_id': 'auto-smart', 'optimize_for': choice['auto_mode']}
    if choice['surface'] == 'free_swarm':
        result['swarm_policy'] = {'default_workers': 1, 'provider_wide_only_on_explicit_request': True, 'candidate_manifest_is_not_permission': True}
    return result

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task-file', required=True)
    parser.add_argument('--manifest-file', required=True)
    args = parser.parse_args(argv)
    try:
        task = json.loads(Path(args.task_file).read_text(encoding='utf-8'))
        manifest = json.loads(Path(args.manifest_file).read_text(encoding='utf-8'))
        result = select(task, manifest)
        print(json.dumps(result, sort_keys=True, separators=(',', ':')))
        return 0 if result['decision'] != 'HOLD_NO_ELIGIBLE_ROUTE' else 3
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({'decision': 'INVALID_INPUT', 'error_type': type(exc).__name__}), file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
