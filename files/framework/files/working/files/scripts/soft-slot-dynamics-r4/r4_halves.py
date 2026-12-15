"""Paper 3, R4's stop at C3: where the decaying half's spread comes from. The test DESIGN_v4.md fixes (final, its
SHA-256 in LOG.md), on synthetic systems at C3's stored groups at N = 32, eps = 2. Bench, 2026-12-14.

Purely synthetic. No member is stepped and no registered point is read. From M8.20.1's record this reads what the
synthetic diagnostic's Tier 1 reads (C3's stored groups and generalized kernel, its tolerance b_g and its duration,
through the read's loader and test 2's stored()) and, at N = 32, the h0 and step count of the read that stopped R4
(record/reads/C3_eps2_N32/fixed.json, at its pin in sources/pins.json).

The code, imported read-only from the MIT checkout at the pinned commit, which the script checks is clean there:
- the read that read R4: M8.20.1's run/readcore.py (the fit, the admission, the measures) and run/member.py (the frame
  and the projection), and run/loader.py;
- test 2's test_read.py, M8.20's, for stored() and the directions;
- the synthetic diagnostic's tier1.py, at its pinned SHA-256, for the octahedral system (OctSystem), the drift's
  first-order maps (duhamel, drift_terms), the trajectories (trajectories, run_sectors) and the pair (lab_runs).
The read is imported first, so that tier1.py's own imports bind the same modules (checked).

What this script adds:
- the context at N = 32, built as tier1.context builds it at N = 16, the same draws in the same order, from a new
  stream, default_rng([SEED, 32, 200, ...]); the step's and the cubic's calibrations are left out, as the test uses
  neither. At N = 16 on tier1's own stream it reproduces tier1's reads (--dev);
- the group sizes N = 32 holds and N = 16 did not, 4, 6 and 8, carried on the octahedral sectors by tier1's own rule
  for its size 5 (T and E): the fewest sectors, largest first, so 4 = T + A, 6 = T + T, 8 = T + T + E. A modelling
  choice, INFERRED, as tier1's assignment is;
- the backward maps: over each observation interval run backward from t_j = -j h0, the exact map expm(-h0 G) and the
  drift's first-order term, -eta / sqrt(K) sum_k Re[e^{i(Omega_k t_j + phi_k)} F_k^b] with
  F_k^b = duhamel(-G, Q_k, -Omega_k, h0): Duhamel's formula for the backward flow, the drift's cosines continued to
  negative t. tier1.trajectories runs them, given the backward maps and times and -eta;
- the backward read: the pair built at the observations' own times, 0, -h0, -2 h0, ...; the frame stage given those
  times (member.to_frame at -h0), so that it demodulates at the measured rotation as the forward read does; the fit at
  h0 on the observations in the order taken, so every lambda changes sign; the refit on the first nine tenths, nearest
  t = 0, as readcore.floor cuts;
- the reversed-order fit: the forward read's projected observations fitted last to first, all of them, and for the
  refit the first nine tenths in time reversed, the same physical window;
- per fit and half, the halves named by the forward dynamics: the range, centre and largest |Im| of the real parts,
  each mode's fraction (readcore.Fit), the mirror (readcore.measures), the rank and the admission (readcore.admit);
- the backward check on the maps alone, then the predictions P1 to P5 and the reading, by DESIGN_v4 § 3.

Usage: python3 -I -B -u r4_halves.py [--dev]. A run writes out/run_<UTC start>/run.out and results.json, each once;
--dev runs the development checks and writes nothing."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing as mp  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
from scipy.linalg import expm  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
MIT = '/Users/blake/mode-identity-theory/.claude/worktrees/m8-chat-continuation-e3a174'
OW_REL = 'files/tools/files/openwave/files'
OW = os.path.join(MIT, OW_REL)
RUN, M820, SYN = os.path.join(OW, 'm8-20-1', 'run'), os.path.join(OW, 'm8-20'), os.path.join(OW, 'm8-20-1', 'synthetic')
with open(os.path.join(HERE, 'sources', 'pins.json'), encoding='utf-8') as _f:
    PINS = json.load(_f)
COMMIT = PINS['mit_commit']

sys.path.insert(0, RUN)
import readcore as rc  # noqa: E402
import loader as ld  # noqa: E402
import member as mb  # noqa: E402
sys.path.insert(0, M820)
import test_read as t2  # noqa: E402
_spec = importlib.util.spec_from_file_location('tier1', os.path.join(SYN, 'tier1.py'))
t1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(t1)
assert t1.mb is mb and t1.rc is rc and t1.ld is ld and t1.t2 is t2, "tier1's imports are not the read's"

N, EPS, CODE = 32, 2.0, 200
SEED = t1.SEED                                  # 7302020, the diagnostic's development seed
STREAM = [SEED, N, CODE]                        # the new stream for N = 32; tier1's at N = 16 is [SEED, CODE]
SEEDS = (1, 2, 3, 4)
SIZE_EXT = {4: 'TA', 6: 'TT', 8: 'TTE'}         # by tier1's rule for 5 ('TE'): the fewest sectors, largest first
ETA0 = 2 * t1.FAST_TARGET * EPS / 50.0          # eta0 = 2 e eps / lambda, the chain's size (INFERRED), lambda checked below
ETAS = (ETA0 / 10, ETA0, 10 * ETA0)
LINE = 100.0                                    # one half spread against the other: its range at least this times the other's, and not zero
TOL = 1e-2                                      # P1: both halves within this, in b_g
P5_RECORD, P5_FACTOR = 1.468, 10.0              # P5: the forward refit's decaying range within this factor of the record's, in b_g
FALL = (3.5, 4.5)                               # the backward check: the fall when eta halves from 10 eta0
ABOVE = 100.0                                   # ... with the difference at 5 eta0 at least this times the floor

for _k, _v in SIZE_EXT.items():
    assert t1.SIZE_TO.get(_k, _v) == _v
t1.SIZE_TO.update(SIZE_EXT)
assert t1.SIZE_TO == {3: 'T', 2: 'E', 1: 'A', 5: 'TE', 4: 'TA', 6: 'TT', 8: 'TTE'}


def CKEY(z):
    return (z.real, z.imag)


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def git(*args):
    return subprocess.run(['git', '-C', MIT] + list(args), capture_output=True, text=True, check=True).stdout.strip()


def provenance():
    """The checkout at the pin and clean where the code and the record are read; the files at their pins and blobs."""
    head = git('rev-parse', 'HEAD')
    dirty = git('status', '--porcelain', '--', OW_REL + '/m8-20-1', OW_REL + '/m8-20', 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1')
    files = {'tier1.py': os.path.join(SYN, 'tier1.py'), 'readcore.py': rc.__file__, 'member.py': mb.__file__,
             'loader.py': ld.__file__, 'test_read.py': t2.__file__,
             'fixed_C3_eps2_N32.json': os.path.join(RUN, 'record', 'reads', 'C3_eps2_N32', 'fixed.json')}
    out = dict(head=head, pinned=COMMIT, clean=not dirty, files={k: dict(path=os.path.relpath(v, MIT), sha256=sha(v)) for k, v in files.items()})
    out['at_pins'] = {k: out['files'][k]['sha256'] == PINS[k] for k in ('tier1.py', 'readcore.py', 'member.py', 'fixed_C3_eps2_N32.json')}
    out['blobs'] = {k: git('hash-object', files[k]) == git('rev-parse', '%s:%s' % (COMMIT, os.path.relpath(files[k], MIT)))
                    for k in ('readcore.py', 'member.py', 'loader.py', 'test_read.py', 'tier1.py')}
    out['ok'] = head == COMMIT and out['clean'] and all(out['at_pins'].values()) and all(out['blobs'].values())
    return out


# ---- the context -----------------------------------------------------------------------------------------------------

def record32():
    with open(os.path.join(RUN, 'record', 'reads', 'C3_eps2_N32', 'fixed.json'), encoding='utf-8') as f:
        fx = json.load(f)
    return float(fx['h0']), fx


def context(n, dt, key, seeds=SEEDS):
    """tier1.context's system at C3, eps = 2, cutoff n, observed every dt, from default_rng(key + [0]) and the
    directions from default_rng(key + [seed]): the same draws in the same order (the step's and the cubic's forms drawn
    and unused), without the calibrations. Adds the backward maps."""
    rng = np.random.default_rng(key + [0])
    p = ld.load('C3', n, EPS)
    groups, sdim = t2.stored('C3', n, EPS)
    lead = {g['at']: g['L'] for g in ld.pair_leading(p)}
    targets = [dict(g, b=rc.tolerance(lead[j])) for j, g in enumerate(p.groups)]
    if len(targets) != 1 or targets[0]['cls'] != 'real' or targets[0]['size'] != 3:
        raise ValueError('C3: one slow group, a real triple, expected')
    duration = float(ld.duration(p))
    nt = int(math.ceil(duration / dt)) + 1
    lam = float(p.lam)
    sysm = t1.OctSystem(groups, sdim, rng)
    c0 = rng.normal(size=sysm.q) + 1j * rng.normal(size=sysm.q)
    c0 /= np.linalg.norm(c0)

    def sym(Si, inert, ref):
        nn = Si.shape[0]
        K = rng.normal(size=(nn, nn))
        K = 0.5 * (K + K.T)
        K[inert, :] = 0.0
        K[:, inert] = 0.0
        P = Si.T @ K @ Si
        return P * (np.linalg.norm(ref, 2) / np.linalg.norm(P, 2))
    {s: sym(sysm.Sib[s], sysm.inert[s], sysm.B[s]) for s, _ in t1.SECTORS}       # the step's equivariant split, unused
    sym(sysm.Si, sysm.inert_lab, sysm.Bx)                                         # the step's contrast split, unused
    nK = len(sysm.omegas)
    Pdr = [{s: sym(sysm.Sib[s], sysm.inert[s], sysm.B[s]) for s, _ in t1.SECTORS} for _ in range(nK)]
    phi = rng.uniform(0.0, 2 * np.pi, nK)
    rng.normal(size=(sysm.n['T'], sysm.n['T']))                                   # the cubic's form, unused
    dirs = {sd: t2.System.directions(sysm, 3, np.random.default_rng(key + [sd])) for sd in seeds}
    wmax = max(np.abs(np.linalg.eigvals(sysm.G[s])).max() for s, _ in t1.SECTORS)
    assert wmax * dt < math.pi, 'a fast frequency past the observation interval'
    E, Eb, Fst, Fstb = {}, {}, {}, {}
    for s, _ in t1.SECTORS:
        E[s], Eb[s] = expm(dt * sysm.G[s]), expm(-dt * sysm.G[s])
        F = [t1.duhamel(sysm.G[s], sysm.Js[s] @ Pdr[k][s], sysm.omegas[k], dt) for k in range(nK)]
        Fb = [t1.duhamel(-sysm.G[s], sysm.Js[s] @ Pdr[k][s], -sysm.omegas[k], dt) for k in range(nK)]
        Fst[s] = np.hstack([f.real.T for f in F] + [f.imag.T for f in F])
        Fstb[s] = np.hstack([f.real.T for f in Fb] + [f.imag.T for f in Fb])
    t = dt * np.arange(nt)
    return dict(n=n, eps=EPS, targets=targets, dt=dt, duration=duration, nt=nt, t=t, lam=lam, sys=sysm, c0=c0, dirs=dirs,
                phi=phi, E=E, Fst=Fst, Eb=Eb, Fstb=Fstb, wmax=float(wmax), wc=math.sqrt(lam) + t2.TURN16 * (dt / t2.H16) ** 2,
                P=mb.omega_complement(dict(r=dict(V0=sysm.V0), W=sysm.J)), groups=groups, sdim=sdim)


def backward(C):
    """The context tier1.trajectories runs backward: the backward maps, at the times 0, -dt, -2 dt, ..."""
    return dict(C, E=C['Eb'], Fst=C['Fstb'], t=-C['t'])


_CTX = {}


def ctx32():
    if 'C' not in _CTX:
        _CTX['C'] = context(N, record32()[0], STREAM)
    return _CTX['C']


# ---- the read --------------------------------------------------------------------------------------------------------

def cut(trajs):
    """The first nine tenths of the observations in the order taken, as readcore.floor cuts them."""
    return [t[:, :max(3, int(rc.FLOOR_SHARE * t.shape[1]))] for t in trajs]


def fit_record(trajs, dt, targets):
    fit = rc.Fit(trajs, dt)
    try:
        rc.admit(fit, targets)
        adm = dict(ok=True, why=None)
    except rc.Admission as e:
        adm = dict(ok=False, why=str(e))
    idx = fit.admitted()
    lams = fit.lam[idx]
    return dict(rank=int(fit.rank), admission=adm, slow=[[float(z.real), float(z.imag)] for z in lams],
                fractions=[float(fit.fraction[j]) for j in idx], mirror=rc.measures(lams, targets[0])['mirror'])


def fits(trajs_full, trajs_refit, dt, targets):
    return dict(full=fit_record(trajs_full, dt, targets), refit=fit_record(trajs_refit, dt, targets))


def frame(C, X, direction):
    """The pair at the observations' own times, then the read's frame stage given those times, and the projection."""
    t, dtf = (C['t'], C['dt']) if direction == 'fwd' else (-C['t'], -C['dt'])
    scale = mb.DELTA * math.sqrt(1 + C['lam'])
    runs = t1.lab_runs(X, t, C['c0'], C['wc'], scale)
    del X[:]
    trajs, rot = mb.to_frame(runs, scale, C['c0'], C['lam'], dtf, C['P'])
    return trajs, float(max(abs(w - C['wc']) for w in rot))


def read(C, spec):
    """One trajectory set: spec kind 'exact' or 'drift', eta, seed, direction 'fwd' or 'bwd', and rev, whether the
    reversed-order fit of the forward observations is made too."""
    t0 = time.time()
    if spec['direction'] == 'fwd':
        X = t1.trajectories(C, dict(kind=spec['kind'], eta=spec['eta'], seed=spec['seed']))
    else:
        X = t1.trajectories(backward(C), dict(kind=spec['kind'], eta=-spec['eta'], seed=spec['seed']))
    trajs, roterr = frame(C, X, spec['direction'])
    out = dict(spec=spec, rotation_error=roterr, reads={spec['direction']: fits(trajs, cut(trajs), C['dt'], C['targets'])})
    if spec.get('rev'):
        out['reads']['rev'] = fits([t[:, ::-1] for t in trajs], [t[:, ::-1] for t in cut(trajs)], C['dt'], C['targets'])
    out['seconds'] = round(time.time() - t0, 1)
    return out


def job(spec):
    return read(ctx32(), spec)


# ---- the backward check ----------------------------------------------------------------------------------------------

def drift_blocks(Fst, K):
    """drift_terms' matrices: Fst = [F_1.real^T ... F_K.real^T F_1.imag^T ... F_K.imag^T], as (2K, m, m)."""
    m = Fst.shape[0]
    return Fst.reshape(m, 2 * K, m).transpose(1, 0, 2)


