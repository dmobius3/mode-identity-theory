"""Paper 3, R4's stop at C3: the member read at eps = 2, N = 32 with a ladder, a backward read and a reversed-order fit,
as DESIGN_c3_v3.md fixes it (final, its SHA-256 in LOG.md). Bench, 2026-12-14. MIT's own read: it scores nothing, files
nothing on OpenWave, and leaves M8.20.1's verdict untouched.

The code, imported read-only from the MIT checkout at the pinned commit, which the script checks is clean there with
every file at its blob: M8.20.1's run/member.py, readcore.py and loader.py, with the time arm and the FFT cubic they
import; its driver.py for the read's own helpers (targets_of, worst_of, charge_changes, held_values, runs_energy); its
qcontrols.QREG for control 1's line; the prototype's controls.qp for control 4's measure; guard.frozen for FROZEN.json,
held to its pin, and guard.require_record for the stored record, held to FROZEN.json.

What a job runs (§ 3):
- setup: FROZEN.json; step 1 (member.member_state) at C3, eps = 2, N = 32; control 1 at the point, within
  qcontrols.QREG['cubic_tol'], and if it fails nothing is evolved; the read's targets (driver.targets_of); the three
  directions from the record's fixed.json; the starts, H0 and member.step5's h0, C-bar and w-bar, each held to
  fixed.json's within HOLD, and n0 = ceil(duration / h0) to its step count;
- a trajectory set, forward at h0/f or backward at -h0/f: member.pair_runs over n0 f steps, observed every f steps,
  guarded at C-bar, with the hooks the read keeps (control 1 at each run's first, middle and last observations; control
  7's charges at every observation); member.to_frame given h0, or -h0 backward, so that the observations' times are
  their own; the set is excluded from every comparison where a run stopped past C-bar or did not finish, or control 1 or
  7 failed or is not a finite number (control 7 within FROZEN.json's ceiling for R4 at N = 32);
- the fits (fit_record): readcore.Fit at h0 on all the observations in the order taken, and on the first
  max(3, int(0.9 n)) of them, as readcore.floor cuts them; for a forward set also the reversed-order fits, on the same
  observations last to first and on the first nine tenths in time reversed, each mode's fraction taken by Fit's share on
  the reversed data's last observation (fraction_at), before its admission is taken. Per fit: the slow eigenvalues
  Fit.admitted passes, their fractions, the rank, readcore.admit's result, readcore.measures on the admitted, and the
  whole spectrum;
- R0, after the forward set at h0 is fitted and before anything else is read: each fit's six matched one to one with
  the record's (fits_1.json) by complex distance at the least largest distance, every pair within R0_TOL b_g, and in
  both fits the forward-decaying half spread against the forward-growing half (LINE). Reported beside it: the ranks, the
  largest distance over the whole spectra matched one to one (scipy's linear_sum_assignment) where the ranks agree, and
  whether the spectrum is the record's bit for bit. Every other job waits for R0 before its first fit; if R0 fails or
  is not made, no job fits anything more;
- R1, before the backward set at -h0: the first direction's +delta start, as pair_runs builds it, forward n0 steps at
  h0 under the guard and back n0 steps at -h0, held to R1_LINE of |(q, p)| (controls.qp, control 4's measure).

The jobs, one per performance core: fwd (h0, h0/2, h0/4), bwd (R1, then -h0, -h0/2, -h0/4), fwd8 (h0/8; c3_jacobian.py
follows it) and bwd8 (-h0/8). Each runs step 1 itself. Every output is written once and its SHA-256 logged in the job's
log as 'sha256 <hash> <name>'.

The assembly (§ 4) reads every output held to its logged SHA-256 and applies the terms and readings as written:
- a fit counts when exactly six slow eigenvalues pass Fit.admitted's radius and fraction gates, three on each side of
  the imaginary axis, whatever the admission finds; a set's halves are named by the forward dynamics, the growing half
  right of the axis in the forward read and left of it in the backward read and the reversed-order fit;
- spread against: a half's range at least LINE times the other's, and not zero;
- the ladder at h0 and h0/8, forward, in both fits: falls, the forward-decaying half's range at h0/8 at most FALL times
  its range at h0; does not fall, at least NOFALL times; otherwise neither;
- the backward read at h0 and the reversed-order fit at h0, in both fits: swap, the forward-growing half spread against
  the forward-decaying half; no swap, the reverse; otherwise neither. The backward read is judged only where R1 passed;
- a test that needs a fit that does not count, or a set that is excluded, is not judged;
- the readings table (decide): the table's 'any' in the ladder's column takes every value, not judged included.
The backward ladder below h0 enters no reading; it is reported with the rest: each halving's fall in both halves and
both directions, the growing half's range, R0, R1, the controls and the Jacobian's summary where it ran.

Usage:
  python3 -I -B -u c3_read.py --dev                 the development checks at N = 16, C3's point there read before in
                                                    development, and step 1 and the setup at N = 32, no run there;
                                                    writes a temporary folder
  python3 -I -B -u c3_read.py --start               makes out/run_<UTC start>/ and logs the provenance; prints it
  python3 -I -B -u c3_read.py --job NAME DIR        one job, fwd, bwd, fwd8 or bwd8, into DIR
  python3 -I -B -u c3_read.py --assemble DIR        the readings, once every job has ended
--start, --job and --assemble are refused unless this file's SHA-256 stands in LOG.md as frozen. With --n16 each takes
the same path at C3's point at N = 16, a rehearsal of the run's jobs, their R0 handoff and the assembly: --start then
makes a temporary folder, and no freeze is needed."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import hashlib  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
from scipy.optimize import linear_sum_assignment  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
MIT = '/Users/blake/mode-identity-theory/.claude/worktrees/m8-chat-continuation-e3a174'
OW_REL = 'files/tools/files/openwave/files'
RUN = os.path.join(MIT, OW_REL, 'm8-20-1', 'run')
with open(os.path.join(HERE, 'sources', 'pins.json'), encoding='utf-8') as _f:
    PINS = json.load(_f)
COMMIT = PINS['mit_commit']

sys.path.insert(0, RUN)
import driver as dv  # noqa: E402  (the read's helpers; it puts guard, the arm and the instrument on the path)
import guard  # noqa: E402
import loader as ld  # noqa: E402
import readcore as rc  # noqa: E402
import member as mb  # noqa: E402
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402  (the prototype's, read only)
import timearm as ta  # noqa: E402
assert dv.mb is mb and dv.rc is rc and dv.ld is ld and mb.rc is rc and mb.ld is ld, "the driver's imports are not the read's"

STEM, EPS = 'C3', 2.0
LINE = 100.0                 # spread against: one half's range at least this times the other's, and not zero
FALL, NOFALL = 1 / 8, 1 / 2  # the ladder: at h0/8 at most an eighth of h0's, or at least half of it
R0_TOL = 1e-2                # R0: each matched pair within this, in b_g
R1_LINE = 1e-10              # R1: control 4's line, of |(q, p)|
HOLD = 1e-10                 # h0, C-bar, w-bar and H0 held to the record's, relative
JOBS = {'fwd': [('fwd', 1), ('fwd', 2), ('fwd', 4)], 'bwd': ['R1', ('bwd', 1), ('bwd', 2), ('bwd', 4)],
        'fwd8': [('fwd', 8)], 'bwd8': [('bwd', 8)]}
SETS = [f'set_{d}_{f}.json' for d in ('fwd', 'bwd') for f in (1, 2, 4, 8)]
WAIT = 30.0                  # seconds between looks for R0


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def git(*args):
    return subprocess.run(['git', '-C', MIT] + list(args), capture_output=True, text=True, check=True).stdout.strip()


def provenance():
    """The checkout at the pin and clean where the code and the records are read; each module at its blob."""
    head = git('rev-parse', 'HEAD')
    dirty = git('status', '--porcelain', '--', OW_REL + '/m8-20-1', OW_REL + '/m8-20',
                'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1')
    files = {'member.py': mb.__file__, 'readcore.py': rc.__file__, 'loader.py': ld.__file__, 'driver.py': dv.__file__,
             'guard.py': guard.__file__, 'qcontrols.py': qc.__file__, 'controls.py': ct.__file__, 'timearm.py': ta.__file__,
             'fftcubic.py': sys.modules['fftcubic'].__file__}
    out = dict(head=head, pinned=COMMIT, clean=not dirty, numpy=np.__version__,
               files={k: dict(path=os.path.relpath(v, MIT), sha256=sha(v)) for k, v in files.items()})
    out['at_pins'] = {k: out['files'][k]['sha256'] == PINS[k] for k in ('readcore.py', 'member.py') if k in PINS}
    out['blobs'] = {k: git('hash-object', v) == git('rev-parse', '%s:%s' % (COMMIT, os.path.relpath(v, MIT)))
                    for k, v in files.items()}
    out['ok'] = head == COMMIT and out['clean'] and all(out['at_pins'].values()) and all(out['blobs'].values())
    return out


class Stop(Exception):
    """The job ends here, with why."""


def finite(x):
    return x is not None and isinstance(x, (int, float)) and math.isfinite(x)


# ---- the setup ------------------------------------------------------------------------------------------------------
def setup(N, log):
    """Step 1 and everything before any evolution, held to the record's fixed.json at N."""
    F = guard.frozen()
    member = next(m for m in F['members'] if (m['member'], m['N'], m['eps']) == (STEM, N, EPS))
    guard.require_record(F, ld.load(STEM, N, EPS))
    base = os.path.join(RUN, 'record', 'reads', f'C3_eps2_N{N}')
    with open(os.path.join(base, 'fixed.json'), encoding='utf-8') as f:
        fx = json.load(f)
    t0 = time.time()
    st = mb.member_state(STEM, N, EPS)
    if not st['ok']:
        raise Stop(f"step 1: {st['field']}: {st['why']}")
    S, c0, lam, rec = st['S'], st['c'], st['lam'], st['rec']
    log(f"step 1 held ({time.time() - t0:.1f} s): lam {lam!r}, seed {st['seed']}, solved {st['solved']}")
    c1p = mb.control1(S, c0)
    if not (finite(c1p) and c1p <= qc.QREG['cubic_tol']):
        raise Stop(f"control 1 at the point: {c1p!r} against {qc.QREG['cubic_tol']!r}, so nothing is evolved")
    targets = dv.targets_of(ld.reference(st['stored']), rec['r'])
    if len(targets) != 1 or targets[0]['cls'] != 'real' or targets[0]['size'] != 3:
        raise Stop(f'the targets: {targets!r}, one real triple expected')
    dirs = [(np.array([complex(*z) for z in d[0]]), np.array([complex(*z) for z in d[1]])) for d in fx['directions']]
    w = np.sqrt(lam)
    scale = mb.DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)
    starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dvv) for dc, dvv in dirs for s in (1.0, -1.0)]
    H0 = max(float(S.D.energy(c, v)) for c, v in starts)
    h0, cbar, wbar = mb.step5(S, H0)
    n0 = int(math.ceil(member['duration'] / h0))
    held = {k: dict(mine=x, record=fx[k], rel=abs(x - fx[k]) / abs(fx[k]), bits=x == fx[k])
            for k, x in (('h0', h0), ('cbar', cbar), ('wbar', wbar), ('H0', H0))}
    log(f"control 1 at the point {c1p:.3e}; k {len(dirs)}, delta's scale {scale!r}; held to fixed.json: " +
        ', '.join(f"{k} {v['mine']!r} ({'bit for bit' if v['bits'] else 'rel %.1e' % v['rel']})" for k, v in held.items())
        + f"; n0 {n0}")
    bad = [k for k, v in held.items() if not v['rel'] <= HOLD]
    if bad or n0 != fx['steps'][0] or member['duration'] != fx['duration'] or len(dirs) != fx['k']:
        raise Stop(f"the setup is not the record's: {bad}, n0 {n0} against {fx['steps'][0]}")
    return dict(N=N, S=S, c0=c0, lam=lam, rec=rec, targets=targets, b=targets[0]['b'], dirs=dirs, scale=scale,
                starts=starts, h0=h0, cbar=cbar, n0=n0, P=mb.omega_complement(rec), c1_point=c1p, held=held,
                c7_ceiling=F['ceilings']['members_c7'][f"{member['slot']}/{N}"], slot=member['slot'],
                record=base)


