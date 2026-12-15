"""The member path on M8.16.1's pinned instrument (the terms, § THE READ): a slot at a cutoff; a member's state at a point,
continued from M8.16.1's seed as its driver continues it and held to its stored record (step 1, member_state); its linear
record as M8.16.1's driver computes it; the perturbation directions, the +/- delta pairs under the time arm, and their
read in the member's rotating frame. Development code: nothing here is registered until the freeze, and no member is
continued or evolved before it: member_state runs on stand-ins until the registered run (the terms' test 4).

Coordinates. The instrument's linearization (linear.first_order) acts on x = (zeta, zeta') in the real form of
zeta'' + 2 i omega zeta' + L zeta = 0, with B = diag(L, I) its energy form and W its symplectic form. A run's lab-frame
state (c, v) is taken there by the design's section 2: zeta = e^{-i w t} psi - phi, zeta' = e^{-i w t}(psi' - i w psi),
with w the carrier's measured rotation."""
import hashlib
import os
import sys
import types

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARM = os.path.normpath(os.path.join(HERE, '..', '..', 'm8-20', 'prototype'))   # the arm, in M8.20's folder
for p in (ARM, HERE):
    if p not in sys.path:
        sys.path.insert(0, p)
import fftcubic  # noqa: E402  (checks the instrument's pin and puts it on the path)
import timearm as ta  # noqa: E402
import readcore as rc  # noqa: E402
import loader as ld  # noqa: E402  (M8.16.1's frozen cases and stored records, by their pins)
from instrument import basis, functional as fn, linear as ln, branches as br, group2i  # noqa: E402

MARGIN = 0.8          # the design's section 5 margin, h = 0.8 * 2 / w-bar
DELTA = 1e-5          # the perturbation's relative size
HOLD_REL = 1e-10      # step 1: the recomputed record held to the stored one, relative (FROZEN VALUES: the stored record's agreement)
SEED_REL = 1e-12      # M8.16.1's seed guards, as its driver.run_case applies them: Q relative and the criticality
ACCEPT_EPS = 1e-6     # ... and a point accepted when its amplitude is reached within this and every step is accepted


class Slot:
    def __init__(self, slot, N):
        self.name, self.N = slot, N
        self.B = basis.Basis(slot, N)
        self.Fn = fn.Functional(self.B)
        self.X = fftcubic.FFTCubic(self.B)
        self.e = self.B.eig
        self.n = np.array([n for n, _, _ in self.B.index])
        self.n0 = int(self.n.min())
        self.low = self.n == self.n0
        self.lam0 = float(self.n0 * (self.n0 + 2))
        self.spinorial = slot in group2i.SPINORIAL
        self.K = fn.fibre_structure_matrix(self.Fn)[1] if self.spinorial else None
        self.D = ta.Diagnostics(self.B, self.X.quartic, self.Fn if self.spinorial else None)


def step5(S, H0):
    """The design's section 5: C-bar = 2 H(0) / ((1 - 0.8^2) lambda_0), w-bar^2 = N(N+2) + 3 (m/r) C-bar, h0 = 1.6 / w-bar."""
    cbar = 2 * H0 / ((1 - MARGIN ** 2) * S.lam0)
    wbar = float(np.sqrt(S.N * (S.N + 2) + 3 * (S.B.m / S.B.r) * cbar))
    return MARGIN * 2 / wbar, float(cbar), wbar


def linear_record(S, c, lam, expected=None, tangents_K=None):
    """The instrument's linear record at (c, lam), as M8.16.1's driver's read_point builds it."""
    L = S.Fn.hess_dense(c, lam)
    A, Bm, W = ln.first_order(L, np.sqrt(lam))
    margin = ln.margin(np.linalg.norm(A, 2), float(np.vdot(c, c).real))
    T = br.tangent_vectors(S.Fn, c, tangents_K)
    sym = [np.concatenate([t, np.zeros(2 * S.B.m)]) for t in T]
    r = ln.record(A, Bm, W, L, margin, symmetry=sym, expected=expected)
    return dict(r=r, L=L, A=A, B=Bm, W=W, margin=margin)


