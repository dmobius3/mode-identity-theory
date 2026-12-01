"""The read on synthetic linear systems (the terms, THE TESTS BEFORE THE FREEZE, test 2; DRIVER_PLAN.md, test 2), in the
slots' dimensions and at the reads' steps and durations, through member.py's own read: to_frame, omega_complement, read
and krein_signs. No member and no rigid family is continued or evolved. Each of the 41 planned reads gets a linear
Hamiltonian system carrying that read's stored spectrum, every group's eigenvalue, class, size and Krein sign, read from
its pinned record apart from the loader, with its generalized kernel, mixed by a random symplectic map. Development seed
7301212.

Each system, at the read of member `stem`, cutoff N and amplitude eps:
- its dimension: the slot's 4m at N, which the stored groups and the generalized kernel fill exactly, and beside them the
  two weakly excited zero-frequency directions the prototype's DEVLOG entry 11 found, planted at 2.3e-5 of each
  direction's norm; 4(m + 1) in all;
- its generalized kernel: one Jordan chain of length 2 for each two dimensions of the stored record's, which
  omega_complement must project away, since each direction excites it;
- its observations: every h0 = 1.6 / sqrt(N(N+2)), the free-field step entry 24 used, over the read's duration by step
  7's rule. A member's step is smaller at amplitude, so its reads hold at least these observations;
- its directions: k of them, the member's, each drawn as member.directions draws them: half its norm in the slow
  eigenspaces and half outside them and the kernel, then the first-order change of the kernel's charges removed, as
  member.charge_free removes the phase and right-SU(2) charges', which leaves the kernel no secular growth; the weak part
  is planted after;
- its lab frame: a carrier turning faster than the continuum by the splitting's turn at h0, 5.5e-5 at N = 16 as
  dev/dev_synthetic.py took it, scaled by h0 squared, with terms of second order in delta that the pair must cancel.

The checks at each read: the fit, the floor, the admission and (R3) recover the planted spectrum. Each slow group is
recovered with its multiplicity and its read centre within a tenth of b_g of the planted one; its floor is below a tenth
of b_g; and each imaginary group's Krein form is definite with the planted sign. The fit's cutoff, 1e-8, and the mode
fraction, 1e-3, are readcore.py's, unchanged. The arms, each refused at every read where it applies: the mode fraction
off; demodulation at the continuum's rotation; the broken pair; the flipped form; one direction for a multiple group, at
C3 and the hexagon; and, beyond the plan's list, the projection left out.

Usage: python3 -I -B test_read.py [index ...], the reads' indices in loader.reads(), all 41 by default."""
import json
import math
import os
import sys

import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import member as mb  # noqa: E402  (the read under test, and the pinned instrument on the path)
import readcore as rc  # noqa: E402
import loader as ld  # noqa: E402
from instrument import basis  # noqa: E402  (the slot's size at the cutoff, nothing else)

SEED = 7301212                       # a development seed, used by no other run
WEAK = 2.3e-5                        # the weak directions' part, as the prototype's DEVLOG entry 11 found them
TURN16 = 5.5e-5                      # the carrier's turn beyond the continuum at h0 at N = 16 (dev/dev_synthetic.py)
H16 = 1.6 / math.sqrt(16 * 18)       # the free-field step at N = 16
CHUNK = 8192                         # observations per block as the flow is built
_JSON = {}


def stored(stem, N, eps):
    """Every stored group of the point, slow and fast, and its generalized kernel's dimension, from the pinned JSON apart
    from the loader."""
    rel = f'run/out/{stem}.json'
    if rel not in _JSON:
        path = os.path.join(ld.M8161, rel)
        assert ld._sha(path) == ld.PINS[rel], rel
        with open(path, encoding='utf-8') as f:
            _JSON[rel] = json.load(f)
    cut = _JSON[rel]['cutoffs'][str(N)]
    keys = [k for k in cut['points'] if abs(float(k) - eps) < 1e-9]
    assert len(keys) == 1, (stem, N, eps)
    pt = cut['points'][keys[0]]
    return [dict(c=complex(*g['c']), cls=g['cls'], size=g['size'], neg=g['neg']) for g in pt['groups']], pt['record']['sdim']


