"""Check the C3 read's run against DESIGN_c3_v3.md, from its outputs alone: the terms regraded from the sets' slow
eigenvalues by § 4's rules, without c3_read.py, and RESULT_c3.md's figures recomputed. Standard library only, offline,
seconds.

Usage: python3 -I -B tools/check_c3_result.py <paper3_r4 folder> [--arms]
Items: 1 form; 2 provenance: the scripts and the design by SHA-256 against every log, the checkout at its pin in each,
the sources against pins.json, every output against the SHA-256 logged when it was written; 3 the terms and the reading,
regraded; 4 R0 against the record's own fits, R1 and the controls; 5 RESULT_c3.md's figures; 6 the Jacobian; 7 the
development run and the rehearsal.
--arms plants defects in copies held in memory and expects each to turn the named item red."""
import sys, os, re, json, math, hashlib, itertools, copy

RUN = 'out/run_20261214T184437Z'
REH = 'tools/dev_c3/rehearsal_n16'
SETS = ['set_%s_%d.json' % (d, f) for d in ('fwd', 'bwd') for f in (1, 2, 4, 8)]
OUTS = SETS + ['r0.json', 'r1.json', 'reading.json', 'jacobian/summary.json', 'jacobian/spectra.json', 'jacobian/before.json']
LOGS = ['job_fwd.out', 'job_bwd.out', 'job_fwd8.out', 'job_bwd8.out', 'assemble.out', 'jacobian/run.out', 'console_jacobian.txt',
        'start.out']
TEXTS = ['DESIGN_c3_v3.md', 'RESULT_c3.md', 'RESULT.md', 'IMPLEMENTATION_c3.md', 'tools/dev_c3/read_dev.out', 'tools/dev_c3/jacobian_dev.out']
SCRIPTS = ['c3_read.py', 'c3_jacobian.py']


def load(folder):
    rd = lambda p: open(os.path.join(folder, p), 'rb').read()  # noqa: E731
    F = {k: rd(k) for k in TEXTS + SCRIPTS}
    F.update({RUN + '/' + k: rd(RUN + '/' + k) for k in OUTS + LOGS})
    F.update({REH + '/' + k: rd(REH + '/' + k) for k in ('reading.json', 'assemble.out', 'job_fwd.out')})
    sd = os.path.join(folder, 'sources')
    F['sources'] = {f: open(os.path.join(sd, f), 'rb').read() for f in sorted(os.listdir(sd))}
    return F


sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
txt = lambda F, k: F[k].decode('utf-8')  # noqa: E731
js = lambda F, k: json.loads(F[k])  # noqa: E731
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def sci(x):
    """Two figures as RESULT_c3.md writes them: 1.9 × 10⁻³."""
    e = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** e, 1)
    if m >= 10:
        m, e = m / 10, e + 1
    return '%.1f × 10%s' % (m, str(e).translate(SUP))


def bg(x):
    return '0' if x == 0 else ('%.3f' % x if x >= 0.01 else sci(x))


def num(x):
    return '%.1f' % x if x < 10 else format(int(round(x)), ',')


def sig2(x):
    return format(int(round(x, 1 - int(math.floor(math.log10(x))))), ',') if x >= 100 else num(x)


def halves(slow, which, b):
    """§ 3's split: at the imaginary axis, named by the forward dynamics. Ranges and centres in the fit's units."""
    zs = [complex(*z) for z in slow]
    r = [z for z in zs if z.real > 0]
    l = [z for z in zs if z.real < 0]
    g, d = (r, l) if which == 'fwd' else (l, r)
    half = lambda x: dict(range=(max(z.real for z in x) - min(z.real for z in x)) / b,  # noqa: E731
                          centre=sum(abs(z.real) for z in x) / len(x)) if x else None
    return dict(six=len(zs) == 6 and len(r) == 3 and len(l) == 3, grow=half(g), decay=half(d))


def rules(design):
    """§ 4's lines, read from its text."""
    m = re.search(r'one half\'s range at least (\d+) times the other\'s, and not zero', design)
    ok = bool(m) and all(s in design for s in (
        "is at most an eighth of its range at `h₀`, in both fits", "is at least half its range at `h₀`, in both fits",
        'each pair must lie within 10⁻² `b_g`', "It must return within control 4's line, 10⁻¹⁰ of `|(q, p)|`"))
    return ok, (int(m.group(1)) if m else None), 1 / 8, 1 / 2, 1e-2, 1e-10