# ---- a trajectory set -----------------------------------------------------------------------------------------------
def run_set(C, direction, f):
    """The pairs at h0/f, or -h0/f backward, the controls, and the frame. Returns (the set's record, trajectories or
    None)."""
    sgn = 1.0 if direction == 'fwd' else -1.0
    h, nsteps = sgn * C['h0'] / f, C['n0'] * f
    name = f'{direction}_{f}'
    out = dict(set=name, direction=direction, f=f, h=h, nsteps=nsteps, every=f, past_cbar=None)
    hooks, runs, t0 = [], None, time.time()
    try:
        runs, sc = mb.pair_runs(C['S'], C['c0'], C['lam'], C['dirs'], h, nsteps, f, C['cbar'], record=hooks)
    except ta.Ceiling as e:
        out['past_cbar'] = dict(why=str(e), runs_finished=len(hooks))
    out['seconds_runs'] = round(time.time() - t0, 1)
    c1 = [(f'run {r}, observation {i}', v) for r, hk in enumerate(hooks) for i, v in hk['c1']]
    w1, bad1 = dv.worst_of(c1)
    w7, bad7 = dv.charge_changes(C['S'], hooks, C['starts'], name)
    out['control1'] = dict(worst=w1, invalid=bad1, values=dv.held_values(c1), line=qc.QREG['cubic_tol'])
    out['control7'] = dict(worst=w7, invalid=bad7, ceiling=C['c7_ceiling'])
    out['window'] = [mb.window_bound(C['S'], abs(h), hk['cmax']) for hk in hooks]
    ex = []
    if runs is None:
        ex.append('a run stopped past C-bar')
    if len(hooks) != 2 * len(C['dirs']):
        ex.append(f"{len(hooks)} of {2 * len(C['dirs'])} runs finished")
    if bad1 or not finite(w1) or w1 > qc.QREG['cubic_tol']:
        ex.append('control 1')
    if bad7 or not finite(w7) or w7 > C['c7_ceiling']:
        ex.append('control 7')
    out['excluded'] = ex
    if runs is None:
        return out, None
    out['energy'] = dv.runs_energy(C['S'], runs)
    trajs, rot = mb.to_frame(runs, sc, C['c0'], C['lam'], sgn * C['h0'], C['P'])
    del runs
    out['rotation'] = [float(x) for x in rot]
    out['observations'] = int(trajs[0].shape[1])
    return out, trajs