def coef(C, times, j, eta):
    om = C['sys'].omegas
    th = om * times[j] + C['phi']
    return np.concatenate([np.cos(th), -np.sin(th)]) * (eta / math.sqrt(len(om)))


def map_check(C, etas):
    """Per sector, in the Frobenius norm relative to the inverse's: the floor |Eb - E^-1| / |E^-1|, and at each eta the
    largest over the backward intervals, from t_j = -j dt to -(j+1) dt, of |M_b(t_j) - M_f(-(j+1) dt)^-1| / |M_f^-1|.
    The maps are the transposes run_sectors applies, E^T + drift_terms on the identity, from drift_blocks."""
    K = len(C['sys'].omegas)
    tb, tf = -C['t'], -C['t'] - C['dt']
    out = {}
    for s, _ in t1.SECTORS:
        ET, EbT = C['E'][s].T, C['Eb'][s].T
        Ei = np.linalg.inv(ET)
        row = dict(floor=float(np.linalg.norm(EbT - Ei) / np.linalg.norm(Ei)))
        Af, Ab = drift_blocks(C['Fst'][s], K), drift_blocks(C['Fstb'][s], K)
        for eta in etas:
            worst = 0.0
            for j in range(C['nt'] - 1):
                Mf = ET + np.tensordot(coef(C, tf, j, eta), Af, axes=1)
                Mb = EbT + np.tensordot(coef(C, tb, j, -eta), Ab, axes=1)
                Mi = np.linalg.inv(Mf)
                worst = max(worst, float(np.linalg.norm(Mb - Mi) / np.linalg.norm(Mi)))
            row['%.6g' % eta] = worst
        out[s] = row
    return out


