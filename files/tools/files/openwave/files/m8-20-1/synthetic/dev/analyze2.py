"""Read a Tier 1 run's JSON whole: every read's line, the extra slow eigenvalues, the ladders, and run 1's unchanged
stages against run 2's. Usage: python3 -I -B analyze2.py <run2 json> <run1 json>"""
import json
import sys

import numpy as np

r2 = json.load(open(sys.argv[1]))
r1 = json.load(open(sys.argv[2]))
ctx = r2['contexts']


def verdict(x):
    if x['admitted']:
        return f"adm v{x.get('value_bg', float('nan')):.3g}"
    st = x.get('stage', '?')
    why = x['why']
    if why.startswith('rank'):
        why = 'rank ' + why.split()[1]
    elif 'off the real axis' in why:
        why = 'class'
    elif 'not mirrored' in why:
        why = 'mirror'
    elif 'matched by' in why:
        why = 'count'
    return f"REF[{st}] {why}"


def line(r):
    s, t = r['spec'], r['triple']
    f = lambda k: f"{t[k]:.3g}" if k in t else '-'
    return (f"{s['label']:44s} n{t['count']:2d} Im {f('im_max_bg'):>9s} spr {f('spread_bg'):>9s} sh {f('shift_bg'):>9s} "
            f"mir {f('mirror_bg'):>9s} pr {t.get('pairs', '-')} | M {verdict(r['m8.20']):28s} | a {verdict(r['a'])}")


rows = r2['alone'] + r2['together']
reads = [r for r in rows if r['spec']['kind'] != 'krein']
print(len(rows), 'rows,', len(reads), 'reads;', sum(1 for r in reads if r['triple']['count'] != 6), 'with a slow count other than 6')
for r in sorted(reads, key=lambda r: r['spec']['label']):
    print(line(r))
print('--- krein')
for r in rows:
    if r['spec']['kind'] == 'krein':
        print(r['spec']['variant'], {k: r[k] for k in ('m8.20', 'a')}, 'slow', len(r['slow']))
print('--- extra slow eigenvalues')
for r in sorted(reads, key=lambda r: r['spec']['label']):
    if r['triple']['count'] != 6:
        lam = np.array([complex(*z) for z in r['slow']])
        lam = lam[np.argsort(np.abs(lam))]
        print(r['spec']['label'], 'rank', r['rank'], ' '.join(f"{z.real:+.3e}{z.imag:+.2e}j" for z in lam))
print('--- run 1 against run 2 where the forms were not used')
k1 = {r['spec']['label']: r for r in r1['alone'] if r['spec']['kind'] != 'krein'}
same, diff = 0, []
for r in r2['alone']:
    s = r['spec']
    if s['kind'] in ('exact', 'frame', 'planted'):
        a = k1[s['label']]
        if a['slow'] == r['slow'] and a['triple'] == r['triple']:
            same += 1
        else:
            diff.append(s['label'])
print('identical', same, 'different', diff)
print('cases identical:', r1['cases'] == r2['cases'])
print('--- calibration')
for eps, c in r2['calibration'].items():
    print(eps, 'rounding', c['rounding_bg'], 'eta0', c['eta0_chain'], 'dw0', c['dw0_chain'])
    for kind, sc in c['scans'].items():
        print('  ', kind, 'top', sc['top'])
        for x, row in sc['rows'].items():
            print('     ', x, row)
    print('   cubic delta/2:', c['cubic_delta_half'])
print('--- contexts')
for eps, c in ctx.items():
    print(eps, {k: c[k] for k in ('dt', 'nt', 'gamma', 'b', 'kappa_m')}, 'eq', c['step_eq'], 'ne', c['step_ne'])
