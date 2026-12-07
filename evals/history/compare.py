#!/usr/bin/env python3
"""Compare two metrics.json files from collect.py and print a markdown table.

usage: compare.py BASELINE_METRICS_JSON CURRENT_METRICS_JSON [--scope all|claude|codex] [--all-rows]
"""
from __future__ import annotations

import argparse
import json
import sys

LOWER, HIGHER, NEUTRAL = 'lower', 'higher', 'neutral'

# Intended direction per session metric. Anything not listed is informational.
METRIC_DIRECTION = {
    'pack_files_distinct': LOWER,
    'pack_read_events': LOWER,
    'pack_bytes_read': LOWER,
    'pack_bytes_distinct_current': LOWER,
    'pack_rereads': LOWER,
    'output_tokens': LOWER,
    'input_tokens_uncached': LOWER,
    'cache_read_tokens': LOWER,
    'cache_write_tokens': LOWER,
    'compactions': LOWER,
    'human_questions': LOWER,
    'status_pings': LOWER,
}
FLAG_DIRECTION = {
    'read_tdd_skill': HIGHER,             # implementers should load tdd
    'read_code_review_skill': LOWER,      # reviewers should not need the caller file; zero is the goal
    'compacted': LOWER,
}
TICKET_DIRECTION = {
    'standards_sessions_per_ticket': LOWER,
    'spec_sessions_per_ticket': LOWER,
    'review_sessions_per_ticket': LOWER,
}
# Per-session statistics carry the metric's direction. Totals grow with the number of sessions,
# so they are informational only.
DIRECTED_STATS = ('median', 'p90', 'mean')


def rows(metrics, scope):
    """Yield (key, value, direction) for every comparable number in one metrics.json."""
    for role, g in metrics['groups'][scope].items():
        yield f'{role} / sessions', g['sessions'], NEUTRAL
        for name, d in (g.get('metrics') or {}).items():
            for stat in DIRECTED_STATS:
                if stat in d:
                    yield f'{role} / {name} {stat}', d[stat], METRIC_DIRECTION.get(name, NEUTRAL)
            if 'total' in d:
                yield f'{role} / {name} total', d['total'], NEUTRAL
        for name, f in (g.get('flags') or {}).items():
            yield f'{role} / {name} share', f['share'], FLAG_DIRECTION.get(name, NEUTRAL)
            yield f'{role} / {name} count', f['count'], NEUTRAL
    t = metrics['tickets'][scope]
    yield 'tickets / delivery_tickets', t['delivery_tickets'], NEUTRAL
    for name, d in t.items():
        if isinstance(d, dict):
            for stat in ('median', 'p90', 'max'):
                if stat in d:
                    yield f'tickets / {name} {stat}', d[stat], TICKET_DIRECTION.get(name, NEUTRAL)


def verdict(base, cur, direction):
    if base is None or cur is None:
        return 'n/a'
    if direction == NEUTRAL:
        return 'info'
    if cur == base:
        return 'same'
    better = cur < base if direction == LOWER else cur > base
    return 'better' if better else 'worse'


def change(base, cur):
    if base is None or cur is None:
        return '-'
    diff = cur - base
    text = f'{diff:+,.6g}'
    if base:
        text += f' ({diff / abs(base):+.0%})'
    return text


def fmt(v):
    if v is None:
        return '-'
    return f'{v:,.6g}' if isinstance(v, (int, float)) else str(v)


def compare(baseline, current, scope='all', all_rows=False):
    base = {k: (v, d) for k, v, d in rows(baseline, scope)}
    cur = {k: (v, d) for k, v, d in rows(current, scope)}
    keys = list(base) + [k for k in cur if k not in base]
    out = [f"Baseline {baseline['window']['since']}..{baseline['window']['until']}, "
           f"current {current['window']['since']}..{current['window']['until']}, scope {scope}.", '',
           '| Metric | Better when | Baseline | Current | Change | Verdict |', '|---|---|---|---|---|---|']
    counts = {'better': 0, 'worse': 0}
    for k in keys:
        b = base.get(k, (None, None))[0]
        c = cur.get(k, (None, None))[0]
        direction = (base.get(k) or cur.get(k))[1]
        if direction == NEUTRAL and not all_rows and not k.endswith('/ sessions') and 'delivery_tickets' not in k:
            continue
        v = verdict(b, c, direction)
        counts[v] = counts.get(v, 0) + 1
        out.append(f'| {k} | {direction} | {fmt(b)} | {fmt(c)} | {change(b, c)} | {v} |')
    out += ['', f"Better: {counts['better']}, worse: {counts['worse']}. "
                'Small role samples move medians a lot; check session counts before reading a verdict.']
    return '\n'.join(out) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description='Compare two collect.py metrics.json files.')
    ap.add_argument('baseline')
    ap.add_argument('current')
    ap.add_argument('--scope', default='all', choices=('all', 'claude', 'codex'))
    ap.add_argument('--all-rows', action='store_true', help='also print informational metrics')
    args = ap.parse_args(argv)
    with open(args.baseline) as fh:
        baseline = json.load(fh)
    with open(args.current) as fh:
        current = json.load(fh)
    if baseline.get('schema_version') != current.get('schema_version'):
        print('warning: schema versions differ; some rows may not line up', file=sys.stderr)
    sys.stdout.write(compare(baseline, current, args.scope, args.all_rows))
    return 0


if __name__ == '__main__':
    sys.exit(main())