def omega_complement(rec):
    """The projection onto the W-complement of the generalized kernel V0, along V0: P = I - V0 (V0^T W V0)^-1 V0^T W."""
    V0, W = rec['r']['V0'], rec['W']
    G = V0.T @ W @ V0
    return np.eye(W.shape[0]) - V0 @ np.linalg.solve(G, V0.T @ W)


def charge_free(S, c0, v0, dq, dp):
    """Remove from a lab-frame direction (dq, dp) the first-order change of the charges the rotating frame conserves:
    the phase and the three right-SU(2) charges, whose generators are complex-linear and commute with the phase. The
    Sp(1) charges of R1, R2, R6 and R8 are left: their generators are antilinear, so in the rotating frame they turn at
    2 omega, and their first-order directions are modes the read reads, Theorem 3.7's +/- 2 i omega among them."""
    q0, p0 = fn.to_real(c0), fn.to_real(v0)
    gens = [D for k, D in S.D.D.items() if not k.startswith('sp1')]
    rows = [np.concatenate([D.T @ p0, D @ q0]) for D in gens]                # d J_D = (D^T p0) . dq + (D q0) . dp
    Rm = np.array(rows)
    x = np.concatenate([dq, dp])
    coef = np.linalg.lstsq(Rm @ Rm.T, Rm @ x, rcond=None)[0]
    x = x - Rm.T @ coef
    return x[:len(dq)], x[len(dq):]


def target_basis(rec, idx):
    """An orthonormal basis of exactly the real span of the record's eigenvectors at idx, the target eigenspaces. The
    indices are first closed under conjugation: a caller may pass a group's representative cluster alone, and the
    record's eigenvalues, from numpy's eig of a real matrix, come in exact conjugate pairs, so the closing needs no
    tolerance. The span's dimension is then the number of closed indices: an imaginary pair or a quartet gives its real
    and imaginary parts once, and a real eigenvector has no imaginary part. The basis is the leading such number of left
    singular vectors of the real and imaginary parts together, a rank the group inventory sets and no tolerance; an
    unpivoted QR of those columns would complete them with directions outside the span."""
    lam = rec['r']['lam']
    full = sorted({int(j) for j in idx} | {int(k) for j in idx if lam[j].imag != 0 for k in np.flatnonzero(lam == np.conj(lam[j]))})
    V = rec['r']['V'][:, full]
    return np.linalg.svd(np.hstack([V.real, V.imag]), full_matrices=False)[0][:, :len(full)]


def outside_basis(rec, idx):
    """An orthonormal basis of exactly the target eigenspaces and the generalized kernel V0 together: the leading
    target_basis's columns plus V0's left singular vectors of target_basis and V0."""
    M = np.hstack([target_basis(rec, idx), rec['r']['V0']])
    return np.linalg.svd(M, full_matrices=False)[0][:, :M.shape[1]]


def directions(S, rec, c0, lam, target_idx, k, rng, lowest_only=False):
    """k unit directions in the rotating frame, half their norm in the target eigenspaces (target_basis) and half outside
    them and V0 (outside_basis), the first-order charges removed in the lab frame; returned as lab-frame (dc, dv) at
    t = 0, with dc = zeta and dv = zeta' + i w zeta."""
    m = S.B.m
    Qt = target_basis(rec, target_idx)
    Qs = outside_basis(rec, target_idx)
    w = np.sqrt(lam)
    lowmask = np.concatenate([S.low, S.low, S.low, S.low])
    out = []
    for _ in range(k):
        a = Qt @ rng.normal(size=Qt.shape[1])
        b = rng.normal(size=4 * m)
        if lowest_only:
            b = np.where(lowmask, b, 0.0)
        b = b - Qs @ (Qs.T @ b)
        if lowest_only:
            b = np.where(lowmask, b, 0.0)
        x = a / np.linalg.norm(a) + (b / np.linalg.norm(b) if np.linalg.norm(b) > 0 else 0.0)
        zeta, zdot = fn.to_complex(x[:2 * m]), fn.to_complex(x[2 * m:])
        dc, dv = zeta, zdot + 1j * w * zeta
        dq, dp = charge_free(S, c0, 1j * w * c0, fn.to_real(dc), fn.to_real(dv))
        dc, dv = fn.to_complex(dq), fn.to_complex(dp)
        nrm = np.sqrt(np.vdot(dc, dc).real + np.vdot(dv, dv).real)
        out.append((dc / nrm, dv / nrm))
    return out