# ---- the fits -------------------------------------------------------------------------------------------------------
def fraction_at(fit, trajs, col):
    """readcore.Fit's share (its lines 35 to 41) with each trajectory's column col in place of its first: each mode's
    largest share over the trajectories."""
    Phi = fit.modes
    share = np.zeros((len(trajs), fit.rank))
    for i, t in enumerate(trajs):
        b = np.linalg.lstsq(Phi, t[:, col].astype(complex), rcond=None)[0]
        share[i] = np.abs(b) * np.linalg.norm(Phi, axis=0) / np.linalg.norm(t[:, col])
    return share.max(axis=0)


def cut(trajs):
    """The first nine tenths of the observations in the order taken, as readcore.floor cuts them."""
    return [t[:, :max(3, int(rc.FLOOR_SHARE * t.shape[1]))] for t in trajs]


def fit_record(trajs, dt, targets, last=False):
    """One fit, with last its fractions on the data's last observation, set before the admission is taken."""
    t0 = time.time()
    fit = rc.Fit(trajs, dt)
    if last:
        fit.fraction = fraction_at(fit, trajs, -1)
    try:
        rc.admit(fit, targets)
        adm = dict(ok=True, why=None)
    except rc.Admission as e:
        adm = dict(ok=False, why=str(e))
    idx = fit.admitted()
    lams = fit.lam[idx]
    return dict(rank=int(fit.rank), admission=adm, admitted=[int(j) for j in idx],
                slow=[[float(z.real), float(z.imag)] for z in lams], fractions=[float(fit.fraction[j]) for j in idx],
                measures=rc.measures(lams, targets[0]), fraction_on='last' if last else 'first',
                eigenvalues=[[float(z.real), float(z.imag)] for z in fit.lam],
                fractions_all=[float(x) for x in fit.fraction], seconds=round(time.time() - t0, 1))


