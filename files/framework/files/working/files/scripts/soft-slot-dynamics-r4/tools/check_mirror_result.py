"""Check the mirror read's run against DESIGN_mirror_v3.md from its outputs alone: the terms regraded from the sets'
slow eigenvalues by readcore's rules and § 4's lines, without mirror_read.py; RESULT_mirror.md against its generator and
its key figures recomputed; the implementation's record by its own check. Standard library only, offline, seconds.
The review pack's version also checked its cover and the adjudication's record of the fix; this one reads neither.

Usage: python3 -I -B tools/check_mirror_result.py <paper3_r4 folder> [--arms]
Items: 1 form; 2 provenance: the script, twoway_read.py, c3_read.py and the design by SHA-256 against
every log, a clean checkout at the pin's trees in each, every output against the SHA-256 logged when it was written, the
C3 read's and the two-way read's run files at their logged and landed SHA-256s; 3 the terms and the reading, regraded:
each set's source, frame, norms and values, its gates, admissions and centre, and the read beside it; 4 the
reproduction and the controls; 5 RESULT_mirror.md; 6 the implementation's record: tools/check_mirror_impl.py on these
files, and the fix in the script that ran.
--arms plants defects in copies held in memory and expects each to turn the named item red."""
import importlib.util, itertools, json, math, os, re, sys

RUN = 'out/mirror_20261216T030043Z/'
C3RUN = 'out/run_20261214T184437Z/'
TWRUN = 'out/twoway_20261215T161409Z/'
RECORD_N32 = 'files/tools/files/openwave/files/m8-20-1/run/record/reads/C3_eps2_N32/fixed.json'
C3F = ['job_fwd.out', 'set_fwd_1.json', 'reading.json']
TWF = ['job_%d.out' % j for j in range(1, 5)] + ['set_%d.json' % d for d in range(1, 8)]
TEXTS = ['RESULT_mirror.md', 'DESIGN_mirror_v3.md']
SRC = ['sources_mirror/r4_record_SHA256SUMS', 'sources_twoway/score_C3_eps2_N16.json', 'sources/fixed_C3_eps2_N32.json',
       'sources/m8_20_1_FROZEN.json']
SETS = list(range(8))
HOLD = ("Paper 3 can then report C3's triple at `N = 32` by the forward read along these directions, beside M8.20.1's stop, and "
        "weak excitation of the forward-decaying triple as a contributor to the refusals the paired draw resolves: INFERRED from this "
        "read, set by set beside the forward read along M8.20.1's draw, and not separated from the normalization's scaling (§ 5). "
        "A hold does not need the record's own set judged. M8.20.1's verdict is untouched.")
DIG = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
NUM = r'([0-9.]+(?: × 10⁻[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?)'