def excitation(rec, dirs, lam, targets):
    """What a set of directions excites, as the record reports it (the terms, THE READ, step 3): each direction's share of
    its rotating-frame squared norm in the target eigenspaces, after the charge removal and the normalization, an even
    split being 0.5; and for each target
    group, the singular values of the directions' spectral coefficients on the group's eigenvectors, from the left
    eigenvectors of the linear map at the group's eigenvalue. A group of size s is spanned when its s values are nonzero.
    Reported, not scored: the mode fraction and the admission judge the read."""
    A, V, ev = rec['A'], rec['r']['V'], rec['r']['lam']
    w = np.sqrt(lam)
    X = np.array([np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)]) for dc, dv in dirs]).T
    idx = [j for t in targets for j in t['idx']]
    Qt = target_basis(rec, idx)                                    # the basis directions draws from
    share = [float(np.linalg.norm(Qt.T @ x) ** 2 / np.linalg.norm(x) ** 2) for x in X.T]
    values = []
    for t in targets:
        Vg = V[:, t['idx']]
        U = np.linalg.svd(A - complex(np.mean(ev[t['idx']])) * np.eye(A.shape[0]))[0]
        L = U[:, -len(t['idx']):]                                                  # the left null space at the eigenvalue
        alpha = np.linalg.solve(L.conj().T @ Vg, L.conj().T @ X)                   # one column of coefficients per direction
        values.append([float(s) for s in np.linalg.svd(alpha, compute_uv=False)])
    return share, values


