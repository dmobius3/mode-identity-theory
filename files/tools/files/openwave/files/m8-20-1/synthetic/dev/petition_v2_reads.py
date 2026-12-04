"""For PETITION_v2, on the reviews of PETITION_v1 (bench, 2026-12-04): reads only, nothing written.

    python3 -I -B petition_v2_reads.py <run 2's tier1_results.json>

From run 2's JSON, every together ladder at both amplitudes: the triple's split (its largest distance from the real axis)
and its floor (the change of the triple's centre when the fit uses the first nine tenths of the observations, as
tier1.judge stores it under each line) at h0, h0/8, h0/16 and h0/32, in b_g; the fall from h0/8 to h0/32; and the
verdict under the criterion as PETITION_v1 wrote it and with the floor clause added (falls if s8/s32 >= 8, or s32 below
1e-3 b_g, or s32 below the triple's floor at h0/32 where that is larger), each with whether the floor at h0/32 is within
a tenth of b_g, the terms' step 8 line for a Resolved group."""
import json
import sys

R = json.load(open(sys.argv[1], encoding='utf-8'))


def six(r):
    return r['triple']['count'] == 6 and 'im_max_bg' in r['triple']


def cell(r):
    if r is None:
        return None, None, 'absent'
    s = r['triple']['im_max_bg'] if six(r) else None
    a = r['a']
    fl = a.get('floor_bg')
    v = 'admitted' if a['admitted'] else f"{a.get('stage')}: {a['why'][:60]}"
    return s, fl, v


lad = {}
for r in R['together']:
    s = r['spec']
    lad.setdefault((s['eps'], s['set'], s['seed']), {})[s['f']] = r

print('--- together ladders: split | floor (b_g) under (a), at h0, h0/8, h0/16, h0/32')
for (eps, st, seed), rows in sorted(lad.items(), key=lambda k: (-k[0][0], k[0][1], k[0][2])):
    cells = {f: cell(rows.get(f)) for f in (1, 8, 16, 32)}
    print(f"  eps {eps:g} {st} seed {seed}")
    for f, (s, fl, v) in cells.items():
        ss = '-' if s is None else f'{s:.3g}'
        ff = '-' if fl is None else f'{fl:.3g}'
        print(f"    h0/{f}: split {ss}, floor {ff}, (a) {v}")
    s8, s32, fl32 = cells[8][0], cells[32][0], cells[32][1]
    if s8 is None or s32 is None:
        print('    criterion: not judged, a split missing at h0/8 or h0/32')
        continue
    v1 = s32 < 1e-3 or s8 / s32 >= 8
    v2 = v1 or (fl32 is not None and s32 < fl32)
    res = '-' if fl32 is None else ('within' if fl32 <= 0.1 else 'beyond')
    fall = f'{s8 / s32:.3g}' if s32 > 0 else 'inf'
    print(f"    fall {fall}; v1 criterion {'falls' if v1 else 'does not fall'}; "
          f"with the floor clause {'falls' if v2 else 'does not fall'}; floor at h0/32 {res} a tenth of b_g")

print("--- the drift alone: the triple's spread over its split, by direction seed, every amplitude and size")
by = {}
for r in R['alone']:
    s = r['spec']
    if s['kind'] == 'drift' and six(r) and r['triple']['im_max_bg'] > 0:
        by.setdefault(s['seed'], []).append(r['triple']['spread_bg'] / r['triple']['im_max_bg'])
for seed, q in sorted(by.items()):
    print(f"  seed {seed}: {len(q)} reads, {min(q):.4g} to {max(q):.4g}")

print('--- T3 at eps = 2, seed 1: the triple as stored at each step, at full precision')
for f in (8, 16, 32):
    r = lad[(2.0, 'together3', 1)].get(f)
    tr = r['triple']
    print(f"  h0/{f}: count {tr['count']}, |Im| {tr.get('im_max_bg')!r}, rank {r['rank']}")
s = {f: lad[(2.0, 'together3', 1)][f]['triple'].get('im_max_bg') for f in (8, 16, 32)}
print(f"  h0/8 over h0/16 {s[8] / s[16]:.4g}" + (f"; h0/8 over h0/32 {s[8] / s[32]:.4g}" if s[32] else ''))
