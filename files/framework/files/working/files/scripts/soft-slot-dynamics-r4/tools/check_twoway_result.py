"""Check the two-way read's run against DESIGN_twoway_v3.md from its outputs alone: the terms regraded from the sets'
slow eigenvalues by readcore's rules and § 4's lines, without twoway_read.py; RESULT_twoway.md against its generator and
its key figures recomputed. Standard library only, offline, seconds. The rules (gates_hold to close) are the
implementation review's check's, copied unchanged.

Usage: python3 -I -B tools/check_twoway_result.py <paper3_r4 folder> [--arms]
Items: 1 form; 2 provenance: the script, c3_read.py and the design by SHA-256 against every log, a clean checkout at the
pin's trees in each, every output against the SHA-256 logged when it was written, the C3 read's run files at their landed
SHA-256s; 3 the terms and the reading, regraded; 4 the reproduction, the round trip and the controls; 5 RESULT_twoway.md.
--arms plants defects in copies held in memory and expects each to turn the named item red."""
import ast, hashlib, importlib.util, itertools, json, os, re, sys

RUN = 'out/twoway_20261215T161409Z/'
C3RUN = 'out/run_20261214T184437Z/'
LOGS = ['start.out', 'job_1.out', 'job_2.out', 'job_3.out', 'job_4.out', 'assemble.out']
OUTS = ['set_record.json', 'repro.json', 'r1.json'] + ['set_%d.json' % d for d in range(1, 8)] + ['reading.json']
C3F = ['job_fwd.out', 'job_bwd.out', 'set_fwd_1.json', 'set_bwd_1.json', 'reading.json']
TEXTS = ['RESULT_twoway.md', 'DESIGN_twoway_v3.md']
NAMES = ('The two-way read holds where the forward read stops', 'Both reads hold', 'The two-way read stops')
FITS = ('full', 'floor')
SETS = ['record'] + list(range(1, 8))