def check_verdict(chk, hi, lo):
    rows = {}
    for s, row in chk.items():
        fall = row['%.6g' % hi] / row['%.6g' % lo] if row['%.6g' % lo] > 0 else float('inf')
        above = row['%.6g' % lo] / row['floor'] if row['floor'] > 0 else float('inf')
        rows[s] = dict(fall=fall, above_floor=above, ok=bool(FALL[0] <= fall <= FALL[1] and above >= ABOVE))
    return dict(sectors=rows, ok=all(r['ok'] for r in rows.values()))


# ---- the predictions and the reading ---------------------------------------------------------------------------------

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
        return dict(range_bg=float(np.ptp(x.real) / b), centre=float(np.abs(x.real).mean()), im_bg=float(np.abs(x.imag).max() / b),
                    fractions=[float(v) for v in fr_[m]])
    return dict(six=bool(six), grow=half(g), decay=half(d))


def against(a, o):
    """Half a spread against half o: a's range at least LINE times o's, and not zero."""
    return a['range_bg'] > 0 and a['range_bg'] >= LINE * o['range_bg']


def analyse(results, chk_ok, b):
    """DESIGN_v4 § 3, 'What decides', applied as written."""
    R = {}
    for r in results:
        s = r['spec']
        for which, fr in r['reads'].items():
            R[(s['kind'], s['eta'], s['seed'], which)] = {f: halves(fr[f], b, which) for f in ('full', 'refit')}

    def counts(key):
        h = R.get(key)
        return h is not None and h['full']['six'] and h['refit']['six']

    def both(key, test):
        return all(test(R[key][f]) for f in ('full', 'refit'))
    decay_sp = lambda h: against(h['decay'], h['grow'])         # noqa: E731
    grow_sp = lambda h: against(h['grow'], h['decay'])          # noqa: E731
    within = lambda h: h['grow']['range_bg'] <= TOL and h['decay']['range_bg'] <= TOL   # noqa: E731

    def grade(per_size):
        """per_size: {eta: {seed: bool}} over the seeds that count. Tested at a size with at least two seeds; holds when
        it holds at every such seed and every tested size, fails when it fails at every one."""
        tested = {e: v for e, v in per_size.items() if len(v) >= 2}
        if not tested:
            return 'untested'
        vals = [x for v in tested.values() for x in v.values()]
        return 'holds' if all(vals) else 'fails' if not any(vals) else 'mixed'
    out = dict(cells={})
    # P1: the exact flow, forward, backward and in reverse order
    p1 = {w: {sd: both(('exact', 0.0, sd, w), within) for sd in SEEDS if counts(('exact', 0.0, sd, w))} for w in ('fwd', 'bwd', 'rev')}
    out['cells']['P1'] = p1
    if not all(len(v) >= 2 for v in p1.values()):
        out['P1'] = 'untested'
    else:
        seedwise = {}
        for v in p1.values():
            for sd, ok in v.items():
                seedwise[sd] = seedwise.get(sd, True) and ok
        out['P1'] = 'holds' if all(seedwise.values()) else 'fails' if not any(seedwise.values()) else 'mixed'
    # P2 forward; P3 backward, the seed counting forward too; P4 reversed at eta0, likewise; P5 the median at eta0
    p2 = {e: {sd: both(('drift', e, sd, 'fwd'), decay_sp) for sd in SEEDS if counts(('drift', e, sd, 'fwd'))} for e in ETAS}
    p3 = {e: {sd: both(('drift', e, sd, 'bwd'), grow_sp) for sd in SEEDS
              if counts(('drift', e, sd, 'bwd')) and counts(('drift', e, sd, 'fwd'))} for e in ETAS}
    p4 = {ETA0: {sd: both(('drift', ETA0, sd, 'rev'), decay_sp) for sd in SEEDS
                 if counts(('drift', ETA0, sd, 'rev')) and counts(('drift', ETA0, sd, 'fwd'))}}
    out['cells'].update(P2=p2, P3=p3, P4=p4)
    out['P2'], out['P4'] = grade(p2), grade(p4)
    out['P3'] = grade(p3) if chk_ok else 'not read'
    p5seeds = [sd for sd in SEEDS if counts(('drift', ETA0, sd, 'fwd'))]
    if len(p5seeds) >= 2:
        med = float(np.median([R[('drift', ETA0, sd, 'fwd')]['refit']['decay']['range_bg'] for sd in p5seeds]))
        out['P5_median_bg'] = med
        out['P5'] = 'holds' if P5_RECORD / P5_FACTOR <= med <= P5_RECORD * P5_FACTOR else 'fails'
    else:
        out['P5'] = 'untested'
    out['eta0_untested'] = [p for p, cells in (('P2', p2), ('P3', p3), ('P4', p4)) if len(cells.get(ETA0, {})) < 2] + \
        (['P5'] if out['P5'] == 'untested' else []) + (['P3 (not read)'] if not chk_ok else [])
    # the other readings: at eta0, on the seeds that count in P3 and in P4 there, at least two
    common = sorted(set(p3[ETA0]) & set(p4[ETA0])) if chk_ok else []
    out['readings_seeds'] = common
    second = third = False
    if len(common) >= 2:
        second = all(both(('drift', ETA0, sd, 'bwd'), grow_sp) and both(('drift', ETA0, sd, 'rev'), grow_sp) for sd in common)
        third = all(both(('drift', ETA0, sd, 'bwd'), decay_sp) and both(('drift', ETA0, sd, 'rev'), decay_sp) for sd in common)
    out['second_shown'], out['third_shown'] = second, third
    P = [out['P%d' % i] for i in range(1, 6)]
    if out['P1'] != 'holds':
        out['outcome'] = ("P1 fails: the exact flow's reads exceed 1e-2 b_g at N = 32; the drift's cases do not test H"
                          if out['P1'] == 'fails' else 'anything else: P1 %s' % out['P1'])
    elif all(x == 'holds' for x in P):
        out['outcome'] = 'H is supported'
    elif all(x == 'holds' for x in P[:4]) and P[4] == 'fails':
        out['outcome'] = 'the mechanism without the size'
    elif out['P2'] == 'holds' and second:
        out['outcome'] = "the second reading, the fit's direction"
    elif out['P2'] == 'holds' and third:
        out['outcome'] = 'the third reading, the modes themselves'
    elif out['P2'] == 'fails':
        out['outcome'] = "H is not supported: the drift does not make the pattern at the chain's sizes"
    else:
        out['outcome'] = 'anything else'
    if out['eta0_untested']:
        out['H'] = 'inconclusive: eta0 untested for ' + ', '.join(out['eta0_untested'])
    return out, R


