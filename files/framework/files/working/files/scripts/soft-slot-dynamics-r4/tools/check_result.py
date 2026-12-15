"""Check the R4 halves run against DESIGN_v4.md, from its outputs alone: the grading redone from results.json's slow
eigenvalues by the design's rules, without r4_halves.py, and RESULT.md's figures recomputed. Standard library only,
offline, seconds.

Usage: python3 -I -B tools/check_result.py <folder> [--arms]
Items: 1 form; 2 provenance: the script and the design by SHA-256 against the run's and the development run's logs, the
captured sources against pins.json and the run's own record of the files it read; 3 the record's halves at N = 32, from
its fits, by the same measure; 4 the grading, redone, against results.json's and RESULT.md's; 5 RESULT.md's figures;
6 the development run.
--arms plants defects in copies held in memory and expects each to turn the named item red."""
import sys, os, re, json, math, hashlib, statistics

RUN = 'out/run_20261214T152302Z'
TEXTS = ('DESIGN_v4.md', 'RESULT.md', 'IMPLEMENTATION.md', 'tools/r4_halves_dev.out', RUN + '/run.out')
BYTES = ('r4_halves.py', RUN + '/results.json')


def load(folder):
    F = {k: open(os.path.join(folder, k), encoding='utf-8').read() for k in TEXTS}
    F.update({k: open(os.path.join(folder, k), 'rb').read() for k in BYTES})
    sd = os.path.join(folder, 'sources')
    F['sources'] = {f: open(os.path.join(sd, f), 'rb').read() for f in sorted(os.listdir(sd))}
    return F


def sha(b):
    return hashlib.sha256(b).hexdigest()


SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def sci(x):
    """Two significant figures as RESULT.md writes them: 1.9 × 10⁻³."""
    e = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** e, 1)
    if m >= 10:
        m, e = m / 10, e + 1
    return '%.1f × 10%s' % (m, str(e).translate(SUP))


def num(x):
    """A ratio as RESULT.md writes it: one decimal below 10, whole above."""
    return '%.1f' % x if x < 10 else '%d' % int(math.floor(x + 0.5))


def halves(slow, which):
    """Split at the imaginary axis; named by the forward dynamics. Ranges absolute; six when three each side."""
    zs = [complex(*z) for z in slow]
    r = [z.real for z in zs if z.real > 0]
    l = [z.real for z in zs if z.real < 0]
    g, d = (r, l) if which == 'fwd' else (l, r)
    rng = lambda x: (max(x) - min(x)) if x else None   # noqa: E731
    return dict(six=len(zs) == 6 and len(r) == 3 and len(l) == 3, grow=rng(g), decay=rng(d))


def rules(design):
    """The line, read from the design's text, with the other constants the grading takes from it, checked present."""
    m = re.search(r"one half is spread against the other when its range is at least (\d+) times the other's and is not zero", design)
    present = all(s in design for s in ('both halves within 10⁻² `b_g` in both fits',
                                        "within a factor of ten of the record's 1.468 `b_g`, at the median over the seeds that count",
                                        'A prediction is tested at a size when at least two seeds count'))
    return (float(m.group(1)) if m else None), present


