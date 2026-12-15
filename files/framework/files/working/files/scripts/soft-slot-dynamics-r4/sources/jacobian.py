#!/usr/bin/env python3
"""M8.20.1: the splitting's one-step Jacobian at C3, eps = 2, N = 16, by the choices DEVLOG entry 17 logged before any
spectrum (2026-12-05T21:40:36Z). It takes no trajectory and no fit, and it continues C3 only as the read's step 1 does.

Entry 17, paragraph by paragraph, and where each choice is made here:
- The state and the steps. member_point: step 1 as the read runs it (member.member_state), C3 continued from M8.16.1's
  seed through its frozen points at N = 16 to eps = 2, held to the stored record within HOLD_REL; if it misses, nothing
  else runs and the field is reported. The start z0 = (c0, i omega c0), omega = sqrt(lam), as member.pair_runs starts
  its runs. LADDER: one step of each size h0/f from M8.20's h0 at this point, held (stored_values, its fixed.json).
  timearm.strang with the FFT cubic, guarded at M8.20's C-bar.
- The rotation's convention. before_step: w = arg<c0, c1>/h, c1 the position one step from z0, measured once and held
  for every column, never differentiated. Reported beside it, not read: the frame at the continuum's omega (the stored
  record's frame and member.to_frame's other mode), and at h0 the rotation M8.20's read measured (the mean of its
  three, reports.json).
- The coordinates. to_x, from_x and frame_map: M = R(-wh) T_w DPhi_h(z0) T_w^-1 on x = (Re zeta, Im zeta, Re zeta',
  Im zeta'), zeta = e^{-iwt} dc and zeta' = e^{-iwt}(dv - iw dc), as member.to_frame carries a perturbation.
- The kernel's treatment. make_point: P = member.omega_complement's projection from the record at the point; Q, P's
  leading 200 - dim V0 left singular vectors; M_P = Q^T P M Q. before_step writes the couplings ||P M (I - P)||_2 and
  ||(I - P) M P||_2; read_spectrum saves the full M's eigenvalues and reports those inside the slow circle, not read.
- The differentiation. dcubic: column j = DF(c_m)[sigma e_j]/sigma, by DF(c)[d] = (F(c + d) - F(c - d))/2 - F(d), exact
  for the homogeneous cubic F, sigma = ||c_m||, c_m the base step's kick state. tangent_map: timearm.strang unchanged on
  each of the 200 real unit directions, its kick given DF(c_m) in place of the cubic, with no guard (cbar=None).
  check_map: central differences of the unchanged, guarded one-step map at tau = u^(1/3) max(1, ||z0||_inf), within
  CHECK_REL of the tangent map's largest entry, both finite, or that step's spectrum is not computed.
- The identification. identify: every eigenvalue of M_P admitted, read as nu = log(mu)/h (readcore.Fit's), inside the
  slow circle (readcore.SLOW_RADIUS), which admits nothing that is not finite; the count readcore.PER_GROUP of the
  class times the size; and of readcore.pairs the signs alone, three on each side of the imaginary axis. read_spectrum
  reports, not a gate, the largest principal angle (linear.principal_angle) on each side between the lifted
  eigenvectors Q X and the recomputed record's at the triple's indices, the read's targets' (driver.targets_of) on the
  right and their partner group on the left.
- The Jacobian's own rounding. projector: convergence.projector's tests at its limits with M_P in A's place, Y^H the
  matching rows of the eigenvector matrix's inverse, the span test on X and Y, and each left vector's residual at its own
  eigenvalue, ||M_P^H y - conj(mu) y||/||y||, over ||M_P||_2, passed only on finite values. estimate: U(h) = p
  max(||dM_P||_2, u ||P||_2 ||M||_2, r) g/h, p the largest of the stored pnorm and the projector norms of the two halves
  and of each of the six, r the largest of the six's right and left residuals, g the larger of e^{gamma h} and
  1/min |mu|; usable only if every quantity in it is finite, checked before any maximum is taken, and U is finite and
  positive. before_step writes U before the spectrum, at the stored pnorm, without r and at g = e^{gamma h}. detected:
  U <= FACTOR split, the instrument's rule, a split of at least 10 U.
- What is read. read_spectrum: the split, the largest |Im nu| of the six, in b_g; synthetic/tier1.py's triple() measures;
  the projector norms and residuals; at the read's frame, and the same at the others, reported. resolved: completed
  under the guard, the check passed, the triple identified, its estimate usable. A linear-algebra routine that fails
  (np.linalg.LinAlgError) is named where it failed, and the ladder goes on: in a 2-norm before the spectrum, M_P's
  eigenvalues, the inverse of its eigenvector matrix, ||M_P||_2 or a projector, that frame has no spectrum, no
  identified triple or no usable estimate, and at the read's frame the step is not resolved; in the full M's
  eigenvalues or a principal angle, reported only, that value is unavailable and nothing else changes. No other
  exception is caught. reading: the question's table in its first row only if all six steps are resolved and no split
  is detected, in its second if one is at any resolved step, those steps named, and otherwise neither, an incomplete
  ladder reported as incomplete; both readings where U before and after the spectrum would read different rows. The
  split against M8.20's (point.json) and the two class lines, a tenth of b_g and b_g, is reported, not read.
- What runs. main: step 1; then at each step size the base step and w, the cubic's derivatives, the tangent map, its
  check, the norms in U and the couplings, all written out (before.json, before.npz, with the record's vectors at the
  triple's indices, which the angles compare) and hashed before any eigenvalue is computed; then the spectra
  (spectra.json) and the reading (result.json); this file's SHA-256, synthetic/tier1.py's and every output's.

Usage:
  python3 -I -B -u jacobian.py --run        at C3; refused unless this file's SHA-256 stands in M8.20.1's DEVLOG.md
  python3 -I -B -u jacobian.py --rehearse   the same path on toy_point, a stand-in that continues no member and reads
                                            only the stored values; it writes a temporary folder
A run writes out/run_<its UTC start>/ beside this file, each output created once."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import ast  # noqa: E402
import hashlib  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
from types import SimpleNamespace  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)                                   # M8.20.1's folder
M820 = os.path.normpath(os.path.join(TASK, '..', 'm8-20'))     # M8.20's, read only
DEVLOG = os.path.join(TASK, 'DEVLOG.md')
TIER1 = os.path.join(TASK, 'synthetic', 'tier1.py')
OUT = os.path.join(HERE, 'out')
if M820 not in sys.path:
    sys.path.insert(0, M820)
import member as mb  # noqa: E402  (the read's member path; it puts the prototype and the pinned instrument on the path)
import readcore as rc  # noqa: E402
import loader as ld  # noqa: E402
import timearm as ta  # noqa: E402
from instrument import convergence as cv, functional as fn, linear as ln  # noqa: E402

STEM, N, EPS = 'C3', 16, 2.0
READ = 'C3_eps2_N16'               # M8.20's record of its read at the point
LADDER = (1, 2, 4, 8, 16, 32)      # one step of each size h0/f
CHECK_REL = 1e-6                   # the tangent map's check, against its largest entry
V0_DIM = 8                         # the zero cluster's invariant subspace at the point: four chains of length two
COORDS = 200                       # the stepper's real coordinates at the point, 4 m with m = 50


# ---- what the records give ------------------------------------------------------------------------------------------
def stored_values():
    """Every value taken from a record, none computed: M8.20's h0 and C-bar at the point (fixed.json), the rotations its
    read measured at h0 (reports.json, at h0/1) and the |Im| its admission refused (point.json, to the three figures its
    reason states); and the stored triple,
    the one slow group of M8.16.1's pinned record at the point (loader's pin), its centre, class, size and projector
    norm, with b_g = readcore.tolerance of its leading order, as driver.targets_of forms it."""
    base = os.path.join(M820, 'record', 'reads', READ)
    with open(os.path.join(base, 'fixed.json'), encoding='utf-8') as f:
        fx = json.load(f)
    with open(os.path.join(base, 'reports.json'), encoding='utf-8') as f:
        rp = json.load(f)
    with open(os.path.join(base, 'point.json'), encoding='utf-8') as f:
        refused = re.search(r'an eigenvalue ([0-9.]+e[-+][0-9]+) off the real axis', f.read())
    if refused is None:
        raise ld.Refused("point.json: no eigenvalue refused off the real axis")
    stored = ld.load(STEM, N, EPS)
    ld.check(stored, STEM, N, EPS)
    rel = f'run/out/{STEM}.json'
    with open(os.path.join(ld.M8161, rel), 'rb') as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != ld.PINS.get(rel):
        raise ld.Refused(f'{rel} differs from its pin')
    cut = json.loads(raw)['cutoffs'][str(N)]['points']
    key = [k for k in cut if abs(float(k) - EPS) < 1e-9]
    summ = cut[key[0]]['summary']['groups']
    slow = [(i, g) for i, g in enumerate(summ) if abs(complex(*g['c'])) < rc.SLOW_RADIUS]
    ref = ld.reference(stored)['groups']
    if len(slow) != 1 or len(ref) != 1 or slow[0][1]['cls'] != 'real' or slow[0][1]['size'] != 3:
        raise ld.Refused('the point: one slow group, a real triple, expected')
    i, g = slow[0]
    centre = complex(*g['c'])
    if centre != complex(*ref[0]['stored']):
        raise ld.Refused("the summary's slow group is not the reference's")
    rot = [float(x) for x in rp['rotation']['1']]
    return dict(h0=float(fx['h0']), cbar=float(fx['cbar']), rot820=rot, w820=sum(rot) / len(rot),
                im820=float(refused.group(1)), index=i, cls=g['cls'], size=int(g['size']), centre=centre,
                gamma=centre.real, pnorm=float(g['pnorm']), cond=float(g['cond']),
                b=rc.tolerance(complex(*ref[0]['lead'])), lam_stored=float(stored.lam))


def partner(r, idx):
    """The partner of the record's group at idx, by convergence.summarize's selection without its acceptance within tau:
    of the groups of its class and size, the one whose centre is nearest -conj of its centre. Its indices and that
    distance, reported in the acceptance's place; the angle it serves is reported, not read."""
    g = next(g for g in r['groups'] if sorted(int(j) for j in g['idx']) == sorted(int(j) for j in idx))
    c = g['centre']
    cand = [h for h in r['groups'] if h['cls'] == g['cls'] and len(h['idx']) == len(g['idx'])]
    p = min(cand, key=lambda h: abs(h['centre'] + np.conj(c)))
    return [int(j) for j in p['idx']], float(abs(p['centre'] + np.conj(c)))