# ---- development checks ----------------------------------------------------------------------------------------------

def dev(log):
    """At N = 16 on tier1's own stream, its reads reproduced; the backward machinery's signs; drift_blocks against
    drift_terms; the backward check at N = 16; and the N = 32 context's construction. Writes nothing."""
    res_path = os.path.join(SYN, 'out', 'run_20261204T165246Z', 'tier1_results.json')
    assert sha(res_path) == PINS['synthetic_run2_tier1_results.json']
    with open(res_path, encoding='utf-8') as f:
        T1 = json.load(f)
    dt16 = float(T1['contexts']['2.0']['dt'])
    C = context(16, dt16, [SEED, CODE])
    b = C['targets'][0]['b']
    log(f"N = 16 on tier1's stream: dim {C['sys'].dim} (tier1 {T1['contexts']['2.0']['dim']}), nt {C['nt']} "
        f"(tier1 {T1['contexts']['2.0']['nt']}), wc {C['wc']!r} (tier1 {T1['contexts']['2.0']['wc']!r})")
    alone = {r['spec']['label']: r for r in T1['alone']}
    for label, spec in (('eps2/exact/seed1', dict(kind='exact', eta=0.0, seed=1)), ('eps2/drift/eta1e-05/seed1', dict(kind='drift', eta=1e-5, seed=1)),
                        ('eps2/drift/eta1e-04/seed2', dict(kind='drift', eta=1e-4, seed=2))):
        r = read(C, dict(spec, direction='fwd', rev=False))['reads']['fwd']['full']
        mine = sorted((complex(*z) for z in r['slow']), key=CKEY)
        theirs = sorted((complex(*z) for z in alone[label]['slow']), key=CKEY)
        d = max((abs(x - y) for x, y in zip(mine, theirs)), default=0.0) / b if len(mine) == len(theirs) else float('inf')
        log(f"  {label}: rank {r['rank']} (tier1 {alone[label]['rank']}), {len(mine)} slow (tier1 {len(theirs)}), "
            f"largest difference {d:.1e} b_g")
    rf = read(C, dict(kind='exact', eta=0.0, seed=1, direction='fwd', rev=True))
    rb = read(C, dict(kind='exact', eta=0.0, seed=1, direction='bwd', rev=False))
    fwd = sorted((complex(*z) for z in rf['reads']['fwd']['full']['slow']), key=CKEY)
    for which, rr in (('backward read', rb['reads']['bwd']), ('reversed-order fit', rf['reads']['rev'])):
        neg = sorted((-complex(*z) for z in rr['full']['slow']), key=CKEY)
        d = max(abs(x - y) for x, y in zip(fwd, neg)) / b if len(neg) == len(fwd) else float('inf')
        log(f"  the exact flow's {which}, seed 1: {len(neg)} slow, rank {rr['full']['rank']}; against the forward read's, "
            f"sign changed, largest difference {d:.1e} b_g; rotation error {rb['rotation_error'] if which == 'backward read' else rf['rotation_error']:.1e}")
    for which, h in (('forward', halves(rf['reads']['fwd']['full'], b, 'fwd')), ('backward', halves(rb['reads']['bwd']['full'], b, 'bwd')),
                     ('reversed', halves(rf['reads']['rev']['full'], b, 'rev'))):
        log(f"  {which}: growing half centre {h['grow']['centre']:.7f}, range {h['grow']['range_bg']:.2e} b_g; "
            f"decaying half centre {h['decay']['centre']:.7f}, range {h['decay']['range_bg']:.2e} b_g")
    K = len(C['sys'].omegas)
    worst = 0.0
    Y = {s: np.eye(2 * C['sys'].n[s]) for s, _ in t1.SECTORS}
    for Cx, times, eta in ((C, C['t'], 1e-4), (backward(C), -C['t'], -1e-4)):
        for j in (0, 1, 777, C['nt'] - 2):
            d = t1.drift_terms(Cx, Y, j, eta)
            for s, _ in t1.SECTORS:
                mine = np.tensordot(coef(Cx, times, j, eta), drift_blocks(Cx['Fst'][s], K), axes=1)
                worst = max(worst, float(np.abs(mine - d[s]).max() / np.abs(d[s]).max()))
    log(f'  drift_blocks against tier1.drift_terms, forward and backward, four intervals: largest relative difference {worst:.1e}')
    e0 = 2 * t1.FAST_TARGET * EPS / C['lam']
    chk = map_check(C, (10 * e0, 5 * e0))
    log(f"  the backward check at N = 16 (eta0 {e0:.4g}): {chk}; {check_verdict(chk, 10 * e0, 5 * e0)}")
    t0 = time.time()
    C32 = ctx32()
    s32 = C32['sys']
    fx = record32()[1]
    sizes = sorted({g['size'] for g in C32['groups']})
    log(f"N = 32: dt {C32['dt']!r}, duration {C32['duration']!r}, nt {C32['nt']} (the record's steps {fx['steps']}), lambda {C32['lam']}, "
        f"group sizes {sizes}, sectors {s32.n}, dim {s32.dim}, drift frequencies {len(s32.omegas)}, wmax dt {C32['wmax'] * C32['dt']:.3f}, "
        f"b_g {C32['targets'][0]['b']:.6g}, gamma {C32['targets'][0]['c'].real:.7f}; built in {time.time() - t0:.0f} s")
    assert C32['nt'] - 1 == fx['steps'][0] and fx['every'] == [1] and abs(C32['lam'] - 50.0) < 1e-9
    return True


