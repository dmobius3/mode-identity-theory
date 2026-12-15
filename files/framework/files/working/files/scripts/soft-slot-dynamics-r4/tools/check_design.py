"""Check DESIGN_v4.md, the final design of the R4 synthetic test, against its captured sources. Standard library only, offline.

Usage: python3 -I -B tools/check_design.py <folder> v4 [--arms]
Items: 1 form; 2 sources match pins.json; 3 the record at N = 32, from its fits and fixed parameters, b_g taken from the
fit file; 4 figures and quotations from the record, the synthetic diagnostic, the method note and M8.20's page; 5 figures
derived in the design; 6 the record at N = 16, its four fits and fixed parameters, and the synthetic exact flow's ranks; 7
the code, from the captured sources and the logged tools/code_identity.out; 8 the rules the reviews of v2 and v3 fixed.
--arms plants defects in copies held in memory and expects each to turn the named item red.
Earlier versions' checks are in their packs; this one reads v4's text."""
import sys, os, re, json, math, hashlib


def load(folder, v):
    d = open(os.path.join(folder, 'DESIGN_%s.md' % v), encoding='utf-8').read()
    src = {}
    sd = os.path.join(folder, 'sources')
    for f in sorted(os.listdir(sd)):
        src[f] = open(os.path.join(sd, f), 'rb').read()
    for f in ('loader_check.out', 'code_identity.out'):
        src[f] = open(os.path.join(folder, 'tools', f), 'rb').read()
    return d, src


def halves(fitfile):
    """Each fit's six admitted eigenvalues split at the imaginary axis; b_g from the group's spread, absolute over b_g."""
    out = []
    for f in fitfile['fits']:
        g = f['groups'][0]
        bg = g['spread']['value'] / g['spread']['in_b_g']
        zs = [complex(*f['eigenvalues'][i]) for i in f['admitted']]
        r = [z for z in zs if z.real > 0]
        l = [z for z in zs if z.real < 0]
        out.append(dict(fit=f['fit'], rank=f['rank'], ok=f['admission']['ok'], nr=len(r), nl=len(l), bg=bg,
                        rr=max(z.real for z in r) - min(z.real for z in r), lr=max(-z.real for z in l) - min(-z.real for z in l),
                        rc=sum(z.real for z in r) / len(r), lc=sum(-z.real for z in l) / len(l),
                        im_left=max(abs(z.imag) for z in l), im_right=max(abs(z.imag) for z in r),
                        spread=g['spread']['in_b_g'], mirror=g['mirror']['in_b_g']))
    return out


def git_blob(b):
    return hashlib.sha1(b'blob %d\x00' % len(b) + b).hexdigest()


