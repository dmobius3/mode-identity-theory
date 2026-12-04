"""For TIER1_v1, on the review of TIER1_v0 (2026-12-04): the drift's spread against its distance off the axis, as the
ratio of the medians and as the median of the per-read ratios, at each size and amplitude; the eight drift-driven reads
of the registered order one by one; and the chain's lambda and Omega as the script used them.
Usage: python3 -I -B spread_ratios.py <run 2's tier1_results.json>"""
import json
import sys

import numpy as np

R = json.load(open(sys.argv[1]))
E = 9.1e-5

print('--- the chain: lambda (the member\'s omega squared) and Omega (the slowest frequency of the one-dimensional sector)')
for eps, c in R['contexts'].items():
    om = min(c['omegas'])
    cal = R['calibration'][eps]
    print(f"eps {eps}: lambda {c['lam']:.6f}, Omega {om:.4f}, T {c['duration']:.3f}; "
          f"eta0 {2 * E * float(eps) / c['lam']:.4g} (stored {cal['eta0_chain']:.4g}), "
          f"dw0 {12 * E / (om * c['duration'] ** 2):.4g} (stored {cal['dw0_chain']:.4g}), "
          f"kappa_m {float(eps) / (2 * c['lam'] ** 0.5):.4g} (stored {c['kappa_m']:.4g})")

reads = [r for r in R['alone'] + R['together'] if r['spec']['kind'] != 'krein']
six = lambda r: r['triple']['count'] == 6 and 'im_max_bg' in r['triple'] and 'spread_bg' in r['triple']

print('--- the drift alone, six held: by amplitude and size')
drift = [r for r in reads if r['spec']['kind'] == 'drift' and six(r)]
for eps in sorted({r['spec']['eps'] for r in drift}, reverse=True):
    for eta in sorted({r['spec']['eta'] for r in drift if r['spec']['eps'] == eps}):
        rs = [r for r in drift if r['spec']['eps'] == eps and r['spec']['eta'] == eta]
        im = np.array([r['triple']['im_max_bg'] for r in rs])
        sp = np.array([r['triple']['spread_bg'] for r in rs])
        q = sp / im
        print(f"eps {eps:g} eta {eta:.0e}: n {len(rs)}; |Im| median {np.median(im):.3g}, spread median {np.median(sp):.3g}, "
              f"ratio of medians {np.median(sp) / np.median(im):.3g}; per-read ratios {', '.join(f'{x:.3g}' for x in q)} "
              f"(median {np.median(q):.3g})")
for name, rs in (('all', drift), ('|Im| > 1e-3 b_g (TIER1_v0, In short 2)', [r for r in drift if r['triple']['im_max_bg'] > 1e-3])):
    q = np.array([r['triple']['spread_bg'] / r['triple']['im_max_bg'] for r in rs])
    print(f"drift alone, {name}: n {len(rs)}, median of per-read ratios {np.median(q):.3g}, range {q.min():.3g} to {q.max():.3g}")

def v(x):
    if x['admitted']:
        return 'admitted'
    w = x['why']
    k = 'rank' if w.startswith('rank') else 'class' if 'off the real axis' in w else 'mirror' if 'not mirrored' in w else 'other'
    return f"{x.get('stage')}:{k}"

print('--- the eight drift-driven reads of the registered order (drift alone, T1, T2; six held; |Im| 0.05 to 0.5 b_g)')
sel = [r for r in reads if six(r) and 0.05 <= r['triple']['im_max_bg'] <= 0.5
       and r['spec']['kind'] in ('drift', 'together') and r['spec'].get('set') != 'together3']
q, m = [], []
for r in sorted(sel, key=lambda r: r['triple']['im_max_bg']):
    t = r['triple']
    q.append(t['spread_bg'] / t['im_max_bg'])
    m.append(t['mirror_bg'] / t['im_max_bg'])
    print(f"  {r['spec']['label']:40s} |Im| {t['im_max_bg']:.3f} spread {t['spread_bg']:.3g} mirror {t['mirror_bg']:.3g} "
          f"spread/|Im| {q[-1]:.3g} | M8.20 {v(r['m8.20'])} | (a) {v(r['a'])}")
q, m = np.array(q), np.array(m)
print(f"n {len(sel)}: spread/|Im| median {np.median(q):.3g}, range {q.min():.3g} to {q.max():.3g}; "
      f"mirror/|Im| median {np.median(m):.3g}")