def table(design):
    """§ 4's readings, as rows of its table."""
    rows = re.findall(r'^\| (falls|does not fall|any) \| (swap|no swap) \| (swap|no swap) \| \*\*([^*]+)\*\* \|$', design, re.M)
    return rows, bool(re.search(r'^\| anything else \| \| \| reported as it falls \|$', design, re.M))


def decide(rows, ladder, bwd, rev):
    for lad, b_, r_, name in rows:
        if (lad == 'any' or lad == ladder) and bwd == b_ and rev == r_:
            return name
    return None


def regrade(F):
    """The terms from the sets' slow eigenvalues, by § 4 alone."""
    design = txt(F, 'DESIGN_c3_v3.md')
    ok, LINE, FALL, NOFALL, _, R1L = rules(design)
    rows, other = table(design)
    R = js(F, RUN + '/reading.json')
    b = R['b']
    S = {k[4:-5]: js(F, RUN + '/' + k) for k in SETS}
    H = {}
    for n, s in S.items():
        if s.get('reads') and not s['excluded']:
            for w, fr in s['reads'].items():
                H['%s %s' % (n, w)] = {k: halves(fr[k]['slow'], w, b) for k in ('full', 'floor')}
    counts = lambda k: k in H and all(H[k][x]['six'] for x in ('full', 'floor'))  # noqa: E731
    against = lambda a, o: a['range'] > 0 and a['range'] >= LINE * o['range']  # noqa: E731

    def swap(k):
        if not counts(k):
            return 'not judged'
        if all(against(H[k][x]['grow'], H[k][x]['decay']) for x in ('full', 'floor')):
            return 'swap'
        if all(against(H[k][x]['decay'], H[k][x]['grow']) for x in ('full', 'floor')):
            return 'no swap'
        return 'neither'
    r1 = js(F, RUN + '/r1.json')
    r1ok = r1['rev'] <= R1L
    if counts('fwd_1 fwd') and counts('fwd_8 fwd'):
        ratio = {x: H['fwd_8 fwd'][x]['decay']['range'] / H['fwd_1 fwd'][x]['decay']['range'] for x in ('full', 'floor')}
        ladder = 'falls' if all(v <= FALL for v in ratio.values()) else 'does not fall' if all(v >= NOFALL for v in ratio.values()) else 'neither'
    else:
        ratio, ladder = None, 'not judged'
    bwd = swap('bwd_1 bwd') if r1ok else 'not judged'
    rev = swap('fwd_1 rev')
    return dict(ok=ok and len(rows) == 5 and other, rows=rows, H=H, S=S, b=b, ladder=ladder, ratio=ratio, backward=bwd,
                reversed=rev, reading=decide(rows, ladder, bwd, rev), counted=sorted(k for k in H if counts(k)), r1ok=r1ok)