def grade(F):
    """DESIGN_v4 § 3 applied to results.json's slow lists, independently of r4_halves.py."""
    res = json.loads(F[RUN + '/results.json'])
    line, _ = rules(F['DESIGN_v4.md'])
    b = res['context']['b']
    eta0 = 2 * math.sqrt(3.6e-5 * 2.3e-4) * 2.0 / 50.0
    etas = [eta0 / 10, eta0, 10 * eta0]
    H = {}
    for r in res['reads']:
        s = r['spec']
        for which, fr in r['reads'].items():
            H[(s['kind'], s['eta'], s['seed'], which)] = {f: halves(fr[f]['slow'], which) for f in ('full', 'refit')}
    seeds = sorted({k[2] for k in H})
    near = lambda e: min(etas + [0.0], key=lambda x: abs(x - e))   # noqa: E731
    H = {(k, near(e), sd, w): v for (k, e, sd, w), v in H.items()}
    cnt = lambda k: k in H and H[k]['full']['six'] and H[k]['refit']['six']   # noqa: E731
    sp = lambda a, o: a > 0 and a >= line * o                                  # noqa: E731
    dec = lambda k: all(sp(H[k][f]['decay'], H[k][f]['grow']) for f in ('full', 'refit'))   # noqa: E731
    gro = lambda k: all(sp(H[k][f]['grow'], H[k][f]['decay']) for f in ('full', 'refit'))   # noqa: E731

    def g(cells):
        t = [v for v in cells.values() if len(v) >= 2]
        if not t:
            return 'untested'
        x = [y for v in t for y in v.values()]
        return 'holds' if all(x) else 'fails' if not any(x) else 'mixed'
    p1 = {w: {sd: all(H[('exact', 0.0, sd, w)][f][h] <= 1e-2 * b for f in ('full', 'refit') for h in ('grow', 'decay'))
              for sd in seeds if cnt(('exact', 0.0, sd, w))} for w in ('fwd', 'bwd', 'rev')}
    if all(len(v) >= 2 for v in p1.values()):
        ok = {}
        for v in p1.values():
            for sd, x in v.items():
                ok[sd] = ok.get(sd, True) and x
        P1 = 'holds' if all(ok.values()) else 'fails' if not any(ok.values()) else 'mixed'
    else:
        P1 = 'untested'
    p2 = {e: {sd: dec(('drift', e, sd, 'fwd')) for sd in seeds if cnt(('drift', e, sd, 'fwd'))} for e in etas}
    p3 = {e: {sd: gro(('drift', e, sd, 'bwd')) for sd in seeds if cnt(('drift', e, sd, 'bwd')) and cnt(('drift', e, sd, 'fwd'))} for e in etas}
    p4 = {eta0: {sd: dec(('drift', eta0, sd, 'rev')) for sd in seeds if cnt(('drift', eta0, sd, 'rev')) and cnt(('drift', eta0, sd, 'fwd'))}}
    chk = res['analysis']['P3'] != 'not read'
    p5s = [sd for sd in seeds if cnt(('drift', eta0, sd, 'fwd'))]
    med = statistics.median(H[('drift', eta0, sd, 'fwd')]['refit']['decay'] / b for sd in p5s) if len(p5s) >= 2 else None
    out = dict(P1=P1, P2=g(p2), P3=g(p3) if chk else 'not read', P4=g(p4),
               P5='untested' if med is None else 'holds' if 1.468 / 10 <= med <= 1.468 * 10 else 'fails', median=med,
               counts=dict(P1={w: len(v) for w, v in p1.items()}, P2=[len(p2[e]) for e in etas], P3=[len(p3[e]) for e in etas],
                           P4=sorted(p4[eta0]), P5=len(p5s)),
               untested=[p for p, c in (('P2', p2), ('P3', p3), ('P4', p4)) if len(c.get(eta0, {})) < 2])
    common = sorted(set(p3[eta0]) & set(p4[eta0])) if chk else []
    second = len(common) >= 2 and all(gro(('drift', eta0, sd, 'bwd')) and gro(('drift', eta0, sd, 'rev')) for sd in common)
    third = len(common) >= 2 and all(dec(('drift', eta0, sd, 'bwd')) and dec(('drift', eta0, sd, 'rev')) for sd in common)
    P = [out['P%d' % i] for i in range(1, 6)]
    if P1 != 'holds':
        o = 'P1'
    elif all(x == 'holds' for x in P):
        o = 'H is supported'
    elif all(x == 'holds' for x in P[:4]) and P[4] == 'fails':
        o = 'the mechanism without the size'
    elif out['P2'] == 'holds' and second:
        o = 'the second reading'
    elif out['P2'] == 'holds' and third:
        o = 'the third reading'
    elif out['P2'] == 'fails':
        o = 'H is not supported: the drift does not make the pattern at the chain\'s sizes'
    else:
        o = 'anything else'
    out.update(outcome=o, H=H, b=b, eta0=eta0, etas=etas, res=res, readings=common)
    return out


