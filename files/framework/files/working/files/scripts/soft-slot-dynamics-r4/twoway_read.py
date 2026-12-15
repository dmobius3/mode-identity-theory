"""Paper 3, R4's stop at C3: the two-way read along fresh directions at eps = 2, N = 32, as DESIGN_twoway_v3.md fixes it
(final, its SHA-256 in LOG.md). Bench, 2026-12-15. MIT's own read: it scores nothing, files nothing on OpenWave, and
leaves M8.20.1's verdict untouched.

The code. The C3 read's functions, imported unchanged from c3_read.py, which must stand in LOG.md as frozen and in the
landed R4 record's SHA256SUMS on MIT's main at the same SHA-256: setup, run_set, read_fits, cut, fraction_at, halves,
against, run_r1, write_out, held_outputs and read_held. Through it, M8.20.1's member.py, readcore.py, loader.py,
driver.py and guard.py, with what they import, read-only from the MIT checkout; and from the same folder M8.20.1's
score.py, for (R1)'s bound without a ladder, its dependency's error and its floor line. The checkout must be clean in
the three code folders and the R4 record's folder, the code folders' trees must be the pin's, and every module must be
at its blob at the pin.

What a job runs (§ 3):
- the point: c3_read.setup, step 1 at C3, eps = 2, N, control 1 at the point, the read's targets, and the record's set,
  its three directions from the record's fixed.json, with H0, h0, C-bar and n0 held to it within HOLD; the stored
  reference (loader.reference) and the N = 16 dependency (record/scores/C3_eps2_N16.json, passed, C3 at eps = 2,
  N = 16, slot R4), its error at its own h0 and that h0;
- a fresh set d, 1 to 7: member.directions at the point, at the targets' indices, k = 3, from
  guard.member_rng(SEED, 'directions', slot, N, 'C3', 2.0, d), as driver.read_member draws (its lines 493 to 494), the
  seed first passed through guard.require_seed as a seed outside the registered run; the starts, H0, member.step5's h0,
  C-bar and w-bar, and n0 = ceil(duration / h0), as driver.read_state forms them; the excitation (member.excitation);
- per set, two reads, each c3_read.run_set at f = 1, forward at h0 and backward at -h0, then each fitted by
  c3_read.read_fits at h0 (all the observations; the first max(3, int(0.9 n))), with each gated eigenvalue's fraction
  also at the last observation (c3_read.fraction_at on a refit, held bit for bit to the fit). The forward read runs
  first and is fitted as soon as fitting is allowed; until then its trajectories are held while the backward read runs;
- the two-way read, per fit: if either fit does not hold six slow eigenvalues passing the gates, three on each side of
  the axis, the six are not formed; otherwise the forward fit's three right of the axis and the backward fit's three
  right of it, negated, each with its own fit's fraction, go to readcore.admit unchanged in a stand-in fit (Six) whose
  admitted() is readcore.Fit.admitted itself; readcore.measures on them;
- the centres: for each read that admits in both fits, its centre (readcore.admit's, on the fit's gated eigenvalues)
  less the stored, and its change from all the observations to the first nine tenths, against (R1)'s bound without a
  ladder, B = score.bound at the set's own h0; the value |e(h0)| <= B and the floor <= score.FLOOR_TENTH B;
- the reproduction, in job 1 after the record's set is read: its four fits against the C3 read's set_fwd_1.json and
  set_bwd_1.json (held to their jobs' logged SHA-256s and to the landed record's list), the six matched one to one at
  the least largest distance, every pair within c3_read.R0_TOL b_g, and the record's set not excluded in either read;
  ranks and bit-for-bit spectra reported. Its result, repro.json, opens every fresh set's fits: no fresh set is fitted
  before it records a pass, and if it fails no job fits anything more. If job 1 ends without writing it, killed or
  stopped, the gate closes as for a failure: a waiting job looks for job 1's process (ps, twoway_read.py --job 1 on the
  same folder), and once none runs and repro.json is still not held, it fits nothing and stops;
- the round trip, in job 1 between the record's set and set 1: c3_read.run_r1 on set 1's first direction.

The jobs, one per performance core: 1 (the record's set, the round trip, set 1), 2 (sets 2, 3), 3 (sets 4, 5), 4 (sets 6,
7). Each runs step 1 itself. Every output is written once and its SHA-256 logged in the job's log.

The assembly (§ 4) is refused while any job's log has no ending line and its process still runs. It reads every
output held to its logged SHA-256: the reproduction and the round trip first; then every fresh set, and if any has no
output, the run is incomplete and no reading is made (a set is excluded only by what it measured, never by a job that
died); the judged sets, 1 to 7 with neither read excluded (controls 1 and 7, the guard at C-bar, every run finished); in
each judged set whether each read admits in both fits, whether the two-way read's centre agrees, and whether the
forward read holds the record's pattern; then the readings table (decide).

Usage:
  python3 -I -B -u twoway_read.py --dev              the development checks: the readings table and the two-way read on
                                                     planted fits; at N = 16, variant C's draw against its file; at
                                                     N = 32, step 1, the seven draws with their excitation, no evolution,
                                                     and the two-way read and the centres on the C3 read's own fits
  python3 -I -B -u twoway_read.py --start            makes out/twoway_<UTC start>/ and logs the provenance; prints it
  python3 -I -B -u twoway_read.py --job NAME DIR     one job, 1 to 4, into DIR
  python3 -I -B -u twoway_read.py --assemble DIR     the readings, once every job has ended (refused while one runs)
--start, --job and --assemble are refused unless this file's SHA-256 stands in LOG.md as frozen. With --n16 each takes
the same path at C3's point at N = 16, a rehearsal: --start then makes a temporary folder, no freeze is needed, and the
reproduction is held to the C3 read's own rehearsal at N = 16 (tools/dev_c3/rehearsal_n16/)."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import c3_read as c3  # noqa: E402  (the C3 read's functions; it puts M8.20.1's run/ on the path)
from c3_read import dv, guard, ld, rc, mb, qc, ct, ta  # noqa: E402,F401
import score as sc  # noqa: E402  (M8.20.1's, from the same run/ folder)
assert sc.rc is rc, "score's readcore is not the read's"

SEED = 20261215
FRESH = tuple(range(1, 8))
MIN_JUDGED = 5
JOBS = {'1': ['record', 'R1', 1], '2': [2, 3], '3': [4, 5], '4': [6, 7]}
FOLDERS = (c3.OW_REL + '/m8-20-1', c3.OW_REL + '/m8-20', 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1')
R4_RECORD = 'files/framework/files/working/files/scripts/soft-slot-dynamics-r4'
C3_RUN = 'out/run_20261214T184437Z'
C3_REHEARSAL = 'tools/dev_c3/rehearsal_n16'
DEP16 = os.path.join(c3.RUN, 'record', 'scores', 'C3_eps2_N16.json')
READINGS = ('The two-way read holds where the forward read stops', 'Both reads hold', 'The two-way read stops')
FITS = ('full', 'floor')
ENDINGS = ('end ', 'STOPPED: ', 'ENDED WITH AN EXCEPTION', 'refused')     # a job's ending lines, as main logs them


class Stop(c3.Stop):
    """The job ends here, with why."""


# ---- provenance -----------------------------------------------------------------------------------------------------
def landed():
    """The landed R4 record's list on MIT's checkout, path to SHA-256."""
    with open(os.path.join(c3.MIT, R4_RECORD, 'SHA256SUMS'), encoding='utf-8') as f:
        return {p: h for h, p in (line.rstrip('\n').split('  ', 1) for line in f if line.strip())}


def provenance():
    """The checkout clean where the code and the records are read, the code folders' trees the pin's, each module at its
    blob at the pin, readcore and member at their pins, and c3_read.py frozen in LOG.md and in the landed record's list."""
    head = c3.git('rev-parse', 'HEAD')
    dirty = c3.git('status', '--porcelain', '--', *FOLDERS, R4_RECORD)
    trees = {f: c3.git('rev-parse', f'HEAD:{f}') == c3.git('rev-parse', f'{c3.COMMIT}:{f}') for f in FOLDERS}
    files = {'member.py': mb.__file__, 'readcore.py': rc.__file__, 'loader.py': ld.__file__, 'driver.py': dv.__file__,
             'guard.py': guard.__file__, 'qcontrols.py': qc.__file__, 'controls.py': ct.__file__, 'timearm.py': ta.__file__,
             'fftcubic.py': sys.modules['fftcubic'].__file__, 'score.py': sc.__file__, 'C3_eps2_N16.json': DEP16}
    blobs = {k: c3.git('hash-object', v) == c3.git('rev-parse', '%s:%s' % (c3.COMMIT, os.path.relpath(v, c3.MIT)))
             for k, v in files.items()}
    at_pins = {k: c3.sha(files[k]) == c3.PINS[k] for k in ('readcore.py', 'member.py')}
    me3 = c3.sha(c3.__file__)
    c3_ok = dict(frozen=c3.frozen_in_log(me3), landed=landed().get('c3_read.py') == me3)
    out = dict(head=head, pinned=c3.COMMIT, clean=not dirty, trees=trees, blobs=blobs, at_pins=at_pins, c3_read=me3,
               c3_ok=c3_ok, numpy=np.__version__)
    out['ok'] = bool(out['clean'] and all(trees.values()) and all(blobs.values()) and all(at_pins.values())
                     and all(c3_ok.values()))
    return out


