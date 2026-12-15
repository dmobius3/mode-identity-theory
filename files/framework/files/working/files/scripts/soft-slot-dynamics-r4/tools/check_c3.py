"""Check DESIGN_c3_v3.md, the final design of the read of C3 at eps = 2, N = 32 with a ladder and a backward read, against its
captured sources. Standard library only, offline, seconds.

Usage: python3 -I -B tools/check_c3.py <folder> [--arms]
Items: 1 form; 2 sources: pins.json, and the N = 16 records against their runs' logged SHA-256s; 3 the record at N = 32;
4 the records at N = 16, the diagnostic reads and the Jacobian; 5 quotations; 6 the code and the read's fixed
parameters; 7 the cost; 8 the rules.
--arms plants defects in copies held in memory and expects each to turn the named item red."""
import sys, os, re, json, math, hashlib, statistics

RUN = 'out/run_20261214T152302Z'
TEXTS = ('DESIGN_c3_v3.md', 'DESIGN_v4.md', 'RESULT.md', 'tools/time_step.out', 'tools/code_unchanged.out')


def load(folder):
    F = {k: open(os.path.join(folder, k), encoding='utf-8').read() for k in TEXTS}
    F['results'] = open(os.path.join(folder, RUN, 'results.json'), 'rb').read()
    sd = os.path.join(folder, 'sources')
    F['sources'] = {f: open(os.path.join(sd, f), 'rb').read() for f in sorted(os.listdir(sd))}
    return F


def sha(b):
    return hashlib.sha256(b).hexdigest()


SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def sci(x, nd=1):
    e = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** e, nd)
    if m >= 10:
        m, e = m / 10, e + 1
    return ('%.' + str(nd) + 'f × 10%s') % (m, str(e).translate(SUP))


def rnd(x):
    return int(math.floor(x + 0.5))


def halves_of(zs):
    r = [z.real for z in zs if z.real > 0]
    l = [z.real for z in zs if z.real < 0]
    ok = len(zs) == 6 and len(r) == 3 and len(l) == 3
    return ok, (max(r) - min(r)) if r else None, (max(l) - min(l)) if l else None


def txt(F, k):
    return F['sources'][k].decode('utf-8')