def checks(F):
    out = []
    add = lambda i, n, c: out.append((i, n, bool(c)))   # noqa: E731
    R, I, D = F['RESULT.md'], F['IMPLEMENTATION.md'], F['DESIGN_v4.md']
    ro, dv = F[RUN + '/run.out'], F['tools/r4_halves_dev.out']
    res = json.loads(F[RUN + '/results.json'])
    s_script, s_design = sha(F['r4_halves.py']), sha(D.encode('utf-8'))
    # 1 form
    add(1, 'no em or en dash in RESULT.md or IMPLEMENTATION.md', not re.search('[—–]', R + I))
    add(1, 'the retired phrasings gone', not any(x in R for x in ('swap in direction', 'no swap, in direction', 'does not move with', 'no size of this drift',
                                                                  'at the size of rounding', 'Four seeds.', "the triple's six do not hold")))
    add(1, "IMPLEMENTATION.md's item 2 names the drift frequencies", 'it sets the fast-mode couplings and the drift frequencies' in I
        and 'which fast modes the drift couples to the triple' not in I and '(`tier1.py`, line 234)' in I)
    add(1, "RESULT.md's status names the run, the script's and the design's SHA-256",
        '`%s/`' % RUN in R and '`%s…`' % s_script[:8] in R and '(`%s…`)' % s_design[:8] in R)
    # 2 provenance
    add(2, "the run's log names this script and this design", 'script sha256 %s; design sha256 %s' % (s_script, s_design) in ro)
    add(2, "the development run's log names this script", 'script sha256 %s;' % s_script in dv)
    pv = res['provenance']
    add(2, 'the run read the pinned commit, clean, every file at its pin and blob',
        pv['ok'] and pv['clean'] and pv['head'] == pv['pinned'] and all(pv['at_pins'].values()) and all(pv['blobs'].values()))
    pins = json.loads(F['sources']['pins.json'])
    add(2, 'the captured sources match pins.json', all(sha(F['sources'][k]) == v for k, v in pins.items() if k in F['sources']))
    add(2, "the run's files are the captured sources", all(pv['files'][k]['sha256'] == sha(F['sources'][k])
                                                           for k in ('tier1.py', 'readcore.py', 'member.py', 'loader.py', 'test_read.py', 'fixed_C3_eps2_N32.json')))
    add(2, 'pins.json names the commit the run read', pins['mit_commit'] == pv['pinned'])
    # 3 the record at N = 32
    rec = json.loads(F['sources']['fits_1_C3_eps2_N32.json'])
    bg = rec['fits'][0]['groups'][0]['spread']['value'] / rec['fits'][0]['groups'][0]['spread']['in_b_g']
    rh = []
    for f in rec['fits']:
        h = halves([f['eigenvalues'][i] for i in f['admitted']], 'fwd')
        rh.append(dict(h, sp=f['groups'][0]['spread']['in_b_g']))
    add(3, "the run's b_g is the record's", abs(res['context']['b'] / bg - 1) < 1e-12)
    add(3, "the half measure gives back the record's spreads", all(h['six'] and abs(h['decay'] / bg - h['sp']) < 1e-9 for h in rh))
    ratios = [h['decay'] / h['grow'] for h in rh]
    add(3, "the record's ratios as RESULT.md gives them", 'The record\'s ratios are %s on all the observations and %s on the first nine tenths' %
        tuple('{:,}'.format(int(math.floor(x + 0.5))) for x in ratios) in R)
    add(3, "the record's growing half as RESULT.md gives it", "The record's is %s and %s `b_g`." % (sci(rh[0]['grow'] / bg), sci(rh[1]['grow'] / bg)) in R)
    add(3, 'the line, read from the design', rules(D) == (100.0, True))
    # 4 the grading
    G = grade(F)
    an = res['analysis']
    add(4, "P1 to P5 as results.json's analysis graded them", all(G['P%d' % i] == an['P%d' % i] for i in range(1, 6)))
    add(4, "the outcome as results.json's", G['outcome'] == an['outcome'] and not G['untested'] and not an['eta0_untested'] and 'H' not in an)
    add(4, "the readings' seeds as results.json's", G['readings'] == an['readings_seeds'])
    add(4, "P5's median as results.json's", abs(G['median'] - an['P5_median_bg']) < 1e-12)
    add(4, "RESULT.md's verdict", '**%s.** P1 holds and P2 fails.' % G['outcome'] == R.split('## The registered verdict\n\n')[1].split('\n')[0])
    c = G['counts']
    rows = ['| P1, the exact flow | %s | %d forward, %d backward, %d in reverse order;' % (G['P1'], c['P1']['fwd'], c['P1']['bwd'], c['P1']['rev']),
            '| P2, the drift, forward | %s | %d at `η₀/10`, %d at `η₀`; none at `10 η₀`, untested there |' % (G['P2'], c['P2'][0], c['P2'][1]),
            '| P3, the drift, backward | %s | %d at `η₀/10`, %d at `η₀`; none at `10 η₀` |' % (G['P3'], c['P3'][0], c['P3'][1]),
            '| P4, reverse order, at `η₀` | %s | %d (seeds %s) |' % (G['P4'], len(c['P4']), ' and '.join(map(str, c['P4']))),
            '| P5, the size, at `η₀` | %s | %d; median %.3f `b_g`, within a factor of ten of 1.468 |' % (G['P5'], c['P5'], G['median'])]
    add(4, "RESULT.md's table", all(r in R for r in rows) and c['P2'][2] == 0 and c['P3'][2] == 0)
    # 5 RESULT.md's figures
    H, b, e0, etas = G['H'], G['b'], G['eta0'], G['etas']
    cnt = lambda k: H[k]['full']['six'] and H[k]['refit']['six']   # noqa: E731

    def span(kind, e, w, spread, other, sel=None):
        v = [H[k][f][spread] / H[k][f][other] for k in H if k[0] == kind and k[1] == e and k[3] == w and cnt(k)
             and (sel is None or sel(k)) for f in ('full', 'refit')]
        return min(v), max(v)

    def rng(kind, e, w, half):
        v = [H[k][f][half] / b for k in H if k[0] == kind and k[1] == e and k[3] == w and cnt(k) for f in ('full', 'refit')]
        return min(v), max(v)
    fw = lambda k: cnt((k[0], k[1], k[2], 'fwd'))   # noqa: E731
    figs = [(span('drift', etas[0], 'fwd', 'decay', 'grow'), "is %s to %s times the forward-growing half's at `η₀/10`"),
            (span('drift', e0, 'fwd', 'decay', 'grow'), 'and %s to %s times at `η₀`. No drift fit'),
            (span('drift', etas[0], 'bwd', 'grow', 'decay', fw), "range is %s to %s times the other's at `η₀/10`"),
            (span('drift', e0, 'bwd', 'grow', 'decay', fw), 'and %s to %s times at `η₀`: the lean reverses.'),
            (span('drift', e0, 'rev', 'decay', 'grow', fw), "at seeds 1 and 3, the forward-decaying half's range stays the larger, %s to %s times.")]
    add(5, "the drift's ratios", all(t % (num(a), num(z)) in R for (a, z), t in figs)
        and sorted(k[2] for k in H if k[:2] == ('drift', e0) and k[3] == 'rev' and cnt(k) and fw(k)) == [1, 3])
    clears = [k for k in H if k[0] == 'drift' and cnt(k) and all(
        (H[k][f]['decay'] >= 100 * H[k][f]['grow']) if k[3] in ('fwd', 'rev') else (H[k][f]['grow'] >= 100 * H[k][f]['decay']) for f in ('full', 'refit'))]
    add(5, 'no drift fit clears 100 in both fits', not clears and 'No drift fit at any seed clears 100 in both fits.' in R)
    a, z = rng('drift', e0, 'fwd', 'grow')
    a1, z1 = rng('drift', etas[0], 'fwd', 'grow')
    a2, z2 = rng('exact', 0.0, 'fwd', 'grow')
    add(5, "the growing half's ranges", all(s in R for s in ('At `η₀` it is %s to %s `b_g`.' % (sci(a), sci(z)), 'At `η₀/10` it is %s to %s `b_g`.' % (sci(a1), sci(z1)),
                                                                "The exact flow's, forward, is %s to %s `b_g`." % (sci(a2), sci(z2)))))
    grow = [H[('drift', e0, sd, 'fwd')]['full'][h] / H[('drift', etas[0], sd, 'fwd')]['full'][h] for sd in (1, 2, 3, 4) for h in ('grow', 'decay')
            if cnt(('drift', e0, sd, 'fwd')) and cnt(('drift', etas[0], sd, 'fwd'))]
    add(5, 'the tenfold growth, at every seed', len(grow) == 8 and 'grow %.1f to %.1f times from `η₀/10` to `η₀`, at every seed' % (min(grow), max(grow)) in R)
    ex = span('exact', 0.0, 'fwd', 'decay', 'grow')
    p1max = max(H[k][f][h] / b for k in H if k[0] == 'exact' and cnt(k) for f in ('full', 'refit') for h in ('grow', 'decay'))
    lean = [H[k][f]['decay'] > H[k][f]['grow'] for k in H if k[0] == 'exact' and k[3] == 'fwd' and cnt(k) for f in ('full', 'refit')]
    back = [H[k][f]['grow'] > H[k][f]['decay'] for k in H if k[0] == 'exact' and k[3] == 'bwd' and cnt(k) for f in ('full', 'refit')]
    words = {7: 'seven', 8: 'eight'}
    add(5, "the exact flow's lean and P1's largest range", len(lean) == 8 and len(back) == 8 and all(back) and
        "is the larger in %s of its eight fits, up to %s times its growing half's, at %s `b_g` and below. Backward, the lean reverses in all eight."
        % (words.get(sum(lean)), num(ex[1]), sci(p1max)) in R
        and 'the largest range %s `b_g`' % sci(p1max) in R)
    cv = res['check']
    fall = [r['fall'] for r in cv['verdict']['sectors'].values()]
    above = [r['above_floor'] for r in cv['verdict']['sectors'].values()]
    add(5, 'the backward check', cv['verdict']['ok'] and all(abs(x - 4) < 5e-4 for x in fall)
        and 'stood %s to %s times above the floor' % (sci(min(above)), sci(max(above))) in R)
    s1 = [r for r in res['reads'] if r['spec']['kind'] == 'drift' and abs(r['spec']['eta'] - 10 * e0) < 1e-12 and r['spec']['seed'] == 1
          and r['spec']['direction'] == 'fwd'][0]['reads']['fwd']
    n = [len(s1[f]['slow']) for f in ('full', 'refit')]
    zero = all(min(abs(z[0]) for z in s1[f]['slow']) < 1e-3 * 0.0191 for f in ('full', 'refit'))
    add(5, 'seed 1 at 10 eta0', n == [7, 8] and zero and 'the read admits seven and eight slow eigenvalues, the extra ones near zero' in R)
    both = sorted((k[2], k[3]) for k in H if k[0] == 'drift' and k[1] == etas[2] and cnt(k))
    add(5, 'at 10 eta0 only seed 4 backward holds six, not its forward read', both == [(4, 'bwd')] and not cnt(('drift', etas[2], 4, 'fwd'))
        and "The six hold in both fits only in seed 4's backward read, whose forward read does not hold them." in R)
    lost = []
    for r in res['reads']:
        if 'rev' in r['reads']:
            for f in ('full', 'refit'):
                sl = r['reads']['rev'][f]['slow']
                if len(sl) != 6:
                    lost.append((r['spec']['kind'], r['spec']['seed'], f, len(sl), sum(z[0] > 0 for z in sl)))
    add(5, 'the reverse-order losses, one forward-decaying mode each, in the full fits', sorted(lost) == [('drift', 2, 'full', 5, 2), ('drift', 4, 'full', 5, 2), ('exact', 4, 'full', 5, 2)]
        and "it dropped one of them in the full fits of the drift's seeds 2 and 4 and the exact flow's seed 4, so P4 counted two seeds at `η₀` and P1's reverse order three." in R)
    # 6 the development run
    rep = re.findall(r'rank (\d+) \(tier1 (\d+)\), (\d+) slow \(tier1 (\d+)\), largest difference ([0-9.e+-]+) b_g', dv)
    add(6, "tier1's three reads reproduced exactly", len(rep) == 3 and all(a == b_ and c_ == d_ and float(x) == 0.0 for a, b_, c_, d_, x in rep))
    sg = re.findall(r"against the forward read's, sign changed, largest difference ([0-9.e+-]+) b_g", dv)
    add(6, 'the backward read and the reversed-order fit sign-changed, within 10⁻³ b_g', len(sg) == 2 and all(float(x) < 1e-3 for x in sg))
    add(6, 'drift_blocks against drift_terms', re.search(r'largest relative difference ([0-9.e+-]+)\n', dv) is not None
        and float(re.search(r'largest relative difference ([0-9.e+-]+)\n', dv).group(1)) < 1e-14)
    add(6, 'the backward check at N = 16 passed', "}}, 'ok': True}" in dv.split('the backward check at N = 16')[1].split('\n')[0])
    return out