def mod(folder, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(folder, 'tools', name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def num(s):
    """A figure as the note writes it, plain or m × 10⁻ⁿ."""
    m = re.fullmatch(r'([0-9.]+)(?: × 10⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', s.strip())
    return float(m.group(1)) * (10 ** -int(m.group(2).translate(DIG)) if m.group(2) else 1.0)


def near(stated, x, rel=0.051, absl=0.0):
    return abs(stated - x) <= max(rel * abs(x), absl)


def load(folder):
    rd = lambda p: open(os.path.join(folder, p), 'rb').read()   # noqa: E731
    F = {k: rd(k).decode('utf-8') for k in TEXTS}
    F['scripts'] = {k: rd(k) for k in ('mirror_read.py', 'twoway_read.py', 'c3_read.py')}
    F['run'] = {k: rd(RUN + k) for k in os.listdir(os.path.join(folder, RUN))}
    F['memory'] = rd(RUN.rstrip('/') + '.memory.txt').decode('utf-8')
    F['c3'] = {k: rd(C3RUN + k) for k in C3F}
    F['tw'] = {k: rd(TWRUN + k) for k in TWF}
    F['src'] = {k: rd(k) for k in SRC}
    F['readcore'] = rd('sources/readcore.py').decode('utf-8')
    F['generated'] = mod(folder, 'make_result_mirror').build(folder)
    F['ci'] = mod(folder, 'check_mirror_impl')
    F['impl'] = F['ci'].load(folder)
    return F


def checks(F):
    out = []
    add = lambda i, n, c: out.append((i, n, bool(c)))   # noqa: E731
    ci = F['ci']
    Rt, D = F['RESULT_mirror.md'], F['DESIGN_mirror_v3.md']
    C = ci.consts(F['readcore'])
    FITS, NAMES = ci.FITS, ci.NAMES
    # 1 form
    add(1, 'no em or en dash in the result', not re.search('[—–]', Rt))
    add(1, "the result's status and its registered outcome", Rt.startswith("# R4's stop at C3: the mirror read, the result\n\n**Status (2026-12-16):** run once, `out/mirror_20261216T030043Z/`")
        and '## The registered outcome\n\n**The mirror read holds.**' in Rt)
    # 2 provenance
    T = F['scripts']
    me, tws, c3s, ds = ci.sha(T['mirror_read.py']), ci.sha(T['twoway_read.py']), ci.sha(T['c3_read.py']), ci.sha(D)
    X = F['run']
    heads = [X[k].decode('utf-8').split('\n')[:2] for k in ci.LOGS]
    add(2, "every log opens with the script's, twoway_read.py's, c3_read.py's and the design's SHA-256, at N = 32, and a clean checkout at the pin's trees",
        all(('mirror_read.py %s; twoway_read.py %s; c3_read.py %s; design %s' % (me, tws, c3s, ds)) in h[0] and 'REHEARSAL' not in h[0]
            and 'clean True' in h[1] and 'False' not in h[1] and "c3_read.py {'frozen': True, 'landed': True}" in h[1]
            and "twoway_read.py {'frozen': True, 'landed': True}" in h[1] and 'MIT checkout 887910e8' in h[1] for h in heads))
    held = ci.logged(X[k].decode('utf-8') for k in ci.LOGS if k != 'start.out')
    add(2, 'every output at the SHA-256 its job logged, and nothing else in the folder',
        all(held.get(k) == ci.sha(X[k]) for k in ci.OUTS) and sorted(X) == sorted(ci.LOGS + tuple(ci.OUTS)))
    sums = dict((p, h) for h, p in (l.split('  ', 1) for l in F['src']['sources_mirror/r4_record_SHA256SUMS'].decode('utf-8').splitlines()))
    c3held = ci.logged([F['c3']['job_fwd.out'].decode('utf-8')])
    twheld = ci.logged(F['tw']['job_%d.out' % j].decode('utf-8') for j in range(1, 5))
    add(2, "the C3 read's and the two-way read's run files at their logged and landed SHA-256s; the two scripts and the record's fixed.json at theirs",
        c3held.get('set_fwd_1.json') == ci.sha(F['c3']['set_fwd_1.json']) and all(sums.get(C3RUN + k) == ci.sha(v) for k, v in F['c3'].items())
        and all(twheld.get('set_%d.json' % d) == ci.sha(F['tw']['set_%d.json' % d]) for d in range(1, 8))
        and all(sums.get(TWRUN + k) == ci.sha(v) for k, v in F['tw'].items()) and sums.get('c3_read.py') == c3s
        and sums.get('twoway_read.py') == tws and sums.get('sources/fixed_C3_eps2_N32.json') == ci.sha(F['src']['sources/fixed_C3_eps2_N32.json']))
    add(2, 'every job ended done, and the memory sampled for its four processes',
        all(re.search(r'^end \S+: done$', X['job_%d.out' % j].decode('utf-8'), re.M) for j in range(1, 5))
        and len(set(re.findall(r'^\s+(\d+) \d+$', F['memory'], re.M))) == 4)
    J = {k: json.loads(X[k]) for k in ci.OUTS}
    c3r = json.loads(F['c3']['reading.json'])
    b, stored = J['set_record.json']['b'], complex(*c3r['jacobian']['stored_centre'])
    # 3 the terms, regraded
    dep = json.loads(F['src']['sources_twoway/score_C3_eps2_N16.json'])
    e16, h16 = dep['groups'][0]['by_read']['1']['error'], dep['h0']
    dur = {m['N']: m['duration'] for m in json.loads(F['src']['sources/m8_20_1_FROZEN.json'])['members'] if (m['member'], m['eps']) == ('C3', 2.0)}
    lines_ok = ('`B = b_g + 2|e₁₆|(h₀/h₁₆)²`' in D and "the centre's change from all the observations to the first nine tenths at most `B/10`" in D
                and "each triple's smallest value at least 10⁻², as `member.excitation` measures it" in D
                and '| passed | at least five, the read passing in each | **The mirror read holds** |' in D
                and '| passed | any number, the read failing in at least one | **The mirror read stops** |' in D
                and C['MODE_FRACTION'] == 1e-3 and C['SLOW_RADIUS'] == 1.0)
    add(3, "§ 4's lines and readcore's gates as the check reads them", lines_ok and dep['point'] == 'C3 eps=2 N=16' and dep['passed'] is True)
    theirs = json.loads(F['c3']['set_fwd_1.json'])['reads']['fwd']
    summ, cent, besc, sets_ok = {}, {}, {}, True
    for d in SETS:
        s = J['set_%d.json' % d]
        fr, src = s['reads']['fwd'], s['stored']
        ok = all(ci.gates_hold(fr[k], C) for k in FITS) and s['b'] == b and s['N'] == 32 and s['draw'] == d
        if d:
            ofile = json.loads(F['tw']['set_%d.json' % d])
            ok &= src['file'] == TWRUN + 'set_%d.json' % d and src['sha256'] == ci.sha(F['tw']['set_%d.json' % d]) and s['directions'] != ofile['directions']
            ofr, oh0 = ofile['reads']['fwd'], ofile['h0']
        else:
            ok &= src['file'] == RECORD_N32 and src['sha256'] == ci.sha(F['src']['sources/fixed_C3_eps2_N32.json'])
            ofr, oh0 = theirs, J['set_record.json']['h0']
        ok &= s['drawn_by'] == ("the stored directions (%s), paired: O from guard.member_rng(20261216, 'directions', 'R4', 32, 'C3', 2.0, %d)" % (src['file'], d))
        ok &= src['give_back'] <= 1e-14 and int(s['n0']) == math.ceil(dur[32] / s['h0'])
        O = s['frame']
        ok &= all(abs(sum(O[k][i] * O[k][j] for k in range(3)) - (i == j)) <= 1e-12 for i in range(3) for j in range(3))
        ok &= all(abs(sum(x * x + y * y for x, y in dc + dv) - 1.0) <= 1e-12 for dc, dv in s['directions'])
        for ex in (s['excitation'], src['excitation']):
            ok &= ex['smallest'] == [min(v) for v in ex['values']] and ex['clears'] == all(min(v) >= 1e-2 for v in ex['values'])
        res, t = ci.centre_terms(fr, b, C, stored, e16, h16, s['h0'])
        ok &= all(res[k][0] == fr[k]['admission']['ok'] for k in FITS) and ci.centre_held(s['centres']['fwd'], t, stored, b)
        ores, ot = ci.centre_terms(ofr, b, C, stored, e16, h16, oh0)
        bs = s['beside']
        o_adm = all(ores[k][0] for k in FITS)
        ok &= (bs['admits'] == o_adm and bs['agrees'] == bool(ot and ot['agrees']) and bs['pattern'] == {k: ci.pattern(ofr[k], b) for k in FITS}
               and bs['ranks'] == {k: ofr[k]['rank'] for k in FITS})
        ok &= ci.centre_held(bs['centre'], ot, stored, b) if d else bs['centre'] is None
        run = s['runs']['fwd']
        excl = bool(s['excluded']) or not (run['control1']['worst'] <= 1e-11 and run['control7']['worst'] <= 1e-10 and run['past_cbar'] is None)
        summ[d] = dict(judged=not excl and all(min(v) >= 1e-2 for v in s['excitation']['values']),
                       passes=all(res[k][0] for k in FITS) and bool(t and t['agrees']), admits=all(res[k][0] for k in FITS),
                       agrees=bool(t and t['agrees']), pattern={k: ci.pattern(fr[k], b) for k in FITS}, beside=o_adm)
        cent[d], besc[d] = t, ot
        sets_ok &= ok
    add(3, "every set regraded: its source at its SHA-256, the frame, the norms, the values and the line, the gates, the admissions, the centre and the read beside", sets_ok)
    judged = [d for d in SETS if summ[d]['judged']]
    failing = [d for d in judged if not summ[d]['passes']]
    rp = J['repro.json']
    want = None if not rp['passed'] else NAMES[1] if failing else NAMES[0] if len(judged) >= 5 else None
    rdg = J['reading.json']
    add(3, 'the reading regraded by § 4\'s order: %s' % want, want == NAMES[0] and rdg['reading'] == want and rdg['judged'] == judged
        and rdg['failing'] == failing and rdg['missing'] == [] and all(re.match(r'end \S+: done$', rdg['jobs'][j]) for j in '1234')
        and ('READING: %s' % want) in X['assemble.out'].decode('utf-8'))
    pairs = dict(passes_where_refused=[d for d in judged if summ[d]['passes'] and not summ[d]['beside']],
                 fails_where_admitted=[d for d in judged if not summ[d]['passes'] and summ[d]['beside']])
    add(3, "the counts, the pairs and the record's set regraded",
        rdg['counts'] == dict(judged=len(judged), passes=len(judged) - len(failing), admits=sum(summ[d]['admits'] for d in judged),
                              agrees=sum(summ[d]['agrees'] for d in judged), pattern={k: sum(summ[d]['pattern'][k] for d in judged) for k in FITS},
                              pattern_either=sum(any(summ[d]['pattern'].values()) for d in judged))
        and rdg['pairs'] == pairs and rdg['record'] == dict(judged=0 in judged, passes=bool(0 in judged and summ[0]['passes'])))
    # 4 the reproduction and the controls
    rec = J['set_record.json']
    rows = []
    for k in FITS:
        a, t = [ci.z(p) for p in rec['reads']['fwd'][k]['slow']], [ci.z(p) for p in theirs[k]['slow']]
        big = min(max(abs(x - y) for x, y in zip(a, p)) for p in itertools.permutations(t)) / b if len(a) == len(t) == 6 else None
        rows.append(big is not None and big <= 1e-2 and rec['reads']['fwd'][k]['eigenvalues'] == theirs[k]['eigenvalues'])
    add(4, "the reproduction recomputed: the record's directions' two forward fits the C3 read's bit for bit, within 10⁻² b_g, step 1 held bit for bit, not excluded; passed",
        all(rows) and rec['excluded'] == [] and rp['passed'] is True and b == c3r['b'] and rec['drawn_by'] == "the record's fixed.json"
        and all(rec['held'][q]['bits'] for q in ('h0', 'cbar', 'wbar', 'H0')))
    add(4, 'controls 1 and 7 within their lines in every set, no run past C-bar, every run finished, every n0 its h0\'s',
        all(J[k]['runs']['fwd']['control1']['worst'] <= 1e-11 and J[k]['runs']['fwd']['control7']['worst'] <= 1e-10
            and J[k]['runs']['fwd']['past_cbar'] is None and J[k]['runs']['fwd']['excluded'] == []
            and J[k]['runs']['fwd']['nsteps'] == J[k]['n0'] == math.ceil(dur[32] / J[k]['h0'])
            for k in ['set_record.json'] + ['set_%d.json' % d for d in SETS]))
    # 5 RESULT_mirror.md
    add(5, "RESULT_mirror.md is its generator's output from these files, byte for byte", F['generated'] == Rt)
    o_no = [d for d in judged if not summ[d]['beside']]
    o_ok = [d for d in judged if summ[d]['beside']]
    lst = lambda xs: ', '.join(str(x) for x in xs[:-1]) + ' and ' + str(xs[-1]) if len(xs) > 1 else str(xs[0])   # noqa: E731
    add(5, "the outcome's counts, recomputed",
        '| Sets judged | %d of 8 |' % len(judged) in Rt
        and '| The read passes: both fits admit, and the centre agrees | %d of %d |' % (len(judged) - len(failing), len(judged)) in Rt
        and "| The record's paired set, set 0 | judged; the read passes |" in Rt and summ[0]['judged'] and summ[0]['passes']
        and "| Passes where the forward read along M8.20.1's draw was refused | %d: sets %s |" % (len(o_no), lst(o_no)) in Rt
        and '| Fails where that read admitted | none of %d: sets %s |' % (len(o_ok), lst(o_ok)) in Rt)
    have = all(cent[d] for d in SETS) and all(besc[d] for d in o_ok)
    es = [cent[d]['e'] / b for d in SETS] if have else [0.0]
    tw_ok = [d for d in range(1, 8) if json.loads(F['tw']['set_%d.json' % d])['centres']['two'] and json.loads(F['tw']['set_%d.json' % d])['centres']['two']['agrees']]
    below_tw = [json.loads(F['tw']['set_%d.json' % d])['centres']['two']['error_bg'] - cent[d]['e'] / b for d in tw_ok] if have else [0.0]
    below_o = [(besc[d]['e'] - cent[d]['e']) / b for d in o_ok] if have else [0.0]
    m1 = re.search(r'In the eight sets it lies ([0-9.]+) to ([0-9.]+) `b_g` above the stored centre, and its change on the first nine tenths is at most '
                   + NUM + r' `b_g`.*?In sets ([0-9, and]+), where the two-way read admitted, it lies ' + NUM + ' to ' + NUM
                   + r" `b_g` below the two-way read's centre\. In sets [0-9 and]+, where the forward read along M8.20.1's draw admitted, that read's "
                   r"centre lay ([0-9.]+) and ([0-9.]+) `b_g` above the stored centre, and the paired read's lies ([0-9.]+) and ([0-9.]+) `b_g` below it\.", Rt)
    add(5, "item 1's centres recomputed: the paired read's, against the two-way read's and the forward read's along M8.20.1's draw",
        m1 is not None and have and all(cent[d]['agrees'] and cent[d]['cf'].real > stored.real for d in SETS)
        and near(float(m1.group(1)), min(es), absl=6e-4) and near(float(m1.group(2)), max(es), absl=6e-4)
        and near(num(m1.group(3)), max(abs(cent[d]['cf'] - cent[d]['cl']) / b for d in SETS))
        and m1.group(4) == lst(tw_ok) and near(num(m1.group(5)), min(below_tw)) and near(num(m1.group(6)), max(below_tw))
        and len(o_ok) == 2 and all(near(float(m1.group(7 + i)), besc[d]['e'] / b, absl=6e-4) for i, d in enumerate(o_ok))
        and all(near(float(m1.group(9 + i)), x, absl=6e-3) for i, x in enumerate(below_o)))

    def minfr(fr):
        return min(f for p, f in zip(fr['slow'], fr['fractions']) if ci.z(p).real < 0)

    def other(d):
        return theirs if d == 0 else json.loads(F['tw']['set_%d.json' % d])['reads']['fwd']

    tab = re.findall(r'^\| (\d) \| ' + ' \\| '.join([NUM] * 2 + [NUM + '(, five)?'] * 2) + r' \|$', Rt, re.M)
    t_ok = len(tab) == 8
    for row in tab if t_ok else []:
        d = int(row[0])
        fr, ofr = J['set_%d.json' % d]['reads']['fwd'], other(d)
        t_ok &= all(near(num(row[1 + i]), minfr(fr[k])) for i, k in enumerate(FITS))
        t_ok &= all(near(num(row[3 + 2 * i]), minfr(ofr[k])) and (row[4 + 2 * i] == ', five') == (len(ofr[k]['slow']) == 5) for i, k in enumerate(FITS))
    add(5, "item 2's table of fractions at t = 0 recomputed from each fit's gated eigenvalues, paired and along M8.20.1's draw", t_ok)

    def three(fr):
        zs = [ci.z(p) for p in fr['slow']]
        return sum(x.real > 0 for x in zs) == 3 and sum(x.real < 0 for x in zs) == 3

    def rng(fr, left):
        x = [ci.z(p).real for p in fr['slow'] if (ci.z(p).real < 0) == left]
        return (max(x) - min(x)) / b

    def mirror(fr):
        zs = [ci.z(p) for p in fr['slow']]
        right, left = [x for x in zs if x.real > 0], [x for x in zs if x.real < 0]
        return min(max(abs(l + r.conjugate()) for r, l in zip(right, p)) for p in itertools.permutations(left)) / b

    P = [J['set_%d.json' % d]['reads']['fwd'][k] for d in SETS for k in FITS]
    Q = [other(d)[k] for d in SETS for k in FITS if three(other(d)[k])]
    p_ok = all(three(f) for f in P)
    P = [f for f in P if three(f)]
    m3 = re.search(r'Its range, the peak to peak of its real parts, is ' + NUM + ' to ' + NUM + r" `b_g` in the paired fits; along M8.20.1's draw, "
                   r'where a fit held six, it was ' + NUM + ' to ' + NUM + r" `b_g`\. The forward-growing half's is " + NUM + ' to ' + NUM
                   + r" `b_g` paired\. The mirror pairing's least largest distance, `readcore.measures`' mirror, is " + NUM + ' to ' + NUM
                   + r" `b_g` in every paired fit.*?holds in (\d+) paired fits of 16, and held in every fit that held six along M8.20.1's draw, (\d+) of 16\.", Rt)
    vals = [[rng(f, True) for f in P], [rng(f, True) for f in Q], [rng(f, False) for f in P], [mirror(f) for f in P]]
    add(5, "item 3's ranges, mirror distances and pattern counts recomputed",
        m3 is not None and p_ok and all(near(num(m3.group(1 + 2 * i)), min(v)) and near(num(m3.group(2 + 2 * i)), max(v)) for i, v in enumerate(vals))
        and int(m3.group(9)) == sum(ci.pattern(f, b) for f in P) and int(m3.group(10)) == sum(ci.pattern(f, b) for f in [other(d)[k] for d in SETS for k in FITS]) == len(Q)
        and all(ci.pattern(f, b) for f in Q) and '3. **The forward-decaying half is tight against `b_g`.**' in Rt)
    add(5, 'what follows quotes § 4 for this reading, and the note claims no other reading',
        HOLD in D and ('§ 4 for this reading: "%s"' % HOLD) in Rt and NAMES[1] not in Rt)
    # 6 the implementation's record
    ib = [(i, n) for i, n, c in ci.checks(F['impl']) if not c]
    add(6, "tools/check_mirror_impl.py on these files: ALL PASS, its script the run's", not ib and ci.sha(F['impl']['mirror_read.py']) == me)
    src_ = T['mirror_read.py'].decode('utf-8')
    add(6, "the fix after the implementation review in the script that ran: a stop at any number, before a complete run is asked",
        ci.STOP_FIRST in src_ and ci.COMPLETE_FIRST not in src_ and src_.index('    if not repro_ok:\n') < src_.index(ci.STOP_FIRST))
    return out


def report(out):
    lines = ['%s  %d  %s' % ('PASS' if c else 'FAIL', i, n) for i, n, c in out]
    bad = sum(not c for _, _, c in out)
    lines.append('--- %d checks, %d failed; %s' % (len(out), bad, 'ALL PASS' if not bad else 'FAILED'))
    return '\n'.join(lines), bad


def ed(F, k, old, new):
    assert old in F[k], (k, old)
    return dict(F, **{k: F[k].replace(old, new, 1)})


def ed_bytes(F, where, k, old, new):
    assert old in F[where][k], (where, k, old)
    return dict(F, **{where: dict(F[where], **{k: F[where][k].replace(old, new, 1)})})


def ed_run(F, k, f):
    """A run output edited, and its logged SHA-256 moved with it, so that only the regrading can see it."""
    ci = F['ci']
    j = json.loads(F['run'][k])
    f(j)
    new = json.dumps(j, indent=1).encode('utf-8')
    oh, nh = ci.sha(F['run'][k]), ci.sha(new)
    run = {n: (new if n == k else v.replace(oh.encode(), nh.encode()) if n.endswith('.out') else v) for n, v in F['run'].items()}
    return dict(F, run=run)


def low_left(j):
    """One forward-decaying gated eigenvalue's fraction in set 2's fit on all the observations set below the gate, in
    the fit's every record of it, as if the fit had held five."""
    f = j['reads']['fwd']['full']
    i = next(i for i, p in enumerate(f['slow']) if p[0] < 0)
    f['fractions_all'][f['admitted'][i]] = 5e-4
    for key in ('admitted', 'slow', 'fractions', 'fractions_last'):
        del f[key][i]


ARMS = [
    (1, 'a dash in the result', lambda F: ed(F, 'RESULT_mirror.md', 'Read after the run.', 'Read after the run – ')),
    (2, 'the script edited after its run', lambda F: ed_bytes(F, 'scripts', 'mirror_read.py', b'MIN_JUDGED = 5', b'MIN_JUDGED = 5 ')),
    (2, 'a run output edited', lambda F: ed_bytes(F, 'run', 'repro.json', b'"passed": true', b'"passed":  true')),
    (2, "a two-way run file edited", lambda F: ed_bytes(F, 'tw', 'set_3.json', b'"set": "3"', b'"set":  "3"')),
    (3, 'a forward-decaying mode dropped below the gate', lambda F: ed_run(F, 'set_2.json', low_left)),
    (3, 'a paired admission flipped', lambda F: ed_run(F, 'set_5.json', lambda j: j['reads']['fwd']['floor']['admission'].update(ok=False))),
    (3, 'a set below the line counted as judged', lambda F: ed_run(F, 'set_4.json', lambda j: j['excitation'].update(
        values=[[j['excitation']['values'][0][0], j['excitation']['values'][0][1], 0.009], j['excitation']['values'][1]], smallest=[0.009, j['excitation']['smallest'][1]]))),
    (3, "a read beside flipped", lambda F: ed_run(F, 'set_3.json', lambda j: j['beside'].update(admits=False))),
    (3, 'the reading changed', lambda F: ed_run(F, 'reading.json', lambda j: j.update(reading='The mirror read stops'))),
    (3, 'a pair moved', lambda F: ed_run(F, 'reading.json', lambda j: j['pairs'].update(passes_where_refused=[0, 1, 2, 3, 4, 5, 6]))),
    (4, 'the reproduction loosened', lambda F: ed_run(F, 'set_record.json', lambda j: j['reads']['fwd']['floor']['slow'][0].__setitem__(0, j['reads']['fwd']['floor']['slow'][0][0] + 1e-6))),
    (4, 'a control over its line', lambda F: ed_run(F, 'set_6.json', lambda j: j['runs']['fwd']['control7'].update(worst=2e-10))),
    (5, "the result's pairs", lambda F: ed(F, 'RESULT_mirror.md', "was refused | 6: sets 0, 1, 2, 4, 5 and 6 |", "was refused | 5: sets 0, 1, 2, 4 and 5 |")),
    (5, "item 1's centre misstated", lambda F: ed(F, 'RESULT_mirror.md', 'it lies 0.535 to 0.541 `b_g` above', 'it lies 0.535 to 0.551 `b_g` above')),
    (5, "a fraction misstated", lambda F: ed(F, 'RESULT_mirror.md', '| 3 | 0.45 | 0.98 |', '| 3 | 0.45 | 0.89 |')),
    (5, "item 3's range misstated", lambda F: ed(F, 'RESULT_mirror.md', "where a fit held six, it was 0.24 to", "where a fit held six, it was 0.42 to")),
    (6, "the implementation's record edited", lambda F: dict(F, impl=F['ci'].ed(F['impl'], 'tools/dev_mirror/dev.out', 'dev: ALL PASS', 'dev: FAILED'))),
    (6, "the readings' old order in the script", lambda F: ed_bytes(F, 'scripts', 'mirror_read.py', F['ci'].STOP_FIRST.encode(), F['ci'].COMPLETE_FIRST.encode())),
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