def read_fits(trajs, dt, targets, reverse=False):
    """The full fit and the refit on the first nine tenths: in the order taken, or reversed, last to first."""
    if not reverse:
        return dict(full=fit_record(trajs, dt, targets), floor=fit_record(cut(trajs), dt, targets))
    return dict(full=fit_record([t[:, ::-1] for t in trajs], dt, targets, last=True),
                floor=fit_record([t[:, ::-1] for t in cut(trajs)], dt, targets, last=True))


def halves(fr, b, which):
    """A fit's admitted slow eigenvalues split at the imaginary axis and named by the forward dynamics: in the forward
    read the growing half lies right of the axis; in the backward read and the reversed-order fit, left of it."""
    lams = np.array([complex(*z) for z in fr['slow']], complex)
    fr_ = np.array(fr['fractions'])
    right, left = lams.real > 0, lams.real < 0
    six = len(lams) == 6 and right.sum() == 3 and left.sum() == 3
    g, d = (right, left) if which == 'fwd' else (left, right)

    def half(m):
        x = lams[m]
        if not len(x):
            return None
        return dict(range_bg=float(np.ptp(x.real) / b), centre=float(np.abs(x.real).mean()),
                    im_bg=float(np.abs(x.imag).max() / b), fractions=[float(v) for v in fr_[m]])
    return dict(six=bool(six), grow=half(g), decay=half(d))


def against(a, o):
    """Half a spread against half o: a's range at least LINE times o's, and not zero."""
    return a['range_bg'] > 0 and a['range_bg'] >= LINE * o['range_bg']


# ---- R0 and R1 ------------------------------------------------------------------------------------------------------
def r0(reads, record_fits, b):
    """The record reproduced at h0 forward."""
    theirs = {x['fit']: x for x in record_fits}
    out = {}
    for name in ('full', 'floor'):
        mine, rec = reads[name], theirs[name]
        a = [complex(*z) for z in mine['slow']]
        t_all = [complex(*z) for z in rec['eigenvalues']]
        t = [t_all[j] for j in rec['admitted']]
        row = dict(rank=mine['rank'], record_rank=rec['rank'], six=len(a) == 6 and len(t) == 6)
        if row['six']:
            row['largest_bg'] = min(max(abs(x - y) for x, y in zip(a, p)) for p in itertools.permutations(t)) / b
        else:
            row['largest_bg'] = None
        row['within'] = row['six'] and row['largest_bg'] <= R0_TOL
        h = halves(mine, b, 'fwd')
        row['halves'] = h
        row['pattern'] = bool(h['six'] and against(h['decay'], h['grow']))
        if mine['rank'] == rec['rank']:
            A = np.array([complex(*z) for z in mine['eigenvalues']])
            T = np.array(t_all)
            D = np.abs(A[:, None] - T[None, :])
            i, j = linear_sum_assignment(D)
            row['spectrum_largest_bg'] = float(D[i, j].max() / b)
        else:
            row['spectrum_largest_bg'] = None
        row['bit_for_bit'] = mine['eigenvalues'] == rec['eigenvalues']
        out[name] = row
    out['passed'] = all(out[n]['within'] and out[n]['pattern'] for n in ('full', 'floor'))
    return out


def run_r1(C):
    """The first direction's +delta start, forward n0 steps at h0 and back n0 steps at -h0, under the guard."""
    dc, dvv = C['dirs'][0]
    w = np.sqrt(C['lam'])
    c0, v0 = C['c0'] + C['scale'] * dc, 1j * w * C['c0'] + C['scale'] * dvv
    t0 = time.time()
    try:
        c1, v1 = ta.strang(c0.copy(), v0.copy(), C['h0'], C['n0'], C['S'].e, C['S'].X.cubic, cbar=C['cbar'])
        cb, vb = ta.strang(c1, v1, -C['h0'], C['n0'], C['S'].e, C['S'].X.cubic, cbar=C['cbar'])
    except ta.Ceiling as e:
        return dict(rev=None, line=R1_LINE, passed=False, why=f'past C-bar: {e}', seconds=round(time.time() - t0, 1))
    rev = ct.qp(cb - c0, vb - v0) / ct.qp(c0, v0)
    return dict(rev=rev, line=R1_LINE, passed=bool(finite(rev) and rev <= R1_LINE), why=None,
                seconds=round(time.time() - t0, 1))


# ---- the job --------------------------------------------------------------------------------------------------------
def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, np.ndarray):
        return jsonable(x.tolist())
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (complex, np.complexfloating)):
        return [jsonable(float(x.real)), jsonable(float(x.imag))]
    if isinstance(x, (float, np.floating)):
        return float(x) if math.isfinite(x) else str(float(x))
    if isinstance(x, (int, np.integer)):
        return int(x)
    return x


def write_out(d, name, obj, log):
    """Written once, whole, then renamed into place, and its SHA-256 logged."""
    path = os.path.join(d, name)
    if os.path.exists(path):
        raise FileExistsError(path)
    tmp = path + '.part'
    with open(tmp, 'x', encoding='utf-8') as f:
        json.dump(jsonable(obj), f, indent=1)
    os.rename(tmp, path)
    log(f'sha256 {sha(path)} {name}')
    return path


