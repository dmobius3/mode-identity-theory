"""For PETITION_v1, on the reviews of PETITION_v0 (bench, 2026-12-04): reads only, nothing written.

    python3 -I -B petition_v1_reads.py <run 2's tier1_results.json> <MIT's m8-20 folder>

From run 2's JSON: the 22 reads of the registered order (six held, |Im| 0.05 to 0.5 b_g) by source and by verdict under
each line, (a)'s 17 by source, the 8 the drift drove; the together ladders at h0/8, h0/16 and h0/32, their fall and the
ratio of successive differences of the split; the most the fit left off the axis on the exact flows and the equivariant
step. From M8.20's record: the C3 read's time, its fixed inputs, and the costs they imply (INFERRED)."""
import json
import os
import sys
from collections import Counter
from datetime import datetime

R = json.load(open(sys.argv[1], encoding='utf-8'))
M820 = sys.argv[2]
reads = [r for r in R['alone'] + R['together'] if r['spec']['kind'] != 'krein']


def six(r):
    return r['triple']['count'] == 6 and 'im_max_bg' in r['triple']


def verdict(x):
    if x['admitted']:
        return 'admitted'
    w = x['why']
    k = 'rank' if w.startswith('rank') else 'class' if 'off the real axis' in w else 'mirror' if 'not mirrored' in w else 'other'
    return f"{x.get('stage')}:{k}"


def source(s):
    if s['kind'] == 'together':
        return {'together1': 'T1', 'together2': 'T2', 'together3': 'T3'}[s['set']]
    if s['kind'] == 'cubic':
        return f"cubic alone at {s['kappa']:g} kappa_m, delta x {s.get('dfac', 1):g}"
    return {'drift': 'drift alone', 'frame': 'frame alone', 'step_ne': 'contrast step', 'step_eq': 'equivariant step',
            'exact': 'exact', 'planted': 'planted'}[s['kind']]


print('--- the 22: six held, |Im| 0.05 to 0.5 b_g; every planted read listed beside them')
sel = [r for r in reads if six(r) and 0.05 <= r['triple']['im_max_bg'] <= 0.5]
for r in reads:
    if r['spec']['kind'] == 'planted':
        print(f"  planted {r['spec']['label']}: count {r['triple']['count']}, |Im| {r['triple'].get('im_max_bg')}")
for r in sorted(sel, key=lambda r: (source(r['spec']), r['spec']['label'])):
    print(f"  {source(r['spec']):38s} {r['spec']['label']:44s} |Im| {r['triple']['im_max_bg']:.3f} | M8.20 {verdict(r['m8.20'])} | (a) {verdict(r['a'])}")
print('  n', len(sel), 'by source', dict(Counter(source(r['spec']) for r in sel)))
print('  M8.20:', dict(Counter(verdict(r['m8.20']) for r in sel)), '(a):', dict(Counter(verdict(r['a']) for r in sel)))
adm = [r for r in sel if r['a']['admitted']]
print('  (a) admitted', len(adm), 'by source', dict(Counter(source(r['spec']) for r in adm)))
drift8 = [r for r in sel if source(r['spec']) in ('drift alone', 'T1', 'T2')]
print('  drift-driven (drift alone, T1, T2): n', len(drift8), 'M8.20:', dict(Counter(verdict(r['m8.20']) for r in drift8)),
      '(a):', dict(Counter(verdict(r['a']) for r in drift8)))

print('--- the together ladders: |Im| in b_g at h0/8, h0/16, h0/32; fall h0/8 to h0/32; |s8 - s16| / |s16 - s32|')
lad = {}
for r in R['together']:
    s = r['spec']
    lad.setdefault((s['eps'], s['set'], s['seed']), {})[s['f']] = r
for (eps, st, seed), rows in sorted(lad.items(), key=lambda k: (-k[0][0], k[0][1], k[0][2])):
    vals = {}
    for f in (8, 16, 32):
        r = rows.get(f)
        vals[f] = r['triple']['im_max_bg'] if r is not None and six(r) else None
    cells = ', '.join(f"h0/{f} {'rank' if v is None else f'{v:.3g}'}" for f, v in vals.items())
    s8, s16, s32 = vals[8], vals[16], vals[32]
    fall = f"{s8 / s32:.3g}" if None not in (s8, s32) and s32 > 0 else ('inf' if None not in (s8, s32) else '-')
    ratio = f"{abs(s8 - s16) / abs(s16 - s32):.3g}" if None not in (s8, s16, s32) and s16 != s32 else '-'
    ends = '-' if s32 is None else ('below 1e-3' if s32 < 1e-3 else 'at or above 1e-3')
    adm = ', '.join(f"h0/{f} {verdict(rows[f]['a'])}" for f in (1, 8, 16, 32) if f in rows)
    print(f"  eps {eps:g} {st} seed {seed}: {cells}; fall {fall}; successive {ratio}; h0/32 {ends} | (a) {adm}")

print('--- the most the fit left off the axis on exact flows and under the equivariant step, by amplitude')
for kind in ('exact', 'step_eq'):
    for eps in sorted({r['spec']['eps'] for r in reads}, reverse=True):
        v = [r['triple']['im_max_bg'] for r in reads if r['spec']['kind'] == kind and r['spec']['eps'] == eps and six(r)]
        print(f"  {kind} eps {eps:g}: n {len(v)}, max |Im| {max(v):.3g} b_g")

print("--- M8.20's record: C3's read")
log = json.load(open(os.path.join(M820, 'record', 'RUNLOG.json'), encoding='utf-8'))
t = {e['event']: e['t'] for e in log['events'] if e['event'].startswith('read/C3 eps=2 N=16')}
t0, t1 = (datetime.strptime(t[f'read/C3 eps=2 N=16: {k}'], '%Y-%m-%dT%H:%M:%SZ') for k in ('started', 'done'))
sec = (t1 - t0).total_seconds()
F = json.load(open(os.path.join(M820, 'record', 'reads', 'C3_eps2_N16', 'fixed.json'), encoding='utf-8'))
m = len(F['directions'][0][0])
runs, n0 = 2 * F['k'], F['steps'][0]
per_step = sec / (runs * n0)
halvings = sum(2 ** j for j in range(6))
print(f"  started {t0:%H:%M:%S}Z, done {t1:%H:%M:%S}Z: {sec:.0f} s for step 1, {runs} runs of {n0} steps at h0, the fit and the arm")
print(f"  fixed: h0 {F['h0']:.6g}, H0 {F['H0']:.6g}, steps {F['steps']}, every {F['every']}, k {F['k']}; m {m} coefficients per part")
print(f"  at most {per_step * 1e3:.2f} ms per step (everything in the read charged to its steps)")
print(f"  a variant on every halving to h0/32: {halvings} times the h0 read, {halvings * sec / 3600:.2f} h of one core (INFERRED)")
dim = 4 * m
print(f"  the one-step Jacobian by central differences: real dimension {dim}, {2 * dim} steps per step size, "
      f"{6 * 2 * dim} for h0 to h0/32, at most {6 * 2 * dim * per_step:.0f} s, beside step 1 within the read's {sec:.0f} s (INFERRED)")

print('--- the code, as text')
for rel, needle in (('driver.py', 'H0 = max('), ('member.py', 'def to_frame('), ('member.py', "w = carrier_rotation(c0, mean, t) if mode")):
    for i, line in enumerate(open(os.path.join(M820, rel), encoding='utf-8'), 1):
        if needle in line:
            print(f"  {rel}:{i}: {line.strip()}")