def mod(folder, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(folder, 'tools', name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def consts(src):
    out = {}
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            try:
                out[n.targets[0].id] = ast.literal_eval(n.value)
            except ValueError:
                pass
    return out


def logged(texts):
    """Every 'sha256 <hash> <name>' line of the given logs."""
    out = {}
    for t in texts:
        for line in t.splitlines():
            m = re.match(r'sha256 ([0-9a-f]{64}) (\S+)$', line.strip())
            if m:
                out[m.group(2)] = m.group(1)
    return out


def z(p):
    return complex(p[0], p[1])


def rep(x):
    return complex(abs(x.real), abs(x.imag))


def gates_hold(fr, C):
    """A fit record's gated eigenvalues are Fit.admitted's: inside the slow circle, with a fraction at least the gate."""
    lam = [z(p) for p in fr['eigenvalues']]
    idx = [j for j, (x, f) in enumerate(zip(lam, fr['fractions_all'])) if abs(x) < C['SLOW_RADIUS'] and f >= C['MODE_FRACTION']]
    return (idx == fr['admitted'] and [[lam[j].real, lam[j].imag] for j in idx] == fr['slow']
            and [fr['fractions_all'][j] for j in idx] == fr['fractions'])


def six_holds(zs):
    return len(zs) == 6 and sum(x.real > 0 for x in zs) == 3 and sum(x.real < 0 for x in zs) == 3


def admits(zs, fr, b, C):
    """readcore.admit on one real group of size 3, by its rules: the gates, the rank, the class line, the signs and the
    mirror. (ok, the centre, or None)."""
    zs = [x for x, f in zip(zs, fr) if abs(x) < C['SLOW_RADIUS'] and f >= C['MODE_FRACTION']]
    if len(zs) != 6 or max(abs(x.imag) for x in zs) > C['CLASS_LINE'] * b:
        return False, None
    right, left = [x for x in zs if x.real > 0], [x for x in zs if x.real < 0]
    if len(right) != 3 or len(left) != 3:
        return False, None
    best = min(max(abs(l + r.conjugate()) for r, l in zip(right, p)) for p in itertools.permutations(left))
    return (True, sum(rep(x) for x in zs) / 6) if best <= b else (False, None)


def close(a, b, rel=1e-12):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-300)



def load(folder):
    rd = lambda p: open(os.path.join(folder, p), 'rb').read()   # noqa: E731
    F = {k: rd(k).decode('utf-8') for k in TEXTS}
    F['scripts'] = {k: rd(k) for k in ('twoway_read.py', 'c3_read.py')}
    F['run'] = {k: rd(RUN + k) for k in LOGS + OUTS}
    F['run_listed'] = sorted(os.listdir(os.path.join(folder, RUN)))
    F['memory'] = rd(RUN.rstrip('/') + '.memory.txt').decode('utf-8')
    F['c3'] = {k: rd(C3RUN + k) for k in C3F}
    F['tw'] = {k: rd('sources_twoway/' + k) for k in ('r4_record_SHA256SUMS', 'score_C3_eps2_N16.json')}
    F['readcore'] = rd('sources/readcore.py').decode('utf-8')
    F['generated'] = mod(folder, 'make_result_twoway').build(folder)
    return F


def checks(F):
    out = []
    add = lambda i, n, c: out.append((i, n, bool(c)))   # noqa: E731
    Rt, D = F['RESULT_twoway.md'], F['DESIGN_twoway_v3.md']
    C = consts(F['readcore'])
    # 1 form
    add(1, 'no em or en dash in the result', not re.search('[—–]', Rt))
    add(1, "the result's status and its registered outcome", Rt.startswith("# R4's stop at C3: the two-way read along fresh directions, the result\n\n**Status (2026-12-15):** run once, `out/twoway_20261215T161409Z/`")
        and '## The registered outcome\n\n**The two-way read stops.**' in Rt)
    # 2 provenance
    me, c3s, ds = sha(F['scripts']['twoway_read.py']), sha(F['scripts']['c3_read.py']), sha(D)
    X = F['run']
    heads = [X[k].decode('utf-8').split('\n')[:2] for k in LOGS]
    add(2, "every log opens with the script's, c3_read.py's and the design's SHA-256, at N = 32, and a clean checkout at the pin's trees",
        all(('twoway_read.py %s; c3_read.py %s; design %s' % (me, c3s, ds)) in h[0] and 'REHEARSAL' not in h[0] and 'clean True' in h[1]
            and 'False' not in h[1] and "c3_read.py {'frozen': True, 'landed': True}" in h[1] and 'MIT checkout 2eb8c823' in h[1] for h in heads))
    held = logged(X[k].decode('utf-8') for k in LOGS if k != 'start.out')
    add(2, 'every output at the SHA-256 its job logged, and nothing else in the folder',
        all(held.get(k) == sha(X[k]) for k in OUTS) and F['run_listed'] == sorted(LOGS + OUTS))
    sums = dict((p, h) for h, p in (l.split('  ', 1) for l in F['tw']['r4_record_SHA256SUMS'].decode('utf-8').splitlines()))
    c3held = logged(F['c3'][k].decode('utf-8') for k in ('job_fwd.out', 'job_bwd.out'))
    add(2, "the C3 read's run files at their logged and landed SHA-256s, and c3_read.py at its landed one",
        all(c3held.get(k) == sha(F['c3'][k]) for k in ('set_fwd_1.json', 'set_bwd_1.json'))
        and all(sums.get(C3RUN + k) == sha(v) for k, v in F['c3'].items()) and sums.get('c3_read.py') == c3s)
    add(2, 'every job ended done, and the memory sampled for its four processes',
        all(re.search(r'^end \S+: done$', X['job_%d.out' % j].decode('utf-8'), re.M) for j in range(1, 5))
        and len(set(re.findall(r'^\s+(\d+) \d+$', F['memory'], re.M))) == 4)
    J = {k: json.loads(X[k]) for k in OUTS}
    c3r = json.loads(F['c3']['reading.json'])
    b, stored = J['set_record.json']['b'], complex(*c3r['jacobian']['stored_centre'])
    # 3 the terms, regraded
    dep = json.loads(F['tw']['score_C3_eps2_N16.json'])
    e16, h16 = dep['groups'][0]['by_read']['1']['error'], dep['h0']
    lines_ok = ('`B = b_g + 2|e₁₆|(h₀/h₁₆)²`' in D and 'the centre\'s change from all the observations to the first nine tenths at most `B/10`' in D
                and '| the reproduction or the round trip failed, or fewer than five sets judged | | not read |' in D
                and '| stops | holds or stops | **The two-way read stops** |' in D and C['MODE_FRACTION'] == 1e-3 and C['SLOW_RADIUS'] == 1.0)
    add(3, "§ 4's lines and readcore's gates as the check reads them", lines_ok and dep['point'] == 'C3 eps=2 N=16' and dep['passed'] is True)
    summ, sets_ok = {}, True
    for d in SETS:
        s = J['set_%s.json' % d]
        R = s['reads']
        ok_all = all(gates_hold(R[w][k], C) for w in R for k in FITS)
        ok_all &= s['drawn_by'] == ("member.directions, guard.member_rng(20261215, 'directions', 'R4', 32, 'C3', 2.0, %d)" % d
                                    if d != 'record' else "the record's fixed.json")
        res = {}
        for w in ('fwd', 'bwd'):
            res[w] = {}
            for k in FITS:
                ok, c = admits([z(p) for p in R[w][k]['slow']], R[w][k]['fractions'], b, C)
                ok_all &= ok == R[w][k]['admission']['ok']
                res[w][k] = (ok, c)
        res['two'] = {}
        for k in FITS:
            zf, zb = [z(p) for p in R['fwd'][k]['slow']], [z(p) for p in R['bwd'][k]['slow']]
            tw = s['two_way'][k]
            if not (six_holds(zf) and six_holds(zb)):
                ok_all &= tw['formed'] is False and tw['admission']['ok'] is False
                res['two'][k] = (False, None)
                continue
            six = [x for x in zf if x.real > 0] + [-x for x in zb if x.real > 0]
            fr = ([f for x, f in zip(zf, R['fwd'][k]['fractions']) if x.real > 0]
                  + [f for x, f in zip(zb, R['bwd'][k]['fractions']) if x.real > 0])
            ok_all &= tw['formed'] is True and [z(p) for p in tw['six']] == six and tw['fractions'] == fr
            ok, c = admits(six, fr, b, C)
            ok_all &= ok == tw['admission']['ok']
            res['two'][k] = (ok, c)
        agrees = {}
        for w in ('fwd', 'bwd', 'two'):
            rc_ = s['centres'][w]
            if not all(res[w][k][0] for k in FITS):
                ok_all &= rc_ is None
                agrees[w] = False
                continue
            cf, cl = res[w]['full'][1], res[w]['floor'][1]
            Bd = b + 2.0 * e16 * (s['h0'] / h16) ** 2
            e, fl = abs(cf - stored), abs(cf - cl)
            agrees[w] = e <= Bd and fl <= 0.1 * Bd
            ok_all &= (rc_ is not None and abs(z(rc_['centre']) - cf) <= 1e-15 and abs(z(rc_['centre_floor']) - cl) <= 1e-15
                       and z(rc_['stored']) == stored and close(rc_['bound'], Bd) and rc_['agrees'] == agrees[w])
        summ[d] = dict(judged=not any(s['runs'][w]['excluded'] for w in s['runs']), fwd=all(res['fwd'][k][0] for k in FITS),
                       bwd=all(res['bwd'][k][0] for k in FITS), two=all(res['two'][k][0] for k in FITS), agrees=agrees['two'])
        sets_ok &= ok_all
    add(3, 'every set regraded: the gates, the draws, the admissions, the two-way six and the centres as written', sets_ok)
    fresh = list(range(1, 8))
    jd = [d for d in fresh if summ[d]['judged']]
    two_h = all(summ[d]['two'] and summ[d]['agrees'] for d in jd)
    fwd_h = all(summ[d]['fwd'] for d in jd)
    rp, r1 = J['repro.json'], J['r1.json']
    want = None if not (rp['passed'] and r1['passed'] and len(jd) >= 5) else (NAMES[2] if not two_h else NAMES[1] if fwd_h else NAMES[0])
    rdg = J['reading.json']
    add(3, 'the reading regraded: %s' % want, want == NAMES[2] and rdg['reading'] == want and rdg['judged'] == jd and rdg['missing'] == []
        and all(re.match(r'end \S+: done$', rdg['jobs'][j]) for j in '1234')
        and [rdg['counts'][k] for k in ('fwd_admits', 'bwd_admits', 'two_admits', 'two_agrees')]
        == [sum(summ[d][k] for d in jd) for k in ('fwd', 'bwd', 'two', 'agrees')]
        and ('READING: %s' % want) in X['assemble.out'].decode('utf-8'))
    # 4 the reproduction, the round trip and the controls
    rec = J['set_record.json']
    theirs = {'fwd': json.loads(F['c3']['set_fwd_1.json'])['reads']['fwd'], 'bwd': json.loads(F['c3']['set_bwd_1.json'])['reads']['bwd']}
    rows = []
    for w in ('fwd', 'bwd'):
        for k in FITS:
            a, t = [z(p) for p in rec['reads'][w][k]['slow']], [z(p) for p in theirs[w][k]['slow']]
            big = min(max(abs(x - y) for x, y in zip(a, p)) for p in itertools.permutations(t)) / b if len(a) == len(t) == 6 else None
            rows.append(big is not None and big <= 1e-2 and rec['reads'][w][k]['eigenvalues'] == theirs[w][k]['eigenvalues'])
    add(4, "the reproduction recomputed: the record's set's four fits the C3 read's bit for bit, within 10⁻² b_g, not excluded; passed",
        all(rows) and rec['excluded'] == [] and rp['passed'] is True and b == c3r['b'])
    add(4, 'the round trip on set 1 within 10⁻¹⁰', r1['passed'] is True and r1['set'] == 1 and r1['rev'] <= 1e-10)
    add(4, 'controls 1 and 7 within their lines in every set and read, no run past C-bar, every run finished',
        all(J['set_%s.json' % d]['runs'][w]['control1']['worst'] <= 1e-11 and J['set_%s.json' % d]['runs'][w]['control7']['worst'] <= 1e-10
            and J['set_%s.json' % d]['runs'][w]['past_cbar'] is None and J['set_%s.json' % d]['runs'][w]['excluded'] == []
            for d in SETS for w in ('fwd', 'bwd')))
    # 5 RESULT_twoway.md
    add(5, 'RESULT_twoway.md is its generator\'s output from these files, byte for byte', F['generated'] == Rt)
    sub = []
    for d in SETS:
        for w in ('fwd', 'bwd'):
            for k in FITS:
                f = J['set_%s.json' % d]['reads'][w][k]
                for p, fr in zip(f['eigenvalues'], f['fractions_all']):
                    x = z(p)
                    if abs(x) < C['SLOW_RADIUS'] and fr < C['MODE_FRACTION']:
                        sub.append((d, w, k, x, fr))
    tab = [t[:5] + (t[5].translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')),) for t in re.findall(
        r'^\| (\d) \| (forward|backward) \| (all|first nine tenths) \| ([0-9.]+) \| ([0-9.]+) × 10⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+) \|$', Rt, re.M)]
    add(5, "the table of the sixth below the gate, recomputed: every eigenvalue inside the slow circle below the fraction gate",
        len(tab) == len(sub) == 6 and all(
            str(d) == t[0] and {'fwd': 'forward', 'bwd': 'backward'}[w] == t[1] and {'full': 'all', 'floor': 'first nine tenths'}[k] == t[2]
            and abs(float(t[3]) - (abs(x.real) - stored.real) / b) <= 0.05 * float(t[3]) and abs(float(t[4]) * 10 ** -int(t[5]) - fr) <= 0.051 * fr
            for (d, w, k, x, fr), t in zip(sorted(sub, key=lambda x: (x[0], x[1] == 'bwd', x[2] == 'floor')), tab)))
    two_ok = [d for d in jd if summ[d]['two'] and summ[d]['agrees']]
    gap = max(abs(z(J['set_%d.json' % d]['centres']['bwd']['centre']) - z(J['set_%d.json' % d]['centres']['two']['centre'])) / b for d in two_ok)
    m = re.search(r"The backward read's centre lies within ([0-9.]+) × 10⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+) `b_g` of the two-way read's", Rt)
    stated = float(m.group(1)) * 10 ** -int(m.group(2).translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789'))) if m else None
    third = sorted((J['set_%d.json' % d]['excitation']['values'][0][2], d) for d in jd)
    nf = sorted(d for d in jd if not all(J['set_%d.json' % d]['two_way'][k]['formed'] for k in FITS))
    add(5, "item 1's distance between the backward and two-way centres, and item 4's ordering, recomputed",
        stated is not None and abs(stated - gap) <= 0.05 * gap
        and sorted(d for _, d in third[:2]) == nf == [2, 4] and third[2][1] == 5
        and "4. **The excitation's third singular value is smallest in sets %d and %d, by a narrow margin.**" % (third[0][1], third[1][1]) in Rt)
    add(5, "the outcome's counts, recomputed",
        '| The two-way read admits, its centre agreeing | %d of 7: sets %s |' % (len(two_ok), ', '.join(map(str, two_ok[:-1])) + ' and ' + str(two_ok[-1])) in Rt
        and '| The forward read admits | %d of 7: sets 3 and 7 |' % sum(summ[d]['fwd'] for d in jd) in Rt
        and '| The backward read admits | %d of 7: sets 1, 3, 5, 6 and 7 |' % sum(summ[d]['bwd'] for d in jd) in Rt
        and 'in sets 2 and 4 its six are not formed' in Rt)
    add(5, 'what follows quotes § 4 for this reading, and the note claims no reading beyond it',
        "Paper 3 cannot then report the triple by it, and the cause of `R4`'s stop stays OPEN. Which gate or test refused the two-way read, in which set and fit, is where the next design starts." in D
        and "\"Paper 3 cannot then report the triple by it, and the cause of `R4`'s stop stays OPEN. Which gate or test refused the two-way read, in which set and fit, is where the next design starts.\"" in Rt
        and not any(n in Rt for n in (NAMES[0], NAMES[1])))
    return out


def report(out):
    lines = ['%s  %d  %s' % ('PASS' if c else 'FAIL', i, n) for i, n, c in out]
    bad = sum(not c for _, _, c in out)
    lines.append('--- %d checks, %d failed; %s' % (len(out), bad, 'ALL PASS' if not bad else 'FAILED'))
    return '\n'.join(lines), bad


def ed(F, k, old, new):
    assert old in F[k], (k, old)
    return dict(F, **{k: F[k].replace(old, new, 1)})


def ed_run(F, k, f):
    """A run output edited, and its logged SHA-256 moved with it, so that only the regrading can see it."""
    j = json.loads(F['run'][k])
    f(j)
    new = json.dumps(j, indent=1).encode('utf-8')
    oh, nh = sha(F['run'][k]), sha(new)
    run = {n: (new if n == k else v.replace(oh.encode(), nh.encode()) if n.endswith('.out') else v) for n, v in F['run'].items()}
    return dict(F, run=run)


def ed_bytes(F, where, k, old, new):
    assert old in F[where][k], (where, k, old)
    return dict(F, **{where: dict(F[where], **{k: F[where][k].replace(old, new, 1)})})


ARMS = [
    (1, 'a dash in the result', lambda F: ed(F, 'RESULT_twoway.md', 'Read after the run.', 'Read after the run – ')),
    (2, 'the script edited after its run', lambda F: ed_bytes(F, 'scripts', 'twoway_read.py', b'MIN_JUDGED = 5', b'MIN_JUDGED = 5 ')),
    (2, 'a run output edited', lambda F: ed_bytes(F, 'run', 'r1.json', b'"set": 1', b'"set":  1')),
    (2, "a C3 run file edited", lambda F: ed_bytes(F, 'c3', 'set_fwd_1.json', b'"direction": "fwd"', b'"direction":  "fwd"')),
    (3, 'a sub-gate fraction raised to pass', lambda F: ed_run(F, 'set_2.json', lambda j: j['reads']['fwd']['full']['fractions_all'].__setitem__(
        min(range(len(j['reads']['fwd']['full']['fractions_all'])), key=lambda i: j['reads']['fwd']['full']['fractions_all'][i] if abs(complex(*j['reads']['fwd']['full']['eigenvalues'][i])) < 1 else 9), 0.5))),
    (3, "a two-way admission flipped", lambda F: ed_run(F, 'set_3.json', lambda j: j['two_way']['floor']['admission'].update(ok=False))),
    (3, 'the reading changed', lambda F: ed_run(F, 'reading.json', lambda j: j.update(reading='The two-way read holds where the forward read stops'))),
    (3, 'a count changed', lambda F: ed_run(F, 'reading.json', lambda j: j['counts'].update(two_agrees=7))),
    (4, 'the reproduction loosened', lambda F: ed_run(F, 'set_record.json', lambda j: j['reads']['bwd']['floor']['slow'][0].__setitem__(0, j['reads']['bwd']['floor']['slow'][0][0] + 1e-6))),
    (4, 'a control over its line', lambda F: ed_run(F, 'set_5.json', lambda j: j['runs']['bwd']['control7'].update(worst=2e-10))),
    (5, "the result's counts", lambda F: ed(F, 'RESULT_twoway.md', '| The forward read admits | 2 of 7', '| The forward read admits | 3 of 7')),
    (5, "a sixth's fraction misstated", lambda F: ed(F, 'RESULT_twoway.md', '| 4 | backward | all | 0.579 | 7.1 × 10⁻⁴ |', '| 4 | backward | all | 0.579 | 9.1 × 10⁻⁴ |')),
    (5, "item 1's distance misstated", lambda F: ed(F, 'RESULT_twoway.md', 'lies within 4.8 × 10⁻⁴ `b_g` of the two-way', 'lies within 3.6 × 10⁻⁴ `b_g` of the two-way')),
    (5, "item 4's heading reverted", lambda F: ed(F, 'RESULT_twoway.md', "4. **The excitation's third singular value is smallest in sets 4 and 2, by a narrow margin.**", '4. **The excitation does not separate sets 2 and 4.**')),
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