def held_outputs(d):
    """Every output a log in d logged, 'sha256 <hash> <name>': the jobs' logs and the Jacobian's."""
    out = {}
    logs = [os.path.join(d, n) for n in os.listdir(d) if n.startswith('job_') and n.endswith('.out')]
    logs += [os.path.join(d, 'jacobian', 'run.out')] if os.path.exists(os.path.join(d, 'jacobian', 'run.out')) else []
    for p in logs:
        with open(p, encoding='utf-8') as f:
            for line in f:
                m = re.match(r'sha256 ([0-9a-f]{64}) (\S+)$', line.strip())
                if m:
                    out[m.group(2)] = m.group(1)
    return out


def read_held(d, name, held):
    path = os.path.join(d, name)
    if name not in held or not os.path.exists(path) or sha(path) != held[name]:
        raise PermissionError(f'{name} is not held to the SHA-256 its job logged')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def await_r0(d, log):
    """R0's result, once the forward job at h0 has written it and logged its SHA-256."""
    t0, said = time.time(), False
    while True:
        held = held_outputs(d)
        if 'r0.json' in held:
            r = read_held(d, 'r0.json', held)
            log(f"R0 {'passed' if r['passed'] else 'FAILED or not made'}, read after {time.time() - t0:.0f} s of waiting")
            return r
        if not said:
            log('waiting for R0 before the first fit')
            said = True
        time.sleep(WAIT)


def job(name, d, log, N=32):
    """One job's items, in order, at C3's point at N."""
    C = setup(N, log)
    with open(os.path.join(C['record'], 'fits_1.json'), encoding='utf-8') as f:
        record_fits = json.load(f)['fits']
    r0_ok = None
    for item in JOBS[name]:
        if item == 'R1':
            r = run_r1(C)
            log(f"R1: {r['rev']!r} of |(q, p)| against {R1_LINE}, {'passed' if r['passed'] else 'FAILED'} ({r['seconds']} s)"
                + (f"; {r['why']}" if r['why'] else ''))
            write_out(d, 'r1.json', r, log)
            continue
        direction, f = item
        s, trajs = run_set(C, direction, f)
        log(f"{s['set']}: runs {s['seconds_runs']} s, control 1 {s['control1']['worst']}, control 7 {s['control7']['worst']}, "
            f"past C-bar {s['past_cbar'] is not None}, rotation {s.get('rotation')}, excluded {s['excluded'] or 'no'}")
        first = direction == 'fwd' and f == 1
        if trajs is not None and not first and r0_ok is None:
            r0_ok = await_r0(d, log)['passed']
        if trajs is None:
            s['reads'] = None
            s['why'] = 'no trajectories: a run stopped past C-bar'
            if first:
                write_out(d, 'r0.json', dict(passed=False, why='R0 not made: the forward set at h0 stopped past C-bar'), log)
        elif first:
            s['reads'] = {'fwd': read_fits(trajs, C['h0'], C['targets'])}
            r = r0(s['reads']['fwd'], record_fits, C['b'])
            r0_ok = r['passed']
            write_out(d, 'r0.json', r, log)
            log('R0 ' + ('passed' if r0_ok else 'FAILED') + ': ' + '; '.join(
                f"{n}: ranks {r[n]['rank']}/{r[n]['record_rank']}, six within {r[n]['largest_bg']} b_g, pattern {r[n]['pattern']}, "
                f"whole spectrum {r[n]['spectrum_largest_bg']} b_g, bit for bit {r[n]['bit_for_bit']}" for n in ('full', 'floor')))
            if r0_ok:
                s['reads']['rev'] = read_fits(trajs, C['h0'], C['targets'], reverse=True)
        elif r0_ok:
            s['reads'] = {direction: read_fits(trajs, C['h0'], C['targets'])}
            if direction == 'fwd':
                s['reads']['rev'] = read_fits(trajs, C['h0'], C['targets'], reverse=True)
        else:
            s['reads'] = None
            s['why'] = 'R0 failed or was not made, so nothing else is read'
        del trajs
        if s.get('reads'):
            for which, fr in s['reads'].items():
                h = {k: halves(fr[k], C['b'], which) for k in ('full', 'floor')}
                log(f"  {s['set']} {which}: " + '; '.join(
                    f"{k}: rank {fr[k]['rank']}, six {h[k]['six']}, growing {h[k]['grow']['range_bg'] if h[k]['grow'] else None}, "
                    f"decaying {h[k]['decay']['range_bg'] if h[k]['decay'] else None} b_g, admitted {fr[k]['admission']['ok']}"
                    for k in ('full', 'floor')))
        write_out(d, f"set_{s['set']}.json", s, log)
        if r0_ok is False:
            log('R0 failed: this job reads nothing more')
            return False
    return True


# ---- the assembly ---------------------------------------------------------------------------------------------------
def decide(ladder, bwd, rev):
    """DESIGN_c3_v3 § 4's table, as written; 'any' takes every value of the ladder's column."""
    if bwd == 'swap' and rev == 'swap':
        return 'Sensitive to fitting order'
    if rev == 'no swap' and ladder in ('falls', 'does not fall') and bwd in ('swap', 'no swap'):
        step = 'Step-sensitive' if ladder == 'falls' else 'Step-persistent'
        half = "the data's weak half" if bwd == 'swap' else 'the forward-decaying half'
        return f'{step}, on {half}'
    return None