# ---- the point and the sets -----------------------------------------------------------------------------------------
def dependency(ref):
    """(R1)'s N = 16 dependency at C3, eps = 2: the record's score, passed, its error at its own h0, and that h0."""
    with open(DEP16, encoding='utf-8') as f:
        dep = json.load(f)
    if not (dep.get('passed') is True and dep.get('point') == 'C3 eps=2 N=16' and dep.get('member') == 'C3'
            and dep.get('N') == 16 and dep.get('eps') == 2.0 and dep.get('slot') == 'R4'):
        raise Stop("the N = 16 dependency is not C3's at eps = 2, passed")
    e16 = {x['index']: sc.dep_error(x) for x in dep['groups']}
    g = ref['groups'][0]
    if g['index'] not in e16:
        raise Stop("the N = 16 dependency does not hold the stored group's index")
    return e16[g['index']], dep['h0']


def excitation(C):
    share, values = mb.excitation(C['rec'], C['dirs'], C['lam'], C['targets'])
    return dict(share=share, values=values)


def point(N, log):
    """c3_read.setup at N, with the stored reference, the duration and the N = 16 dependency; the record's set."""
    P = c3.setup(N, log)
    F = guard.frozen()
    member = next(m for m in F['members'] if (m['member'], m['N'], m['eps']) == (c3.STEM, N, c3.EPS))
    ref = ld.reference(ld.load(c3.STEM, N, c3.EPS))
    if len(ref['groups']) != 1 or sc.z(ref['groups'][0]['stored']) != P['targets'][0]['c']:
        raise Stop("the stored reference is not the read's one target")
    e16, h16 = dependency(ref)
    P.update(F=F, duration=member['duration'], ref=ref, e16=e16, h16=h16, name='record', draw=None,
             H0=P['held']['H0']['mine'], wbar=P['held']['wbar']['mine'],
             ladder=sc.has_ladder(dict(N=N, member=c3.STEM, eps=c3.EPS)))
    P['excitation'] = excitation(P)
    log(f"the point at N = {N}: b_g {P['b']!r}, the stored centre {P['targets'][0]['c']!r}; the N = 16 dependency's error "
        f"{e16!r} at h16 {h16!r}; (R1) places a ladder here: {P['ladder']}")
    return P