def report(out):
    lines = ['%s  %d  %s' % ('PASS' if c else 'FAIL', i, n) for i, n, c in out]
    bad = sum(not c for _, _, c in out)
    lines.append('--- %d checks, %d failed; %s' % (len(out), bad, 'ALL PASS' if not bad else 'FAILED'))
    return '\n'.join(lines), bad


def edit(F, k, old, new):
    assert old in F[k], (k, old)
    return dict(F, **{k: F[k].replace(old, new, 1)})


def edit_json(F, fn):
    res = json.loads(F[RUN + '/results.json'])
    fn(res)
    return dict(F, **{RUN + '/results.json': json.dumps(res).encode('utf-8')})


def shrink_growing(res):
    """Every forward drift read at eta0: the growing half's real parts pulled to their mean, 1000 times closer."""
    for r in res['reads']:
        s = r['spec']
        if s['kind'] == 'drift' and s['direction'] == 'fwd' and 5e-6 < s['eta'] < 1e-5:
            for f in ('full', 'refit'):
                sl = r['reads']['fwd'][f]['slow']
                pos = [z for z in sl if z[0] > 0]
                if pos:
                    m = sum(z[0] for z in pos) / len(pos)
                    for z in pos:
                        z[0] = m + (z[0] - m) * 1e-3