def judge(sets, r1ok, b):
    """The terms from the sets' fits: the ladder, the backward read at h0 and the reversed-order fit at h0."""
    H = {}
    for s in sets.values():
        if s.get('reads') and not s['excluded']:
            for which, fr in s['reads'].items():
                H[(s['set'], which)] = {k: halves(fr[k], b, which) for k in ('full', 'floor')}

    def counts(key):
        return key in H and all(H[key][k]['six'] for k in ('full', 'floor'))

    def swap_term(key):
        if not counts(key):
            return 'not judged'
        if all(against(H[key][k]['grow'], H[key][k]['decay']) for k in ('full', 'floor')):
            return 'swap'
        if all(against(H[key][k]['decay'], H[key][k]['grow']) for k in ('full', 'floor')):
            return 'no swap'
        return 'neither'
    if counts(('fwd_1', 'fwd')) and counts(('fwd_8', 'fwd')):
        r = {k: H[('fwd_8', 'fwd')][k]['decay']['range_bg'] / H[('fwd_1', 'fwd')][k]['decay']['range_bg']
             if H[('fwd_1', 'fwd')][k]['decay']['range_bg'] > 0 else math.inf for k in ('full', 'floor')}
        ladder = 'falls' if all(x <= FALL for x in r.values()) else 'does not fall' if all(x >= NOFALL for x in r.values()) else 'neither'
    else:
        r, ladder = None, 'not judged'
    bwd = swap_term(('bwd_1', 'bwd')) if r1ok else 'not judged'
    rev = swap_term(('fwd_1', 'rev'))
    return dict(ladder=ladder, ladder_ratio=r, backward=bwd, reversed=rev, reading=decide(ladder, bwd, rev),
                counted=sorted(f'{a} {w}' for a, w in H if counts((a, w))), halves={f'{a} {w}': v for (a, w), v in H.items()})


def falls(sets, b):
    """Each halving's fall in both halves, both fits and both directions, and the growing half's range on the ladder,
    reported."""
    out = {}
    for d, which in (('fwd', 'fwd'), ('bwd', 'bwd'), ('fwd', 'rev')):
        for k in ('full', 'floor'):
            rows = {}
            for f in (1, 2, 4, 8):
                s = sets.get(f'set_{d}_{f}.json')
                if s and s.get('reads') and which in s['reads']:
                    h = halves(s['reads'][which][k], b, which)
                    rows[f] = h if h['six'] else None
            out[f'{which} {k}'] = dict(
                grow={f: (h['grow']['range_bg'] if h else None) for f, h in rows.items()},
                decay={f: (h['decay']['range_bg'] if h else None) for f, h in rows.items()},
                halvings={f'{f}->{2 * f}': dict(
                    grow=rows[f]['grow']['range_bg'] / rows[2 * f]['grow']['range_bg']
                    if rows.get(f) and rows.get(2 * f) and rows[2 * f]['grow']['range_bg'] > 0 else None,
                    decay=rows[f]['decay']['range_bg'] / rows[2 * f]['decay']['range_bg']
                    if rows.get(f) and rows.get(2 * f) and rows[2 * f]['decay']['range_bg'] > 0 else None)
                    for f in (1, 2, 4)})
    return out


def assemble(d, log, N=32):
    held = held_outputs(d)
    r0r = read_held(d, 'r0.json', held)
    sets = {n: read_held(d, n, held) for n in SETS if n in held}
    r1 = read_held(d, 'r1.json', held) if 'r1.json' in held else None
    jac = read_held(d, 'jacobian/summary.json', held) if 'jacobian/summary.json' in held else None
    missing = [n for n in SETS if n not in sets]
    b = ld_b(N)
    out = dict(N=N, r0=r0r, r1=r1, missing=missing, controls={n: dict(excluded=s['excluded'], control1=s['control1']['worst'],
                                                                    control7=s['control7']['worst'], past_cbar=s['past_cbar'],
                                                                    rotation=s.get('rotation'))
                                                       for n, s in sets.items()}, b=b)
    if not r0r['passed']:
        out.update(reading=None, why='R0 failed or was not made: nothing else is read, and the difference is the finding')
    else:
        out['terms'] = judge(sets, bool(r1 and r1['passed']), b)
        out['reading'] = out['terms']['reading']
        out['falls'] = falls(sets, b)
    out['jacobian'] = jac
    return out


def ld_b(N=32):
    """b_g of the stored triple at N, as driver.targets_of forms it from the stored record's reference."""
    ref = ld.reference(ld.load(STEM, N, EPS))['groups']
    assert len(ref) == 1
    return rc.tolerance(complex(*ref[0]['lead']))


