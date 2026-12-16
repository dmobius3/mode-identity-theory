"""Check mirror_read.py and its development records against DESIGN_mirror_v3.md, the code it copies, the C3 read's and
the two-way read's files and M8.20.1's N = 16 score: the implementation review's check. Standard library only,
offline, seconds.

Usage: python3 -I -B tools/check_mirror_impl.py <folder> [--arms]
Items: 1 form; 2 provenance: the logs' headers, the landed list, every output at its logged SHA-256; 3 the code's
constants and lines, against the design and the code it copies; 4 the development run; 5 the rehearsal's paired draws:
their sources, frames, norms and values; 6 the rehearsal's reproduction, recomputed; 7 the rehearsal's reads,
recomputed: the gates, the admissions, the centres and (R1)'s tests, and the reads beside them; 8 the rehearsal's
reading, recomputed; 9 the failure paths at N = 16.
--arms plants defects in copies held in memory and expects each to turn the named item red."""
import ast, hashlib, itertools, json, math, os, re, sys

REH = 'tools/dev_mirror/rehearsal_n16/'
C3REH = 'tools/dev_c3/rehearsal_n16/'
TWREH = 'tools/dev_twoway/rehearsal_n16/'
STOP_FIRST = "    if failing:\n        return dict(out, reading=READINGS[1], why=f'the read fails in judged sets {failing}')\n    missing = [n for n in SETS if n not in sums]\n    if missing:\n        return dict(out, reading=None, why=f'the run is incomplete: sets {missing} have no output')\n"
COMPLETE_FIRST = "    missing = [n for n in SETS if n not in sums]\n    if missing:\n        return dict(out, reading=None, why=f'the run is incomplete: sets {missing} have no output')\n    if failing:\n        return dict(out, reading=READINGS[1], why=f'the read fails in judged sets {failing}')\n"
TEXTS = ('IMPLEMENTATION_mirror.md', 'DESIGN_mirror_v3.md', 'mirror_read.py', 'twoway_read.py',
         'c3_read.py', 'tools/dev_mirror/dev.out', 'tools/dev_mirror/failpath.sh', 'tools/dev_mirror/failpath.txt',
         'tools/dev_mirror/rehearsal.sh', 'tools/run_mirror.sh', 'tools/run_twoway.sh', 'sources/readcore.py',
         'sources/member.py', 'sources/n16_reads_run.out')
LOGS = ('start.out', 'job_1.out', 'job_2.out', 'job_3.out', 'job_4.out', 'assemble.out')
OUTS = ['set_record.json', 'repro.json'] + ['set_%d.json' % d for d in range(8)] + ['reading.json']
C3LOGS = ('job_fwd.out', 'job_bwd.out')
TWLOGS = ('job_1.out', 'job_2.out', 'job_3.out', 'job_4.out')
FITS = ('full', 'floor')
NAMES = ('The mirror read holds', 'The mirror read stops')
FP = ('tools/dev_mirror/failpath_gate/', 'tools/dev_mirror/failpath_incomplete/')


def load(folder):
    F = {k: open(os.path.join(folder, k), encoding='utf-8').read() for k in TEXTS}
    F['reh'] = {k: open(os.path.join(folder, REH, k), 'rb').read() for k in LOGS + tuple(OUTS)}
    F['reh_listed'] = sorted(os.listdir(os.path.join(folder, REH)))
    F['c3reh'] = {k: open(os.path.join(folder, C3REH, k), 'rb').read() for k in C3LOGS + ('set_fwd_1.json',)}
    F['twreh'] = {k: open(os.path.join(folder, TWREH, k), 'rb').read() for k in TWLOGS + tuple('set_%d.json' % d for d in range(1, 8))}
    F['src'] = {k: open(os.path.join(folder, k), 'rb').read() for k in ('sources_mirror/r4_record_SHA256SUMS', 'sources_twoway/score_C3_eps2_N16.json',
                                                                       'sources/m8_20_1_FROZEN.json', 'sources/fixed_C3_eps2_N16.json')}
    F['fp'] = {f: {k: open(os.path.join(folder, f, k), 'rb').read() for k in os.listdir(os.path.join(folder, f))} for f in FP}
    return F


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


def body(src, name):
    """A function's body lines, stripped, from its source."""
    m = re.search(r'^def %s\(.*?\n((?:    .*\n|\n)+)' % name, src, re.M)
    return [l.strip() for l in m.group(1).split('\n') if l.strip()] if m else []


def centre_terms(fr, b, C, stored, e16, h16, h0):
    """A read's admissions in both fits by readcore's rules and, where both admit, its centre and (R1)'s two tests."""
    res = {k: admits([z(p) for p in fr[k]['slow']], fr[k]['fractions'], b, C) for k in FITS}
    if not all(res[k][0] for k in FITS):
        return res, None
    cf, cl = res['full'][1], res['floor'][1]
    B = b + 2.0 * e16 * (h0 / h16) ** 2
    e, fl = abs(cf - stored), abs(cf - cl)
    return res, dict(cf=cf, cl=cl, B=B, value=e <= B, resolved=fl <= 0.1 * B, agrees=e <= B and fl <= 0.1 * B, e=e)


