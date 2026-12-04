"""Run inline from the run 2 folder at 2026-12-04T16:58Z, kept here as run: the reads with six slow eigenvalues and |Im|
between 0.05 and 0.5 b_g, by verdict under each rule; and spread and mirror against |Im| by stage."""
import json, numpy as np
R = json.load(open('tier1_results.json'))
reads = [r for r in R['alone'] + R['together'] if r['spec']['kind'] != 'krein']
def v(x):
    if x['admitted']: return 'admitted'
    w = x['why']
    k = 'rank' if w.startswith('rank') else 'class' if 'off the real axis' in w else 'mirror' if 'not mirrored' in w else 'other'
    return f"{x.get('stage')}:{k}"
print('reads with six slow and |Im| between 0.05 and 0.5 b_g, by stage kind:')
sel = [r for r in reads if r['triple']['count'] == 6 and 0.05 <= r['triple'].get('im_max_bg', 0) <= 0.5]
for r in sorted(sel, key=lambda r: r['triple']['im_max_bg']):
    t = r['triple']
    print(f"  {r['spec']['label']:42s} Im {t['im_max_bg']:.3f} spread {t['spread_bg']:.3g} mirror {t['mirror_bg']:.3g} | M {v(r['m8.20'])} | a {v(r['a'])}")
from collections import Counter
print('  (a):', Counter(v(r['a']) for r in sel), 'M8.20:', Counter(v(r['m8.20']) for r in sel), 'n', len(sel))
sel2 = [r for r in sel if r['spec']['kind'] in ('drift', 'together') and r['spec'].get('set') != 'together3']
print('  drift-driven only (drift alone, T1, T2): (a):', Counter(v(r['a']) for r in sel2), 'n', len(sel2))
for kind in ('drift', 'frame', 'cubic'):
    rs = [r for r in reads if r['spec']['kind'] == kind and r['triple']['count'] == 6 and r['triple'].get('im_max_bg', 0) > 1e-3 and 'spread_bg' in r['triple']]
    q = np.array([r['triple']['spread_bg'] / r['triple']['im_max_bg'] for r in rs])
    m = np.array([r['triple']['mirror_bg'] / r['triple']['im_max_bg'] for r in rs])
    print(f"{kind}: {len(rs)} reads with |Im| > 1e-3 b_g: spread/|Im| median {np.median(q):.3g} range {q.min():.3g} to {q.max():.3g}; mirror/|Im| median {np.median(m):.3g}")