# ---- the development check ------------------------------------------------------------------------------------------
def dev(log):
    ok = True
    # the table, row by row, and what it leaves alone
    rows = [(('falls', 'swap', 'no swap'), "Step-sensitive, on the data's weak half"),
            (('falls', 'no swap', 'no swap'), 'Step-sensitive, on the forward-decaying half'),
            (('does not fall', 'swap', 'no swap'), "Step-persistent, on the data's weak half"),
            (('does not fall', 'no swap', 'no swap'), 'Step-persistent, on the forward-decaying half'),
            (('neither', 'swap', 'swap'), 'Sensitive to fitting order'),
            (('not judged', 'swap', 'swap'), 'Sensitive to fitting order'),
            (('falls', 'swap', 'swap'), 'Sensitive to fitting order'),
            (('neither', 'swap', 'no swap'), None), (('falls', 'not judged', 'no swap'), None),
            (('falls', 'no swap', 'swap'), None), (('falls', 'neither', 'no swap'), None),
            (('falls', 'swap', 'not judged'), None)]
    t = all(decide(*a) == want for a, want in rows)
    log(f"the readings table, {len(rows)} rows: {'as written' if t else 'WRONG'}")
    ok &= t

    # the terms on planted halves
    def planted(gr, de, which='fwd', six=True):
        """A fit whose halves have the ranges gr and de (in b_g = 1), named by which."""
        g = [0.02, 0.02 + gr / 2, 0.02 + gr] if six else [0.02, 0.02 + gr]
        e = [-0.02, -0.02 - de / 2, -0.02 - de]
        right, left = (g, e) if which == 'fwd' else ([-x for x in e], [-x for x in g])
        return dict(slow=[[x, 0.0] for x in right + left], fractions=[0.1] * (len(right) + len(left)))

    def S(name, which, gr, de, six=True, excluded=()):
        fr = {k: planted(gr, de, which, six) for k in ('full', 'floor')}
        return dict(set=name, excluded=list(excluded), reads={which: fr})
    base = {'fwd_1': S('fwd_1', 'fwd', 1e-4, 0.6), 'fwd_8': S('fwd_8', 'fwd', 1e-4, 0.05),
            'bwd_1': S('bwd_1', 'bwd', 0.6, 1e-4)}
    base['fwd_1']['reads']['rev'] = {k: planted(1e-4, 0.6, 'rev') for k in ('full', 'floor')}
    cases = [(base, True, ('falls', 'swap', 'no swap')),
             (dict(base, fwd_8=S('fwd_8', 'fwd', 1e-4, 0.4)), True, ('does not fall', 'swap', 'no swap')),
             (dict(base, fwd_8=S('fwd_8', 'fwd', 1e-4, 0.2)), True, ('neither', 'swap', 'no swap')),
             (base, False, ('falls', 'not judged', 'no swap')),
             (dict(base, bwd_1=S('bwd_1', 'bwd', 1e-4, 0.6)), True, ('falls', 'no swap', 'no swap')),
             (dict(base, bwd_1=S('bwd_1', 'bwd', 0.6, 0.01)), True, ('falls', 'neither', 'no swap')),
             (dict(base, fwd_8=S('fwd_8', 'fwd', 1e-4, 0.05, excluded=['control 7'])), True, ('not judged', 'swap', 'no swap')),
             (dict(base, fwd_8=S('fwd_8', 'fwd', 1e-4, 0.05, six=False)), True, ('not judged', 'swap', 'no swap')),
             (dict(base, bwd_1=S('bwd_1', 'bwd', 0.6, 0.0)), True, ('falls', 'swap', 'no swap')),
             (dict(base, bwd_1=S('bwd_1', 'bwd', 0.0, 0.0)), True, ('falls', 'neither', 'no swap'))]
    rev_swap = dict(base)
    rev_swap['fwd_1'] = dict(base['fwd_1'], reads=dict(base['fwd_1']['reads'], rev={k: planted(0.6, 1e-4, 'rev') for k in ('full', 'floor')}))
    cases.append((rev_swap, True, ('falls', 'swap', 'swap')))
    good = True
    for sets, r1ok, want in cases:
        j = judge(sets, r1ok, 1.0)
        got = (j['ladder'], j['backward'], j['reversed'])
        good &= got == want
        if got != want:
            log(f'  planted terms: got {got}, wanted {want}')
    log(f"the terms on {len(cases)} planted cases: {'as written' if good else 'WRONG'}")
    ok &= good

    # N = 16: the forward set at h0 against the record's, the reversed-order and backward fits, R1
    d = tempfile.mkdtemp(prefix='c3-read-dev-')
    log(f'N = 16 into {d}')
    C = setup(16, log)
    with open(os.path.join(C['record'], 'fits_1.json'), encoding='utf-8') as f:
        record_fits = json.load(f)['fits']
    s, trajs = run_set(C, 'fwd', 1)
    log(f"fwd_1 at N = 16: runs {s['seconds_runs']} s, control 1 {s['control1']['worst']!r}, control 7 {s['control7']['worst']!r}, "
        f"rotation {s['rotation']}, excluded {s['excluded'] or 'no'}")
    with open(os.path.join(C['record'], 'reports.json'), encoding='utf-8') as f:
        rp = json.load(f)
    same_rot = s['rotation'] == [float(x) for x in rp['rotation']['1']]
    log(f"  its rotation is the record's bit for bit: {same_rot}")
    ok &= same_rot
    reads = read_fits(trajs, C['h0'], C['targets'])
    r = r0(reads, record_fits, C['b'])
    log('  R0 at N = 16: ' + '; '.join(
        f"{n}: ranks {r[n]['rank']}/{r[n]['record_rank']}, six within {r[n]['largest_bg']} b_g, pattern {r[n]['pattern']}, "
        f"whole spectrum {r[n]['spectrum_largest_bg']} b_g, bit for bit {r[n]['bit_for_bit']}" for n in ('full', 'floor')))
    ok &= all(r[n]['bit_for_bit'] for n in ('full', 'floor'))
    fit = rc.Fit(trajs, C['h0'])
    f0 = fraction_at(fit, trajs, 0)
    same_frac = bool(np.array_equal(f0, fit.fraction))
    log(f"  fraction_at on the first observation is Fit's fraction bit for bit: {same_frac}")
    ok &= same_frac
    rv = read_fits(trajs, C['h0'], C['targets'], reverse=True)
    rfit = rc.Fit([t[:, ::-1] for t in trajs], C['h0'])
    f_last = fraction_at(rfit, [t[:, ::-1] for t in trajs], -1)
    same_last = bool(np.array_equal(np.array(rv['full']['fractions_all']), f_last))
    log(f"  the reversed fit keeps the last observation's fractions ({same_last}); smallest admitted fraction "
        f"{min(rv['full']['fractions']) if rv['full']['fractions'] else None}, against Fit's own first-column "
        f"{min(rfit.fraction[j] for j in rv['full']['admitted']) if rv['full']['admitted'] else None}")
    ok &= same_last
    del trajs
    sb, tb = run_set(C, 'bwd', 1)
    log(f"bwd_1 at N = 16: runs {sb['seconds_runs']} s, control 1 {sb['control1']['worst']!r}, control 7 {sb['control7']['worst']!r}, "
        f"rotation {sb['rotation']}, excluded {sb['excluded'] or 'no'}")
    rb = read_fits(tb, C['h0'], C['targets'])
    del tb
    for which, fr in (('fwd', reads), ('rev', rv), ('bwd', rb)):
        h = {k: halves(fr[k], C['b'], which) for k in ('full', 'floor')}
        log(f"  {which}: " + '; '.join(f"{k}: rank {fr[k]['rank']}, six {h[k]['six']}, growing "
                                       f"{h[k]['grow']['range_bg'] if h[k]['grow'] else None}, decaying "
                                       f"{h[k]['decay']['range_bg'] if h[k]['decay'] else None} b_g, admitted "
                                       f"{fr[k]['admission']['ok']}" for k in ('full', 'floor')))
    r1 = run_r1(C)
    log(f"R1 at N = 16: {r1['rev']!r}, {'passed' if r1['passed'] else 'FAILED'} ({r1['seconds']} s)")
    ok &= r1['passed']
    # N = 32: the setup alone, no evolution
    C32 = setup(32, log)
    log(f"N = 32 setup held: n0 {C32['n0']}, P {C32['P'].shape}, b_g {C32['b']!r}, control 7's ceiling {C32['c7_ceiling']!r}, "
        f"assembly's b_g the same {ld_b() == C32['b']}")
    ok &= ld_b() == C32['b']
    return ok