class System:
    """A linear Hamiltonian system y' = J H y on nd degrees of freedom, y = (q, p), block by block: an imaginary group of
    size s is s elliptic degrees of freedom, H = s_K tau (q^2 + p^2) / 2 with s_K its Krein sign; a real group, H = gamma q p
    on each; a quartet a + ib, two degrees of freedom, H = a (q1 p1 + q2 p2) + b (q1 p2 - q2 p1); the generalized kernel,
    H = p^2 / 2 on each of its Jordan chains; and the two weak directions, H = 0. It is seen in x = S y, S = expm(J K) a
    random symplectic map, K symmetric, as dev/dev_synthetic.py mixes its systems."""

    def __init__(self, groups, sdim, rng):
        ell, rea, qua, slow = [], [], [], []
        d = 0
        for g in groups:
            inside = abs(g['c']) < rc.SLOW_RADIUS
            for _ in range(g['size']):
                if g['cls'] == 'imag':
                    if g['neg'] not in (0, g['size']):
                        raise ValueError('a group of mixed Krein signs')
                    ell.append((d, (-1.0 if g['neg'] == g['size'] else 1.0) * g['c'].imag))
                    span, d = [d], d + 1
                elif g['cls'] == 'real':
                    rea.append((d, g['c'].real))
                    span, d = [d], d + 1
                else:
                    qua.append((d, d + 1, g['c'].real, g['c'].imag))
                    span, d = [d, d + 1], d + 2
                if inside:
                    slow += span
        kern = list(range(d, d + sdim // 2))
        d += sdim // 2
        weak = [d, d + 1]
        d += 2
        self.nd, self.dim = d, 2 * d
        self.ell = (np.array([i for i, _ in ell], int), np.array([w for _, w in ell], float))
        self.rea = (np.array([i for i, _ in rea], int), np.array([gm for _, gm in rea], float))
        self.qua = tuple(np.array([r[k] for r in qua], int if k < 2 else float) for k in range(4))
        self.kern, self.weak = np.array(kern, int), np.array(weak, int)
        H = np.zeros((self.dim, self.dim))
        for i, w in ell:
            H[i, i] = H[d + i, d + i] = w
        for i, gm in rea:
            H[i, d + i] = H[d + i, i] = gm
        for i, j, a, b in qua:
            H[i, d + i] = H[d + i, i] = H[j, d + j] = H[d + j, j] = a
            H[i, d + j] = H[d + j, i] = b
            H[j, d + i] = H[d + i, j] = -b
        for i in kern:
            H[d + i, d + i] = 1.0
        self.J = np.block([[np.zeros((d, d)), np.eye(d)], [-np.eye(d), np.zeros((d, d))]])
        K = rng.normal(size=(self.dim, self.dim))
        K = 0.15 * (K + K.T) / np.sqrt(self.dim)
        self.S = expm(self.J @ K)
        self.Si = np.linalg.inv(self.S)
        self.B = self.Si.T @ H @ self.Si          # the energy form in x: its restriction to an eigenspace gives the Krein sign

        def coords(dofs):
            return np.concatenate([np.asarray(dofs, int), d + np.asarray(dofs, int)])
        self.V0 = self.S[:, coords(kern)]
        self.Vt = self.S[:, coords(slow)]
        self.Vw = self.S[:, coords(weak)]
        self.weak_coords = coords(weak)
        self.R = self.Si[d + self.kern, :]        # the kernel's charges, its momenta p, as functionals of x
        self.Qt = np.linalg.qr(self.Vt)[0]
        self.Qs = np.linalg.qr(np.hstack([self.Vt, self.V0]))[0]

    def directions(self, k, rng):
        """k unit directions as member.directions draws them in the rotating frame: half the norm in the slow
        eigenspaces, half outside them and the generalized kernel, Euclidean, which still excites the kernel; then the
        first-order change of the kernel's charges removed by least squares, as member.charge_free removes the phase and
        right-SU(2) charges', so the kernel's part is its constant one, which omega_complement projects away. No weak
        part is left by these steps; the weak part is planted last, at WEAK of the direction's norm."""
        out = []
        for _ in range(k):
            a = self.Qt @ rng.normal(size=self.Qt.shape[1])
            b = rng.normal(size=self.dim)
            b = b - self.Qs @ (self.Qs.T @ b)
            x = a / np.linalg.norm(a) + b / np.linalg.norm(b)
            x = x - self.R.T @ np.linalg.lstsq(self.R @ self.R.T, self.R @ x, rcond=None)[0]
            y = self.Si @ x
            y[self.weak_coords] = 0.0
            x = self.S @ y
            u = self.Vw @ rng.normal(size=self.Vw.shape[1])
            x = x + WEAK * np.linalg.norm(x) * u / np.linalg.norm(u)
            out.append(x / np.linalg.norm(x))
        return out

    def flow(self, x0, t):
        """x(t) = S y(t), with y(t) each block's closed form from y(0) = S^-1 x0, one column per time."""
        d = self.nd
        y0 = self.Si @ x0
        q0, p0 = y0[:d], y0[d:]
        out = np.empty((self.dim, len(t)))
        for s in range(0, len(t), CHUNK):
            tt = t[s:s + CHUNK]
            Q, P = np.empty((d, len(tt))), np.empty((d, len(tt)))
            i, w = self.ell
            if len(i):
                th = np.outer(w, tt)
                cs, sn = np.cos(th), np.sin(th)
                Q[i] = q0[i, None] * cs + p0[i, None] * sn
                P[i] = -q0[i, None] * sn + p0[i, None] * cs
            i, gm = self.rea
            if len(i):
                ex = np.exp(np.outer(gm, tt))
                Q[i] = q0[i, None] * ex
                P[i] = p0[i, None] / ex
            i, j, a, b = self.qua
            if len(i):
                zq = (q0[i] + 1j * q0[j])[:, None] * np.exp(np.outer(a + 1j * b, tt))
                zp = (p0[i] + 1j * p0[j])[:, None] * np.exp(np.outer(-a + 1j * b, tt))
                Q[i], Q[j], P[i], P[j] = zq.real, zq.imag, zp.real, zp.imag
            i = self.kern
            Q[i] = q0[i, None] + p0[i, None] * tt
            P[i] = p0[i, None]
            i = self.weak
            Q[i] = q0[i, None]
            P[i] = p0[i, None]
            out[:, s:s + len(tt)] = self.S @ np.vstack([Q, P])
        return out


def lab_runs(sysm, x0s, t, c0, wc, scale):
    """Each direction's +delta and -delta runs in the lab frame, as member.pair_runs returns them: the carrier c0 turning
    at wc, the rotating-frame perturbation x = (Re zeta, Im zeta, Re zeta', Im zeta') taken to the lab frame as
    member.to_frame takes it back, dc = e^{i wc t} zeta and dv = e^{i wc t} (zeta' + i wc zeta), and terms of second
    order in delta, even in its sign, which the pair's half difference cancels."""
    runs = []
    rot = np.exp(1j * wc * t)
    for x0 in x0s:
        x = sysm.flow(x0, t)
        q = x.shape[0] // 4
        zeta, zdot = x[:q] + 1j * x[q:2 * q], x[2 * q:3 * q] + 1j * x[3 * q:]
        del x
        car = rot * c0[:, None]
        dc, dv = rot * zeta, rot * (zdot + 1j * wc * zeta)
        sc, sv = rot * zeta ** 2, rot * zeta * zdot
        del zeta, zdot
        cp, cm = car + scale * dc + scale ** 2 * sc, car - scale * dc + scale ** 2 * sc
        vp, vm = 1j * wc * car + scale * dv + scale ** 2 * sv, 1j * wc * car - scale * dv + scale ** 2 * sv
        runs.append(((cp, vp), (cm, vm)))
    return runs


def refused(trajs, h0, targets, bg):
    """An arm's read: refused when its admission fails or a group lies outside its tolerance b_g."""
    try:
        cz, _ = rc.admit(rc.Fit(trajs, h0), targets)
    except rc.Admission as e:
        return True, f'admission failed, {str(e).split(":")[0]}'
    off = max(abs(a - g['c']) / b for a, g, b in zip(cz, targets, bg))
    return off > 1, f'admitted, the worst group {off:.2g} b_g from its value'


def one_read(i, stem, N, eps, rng, c):
    p = ld.load(stem, N, eps)
    groups, sdim = stored(stem, N, eps)
    m = basis.Basis(ld.FROZEN['cases'][ld.CASES[stem]]['slot'], N).m
    if sum(rc.PER_GROUP[g['cls']] * g['size'] for g in groups) + sdim != 4 * m:
        raise ValueError('the stored groups and kernel do not fill the slot')
    targets = p.groups
    k = max(g['size'] for g in targets)
    lead = {g['at']: g['L'] for g in ld.pair_leading(p)}
    bg = [rc.tolerance(lead[j]) for j in range(len(targets))]
    h0 = 1.6 / math.sqrt(N * (N + 2))
    t = h0 * np.arange(int(math.ceil(ld.duration(p) / h0)) + 1)
    lam = p.lam
    wc = math.sqrt(lam) + TURN16 * (h0 / H16) ** 2
    sysm = System(groups, sdim, rng)
    c0 = rng.normal(size=m + 1) + 1j * rng.normal(size=m + 1)
    c0 /= np.linalg.norm(c0)
    scale = mb.DELTA * math.sqrt(1 + lam)           # delta of the carrier's norm |(q, p)|, as member.pair_runs takes it
    runs = lab_runs(sysm, sysm.directions(k, rng), t, c0, wc, scale)
    P = mb.omega_complement(dict(r=dict(V0=sysm.V0), W=sysm.J))
    name = f'read {i}, {stem} at N = {N}, eps = {eps:g}'
    print(f'{name}: dimension {sysm.dim} = 4m + 4, kernel {sdim}, k = {k}, {len(t)} observations every h0 = {h0:.6f}, '
          f'{len(targets)} slow groups', flush=True)
    trajs, rot = mb.to_frame(runs, scale, c0, lam, h0, P)
    imag = [j for j, g in enumerate(targets) if g['cls'] == 'imag']
    want = [-1 if targets[j]['neg'] == targets[j]['size'] else 1 for j in imag]
    try:
        fit, centres, members, fl = mb.read(trajs, h0, targets, rc.SLOW_RADIUS)
    except rc.Admission as e:
        c(f'{name}: recovered', False, f'admission failed: {e}')
        return
    err = max(abs(a - g['c']) / b for a, g, b in zip(centres, targets, bg))
    inside = [j for j in range(fit.rank) if abs(fit.lam[j]) < rc.SLOW_RADIUS]
    apart = [j for j in inside if fit.fraction[j] < rc.MODE_FRACTION]
    c(f'{name}: recovered', err <= 0.1,
      f'rank {fit.rank}; every group with its multiplicity, the worst {err:.1g} b_g from its value; {len(apart)} fitted '
      f'inside the circle set apart, their fraction at most {max([fit.fraction[j] for j in apart], default=0):.1g}; '
      f'the rotation measured within {max(abs(w - wc) for w in rot):.0e}')
    c(f'{name}: floor', max(f / b for f, b in zip(fl, bg)) <= 0.1, f'at most {max(f / b for f, b in zip(fl, bg)):.1g} b_g')
    if imag:
        ks = mb.krein_signs(dict(B=sysm.B), fit, members)
        c(f'{name}: (R3)', all(ks[j] == (s, True) for j, s in zip(imag, want)),
          f'{len(imag)} imaginary groups, each definite with its planted sign')
    # the arms
    try:
        rc.admit(fit, targets, fraction=0.0)
        c(f'{name}: arm refused, the mode fraction off', False, 'admitted')
    except rc.Admission as e:
        c(f'{name}: arm refused, the mode fraction off', True, f'admission failed, {str(e).split(":")[0]}')
    tn, _ = mb.to_frame(runs, scale, c0, lam, h0, P, mode='nominal')
    c(f'{name}: arm refused, demodulation at the continuum', *refused(tn, h0, targets, bg))
    del tn
    tb, _ = mb.to_frame(runs, scale, c0, lam, h0, P, broken=True)
    c(f'{name}: arm refused, the broken pair', *refused(tb, h0, targets, bg))
    del tb
    if imag:
        kf = mb.krein_signs(dict(B=sysm.B), fit, members, flip=True)
        c(f'{name}: arm refused, the flipped form', all(kf[j] != (s, True) for j, s in zip(imag, want)),
          'every imaginary group refused by its sign')
    if k > 1:
        try:
            rc.admit(rc.Fit(trajs[:1], h0), targets)
            c(f'{name}: arm refused, one direction for a multiple group', False, 'admitted')
        except rc.Admission as e:
            c(f'{name}: arm refused, one direction for a multiple group', True, f'admission failed, {str(e).split(":")[0]}')
    del trajs
    tp, _ = mb.to_frame(runs, scale, c0, lam, h0, np.eye(sysm.dim))
    c(f'{name}: arm refused, the projection left out', *refused(tp, h0, targets, bg))


def main(argv):
    reads = ld.reads()
    pick = [int(a) for a in argv] or list(range(len(reads)))
    print(f'seed {SEED}; {len(pick)} of the {len(reads)} reads', flush=True)
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)
    for i in pick:
        stem, N, eps = reads[i]
        try:
            one_read(i, stem, N, eps, np.random.default_rng([SEED, i]), c)
        except Exception as e:
            c(f'read {i}, {stem} at N = {N}, eps = {eps:g}', False, f'{type(e).__name__}: {e}')
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) else 1)