def draw(P, d):
    """Set d's three directions, as driver.read_member draws the registered read's, from this design's seed."""
    guard.require_seed(SEED, False, P['F'])
    tg = P['targets']
    rng = guard.member_rng(SEED, 'directions', P['slot'], P['N'], c3.STEM, c3.EPS, d)
    return mb.directions(P['S'], P['rec'], P['c0'], P['lam'], [j for t in tg for j in t['idx']], max(t['size'] for t in tg), rng)


def fresh(P, d):
    """Set d at the point: its draw, its starts, H0, member.step5's h0, C-bar and w-bar, n0, and its excitation, each
    as driver.read_state forms them."""
    dirs = draw(P, d)
    c0, w = P['c0'], np.sqrt(P['lam'])
    scale = mb.DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)
    starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dvv) for dc, dvv in dirs for s in (1.0, -1.0)]
    H0 = max(float(P['S'].D.energy(c, v)) for c, v in starts)
    h0, cbar, wbar = mb.step5(P['S'], H0)
    C = dict(P, name=str(d), draw=d, dirs=dirs, scale=scale, starts=starts, H0=H0, h0=h0, cbar=cbar, wbar=wbar,
             n0=int(math.ceil(P['duration'] / h0)), held=None)
    C['excitation'] = excitation(C)
    return C


# ---- the reads ------------------------------------------------------------------------------------------------------
class Six:
    """A stand-in fit holding given eigenvalues and fractions: readcore.admit reads a fit's lam and its admitted()
    alone, and admitted() here is readcore.Fit.admitted itself."""
    admitted = rc.Fit.admitted

    def __init__(self, lam, fraction):
        self.lam = np.array(lam, dtype=complex)
        self.fraction = np.array(fraction, dtype=float)
        self.rank = len(self.lam)


def gated(fr):
    """A fit record's gated slow eigenvalues, as c3_read.fit_record keeps them (Fit.admitted), with their fractions."""
    return [complex(*z) for z in fr['slow']], list(fr['fractions'])


def holds_six(fr):
    z, _ = gated(fr)
    return len(z) == 6 and sum(x.real > 0 for x in z) == 3 and sum(x.real < 0 for x in z) == 3


def admission(st, targets):
    """readcore.admit on a stand-in: (ok and why, the centre of the one stored group or None)."""
    try:
        centres, _ = rc.admit(st, targets)
        return dict(ok=True, why=None), centres[0]
    except rc.Admission as e:
        return dict(ok=False, why=str(e)), None


def fit_read(trajs, C):
    """c3_read.read_fits at the set's h0, and each gated eigenvalue's fraction at the last observation, on a refit held
    bit for bit to the fit."""
    fr = c3.read_fits(trajs, C['h0'], C['targets'])
    for k, tr in (('full', trajs), ('floor', c3.cut(trajs))):
        fit = rc.Fit(tr, C['h0'])
        if [[float(z.real), float(z.imag)] for z in fit.lam] != fr[k]['eigenvalues']:
            raise Stop(f'the {k} refit is not its fit bit for bit')
        last = c3.fraction_at(fit, tr, -1)
        fr[k]['fractions_last'] = [float(last[j]) for j in fr[k]['admitted']]
    return fr


def two_way(fwd, bwd, targets):
    """The two-way six in each fit, their admission, centre and measures."""
    out = {}
    for k in FITS:
        bad = [n for n, fr in (('forward', fwd[k]), ('backward', bwd[k])) if not holds_six(fr)]
        if bad:
            why = (f"the {' and the '.join(bad)} fit{'s do' if len(bad) == 2 else ' does'} not hold six slow eigenvalues "
                   'passing the gates, three on each side of the axis')
            out[k] = dict(formed=False, admission=dict(ok=False, why=why), centre=None)
            continue
        zf, ff = gated(fwd[k])
        zb, fb = gated(bwd[k])
        six = [(z, x, 'forward') for z, x in zip(zf, ff) if z.real > 0] + [(-z, x, 'backward') for z, x in zip(zb, fb) if z.real > 0]
        st = Six([z for z, _, _ in six], [x for _, x, _ in six])
        adm, centre = admission(st, targets)
        idx = st.admitted()
        out[k] = dict(formed=True, six=[[z.real, z.imag] for z, _, _ in six], fractions=[x for _, x, _ in six],
                      from_fit=[s for _, _, s in six], admission=adm, centre=centre, measures=rc.measures(st.lam[idx], targets[0]))
    return out