def centre_held(rc_, t, stored, b):
    """A recorded centre test against its recomputation."""
    if t is None:
        return rc_ is None
    return (rc_ is not None and abs(z(rc_['centre']) - t['cf']) <= 1e-15 and abs(z(rc_['centre_floor']) - t['cl']) <= 1e-15
            and z(rc_['stored']) == stored and close(rc_['bound'], t['B']) and rc_['value'] == t['value']
            and rc_['resolved'] == t['resolved'] and rc_['agrees'] == t['agrees'] and close(rc_['error_bg'] * b, t['e'], 1e-9))


def pattern(fr, b):
    """The record's pattern in a fit, by c3_read.halves and c3_read.against: six, and the left half's range at least
    100 times the right half's, and not zero."""
    lams = [z(p) for p in fr['slow']]
    right, left = [x.real for x in lams if x.real > 0], [x.real for x in lams if x.real < 0]
    if not (len(lams) == 6 and len(right) == 3 and len(left) == 3):
        return False
    g, d = (max(right) - min(right)) / b, (max(left) - min(left)) / b
    return d > 0 and d >= 100.0 * g


def checks(F):
    out = []
    add = lambda i, n, c: out.append((i, n, bool(c)))   # noqa: E731
    I, D, T, dv = F['IMPLEMENTATION_mirror.md'], F['DESIGN_mirror_v3.md'], F['mirror_read.py'], F['tools/dev_mirror/dev.out']
    reh = F['reh']
    rl = {k: reh[k].decode('utf-8') for k in LOGS}
    C = consts(F['sources/readcore.py'])
    dur = {m['N']: m['duration'] for m in json.loads(F['src']['sources/m8_20_1_FROZEN.json'])['members'] if (m['member'], m['eps']) == ('C3', 2.0)}
    # 1 form
    add(1, 'no em or en dash in the note or the script', not re.search('[—–]', I + T))
    add(1, "the note's status", I.startswith('# The mirror read: how `mirror_read.py` implements DESIGN_mirror_v3\n\n**Status (2026-12-16):** the implementation of the final design, `DESIGN_mirror_v3.md`, reviewed, with the reviews\' fix taken (`ADJUDICATION_mirror_impl.md`), and frozen for the run by its line in `LOG.md`. Nothing has been evolved at `N = 32`.'))
    # 2 provenance
    me, tws, c3s, ds = sha(T), sha(F['twoway_read.py']), sha(F['c3_read.py']), sha(D)
    sums = dict((p, h) for h, p in (l.split('  ', 1) for l in F['src']['sources_mirror/r4_record_SHA256SUMS'].decode('utf-8').splitlines()))
    heads = [dv.split('\n')[:2]] + [rl[k].split('\n')[:2] for k in LOGS]
    add(2, "every log opens with the script's, twoway_read.py's, c3_read.py's and the design's SHA-256, and a clean checkout at the pin's trees",
        all(('mirror_read.py %s; twoway_read.py %s; c3_read.py %s; design %s' % (me, tws, c3s, ds)) in h[0] and 'clean True' in h[1]
            and 'False' not in h[1] and "c3_read.py {'frozen': True, 'landed': True}" in h[1]
            and "twoway_read.py {'frozen': True, 'landed': True}" in h[1] for h in heads))
    add(2, "twoway_read.py and c3_read.py at the landed record's SHA-256s, and the C3 read's and the two-way read's rehearsal files at theirs",
        sums.get('twoway_read.py') == tws and sums.get('c3_read.py') == c3s and all(sums.get(C3REH + k) == sha(v) for k, v in F['c3reh'].items())
        and all(sums.get(TWREH + k) == sha(v) for k, v in F['twreh'].items()))
    held = logged(rl[k] for k in LOGS)
    add(2, 'every rehearsal output at the SHA-256 its job logged, and nothing else in the folder',
        all(held.get(k) == sha(reh[k]) for k in OUTS) and F['reh_listed'] == sorted(LOGS + tuple(OUTS)))
    # 3 the code
    K = consts(T)
    add(3, "the seed, the sets, the jobs, the line, the give-back, the line of five and the readings' names",
        K['SEED'] == 20261216 and 'SETS = tuple(range(8))' in T and K['MIN_JUDGED'] == 5 and K['LINE'] == 1e-2 and K['GIVE_BACK'] == 1e-14
        and K['JOBS'] == {'1': ['record', 0, 1], '2': [2, 3], '3': [4, 5], '4': [6, 7]} and K['READINGS'] == NAMES
        and all('| **%s** |' % n in D for n in NAMES) and "`guard.member_rng(20261216, 'directions', 'R4', 32, 'C3', 2.0, d)`" in D
        and K['TWOWAY_RUN'] == 'out/twoway_20261215T161409Z' and K['TWOWAY_REHEARSAL'] == TWREH.rstrip('/'))
    add(3, 'the paired draw as § 3 fixes it: the seed through guard.require_seed, the Haar frame, x and B_d', all(s in T for s in (
        "guard.require_seed(SEED, False, P['F'])",
        "O = haar(guard.member_rng(SEED, 'directions', P['slot'], P['N'], c3.STEM, c3.EPS, d))",
        'Qm, Rm = np.linalg.qr(rng.normal(size=(3, 3)))', 'return Qm * np.sign(np.diag(Rm))',
        'return np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)])',
        "out.append(finish(P, np.sqrt(2) * y / np.linalg.norm(y) + P['Bd'] @ O[:, i]))", "P['Bd'] = mb.target_basis(rec, near)")))
    mem = F['sources/member.py'].split('\n')
    fin, st_ = body(T, 'finish'), body(T, 'state')
    fr_ = body(F['twoway_read.py'], 'fresh')
    add(3, "the steps after x are member.directions' lines 132 to 137, and the state twoway_read.fresh's lines 178 to 182 and its n0",
        [l.strip() for l in mem[131:136]] == [l.replace('mb.charge_free(', 'charge_free(') for l in fin[3:8]]
        and mem[136].strip() == 'out.append((dc / nrm, dv / nrm))' and fin[8:] == ['return dc / nrm, dv / nrm']
        and [l.strip() for l in F['twoway_read.py'].split('\n')[177:182]] == st_[2:7] == fr_[3:8]
        and "n0=int(math.ceil(P['duration'] / h0)), held=None)" in F['twoway_read.py']
        and "n0=int(math.ceil(P['duration'] / h0)), held=None, drawn_by=drawn_by)" in T)
    add(3, "the line inclusive on member.excitation's values, both triples; the forward-decaying triple as § 3 finds it", all(s in T for s in (
        "share, values = mb.excitation(P['rec'], dirs, P['lam'], P['triples'])", 'clears = all(x >= LINE for x in smallest)',
        "judged=bool(fwd is not None and not s['excluded'] and clears)", "smallest = [float(min(v)) for v in s['excitation']['values']]",
        "mine = [gr for gr in rec['r']['groups'] if abs(complex(gr['centre']) + g.conjugate()) < 1e-6]",
        "if len(mine) != 1 or sorted(int(j) for j in mine[0]['idx']) != near:")))
    add(3, "the pass: both fits' admissions and the two-way read's centre test, unchanged", all(s in T for s in (
        "admits = all(fr[k]['admission']['ok'] for k in FITS)", "agrees = bool(centre and centre['agrees'])",
        "passes=bool(admits and agrees)", "s['centres'] = {w: tw.read_centres(s['reads'][w], C) for w in s['reads']}",
        "s['reads']['fwd'] = tw.fit_read(trajs, C)", "r, trajs = c3.run_set(C, 'fwd', 1)")))
    add(3, 'the readings in their order: the reproduction, a stop at any number, a complete run, a hold at five', all(s in T for s in (
        "    if not repro_ok:\n", STOP_FIRST, "    if len(judged) >= MIN_JUDGED:\n        return dict(out, reading=READINGS[0]"))
        and T.index('    if not repro_ok:\n') < T.index(STOP_FIRST) < T.index('    if len(judged) >= MIN_JUDGED:\n'))
    add(3, 'the reproduction opens the fits; the gate closes once job 1 has ended without it; the assembly refused while a job runs', all(s in T for s in (
        "if gate is not None and gate.look() is False:", "if gate is not None and not gate.wait():",
        "        if self.state is None and not running(self.d, '1'):\n            self.state = self.held()\n            if self.state is None:\n                self.state = False",
        "    tag, key = os.path.basename(os.path.normpath(d)), f'mirror_read.py --job {name} '",
        "        busy = [j for j in JOBS if tw.ending(d, j) is None and running(d, j)]\n        if busy:",
        "row['within'] = bool(row['six'] and row['largest_bg'] <= c3.R0_TOL)",
        "out['passed'] = bool(all(f['landed'] for f in files.values()) and mine_all is not None and not s['excluded']"))
        and consts(F['c3_read.py'])['R0_TOL'] == 1e-2 and "jobs 2 to 4 fit nothing until job 1's reproduction records a pass." in D)
    add(3, "the freeze, and the launcher the two-way read's renamed", all(s in T for s in (
        "if mode != '--dev' and n == 32 and not c3.frozen_in_log(me):",
        "pv.update(twoway_read=me2, twoway_ok=dict(frozen=c3.frozen_in_log(me2), landed=tw.landed().get('twoway_read.py') == me2))"))
        and F['tools/run_mirror.sh'] == F['tools/run_twoway.sh'].replace('twoway', 'mirror').replace('two-way', 'mirror'))
    # 4 the development run
    lines = dv.split('\n')
    add(4, 'the development run passes', (lines[-2] if lines[-1] == '' else lines[-1]) == 'dev: ALL PASS')
    add(4, 'the planted terms, the pairs and the counts', 'the readings table and the terms on 13 planted cases: as written;' in dv
        and re.search(r'^the pairs, the pattern and the counts on planted sets: True ', dv, re.M))
    add(4, "variant C's draw, the seeds, and the record's N = 16 directions given back", 'its directions_C.json bit for bit True' in dv
        and "guard.require_seed: the registered seed refused here True; 20261216 passes, and is neither it nor the two-way read's" in dv
        and re.search(r"^the paired steps given y alone give the record's N = 16 directions back within [0-9.e-]+, against 1e-14: True$", dv, re.M))
    tri = re.findall(r'^the forward-decaying triple: indices \[(\d+), (\d+), (\d+)\]', dv, re.M)
    sets32 = re.findall(r'^set (\d): H0 ([0-9.e-]+), h0 ([0-9.e-]+), C-bar ([0-9.e-]+), n0 (\d+);', dv, re.M)
    add(4, "the triples where § 3 places them, and the eight paired draws at N = 32, each n0 its h0's",
        tri == [('125', '126', '127'), ('68', '69', '70')] and [int(s[0]) for s in sets32] == list(range(8))
        and all(int(s[4]) == math.ceil(dur[32] / float(s[2])) for s in sets32))
    at32 = [l for l in lines if l.startswith('at N = 32: every stored direction given back within 1e-14 ')]
    add(4, "at N = 32: the stored directions given back, the two-way read's sets redrawn and held, the stored values as § 1's table, the reads beside as the record's results",
        len(at32) == 1 and at32[0].count('True') == 4 and 'False' not in at32[0]
        and len(re.findall(r"^  set \d: stored from .*; stored values as design § 1's table gives them True$", dv, re.M)) == 8
        and len(re.findall(r", the two-way read's draw redrawn bit for bit True, its H0, h0, C-bar and n0 as stored bit for bit True; stored values as design § 1's table gives them True$", dv, re.M)) == 7
        and "the reproduction's comparison on the C3 read's own forward fits: passed True, bit for bit and 0 b_g apart in both fits True" in dv)
    # 5 the rehearsal's paired draws
    J = {k: json.loads(reh[k]) for k in OUTS}
    p_ok, n_ok, v_ok, s_ok = True, True, True, True
    for d in range(8):
        s = J['set_%d.json' % d]
        src = s['stored']
        if d:
            s_ok &= src['file'] == TWREH + 'set_%d.json' % d and src['sha256'] == sha(F['twreh']['set_%d.json' % d])
            s_ok &= s['directions'] != json.loads(F['twreh']['set_%d.json' % d])['directions']
        else:
            s_ok &= (src['file'] == 'files/tools/files/openwave/files/m8-20-1/run/record/reads/C3_eps2_N16/fixed.json'
                     and src['sha256'] == sha(F['src']['sources/fixed_C3_eps2_N16.json']))
        s_ok &= s['drawn_by'] == ("the stored directions (%s), paired: O from guard.member_rng(20261216, 'directions', 'R4', 16, 'C3', 2.0, %d)" % (src['file'], d))
        s_ok &= s['draw'] == d and s['N'] == 16 and src['give_back'] <= 1e-14
        O = s['frame']
        p_ok &= all(abs(sum(O[k][i] * O[k][j] for k in range(3)) - (i == j)) <= 1e-12 for i in range(3) for j in range(3))
        for dc, dv_ in s['directions']:
            n_ok &= abs(sum(a * a + b * b for a, b in dc + dv_) - 1.0) <= 1e-12
        for ex in (s['excitation'], src['excitation']):
            v_ok &= ex['smallest'] == [min(v) for v in ex['values']] and ex['clears'] == all(min(v) >= 1e-2 for v in ex['values'])
        v_ok &= int(s['n0']) == math.ceil(dur[16] / s['h0'])
    add(5, "each set's stored directions from its source, at its SHA-256, the paired ones from this design's seed, set by set, and the steps giving the stored ones back", s_ok)
    add(5, "each frame orthogonal, and each paired direction of unit norm", p_ok and n_ok)
    add(5, "each set's smallest values and its line as its values give them, and n0 its h0's at the stored duration", v_ok)
    # 6 the rehearsal's reproduction
    rec, rp = J['set_record.json'], J['repro.json']
    theirs = json.loads(F['c3reh']['set_fwd_1.json'])['reads']['fwd']
    c3held = logged(F['c3reh'][k].decode('utf-8') for k in C3LOGS)
    b = rec['b']
    rows = {}
    for k in FITS:
        a, t = [z(p) for p in rec['reads']['fwd'][k]['slow']], [z(p) for p in theirs[k]['slow']]
        big = min(max(abs(x - y) for x, y in zip(a, p)) for p in itertools.permutations(t)) / b if len(a) == len(t) == 6 else None
        rows[k] = dict(big=big, bits=rec['reads']['fwd'][k]['eigenvalues'] == theirs[k]['eigenvalues'])
    add(6, "the C3 read's rehearsal file at its logged SHA-256", c3held.get('set_fwd_1.json') == sha(F['c3reh']['set_fwd_1.json']))
    add(6, 'the reproduction recomputed: every pair within 10⁻² b_g, the spectra bit for bit, no exclusion, passed',
        all(r['big'] is not None and r['big'] <= 1e-2 for r in rows.values()) and all(r['bits'] for r in rows.values())
        and rec['excluded'] == [] and rp['passed'] is True and sorted(rec['reads']) == ['fwd']
        and all(rp['fits'][k]['bit_for_bit'] == rows[k]['bits'] and close(rp['fits'][k]['largest_bg'] or 0.0, rows[k]['big'] or 0.0, 1e-9) for k in FITS))
    # 7 the rehearsal's reads
    dep = json.loads(F['src']['sources_twoway/score_C3_eps2_N16.json'])
    e16, h16 = dep['groups'][0]['by_read']['1']['error'], dep['h0']
    st16 = re.search(r'the stored centre \(([0-9.e-]+)\+0j\)', F['sources/n16_reads_run.out'])
    stored = complex(float(st16.group(1)), 0.0)
    sums_ = {}
    g_ok, adm_ok, cen_ok, bes_ok = True, True, True, True
    for d in ['record'] + list(range(8)):
        s = J['set_%s.json' % d]
        fr = s['reads']['fwd']
        g_ok &= all(gates_hold(fr[k], C) for k in FITS)
        res, t = centre_terms(fr, b, C, stored, e16, h16, s['h0'])
        adm_ok &= all(res[k][0] == fr[k]['admission']['ok'] for k in FITS)
        cen_ok &= centre_held(s['centres']['fwd'], t, stored, b)
        if d == 'record':
            continue
        bs = s['beside']
        if d:
            tw_ = json.loads(F['twreh']['set_%d.json' % d])
            ofr, ocen = tw_['reads']['fwd'], tw_['centres']['fwd']
            ores, ot = centre_terms(ofr, b, C, stored, e16, h16, tw_['h0'])
            bes_ok &= bs['source'] == TWREH + 'set_%d.json' % d and centre_held(ocen, ot, stored, b) and bs['centre'] == ocen
        else:
            ofr = theirs
            ores, ot = centre_terms(ofr, b, C, stored, e16, h16, rec['h0'])
            bes_ok &= bs['source'] == C3REH + 'set_fwd_1.json' and centre_held(bs['centre'], ot, stored, b)
        o_adm = all(ores[k][0] for k in FITS)
        bes_ok &= (bs['admits'] == o_adm and bs['agrees'] == bool(ot and ot['agrees'])
                   and bs['pattern'] == {k: pattern(ofr[k], b) for k in FITS})
        clears = all(min(v) >= 1e-2 for v in s['excitation']['values'])
        sums_[d] = dict(judged=not s['excluded'] and clears, passes=all(res[k][0] for k in FITS) and bool(t and t['agrees']),
                        admits=all(res[k][0] for k in FITS), agrees=bool(t and t['agrees']),
                        pattern={k: pattern(fr[k], b) for k in FITS}, beside=o_adm)
    add(7, "each fit's gated eigenvalues are Fit.admitted's, from its spectrum and fractions", g_ok)
    add(7, "every admission recomputed by readcore's rules", adm_ok)
    add(7, "every centre and (R1)'s two tests recomputed, from the N = 16 score's error and h0", cen_ok
        and dep['point'] == 'C3 eps=2 N=16' and dep['passed'] is True)
    add(7, "the reads beside, recomputed from the two-way read's and the C3 read's rehearsal files", bes_ok)
    # 8 the rehearsal's reading
    rd = J['reading.json']
    judged = [d for d in range(8) if sums_[d]['judged']]
    failing = [d for d in judged if not sums_[d]['passes']]
    want = None if not rp['passed'] else NAMES[1] if failing else NAMES[0] if len(judged) >= 5 else None
    add(8, 'the reading recomputed from the sets and the reproduction', rd['reading'] == want and rd['judged'] == judged and rd['failing'] == failing)
    add(8, 'the counts, the pairs and the record\'s set recomputed',
        rd['counts']['judged'] == len(judged) and rd['counts']['passes'] == len(judged) - len(failing)
        and rd['counts']['admits'] == sum(sums_[d]['admits'] for d in judged) and rd['counts']['agrees'] == sum(sums_[d]['agrees'] for d in judged)
        and rd['counts']['pattern'] == {k: sum(sums_[d]['pattern'][k] for d in judged) for k in FITS}
        and rd['pairs'] == dict(passes_where_refused=[d for d in judged if sums_[d]['passes'] and not sums_[d]['beside']],
                                fails_where_admitted=[d for d in judged if not sums_[d]['passes'] and sums_[d]['beside']])
        and rd['record'] == dict(judged=0 in judged, passes=bool(0 in judged and sums_[0]['passes'])))
    add(8, 'the rehearsal logs end as they should', all(re.search(r'^end \S+: done$', rl['job_%d.out' % j], re.M) for j in range(1, 5))
        and ('READING: %s' % (want or 'none')) in rl['assemble.out'] and rd['missing'] == []
        and all(re.match(r'end \S+: done$', rd['jobs'].get(j) or '') for j in '1234'))
    # 9 the failure paths at N = 16
    fx = F['tools/dev_mirror/failpath.txt']
    gate_t, inc_t = fx.split('== incomplete\n')[0], fx.split('== incomplete\n')[1]
    G, Q = F['fp'][FP[0]], F['fp'][FP[1]]

    def held_ok(X, outs):
        lg = [k for k in X if k.endswith('.out')]
        h = logged(X[k].decode('utf-8') for k in lg if k.startswith('job_') or k == 'assemble.out')
        hd = [X[k].decode('utf-8').split('\n')[:2] for k in lg]
        return (sorted(X) == sorted(lg + outs) and all(h.get(k) == sha(X[k]) for k in outs)
                and all(len(x) == 2 and ('mirror_read.py %s; twoway_read.py %s; c3_read.py %s; design %s' % (me, tws, c3s, ds)) in x[0]
                        and 'REHEARSAL at N = 16' in x[0] and 'clean True' in x[1] and 'False' not in x[1] for x in hd))
    gl = {k: G[k].decode('utf-8') for k in G if k.endswith('.out')}
    gr = json.loads(G['reading.json'])
    stop_line = 'the reproduction not made: job 1 has ended without it, with no ending line in its log'
    add(9, 'job 1 killed: the logs and outputs held, job 1 with no ending line, job 2 stopped at the gate after its run, fitting nothing, '
           'job 3, started after, running nothing',
        held_ok(G, ['set_2.json', 'set_4.json', 'reading.json']) and sorted(gl) == ['assemble.out', 'job_1.out', 'job_2.out', 'job_3.out', 'start.out']
        and not any(l.startswith(('end ', 'STOPPED', 'ENDED', 'refused')) for l in gl['job_1.out'].splitlines())
        and 'the reproduction not made: job 1 has ended without it, with no ending line in its log' in gl['job_2.out']
        and re.search(r'^end \S+: stopped at the reproduction$', gl['job_2.out'], re.M) and '  set 2 fwd:' not in gl['job_2.out']
        and re.search(r'^set 2 fwd: runs ', gl['job_2.out'], re.M) and json.loads(G['set_2.json'])['reads'] is None
        and sorted(json.loads(G['set_2.json'])['runs']) == ['fwd']
        and stop_line in gl['job_3.out'] and re.search(r'^end \S+: stopped at the reproduction$', gl['job_3.out'], re.M)
        and re.search(r'^set 4: H0 ', gl['job_3.out'], re.M) and not re.search(r'^set [45] fwd: runs ', gl['job_3.out'], re.M)
        and json.loads(G['set_4.json'])['runs'] == {} and json.loads(G['set_4.json'])['reads'] is None)
    add(9, 'job 1 killed: no reading, the reproduction not made, job 1 reported gone',
        gr['reading'] is None and gr['why'].startswith('the reproduction failed or was not made') and gr['repro'] is None
        and gr['jobs']['1'] == 'gone without an ending line' and gr['jobs']['4'] == 'no log'
        and all(re.fullmatch(r'end \S+: stopped at the reproduction', gr['jobs'][j]) for j in ('2', '3'))
        and 'job 1: gone without an ending line' in gl['assemble.out'])
    ql = {k: Q[k].decode('utf-8') for k in Q if k.endswith('.out')}
    qr = json.loads(Q['reading.json'])
    add(9, 'job 4 killed during set 7: the logs and outputs held, the reproduction passed, set 7 drawn and not written',
        held_ok(Q, ['set_record.json', 'repro.json', 'set_0.json', 'set_1.json', 'set_6.json', 'reading.json'])
        and sorted(ql) == ['assemble.out', 'job_1.out', 'job_4.out', 'start.out'] and json.loads(Q['repro.json'])['passed'] is True
        and re.search(r'^set 7: H0 ', ql['job_4.out'], re.M) and not any(l.startswith(('end ', 'STOPPED', 'ENDED', 'refused')) for l in ql['job_4.out'].splitlines())
        and re.search(r'^end \S+: done$', ql['job_1.out'], re.M))
    add(9, 'job 4 killed: no reading, the run incomplete, job 4 reported gone',
        qr['reading'] is None and qr['why'] == 'the run is incomplete: sets [2, 3, 4, 5, 7] have no output' and qr['missing'] == [2, 3, 4, 5, 7]
        and qr['jobs']['4'] == 'gone without an ending line' and qr['jobs']['2'] == qr['jobs']['3'] == 'no log'
        and 'job 4: gone without an ending line' in ql['assemble.out'])
    add(9, 'the early assembly refused in both, nothing written; the kills and the ends as the script records them',
        'assembly while job 1 runs: refused: job 1, 2 still running, with no ending line in its log (exit 2); assemble.out made: no' in gate_t
        and 'job 1 killed (SIGKILL), exit 137' in gate_t and 'job 2 ended by itself, exit 1' in gate_t and 'assembly after, exit 0' in gate_t
        and 'job 3, started after the kill, ended by itself, exit 1' in gate_t
        and 'assembly while job 1 runs: refused: job 1 still running, with no ending line in its log (exit 2); assemble.out made: no' in inc_t
        and 'job 4 killed (SIGKILL) during set 7, exit 137' in inc_t and 'job 1 ended by itself, exit 0' in inc_t and 'assembly after, exit 0' in inc_t
        and 'kill -9 $P1' in F['tools/dev_mirror/failpath.sh'] and 'kill -9 $P4' in F['tools/dev_mirror/failpath.sh'])
    return out