def checks(d, src):
    out = []

    def ok(item, name, cond):
        out.append((item, name, bool(cond)))
    txt = lambda k: src[k].decode('utf-8')
    norm = lambda s: re.sub(r'\s+', ' ', s)
    head = d.split('\n## ')[0]
    # 1. form
    ok(1, 'no em or en dash', '—' not in d and '–' not in d)
    ok(1, 'status says design v4, final, and nothing has run', 'design v4, final: v3 with the fixes its reviews asked for. Nothing has run.' in head)
    ok(1, 'says it steps no member and reads no registered point', 'It steps no member and reads no registered point.' in d)
    ok(1, 'one line per paragraph (no line wrapped mid-sentence)', not re.search(r'[a-z],?\n[a-z]', d))
    # 2. pins
    pins = json.loads(txt('pins.json'))
    for f, h in pins.items():
        if f in ('mit_commit', 'method_note_from'):
            continue
        ok(2, 'source %s matches its pin' % f, f in src and hashlib.sha256(src[f]).hexdigest() == h)
    ok(2, 'every captured source is pinned', set(src) - {'pins.json', 'loader_check.out', 'code_identity.out'} <= set(pins))
    # 3. the record at N = 32
    full, floor = halves(json.loads(txt('fits_1_C3_eps2_N32.json')))
    fx = json.loads(txt('fixed_C3_eps2_N32.json'))
    rec = txt('m8_20_1_RECORD.md')
    B = full['bg']
    ok(3, 'b_g 1.9876e-5 from the fit file, 10^-3 L_g, the record printing 1.988e-05',
       abs(full['bg'] - floor['bg']) < 1e-15 and round(B, 9) == 1.9876e-05 and abs(B - 1e-3 * 0.019876) < 5e-10
       and '`b_g = 10⁻³ |L_g|` = 1.988e-05 and `L_g` = 0.019876' in rec
       and '`b_g` = 1.9876 × 10⁻⁵, which is `10⁻³ |L_g|` with `L_g` = 0.019876 (the record prints it rounded, 1.988e-05)' in d)
    ok(3, 'fits are full then floor', full['fit'] == 'full' and floor['fit'] == 'floor')
    ok(3, 'ranks 924 and 925', 'numerical rank: 924 on all the observations, 925 on the first nine tenths' in d
       and full['rank'] == 924 and floor['rank'] == 925)
    ok(3, 'full fit growing range 1.8e-9, 0.0001 b_g', '1.8 × 10⁻⁹ (0.0001 `b_g`)' in d and round(full['rr'], 10) == 1.8e-09 and round(full['rr'] / B, 4) == 0.0001)
    ok(3, 'floor growing range 3.1e-9, 0.0002 b_g', '3.1 × 10⁻⁹ (0.0002 `b_g`)' in d and round(floor['rr'], 10) == 3.1e-09 and round(floor['rr'] / B, 4) == 0.0002)
    ok(3, 'full fit decaying range 1.32e-5, 0.664 b_g', '1.32 × 10⁻⁵ (0.664 `b_g`)' in d and round(full['lr'], 7) == 1.32e-05 and round(full['lr'] / B, 3) == 0.664)
    ok(3, 'floor decaying range 2.92e-5, 1.468 b_g, as the record has it', '2.92 × 10⁻⁵ (1.468 `b_g`)' in d and round(floor['lr'], 7) == 2.92e-05
       and round(floor['lr'] / B, 3) == 1.468 and abs(floor['lr'] / B - floor['spread']) < 1e-12 and 'Its spread was 1.468 `b_g`' in rec
       and "the record's 1.468 `b_g`" in d)
    ok(3, 'growing centre 0.0191006 in both', d.count('| 0.0191006 |') == 2 and round(full['rc'], 7) == 0.0191006 and round(floor['rc'], 7) == 0.0191006)
    ok(3, 'growing centre moved 1.5e-9, decaying 1.39e-5', round(abs(full['rc'] - floor['rc']), 10) == 1.5e-09
       and round(abs(full['rc'] - floor['rc']) / B, 4) == 0.0001 and round(abs(full['lc'] - floor['lc']), 7) == 1.39e-05
       and round(abs(full['lc'] - floor['lc']) / B, 3) == 0.699
       and "growing half's centre moved 1.5 × 10⁻⁹ (0.0001 `b_g`), the decaying half's 1.39 × 10⁻⁵ (0.699 `b_g`)" in d)
    ok(3, 'decaying centres 0.0190967 and 0.0191106', '| 0.0190967 |' in d and '| 0.0191106 |' in d
       and round(full['lc'], 7) == 0.0190967 and round(floor['lc'], 7) == 0.0191106)
    ok(3, 'full fit off-axis pair 4.6e-6, 0.23 b_g, on the decaying side', '4.6 × 10⁻⁶ (0.23 `b_g`), is on the decaying side' in d
       and round(full['im_left'], 7) == 4.6e-06 and round(full['im_left'] / B, 2) == 0.23 and full['im_right'] < 1e-8)
    ok(3, 'about four orders apart', 'about four orders of magnitude' in d and all(3.5 < math.log10(h['lr'] / h['rr']) < 4.5 for h in (full, floor)))
    ok(3, 'h0 0.025123', '`h₀` = 0.025123' in d and round(fx['h0'], 6) == 0.025123)
    ok(3, '6,256 steps, 157.17 time units, the stored 157.15 rounded up to a whole step',
       'for 6,256 steps, 157.17 time units: the stored duration, 157.15, rounded up to a whole step' in d
       and fx['steps'] == [6256] and fx['every'] == [1] and math.ceil(fx['duration'] / fx['h0']) == 6256
       and round(6256 * fx['h0'], 2) == 157.17 and round(fx['duration'], 2) == 157.15)
    ok(3, 'k = 3', '`k = 3` directions' in d and fx['k'] == 3)
    # 4. record, synthetic diagnostic, method note, M8.20's page
    syn, mn, m820, run = txt('synthetic_README.md'), txt('m8_20_1_method_note.md'), txt('m8_20_README.md'), txt('synthetic_run2_run.out')
    ok(4, 'N = 16 spreads and mirrors', '| C3 at `ε = 2`, `N = 16` | real | 0.395 / 0.467 | 1.1 / 0.606 | 0.852 / 0.538 |' in rec
       and 'spreads 1.1 and 0.606 and mirrors 0.852 and 0.538' in d)
    ok(4, 'eps 1 N 24 spread 0.051', '| C3 at `ε = 1`, `N = 24` | real | 0.024 / 0.00724 | 0.0509 / 0.0372 |' in rec and 'the spread was 0.051' in d)
    ok(4, 'method note quotation', 'the shorter window, the step or the dynamics is OPEN' in mn and '"the shorter window, the step or the dynamics"' in d)
    ok(4, 'exact flow spread at most 3.3e-3, at N = 16', 'spread at most 3.3 × 10⁻³' in syn and '**The systems.** At C3, `N = 16`' in syn
       and 'tight at `N = 16`:** spread at most 3.3 × 10⁻³ `b_g`' in d)
    ok(4, 'the conditioning correction keeps the N = 16 figure, without ruling out',
       "At `N = 16` the exact flow's reads stayed within 3.3 × 10⁻³ `b_g`, far below the record's order" in d and 'rules that out' not in d)
    ok(4, "the frame channel, the synthetic diagnostic's, with its kernel leak among its limits",
       '| frame | the perturbation turning faster than the carrier, so the demodulation is off |' in syn
       and "- The frame's leak of the kernel's constant part is the synthetic kernel's" in syn.split('## 4. Limits')[1].split('## 5.')[0]
       and "model errors of the frame's kind; the rotation's is the synthetic diagnostic's frame channel, run there with the kernel exact" in d
       and 'so the kernel stays exact, as a member\'s continuous symmetries keep it' in syn.split('## 1. What ran')[1].split('## 2.')[0]
       and "the linearization moves in time, the read's frame departs from the step's, the fit errs on that half" in d)
    ok(4, 'mirror quotation', 'The mirror test sees the spread' in syn and '"The mirror test sees the spread"' in d)
    q4 = "If C3's real split is the drift's, its read at `h₀` may fail the mirror or the floor under the candidate as well"
    ok(4, 'item 4 quotation', q4 in syn and q4 in d)
    ok(4, 'the N = 16 read passed both', "admitted at `h₀` along this task's fresh directions" in rec and "where M8.20.1's read passed both" in d)
    ok(4, 'the registered split 0.133', 'The registered 0.133 lies inside that range' in syn and 'It alone reaches the registered order at its chain size' in syn
       and "It alone reached the registered split's order, 0.133, at its chain size" in d)
    q32 = 'which would support it without identifying it'
    ok(4, 'the signature quotation and the fall as h^2', q32 in syn and "falls as `h²` if the drift is the step's" in syn
       and '"%s"' % q32 in d and "synthetic diagnostic's § 3, item 2" in d and '## 3. What it means' in syn)
    ok(4, 'scans held six at 4 seeds at 1e-5 and 0 at 1e-4', '| Stage, size | Held six |' in syn and '| drift 10⁻⁵ | 4 |' in syn
       and '| drift 10⁻⁴ | 0 |' in syn and 'held six at all four seeds at a drift of 10⁻⁵ and at none at 10⁻⁴' in d)
    ok(4, 'eta0 7.28e-6 in the diagnostic', '| `η₀`; `dw₀`; `κ_m` | 7.28 × 10⁻⁶;' in syn and '= 7.28 × 10⁻⁶' in d)
    ok(4, 'symmetric step moves the triple along the axis', 'the equivariant splitting moved the triple along the real axis' in syn)
    ok(4, 'control 4: the splitting within 6e-15', '| 4. Reversibility | within 10⁻¹⁰, relative | within 9 × 10⁻¹⁵ | within 6 × 10⁻¹⁵ |' in m820
       and "within 6 × 10⁻¹⁵ in the prototype's control 4" in d)
    qg = "it is that energy's gradient within 9 × 10⁻¹⁶"
    gl = [l for l in m820.splitlines() if qg in l]
    ok(4, 'controls 1 and 2: the cubic is the energy gradient within 9e-16', len(gl) == 1 and gl[0].startswith('- **Controls 1 and 2, the FFT cubic,**')
       and "the prototype's controls 1 and 2 record of the cubic that \"%s\"" % qg in d)
    st = re.search(r'start (\S+)Z', run).group(1); en = re.search(r'end (\S+)Z', run).group(1)
    mins = (int(en[11:13]) * 60 + int(en[14:16])) - (int(st[11:13]) * 60 + int(st[14:16]))
    ok(4, 'the diagnostic took two minutes', mins == 2 and "the diagnostic's run took two minutes" in d)
    ok(4, 'seed 7302020', 'seed 7302020' in run and '(7302020)' in d)
    lc = txt('loader_check.out')
    ok(4, 'loader holds C3 at N = 32', "C3 eps=2 N=32: groups [('real', 3)], lam 50.0000, duration 157.151" in lc
       and 'one real group of size 3, `λ` = 50, duration 157.151' in d)
    # 5. derived
    g, T = full['rc'], 6256 * fx['h0']
    ok(5, 'amplitude factor about 400, its square about 1.6e5', 380 < math.exp(2 * g * T) < 420 and round(math.exp(4 * g * T) / 1e5, 1) == 1.6
       and 'by a factor of about 400, which least squares weighs squared, about 1.6 × 10⁵' in d and "the decaying modes' amplitude falls" in d)
    ok(5, 'eta0 = 2 e eps / lambda', abs(2 * 9.1e-5 * 2 / 50 - 7.28e-6) < 1e-12 and '`η₀ = 2eε/λ` = 7.28 × 10⁻⁶' in d)
    ok(5, '10 eta0 = 7.3e-5, between 1e-5 and 1e-4', round(10 * 7.28e-6, 6) == 7.3e-05 and 1e-5 < 10 * 7.28e-6 < 1e-4
       and '10 `η₀` = 7.3 × 10⁻⁵ lies between' in d)
    ok(5, '40 reads = 4 seeds x 10, the exact flow and the drift at eta0 in reverse order', '4 seeds × 10 = 40 reads' in d
       and 4 * (2 + 2 * 3 + 2) == 40 and 'and the exact flow and the drift at `η₀` in reverse order' in d)
    ok(5, 'gamma 0.0191', '`γ` = 0.0191' in d and round(g, 4) == 0.0191)
    # 6. the record at N = 16
    f16 = {k: json.loads(txt('fits_%d_C3_eps2_N16.json' % k)) for k in (1, 8, 16, 32)}
    h16 = {k: halves(f16[k]) for k in f16}
    x16 = json.loads(txt('fixed_C3_eps2_N16.json'))
    a, b = h16[1]
    ok(6, 'each N = 16 fit at its SHA-256 in the record', all(hashlib.sha256(src['fits_%d_C3_eps2_N16.json' % k]).hexdigest() in rec for k in f16))
    ok(6, 'the ladder observed every h0 over the same window', x16['every'] == [1, 8, 16, 32] and len({s // e for s, e in zip(x16['steps'], x16['every'])}) == 1
       and [f16[k]['f'] for k in (1, 8, 16, 32)] == [1, 8, 16, 32] and 'observed every `h₀` over the same window' in d)
    ok(6, "the member's rank 192 at N = 16, 924 at N = 32", a['rank'] == b['rank'] == 192 and 'at rank 192' in d
       and "At `N = 32` the member's fit has rank 924, against 192 at `N = 16`" in d and "where the fit's rank is 192" not in d)
    res = json.loads(txt('synthetic_run2_tier1_results.json'))
    ex = {e['spec']['seed']: e['rank'] for e in res['alone'] if e['spec']['kind'] == 'exact' and e['spec']['eps'] == 2}
    ok(6, "run 2's results at the diagnostic's SHA-256; the exact flow's ranks at eps 2 187, 193, 193, 192, dimension 204",
       '`tier1_results.json` `%s`' % pins['synthetic_run2_tier1_results.json'] in syn and ex == {1: 187, 2: 193, 3: 193, 4: 192}
       and 'eps = 2: dt 0.0581432, 2691 observations, gamma 0.0191867, b_g 1.988e-05, dim 204,' in run)
    ok(6, 'both N = 16 fits admitted, six slow, three a side', a['ok'] and b['ok'] and all(h['nr'] == h['nl'] == 3 for k in h16 for h in h16[k]))
    ok(6, 'spread on the decaying half, growing range 0.0007 and 0.002',
       all(abs(h['lr'] / h['bg'] - h['spread']) < 1e-12 for h in (a, b)) and round(a['rr'] / a['bg'], 4) == 0.0007 and round(b['rr'] / b['bg'], 3) == 0.002
       and round(a['spread'], 1) == 1.1 and round(b['spread'], 3) == 0.606 and round(a['mirror'], 3) == 0.852 and round(b['mirror'], 3) == 0.538
       and "the growing half's range was 0.0007 and 0.002 `b_g`" in d)
    lad = [h16[k][0]['lr'] / h16[k][0]['bg'] for k in (8, 16, 32)]
    ok(6, 'ladder decaying range 0.0107, 0.0026, 0.00053, falling 4.1 and 5.0 per halving',
       [round(lad[0], 4), round(lad[1], 4), round(lad[2], 5)] == [0.0107, 0.0026, 0.00053]
       and [round(lad[0] / lad[1], 1), round(lad[1] / lad[2], 1)] == [4.1, 5.0] and all(h16[k][0]['fit'] == 'full' for k in (8, 16, 32))
       and 'fell to 0.0107, 0.0026 and 0.00053 `b_g` at `h₀/8`, `h₀/16` and `h₀/32`, by 4.1 and 5.0 per halving' in d)
    ratios = [h['lr'] / h['rr'] for k in h16 for h in h16[k]] + [full['lr'] / full['rr'], floor['lr'] / floor['rr']]
    ok(6, "ten fits' half ratios 218 to 9,300", len(ratios) == 10 and round(min(ratios)) == 218 and round(max(ratios), -2) == 9300
       and "Across C3's ten fits at `ε = 2`, the decaying half's range is 218 to 9,300 times the growing half's" in d
       and "the record's ratios, 218 to 9,300, clear that line" in d)
    ok(6, 'observation step 2.3 times shorter at N = 32', round(x16['h0'] / fx['h0'], 1) == 2.3 and 'the observation step is 2.3 times shorter' in d)
    # 7. the code
    ta = txt('timearm.py').splitlines()
    body = '\n'.join(ta[49:74])
    ok(7, 'strang at lines 50 to 74: three shears, the kick, the rotation again', ta[49].startswith('def strang(') and ta[73] == '    return c, v'
       and 'c = c + a * v' in body and 'v = v + b * c' in body and 'return c + a * v, v' in body
       and re.search(r'c, v = rotate\(c, v\)\n.*\n\s+v = v - h \* cubic\(c\)\n\s+c, v = rotate\(c, v\)', body)
       and '`timearm.strang` (lines 50 to 74)' in d and 'then the kick `v = v - h * cubic(c)`, then the rotation again' in d)
    me = txt('member.py').splitlines()
    ok(7, 'omega_complement at lines 70 to 74, the W-complement along V0', me[69] == 'def omega_complement(rec):'
       and me[73] == '    return np.eye(W.shape[0]) - V0 @ np.linalg.solve(G, V0.T @ W)' and me[74] == ''
       and 'The projection onto the W-complement of the generalized kernel V0, along V0' in me[70]
       and '`member.omega_complement`, lines 70 to 74' in d)
    t1 = txt('tier1.py')
    t1l = t1.splitlines()
    ok(7, 'to_frame at the measured rotation by default (line 245)', any(l.startswith("def to_frame(runs, scale, c0, lam, dt, P, mode='measured'") for l in me)
       and me[244] == "        w = carrier_rotation(c0, mean, t) if mode == 'measured' else w_cont"
       and "demodulates at the carrier's measured rotation (`member.to_frame`)" in d)
    dr = txt('driver.py').splitlines()
    ok(7, "the driver projects with the point's record (line 526) and demodulates at the measured rotation (line 559)",
       dr[525] == '    P = mb.omega_complement(rec)' and dr[558] == '        trajs, rotation[str(f)] = mb.to_frame(runs, sc, c0, lam, h0, P)'
       and "    S, c0, lam, rec = st['S'], st['c'], st['lam'], st['rec']" in dr)
    ok(7, 'linear_record forms W at sqrt(lam) (line 62)', me[58].startswith('def linear_record(') and me[61] == '    A, Bm, W = ln.first_order(L, np.sqrt(lam))'
       and "both `V0` and `W` from the continuum's linear record at `√λ` (`member.linear_record`)" in d)
    li = txt('instrument_linear.py')
    ins = [l.split() for l in txt('m8_20_INSTRUMENT.sha256').splitlines() if l.strip()]
    ok(7, "the instrument's first_order puts 2 omega J0 into W, the file at its pin in M8.20's INSTRUMENT.sha256",
       'def first_order(L, omega, G=None):' in li and '    G = 2 * omega * J0(n // 2) if G is None else G' in li
       and '    W = np.block([[G, I], [-I, Z]])' in li
       and [h for h, r in ins if r.endswith('soft-slot-dynamics-m8-16-1/instrument/linear.py')] == [hashlib.sha256(src['instrument_linear.py']).hexdigest()])
    ok(7, "tier1 models the step's carrier off sqrt(lam) (line 342)", t1l[341].strip() == 'wc=math.sqrt(lam) + t2.TURN16 * (dt / t2.H16) ** 2, sys=sysm, c0=c0, dirs=dirs, Qc=Qc, phi=phi,')
    ok(7, "the mirror's identity is no longer claimed in the read's coordinates; the spectrum, in the step's own frame",
       'Mᵀ W M = W' not in d and "in the read's own coordinates" not in d
       and "read in the frame turning at the step's own rotation and along the step's own generalized kernel, has its spectrum closed under" in d
       and "projecting along an invariant generalized kernel removes only that kernel's eigenvalues, at `μ = 1`" in d)
    rcs = txt('readcore.py')
    ok(7, "the mode fraction is each mode's share of a trajectory's start", "# each trajectory's start expanded in the modes: its share in each mode" in rcs
       and 'self.share[i] = np.abs(b) * np.linalg.norm(Phi, axis=0) / np.linalg.norm(t[:, 0])' in rcs and 'self.fraction = self.share.max(axis=0)' in rcs
       and "the mode fraction, each mode's share of a trajectory's start (`readcore.Fit`)" in d)
    ok(7, 'lambda = log(mu)/dt and the first nine tenths', 'self.lam = np.log(mu.astype(complex)) / dt' in rcs and 'FLOOR_SHARE = 0.9' in rcs
       and 'The read takes `λ = log(μ)/h₀`' in d)
    ok(7, 'tier1.py at the SHA-256 the diagnostic records', '`tier1.py` `%s`: the script of run 2' % pins['tier1.py'] in syn
       and pins['tier1.py'].startswith('bd010efc') and '`tier1.py`, at its SHA-256 `bd010efc` in that record' in d)
    ok(7, "tier1's drift first order over each observation interval", 'taken to first order in eta over each observation interval (Duhamel)' in norm(t1)
       and 'the first-order term of a cosine-modulated Q over dt' in t1 and "Tier 1's drift is first order in `η` over each observation interval" in d)
    ci = txt('code_identity.out').splitlines()
    blobs = {f: git_blob(src[f])[:12] for f in ('readcore.py', 'member.py', 'driver.py')}
    ok(7, 'run/ read and driver byte for byte the same at 309de849, dfca3565 and the pin, and the captured copies those blobs',
       all(any(l.startswith('run/%s blob at 309de849, dfca3565, 7a1ef221: %s %s %s; same' % (f, blobs[f], blobs[f], blobs[f])) for l in ci) for f in blobs)
       and 'byte for byte the same at `309de849`, at the run\'s commit `dfca3565` and at `7a1ef221`' in d)
    ok(7, "the six functions tier1.py imports identical to R4's read", sum(l.endswith('against run/ at 309de849: identical') for l in ci) == 6
       and not any('DIFFERENT' in l for l in ci)
       and 'The fit, the mirror test, the admission, the `±δ` pairs, the frame and the projection are the same code in the copies `tier1.py` imports, at `2c349157`' in d)
    ok(7, "rule (a)'s class line is the read's", '  pairs, rule (a) only: import score | line = 1.0 * g[\'b\']' in ci
       and "  pairs, run/ only: line = CLASS_LINE * g['b']" in ci and 'run/readcore.py at 309de849: CLASS_LINE = 1.0' in ci
       and 'CLASS_LINE = 1.0 ' in rcs and "its rule (a) class line is the read's (`tools/code_identity.out`)" in d)
    # 8. the rules the reviews of v2 fixed
    ok(8, 'spread against needs a nonzero range', "when its range is at least 100 times the other's and is not zero" in d)
    ok(8, 'P1: the exact flow forward, backward and in reverse order; its failure stated as the tolerance',
       '**P1, the exact flow, forward, backward and in reverse order:** both halves within 10⁻² `b_g` in both fits' in d
       and "If P1 fails, the exact flow's reads exceed 10⁻² `b_g` at `N = 32`." in d and 'the fit alone spreads the triple' not in d)
    ok(8, 'P5 by its median', 'P5 is judged by its median instead' in d and 'at the median over the seeds that count' in d)
    ok(8, 'the other readings: both contrasts shown, at eta0, on common seeds',
       'the backward read and the reversed-order fit are compared at `η₀`, on the seeds that count in P3 and in P4 there, at least two' in d
       and 'If both show the forward-growing half spread against the forward-decaying half, in both fits and at every such seed, that is the second reading' in d
       and 'If both show the forward-decaying half spread against the forward-growing half, on the same terms, that is the third' in d
       and 'P3 holding and P4 failing' not in d and 'P3 failing and P4 holding' not in d)
    ok(8, 'the backward check: declared norm, drift-free floor, one halving from 10 eta0, 100 times above the floor',
       "in the Frobenius norm relative to the inverse's, the largest over the intervals, in each sector" in d
       and "Without the drift the two differ by rounding alone, and that difference is reported as the check's floor" in d
       and 'when `η` halves from `10 η₀`' in d and 'and stand at `5 η₀` at least 100 times above the floor' in d and 'at each size, as a second' not in d)
    ok(8, 'P1 holds only with two seeds counting in each of its three reads', 'P1 holds only when at least two seeds count in each of its three reads, forward, backward and in reverse order, and every fit that counts is within the tolerance' in d)
    ok(8, "a failed backward check stops the drift's backward reads in P3 and in the readings",
       "If either fails, the drift's backward reads are not read, in P3 or in the readings." in d and 'P3 is not read' not in d)
    ok(8, "wording: the drift alone, the caveat once", "Then the drift does not make the pattern at the chain's sizes" in d
       and 'the synthetic channels' not in d and d.count("not that the member's error is the drift") == 1)
    return out


def report(out):
    lines = ['%s  %d  %s' % ('PASS' if c else 'FAIL', i, n) for i, n, c in out]
    bad = sum(not c for _, _, c in out)
    lines.append('--- %d checks, %d failed; %s' % (len(out), bad, 'ALL PASS' if not bad else 'FAILED'))
    return '\n'.join(lines), bad


def edit_src(s, k, old, new):
    assert old in s[k], (k, old)
    return dict(s, **{k: s[k].replace(old, new, 1)})


ARMS = [
    (1, 'em dash', lambda d, s: (d.replace('Three facts follow', 'Three facts follow —', 1), s)),
    (2, 'source byte edited', lambda d, s: (d, dict(s, **{'m8_20_1_RECORD.md': s['m8_20_1_RECORD.md'] + b' '}))),
    (3, "refit range back at v1's 1.467", lambda d, s: (d.replace('(1.468 `b_g`)', '(1.467 `b_g`)'), s)),
    (3, 'decaying range 0.646', lambda d, s: (d.replace('(0.664 `b_g`)', '(0.646 `b_g`)'), s)),
    (3, 'refit rank 924', lambda d, s: (d.replace('925 on the first nine tenths', '924 on the first nine tenths'), s)),
    (3, 'window 157.15', lambda d, s: (d.replace('for 6,256 steps, 157.17 time units', 'for 6,256 steps, 157.15 time units'), s)),
    (4, 'quotation edited', lambda d, s: (d.replace('"The mirror test sees the spread"', '"The mirror test sees every spread"'), s)),
    (4, 'N = 16 mirror misquoted', lambda d, s: (d.replace('mirrors 0.852 and 0.538', 'mirrors 0.825 and 0.538'), s)),
    (4, 'scans held six at one seed at 1e-4', lambda d, s: (d.replace('and at none at 10⁻⁴', 'and at one at 10⁻⁴'), s)),
    (5, 'decay factor 40', lambda d, s: (d.replace('by a factor of about 400', 'by a factor of about 40'), s)),
    (5, "read count back at v2's 36", lambda d, s: (d.replace('4 seeds × 10 = 40 reads', '4 seeds × 9 = 36 reads'), s)),
    (1, 'status back at v3', lambda d, s: (d.replace('design v4, final: v3 with the fixes its reviews asked for.', 'design v3, after the reviews of v2.'), s)),
    (4, 'frame channel misnamed', lambda d, s: (d.replace("the synthetic diagnostic's frame channel", "the synthetic diagnostic's step channel"), s)),
    (6, 'ladder figure 0.0062', lambda d, s: (d.replace('fell to 0.0107, 0.0026 and', 'fell to 0.0107, 0.0062 and'), s)),
    (6, 'ratio 9,800', lambda d, s: (d.replace("range is 218 to 9,300 times", "range is 218 to 9,800 times"), s)),
    (6, "v2's synthetic rank put back", lambda d, s: (d.replace('So at that cutoff the fit alone', "So at that cutoff, where the fit's rank is 192, the fit alone"), s)),
    (6, 'a ladder fit edited', lambda d, s: (d, edit_src(s, 'fits_16_C3_eps2_N16.json', b'"rank": 190', b'"rank": 191'))),
    (7, 'strang lines 50 to 76', lambda d, s: (d.replace('(lines 50 to 74)', '(lines 50 to 76)'), s)),
    (7, 'omega_complement lines 70 to 75', lambda d, s: (d.replace('lines 70 to 74)', 'lines 70 to 75)'), s)),
    (7, 'code identity logged DIFFERENT', lambda d, s: (d, edit_src(s, 'code_identity.out', b'to_frame: m8-20 at 2c349157 against run/ at 309de849: identical',
                                                                     b'to_frame: m8-20 at 2c349157 against run/ at 309de849: DIFFERENT'))),
    (7, "the identity restored in the read's coordinates", lambda d, s: (d.replace('has its spectrum closed under', "satisfies `Mᵀ W M = W` in the read's own coordinates, its spectrum closed under"), s)),
    (7, 'linear_record at the measured rotation', lambda d, s: (d, edit_src(s, 'member.py', b'ln.first_order(L, np.sqrt(lam))', b'ln.first_order(L, w)'))),
    (7, 'the driver demodulating at the continuum', lambda d, s: (d, edit_src(s, 'driver.py', b'trajs, rotation[str(f)] = mb.to_frame(runs, sc, c0, lam, h0, P)',
                                                                         b"trajs, rotation[str(f)] = mb.to_frame(runs, sc, c0, lam, h0, P, mode='continuum')"))),
    (7, 'captured readcore.py edited', lambda d, s: (d, edit_src(s, 'readcore.py', b'FLOOR_SHARE = 0.9', b'FLOOR_SHARE = 0.8'))),
    (8, 'readings back at v2', lambda d, s: (d.replace("the backward read and the reversed-order fit are compared at `η₀`", "P3 holding and P4 failing is the second reading; the backward read and the reversed-order fit are compared at `η₀`"), s)),
    (8, 'P1 eligibility dropped', lambda d, s: (d.replace('P1 holds only when at least two seeds count in each of its three reads, forward, backward and in reverse order, and every fit that counts is within the tolerance. ', ''), s)),
    (8, 'a failed backward check stops P3 only', lambda d, s: (d.replace("If either fails, the drift's backward reads are not read, in P3 or in the readings.", 'If either fails, P3 is not read.'), s)),
    (8, 'zero clause dropped', lambda d, s: (d.replace("the other's and is not zero;", "the other's;"), s)),
    (8, 'backward check at each size', lambda d, s: (d.replace('when `η` halves from `10 η₀`', 'when `η` halves, at each size,'), s)),
]


def main(argv):
    folder, v = argv[1], argv[2]
    d, src = load(folder, v)
    if '--arms' in argv:
        lines, red = [], 0
        for item, name, f in ARMS:
            d2, s2 = f(d, src)
            assert d2 != d or s2 is not src, name
            bad_items = sorted({i for i, _, c in checks(d2, s2) if not c})
            hit = item in bad_items
            red += hit
            lines.append('%s  arm item %d: %s -> red items %s' % ('RED ' if hit else 'MISS', item, name, bad_items))
        lines.append('--- %d/%d arms red' % (red, len(ARMS)))
        print('\n'.join(lines))
        return 0 if red == len(ARMS) else 1
    text, bad = report(checks(d, src))
    print(text)
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