def centre_test(cf, cl, C):
    """(R1)'s two tests without a ladder on a read's centres, as score.score_point makes them: the value, |e(h0)| at most
    B = score.bound at the set's own h0; the floor, the centre's change from all the observations to the first nine
    tenths, at most score.FLOOR_TENTH B."""
    g = C['ref']['groups'][0]
    B = sc.bound(dict(ladder=False, h0=C['h0']), g, C['e16'], C['h16'])
    e, fl, b = abs(cf - sc.z(g['stored'])), abs(cf - cl), C['b']
    value, resolved = e <= B, fl <= sc.FLOOR_TENTH * B
    return dict(centre=cf, centre_floor=cl, stored=sc.z(g['stored']), h0=C['h0'], bound=B, error_bg=e / b, floor_bg=fl / b,
                bound_bg=B / b, value=bool(value), resolved=bool(resolved), agrees=bool(value and resolved))


def read_centres(fr, C):
    """A read's centres on its own fits, readcore.admit on their gated eigenvalues, held to the fit's own admission; the
    centre test where both fits admit."""
    cen = {}
    for k in FITS:
        adm, c = admission(Six(*gated(fr[k])), C['targets'])
        if adm['ok'] != fr[k]['admission']['ok']:
            raise Stop(f"readcore.admit on the {k} fit's gated eigenvalues is not the fit's admission")
        cen[k] = c
    return centre_test(cen['full'], cen['floor'], C) if all(c is not None for c in cen.values()) else None


def judge_set(s, C):
    """A read set's halves, the two-way six, and the centres, from its reads."""
    R = s['reads']
    s['halves'] = {w: {k: c3.halves(R[w][k], C['b'], w) for k in FITS} for w in R}
    s['centres'] = {w: read_centres(R[w], C) for w in R}
    if 'fwd' in R and 'bwd' in R:
        tw = two_way(R['fwd'], R['bwd'], C['targets'])
        s['two_way'] = tw
        s['centres']['two'] = (centre_test(tw['full']['centre'], tw['floor']['centre'], C)
                               if all(tw[k]['admission']['ok'] for k in FITS) else None)
    else:
        s['two_way'] = None
        s['centres']['two'] = None
    return s


def running(d, name):
    """Whether a Python process runs twoway_read.py --job NAME on the folder d: by its command line (ps), the argument
    after the job's name a path whose last part is d's."""
    tag, key = os.path.basename(os.path.normpath(d)), f'twoway_read.py --job {name} '
    ps = subprocess.run(['ps', '-axww', '-o', 'command='], capture_output=True, text=True, check=True).stdout
    for c in ps.splitlines():
        c = c.strip()
        if key in c and 'python' in os.path.basename(c.split(' ', 1)[0]).lower():
            arg = c.split(key, 1)[1].split(' --', 1)[0].strip()
            if arg and os.path.basename(os.path.normpath(arg)) == tag:
                return True
    return False


def ending(d, name):
    """Job NAME's ending line in its log, or None."""
    p = os.path.join(d, f'job_{name}.out')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as f:
        return next((line.rstrip('\n') for line in f if line.startswith(ENDINGS)), None)


class Gate:
    """Whether fresh sets may be fitted: the reproduction's result, once job 1 has written it and logged its SHA-256.
    If job 1 has ended without it, no process running job 1 on the folder, the gate closes as for a failure."""
    def __init__(self, d, log, state=None):
        self.d, self.log, self.state = d, log, state

    def held(self):
        h = c3.held_outputs(self.d)
        if 'repro.json' not in h:
            return None
        ok = bool(c3.read_held(self.d, 'repro.json', h)['passed'])
        self.log(f"the reproduction {'passed' if ok else 'FAILED or not made'}")
        return ok

    def look(self):
        if self.state is None:
            self.state = self.held()
        if self.state is None and not running(self.d, '1'):
            self.state = self.held()
            if self.state is None:
                self.state = False
                e = ending(self.d, '1')
                self.log('the reproduction not made: job 1 has ended without it, ' + (f'its ending line "{e}"' if e else 'with no ending line in its log'))
        return self.state

    def wait(self):
        said = False
        while self.look() is None:
            if not said:
                self.log('waiting for the reproduction before the first fit')
                said = True
            time.sleep(c3.WAIT)
        return self.state


def read_set(C, log, gate):
    """A set's two reads, forward then backward, each fitted once the gate allows; the two-way read and the centres."""
    s = dict(set=C['name'], draw=C['draw'], N=C['N'], directions=[[dc, dvv] for dc, dvv in C['dirs']],
             drawn_by=(f"member.directions, guard.member_rng({SEED}, 'directions', '{C['slot']}', {C['N']}, '{c3.STEM}', {c3.EPS}, {C['draw']})"
                       if C['draw'] is not None else "the record's fixed.json"),
             excitation=C['excitation'], H0=C['H0'], h0=C['h0'], cbar=C['cbar'], wbar=C['wbar'], n0=C['n0'],
             held=C.get('held'), runs={}, reads={})
    held = {}
    for direction in ('fwd', 'bwd'):
        if gate is not None and gate.look() is False:
            s['reads'] = None
            s['why'] = 'the reproduction failed or was not made, so nothing else is run or fitted'
            return s
        r, trajs = c3.run_set(C, direction, 1)
        log(f"set {C['name']} {direction}: runs {r['seconds_runs']} s, control 1 {r['control1']['worst']}, control 7 "
            f"{r['control7']['worst']}, past C-bar {r['past_cbar'] is not None}, rotation {r.get('rotation')}, "
            f"excluded {r['excluded'] or 'no'}")
        s['runs'][direction] = r
        if trajs is not None:
            held[direction] = trajs
        del trajs
        if gate is None or gate.look():
            for w in list(held):
                s['reads'][w] = fit_read(held.pop(w), C)
    if held and gate is not None and gate.wait():
        for w in list(held):
            s['reads'][w] = fit_read(held.pop(w), C)
    if held:
        held.clear()
        s['reads'] = None
        s['why'] = 'the reproduction failed or was not made, so nothing else is fitted'
        return s
    s['excluded'] = [f'{w}: {x}' for w in ('fwd', 'bwd') for x in s['runs'][w]['excluded']]
    judge_set(s, C)
    for w in s['reads']:
        log(f"  set {C['name']} {w}: " + '; '.join(
            f"{k}: rank {s['reads'][w][k]['rank']}, six {s['halves'][w][k]['six']}, admitted {s['reads'][w][k]['admission']['ok']}"
            for k in FITS) + (f"; centre {s['centres'][w]['error_bg']:.4g} b_g, floor {s['centres'][w]['floor_bg']:.3g}"
                              f" b_g, agrees {s['centres'][w]['agrees']}" if s['centres'][w] else ''))
    if s['two_way']:
        t = s['centres']['two']
        log(f"  set {C['name']} two-way: " + '; '.join(
            f"{k}: formed {s['two_way'][k]['formed']}, admitted {s['two_way'][k]['admission']['ok']}" for k in FITS)
            + (f"; centre {t['error_bg']:.4g} b_g, floor {t['floor_bg']:.3g} b_g against {t['bound_bg']:.4g}, agrees {t['agrees']}"
               if t else ''))
    return s