def check(F):
    out, res = [], {}

    def item(n, name, rows):
        good = all(r[1] for r in rows)
        res[n] = good
        out.append('%d %s: %s' % (n, name, 'pass' if good else 'FAIL'))
        out.extend('    %s %s' % ('ok ' if r[1] else 'BAD', r[0]) for r in rows)

    result = txt(F, 'RESULT_c3.md')
    # ---- 1 form
    heads = re.findall(r'^## (.+)$', result, re.M)
    item(1, 'form', [
        ('every file present: %d texts, %d scripts, %d outputs, %d logs, %d sources' % (len(TEXTS), len(SCRIPTS), len(OUTS), len(LOGS), len(F['sources'])), True),
        ("RESULT_c3.md's sections: %s" % heads, heads == ['The registered outcome', 'What the reads show', 'Limits', 'What follows', 'Every fit']),
        ('no em or en dash in RESULT_c3.md', '—' not in result and '–' not in result),
        ("the post-hoc section says so: 'Read after the run. Nothing here changes the outcome.'",
         'Read after the run. Nothing here changes the outcome.' in result.split('## What the reads show')[1].split('##')[0])])

    # ---- 2 provenance
    hs = {k: sha(F[k]) for k in SCRIPTS + ['DESIGN_c3_v3.md']}
    heads2 = {k: txt(F, k).splitlines()[0] for k in [RUN + '/' + x for x in LOGS[:6]] + ['tools/dev_c3/read_dev.out', 'tools/dev_c3/jacobian_dev.out', REH + '/job_fwd.out']}
    rows = []
    for k, h in heads2.items():
        want = ['c3_jacobian.py ' + hs['c3_jacobian.py'], 'design ' + hs['DESIGN_c3_v3.md']] + ([] if 'jacobian' in k else ['c3_read.py ' + hs['c3_read.py']])
        rows.append(('%s names the scripts and the design at their bytes' % k, all(w in h for w in want)))
    for k in heads2:
        second = txt(F, k).splitlines()[1]
        m = re.match(r'MIT checkout (\w+) \(pin (\w+)\), clean (\w+), at pins (\{[^}]*\}), blobs (\{[^}]*\})', second)
        rows.append(('%s: the checkout at its pin, clean, every file at its pin and blob' % k,
                     bool(m) and m.group(1) == m.group(2) and m.group(3) == 'True' and 'False' not in m.group(4) + m.group(5)))
    pins = json.loads(F['sources']['pins.json'])
    files = {k: v for k, v in pins.items() if k not in ('mit_commit', 'method_note_from')}
    rows.append(('the %d sources against pins.json, at MIT %s' % (len(files), pins.get('mit_commit', '')[:8]),
                 set(files) == set(F['sources']) - {'pins.json'} and all(sha(F['sources'][k]) == v for k, v in files.items())
                 and pins.get('mit_commit', '').startswith('7a1ef221')))
    jh = re.search(r'(?<!\w)jacobian\.py (\w{64})', heads2[RUN + '/jacobian/run.out']).group(1)
    rows.append(("sources/jacobian.py is the run's jacobian.py", sha(F['sources']['jacobian.py']) == jh))
    logged = {}
    for k in LOGS[:6]:
        pre = 'jacobian/' if k == 'jacobian/run.out' else ''
        for h, n in re.findall(r'^sha256 (\w{64}) (\S+)$', txt(F, RUN + '/' + k), re.M):
            logged[n if n.startswith('jacobian/') else pre + n] = h
    m = re.search(r'^run\.out (\w{64})$', txt(F, RUN + '/console_jacobian.txt'), re.M)
    logged['jacobian/run.out'] = m.group(1) if m else None
    for k in OUTS + ['jacobian/run.out']:
        rows.append(('%s held to its logged SHA-256' % k, logged.get(k) == sha(F[RUN + '/' + k])))
    rows.append(('every job log ends done', all(txt(F, RUN + '/' + k).rstrip().endswith(': done') for k in LOGS[:4])))
    item(2, 'provenance', rows)

    # ---- 3 the terms and the reading, regraded
    G = regrade(F)
    R = js(F, RUN + '/reading.json')
    T = R['terms']
    rows = [("§ 4's lines read from its text (100, 1/8, 1/2, 10⁻², 10⁻¹⁰) and its table's five named rows and the rest", G['ok']),
            ('every one of the 24 fits counts: %d' % len(G['counted']), len(G['counted']) == 12 and G['counted'] == sorted(T['counted'])),
            ('the ladder: %s (%s)' % (G['ladder'], G['ratio']), G['ladder'] == T['ladder'] == 'falls' and all(
                abs(G['ratio'][x] - T['ladder_ratio'][x]) <= 1e-12 * T['ladder_ratio'][x] for x in ('full', 'floor'))),
            ('R1 passed, so the backward read is judged: %s' % G['backward'], G['r1ok'] and G['backward'] == T['backward'] == 'neither'),
            ('the reversed-order fit: %s' % G['reversed'], G['reversed'] == T['reversed'] == 'no swap'),
            ('the reading: none (%s), as reading.json has it' % G['reading'], G['reading'] is None and T['reading'] is None and R['reading'] is None),
            ('every half in reading.json as regraded', all(
                abs(G['H'][k][x][h]['range'] - T['halves'][k][x][h]['range_bg']) <= 1e-9 * max(1e-12, T['halves'][k][x][h]['range_bg'])
                for k in G['H'] for x in ('full', 'floor') for h in ('grow', 'decay'))),
            ("b_g: reading.json's equals the Jacobian's, bit for bit, and the design's 1.9876 × 10⁻⁵",
             G['b'] == js(F, RUN + '/jacobian/summary.json')['b'] and '%.4e' % G['b'] == '1.9876e-05'
             and '`b_g` = 1.9876 × 10⁻⁵' in txt(F, 'DESIGN_c3_v3.md'))]
    item(3, 'the terms and the reading, regraded', rows)

    # ---- 4 R0, R1 and the controls
    rec = {x['fit']: x for x in json.loads(F['sources']['fits_1_C3_eps2_N32.json'])['fits']}
    r0 = js(F, RUN + '/r0.json')
    s1 = G['S']['fwd_1']['reads']['fwd']
    rows = []
    for x in ('full', 'floor'):
        mine = [complex(*z) for z in s1[x]['slow']]
        theirs = [complex(*rec[x]['eigenvalues'][j]) for j in rec[x]['admitted']]
        d = min(max(abs(a - c) for a, c in zip(mine, p)) for p in itertools.permutations(theirs)) / G['b']
        h = G['H']['fwd_1 fwd'][x]
        rows.append(('R0, %s: the six within %.3g b_g of the record\'s (line 10⁻²), rank %d and %d, spectrum bit for bit, pattern %s' % (
            x, d, s1[x]['rank'], rec[x]['rank'], num(h['decay']['range'] / h['grow']['range'])),
            d <= 1e-2 and s1[x]['rank'] == rec[x]['rank'] and s1[x]['eigenvalues'] == rec[x]['eigenvalues']
            and h['decay']['range'] >= 100 * h['grow']['range'] and r0[x]['bit_for_bit'] and r0[x]['within'] and r0[x]['pattern']))
    rows.append(("R0's refit fails its admission, as the record's does", s1['floor']['admission']['ok'] is False and rec['floor']['admission']['ok'] is False))
    r1 = js(F, RUN + '/r1.json')
    rows.append(('R1: %.3g against 10⁻¹⁰' % r1['rev'], r1['rev'] <= 1e-10 and r1['passed'] and r1['line'] == 1e-10))
    fx = json.loads(F['sources']['fixed_C3_eps2_N32.json'])
    ceil = json.loads(F['sources']['m8_20_1_FROZEN.json'])['ceilings']['members_c7']['R4/32']
    for n, s in G['S'].items():
        f = s['f']
        good = (s['control1']['line'] == 1e-11 and s['control1']['worst'] <= 1e-11 and not s['control1']['invalid']
                and s['control7']['ceiling'] == ceil and s['control7']['worst'] <= ceil and not s['control7']['invalid']
                and s['past_cbar'] is None and s['excluded'] == [] and s['nsteps'] == fx['steps'][0] * f and s['every'] == f
                and s['h'] == (1 if s['direction'] == 'fwd' else -1) * fx['h0'] / f)
        rows.append(('%s: control 1 %.2g, control 7 %.2g (ceiling %g), %d steps of %.6g, not excluded' % (
            n, s['control1']['worst'], s['control7']['worst'], ceil, s['nsteps'], s['h']), good))
    rows.append(("the forward read's rotation at h0 is the record's, bit for bit",
                 G['S']['fwd_1']['rotation'] == json.loads(F['sources']['reports_C3_eps2_N32.json'])['rotation']['1']))
    item(4, 'R0, R1 and the controls', rows)

    # ---- 5 RESULT_c3.md's figures
    H, S, b = G['H'], G['S'], G['b']
    ratio = lambda h: h['decay']['range'] / h['grow']['range']  # noqa: E731
    ST = {1: '`h₀`', 2: '`h₀/2`', 4: '`h₀/4`', 8: '`h₀/8`'}
    BS = {1: '`−h₀`', 2: '`−h₀/2`', 4: '`−h₀/4`', 8: '`−h₀/8`'}
    FIT = {'full': 'all', 'floor': 'first nine tenths'}
    want = []
    for x in ('full', 'floor'):
        want.append('| %s | ' % FIT[x].capitalize() + ' | '.join(bg(H['fwd_%d fwd' % f][x]['decay']['range']) for f in (1, 2, 4, 8)) + ' |')
        for hh, nm in (('grow', 'forward-growing'), ('decay', 'forward-decaying')):
            want.append('| %s, %s | ' % (FIT[x].capitalize(), nm) + ' | '.join(bg(H['bwd_%d bwd' % f][x][hh]['range']) for f in (1, 2, 4, 8)) + ' |')
    for f in (1, 2, 4, 8):
        for d, w, nm, st in (('fwd', 'fwd', 'forward', ST), ('fwd', 'rev', 'reversed order', ST), ('bwd', 'bwd', 'backward', BS)):
            for x in ('full', 'floor'):
                fr, h = S['%s_%d' % (d, f)]['reads'][w][x], H['%s_%d %s' % (d, f, w)][x]
                want.append('| %s | %s | %s | %d | %s | %s | %s | %s | %s |' % (
                    st[f], nm, FIT[x], fr['rank'], 'yes' if fr['admission']['ok'] else 'no', bg(h['grow']['range']),
                    bg(h['decay']['range']), num(ratio(h)), bg(fr['measures']['mirror']['in_b_g'])))
    lad = {x: 1 / G['ratio'][x] for x in ('full', 'floor')}
    fall = lambda w, x, f: H['%s_%d %s' % ('bwd' if w == 'bwd' else 'fwd', f, w)][x]  # noqa: E731
    hv = {x: [fall('fwd', x, f)['decay']['range'] / fall('fwd', x, 2 * f)['decay']['range'] for f in (1, 2, 4)] for x in ('full', 'floor')}
    fr_ = [ratio(fall('fwd', x, f)) for f in (1, 2, 4, 8) for x in ('full', 'floor')]
    rr_ = [ratio(fall('rev', x, f)) for f in (1, 2, 4, 8) for x in ('full', 'floor')]
    br_ = [ratio(fall('bwd', x, f)) for f in (1, 2, 4, 8) for x in ('full', 'floor')]
    bh = [fall('bwd', x, f)[hh]['range'] / fall('bwd', x, 2 * f)[hh]['range'] for x in ('full', 'floor') for f in (1, 2, 4) for hh in ('grow', 'decay')]
    b18 = [fall('bwd', x, 1)[hh]['range'] / fall('bwd', x, 8)[hh]['range'] for x in ('full', 'floor') for hh in ('grow', 'decay')]
    J = js(F, RUN + '/jacobian/summary.json')
    st0 = J['stored_centre'][0]
    jm = {s['f']: s['frames']['measured']['centre'] for s in J['steps']}
    cen = lambda h: (h['grow']['centre'] + h['decay']['centre']) / 2  # noqa: E731
    c1 = (cen(fall('fwd', 'full', 1)) - st0) / b
    c8 = (cen(fall('fwd', 'full', 8)) - st0) / b
    cf = (cen(fall('fwd', 'floor', 1)) - st0) / b
    cb = {f: (cen(fall('bwd', 'full', f)) - st0) / b for f in (1, 2, 4, 8)}
    j1, j8 = (jm[1] - st0) / b, (jm[8] - st0) / b
    figures = [
        '1/%d of its range at `h₀` on all the observations and 1/%d on the first nine tenths' % (round(lad['full']), round(lad['floor'])),
        'by %s and %s times, against the line of 100' % (num(ratio(fall('bwd', 'full', 1))), num(ratio(fall('bwd', 'floor', 1)))),
        '| The reversed-order fit at `h₀` | %s | %s | no swap |' % (num(ratio(fall('rev', 'full', 1))), num(ratio(fall('rev', 'floor', 1)))),
        '| R0: the record\'s pattern | %s | %s | held |' % (num(ratio(fall('fwd', 'full', 1))), num(ratio(fall('fwd', 'floor', 1)))),
        'returned within %s of `|(q, p)|`' % sci(r1['rev']),
        'control 1 at most %s' % sci(max(s['control1']['worst'] for s in S.values())),
        'control 7 at most %s' % sci(max(s['control7']['worst'] for s in S.values())),
        'falls %.1f, %.2f and %.1f times on all the observations, and %.1f, %.2f and %.1f on the first nine tenths' % (*hv['full'], *hv['floor']),
        'is %s to %s times the forward-growing half\'s forward, and %s to %s times in reverse order' % (sig2(min(fr_)), sig2(max(fr_)), sig2(min(rr_)), sig2(max(rr_))),
        'falls too, %d and %d times' % tuple(round(fall('fwd', x, 1)['grow']['range'] / fall('fwd', x, 8)['grow']['range']) for x in ('full', 'floor')),
        '%d and %d times below the forward read\'s' % tuple(round(fall('fwd', x, 1)['decay']['range'] / fall('bwd', x, 1)['decay']['range']) for x in ('full', 'floor')),
        'by %.1f to %.1f, and the three together by %d to %d' % (min(bh), max(bh), round(min(b18)), round(max(b18))),
        'stays the larger, by %s to %s times' % (num(min(br_)), num(max(br_))),
        'lies %.3f `b_g` above the stored centre; the Jacobian at the read\'s measured rotation puts it %.3f above, %.3f `b_g` away' % (c1, j1, abs(c1 - j1)),
        'At `h₀/8` the read\'s lies %.3f above and the Jacobian\'s %.3f' % (c8, j8),
        'the read\'s lies %.2f above, %.2f from the Jacobian\'s' % (cf, cf - j1),
        'it lies %.2f above at `−h₀` and %.3f at `−h₀/8`' % (cb[1], cb[8]),
        "present in the forward trajectory's fit, at `N = 32` as at `N = 16`; the backward trajectory's fit holds both halves within %.3f `b_g`" % (
            math.ceil(1000 * max(fall('bwd', x, f)[hh]['range'] for x in ('full', 'floor') for f in (1, 2, 4, 8) for hh in ('grow', 'decay'))) / 1000),
        'passed at %s and %s of its largest entry' % tuple(sci(s['check']['rel']) for s in J['steps']),
        'at most %s `b_g`, and its largest `|Im|` %s `b_g`' % (
            sci(max(max(fr['right_range_bg'], fr['left_range_bg']) for s in J['steps'] for fr in s['frames'].values())),
            sci(max(fr['im_bg'] for s in J['steps'] for fr in s['frames'].values())))]
    rows = [('the forward ladder, backward and every-fit tables: %d rows as recomputed' % len(want), all(w in result for w in want))]
    rows += [('"%s"' % w, w in result) for w in figures]
    rows.append(("the backward centre's halvings all print 4.0", all('%.1f' % (cb[f] / cb[2 * f]) == '4.0' for f in (1, 2, 4))
                 and 'divided by 4.0 at each halving' in result))
    item(5, "RESULT_c3.md's figures", rows)

    # ---- 6 the Jacobian
    rows = []
    jl = txt(F, RUN + '/jacobian/run.out')
    rotation8 = S['fwd_8']['rotation']
    for s in J['steps']:
        rows.append(('%s: the check %.2g of its largest entry, against 10⁻⁶' % (ST[s['f']], s['check']['rel']), s['check']['passed'] and s['check']['rel'] <= 1e-6))
        for n, fr in s['frames'].items():
            zs = [complex(*z) for z in fr['six']]
            r = [z.real for z in zs if z.real > 0]
            l = [z.real for z in zs if z.real < 0]
            c = sum(abs(z.real) for z in zs) / 6
            good = (fr['resolved'] and not fr['detected'] and len(r) == 3 and len(l) == 3
                    and abs((max(r) - min(r)) / b - fr['right_range_bg']) <= 1e-6 * fr['right_range_bg']
                    and abs((max(l) - min(l)) / b - fr['left_range_bg']) <= 1e-6 * fr['left_range_bg']
                    and abs(c - fr['centre']) <= 1e-15 and abs((c - st0) / b - fr['centre_minus_stored_bg']) <= 1e-9
                    and abs(max(abs(z.imag) for z in zs) / b - fr['im_bg']) <= 1e-12 and fr['split'] < 10 * fr['U'])
            rows.append(('%s, %s: resolved, the six three and three, ranges and centre as recomputed, no |Im| at 10 U' % (ST[s['f']], n), good))
        w = {1: sum(json.loads(F['sources']['reports_C3_eps2_N32.json'])['rotation']['1']) / 3, 8: sum(rotation8) / 3}[s['f']]
        rows.append(("%s: the measured frame turns at the read's rotation" % ST[s['f']], abs(s['frames']['measured']['w'] - w) <= 1e-12))
    rows.append(('the stored centre is the one the run logged', ('gamma %r' % st0) in jl))
    item(6, 'the Jacobian', rows)

    # ---- 7 the development run and the rehearsal
    rd, jd = txt(F, 'tools/dev_c3/read_dev.out'), txt(F, 'tools/dev_c3/jacobian_dev.out')
    reh = js(F, REH + '/reading.json')
    item(7, 'the development run and the rehearsal', [
        ('read_dev.out ends ALL PASS', rd.rstrip().endswith('dev: ALL PASS')),
        ('jacobian_dev.out ends ALL PASS', jd.rstrip().endswith('dev: ALL PASS')),
        ('the rehearsal at N = 16 is labeled so and names no reading, backward neither',
         'REHEARSAL at N = 16' in txt(F, REH + '/assemble.out') and reh['reading'] is None and reh['terms']['backward'] == 'neither')])
    return res, out