def pair_runs(S, c0, lam, dirs, h, nsteps, every, cbar, kick=None, stepper='strang', record=None):
    """For each direction, the +delta and -delta runs from the continuum standing wave (c0, i w c0) under the stepper,
    'strang', the scored splitting, or 'verlet', the cross-check (DRIVER_PLAN.md, item 2), with the FFT cubic, observed
    every `every` steps: arrays of lab-frame c and v, one column per observation, the start the first.

    With `record`, a list, each run appends its hooks, and its observations are the same: the largest ||c||^2 at every
    state the step bound's guard checks (the start, each kick's state and, under the splitting, each step's end), for the
    eligibility bound; control 1's normalized discrepancy of the FFT cubic from the pinned one at the run's first, middle
    and last observations; and control 7's charges at every observation, by timearm.Diagnostics."""
    w = np.sqrt(lam)
    scale = DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)
    cubic = S.X.cubic if kick is None else kick
    step = {'strang': ta.strang, 'verlet': ta.verlet}[stepper]
    runs = []
    for dc, dv in dirs:
        pair = []
        for sgn in (1.0, -1.0):
            cs, vs = [c0 + sgn * scale * dc], [1j * w * c0 + sgn * scale * dv]
            if record is None:
                def obs(s, c, v):
                    cs.append(c.copy())
                    vs.append(v.copy())
                step(cs[0].copy(), vs[0].copy(), h, nsteps, S.e, cubic, cbar=cbar, observe=obs, every=every)
            else:
                hk = dict(stepper=stepper, cmax=float(np.vdot(cs[0], cs[0]).real), charges=[S.D.charges(cs[0], vs[0])])

                def kicked(c, _cubic=cubic, _hk=hk):
                    _hk['cmax'] = max(_hk['cmax'], float(np.vdot(c, c).real))
                    return _cubic(c)

                def obs(s, c, v, _hk=hk):
                    _hk['cmax'] = max(_hk['cmax'], float(np.vdot(c, c).real))
                    if s % every == 0:
                        cs.append(c.copy())
                        vs.append(v.copy())
                        _hk['charges'].append(S.D.charges(c, v))
                step(cs[0].copy(), vs[0].copy(), h, nsteps, S.e, kicked, cbar=cbar, observe=obs, every=1)
                n = len(cs)
                hk['observations'] = n
                hk['c1'] = [(i, control1(S, cs[i])) for i in sorted({0, n // 2, n - 1})]
                record.append(hk)
            pair.append((np.array(cs).T, np.array(vs).T))
        runs.append(pair)
    return runs, scale


def control1(S, c):
    """Control 1 at a state: the FFT cubic's normalized discrepancy from the pinned instrument's exact cubic."""
    Gd, Gx = S.Fn.cubic(c), S.X.cubic(c)
    return float(np.linalg.norm(Gx - Gd) / np.linalg.norm(Gd))


def window_bound(S, h, cmax):
    """(R1)'s window at a step h: h times the design's section 5 bound with the run's own largest ||c||^2 in place of
    C-bar, h (N(N+2) + 3 (m/r) cmax)^(1/2). At cmax = C-bar and h = h0 it is 1.6."""
    return float(h * np.sqrt(S.N * (S.N + 2) + 3 * (S.B.m / S.B.r) * cmax))


def krein_signs(rec, fit, members, groups, flip=False):
    """(R3)'s Krein test at each matched imaginary group, in the stored groups' order, and None at a real group or a
    quartet, which carries no sign ((R3); score.py's record): the instrument's energy form at the point, B = diag(L, I),
    restricted to the group's read eigenspace (readcore.krein). flip negates the form, for the registered arm on the
    hexagon (MUTATION ARMS); it is off by default."""
    form = -rec['B'] if flip else rec['B']
    return [rc.krein(form, fit, members[i]) if groups[i]['cls'] == 'imag' else None for i in sorted(members)]


def carrier_rotation(c0, mean_c, t):
    """The slope of a least-squares line through the unwrapped phase of <phi, c-bar(t)>."""
    ph = np.unwrap(np.angle(np.conj(c0) @ mean_c))
    return float(np.polyfit(t, ph, 1)[0])


def to_frame(runs, scale, c0, lam, dt, P, mode='measured', broken=False):
    """The half differences of each pair in the rotating frame at the carrier's measured rotation, projected by P. The
    broken pair leaves the -delta run out, its rotation measured on the +delta run alone."""
    trajs, rot = [], []
    w_cont = np.sqrt(lam)
    for (cp, vp), (cm, vm) in runs:
        t = dt * np.arange(cp.shape[1])
        mean = cp if broken else 0.5 * (cp + cm)
        w = carrier_rotation(c0, mean, t) if mode == 'measured' else w_cont
        rot.append(w)
        if broken:       # the -delta run left out: the +delta run against the stationary point at the continuum's rotation
            dcz = (cp - np.exp(1j * w_cont * t) * c0[:, None]) / scale
            dvz = (vp - 1j * w_cont * np.exp(1j * w_cont * t) * c0[:, None]) / scale
        else:
            dcz, dvz = 0.5 * (cp - cm) / scale, 0.5 * (vp - vm) / scale
        ph = np.exp(-1j * w * t)
        zeta = ph * dcz
        zdot = ph * (dvz - 1j * w * dcz)
        x = np.vstack([zeta.real, zeta.imag, zdot.real, zdot.imag])
        trajs.append(P @ x)
    return trajs, rot


def read(trajs, dt, targets, radius, fits=None):
    """The fit, the admission against `targets` inside `radius`, and the floor. With fits, a list, each fit's spectrum
    is kept there as readcore.admit_kept keeps it, the full fit's and then the floor's refit's, each with its admission
    or failure, before a failure is raised (M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED)."""
    fit = rc.Fit(trajs, dt)
    centres, members = rc.admit_kept(fit, targets, radius, fits, 'full')
    fl = rc.floor(trajs, dt, targets, centres, radius=radius, fits=fits)
    return fit, centres, members, fl


# ---- THE READ, step 1: the member's state at a point (DRIVER_PLAN.md, item 1) --------------------------------------
def seeds_module():
    """M8.16.1's run/seeds.py, byte for byte as its pin covers it: the manifest M8.16.1's devtools computes over its tree
    must hash to its MANIFEST_PIN, and seeds.py's SHA-256 must be the manifest's line for it. The bytes checked are the
    bytes run, as a module of their own, m8161_seeds, and the import path is restored after them, so that no module of
    M8.16.1's run/ folder (its test_verdicts.py, driver.py, checks.py) can stand in for one of this folder's."""
    from instrument import devtools
    text, h = devtools.manifest(ld.M8161)
    with open(os.path.join(ld.M8161, 'run', 'MANIFEST_PIN'), encoding='utf-8') as f:
        pin = f.read().strip()
    if h != pin:
        raise PermissionError("M8.16.1's manifest does not hash to its MANIFEST_PIN")
    lines = dict(l.split('  ', 1)[::-1] for l in text.strip().split('\n'))
    path = os.path.join(ld.M8161, 'run', 'seeds.py')
    with open(path, 'rb') as f:
        src = f.read()
    if hashlib.sha256(src).hexdigest() != lines.get('run/seeds.py'):
        raise PermissionError("M8.16.1's run/seeds.py is not the file its manifest pins")
    mod = types.ModuleType('m8161_seeds')
    mod.__file__ = path
    saved = list(sys.path)
    try:
        exec(compile(src, path, 'exec'), mod.__dict__)
    finally:
        sys.path[:] = saved
    return mod


class Instrument:
    """The calls member_state makes, each as M8.16.1's driver.run_case and read_point make them; the terms' test 4 replaces
    it with stand-ins, since no member is continued before the registered run."""

    def slot(self, slot, N):
        return Slot(slot, N)

    def seed(self, name, B):
        sd = seeds_module()
        return sd.seed_state(sd.base(name), B)

    def orbit_checks(self, S, u):
        return br.orbit_checks(S.Fn, u, S.K)

    def continue_to(self, S, lam0, eps, c_prev, lam_prev, slope, prev_accepted):
        return br.continue_to(S.Fn, lam0, eps, c_prev, lam_prev, slope, K=S.K, prev_accepted=prev_accepted)

    def record(self, S, c, lam, case):
        return linear_record(S, c, lam, expected=dict(dim=case['dim'], ranks=case['ranks']), tangents_K=S.K)


def slow_groups(r):
    """The record's slow groups as M8.16.1's driver.groups_of reads them: one representative per pair or quartet, an
    imaginary pair by its member in the upper half plane, a real pair by its positive member, a quartet by its member in
    the first quadrant, its size the number of its eigenvalues' indices, and those inside the slow circle."""
    out = []
    for g in r['groups']:
        c = complex(g['centre'])
        rep = (c.imag > 0) if g['cls'] == 'imag' else ((c.real > 0) if g['cls'] == 'real' else (c.real > 0 and c.imag > 0))
        if rep and abs(c) < rc.SLOW_RADIUS:
            out.append(dict(c=c, cls=g['cls'], size=len(g['idx']), neg=g['neg']))
    return out


def hold(stored, lam, groups):
    """Step 1's agreement: the recomputed lambda and slow groups against the stored point's, each within HOLD_REL
    relative; the eigenvalues matched one to one, each stored group to the nearest recomputed one. Returns None, or the
    field that misses and why."""
    if not abs(lam - stored.lam) <= HOLD_REL * abs(stored.lam):
        return 'lambda', f'{lam!r} against the stored {stored.lam!r}'
    if len(groups) != len(stored.groups):
        return 'groups', f'{len(groups)} slow groups against the stored {len(stored.groups)}'
    free = list(range(len(groups)))
    for i, g in enumerate(stored.groups):
        j = min(free, key=lambda k: abs(groups[k]['c'] - g['c']))
        free.remove(j)
        h = groups[j]
        if not abs(h['c'] - g['c']) <= HOLD_REL * abs(g['c']):
            return 'eigenvalue', f"stored group {i} at {g['c']:.12g}, recomputed {h['c']:.12g}"
        for k in ('cls', 'size', 'neg'):
            if h[k] != g[k]:
                return {'cls': 'class', 'size': 'size', 'neg': 'Krein count'}[k], f"stored group {i}: {g[k]!r}, recomputed {h[k]!r}"
    return None


def member_state(stem, N, eps, I=None):
    """THE READ step 1 at the member stem, cutoff N and amplitude eps.

    A point outside the terms' reads is refused (Refused), and the stored point is loaded and checked first: a point of
    another case, cutoff, amplitude or pin is refused before any value is compared or anything solved. Then, as M8.16.1's driver.run_case builds the case: the slot at the
    cutoff; the seed from M8.16.1's run/seeds.py, checked by the orbit checks against the frozen Q, criticality, k and r;
    the continuation through the case's frozen points at that cutoff, in order, solving but not reading those before the
    point; and at the point the linear record, as read_point builds it. Its lambda and slow groups are held to the stored
    point's within HOLD_REL. A seed that fails its check, a continuation that fails before or at the point, a point not
    accepted, at the point or before it, or a record that misses the stored one is a failed admission of the point, the
    field named. No point is carried forward as an accepted predecessor unless it is accepted.

    Returns dict(ok, field, why, ...): with ok, the state c, lam, the slot S, the record, the stored point and the steps
    solved. I is the instrument's calls, Instrument() by default; test 4 passes stand-ins."""
    I = Instrument() if I is None else I
    if (stem, N, eps) not in ld.reads():
        raise ld.Refused(f"{stem} at N = {N}, eps = {eps:g} is not among the terms' reads")
    name = ld.CASES[stem]
    case = ld.FROZEN['cases'][name]
    if N not in case['cutoffs']:
        raise ld.Refused(f'{name} has no frozen cutoff N = {N}')
    keys = [i for i, p in enumerate(case['points']) if abs(p['eps'] - eps) < 1e-12]
    if len(keys) != 1:
        raise ld.Refused(f'{name} has no single frozen point at eps = {eps}')
    stored = ld.load(stem, N, eps)
    ld.check(stored, stem, N, eps)
    pts = case['points'][:keys[0] + 1]

    def failed(field, why, **kw):
        return dict(ok=False, field=field, why=f'{field}: {why}', **kw)
    S = I.slot(case['slot'], N)
    u = I.seed(name, S.B)
    chk = I.orbit_checks(S, u)
    Qx = float(case['Q']['value'])                                    # as M8.16.1's checks.num reads it
    if not (abs(chk['Q'] - Qx) / Qx < SEED_REL and chk['crit'] <= SEED_REL and (chk['k'], chk['r']) == (case['k'], case['r'])):
        return failed('seed', f"Q {chk['Q']!r}, criticality {chk['crit']!r}, k {chk['k']}, r {chk['r']}", seed=chk)
    c_prev, lam_prev, slope, acc = np.sqrt(pts[0]['eps'] / chk['Q']) * u, case['lam0'] + pts[0]['eps'], 1 / chk['Q'], False
    solved = []
    for p in pts:
        res = I.continue_to(S, case['lam0'], p['eps'], c_prev, lam_prev, slope, acc)
        if not res['ok']:
            return failed('continuation', f"at eps = {p['eps']:g}: {res['reason']}", seed=chk, solved=solved)
        accepted = abs(res['eps'] - p['eps']) <= ACCEPT_EPS and all(s['accepted'] for s in res['steps'])
        solved.append(dict(eps=p['eps'], eps_reached=float(res['eps']), lam=float(res['lam']), accepted=bool(accepted)))
        if not accepted:
            return failed('accepted', f"the point eps = {p['eps']:g} reached {solved[-1]['eps_reached']!r}", seed=chk, solved=solved)
        c_prev, lam_prev, slope, acc = res['c'], res['lam'], res['slope'], True
    rec = I.record(S, c_prev, lam_prev, case)
    miss = hold(stored, float(lam_prev), slow_groups(rec['r']))
    if miss is not None:
        return failed(miss[0], miss[1], seed=chk, solved=solved)
    return dict(ok=True, field=None, why='', c=c_prev, lam=float(lam_prev), S=S, rec=rec, stored=stored, seed=chk, solved=solved)