def least_largest(a, t):
    """The six matched one to one by complex distance at the least largest distance."""
    return min(max(abs(x - y) for x, y in zip(a, p)) for p in itertools.permutations(t))


def reproduction(s, N):
    """The record's set's four fits against the C3 read's, held to their logged SHA-256s and to the landed list."""
    base = C3_RUN if N == 32 else C3_REHEARSAL
    d = os.path.join(HERE, base)
    held, sums = c3.held_outputs(d), landed()
    theirs, files = {}, {}
    for w in ('fwd', 'bwd'):
        name = f'set_{w}_1.json'
        x = c3.read_held(d, name, held)
        files[name] = dict(sha256=held[name], landed=sums.get(f'{base}/{name}') == held[name])
        theirs[w] = x['reads'][w]
    out = dict(source=base, files=files, excluded=s.get('excluded'), fits={})
    b = s['b']
    for w in ('fwd', 'bwd'):
        for k in FITS:
            t = theirs[w][k]
            mine = s['reads'][w][k] if s.get('reads') and w in s['reads'] else None
            row = dict(record_rank=t['rank'], rank=mine['rank'] if mine else None)
            a, tt = (gated(mine)[0] if mine else []), gated(t)[0]
            row['six'] = len(a) == 6 and len(tt) == 6
            row['largest_bg'] = least_largest(a, tt) / b if row['six'] else None
            row['within'] = bool(row['six'] and row['largest_bg'] <= c3.R0_TOL)
            row['bit_for_bit'] = bool(mine and mine['eigenvalues'] == t['eigenvalues'])
            out['fits'][f'{w} {k}'] = row
    out['passed'] = bool(all(f['landed'] for f in files.values()) and s.get('reads') is not None and not s['excluded']
                         and all(r['within'] for r in out['fits'].values()))
    return out


def job(name, d, log, N=32):
    """One job's items, in order, at C3's point at N."""
    P = point(N, log)
    P['b'] = P['targets'][0]['b']
    gate = Gate(d, log)
    C1 = None
    for item in JOBS[name]:
        if item == 'record':
            s = read_set(P, log, None)
            s['b'] = P['b']
            r = reproduction(s, N)
            c3.write_out(d, 'set_record.json', s, log)
            c3.write_out(d, 'repro.json', r, log)
            log('the reproduction ' + ('passed' if r['passed'] else 'FAILED') + ': ' + '; '.join(
                f"{n}: ranks {x['rank']}/{x['record_rank']}, six within {x['largest_bg']} b_g, bit for bit {x['bit_for_bit']}"
                for n, x in r['fits'].items()) + f"; excluded {r['excluded'] or 'no'}; landed {[f['landed'] for f in r['files'].values()]}")
            gate.state = r['passed']
            if not r['passed']:
                log('the reproduction failed: this job reads nothing more')
                return False
            continue
        if item == 'R1':
            C1 = fresh(P, 1)
            r = c3.run_r1(C1)
            log(f"the round trip: {r['rev']!r} of |(q, p)| against {c3.R1_LINE}, {'passed' if r['passed'] else 'FAILED'} "
                f"({r['seconds']} s)" + (f"; {r['why']}" if r['why'] else ''))
            c3.write_out(d, 'r1.json', dict(r, set=1), log)
            continue
        C = C1 if (item == 1 and C1 is not None) else fresh(P, item)
        log(f"set {item}: H0 {C['H0']!r}, h0 {C['h0']!r}, C-bar {C['cbar']!r}, n0 {C['n0']}, excitation share "
            f"{C['excitation']['share']}")
        s = read_set(C, log, gate)
        s['b'] = P['b']
        c3.write_out(d, f'set_{item}.json', s, log)
        if s['reads'] is None:
            log('the reproduction failed: this job reads nothing more')
            return False
    return True


