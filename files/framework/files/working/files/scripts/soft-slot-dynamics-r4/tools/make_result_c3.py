"""Write paper3_r4/RESULT_c3.md from the run's outputs: every table and figure computed here, nothing typed but words.
Usage: python3 -I -B tools/make_result_c3.py <paper3_r4 folder> [--force]"""
import json, math, hashlib, os, re, sys

P = os.path.abspath(sys.argv[1])
RUN = 'out/run_20261214T184437Z'
D = os.path.join(P, RUN)
R = json.load(open(os.path.join(D, 'reading.json')))
J = json.load(open(os.path.join(D, 'jacobian/summary.json')))
b = R['b']
H = R['terms']['halves']
F = R['falls']
S = {f'{d}_{f}': json.load(open(os.path.join(D, f'set_{d}_{f}.json'))) for d in ('fwd', 'bwd') for f in (1, 2, 4, 8)}
sha = lambda p: hashlib.sha256(open(os.path.join(P, p), 'rb').read()).hexdigest()  # noqa: E731
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def sci(x):
    e = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** e, 1)
    if m >= 10:
        m, e = m / 10, e + 1
    return '%.1f × 10%s' % (m, str(e).translate(SUP))


def bg(x):
    """A range in b_g: three decimals from 0.01 up, else two figures."""
    return '0' if x == 0 else ('%.3f' % x if x >= 0.01 else sci(x))


def num(x):
    """A ratio: one decimal below 10, else whole, with commas."""
    return '%.1f' % x if x < 10 else format(int(round(x)), ',')


def sig2(x):
    """Two significant figures, with commas."""
    return format(int(round(x, 1 - int(math.floor(math.log10(x))))), ',') if x >= 100 else num(x)


def span(a, b, fmt):
    """'a to b', or one figure when they print the same."""
    return fmt(a) if fmt(a) == fmt(b) else '%s to %s' % (fmt(a), fmt(b))


def ratio(h):
    return h['decay']['range_bg'] / h['grow']['range_bg']


STEP = {1: '`h₀`', 2: '`h₀/2`', 4: '`h₀/4`', 8: '`h₀/8`'}
BSTEP = {1: '`−h₀`', 2: '`−h₀/2`', 4: '`−h₀/4`', 8: '`−h₀/8`'}
FIT = {'full': 'all', 'floor': 'first nine tenths'}

# ---- the outcome's figures, checked against the assembly's terms
T = R['terms']
assert T['ladder'] == 'falls' and T['backward'] == 'neither' and T['reversed'] == 'no swap' and R['reading'] is None
assert R['r0']['passed'] and R['r1']['passed'] and not R['missing']
assert sorted(T['counted']) == sorted(f'{d}_{f} {w}' for f in (1, 2, 4, 8) for d, ws in (('fwd', ('fwd', 'rev')), ('bwd', ('bwd',))) for w in ws)
assert all(not c['excluded'] for c in R['controls'].values())
r0 = R['r0']
c1 = max(c['control1'] for c in R['controls'].values())
c7 = max(c['control7'] for c in R['controls'].values())
lad = {k: 1 / T['ladder_ratio'][k] for k in ('full', 'floor')}
rb = {k: ratio(H['bwd_1 bwd'][k]) for k in ('full', 'floor')}
rr = {k: ratio(H['fwd_1 rev'][k]) for k in ('full', 'floor')}
rf = {k: ratio(H['fwd_1 fwd'][k]) for k in ('full', 'floor')}
adm1 = {k: S['fwd_1']['reads']['fwd'][k]['admission']['ok'] for k in ('full', 'floor')}
assert adm1 == {'full': True, 'floor': False}
others = [S[s]['reads'][w][k]['admission']['ok'] for s in S for w in S[s]['reads'] for k in ('full', 'floor')
          if not (s == 'fwd_1' and w == 'fwd' and k == 'floor')]
assert all(others) and len(others) == 23