def checks(F):
    out = []
    add = lambda i, n, c: out.append((i, n, bool(c)))   # noqa: E731
    D, src = F['DESIGN_c3_v3.md'], F['sources']
    # 1 form
    add(1, 'no em or en dash', not re.search('[—–]', D))
    add(1, 'title and status', D.startswith("# R4's stop at C3, read at the member: the ladder and the backward read\n\n**Status (2026-12-14):** design v3, final, after the reviews of v1 and v2 (`ADJUDICATION_c3_v1.md`, `ADJUDICATION_c3_v2.md`). Nothing has run.")
        and 'scores nothing, and files nothing on OpenWave' in D and "M8.20.1's verdict is untouched." in D)
    add(1, 'five sections in order', re.findall(r'^## (\d)\. ', D, re.M) == ['1', '2', '3', '4', '5'])
    # 2 sources
    pins = json.loads(src['pins.json'])
    add(2, 'every captured source at its pin', all(sha(src[k]) == v for k, v in pins.items() if k in src)
        and all(k in pins for k in src if k != 'pins.json'))
    ro = txt(F, 'n16_reads_run.out')
    add(2, "the twelve N = 16 reads at their run's logged SHA-256", all('tasks/%s_f%d.json %s' % (v, f, sha(src['n16_read_%s_f%d.json' % (v, f)])) in ro
                                                                        for v in 'ABC' for f in (1, 2, 4, 8)))
    add(2, "the Jacobian's spectra at its run's logged SHA-256", 'spectra.json %s' % sha(src['n16_jacobian_spectra.json'])[:20] in txt(F, 'n16_jacobian_run.out'))
    # 3 the record at N = 32
    rec = json.loads(src['fits_1_C3_eps2_N32.json'])
    g0 = rec['fits'][0]['groups'][0]['spread']
    bg = g0['value'] / g0['in_b_g']
    rows = []
    for f in rec['fits']:
        ok, gr, de = halves_of([complex(*f['eigenvalues'][i]) for i in f['admitted']])
        rows.append((ok, gr / bg, de / bg, de / gr))
    add(3, 'b_g', abs(bg - 1.9876e-5) < 5e-10 and '`b_g` = 1.9876 × 10⁻⁵' in D)
    add(3, "the record's table", all(r[0] for r in rows) and
        '| All observations | %s `b_g` | %.3f `b_g` | {:,} |'.format(rnd(rows[0][3])) % (sci(rows[0][1]), rows[0][2]) in D and
        '| First nine tenths | %s `b_g` | %.3f `b_g` | {:,} |'.format(rnd(rows[1][3])) % (sci(rows[1][1]), rows[1][2]) in D)
    m = re.search(r'from (\d\d):(\d\d):(\d\d)Z on 2026-12-12 to (\d\d):(\d\d):(\d\d)Z', txt(F, 'm8_20_1_RECORD.md'))
    mins = ((int(m.group(4)) * 3600 + int(m.group(5)) * 60 + int(m.group(6))) - (int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)))) / 60
    add(3, "the record's read time", 'The read took %d minutes, from %s:%s:%sZ to %s:%s:%sZ on 2026-12-12.' % ((int(mins),) + m.groups()) in D)
    # 4 the records at N = 16
    b16 = json.loads(src['n16_read_A_f1.json'])['read']
    H = {}
    for v in 'ABC':
        for f in (1, 2, 4, 8):
            t = json.loads(src['n16_read_%s_f%d.json' % (v, f)])
            for fit in ('fit', 'floor_fit'):
                ok, gr, de = halves_of([complex(*t['read'][fit]['nu'][i]) for i in t['read'][fit]['admitted']])
                H[(v, f, fit)] = (ok, gr, de)
    b = 1.987615979995781e-05
    six = [(v, fit) for v in 'ABC' for fit in ('fit', 'floor_fit')]
    ratios = [H[(v, 1, fit)][2] / H[(v, 1, fit)][1] for v, fit in six]
    falls = [H[(v, 1, fit)][2] / H[(v, 8, fit)][2] for v, fit in six]
    single = [H[(v, a, fit)][2] / H[(v, 2 * a, fit)][2] for v, fit in six for a in (1, 2, 4)]
    add(4, 'every N = 16 fit to h0/8 holds six', all(x[0] for x in H.values()) and b16 is not None)
    add(4, 'the ratio at h0, 60 to 744', 'In the six fits it is %d to %d times the forward-growing half\'s.' % (rnd(min(ratios)), rnd(max(ratios))) in D)
    add(4, 'the fall to h0/8, 29 to 66', 'fell %d to %d times from `h₀` to `h₀/8` in the six fits' % (rnd(min(falls)), rnd(max(falls))) in D
        and min(falls) > 8)
    add(4, 'single halvings 2.2 to 6.8', 'The single halvings ranged %.1f to %.1f.' % (min(single), max(single)) in D)
    ab = max(abs(H[('A', 1, fit)][2] - H[('B', 1, fit)][2]) / H[('A', 1, fit)][2] for fit in ('fit', 'floor_fit'))
    add(4, 'A and B within 0.02 per cent', ab < 2e-4 and 'agree within 0.02 per cent in both fits' in D)
    add(4, 'the remainder estimate', round(100 * ab / 0.75, 2) == 0.02 and 'the remainder\'s contribution at `N = 16` is about 0.02 per cent of the spread' in D)
    n16 = json.loads(src['fits_1_C3_eps2_N16.json'])
    r16 = halves_of([complex(*n16['fits'][0]['eigenvalues'][i]) for i in n16['fits'][0]['admitted']])[2] / b
    add(4, 'the spread along each set of directions', '0.32 `b_g` along A\'s on all the observations, %.2f along C\'s, and %.2f along M8.20.1\'s registered read\'s.'
        % (H[('C', 1, 'fit')][2] / b, r16) in D and abs(H[('A', 1, 'fit')][2] / b - 0.32) < 0.005)
    jac = json.loads(src['n16_jacobian_spectra.json'])
    worst, fs = 0.0, []
    for s in jac:
        fs.append(s['f'])
        for frame in ('read', 'continuum', 'm820'):
            if frame in s:
                zs = [complex(*z) for z in s[frame]['six']]
                ok, gr, de = halves_of([complex(z.real, 0) for z in zs])
                worst = max(worst, gr / b, de / b, max(abs(z.imag) for z in zs) / b)
    add(4, "the Jacobian's triple", fs == [1, 2, 4, 8, 16, 32] and 'spread at most %s `b_g`' % sci(worst) in D)
    Jc = {s['f']: {k: sum(abs(complex(*z).real) for z in s[k]['six']) / 6 for k in ('read', 'continuum', 'm820') if k in s} for s in jac}
    jl = txt(F, 'n16_jacobian_run.out')
    w1 = float(re.search(r'h0/1: w ([0-9.]+)', jl).group(1))
    w820 = float(re.search(r"M8.20's rotation ([0-9.]+)", jl).group(1))
    om = math.sqrt(float(re.search(r'step 1 held \([0-9.]+ s\): lam ([0-9.]+)', jl).group(1)))
    task = {(v, f): json.loads(src['n16_read_%s_f%d.json' % (v, f)]) for v in 'ABC' for f in (1, 8)}
    Rc = {k: sum(abs(complex(*t['read']['fit']['nu'][i]).real) for i in t['read']['fit']['admitted']) / 6 for k, t in task.items()}
    r1, r8 = {'%.5f' % Rc[(v, 1)] for v in 'ABC'}, {'%.5f' % Rc[(v, 8)] for v in 'ABC'}
    gap = {'%.2f' % (100 * (Rc[(v, 1)] - Jc[1]['m820']) / Rc[(v, 1)]) for v in 'ABC'}
    sl = sorted([(Jc[1]['m820'] - Jc[1]['read']) / (w820 - w1), (Jc[1]['m820'] - Jc[1]['continuum']) / (w820 - om),
                 (Jc[1]['continuum'] - Jc[1]['read']) / (om - w1)])
    sl = (sl[0], sl[-1])
    add(4, "the reads turn at M8.20's rotation", all(abs(x - w820) < 1e-11 for v in 'ABC' for x in task[(v, 1)]['rotation']) and abs(w1 - 7.06748) < 5e-6)
    add(4, "the Jacobian's centre in each frame", len(r1) == len(r8) == len(gap) == 1 and
        'by %.2f to %.2f per unit of rotation at `h₀`' % tuple(sl) in D and
        "At `h₀` it is %.5f at the one step's rotation, %.5f at the continuum's and %.5f at the reads', against the reads' %s in each variant: in the reads' own frame the two differ by %s per cent."
        % (Jc[1]['read'], Jc[1]['continuum'], Jc[1]['m820'], r1.pop(), gap.pop()) in D and
        "At `h₀/8` it is %.5f at the one step's rotation and %.5f at the continuum's, against the reads' %s (DERIVED)." % (Jc[8]['read'], Jc[8]['continuum'], r8.pop()) in D)
    add(4, "the frame's rotation alone, in b_g", "the frame's rotation alone moved it %d `b_g`" % rnd((Jc[1]['m820'] - Jc[1]['read']) / b) in D)
    res = json.loads(F['results'])
    fw, rv = [], []
    for r in res['reads']:
        if 'rev' in r['reads'] and 'fwd' in r['reads']:
            for fit in ('full', 'refit'):
                Fw, Rv = r['reads']['fwd'][fit], r['reads']['rev'][fit]
                fw += [x for z, x in zip(Fw['slow'], Fw['fractions']) if complex(*z).real < 0]
                rv += [x for z, x in zip(Rv['slow'], Rv['fractions']) if complex(*z).real > 0]
    recdec = [min(x for i, x in enumerate(f['fractions']) if i in f['admitted'] and complex(*f['eigenvalues'][i]).real < 0) for f in rec['fits']]
    add(4, "the reversed fit's fractions", len(fw) > 0 and len(rv) > 0 and
        "the forward-decaying modes' fractions were %.3f to %.1f forward and %.4f to %.3f in reverse order; the record's smallest, %.4f and %.4f, would fall below the gate's 10⁻³"
        % (min(fw), max(fw), min(rv), max(rv), recdec[0], recdec[1]) in D)
    dec0 = [H[(v, 1, fit)][2] / b for v, fit in six]
    add(4, "the read's decaying range at h0", 'spreads its decaying half by %.2f to %.2f `b_g`' % (min(dec0), max(dec0)) in D)
    add(4, "the synthetic test's ratios", 'The forward-decaying half was at most 180 times the forward-growing half' in D
        and 'is 5.9 to 180 times' in F['RESULT.md'] and '6.2 to 178 times at `η₀`' in F['RESULT.md'] and 'within 2 × 10⁻⁴ `b_g`' in F['RESULT.md'])
    # 5 quotations
    q = [("the next step is a read of C3 itself at `ε = 2`, `N = 32`, with a ladder and a backward read, on MIT's side", F['DESIGN_v4.md']),
         ('Whether the spread belongs to the shorter window, the step or the dynamics is OPEN: the point has no ladder, so the record holds no finer step there.', txt(F, 'm8_20_1_method_note.md')),
         ('no other point read in that development is registered afterwards', txt(F, 'm8_20_1_README.md')),
         ("as the arm's last qualification `R4` is not offered to it again", txt(F, 'm8_20_1_README.md'))]
    add(5, 'each quotation in its source', all(('"%s"' % a) in D and a in s for a, s in q))
    add(5, "control 4's row", '| 4. Reversibility | within 10⁻¹⁰, relative | within 9 × 10⁻¹⁵ | within 6 × 10⁻¹⁵ |' in txt(F, 'm8_20_README.md')
        and '| Control | Line | Verlet | Splitting |' in txt(F, 'm8_20_README.md')
        and "M8.20's control 4 ran the splitting forward and back within 6 × 10⁻¹⁵ against a line of 10⁻¹⁰" in D)
    add(5, "the synthetic test's outcome", "**H is not supported: the drift does not make the pattern at the chain's sizes.**" in F['RESULT.md']
        and 'H is not supported' in D)
    # 6 the code and the fixed parameters
    ta = txt(F, 'timearm.py').split('\n')
    add(6, "timearm.strang's lines 50 to 74", ta[49].startswith('def strang(') and ta[73] == '    return c, v'
        and ta[57].strip() == 'a, b = np.tan(0.5 * phi) / w, -w * np.sin(phi)' and ta[68].strip() == 'v = v - h * cubic(c)'
        and [x.strip() for x in ta[61:64]] == ['c = c + a * v', 'v = v + b * c', 'return c + a * v, v']
        and ta[55].strip() == 'phi = 0.5 * h * w' and '(lines 50 to 74)' in D)
    mbt = txt(F, 'member.py')
    add(6, "member's constants", 'DELTA = 1e-5 ' in mbt and 'HOLD_REL = 1e-10 ' in mbt and '`δ = 10⁻⁵` (`member.DELTA`)' in D and '`HOLD_REL`, 10⁻¹⁰' in D)
    add(6, "the functions named, in member.py and the driver", all('def %s(' % f in mbt for f in ('member_state', 'pair_runs', 'to_frame', 'read', 'step5', 'control1'))
        and "c1 = [('the point', mb.control1(S, c0))]" in txt(F, 'driver.py') and 'def admitted(' in txt(F, 'readcore.py')
        and 'FLOOR_SHARE = 0.9 ' in txt(F, 'readcore.py') and 'cut = [t[:, :max(3, int(share * t.shape[1]))] for t in trajectories]' in txt(F, 'readcore.py')
        and 'def admit(fit, stored' in txt(F, 'readcore.py') and 'centres, members = rc.admit_kept(fit, targets, radius, fits, \'full\')' in mbt
        and 'the first `max(3, ⌊0.9 n⌋)` of the `n`, as `readcore.floor` cuts them' in D
        and 'cbar = 2 * H0 / ((1 - MARGIN ** 2) * S.lam0)' in mbt and 'guarded at C-bar as `member.step5` gives it with `h₀`' in D)
    fx = json.loads(src['fixed_C3_eps2_N32.json'])
    nobs = fx['steps'][0] + 1
    add(6, "the record's fixed parameters", fx['steps'] == [6256] and fx['every'] == [1] and fx['k'] == 3 and len(fx['directions']) == 3
        and math.ceil(fx['duration'] / fx['h0']) == 6256 and '`h₀` = %.6f' % fx['h0'] in D
        and 'the stored duration %.3f rounded up' % fx['duration'] in D and '{:,} observations'.format(nobs) in D and 'The window is 6,256 steps' in D)
    cu = F['tools/code_unchanged.out'].split('\n')
    add(6, 'the code unchanged since the registered run', cu[0].startswith('MIT dfca3565') and ' against 7a1ef221' in cu[0]
        and cu[1].endswith(' same') and cu[2].endswith('*.py: 0 files differ') and all(l.endswith(' same') for l in cu[4:9])
        and all(l.split()[1] == sha(src[os.path.basename(l.split()[0])]) for l in cu[4:9])
        and 'no file of the run\'s code differs (`tools/code_unchanged.out`)' in D)
    rl = txt(F, 'readcore.py').split('\n')
    add(6, "readcore.Fit's share, lines 35 to 41", rl[34].strip().startswith("# each trajectory's start expanded in the modes")
        and 'b = np.linalg.lstsq(Phi, t[:, 0].astype(complex), rcond=None)[0]' in rl[38] and rl[40].strip() == 'self.fraction = self.share.max(axis=0)'
        and "`readcore.Fit`'s share (lines 35 to 41) on the reversed data's last observation" in D and 'MODE_FRACTION = 1e-3 ' in txt(F, 'readcore.py'))
    FR = json.loads(src['m8_20_1_FROZEN.json'])
    rp = json.loads(src['reports_C3_eps2_N32.json'])
    add(6, "the controls' lines", "'cubic_tol': (1e-11," in txt(F, 'test_constants.py') and FR['values']['fft_tolerance'] == 1e-11
        and FR['ceilings']['members_c7']['R4/32'] == 1e-10 and sha(src['m8_20_1_FROZEN.json']) in txt(F, 'm8_20_1_README.md')
        and 'within 10⁻¹¹ (`cubic_tol`)' in D and "within `R4`'s ceiling at `N = 32`, 10⁻¹⁰ (`FROZEN.json`)" in D
        and "The record's read gave %s and %s." % (sci(rp['control1']['worst']), sci(rp['control7']['worst'])) in D)
    jt = txt(F, 'jacobian.py')
    rot = rp['rotation']['1']
    add(6, "the Jacobian's code and constants", all(s in jt for s in ("STEM, N, EPS = 'C3', 16, 2.0", "READ = 'C3_eps2_N16'", 'CHECK_REL = 1e-6 ', 'COORDS = 200 ', 'V0_DIM = 8 ',
        'a split of at least 10 U', 'def stored_values(', 'def member_point(', 'def base_step(', 'def dcubic(', 'def tangent_map(', 'def check_map(',
        'def frame_map(', 'def compress(', 'def identify(', 'def estimate(', 'def detected('))
        and 'jacobian.py %s' % sha(src['jacobian.py']) in jl
        and 'within 10⁻⁶ of its largest entry (`CHECK_REL`)' in D and "at `h₀` the record's, %.6f" % (sum(rot) / len(rot)) in D)
    # 7 the cost
    ts = F['tools/time_step.out']
    t16 = float(re.search(r'N = 16: m = 50; .*: ([0-9.]+) ms a step', ts).group(1))
    m32 = re.search(r'N = 32: m = (\d+); .*: ([0-9.]+) ms a step', ts)
    t32 = float(m32.group(2))
    prac = [json.loads(src['n16_read_%s_f%d.json' % (v, f)])['evolution']['seconds'] / (6 * json.loads(src['n16_read_%s_f%d.json' % (v, f)])['steps'])
            for v in 'ABC' for f in (1, 2, 4, 8)]
    steps = 2 * 6 * 6256 * (1 + 2 + 4 + 8)
    lo, hi = steps * t32 * min(prac) * 1e3 / t16 / 3.6e6, steps * t32 * max(prac) * 1e3 / t16 / 3.6e6
    s8 = 6 * 6256 * 8
    lo8, hi8 = s8 * t32 * min(prac) * 1e3 / t16 / 3.6e6, s8 * t32 * max(prac) * 1e3 / t16 / 3.6e6
    gb = 6 * nobs * int(m32.group(1)) * 2 * 16 / 1e9
    add(7, 'the timing as logged', 'took %.1f ms' % t32 in D and '(`m` = %s)' % m32.group(1) in D and 'the same timing gives %.2f ms' % t16 in D
        and 'ran at %.1f to %.1f ms a step' % (1e3 * min(prac), 1e3 * max(prac)) in D)
    add(7, 'the steps and hours', '%s steps here take %d to %d hours of one core' % (sci(steps, 2), rnd(lo), rnd(hi)) in D
        and 'take %d to %d hours each' % (math.floor(lo8), math.ceil(hi8)) in D and 'about 8 to 9 hours on the four cores' in D)
    s1 = 6 * 6256
    r_lo, r_hi = s1 * t32 * min(prac) / t16 / 60, s1 * t32 * max(prac) / t16 / 60
    add(7, "the record's read beyond its runs", 'took %d minutes, %d to %d more than its runs by this estimate' % (int(mins), rnd(int(mins) - r_hi), rnd(int(mins) - r_lo)) in D)
    add(7, 'the memory', 'about %.1f GB' % gb in D)
    m = int(m32.group(1))
    nj = 2 * (2 * 3 * 2 * m + 2 * 4 * m)
    add(7, "the Jacobian's cost", '`4m` = {:,} real coordinates'.format(4 * m) in D and 'about %d minutes, {:,} evaluations of the cubic'.format(nj) % rnd(nj * t32 / 6e4) in D)
    # 8 the rules
    add(8, 'the line and the terms', all(s in D for s in (
        "one half's range at least 100 times the other's, and not zero",
        'at `h₀/8` is at most an eighth of its range at `h₀`, in both fits',
        'at `h₀/8` it is at least half its range at `h₀`, in both fits',
        'the forward-growing half spread against the forward-decaying half, in both fits',
        'the forward-decaying half spread against the forward-growing half, in both fits')) and rnd(rows[0][3]) >= 100 and rnd(rows[1][3]) >= 100)
    table = [l for l in D.split('\n') if l.startswith('| falls') or l.startswith('| does not fall') or l.startswith('| any') or l.startswith('| anything else')]
    add(8, 'the readings table, six rows, each combination once', len(table) == 6 and len({tuple(c.strip() for c in l.split('|')[1:4]) for l in table}) == 6)
    add(8, 'the controls', "matched one to one with the record's by complex distance, and each pair must lie within 10⁻² `b_g`" in D
        and 'within control 4\'s line, 10⁻¹⁰ of `|(q, p)|`' in D and 'If R0 fails, nothing else is read' in D
        and 'the backward reads are not judged: no reading counts their halves as a swap or as no swap.' in D
        and 'a run stopped past C-bar, or a run that did not finish enters no comparison' in D
        and "Both fits must also hold the record's pattern: the forward-decaying half spread against the forward-growing half, 100 times." in D
        and 'the admission recorded beside the fit uses the same fraction' in D)
    add(8, "the Jacobian's fixtures", all(s in D for s in ("an imaginary-axis departure counted only at 10 `U` or more", "the steps are `h₀` and `h₀/8`, not `LADDER`'s six",
        "`before_step` is called as at `f = 1`, with `h₀/8` and this read's rotation stored", "is stored as not a number", "which `jacobian.py` names `read` and this read reports as the one step's"))
        and 'if f == 1 and pt.m820:' in jt.split('\n')[358] and "m820=split / pt.sv['im820']" in jt.split('\n')[507] and jt.split('\n')[632].strip() == 'for f in LADDER:'
        and 'split = float(np.abs(nu[six].imag).max())' in jt.split('\n')[503])
    names = ['Step-sensitive, on the data\'s weak half', 'Step-sensitive, on the forward-decaying half', 'Step-persistent, on the data\'s weak half',
             'Step-persistent, on the forward-decaying half', 'Sensitive to fitting order']
    add(8, 'the readings by pattern', all(D.count('| **%s** |' % n) == 1 and D.count('- **%s.** ' % n) == 1 for n in names) and not any(s in D for s in ('**The dynamics', "**The fit's direction.** The spread", '**The step, on', '**The read at this window'))
        and "whatever the admission against the targets then finds: the record's failing refit counts" in D and rec['fits'][1]['admission']['ok'] is False
        and "The backward ladder's steps below `h₀` enter no reading." in D)
    add(8, 'the count of sets and reads', 'That makes 8 trajectory sets and 12 reads, each with two fits.' in D)
    add(8, 'the ladder', '`f` = 1, 2, 4 and 8' in D and steps == 1126080)
    return out