def report(out):
    lines = ['%s  %d  %s' % ('PASS' if c else 'FAIL', i, n) for i, n, c in out]
    bad = sum(not c for _, _, c in out)
    lines.append('--- %d checks, %d failed; %s' % (len(out), bad, 'ALL PASS' if not bad else 'FAILED'))
    return '\n'.join(lines), bad


def ed(F, k, old, new):
    assert old in F[k], (k, old)
    return dict(F, **{k: F[k].replace(old, new, 1)})


def ed_b(F, where, k, old, new):
    assert old in F[where][k], (where, k, old)
    return dict(F, **{where: dict(F[where], **{k: F[where][k].replace(old, new, 1)})})


def ed_json(F, k, f):
    """A rehearsal output edited, and its logged SHA-256 moved with it, so that only the recomputation can see it."""
    j = json.loads(F['reh'][k])
    f(j)
    new = json.dumps(j, indent=1).encode('utf-8')
    old_h, new_h = sha(F['reh'][k]), sha(new)
    reh = dict(F['reh'], **{k: new})
    for L in LOGS:
        reh[L] = reh[L].replace(old_h.encode(), new_h.encode())
    return dict(F, reh=reh)


def ed_fp(F, f, k, old, new):
    assert old in F['fp'][f][k], (f, k, old)
    return dict(F, fp=dict(F['fp'], **{f: dict(F['fp'][f], **{k: F['fp'][f][k].replace(old, new, 1)})}))