ARMS = [
    (1, 'em dash', lambda F: edit(F, 'RESULT.md', 'Nothing here changes the verdict.', 'Nothing here changes the verdict — none.')),
    (2, 'script byte edited', lambda F: dict(F, **{'r4_halves.py': F['r4_halves.py'] + b'\n'})),
    (2, 'captured loader edited', lambda F: dict(F, sources=dict(F['sources'], **{'loader.py': F['sources']['loader.py'] + b' '}))),
    (3, "record's ratio misquoted", lambda F: edit(F, 'RESULT.md', '9,304 on the first', '9,340 on the first')),
    (3, 'the line moved in the design', lambda F: edit(F, 'DESIGN_v4.md', 'at least 100 times the other', 'at least 5 times the other')),
    (4, "the growing half made clean at eta0", lambda F: edit_json(F, shrink_growing)),
    (4, 'verdict rewritten', lambda F: edit(F, 'RESULT.md', "**H is not supported: the drift does not make the pattern at the chain's sizes.**", '**H is supported.**')),
    (4, 'P4 seed count misstated', lambda F: edit(F, 'RESULT.md', '| 2 (seeds 1 and 3) |', '| 3 (seeds 1, 2 and 3) |')),
    (5, 'backward ratio misquoted', lambda F: edit(F, 'RESULT.md', 'and 7.3 to 63 times', 'and 7.3 to 36 times')),
    (5, 'growing range misquoted', lambda F: edit(F, 'RESULT.md', 'At `η₀/10` it is 1.6', 'At `η₀/10` it is 1.8')),
    (5, 'exact flow back to eight of eight', lambda F: edit(F, 'RESULT.md', 'is the larger in seven of its eight fits', 'is the larger in eight of its eight fits')),
    (5, 'a reverse-order loss misattributed', lambda F: edit(F, 'RESULT.md', "the drift's seeds 2 and 4 and the exact flow's seed 4", "the drift's seeds 2 and 4 and the exact flow's seed 3")),
    (1, 'the swap wording put back', lambda F: edit(F, 'RESULT.md', ': the lean reverses. In reverse order', ', so the halves swap in direction. In reverse order')),
    (6, 'a reproduction off', lambda F: edit(F, 'tools/r4_halves_dev.out', 'largest difference 0.0e+00 b_g', 'largest difference 2.0e-03 b_g')),
]


def main(argv):
    folder = argv[1]
    F = load(folder)
    if '--arms' in argv:
        lines, red = [], 0
        for item, name, f in ARMS:
            F2 = f(F)
            bad = sorted({i for i, _, c in checks(F2) if not c})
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