# ---- the assembly ---------------------------------------------------------------------------------------------------
def summary(s):
    """A set's terms: judged; whether each read admits in both fits; the two-way read's centre; the record's pattern."""
    if s.get('reads') is None:
        return dict(judged=False, why=s.get('why', 'not read'))
    R, ok = s['reads'], (lambda fr: all(fr[k]['admission']['ok'] for k in FITS))
    hv = s['halves'].get('fwd')
    return dict(judged=not s['excluded'], excluded=s['excluded'],
                fwd_admits=bool('fwd' in R and ok(R['fwd'])), bwd_admits=bool('bwd' in R and ok(R['bwd'])),
                two_admits=bool(s['two_way'] and all(s['two_way'][k]['admission']['ok'] for k in FITS)),
                two_agrees=bool(s['centres']['two'] and s['centres']['two']['agrees']),
                pattern=bool(hv and all(hv[k]['six'] and c3.against(hv[k]['decay'], hv[k]['grow']) for k in FITS)),
                refusals={w: {k: R[w][k]['admission']['why'] for k in FITS if not R[w][k]['admission']['ok']} for w in R},
                two_refusals={k: s['two_way'][k]['admission']['why'] for k in FITS
                              if s['two_way'] and not s['two_way'][k]['admission']['ok']})


def decide(two_holds, fwd_holds):
    """DESIGN_twoway_v3 § 4's table, as written."""
    if not two_holds:
        return READINGS[2]
    return READINGS[1] if fwd_holds else READINGS[0]


def judge(sums, repro_ok, r1_ok):
    """The terms and the reading, from the fresh sets' summaries, the reproduction and the round trip."""
    judged = [n for n in FRESH if n in sums and sums[n]['judged']]
    out = dict(judged=judged, not_judged={n: (sums[n].get('excluded') or sums[n].get('why')) if n in sums else 'missing'
                                          for n in FRESH if n not in judged})
    out['counts'] = {key: sum(sums[n][key] for n in judged) for key in ('fwd_admits', 'bwd_admits', 'two_admits', 'two_agrees', 'pattern')}
    if not repro_ok:
        return dict(out, reading=None, why='the reproduction failed or was not made: nothing else is read, and the difference is the finding')
    if not r1_ok:
        return dict(out, reading=None, why='the round trip failed or was not made: the backward and two-way reads are not judged')
    missing = [n for n in FRESH if n not in sums]
    if missing:
        return dict(out, reading=None, why=f'the run is incomplete: sets {missing} have no output')
    if len(judged) < MIN_JUDGED:
        return dict(out, reading=None, why=f'{len(judged)} sets judged, fewer than {MIN_JUDGED}')
    two = all(sums[n]['two_admits'] and sums[n]['two_agrees'] for n in judged)
    fwd = all(sums[n]['fwd_admits'] for n in judged)
    bwd = all(sums[n]['bwd_admits'] for n in judged)
    return dict(out, two_holds=two, fwd_holds=fwd, bwd_holds=bwd, reading=decide(two, fwd))


def assemble(d, log, N=32):
    held = c3.held_outputs(d)
    repro = c3.read_held(d, 'repro.json', held) if 'repro.json' in held else None
    r1 = c3.read_held(d, 'r1.json', held) if 'r1.json' in held else None
    sets = {n: c3.read_held(d, f'set_{n}.json', held) for n in FRESH if f'set_{n}.json' in held}
    sums = {n: summary(s) for n, s in sets.items()}
    out = judge(sums, bool(repro and repro['passed']), bool(r1 and r1['passed']))
    out.update(N=N, jobs={j: ending(d, j) or ('gone without an ending line' if os.path.exists(os.path.join(d, f'job_{j}.out')) else 'no log')
                          for j in JOBS},
               repro=repro, r1=r1, sets=sums, missing=[n for n in FRESH if n not in sets],
               centres={n: s.get('centres') for n, s in sets.items()},
               controls={n: {w: dict(excluded=s['runs'][w]['excluded'], control1=s['runs'][w]['control1']['worst'],
                                     control7=s['runs'][w]['control7']['worst'], past_cbar=s['runs'][w]['past_cbar'],
                                     rotation=s['runs'][w].get('rotation')) for w in s['runs']} for n, s in sets.items()})
    return out


# ---- the development check ------------------------------------------------------------------------------------------
def planted_fit(right, left, fractions=None, ok=True):
    """A fit record with the given gated slow eigenvalues, as c3_read.fit_record keeps them."""
    z = list(right) + list(left)
    fr = [0.1] * len(z) if fractions is None else fractions
    return dict(slow=[[complex(x).real, complex(x).imag] for x in z], fractions=fr, admission=dict(ok=ok, why=None if ok else 'planted'))