def frozen_in_log(me):
    with open(os.path.join(HERE, 'LOG.md'), encoding='utf-8') as f:
        return any(me in line and 'FROZEN' in line for line in f)


def main(argv):
    modes = [m for m in ('--dev', '--start', '--job', '--assemble') if m in argv]
    if len(modes) != 1 or not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        print(__doc__.split('Usage:')[1])
        print('refused: give exactly one mode, under python3 -I -B')
        return 2
    mode, me = modes[0], sha(os.path.abspath(__file__))
    n = 16 if '--n16' in argv else 32
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    if mode != '--dev' and n == 32 and not frozen_in_log(me):
        print(f'refused: this file\'s SHA-256, {me}, is not in LOG.md as frozen')
        return 2
    console = None
    if mode == '--start':
        if n == 32:
            d = os.path.join(HERE, 'out', 'run_' + time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()))
            os.makedirs(d, exist_ok=False)
        else:
            d = tempfile.mkdtemp(prefix='c3-read-rehearsal-')
        console = open(os.path.join(d, 'start.out'), 'x', encoding='utf-8')
    elif mode == '--job':
        name, d = argv[argv.index('--job') + 1], argv[argv.index('--job') + 2]
        if name not in JOBS:
            print(f'refused: no job {name}')
            return 2
        console = open(os.path.join(d, f'job_{name}.out'), 'x', encoding='utf-8')
    elif mode == '--assemble':
        d = argv[argv.index('--assemble') + 1]
        console = open(os.path.join(d, 'assemble.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        if console is not None:
            console.write(msg + '\n')
            console.flush()
    pv = provenance()
    log(f"Paper 3 C3 read, {mode[2:]}{' ' + name if mode == '--job' else ''}{', REHEARSAL at N = 16' if n == 16 else ''}, "
        f"start {stamp}; c3_read.py {me}; "
        f"design {sha(os.path.join(HERE, 'DESIGN_c3_v3.md'))}; c3_jacobian.py {sha(os.path.join(HERE, 'c3_jacobian.py'))}")
    log(f"MIT checkout {pv['head']} (pin {pv['pinned']}), clean {pv['clean']}, at pins {pv['at_pins']}, blobs {pv['blobs']}, "
        f"numpy {pv['numpy']}")
    if not pv['ok']:
        log('refused: the checkout is not the pinned, clean code')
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
            log(f"end {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}: {'done' if ok else 'stopped at R0'}")
            return 0 if ok else 1
        out = assemble(d, log, N=n)
        write_out(d, 'reading.json', out, log)
        if out.get('terms'):
            t = out['terms']
            log(f"the ladder: {t['ladder']} ({t['ladder_ratio']}); the backward read at h0: {t['backward']}; "
                f"the reversed-order fit at h0: {t['reversed']}")
        log(f"READING: {out['reading'] or ('none: ' + out.get('why', 'reported as it falls'))}")
        return 0
    except Stop as e:
        log(f'STOPPED: {e}')
        if mode == '--job' and name == 'fwd' and 'r0.json' not in held_outputs(d):
            write_out(d, 'r0.json', dict(passed=False, why=f'R0 not made: {e}'), log)
        return 1
    except Exception as e:
        log(f'ENDED WITH AN EXCEPTION: {type(e).__name__}: {e}')
        if mode == '--job' and name == 'fwd' and 'r0.json' not in held_outputs(d):
            write_out(d, 'r0.json', dict(passed=False, why=f'R0 not made: {type(e).__name__}: {e}'), log)
        raise
    finally:
        if console is not None:
            console.close()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