# ---- what the reads show
hv = {k: F['fwd ' + k]['halvings'] for k in ('full', 'floor')}
fwd_ratios = [ratio(H[f'fwd_{f} fwd'][k]) for f in (1, 2, 4, 8) for k in ('full', 'floor')]
rev_ratios = [ratio(H[f'fwd_{f} rev'][k]) for f in (1, 2, 4, 8) for k in ('full', 'floor')]
bwd_ratios = [ratio(H[f'bwd_{f} bwd'][k]) for f in (1, 2, 4, 8) for k in ('full', 'floor')]
grow18 = {k: F['fwd ' + k]['grow']['1'] / F['fwd ' + k]['grow']['8'] for k in ('full', 'floor')}
bh = [F['bwd ' + k]['halvings'][s][x] for k in ('full', 'floor') for s in ('1->2', '2->4', '4->8') for x in ('grow', 'decay')]
b18 = [F['bwd ' + k][x]['1'] / F['bwd ' + k][x]['8'] for k in ('full', 'floor') for x in ('grow', 'decay')]
fb = {k: F['fwd ' + k]['decay']['1'] / F['bwd ' + k]['decay']['1'] for k in ('full', 'floor')}
assert all(F['bwd ' + k]['decay'][s] > F['bwd ' + k]['grow'][s] for k in ('full', 'floor') for s in '1248')
bwd_max = math.ceil(1000 * max(F['bwd ' + k][x][s] for k in ('full', 'floor') for x in ('grow', 'decay') for s in '1248')) / 1000


def centre(h):
    return (h['grow']['centre'] + h['decay']['centre']) / 2


stc = J['stored_centre'][0]
jac = {s['f']: s for s in J['steps']}
jm = {f: jac[f]['frames']['measured']['centre'] for f in (1, 8)}
cr = {(f, k): (centre(H[f'fwd_{f} fwd'][k]) - stc) / b for f in (1, 8) for k in ('full', 'floor')}
cj = {f: (jm[f] - stc) / b for f in (1, 8)}
cb = {f: (centre(H[f'bwd_{f} bwd']['full']) - stc) / b for f in (1, 2, 4, 8)}
cbh = [cb[f] / cb[2 * f] for f in (1, 2, 4)]
jr = max(max(fr['right_range_bg'], fr['left_range_bg']) for s in J['steps'] for fr in s['frames'].values())
ji = max(fr['im_bg'] for s in J['steps'] for fr in s['frames'].values())
assert all(fr['resolved'] and not fr['detected'] for s in J['steps'] for fr in s['frames'].values())
assert all(s['check']['passed'] for s in J['steps'])

# ---- the run's times, from the job logs
logs = {n: open(os.path.join(D, f'job_{n}.out')).read() for n in ('fwd', 'bwd', 'fwd8', 'bwd8')}
step1 = [float(x) for n in logs for x in re.findall(r'step 1 held \(([\d.]+) s\)', logs[n])]
runs = {m.group(1): float(m.group(2)) for n in logs for m in re.finditer(r'^((?:fwd|bwd)_\d): runs ([\d.]+) s', logs[n], re.M)}
start = re.search(r'start (\S+Z)', logs['fwd']).group(1)
jlog = open(os.path.join(D, 'jacobian/run.out')).read()
jend = re.search(r'end (\S+Z)', jlog).group(1)
jstep1 = float(re.search(r'step 1 held \(([\d.]+) s\)', jlog).group(1))
alog = open(os.path.join(D, 'assemble.out')).read()
astart = re.search(r'start (\S+Z)', alog).group(1)
mins = lambda s: round(s / 60)  # noqa: E731