# ---- main ------------------------------------------------------------------------------------------------------------

def jsonable(x):
    if isinstance(x, dict):
        return {(k if isinstance(k, str) else '%.6g' % k if isinstance(k, float) else str(k)): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (np.floating, np.integer, np.bool_)):
        return x.item()
    if isinstance(x, complex):
        return [x.real, x.imag]
    return x


def summary(r, b):
    s = r['spec']
    parts = []
    for which, fr in r['reads'].items():
        h = {f: halves(fr[f], b, which) for f in ('full', 'refit')}

        def rg(f, k):
            return '%.3g' % h[f][k]['range_bg'] if h[f][k] else '-'
        parts.append(f"{which}: six {h['full']['six']}/{h['refit']['six']}, ranks {fr['full']['rank']}/{fr['refit']['rank']}, "
                     f"growing {rg('full', 'grow')}/{rg('refit', 'grow')}, decaying {rg('full', 'decay')}/{rg('refit', 'decay')} b_g, "
                     f"admitted {fr['full']['admission']['ok']}/{fr['refit']['admission']['ok']}")
    return f"{s['kind']} eta {s['eta']:.3g} seed {s['seed']} {s['direction']}: " + '; '.join(parts) + f" [{r['seconds']} s]"


def main(argv):
    now = time.gmtime()
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', now)
    console = None
    if '--dev' not in argv:
        outdir = os.path.join(HERE, 'out', 'run_' + time.strftime('%Y%m%dT%H%M%SZ', now))
        os.makedirs(outdir, exist_ok=False)
        console = open(os.path.join(outdir, 'run.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        if console is not None:
            console.write(msg + '\n')
            console.flush()
    pv = provenance()
    log(f"Paper 3 R4 halves, start {stamp}, {'dev' if console is None else 'run'}; script sha256 {sha(os.path.abspath(__file__))}; "
        f"design sha256 {sha(os.path.join(HERE, 'DESIGN_v4.md'))}")
    log(f"MIT checkout {pv['head']} (pin {pv['pinned']}), clean {pv['clean']}, at pins {pv['at_pins']}, blobs {pv['blobs']}")
    assert pv['ok'], 'the checkout is not the pinned, clean code'
    if console is None:
        return dev(log)
    C = ctx32()
    b = C['targets'][0]['b']
    assert abs(C['lam'] - 50.0) < 1e-9 and C['nt'] - 1 == record32()[1]['steps'][0]
    log(f"N = 32: dt {C['dt']!r}, nt {C['nt']}, dim {C['sys'].dim}, sectors {C['sys'].n}, drift frequencies {len(C['sys'].omegas)}, "
        f"b_g {b:.6g}, eta0 {ETA0:.6g}, sizes {[float('%.6g' % e) for e in ETAS]}")
    t0 = time.time()
    chk = map_check(C, (10 * ETA0, 5 * ETA0))
    cv = check_verdict(chk, 10 * ETA0, 5 * ETA0)
    log(f"the backward check ({time.time() - t0:.0f} s): {chk}")
    log(f"  {cv}: the drift's backward reads are {'read' if cv['ok'] else 'NOT read, in P3 or in the readings'}")
    specs = [dict(kind='exact', eta=0.0, seed=sd, direction=d, rev=(d == 'fwd')) for sd in SEEDS for d in ('fwd', 'bwd')]
    specs += [dict(kind='drift', eta=e, seed=sd, direction=d, rev=(d == 'fwd' and e == ETA0)) for e in ETAS for sd in SEEDS for d in ('fwd', 'bwd')]
    with mp.get_context('spawn').Pool(4) as pool:
        results = []
        for r in pool.imap_unordered(job, sorted(specs, key=lambda s: s['kind'] == 'exact'), chunksize=1):
            results.append(r)
            log(summary(r, b))
    results.sort(key=lambda r: (r['spec']['kind'], r['spec']['eta'], r['spec']['seed'], r['spec']['direction']))
    nreads = sum(len(r['reads']) for r in results)
    out, _ = analyse(results, cv['ok'], b)
    log(f'{nreads} reads')
    for k in ('P1', 'P2', 'P3', 'P4', 'P5'):
        log(f"{k}: {out[k]}; {out['cells'].get(k, '')}")
    log(f"P5 median {out.get('P5_median_bg')} b_g; readings' seeds {out['readings_seeds']}, second shown {out['second_shown']}, "
        f"third shown {out['third_shown']}")
    log(f"OUTCOME: {out['outcome']}" + (f"; H {out['H']}" if 'H' in out else ''))
    res = dict(start=stamp, provenance=pv, constants=dict(N=N, eps=EPS, stream=STREAM, seeds=SEEDS, size_ext=SIZE_EXT, eta0=ETA0,
                                                          etas=ETAS, line=LINE, tol=TOL, p5=[P5_RECORD, P5_FACTOR], fall=FALL, above=ABOVE),
               context=dict(dt=C['dt'], nt=C['nt'], duration=C['duration'], lam=C['lam'], dim=C['sys'].dim, sectors=C['sys'].n,
                            omegas=C['sys'].omegas.tolist(), wmax=C['wmax'], wc=C['wc'], b=b, gamma=C['targets'][0]['c'].real),
               check=dict(values=chk, verdict=cv), reads=results, analysis=out)
    with open(os.path.join(outdir, 'results.json'), 'x', encoding='utf-8') as f:
        json.dump(jsonable(res), f, indent=1)
    log(f"wrote results.json; end {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    console.close()
    return True


if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) else 1)