def dev(log):
    ok = True
    # the table
    rows = [((True, False), READINGS[0]), ((True, True), READINGS[1]), ((False, True), READINGS[2]), ((False, False), READINGS[2])]
    t = all(decide(*a) == want for a, want in rows)
    log(f"the readings table, {len(rows)} rows: {'as written' if t else 'WRONG'}")
    ok &= t
    # the terms on planted summaries
    good = dict(judged=True, fwd_admits=True, bwd_admits=True, two_admits=True, two_agrees=True, pattern=False)
    base = {n: dict(good) for n in FRESH}
    cases = [(base, True, True, READINGS[1]),
             ({**base, 3: dict(good, fwd_admits=False)}, True, True, READINGS[0]),
             ({**base, 3: dict(good, two_agrees=False)}, True, True, READINGS[2]),
             ({**base, 3: dict(good, two_admits=False, fwd_admits=False)}, True, True, READINGS[2]),
             ({**base, 3: dict(good, judged=False, two_admits=False)}, True, True, READINGS[1]),
             ({**base, **{n: dict(good, judged=False, excluded=['fwd: planted']) for n in (6, 7)}}, True, True, READINGS[1]),
             ({n: base[n] for n in (1, 2, 3, 4, 5)}, True, True, None),
             ({n: base[n] for n in (1, 2, 3, 4)}, True, True, None),
             ({**base, **{n: dict(good, judged=False) for n in (1, 2, 3)}}, True, True, None),
             (base, False, True, None), (base, True, False, None)]
    g = True
    for sums, rp, r1, want in cases:
        got = judge(sums, rp, r1)['reading']
        g &= got == want
        if got != want:
            log(f'  planted terms: got {got}, wanted {want}')
    g &= judge({n: base[n] for n in (1, 2, 3, 4, 5)}, True, True)['why'] == 'the run is incomplete: sets [6, 7] have no output'
    log(f"the terms on {len(cases)} planted cases: {'as written' if g else 'WRONG'}; five judged and two excluded read, five "
        f"present and two missing do not, the run incomplete")
    ok &= g
    # the two-way six on planted fits, against a stored triple at 0.02 with b_g = 1e-4
    T = [dict(c=0.02 + 0j, cls='real', size=3, b=1e-4)]
    R3, L3 = [0.02, 0.02 + 2e-5, 0.02 - 2e-5], [-0.02, -0.02 - 3e-5, -0.02 + 1e-5]
    fwd = {k: planted_fit(R3, [-0.02 - 0.5e-3, -0.02, -0.02 + 0.5e-3]) for k in FITS}     # its left half spread
    bwd = {k: planted_fit([0.02 + 1e-5, 0.02, 0.02 - 1e-5], [-x for x in R3]) for k in FITS}
    tw = two_way(fwd, bwd, T)
    a1 = all(tw[k]['formed'] and tw[k]['admission']['ok'] and tw[k]['from_fit'] == ['forward'] * 3 + ['backward'] * 3 for k in FITS)
    a1 &= sorted(z[0] for z in tw['full']['six'])[:3] == sorted(-x for x in [0.02 + 1e-5, 0.02, 0.02 - 1e-5])
    seven = dict(fwd, full=planted_fit(R3 + [1e-6], L3))
    a2 = not two_way(seven, bwd, T)['full']['formed'] and two_way(seven, bwd, T)['floor']['formed']
    a3 = not two_way(fwd, dict(bwd, floor=planted_fit([0.02, 0.021], [-0.02, -0.021, -0.022, -0.023])), T)['floor']['formed']
    far = {k: planted_fit([0.5] * 3, [-0.5] * 3) for k in FITS}
    twf = two_way(far, far, T)
    P = dict(ref=dict(groups=[dict(stored=[0.02, 0.0], lead=[0.1, 0.0], index=0)]), h0=0.025, e16=0.0, h16=0.05, b=1e-4)
    ct_far = centre_test(twf['full']['centre'], twf['floor']['centre'], P) if twf['full']['admission']['ok'] else None
    a4 = bool(ct_far and not ct_far['value'])
    st = Six([0.02, 0.02, 0.02, -0.02, -0.02, -0.02, 0.3], [0.1] * 6 + [1e-4])
    a5 = st.admitted() == [0, 1, 2, 3, 4, 5] and Six([0.02] * 3 + [-0.02] * 3, [0.1] * 5 + [1e-4]).admitted() == [0, 1, 2, 3, 4]
    log(f"the two-way six on planted fits: formed and admitted from the right fits, the backward half negated {a1}; a "
        f"seventh gated eigenvalue in one fit, that fit alone not formed {a2}; two and four, not formed {a3}; six at +-0.5 "
        f"admitted ({twf['full']['admission']['ok']}) but the centre {ct_far['error_bg'] if ct_far else None} b_g off, value "
        f"refused {a4}; the stand-in's admitted() is Fit.admitted's gates {a5}")
    ok &= a1 and a2 and a3 and a4 and a5
    # N = 16: variant C's draw against its file
    P16 = point(16, log)
    vc = os.path.join(c3.MIT, c3.OW_REL, 'm8-20-1', 'reads', 'out', 'run_20261207T001423Z', 'directions_C.json')
    with open(vc, encoding='utf-8') as f:
        VC = json.load(f)
    tg = P16['targets']
    dirs = mb.directions(P16['S'], P16['rec'], P16['c0'], P16['lam'], [j for t in tg for j in t['idx']], max(t['size'] for t in tg),
                         guard.member_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0))
    mine = [[[[float(z.real), float(z.imag)] for z in part] for part in pair] for pair in dirs]
    a6 = mine == VC['directions'] and c3.sha(vc) == next(line.split()[-1] for line in open(os.path.join(HERE, 'sources', 'n16_reads_run.out'), encoding='utf-8')
                                                         if line.startswith('directions_C.json '))
    log(f"variant C redrawn at N = 16 (guard.member_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0)): its "
        f"directions_C.json bit for bit {a6}")
    ok &= a6
    try:
        guard.require_seed(P16['F']['seed'], False, P16['F'])
        a7 = False
    except PermissionError as e:
        a7 = 'refused outside the registered run' in str(e)
    guard.require_seed(SEED, False, P16['F'])
    log(f"guard.require_seed: the registered seed refused here {a7}; {SEED} passes")
    ok &= a7
    # N = 32: step 1 and the seven draws, no evolution; the two-way read and the centres on the C3 read's own fits
    P = point(32, log)
    P['b'] = P['targets'][0]['b']
    for d in FRESH:
        C = fresh(P, d)
        log(f"set {d} at N = 32: H0 {C['H0']!r}, h0 {C['h0']!r}, C-bar {C['cbar']!r}, n0 {C['n0']}, excitation share "
            f"{C['excitation']['share']}, values {C['excitation']['values']}")
    held = c3.held_outputs(os.path.join(HERE, C3_RUN))
    S = dict(b=P['b'], reads={w: c3.read_held(os.path.join(HERE, C3_RUN), f'set_{w}_1.json', held)['reads'][w] for w in ('fwd', 'bwd')})
    judge_set(S, P)
    sm = dict(summary(dict(S, excluded=[])), centres=S['centres'])
    tw = S['centres']['two']
    log(f"the C3 read's own fits at h0 (post hoc): forward admits {sm['fwd_admits']} ({sm['refusals']['fwd']}), backward "
        f"{sm['bwd_admits']}, two-way {sm['two_admits']}; the two-way centre {tw['error_bg']!r} b_g, floor {tw['floor_bg']!r} "
        f"b_g, bound {tw['bound_bg']!r} b_g, agrees {tw['agrees']}; the backward centre "
        f"{S['centres']['bwd']['error_bg']!r} b_g; the record's pattern {sm['pattern']}")
    a8 = (not sm['fwd_admits'] and sm['bwd_admits'] and sm['two_admits'] and tw['agrees'] and sm['pattern']
          and round(tw['error_bg'], 3) == 0.539 and round(tw['bound_bg'], 3) == 1.941)
    ok &= a8
    log(f"  as tools/twoway_posthoc.out and DESIGN_twoway_v3 § 1 give them: {a8}")
    return ok


