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
AUTO_MODES = frozenset({'cost', 'balanced', 'intelligence'})
TIER = {'zero_cost': 0, 'capped_included': 0, 'weekly_pool': 1, 'prepaid': 2}

def _datetime(value):
    if not isinstance(value, str):
        raise ValueError('verification time must be an RFC3339 string')
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('verification time must include timezone')
    return dt.astimezone(timezone.utc)

def _yes(value):
    return value is True

def _str_list(value, field):
    if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
        raise ValueError(f'{field} must be an array of strings')
    return value

def _reject_reason(task, route, now, requirements, data_class):
    surface, billing = route.get('surface'), route.get('billing_class')
    if surface not in ALLOWED_SURFACES or billing not in BILLING:
        return 'UNRECOGNIZED_ROUTE_OR_BILLING'
    if not _yes(route.get('available')) or not _yes(route.get('owner_authorized')):
        return 'NOT_AVAILABLE_OR_APPROVED'
    try:
        until = _datetime(route.get('verified_until'))
    except (ValueError, TypeError):
        return 'UNVERIFIED_OR_STALE'
    if until <= now:
        return 'UNVERIFIED_OR_STALE'
    if task['runtime_surface'] not in _str_list(route.get('runtime_surfaces', []), 'runtime_surfaces'):
        return 'HOST_CAPABILITY_MISSING'
    if not set(requirements).issubset(_str_list(route.get('capabilities', []), 'capabilities')):
        return 'CAPABILITY_MISMATCH'
    if data_class not in _str_list(route.get('approved_data_classes', []), 'approved_data_classes'):
        return 'DATA_EGRESS_NOT_APPROVED'
    if surface == 'free_swarm' and (not _yes(task.get('external_egress_authorized')) or not _yes(route.get('host_dispatch_guard'))):
        return 'FREE_SWARM_EGRESS_OR_GUARD_MISSING'
    if surface in {'xai_api', 'cursor_fixed', 'cursor_auto'} and data_class != 'public' and not _yes(task.get('external_egress_authorized')):
        return 'EXTERNAL_EGRESS_NOT_AUTHORIZED'
    score = route.get('quality_score')
    if not _yes(route.get('evaluated')) or type(score) not in (int, float) or not 0 <= score <= 1 or score < task['quality_floor']:
        return 'QUALITY_FLOOR_NOT_MET'
    if type(route.get('quota_remaining')) is not int or route['quota_remaining'] <= 0:
        return 'QUOTA_UNAVAILABLE'
    if billing in {'zero_cost', 'capped_included'} and (not _yes(route.get('no_out_of_pocket')) or not _yes(route.get('host_dispatch_guard'))):
        return 'NO_COST_GUARD_MISSING'
    if billing == 'capped_included' and not _yes(route.get('hard_credit_cap')):
        return 'INCLUDED_CREDIT_NOT_HARD_CAPPED'
    if billing == 'weekly_pool' and not _yes(task.get('weekly_pool_authorized')):
        return 'WEEKLY_POOL_NOT_AUTHORIZED'
    if billing == 'prepaid' and not _yes(task.get('paid_credit_authorized')):
        return 'PREPAID_SPEND_NOT_AUTHORIZED'
    if billing == 'unknown':
        return 'UNKNOWN_BILLING'
    if surface == 'cursor_auto':
        mode = route.get('auto_mode')
        if not _yes(route.get('router_exposed')) or mode not in AUTO_MODES:
            return 'CURSOR_AUTO_NOT_EXPOSED'
        if mode in ('balanced', 'intelligence') and not _yes(task.get('paid_credit_authorized')):
            # Some team routes can select third-party models. No silent prepaid debit.
            return 'CURSOR_AUTO_MAY_BILL_PREPAID'
        if mode == 'cost' and billing != 'weekly_pool':
            return 'CURSOR_COST_POOL_MISMATCH'
    return None

def _sort_key(route, difficulty):
    latency = route.get('estimated_latency_ms', 10**12)
    if type(latency) not in (int, float) or latency < 0:
        latency = 10**12
    # Cost tier first. Within a tier: high-difficulty prefers the highest
    # verified score; low/medium prefers the lowest score that still meets
    # the quality floor (cheapest adequate model), then lower latency, then id.
    quality_order = -float(route['quality_score']) if difficulty == 'high' else float(route['quality_score'])
    return (TIER[route['billing_class']], quality_order, latency, route['id'])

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
    requirements = _str_list(task.get('required_capabilities', []), 'required_capabilities')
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
        reason = _reject_reason(task, route, now, requirements, data_class)
        if reason:
            rejected[rid] = reason
            continue
        eligible.append((_sort_key(route, difficulty), route))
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

def _error_payload(exc):
    message = str(exc).strip().replace('\n', ' ')
    if len(message) > 200:
        message = message[:197] + '...'
    payload = {'decision': 'INVALID_INPUT', 'error_type': type(exc).__name__}
    if message:
        payload['error'] = message
    return payload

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
        print(json.dumps(_error_payload(exc), sort_keys=True, separators=(',', ':')), file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