def hm(t0, t1):
    import datetime as dt
    p = lambda t: dt.datetime.strptime(t, '%Y-%m-%dT%H:%M:%SZ')  # noqa: E731
    s = (p(t1) - p(t0)).total_seconds()
    return '%d h %d min' % (s // 3600, round((s % 3600) / 60))


# ---- tables
def ladder_table():
    rows = ['| Fit | ' + ' | '.join(STEP[f] for f in (1, 2, 4, 8)) + ' |', '|---|---|---|---|---|']
    for k in ('full', 'floor'):
        rows.append(f'| {FIT[k].capitalize()} | ' + ' | '.join(bg(F["fwd " + k]["decay"][str(f)]) for f in (1, 2, 4, 8)) + ' |')
    return '\n'.join(rows)


def back_table():
    rows = ['| Fit, half | ' + ' | '.join(BSTEP[f] for f in (1, 2, 4, 8)) + ' |', '|---|---|---|---|---|']
    for k in ('full', 'floor'):
        for x, name in (('grow', 'forward-growing'), ('decay', 'forward-decaying')):
            rows.append(f'| {FIT[k].capitalize()}, {name} | ' + ' | '.join(bg(F["bwd " + k][x][str(f)]) for f in (1, 2, 4, 8)) + ' |')
    return '\n'.join(rows)


def jac_table():
    rows = ['| Step | Frame | Rotation | `U`, not in `b_g` | Forward-growing half | Forward-decaying half | Largest `\\|Im\\|` | Centre less the stored |',
            '|---|---|---|---|---|---|---|---|']
    names = {'one_step': "the one step's", 'continuum': "the continuum's", 'measured': "the read's measured"}
    for s in J['steps']:
        for n in ('one_step', 'continuum', 'measured'):
            fr = s['frames'][n]
            rows.append(f'| {STEP[s["f"]]} | {names[n]} | {fr["w"]:.6f} | {sci(fr["U"])} | {sci(fr["right_range_bg"])} | '
                        f'{sci(fr["left_range_bg"])} | {bg(fr["im_bg"])} | {("%+.4f" % fr["centre_minus_stored_bg"]).replace("-", "−")} |')
    return '\n'.join(rows)


def every_table():
    rows = ['| Step | Read | Observations | Rank | Admitted | Forward-growing half | Forward-decaying half | Ratio | Mirror |',
            '|---|---|---|---|---|---|---|---|---|']
    for f in (1, 2, 4, 8):
        for d, w, name, st in (('fwd', 'fwd', 'forward', STEP), ('fwd', 'rev', 'reversed order', STEP), ('bwd', 'bwd', 'backward', BSTEP)):
            for k in ('full', 'floor'):
                fr, h = S[f'{d}_{f}']['reads'][w][k], H[f'{d}_{f} {w}'][k]
                rows.append(f'| {st[f]} | {name} | {FIT[k]} | {fr["rank"]} | {"yes" if fr["admission"]["ok"] else "no"} | '
                            f'{bg(h["grow"]["range_bg"])} | {bg(h["decay"]["range_bg"])} | {num(ratio(h))} | '
                            f'{bg(fr["measures"]["mirror"]["in_b_g"])} |')
    return '\n'.join(rows)


hx = lambda p: sha(p)[:8] + '…'  # noqa: E731
text = f"""# R4's stop at C3, read at the member: the result

**Status (2026-12-15):** run once, `{RUN}/`, from {start} to the assembly at {astart}. The scripts were `c3_read.py` and `c3_jacobian.py` at their frozen SHA-256s (`{hx('c3_read.py')}`, `{hx('c3_jacobian.py')}`), under `DESIGN_c3_v3.md` (`{hx('DESIGN_c3_v3.md')}`). The MIT checkout was `7a1ef221`, clean, with every file the scripts read at its pin. Graded as `DESIGN_c3_v3.md` § 4 registered it, by `c3_read.py --assemble`; the terms, the reading and what § 4 reports in every case are in `reading.json`.

## The registered outcome

**No reading: the backward read at `h₀` is neither a swap nor no swap.** The forward ladder falls and the reversed-order fit shows no swap, but read backward, neither half is spread against the other. No row of § 4's table takes that, so the read is reported as it falls.

| Term | All observations | First nine tenths | Value |
|---|---|---|---|
| R0: the record at `h₀`, the six matched | rank {r0['full']['rank']}, the record's {r0['full']['record_rank']}; the six within {bg(r0['full']['largest_bg'])} `b_g` | rank {r0['floor']['rank']}, the record's {r0['floor']['record_rank']}; within {bg(r0['floor']['largest_bg'])} `b_g` | passed, bit for bit |
| R0: the record's pattern | {num(rf['full'])} | {num(rf['floor'])} | held |
| The forward ladder: the forward-decaying half at `h₀/8` against `h₀` | 1/{round(lad['full'])} | 1/{round(lad['floor'])} | falls |
| The backward read at `h₀` | {num(rb['full'])} | {num(rb['floor'])} | neither |
| The reversed-order fit at `h₀` | {num(rr['full'])} | {num(rr['floor'])} | no swap |

In the rows of the pattern, the backward read and the reversed-order fit, each figure is the forward-decaying half's range over the forward-growing half's; the line is 100 either way. R1 passed: run forward over the window at `h₀` and back, the first direction's `+δ` run returned within {sci(R['r1']['rev'])} of `|(q, p)|`, against 10⁻¹⁰.

**The controls.** Every set passed: control 1 at most {sci(c1)}, against 10⁻¹¹, and control 7 at most {sci(c7)}, against 10⁻¹⁰. No run stopped past C-bar, every run finished, and no set was excluded. All 24 fits count, six slow eigenvalues passing the gates with three on each side. The forward read's refit at `h₀` fails its admission against the targets, as the record's refit does; § 4 counts it, and R0 matched it bit for bit. The other 23 fits are admitted.

**§ 2's three questions, in the registered terms:**
1. **The step.** The forward-decaying half's range falls with the step: at `h₀/8` it is 1/{round(lad['full'])} of its range at `h₀` on all the observations and 1/{round(lad['floor'])} on the first nine tenths, against the line of 1/8.
2. **The half.** Read backward, neither half is spread against the other. The forward-decaying half's range is the larger, by {num(rb['full'])} and {num(rb['floor'])} times, against the line of 100.
3. **The fit's direction.** Fitted last observation to first, the forward-decaying half still carries the spread: no swap.

**The run.** Step 1 took {span(min(step1), max(step1), lambda s: str(mins(s)))} minutes in each job, the four at once, against 16 alone. The runs took {mins(runs['fwd_1'])} minutes at `h₀` and {runs['fwd_8'] / 3600:.1f} hours at `h₀/8`. The Jacobian, after the forward job at `h₀/8`, ended at {jend}. In all, {hm(start, astart)}, against the design's 8 to 9 hours (INFERRED there).

## What the reads show

Read after the run. Nothing here changes the outcome. Every figure is from the run's outputs (DERIVED).

1. **The forward fall is uneven.** The forward-decaying half's range, in `b_g`:

{ladder_table()}

   Halving by halving it falls {'%.1f' % hv['full']['1->2']['decay']}, {'%.2f' % hv['full']['2->4']['decay']} and {'%.1f' % hv['full']['4->8']['decay']} times on all the observations, and {'%.1f' % hv['floor']['1->2']['decay']}, {'%.2f' % hv['floor']['2->4']['decay']} and {'%.1f' % hv['floor']['4->8']['decay']} on the first nine tenths: the middle halving leaves it flat in one fit and raises it in the other. At `N = 16` the single halvings ranged 2.2 to 6.8 (§ 1). Over the three halvings it falls {round(lad['full'])} and {round(lad['floor'])} times, against 29 to 66 at `N = 16` and 64 for a fall as `h²`. The 100-times pattern holds at every step: the forward-decaying half's range is {sig2(min(fwd_ratios))} to {sig2(max(fwd_ratios))} times the forward-growing half's forward, and {sig2(min(rev_ratios))} to {sig2(max(rev_ratios))} times in reverse order. The forward-growing half's range falls too, {round(grow18['full'])} and {round(grow18['floor'])} times from `h₀` to `h₀/8`.

2. **Read backward, the triple barely spreads, and both halves fall about as the square of the step.** The ranges, in `b_g`:

{back_table()}

   At `−h₀` the forward-decaying half's range is {round(fb['full'])} and {round(fb['floor'])} times below the forward read's. Each halving divides each half's range by {'%.1f' % min(bh)} to {'%.1f' % max(bh)}, and the three together by {round(min(b18))} to {round(max(b18))}; a fall as `h²` gives 4 and 64. In all eight backward fits the forward-decaying half's range stays the larger, by {num(min(bwd_ratios))} to {num(max(bwd_ratios))} times: the lean does not reverse, where the synthetic drift's did (`RESULT.md`).

3. **On all the observations, the read's centre sits where the Jacobian's does at the read's measured rotation.** At `h₀`, the six's centre, the mean of their `|Re|`, lies {cr[(1, 'full')]:.3f} `b_g` above the stored centre; the Jacobian at the read's measured rotation puts it {cj[1]:.3f} above, {abs(cr[(1, 'full')] - cj[1]):.3f} `b_g` away. At `h₀/8` the read's lies {cr[(8, 'full')]:.3f} above and the Jacobian's {cj[8]:.3f}. On the first nine tenths at `h₀` the read's lies {cr[(1, 'floor')]:.2f} above, {cr[(1, 'floor')] - cj[1]:.2f} from the Jacobian's. Backward, it lies {cb[1]:.2f} above at `−h₀` and {cb[8]:.3f} at `−h₀/8`, divided by {span(min(cbh), max(cbh), lambda x: '%.1f' % x)} at each halving.

4. **At `N = 32`, as at `N = 16`, the step's map at the start holds the triple tight.** The Jacobian resolved the six at `h₀` and `h₀/8` in all three frames. Its check against central differences passed at {sci(jac[1]['check']['rel'])} and {sci(jac[8]['check']['rel'])} of its largest entry, against 10⁻⁶, and none of the six's imaginary parts reached 10 `U`. Its halves' ranges are at most {sci(jr)} `b_g`, and its largest `|Im|` {sci(ji)} `b_g`. The read's fit at `h₀` spreads its forward-decaying half by {bg(F['fwd full']['decay']['1'])} and {bg(F['fwd floor']['decay']['1'])} `b_g`. So the spread is absent from the one-step spectrum at the start and present in the forward trajectory's fit, at `N = 32` as at `N = 16`; the backward trajectory's fit holds both halves within {bwd_max:.3f} `b_g`. The Jacobian's six follow, with the ranges, the largest `|Im|` and the centre less the stored in `b_g`; the rotation and `U` are in the exponents' own units, not divided by `b_g`:

{jac_table()}

## Limits

- **One set of directions, the record's,** as § 5 says.
- **The ladder stops at `h₀/8`.** Its middle halving did not fall. Whether the fall goes on below `h₀/8` is not tested.
- **The table's rows need a spread in the backward read.** Read backward, the triple here carries none at the 100-times line, so no row applies. The rehearsal at `N = 16` gave the same before the run (`tools/dev_c3/rehearsal_n16/`, development output), and the frozen design ran as it stood.
- **The Jacobian is local,** at the start of the runs.

## What follows

§ 4 registers no next step for an outcome outside its rows. The terms stand as they fell: the forward ladder falls by § 4's line, the reversed-order fit at `h₀` shows no swap, and the backward read at `h₀` shows no spread. What comes next is not registered here.

## Every fit

Ranges and the mirror (`readcore.measures`) in `b_g`; the ratio is the forward-decaying half's range over the forward-growing half's. Each set's file holds the fits' eigenvalues and fractions.

{every_table()}
"""
assert '—' not in text and '–' not in text
out = os.path.join(P, 'RESULT_c3.md')
assert not os.path.exists(out) or '--force' in sys.argv
open(out, 'w', encoding='utf-8').write(text)
print(out, len(text.split()), 'words', hashlib.sha256(text.encode()).hexdigest())