def ed_fp_json(F, f, k, g):
    """A failure path's output edited, and its logged SHA-256 moved with it."""
    X = F['fp'][f]
    j = json.loads(X[k])
    g(j)
    new = json.dumps(j, indent=1).encode('utf-8')
    old_h, new_h = sha(X[k]), sha(new)
    X = {n: (new if n == k else v.replace(old_h.encode(), new_h.encode()) if n.endswith('.out') else v) for n, v in X.items()}
    return dict(F, fp=dict(F['fp'], **{f: X}))


def lower(j, d):
    """A paired set's forward-growing triple's smallest value moved below the line, its smallest value with it."""
    j['excitation']['values'][0][-1] = 0.005
    j['excitation']['smallest'][0] = 0.005
    j['excitation']['clears'] = False


ARMS = [
    (1, 'a dash in the note', lambda F: ed(F, 'IMPLEMENTATION_mirror.md', 'Each choice the design left', 'Each choice – the design left')),
    (2, 'the script edited after its runs', lambda F: ed(F, 'mirror_read.py', 'MIN_JUDGED = 5', 'MIN_JUDGED = 5 ')),
    (2, 'a rehearsal output edited', lambda F: ed_b(F, 'reh', 'repro.json', b'"passed": true', b'"passed":  true')),
    (2, "a two-way rehearsal file edited", lambda F: ed_b(F, 'twreh', 'set_3.json', b'"draw": 3', b'"draw":  3')),
    (3, 'the line moved', lambda F: ed(F, 'mirror_read.py', 'LINE = 1e-2 ', 'LINE = 1e-3 ')),
    (3, 'the line made strict', lambda F: ed(F, 'mirror_read.py', 'clears = all(x >= LINE for x in smallest)', 'clears = all(x > LINE for x in smallest)')),
    (3, "the two-way read's seed", lambda F: ed(F, 'mirror_read.py', 'SEED = 20261216', 'SEED = 20261215')),
    (3, "the frame's signs not fixed", lambda F: ed(F, 'mirror_read.py', 'return Qm * np.sign(np.diag(Rm))', 'return Qm')),
    (3, 'the stored part not scaled to sqrt 2', lambda F: ed(F, 'mirror_read.py', "finish(P, np.sqrt(2) * y / np.linalg.norm(y) + P['Bd']", "finish(P, y / np.linalg.norm(y) + P['Bd']")),
    (3, 'the charge removal left out', lambda F: ed(F, 'mirror_read.py', '    dq, dp = mb.charge_free(S, c0, 1j * w * c0, fn.to_real(dc), fn.to_real(dv))\n    dc, dv = fn.to_complex(dq), fn.to_complex(dp)\n', '    dc, dv = dc, dv\n')),
    (3, 'a hold read before the run is complete', lambda F: ed(F, 'mirror_read.py', '    if missing:\n', '    if False:\n')),
    (3, "the run's completeness asked before a stop", lambda F: ed(F, 'mirror_read.py', STOP_FIRST, COMPLETE_FIRST)),
    (3, 'fits before the reproduction', lambda F: ed(F, 'mirror_read.py', 'if gate is not None and not gate.wait():', 'if False:')),
    (3, "the gate's process check dropped", lambda F: ed(F, 'mirror_read.py', "if self.state is None and not running(self.d, '1'):", 'if False:')),
    (3, "the pass without the centre", lambda F: ed(F, 'mirror_read.py', 'passes=bool(admits and agrees)', 'passes=bool(admits)')),
    (4, 'the development run failed', lambda F: ed(F, 'tools/dev_mirror/dev.out', 'dev: ALL PASS', 'dev: FAILED')),
    (4, "variant C not bit for bit", lambda F: ed(F, 'tools/dev_mirror/dev.out', 'its directions_C.json bit for bit True', 'its directions_C.json bit for bit False')),
    (4, 'an n0 not its h0\'s', lambda F: ed(F, 'tools/dev_mirror/dev.out', ', n0 6256;', ', n0 6255;')),
    (5, 'a frame not orthogonal', lambda F: ed_json(F, 'set_3.json', lambda j: j['frame'][0].__setitem__(0, j['frame'][0][0] * 1.01))),
    (5, "a paired direction's norm moved", lambda F: ed_json(F, 'set_5.json', lambda j: j['directions'][0][0][0].__setitem__(0, j['directions'][0][0][0][0] + 1e-3))),
    (5, "a set from the two-way read's seed", lambda F: ed_json(F, 'set_6.json', lambda j: j.update(drawn_by=j['drawn_by'].replace('20261216', '20261215')))),
    (6, 'the reproduction loosened', lambda F: ed_json(F, 'repro.json', lambda j: j['fits']['floor'].update(largest_bg=0.5))),
    (7, 'an admission flipped', lambda F: ed_json(F, 'set_4.json', lambda j: j['reads']['fwd']['floor']['admission'].update(ok=not j['reads']['fwd']['floor']['admission']['ok']))),
    (7, "a centre's value test flipped", lambda F: ed_json(F, 'set_7.json', lambda j: j['centres']['fwd'].update(value=not j['centres']['fwd']['value']))),
    (7, 'the bound moved', lambda F: ed_json(F, 'set_0.json', lambda j: j['centres']['fwd'].update(bound=j['centres']['fwd']['bound'] * 1.01))),
    (7, "a read beside flipped", lambda F: ed_json(F, 'set_2.json', lambda j: j['beside'].update(admits=not j['beside']['admits']))),
    (7, 'a gated eigenvalue dropped', lambda F: ed_json(F, 'set_1.json', lambda j: j['reads']['fwd']['full'].update(admitted=j['reads']['fwd']['full']['admitted'][1:]))),
    (8, 'a set moved below the line, its reading kept', lambda F: ed_json(F, 'set_3.json', lambda j: lower(j, 3))),
    (8, 'the reading changed', lambda F: ed_json(F, 'reading.json', lambda j: j.update(reading=NAMES[1] if j['reading'] != NAMES[1] else NAMES[0]))),
    (8, 'a pair moved', lambda F: ed_json(F, 'reading.json', lambda j: j['pairs'].update(fails_where_admitted=j['pairs']['fails_where_admitted'] + [9]))),
    (9, 'the gate left open', lambda F: ed_fp(F, FP[0], 'job_2.out', b'the reproduction not made: job 1 has ended without it', b'waiting')),
    (9, 'a set run after the gate closed', lambda F: ed_fp(F, FP[0], 'job_3.out', b'\nthe reproduction not made: job 1', b'\nset 4 fwd: runs 1.0 s\nthe reproduction not made: job 1')),
    (9, 'an incomplete run read', lambda F: ed_fp_json(F, FP[1], 'reading.json', lambda j: j.update(reading=NAMES[1]))),
    (9, 'the early assembly not refused', lambda F: ed(F, 'tools/dev_mirror/failpath.txt', '(exit 2); assemble.out made: no', '(exit 0); assemble.out made: yes')),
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