def main(argv):
    modes = [m for m in ('--dev', '--start', '--job', '--assemble') if m in argv]
    if len(modes) != 1 or not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        print(__doc__.split('Usage:')[1])
        print('refused: give exactly one mode, under python3 -I -B')
        return 2
    mode, me = modes[0], c3.sha(os.path.abspath(__file__))
    n = 16 if '--n16' in argv else 32
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    if mode != '--dev' and n == 32 and not c3.frozen_in_log(me):
        print(f"refused: this file's SHA-256, {me}, is not in LOG.md as frozen")
        return 2
    console, name = None, None
    if mode == '--start':
        if n == 32:
            d = os.path.join(HERE, 'out', 'twoway_' + time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()))
            os.makedirs(d, exist_ok=False)
        else:
            d = tempfile.mkdtemp(prefix='twoway-rehearsal-')
        console = open(os.path.join(d, 'start.out'), 'x', encoding='utf-8')
    elif mode == '--job':
        name, d = argv[argv.index('--job') + 1], argv[argv.index('--job') + 2]
        if name not in JOBS:
            print(f'refused: no job {name}')
            return 2
        console = open(os.path.join(d, f'job_{name}.out'), 'x', encoding='utf-8')
    elif mode == '--assemble':
        d = argv[argv.index('--assemble') + 1]
        busy = [j for j in JOBS if ending(d, j) is None and running(d, j)]
        if busy:
            print(f"refused: job {', '.join(busy)} still running, with no ending line in its log")
            return 2
        console = open(os.path.join(d, 'assemble.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        if console is not None:
            console.write(msg + '\n')
            console.flush()
    pv = provenance()
    log(f"Paper 3 two-way read, {mode[2:]}{' ' + name if mode == '--job' else ''}{', REHEARSAL at N = 16' if n == 16 else ''}, "
        f"start {stamp}; twoway_read.py {me}; c3_read.py {pv['c3_read']}; design {c3.sha(os.path.join(HERE, 'DESIGN_twoway_v3.md'))}")
    log(f"MIT checkout {pv['head']} (pin {pv['pinned']}), clean {pv['clean']}, trees the pin's {pv['trees']}, blobs {pv['blobs']}, "
        f"at pins {pv['at_pins']}, c3_read.py {pv['c3_ok']}, numpy {pv['numpy']}")
    if not pv['ok']:
        log('refused: the checkout is not the pinned, clean code, or c3_read.py is not the frozen, landed file')
        return 2
    try:
        if mode == '--dev':
            ok = dev(log)
            log(f"dev: {'ALL PASS' if ok else 'FAILED'}")
            return 0 if ok else 1
        if mode == '--start':
            log(f'run folder {d}')
            print(d)
            return 0
        if mode == '--job':
            ok = job(name, d, log, N=n)
            log(f"end {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}: {'done' if ok else 'stopped at the reproduction'}")
            return 0 if ok else 1
        out = assemble(d, log, N=n)
        c3.write_out(d, 'reading.json', out, log)
        for j, e in out['jobs'].items():
            if e in ('gone without an ending line', 'no log'):
                log(f'job {j}: {e}')
        log(f"judged {out['judged']}; counts {out['counts']}; not judged {out['not_judged']}")
        log(f"READING: {out['reading'] or ('none: ' + out.get('why', ''))}")
        return 0
    except c3.Stop as e:
        log(f'STOPPED: {e}')
        if mode == '--job' and name == '1' and 'repro.json' not in c3.held_outputs(d):
            c3.write_out(d, 'repro.json', dict(passed=False, why=f'the reproduction not made: {e}'), log)
        return 1
    except Exception as e:
        log(f'ENDED WITH AN EXCEPTION: {type(e).__name__}: {e}')
        if mode == '--job' and name == '1' and 'repro.json' not in c3.held_outputs(d):
            c3.write_out(d, 'repro.json', dict(passed=False, why=f'the reproduction not made: {type(e).__name__}: {e}'), log)
        raise
    finally:
        if console is not None:
            console.close()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