def make_point(e, F, c0, lam, rec, plus, minus, sv, frames_at_h0=True):
    """What the computation reads at the point: the levels e and the cubic F, the state c0 at lam, the read's projection
    P (member.omega_complement) and Q, the record's eigenvectors and the triple's indices on each side, the stored
    values."""
    P = mb.omega_complement(rec)
    n, k = P.shape[0], P.shape[0] - rec['r']['V0'].shape[1]
    Ul, s, _ = np.linalg.svd(P)
    return SimpleNamespace(e=np.asarray(e, float), F=F, c0=np.asarray(c0, complex), lam=float(lam), w0=math.sqrt(lam),
                           P=P, Q=Ul[:, :k], qgap=[float(s[k - 1]), float(s[k])], rec=rec, Vrec=rec['r']['V'],
                           plus=list(plus), minus=list(minus), sv=sv, n=n, m=n // 4, m820=frames_at_h0)


def member_point(sv):
    """Step 1 as the read runs it, then the point: (point, None), or (None, the failed field and why). Imported here, for
    the run alone: driver, for targets_of, the read's own targets."""
    import driver as dv
    st = mb.member_state(STEM, N, EPS)
    if not st['ok']:
        return None, dict(field=st['field'], why=st['why'], seed=st.get('seed'), solved=st.get('solved'))
    S, c0, lam, rec = st['S'], st['c'], st['lam'], st['rec']
    tg = dv.targets_of(ld.reference(st['stored']), rec['r'])
    if len(tg) != 1 or tg[0]['cls'] != sv['cls'] or tg[0]['size'] != sv['size'] or tg[0]['b'] != sv['b']:
        return None, dict(field='targets', why=f'the read\'s targets {tg!r} are not the stored triple')
    if rec['r']['V0'].shape[1] != V0_DIM or 4 * S.B.m != COORDS:
        return None, dict(field='dimensions', why=f"V0 of dimension {rec['r']['V0'].shape[1]}, m = {S.B.m}")
    minus, dist = partner(rec['r'], tg[0]['idx'])
    pt = make_point(S.e, S.X.cubic, c0, lam, rec, tg[0]['idx'], minus, sv)
    pt.step1 = dict(seed=st['seed'], solved=st['solved'], partner_distance=dist)
    return pt, None


def toy_point(sv, a=1.0, kappa=1.0, fast=(3, 3)):
    """A stand-in for the rehearsal and the tests, with no member in it. A carrier mode s and three spectator modes k at
    the level 3 (n = 1), and modes at the levels n(n+2), n in `fast`, which the cubic leaves alone; the cubic
    F = dV/d(conj c) of the quartic V = kappa/2 |c_s|^4 + alpha |c_s|^2 sum |c_k|^2 + beta/2 (conj(c_s)^2 sum c_k^2 + c.c.),
    homogeneous of degree three, equivariant under the phase, its derivative symmetric; and the standing wave c0 = a on
    the carrier, at lam = 3 + kappa a^2. With alpha = kappa each spectator is resonant, and beta a^2 =
    gamma (gamma^2 + 4 lam)^(1/2) puts each one's parametric pair at +/- gamma, the stored triple's: the quartic's
    rotations of the spectators carry the three into each other, so the triple is exact. The carrier's phase makes the
    kernel, one chain of length two; every other eigenvalue lies outside the slow circle. Its record is the
    instrument's, as member.linear_record builds one: linear.record of linear.first_order at (L, sqrt(lam)),
    L = diag(e - lam) + DF(c0) on (Re, Im), at linear.margin, the phase rotation its symmetry direction. The triple is
    the record's slow real group right of the axis nearest gamma, as driver.targets_of takes a target, and its partner.
    In the stored values, the triple's centre, gamma and projector norm (convergence.projector at the triple and its
    partner) become the toy's own; b_g, h0, C-bar and M8.20's values stay the stored ones."""
    gamma = sv['gamma']
    e = np.array([3.0, 3.0, 3.0, 3.0] + [float(n * (n + 2)) for n in fast])
    m = len(e)
    lam = 3.0 + kappa * a * a
    alpha, beta = kappa, gamma * math.sqrt(gamma ** 2 + 4 * lam) / (a * a)

    def F(c):
        s, k = c[0], c[1:4]
        out = np.zeros_like(c)
        out[0] = kappa * abs(s) ** 2 * s + alpha * np.sum(np.abs(k) ** 2) * s + beta * np.sum(k ** 2) * np.conj(s)
        out[1:4] = alpha * abs(s) ** 2 * k + beta * s ** 2 * np.conj(k)
        return out
    c0 = np.zeros(m, complex)
    c0[0] = a
    L = np.diag(np.concatenate([e - lam, e - lam])) + dcubic(F, c0, a)
    A, B, W = ln.first_order(L, math.sqrt(lam))
    sym = [np.concatenate([fn.to_real(1j * c0), np.zeros(2 * m)])]
    r = ln.record(A, B, W, L, ln.margin(np.linalg.norm(A, 2), float(np.vdot(c0, c0).real)), symmetry=sym)
    slow = [g for g in r['groups'] if g['cls'] == 'real' and g['centre'].real > 0 and abs(g['centre']) < rc.SLOW_RADIUS]
    if not slow or r['V0'].shape[1] == 0:
        raise RuntimeError('the toy: no slow real group, or no kernel, in its record')
    g = min(slow, key=lambda g: abs(g['centre'] - gamma))
    plus = [int(j) for j in g['idx']]
    minus, dist = partner(r, plus)
    own = cv.projector(A, W, r['lam'], r['V'], plus, minus)
    pt = make_point(e, F, c0, lam, dict(r=r, W=W), plus, minus,
                    dict(sv, centre=g['centre'], gamma=g['centre'].real, pnorm=own['pnorm']), frames_at_h0=False)
    pt.toy = dict(levels=e.tolist(), a=a, kappa=kappa, alpha=alpha, beta=beta, lam=lam, kernel=int(r['V0'].shape[1]),
                  triple=cpx(r['lam'][plus + minus]), partner_distance=dist, projector=own)
    return pt


# ---- the map and its derivative ---------------------------------------------------------------------------------------
def base_step(pt, h):
    """One registered step from z0 under the guard at C-bar: the position and velocity it reaches, and the kick's
    state c_m, the one position at which the step evaluates the cubic."""
    seen = []

    def F(c):
        seen.append(c.copy())
        return pt.F(c)
    c1, v1 = ta.strang(pt.c0.copy(), 1j * pt.w0 * pt.c0, h, 1, pt.e, F, cbar=pt.sv['cbar'])
    if len(seen) != 1:
        raise RuntimeError(f'the step evaluated the cubic {len(seen)} times')
    return c1, v1, seen[0]


def dcubic(F, c, sigma):
    """The cubic's derivative at c as a real 2m x 2m matrix on (Re, Im): column j is DF(c)[sigma e_j]/sigma, e_j the j-th
    real unit direction, with DF(c)[d] = (F(c + d) - F(c - d))/2 - F(d), exact for F homogeneous of degree three."""
    m = len(c)
    D = np.empty((2 * m, 2 * m))
    for j in range(2 * m):
        d = np.zeros(m, complex)
        d[j % m] = sigma if j < m else 1j * sigma
        D[:, j] = fn.to_real((F(c + d) - F(c - d)) / 2 - F(d)) / sigma
    return D


def tangent_map(e, D, h):
    """DPhi_h(z0) on the stepper's 4m real coordinates (Re c, Im c, Re v, Im v): timearm.strang, unchanged, one step from
    each real unit direction, its kick given the derivative D in place of the cubic, and no guard."""
    n = 4 * len(e)
    m2 = n // 2

    def kick(d):
        return fn.to_complex(D @ fn.to_real(d))
    J = np.empty((n, n))
    for j in range(n):
        x = np.zeros(n)
        x[j] = 1.0
        c, v = ta.strang(fn.to_complex(x[:m2]), fn.to_complex(x[m2:]), h, 1, e, kick, cbar=None)
        J[:, j] = np.concatenate([fn.to_real(c), fn.to_real(v)])
    return J


def check_map(pt, h, J):
    """The tangent map's check, of its assembly: central differences of the unchanged one-step map, guarded at C-bar,
    from z0 at tau = u^(1/3) max(1, ||z0||_inf), against J, within CHECK_REL of J's largest entry, both finite."""
    z0 = np.concatenate([fn.to_real(pt.c0), fn.to_real(1j * pt.w0 * pt.c0)])
    tau = cv.U ** (1 / 3) * max(1.0, float(np.abs(z0).max()))
    n, m2 = len(z0), len(z0) // 2
    CD = np.empty((n, n))
    for j in range(n):
        ends = []
        for s in (1.0, -1.0):
            z = z0.copy()
            z[j] += s * tau
            c, v = ta.strang(fn.to_complex(z[:m2]), fn.to_complex(z[m2:]), h, 1, pt.e, pt.F, cbar=pt.sv['cbar'])
            ends.append(np.concatenate([fn.to_real(c), fn.to_real(v)]))
        CD[:, j] = (ends[0] - ends[1]) / (2 * tau)
    err, top = float(np.abs(CD - J).max()), float(np.abs(J).max())
    finite = math.isfinite(err) and math.isfinite(top) and top > 0
    return CD, dict(tau=tau, err=err, top=top, rel=err / top if finite else math.nan, finite=finite,
                    passed=bool(finite and err <= CHECK_REL * top))


def to_x(dc, dv, w, t):
    """Perturbations (dc, dv) at time t, one per column, in the read's coordinates, as member.to_frame carries them."""
    ph = np.exp(-1j * w * t)
    zeta = ph * dc
    zdot = ph * (dv - 1j * w * dc)
    return np.vstack([zeta.real, zeta.imag, zdot.real, zdot.imag])


def from_x(x, w):
    """The read's coordinates at t = 0 back to (dc, dv), as member.directions takes them: dc = zeta, dv = zeta' + i w zeta."""
    m = x.shape[0] // 4
    zeta = x[:m] + 1j * x[m:2 * m]
    zdot = x[2 * m:3 * m] + 1j * x[3 * m:]
    return zeta, zdot + 1j * w * zeta


def frame_map(J, w, h):
    """M = R(-wh) T_w J T_w^-1: a column at t = 0 in the read's coordinates, taken to (dc, dv), stepped by J, and its image
    carried into the read's coordinates at t = h."""
    n = J.shape[0]
    m = n // 4
    dc, dv = from_x(np.eye(n), w)
    Tin = np.vstack([dc.real, dc.imag, dv.real, dv.imag])
    E = np.eye(n)
    Tout = to_x(E[:m] + 1j * E[m:2 * m], E[2 * m:3 * m] + 1j * E[3 * m:], w, h)
    return Tout @ J @ Tin


# ---- before any eigenvalue ------------------------------------------------------------------------------------------
def compress(Q, P, M):
    """M_P = Q^T P M Q, the compression the read's projection sees."""
    return Q.T @ P @ M @ Q


def couplings(P, M):
    """||P M (I - P)||_2, what M carries from V0 into P's range, and ||(I - P) M P||_2, what it carries from P's range into
    V0: the first vanishes where M keeps V0, both where it also keeps P's range."""
    In = np.eye(P.shape[0])
    return float(np.linalg.norm(P @ M @ (In - P), 2)), float(np.linalg.norm((In - P) @ M @ P, 2))


def before_step(pt, f):
    """One step size, everything before any eigenvalue: the guarded base step and w; the cubic's derivatives at sigma and
    sigma/2; the tangent maps; the check; and in each frame M, M_P, ||M||_2, ||P||_2, ||dM_P||_2, the couplings and U
    before the spectrum. Returns the record, the arrays written out (the base step's states, the derivatives and the
    tangent maps) and each frame's (M, M_P), which those arrays, w and h fix; a stop under the guard ends the step size
    there, and a 2-norm that fails (np.linalg.LinAlgError) leaves its frame without a spectrum, named."""
    h = pt.sv['h0'] / f
    rec = dict(f=f, h=h)
    try:
        c1, v1, cm = base_step(pt, h)
    except ta.Ceiling as e:
        rec['stopped'] = f'the base step: {e}'
        return rec, {}, {}
    w = float(np.angle(np.vdot(pt.c0, c1)) / h)
    sigma = float(np.linalg.norm(cm))
    D1, D2 = dcubic(pt.F, cm, sigma), dcubic(pt.F, cm, sigma / 2)
    J1, J2 = tangent_map(pt.e, D1, h), tangent_map(pt.e, D2, h)
    arrays = dict(c1=c1, v1=v1, cm=cm, D1=D1, D2=D2, J1=J1, J2=J2)
    rec.update(w=w, w_minus_omega=w - pt.w0, sigma=sigma)
    try:
        _, chk = check_map(pt, h, J1)
    except ta.Ceiling as e:
        rec['stopped'] = f'a check step: {e}'
        return rec, arrays, {}
    rec['check'] = chk
    frames = {'read': w, 'continuum': pt.w0}
    if f == 1 and pt.m820:
        frames['m820'] = pt.sv['w820']
    rec['frames'], mats = {}, {}
    for name, wf in frames.items():
        M = frame_map(J1, wf, h)
        MP, MP2 = compress(pt.Q, pt.P, M), compress(pt.Q, pt.P, frame_map(J2, wf, h))
        try:
            nP = float(np.linalg.norm(pt.P, 2))
            nM, dMP = float(np.linalg.norm(M, 2)), float(np.linalg.norm(MP - MP2, 2))
            cin, cout = couplings(pt.P, M)
        except np.linalg.LinAlgError as e:
            rec['frames'][name] = dict(w=wf, failed=f'a 2-norm before the spectrum: {e}')
            continue
        rec['frames'][name] = dict(w=wf, normM=nM, normP=nP, dMP=dMP, coupling_in=cin, coupling_out=cout,
                                   U_pre=pt.sv['pnorm'] * max(dMP, cv.U * nP * nM) * math.exp(pt.sv['gamma'] * h) / h)
        mats[name] = (M, MP)
    return rec, arrays, mats


# ---- the spectra ----------------------------------------------------------------------------------------------------
def identify(nu, sv):
    """The read's match with every eigenvalue admitted: those inside the slow circle, PER_GROUP of the class times the
    size of them, and of readcore.pairs the signs, the size on each side of the imaginary axis. The circle's test,
    |nu| < SLOW_RADIUS, admits nothing that is not finite, so the six are finite."""
    slow = np.flatnonzero(np.abs(nu) < rc.SLOW_RADIUS)
    want = rc.PER_GROUP[sv['cls']] * sv['size']
    re_ = nu[slow].real
    plus, minus = slow[re_ > 0], slow[re_ < 0]
    if len(slow) != want:
        why = f'{len(slow)} eigenvalues inside the slow circle, {want} wanted'
    elif len(plus) != sv['size'] or len(minus) != sv['size']:
        why = f"{len(plus)} right of the imaginary axis and {len(minus)} left, {sv['size']} on each side wanted"
    else:
        why = None
    return dict(identified=why is None, why=why, six=[int(j) for j in slow], plus=[int(j) for j in plus],
                minus=[int(j) for j in minus])


def projector(A, nA, mu, V, Vinv, idx):
    """convergence.projector's tests on the group idx of A, at its limits, with Y the conjugate transpose of the matching
    rows of V's inverse in place of the Hamiltonian pairing: the span test on X and Y; Y^H X's conditioning; the
    projector's norm, as the instrument forms it, ||R_X (Y^H X)^-1 R_Y^H||_2 = ||X (Y^H X)^-1 Y^H||_2; its normalization;
    each left vector's residual at its own eigenvalue, ||A^H y - conj(mu) y||/||y||, over nA = ||A||_2. With the right
    residuals ||A x - mu x||/||x|| and the left, each the largest over the group. The tests pass only where the vectors,
    the residuals, the conditioning, the norm and the normalization are finite; what is not is named, and so is a
    linear-algebra routine that fails (np.linalg.LinAlgError), with the test it served."""
    idx = list(idx)
    X, Y, lam = V[:, idx], Vinv[idx, :].conj().T, mu[idx]
    right = np.linalg.norm(A @ X - X * lam, axis=0) / np.linalg.norm(X, axis=0)
    left = np.linalg.norm(A.conj().T @ Y - Y * lam.conj(), axis=0) / np.linalg.norm(Y, axis=0)
    G = Y.conj().T @ X
    out = dict(idx=idx, right=float(right.max()), left=float(left.max()), left_rel=float(left.max() / nA),
               cond=math.inf, pnorm=math.inf, idem=math.nan, ok=False, why=None)
    test = "Y^H X's conditioning"
    try:
        out['cond'] = float(np.linalg.cond(G)) if np.all(np.isfinite(G)) else math.inf
        test = 'the span test'
        for name, Z in (('X', X), ('Y', Y)):
            if not np.all(np.isfinite(Z)):
                out['why'] = f'not finite: {name}'
                return out
            s = np.linalg.svd(Z, compute_uv=False)
            if s.min() < cv.SPAN_MIN * s.max():
                out['why'] = "the group's eigenvectors do not span it (a defective group)"
                return out
        if not math.isfinite(out['cond']) or out['cond'] > cv.COND_MAX:
            out['why'] = f"Y^H X singular to working precision (condition {out['cond']:.1e})"
            return out
        test = "the projector's norm"
        Ginv = np.linalg.inv(G)
        _, Rx = np.linalg.qr(X)
        _, Ry = np.linalg.qr(Y)
        out['pnorm'] = float(np.linalg.norm(Rx @ Ginv @ Ry.conj().T, 2))
        out['idem'] = float(np.linalg.norm(X @ (Ginv @ G) - X) / np.linalg.norm(X))
    except np.linalg.LinAlgError as e:
        out['why'] = f'{test}: a linear-algebra routine failed ({e})'
        return out
    bad = [k for k in ('right', 'left', 'left_rel', 'cond', 'pnorm', 'idem') if not math.isfinite(out[k])]
    if bad:
        out['why'] = 'not finite: ' + ', '.join(bad)
    elif out['left_rel'] > cv.LEFT_MAX:
        out['why'] = f"the left vectors are not verified (left residual {out['left_rel']:.1e} ||M_P||)"
    elif out['idem'] > cv.IDEM_MAX:
        out['why'] = f"the projector is not normalized (P X - X {out['idem']:.1e})"
    else:
        out['ok'] = True
    return out


def estimate(fr, projs, mu6, h, sv):
    """U(h) = p max(||dM_P||_2, u ||P||_2 ||M||_2, r) g/h from the frame's norms and the projectors. Usable only if every
    quantity it takes is finite, checked before any maximum is taken (Python's max passes over a NaN that is not its
    first argument), the six's |mu| above zero, and U finite and positive; otherwise what is not is named."""
    singles = [x for k, x in projs.items() if k.startswith('one')]
    parts = dict(dMP=[fr['dMP']], normP=[fr['normP']], normM=[fr['normM']],
                 pnorm=[x['pnorm'] for x in projs.values()],
                 residuals=[v for x in singles for v in (x['right'], x['left'])],
                 mu=[float(a) for a in np.abs(mu6)])
    bad = [k for k, v in parts.items() if not all(math.isfinite(x) for x in v)]
    if bad or min(parts['mu']) <= 0:
        return dict(p=None, r=None, g=None, U=None, usable=False,
                    why='not finite: ' + ', '.join(bad) if bad else 'an eigenvalue at zero')
    p = max([sv['pnorm']] + [x['pnorm'] for x in projs.values()])
    r = max(max(x['right'], x['left']) for x in singles)
    g = max(math.exp(sv['gamma'] * h), 1.0 / float(np.abs(mu6).min()))
    est = dict(p=p, r=r, g=g, U=p * max(fr['dMP'], cv.U * fr['normP'] * fr['normM'], r) * g / h)
    ok = math.isfinite(est['U']) and est['U'] > 0
    return dict(est, usable=ok, why=None if ok else f"U = {est['U']!r}, not finite and positive")


def detected(U, split):
    """A split resolved as the instrument's convergence rule resolves a distance: U <= FACTOR split."""
    return bool(U <= cv.FACTOR * split)


def cpx(z):
    return [[float(x.real), float(x.imag)] for x in np.atleast_1d(np.asarray(z, complex))]


def read_spectrum(pt, h, fr, M, MP, triple):
    """One frame at one step size, after every step size's before-data is written: the full M's eigenvalues, saved, and
    those inside the slow circle; M_P's, the identification, the split, triple()'s measures and the class lines; the
    projectors and their tests, U and the detections, read only where the estimate is usable; the principal angles. A
    linear-algebra routine that fails (np.linalg.LinAlgError) is named where it failed: in M_P's eigenvalues, and the
    triple is not identified; in the inverse of its eigenvector matrix or ||M_P||_2, and the estimate is not usable; in
    the full M's eigenvalues or a principal angle, reported only, and that value is unavailable, nothing else changing.
    No other exception is caught."""
    out = dict(unavailable=[])
    try:
        nuM = np.log(np.linalg.eigvals(M).astype(complex)) / h
        out.update(nu_M=cpx(nuM), slow_M=cpx(nuM[np.abs(nuM) < rc.SLOW_RADIUS]))
    except np.linalg.LinAlgError as e:
        out['unavailable'].append(f"the full M's eigenvalues: {e}")
    try:
        mu, V = np.linalg.eig(MP)
    except np.linalg.LinAlgError as e:
        out['identification'] = dict(identified=False, why=f"M_P's eigenvalues: {e}")
        return out
    nu = np.log(mu.astype(complex)) / h
    out.update(nu_MP=cpx(nu), slow_MP=cpx(nu[np.abs(nu) < rc.SLOW_RADIUS]))
    idn = identify(nu, pt.sv)
    out['identification'] = idn
    if not idn['identified']:
        return out
    six, plus, minus = idn['six'], idn['plus'], idn['minus']
    split = float(np.abs(nu[six].imag).max())
    b = pt.sv['b']
    out.update(six=cpx(nu[six]), split=split, split_bg=split / b, usable=False, why=None, detected=None,
               detected_pre=None, measures=triple(nu[six], dict(b=b, c=pt.sv['centre'])),
               class_lines=dict(tenth=split / (0.1 * b), b_g=split / b, m820=split / pt.sv['im820']))
    try:
        Vinv = np.linalg.inv(V)
    except np.linalg.LinAlgError as e:
        out['why'] = f'the eigenvector matrix is not invertible: {e}'
        return out
    try:
        nMP = float(np.linalg.norm(MP, 2))
    except np.linalg.LinAlgError as e:
        out['why'] = f'||M_P||_2: {e}'
        return out
    projs = {'half_plus': projector(MP, nMP, mu, V, Vinv, plus), 'half_minus': projector(MP, nMP, mu, V, Vinv, minus)}
    for j in six:
        projs[f'one_{j}'] = projector(MP, nMP, mu, V, Vinv, [j])
    usable = all(x['ok'] for x in projs.values())
    est = estimate(fr, projs, mu[six], h, pt.sv)
    why = None if usable else next(f'{k}: {x["why"]}' for k, x in projs.items() if not x['ok'])
    if usable and not est['usable']:
        usable, why = False, f"the estimate: {est['why']}"
    out.update(projectors=projs, estimate=est, usable=usable, why=why)
    if usable:
        out.update(detected=detected(est['U'], split), detected_pre=detected(fr['U_pre'], split))
    angles = {}
    for side, mine, theirs in (('plus', plus, pt.plus), ('minus', minus, pt.minus)):
        if theirs:
            try:
                angles[side] = ln.principal_angle(pt.Q @ V[:, mine], pt.Vrec[:, theirs])
            except np.linalg.LinAlgError as e:
                angles[side] = None
                out['unavailable'].append(f'the principal angle, {side}: {e}')
    out['angles'] = angles
    return out


def reading(steps, key):
    """The question's table from the read frame's steps, with U or U before the spectrum (key): its first row only if
    every step of the ladder is resolved and no split is detected; its second if a split is detected at any resolved
    step, those named; else neither."""
    resolved = [s['f'] for s in steps if s['resolved']]
    hit = [s['f'] for s in steps if s['resolved'] and s[key]]
    if hit:
        return dict(row=2, resolved=resolved, detected=hit)
    if len(resolved) == len(LADDER):
        return dict(row=1, resolved=resolved, detected=[])
    return dict(row=None, resolved=resolved, detected=[], incomplete=[f for f in LADDER if f not in resolved])


def step_summary(b, sp):
    """A step size's standing at the read's frame: resolved where it completed under the guard, its check passed, the
    read frame's norms before the spectrum were formed, the triple was identified and its estimate is usable."""
    s = dict(f=b['f'], resolved=False, U=None, U_pre=None, split=None, why=None, detected=False, detected_pre=False)
    if 'stopped' in b:
        s['why'] = b['stopped']
    elif not b['check']['passed']:
        s['why'] = (f"the check: {b['check']['rel']:.2e} of the largest entry" if b['check']['finite'] else
                    'the check: not finite')
    elif 'failed' in b['frames']['read']:
        s['why'] = b['frames']['read']['failed']
    elif not sp['read']['identification']['identified']:
        s['why'] = sp['read']['identification']['why']
    elif not sp['read']['usable']:
        s['why'] = sp['read']['why']
    else:
        r = sp['read']
        s.update(resolved=True, U=r['estimate']['U'], U_pre=b['frames']['read']['U_pre'], split=r['split'],
                 detected=r['detected'], detected_pre=r['detected_pre'])
    return s


# ---- the run --------------------------------------------------------------------------------------------------------
def tier1_triple():
    """synthetic/tier1.py's triple(), the measures entry 17 reads: the function's own source, taken from the file and run
    with the three names it reads (numpy, itertools and readcore), so that tier1's module code, its path and its
    imports, does not run here."""
    with open(TIER1, encoding='utf-8') as f:
        tree = ast.parse(f.read(), TIER1)
    node = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'triple']
    if len(node) != 1:
        raise RuntimeError(f'{TIER1}: {len(node)} functions named triple')
    ns = dict(np=np, itertools=itertools, rc=rc)
    exec(compile(ast.Module(body=node, type_ignores=[]), TIER1, 'exec'), ns)
    return ns['triple']