def report(out):
    lines = ['%s  %d  %s' % ('PASS' if c else 'FAIL', i, n) for i, n, c in out]
    bad = sum(not c for _, _, c in out)
    lines.append('--- %d checks, %d failed; %s' % (len(out), bad, 'ALL PASS' if not bad else 'FAILED'))
    return '\n'.join(lines), bad


def ed(F, old, new, k='DESIGN_c3_v3.md'):
    assert old in F[k], (k, old)
    return dict(F, **{k: F[k].replace(old, new, 1)})


def ed_src(F, k, old, new):
    assert old in F['sources'][k], (k, old)
    return dict(F, sources=dict(F['sources'], **{k: F['sources'][k].replace(old, new, 1)}))


ARMS = [
    (1, 'em dash', lambda F: ed(F, 'This read gives the point a ladder', 'This read — gives the point a ladder')),
    (2, 'a captured read edited', lambda F: ed_src(F, 'n16_read_C_f8.json', b'"variant": "C"', b'"variant":  "C"')),
    (3, "the record's ratio misquoted", lambda F: ed(F, '| 9,304 |', '| 9,340 |')),
    (3, "the read's time", lambda F: ed(F, 'The read took 88 minutes', 'The read took 78 minutes')),
    (4, 'the fall misquoted', lambda F: ed(F, 'fell 29 to 66 times', 'fell 19 to 66 times')),
    (4, 'the ratio misquoted', lambda F: ed(F, 'it is 60 to 744 times', 'it is 60 to 474 times')),
    (4, "the Jacobian's bound", lambda F: ed(F, 'spread at most 5.5 × 10⁻⁷', 'spread at most 5.5 × 10⁻⁸')),
    (4, 'the reversed fractions', lambda F: ed(F, '0.0010 to 0.022 in reverse order', '0.010 to 0.022 in reverse order')),
    (4, 'the remainder estimate', lambda F: ed(F, 'about 0.02 per cent of the spread', 'about 0.002 per cent of the spread')),
    (4, 'the slope', lambda F: ed(F, 'by 0.25 to 0.36 per unit', 'by 0.25 to 0.35 per unit')),
    (8, 'R0 without the pattern', lambda F: ed(F, 'Both fits must also hold the record\'s pattern', 'Both fits may also hold the record\'s pattern')),
    (8, 'the Jacobian over the ladder', lambda F: ed(F, 'the steps are `h₀` and `h₀/8`, not `LADDER`\'s six', 'the steps are `LADDER`\'s six')),
    (8, 'the reversed admission', lambda F: ed(F, 'the admission recorded beside the fit uses the same fraction', 'the admission recorded beside the fit uses its own fraction')),
    (4, 'a frame swapped', lambda F: ed(F, '0.01916 at the continuum\'s', '0.01923 at the continuum\'s')),
    (5, 'a quotation edited', lambda F: ed(F, '"no other point read in that development is registered afterwards"', '"no point read in that development is registered afterwards"')),
    (5, "control 4's figure", lambda F: ed(F, 'within 6 × 10⁻¹⁵ against', 'within 9 × 10⁻¹⁵ against')),
    (6, 'strang lines 50 to 76', lambda F: ed(F, '(lines 50 to 74)', '(lines 50 to 76)')),
    (6, 'h0 misquoted', lambda F: ed(F, '`h₀` = 0.025123', '`h₀` = 0.025132')),
    (7, 'the hours', lambda F: ed(F, 'take 26 to 29 hours', 'take 16 to 29 hours')),
    (7, 'the timing', lambda F: ed(F, 'took 72.0 ms', 'took 27.0 ms')),
    (7, "the record's read beyond its runs", lambda F: ed(F, '30 to 35 more than its runs', '20 to 35 more than its runs')),
    (4, "the Jacobian's centre", lambda F: ed(F, 'the two differ by 0.06 per cent', 'the two differ by 0.6 per cent')),
    (6, "control 7's ceiling", lambda F: ed(F, '10⁻¹⁰ (`FROZEN.json`)', '10⁻⁹ (`FROZEN.json`)')),
    (6, "the Jacobian's rotation", lambda F: ed(F, "the record's, 7.071116", "the record's, 7.071161")),
    (7, "the Jacobian's minutes", lambda F: ed(F, 'about 15 minutes, 12,640', 'about 5 minutes, 12,640')),
    (8, 'a reading renamed back', lambda F: ed(F, '| does not fall | no swap | no swap | **Step-persistent, on the forward-decaying half** |', '| does not fall | no swap | no swap | **The dynamics** |')),
    (8, 'R1 failure counted', lambda F: ed(F, 'the backward reads are not judged: no reading counts', 'the backward reads count as no swap: no reading counts')),
    (6, 'a code file changed', lambda F: ed(F, 'member.py 85d7', 'member.py 95d7', 'tools/code_unchanged.out')),
    (4, "the read's decaying range", lambda F: ed(F, 'by 0.25 to 0.61 `b_g`', 'by 0.33 to 0.61 `b_g`')),
    (6, 'the floor cut', lambda F: ed_src(F, 'readcore.py', b'max(3, int(share * t.shape[1]))', b'max(2, int(share * t.shape[1]))')),
    (8, 'the line at a quarter', lambda F: ed(F, 'is at most an eighth of its range', 'is at most a quarter of its range')),
    (8, 'a readings row duplicated', lambda F: ed(F, '| does not fall | no swap | no swap | **Step-persistent, on the forward-decaying half** |', '| does not fall | swap | no swap | **Step-persistent, on the forward-decaying half** |')),
    (8, 'R0 loosened', lambda F: ed(F, 'each pair must lie within 10⁻² `b_g`', 'each pair must lie within 10⁻¹ `b_g`')),
]


def main(argv):
    F = load(argv[1])
    if '--arms' in argv:
        lines, red = [], 0
        for item, name, f in ARMS:
            bad = sorted({i for i, _, c in checks(f(F)) if not c})
            hit = item in bad
            red += hit
            lines.append('%s  arm item %d: %s -> red items %s' % ('RED ' if hit else 'MISS', item, name, bad))
        lines.append('--- %d/%d arms red' % (red, len(ARMS)))
        print('\n'.join(lines))
        return 0 if red == len(ARMS) else 1
    text, bad = report(checks(F))
    print(text)
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