def arms(F):
    """Each planted defect must turn its item red."""
    def mut(k, fn):
        G = copy.copy(F)
        G['sources'] = dict(F['sources'])
        if k.startswith('sources/'):
            G['sources'][k[8:]] = fn(F['sources'][k[8:]])
        else:
            G[k] = fn(F[k])
        return G
    jmut = lambda fn: lambda b: json.dumps(fn(json.loads(b))).encode()  # noqa: E731

    def set_slow(d):
        d['reads']['bwd']['floor']['slow'] = d['reads']['bwd']['floor']['slow'][:5]
        return d

    def rec_shift(d):
        f = d['fits'][0]
        j = f['admitted'][0]
        f['eigenvalues'][j] = [f['eigenvalues'][j][0] + 1e-6, f['eigenvalues'][j][1]]
        return d

    def c1_up(d):
        d['control1']['worst'] = 2e-11
        return d

    def jac_unres(d):
        d['steps'][1]['frames']['continuum']['resolved'] = False
        return d

    def reading_named(d):
        d['reading'] = d['terms']['reading'] = 'Step-sensitive, on the forward-decaying half'
        return d
    plants = [
        (1, 'an em dash in RESULT_c3.md', mut('RESULT_c3.md', lambda b: b.replace('the reversed-order fit at `h₀` shows no swap'.encode(), 'the reversed-order fit at `h₀` — no swap'.encode()))),
        (2, 'one byte of a set changed', mut(RUN + '/set_bwd_4.json', lambda b: b.replace(b'"every": 4', b'"every":  4'))),
        (2, 'c3_read.py edited after the run', mut('c3_read.py', lambda b: b + b'\n')),
        (2, 'a source off its pin', mut('sources/member.py', lambda b: b + b'\n')),
        (3, 'a backward fit with five slow eigenvalues', mut(RUN + '/set_bwd_1.json', jmut(set_slow))),
        (3, 'reading.json naming a reading', mut(RUN + '/reading.json', jmut(reading_named))),
        (3, "§ 4's line at 1000", mut('DESIGN_c3_v3.md', lambda b: b.replace("at least 100 times the other's, and not zero".encode(), "at least 1000 times the other's, and not zero".encode()))),
        (4, "the record's fit moved 0.05 b_g", mut('sources/fits_1_C3_eps2_N32.json', jmut(rec_shift))),
        (4, 'control 1 over its line', mut(RUN + '/set_fwd_2.json', jmut(c1_up))),
        (5, 'a ladder figure changed', mut('RESULT_c3.md', lambda b: b.replace(b'1/78 of its range', b'1/77 of its range'))),
        (5, 'a cell of the every-fit table changed', mut('RESULT_c3.md', lambda b: b.replace('| 990 | yes | 1.5 × 10⁻³'.encode(), '| 990 | yes | 1.6 × 10⁻³'.encode()))),
        (6, 'a Jacobian frame unresolved', mut(RUN + '/jacobian/summary.json', jmut(jac_unres))),
        (7, 'the development run not passing', mut('tools/dev_c3/read_dev.out', lambda b: b.replace(b'dev: ALL PASS', b'dev: FAIL')))]
    lines, ok = [], True
    for n, what, G in plants:
        changed = any(G[k] != F[k] for k in F if k != 'sources') or G['sources'] != F['sources']
        try:
            res, _ = check(G)
            red = not res[n]
        except Exception as e:  # a planted defect that breaks the reading is red on its item too
            red, res = True, {n: 'raised %s' % type(e).__name__}
        lines.append('%s item %d, %s: %s' % ('red ' if red and changed else 'MISS', n, what, 'red' if red else 'still passes'))
        ok &= red and changed
    lines.append('arms: %d of %d red' % (sum(l.startswith('red') for l in lines), len(plants)))
    return ok, lines


if __name__ == '__main__':
    folder = os.path.abspath(sys.argv[1])
    F = load(folder)
    if '--arms' in sys.argv:
        ok, lines = arms(F)
        print('\n'.join(lines))
    else:
        res, lines = check(F)
        ok = all(res.values())
        n = sum(l.startswith('    ') for l in lines)
        print('\n'.join(lines))
        print('%d checks in %d items: %s' % (n, len(res), 'ALL PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)