def sha_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def logged(me, devlog=DEVLOG):
    """Whether this file's SHA-256 stands in M8.20.1's DEVLOG, logged before it runs."""
    with open(devlog, encoding='utf-8') as f:
        return me in f.read()


def jsonable(x):
    """x for JSON: a complex number as [re, im], an array as nested lists, a number that is not finite as its string."""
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


def write_json(path, obj):
    with open(path, 'x', encoding='utf-8') as f:
        json.dump(jsonable(obj), f, indent=1)
    return sha_file(path)


def compute(pt, outdir, log, triple):
    """Every step size before any eigenvalue, written; then the spectra and the reading, written. Returns the result."""
    befores, mats = [], {}
    arrays = dict(c0=pt.c0, v0=1j * pt.w0 * pt.c0, P=pt.P, Q=pt.Q, Vrec_plus=pt.Vrec[:, pt.plus],
                  Vrec_minus=pt.Vrec[:, pt.minus])
    for f in LADDER:
        t0 = time.time()
        b, arr, mats[f] = before_step(pt, f)
        befores.append(b)
        arrays.update({f'f{f}_{k}': v for k, v in arr.items()})
        log(f"h0/{f}: " + (b['stopped'] if 'stopped' in b else
                           f"w {b['w']!r} (w - omega {b['w_minus_omega']:.3e}), check {b['check']['rel']:.2e} "
                           f"{'passed' if b['check']['passed'] else 'FAILED'}, " +
                           ', '.join(f"{k}: {v['failed']}" if 'failed' in v else
                                     f"{k}: |dM_P| {v['dMP']:.2e}, couplings {v['coupling_in']:.2e} and "
                                     f"{v['coupling_out']:.2e}, U before {v['U_pre']:.3e}"
                                     for k, v in b['frames'].items()))
            + f" ({time.time() - t0:.1f} s)")
    hashes = {'before.json': write_json(os.path.join(outdir, 'before.json'),
                                        dict(befores=befores, stored=pt.sv, qgap=pt.qgap, lam=pt.lam, w0=pt.w0,
                                             triple_idx=dict(plus=pt.plus, minus=pt.minus),
                                             step1=getattr(pt, 'step1', None), toy=getattr(pt, 'toy', None)))}
    with open(os.path.join(outdir, 'before.npz'), 'xb') as f:
        np.savez_compressed(f, **arrays)
    hashes['before.npz'] = sha_file(os.path.join(outdir, 'before.npz'))
    for k, v in hashes.items():
        log(f'{k} {v}, written before any eigenvalue')
    spectra = []
    for b in befores:
        if 'stopped' in b or not b['check']['passed']:
            spectra.append(dict(f=b['f'], none='no spectrum: ' + (b.get('stopped') or 'the check failed')))
            continue
        sp = dict(f=b['f'])
        for name, fr in b['frames'].items():
            sp[name] = (dict(none=f"no spectrum: {fr['failed']}", unavailable=[]) if 'failed' in fr else
                        read_spectrum(pt, b['h'], fr, *mats[b['f']][name], triple))
        spectra.append(sp)
    steps = [step_summary(b, sp) for b, sp in zip(befores, spectra)]
    for s, sp in zip(steps, spectra):
        rd, fs = sp.get('read', {}), {k: v for k, v in sp.items() if isinstance(v, dict)}
        notes = [f"{k}: {v['none'] if 'none' in v else v['identification']['why']}" for k, v in fs.items()
                 if k != 'read' and ('none' in v or not v['identification']['identified'])]
        notes += [x for v in fs.values() for x in v['unavailable']]
        log(f"h0/{s['f']}: " + (f"resolved, split {s['split']:.3e} = {s['split'] / pt.sv['b']:.3e} b_g, U {s['U']:.3e}, "
                                f"10 U {'reached' if s['detected'] else 'not reached'}" if s['resolved'] else
                                f"not resolved: {s['why']}") +
            (f"; the full M's slow eigenvalues {len(rd['slow_M'])}" if 'slow_M' in rd else '') +
            (f"; unavailable or not identified elsewhere: {'; '.join(notes)}" if notes else ''))
    res = dict(read=reading(steps, 'detected'), read_pre=reading(steps, 'detected_pre'), steps=steps)
    res['both'] = res['read']['row'] != res['read_pre']['row']
    hashes['spectra.json'] = write_json(os.path.join(outdir, 'spectra.json'), spectra)
    hashes['result.json'] = write_json(os.path.join(outdir, 'result.json'), res)
    return res, hashes


def main(argv):
    run, rehearse = '--run' in argv, '--rehearse' in argv
    if run == rehearse or not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        print(__doc__.split('Usage:')[1])
        print('refused: give exactly one of --run and --rehearse, under python3 -I -B')
        return 2
    me = sha_file(os.path.abspath(__file__))
    if run and not logged(me, DEVLOG):
        print(f"refused: this file's SHA-256, {me}, is not in M8.20.1's DEVLOG.md")
        return 2
    now = time.gmtime()
    if run:
        outdir = os.path.join(OUT, 'run_' + time.strftime('%Y%m%dT%H%M%SZ', now))
        os.makedirs(outdir, exist_ok=False)
    else:
        outdir = tempfile.mkdtemp(prefix='m8201-jacobian-rehearsal-')
    console = open(os.path.join(outdir, 'run.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        console.write(msg + '\n')
        console.flush()
    log(f"M8.20.1 Jacobian, {'the run at C3' if run else 'a rehearsal on the toy point'}, start "
        f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', now)}; jacobian.py {me}; synthetic/tier1.py {sha_file(TIER1)}")
    sv = stored_values()
    log(f"stored: h0 {sv['h0']!r}, C-bar {sv['cbar']!r}, gamma {sv['gamma']!r}, pnorm {sv['pnorm']!r}, b_g {sv['b']!r}, "
        f"M8.20's rotation {sv['w820']!r}")
    if run:
        t0 = time.time()
        pt, fail = member_point(sv)
        if fail is not None:
            log(f"step 1 failed: {fail['field']}: {fail['why']}; nothing else runs")
            h = {'result.json': write_json(os.path.join(outdir, 'result.json'), dict(step1=fail))}
            console.close()
            print(f"result.json {h['result.json']}\nrun.out {sha_file(os.path.join(outdir, 'run.out'))}")
            return 1
        log(f"step 1 held ({time.time() - t0:.1f} s): lam {pt.lam!r}, the partner group at {pt.step1['partner_distance']:.2e}")
    else:
        pt = toy_point(sv)
        log(f"toy point: {pt.toy}")
    log(f'P: rank {pt.Q.shape[1]} of {pt.n}, singular values {pt.qgap[0]:.3e} and {pt.qgap[1]:.3e} across the cut')
    res, hashes = compute(pt, outdir, log, tier1_triple())
    log(f"the read frame: row {res['read']['row']}, resolved {res['read']['resolved']}, detected {res['read']['detected']}"
        + (f"; before the spectrum: row {res['read_pre']['row']}" if res['both'] else ''))
    for k in ('spectra.json', 'result.json'):
        log(f'{k} {hashes[k]}')
    console.close()
    print(f"run.out {sha_file(os.path.join(outdir, 'run.out'))}\nfolder {outdir}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
