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

First, the read's parts on synthetic records:
- the admission's pairs and quartets (readcore.pairs): C3's real triple at eps = 2, N = 16, read as a quartet and a pair
  0.05 and 0.1 b_g off the real axis, and split by rounding at 2e-4 b_g, admitted, and with its two sides 0.5 and 200
  b_g apart, its folded centre kept; C2a's first imaginary pair at eps = 1, N = 16, as stored and 0.05 b_g off its
  axis, admitted; and a quartet with its four on one side, and with its left pair moved toward the axis. The class
  line's checks (M8.20.1's terms, test 2's checks of the line): C3's triple at N = 16, at eps = 2 and 0.25, read as a
  quartet and a pair LINE_IN b_g off the real axis, admitted, and LINE_OUT b_g off it, refused by the line, and C2a's
  pair the same off its axis. M8.20's refusals 0.2 b_g off the axis, which the class line reverses, stay on file as
  M8.20's. Its arms: the check left out; the class line at a tenth of b_g, M8.20's, red on exactly the LINE_IN cases;
  the mirror pairing left out; and its line at a tenth of b_g;
- the record (readcore.admit_kept, spectrum and measures; M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED): on
  planted fits, a refused fit's spectrum kept with its failure, an admitted one's with its admission, and each group's
  split, spread and mirror, or its absence with the reason: a group not identified, a quartet's split and an imaginary
  group's mirror. Its arms, each red on exactly the cases it breaks: a refused fit's spectrum not kept, and a real
  group's split measured off the imaginary axis;
- the directions' target basis (member.target_basis), through member.directions and member.excitation themselves: on a
  synthetic record with a real group, whose eigenvectors have no imaginary part, an imaginary pair, whose eigenvectors
  are conjugate, and a quartet, the basis spans exactly the target eigenspaces, a conjugate pair's representative alone
  gives its whole plane, a direction outside them has no part in it, and the share excitation reports, on the
  representative clusters a record passes, is the directions' own. Its arms: the basis by an unpivoted QR, and the
  indices not closed under conjugation.

Then the checks at each read: the fit, the floor, the admission and (R3) recover the planted spectrum. Each slow group is
recovered with its multiplicity and its read centre within a tenth of b_g of the planted one; its floor is below a tenth
of b_g; and each imaginary group's Krein form is definite with the planted sign, with None at every real group and
quartet. The record keeps both fits, the full fit's and the floor's refit's, each admitted with its spectrum, every
group identified with the read's own members and measured as its class allows. The fit's cutoff, 1e-8, and the mode
fraction, 1e-3, are readcore.py's, unchanged. The arms, each refused at every read where it applies: the mode fraction
off; demodulation at the continuum's rotation; the broken pair; the flipped form; one direction for a multiple group,
at C3 and the hexagon; and, beyond the plan's list, the projection left out.

Usage: python3 -I -B test_read.py [index ...], the reads' indices in loader.reads(), all 41 by default."""
import importlib.util
import json
import math
import os
import sys
import tempfile
import types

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
LINE_IN, LINE_OUT = 0.5, 2.0         # test 2's checks of the class line, in b_g: admitted, and refused (M8.20.1's terms)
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


def record_ok(fits, fit, members, targets):
    """The record of a read that admits (M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED): (ok, detail). Both fits
    kept, the full fit's and the floor's refit's, each admitted; the full fit's spectrum its own, every eigenvalue and
    fraction and the indices admitted; and each group identified, the eigenvalues nearest it the read's own members,
    with the measures its class defines: split at a real or imaginary group, spread at each, mirror at a real group or
    a quartet."""
    defined = dict(imag={'split', 'spread'}, real={'split', 'spread', 'mirror'}, complex={'spread', 'mirror'})
    bad = []
    if [(x['fit'], x['fitted'], x['admission']['ok']) for x in fits] != [('full', True, True), ('floor', True, True)]:
        bad.append(f"the fits kept: {[(x['fit'], x['admission']['ok']) for x in fits]}")
    full = fits[0] if fits else dict(groups=[])
    if fits and not (full['rank'] == fit.rank and full['eigenvalues'] == [[float(z.real), float(z.imag)] for z in fit.lam]
                     and full['fractions'] == [float(x) for x in fit.fraction] and full['admitted'] == fit.admitted()):
        bad.append("the full fit's spectrum is not the fit's own")
    if len(full['groups']) != len(targets):
        bad.append(f"{len(full['groups'])} groups recorded against {len(targets)}")
    for i, (g, t) in enumerate(zip(full['groups'], targets)):
        given = {k for k in ('split', 'spread', 'mirror') if g[k]['value'] is not None}
        if not g['identified'] or g['nearest'] != [int(j) for j in members[i]] or given != defined[t['cls']]:
            bad.append(f"group {i}, {t['cls']}: identified {g['identified']}, measured {sorted(given)}")
    return not bad, '; '.join(bad) if bad else (f"both fits kept, each admitted, rank {fit.rank}; {len(targets)} groups "
                                                "identified with the read's members, each measured as its class defines")


def one_read(i, stem, N, eps, rng, c, h0=None):
    """Test 2 at one read; h0 the free-field step unless given."""
    p = ld.load(stem, N, eps)
    groups, sdim = stored(stem, N, eps)
    m = basis.Basis(ld.FROZEN['cases'][ld.CASES[stem]]['slot'], N).m
    if sum(rc.PER_GROUP[g['cls']] * g['size'] for g in groups) + sdim != 4 * m:
        raise ValueError('the stored groups and kernel do not fill the slot')
    lead = {g['at']: g['L'] for g in ld.pair_leading(p)}
    bg = [rc.tolerance(lead[j]) for j in range(len(p.groups))]
    targets = [dict(g, b=b) for g, b in zip(p.groups, bg)]
    k = max(g['size'] for g in targets)
    h0 = 1.6 / math.sqrt(N * (N + 2)) if h0 is None else h0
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
    fits = []
    try:
        fit, centres, members, fl = mb.read(trajs, h0, targets, rc.SLOW_RADIUS, fits=fits)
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
    c(f'{name}: the record', *record_ok(fits, fit, members, targets))
    if imag:
        ks = mb.krein_signs(dict(B=sysm.B), fit, members, targets)
        c(f'{name}: (R3)', all(ks[j] == (s, True) for j, s in zip(imag, want)) and all(ks[j] is None for j in range(len(targets)) if j not in imag),
          f'{len(imag)} imaginary groups, each definite with its planted sign, and None at every other')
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
        kf = mb.krein_signs(dict(B=sysm.B), fit, members, targets, flip=True)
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


class FitStandIn:
    """A fit holding given eigenvalues, each admitted by its fraction, for the admission alone."""
    admitted = rc.Fit.admitted

    def __init__(self, lam):
        self.lam = np.asarray(lam, dtype=complex)
        self.rank = len(self.lam)
        self.fraction = np.ones(self.rank)


def stored_with_b(stem, N, eps):
    p = ld.load(stem, N, eps)
    lead = {g['at']: g['L'] for g in ld.pair_leading(p)}
    return [dict(g, b=rc.tolerance(lead[j])) for j, g in enumerate(p.groups)]


def exact(groups):
    """Every eigenvalue of the stored groups, as a fit would read them without error."""
    out = []
    for g in groups:
        z = g['c']
        for _ in range(g['size']):
            out += {'imag': [1j * z.imag, -1j * z.imag], 'real': [z.real, -z.real],
                    'complex': [z, z.conjugate(), -z.conjugate(), -z]}[g['cls']]
    return out


def admits(rcm, lam, groups):
    try:
        rcm.admit(FitStandIn(lam), groups)
        return True, 'admitted'
    except rcm.Admission as e:
        return False, str(e)


LINE_CASES = tuple(f"the class line: {w}, {LINE_IN:g} b_g off {axis}, admitted, and {LINE_OUT:g} b_g, refused" for w, axis in (
    ("C3's real triple at eps = 2, N = 16, read as a quartet and a pair", 'the real axis'),
    ("C3's real triple at eps = 0.25, N = 16, read as a quartet and a pair", 'the real axis'),
    ("C2a's first imaginary pair at eps = 1, N = 16", 'its axis')))


def triple(eps):
    """C3's real triple at N = 16 and eps: its groups, and the triple read as a quartet and a pair e b_g off the real
    axis, split(e)."""
    g = stored_with_b('C3', 16, eps)
    gam, b = g[0]['c'].real, g[0]['b']
    return g, lambda e: [gam + 1j * e * b, gam - 1j * e * b, -gam + 1j * e * b, -gam - 1j * e * b, gam, -gam]


def line_case(rcm, name, groups, planted):
    """A check of the class line, (name, ok, detail): the planted split LINE_IN b_g off its axis admitted, and LINE_OUT
    b_g off it refused by the line."""
    a, z = admits(rcm, planted(LINE_IN), groups), admits(rcm, planted(LINE_OUT), groups)
    return (name, a[0] and not z[0] and 'beyond b_g' in z[1],
            f"{LINE_IN:g} b_g off {a[1]}; {LINE_OUT:g} b_g {'admitted' if z[0] else 'refused'} ({z[1].split(': ', 2)[-1]})")


def pairs_cases(rcm):
    """The admission's pairs and quartets on four stored points' groups: (name, ok, detail) for each case, the class
    line's three checks, LINE_CASES, among them."""
    out = []
    g3, split = triple(2.0)
    gam, b = g3[0]['c'].real, g3[0]['b']
    r = {e: admits(rcm, split(e), g3) for e in (0.05, 0.1)}
    rnd = admits(rcm, [gam + 2e-4j * b, gam - 2e-4j * b, gam, -gam + 2e-4j * b, -gam - 2e-4j * b, -gam], g3)
    out.append(("C3's real triple at eps = 2, N = 16, read as a quartet and a pair", r[0.05][0] and r[0.1][0] and rnd[0],
                f"0.05 b_g off the real axis {r[0.05][1]}, 0.1 b_g {r[0.1][1]}; split by rounding at 2e-4 b_g {rnd[1]}"))
    out.append(line_case(rcm, LINE_CASES[0], g3, split))
    out.append(line_case(rcm, LINE_CASES[1], *triple(0.25)))
    apart = lambda d: [gam + d * b / 2] * 3 + [-(gam - d * b / 2)] * 3
    u, w = admits(rcm, apart(0.5), g3), admits(rcm, apart(200.0), g3)
    out.append(("C3's real triple with its two sides apart, its folded centre kept", u[0] and not w[0],
                f"0.5 b_g apart {u[1]}; 200 b_g apart refused ({w[1].split(': ', 2)[-1]})"))
    ga = stored_with_b('C2a', 16, 1.0)
    base = exact(ga)
    off = lambda e: [base[0] + e * ga[0]['b'], base[1] + e * ga[0]['b']] + base[2:]
    a = admits(rcm, off(0.05), ga)
    out.append(("C2a's first imaginary pair at eps = 1, N = 16, off its axis", a[0] and admits(rcm, base, ga)[0],
                f"as stored admitted; 0.05 b_g off {a[1]}"))
    out.append(line_case(rcm, LINE_CASES[2], ga, off))
    gp = stored_with_b('P5', 16, 1.0)
    q = [j for j, g in enumerate(gp) if g['cls'] == 'complex'][0]
    lam = exact(gp)
    at = sum(rc.PER_GROUP[g['cls']] * g['size'] for g in gp[:q])
    zq = gp[q]['c']
    one_side = lam[:at] + [zq, zq.conjugate(), zq + 1e-3 * abs(zq), (zq + 1e-3 * abs(zq)).conjugate()] + lam[at + 4:]
    e1, e2 = admits(rcm, lam, gp), admits(rcm, one_side, gp)
    out.append(("P5's quartet at eps = 1, N = 16", e1[0] and not e2[0],
                f"as stored {e1[1]}; its four right of the imaginary axis refused ({e2[1].split(': ', 2)[-1]})"))
    bq = gp[q]['b']
    moved = lambda d: lam[:at] + [zq, zq.conjugate(), -zq.conjugate() + d * bq, -zq + d * bq] + lam[at + 4:]
    m1, m2 = admits(rcm, moved(0.5), gp), admits(rcm, moved(2.0), gp)
    out.append(("P5's quartet with its left pair moved toward the axis", m1[0] and not m2[0],
                f"0.5 b_g {m1[1]}; 2 b_g refused ({m2[1].split(': ', 2)[-1]})"))
    return out


RECORD_CASES = (f"C3's triple at eps = 2, N = 16, {LINE_OUT:g} b_g off the real axis, refused, its fit kept with its failure",
                f"C3's triple at eps = 2, N = 16, {LINE_IN:g} b_g off the real axis, admitted, its fit kept with its admission",
                "C3's triple with one eigenvalue missing, refused, the group not identified and each measure absent with why",
                "P5 as stored, admitted, its quartet's split absent and its imaginary groups' mirror absent, each with why",
                f"C2a's first imaginary pair {LINE_IN:g} b_g off its axis, admitted, its split measured in b_g")


def kept_spectrum(rcm, lam, groups):
    """readcore.admit_kept on a fit holding lam: (admitted, the one entry it kept, or None)."""
    fits = []
    try:
        rcm.admit_kept(FitStandIn(lam), groups, rcm.SLOW_RADIUS, fits, 'full')
        ok = True
    except rcm.Admission:
        ok = False
    return ok, (fits[0] if len(fits) == 1 else None)


def record_cases(rcm):
    """The record on planted fits (M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED): (name, ok, detail) for each of
    RECORD_CASES."""
    out = []
    near = lambda x, v: x is not None and abs(x - v) <= 1e-9  # noqa: E731
    g3, split = triple(2.0)
    for name, e, admitted in ((RECORD_CASES[0], LINE_OUT, False), (RECORD_CASES[1], LINE_IN, True)):
        ok, k = kept_spectrum(rcm, split(e), g3)
        g = k['groups'][0] if k else {}
        out.append((name, k is not None and ok == admitted and k['fitted'] and k['admission']['ok'] == admitted
                    and (k['admission']['why'] is None) == admitted
                    and k['eigenvalues'] == [[float(z.real), float(z.imag)] for z in np.asarray(split(e), dtype=complex)]
                    and k['admitted'] == list(range(6)) and g['identified'] and g['count'] == 6 and near(g['split']['in_b_g'], e)
                    and near(g['spread']['in_b_g'], 0.0) and near(g['mirror']['in_b_g'], 0.0),
                    f"kept {k['admission'] if k else None}; split {g.get('split')}"))
    ok, k = kept_spectrum(rcm, split(LINE_IN)[:5], g3)
    g = k['groups'][0] if k else {}
    why = 'not identified: 5 admitted eigenvalues lie nearest it, against 6'
    out.append((RECORD_CASES[2], k is not None and not ok and not k['admission']['ok'] and g['count'] == 5 and not g['identified']
                and all(g[m] == dict(value=None, in_b_g=None, why=why) for m in ('split', 'spread', 'mirror')),
                f"kept {k['admission'] if k else None}"))
    gp = stored_with_b('P5', 16, 1.0)
    q = [j for j, g in enumerate(gp) if g['cls'] == 'complex']
    im = [j for j, g in enumerate(gp) if g['cls'] == 'imag']
    ok, k = kept_spectrum(rcm, exact(gp), gp)
    gs = k['groups'] if k else []
    out.append((RECORD_CASES[3], k is not None and ok and len(q) == 1 and im and len(gs) == len(gp) and all(g['identified'] for g in gs)
                and gs[q[0]]['split']['why'] == 'a quartet lies off both axes, so it has no axis to be split from'
                and near(gs[q[0]]['mirror']['in_b_g'], 0.0) and near(gs[q[0]]['spread']['in_b_g'], 0.0)
                and all(gs[i]['mirror']['why'] == "the mode admission's mirror is at a real group or a quartet, not an imaginary one"
                        and near(gs[i]['split']['in_b_g'], 0.0) for i in im),
                f"{[g['cls'] for g in gp]}; the quartet's split: {gs[q[0]]['split']['why'] if gs and q else None}"))
    ga = stored_with_b('C2a', 16, 1.0)
    base = exact(ga)
    ok, k = kept_spectrum(rcm, [base[0] + LINE_IN * ga[0]['b'], base[1] + LINE_IN * ga[0]['b']] + base[2:], ga)
    g = k['groups'][0] if k else {}
    out.append((RECORD_CASES[4], k is not None and ok and near(g['split']['in_b_g'], LINE_IN) and g['mirror']['value'] is None,
                f"split {g.get('split')}"))
    return out


class SlotStandIn:
    """What member.directions reads of a slot: its size, its lowest level, and one charge, the phase's."""

    def __init__(self, mq):
        Z, I = np.zeros((mq, mq)), np.eye(mq)
        self.B = types.SimpleNamespace(m=mq)
        self.low = np.ones(mq, dtype=bool)
        self.D = types.SimpleNamespace(D={'u1': np.block([[Z, -I], [I, Z]])})


def basis_cases(mbm):
    """The directions' target basis on a synthetic record: (name, ok, detail) for each case."""
    rng = np.random.default_rng([SEED, 1000])
    groups = [dict(c=complex(0.03, 0), cls='real', size=1, neg=None), dict(c=complex(0, 0.05), cls='imag', size=1, neg=0),
              dict(c=complex(0.02, 0.04), cls='complex', size=1, neg=None)] + \
             [dict(c=complex(0, w), cls='imag', size=1, neg=0) for w in (3.0, 5.0, 7.0)]
    sysm = System(groups, 2, rng)
    A = sysm.J @ sysm.B
    lamv, V = np.linalg.eig(A)
    planted = dict(real=[0.03, -0.03], imag=[0.05j, -0.05j], quartet=[0.02 + 0.04j, 0.02 - 0.04j, -0.02 + 0.04j, -0.02 - 0.04j])
    idx = {k: [int(np.argmin(np.abs(lamv - z))) for z in zs] for k, zs in planted.items()}
    every = idx['real'] + idx['imag'] + idx['quartet']
    rec = dict(A=A, r=dict(V=V, lam=lamv, V0=sysm.V0))
    Pt = sysm.Qt @ sysm.Qt.T                                   # the target eigenspaces, from the system's own coordinates
    out = []
    Qt = mbm.target_basis(rec, every)
    out.append(('the basis spans exactly the target eigenspaces', Qt.shape[1] == len(every) and np.linalg.norm(Qt @ Qt.T - Pt) <= 1e-8,
                f"{Qt.shape[1]} columns for {len(every)} eigenvalues, its projector {np.linalg.norm(Qt @ Qt.T - Pt):.0e} from the targets'"))
    re0 = float(np.abs(V[:, idx['real']].imag).max())
    conj = float(np.abs(V[:, idx['imag'][0]] - V[:, idx['imag'][1]].conj()).max())
    u = rng.normal(size=A.shape[0])
    u -= Pt @ u
    part = float(np.linalg.norm(Qt.T @ u) / np.linalg.norm(u))
    out.append(('a real group, a conjugate pair, and a direction outside', re0 == 0.0 and conj == 0.0 and part <= 1e-8,
                f"the real group's imaginary columns {re0:g}, the pair's eigenvectors conjugate to {conj:g}; a direction outside the "
                f"targets has {part:.0e} of its norm in the basis"))
    proj = lambda M: (lambda Qm: Qm @ Qm.T)(np.linalg.qr(M)[0])
    d = sysm.nd
    r0, e0, q0, q1 = int(sysm.rea[0][0]), int(sysm.ell[0][0]), int(sysm.qua[0][0]), int(sysm.qua[1][0])
    Pi = proj(sysm.S[:, [e0, d + e0]])                         # the imaginary pair's plane
    Q1 = mbm.target_basis(rec, [idx['imag'][0]])
    out.append(("a conjugate pair's representative alone", Q1.shape[1] == 2 and np.linalg.norm(Q1 @ Q1.T - Pi) <= 1e-8,
                f"{Q1.shape[1]} columns, its projector {np.linalg.norm(Q1 @ Q1.T - Pi):.0e} from the pair's whole plane"))
    reps = [idx['real'][0], idx['imag'][0], idx['quartet'][0]]  # each group's representative cluster, as a record passes it
    Pr = proj(sysm.S[:, [r0, e0, d + e0, q0, q1]])              # their span, closed under conjugation
    lam, mq = 49.0, A.shape[0] // 4
    c0 = rng.normal(size=mq) + 1j * rng.normal(size=mq)
    c0 /= np.linalg.norm(c0)
    dirs = mbm.directions(SlotStandIn(mq), rec, c0, lam, reps, 2, rng)
    share, _ = mbm.excitation(rec, dirs, lam, [dict(idx=[j]) for j in reps])
    w = math.sqrt(lam)
    true = []
    for dc, dv in dirs:
        x = np.concatenate([np.concatenate([dc.real, dc.imag]), np.concatenate([(dv - 1j * w * dc).real, (dv - 1j * w * dc).imag])])
        true.append(float(np.linalg.norm(Pr @ x) ** 2 / np.linalg.norm(x) ** 2))
    diff = max(abs(a - t) for a, t in zip(share, true))
    out.append(('the share excitation reports', diff <= 1e-8,
                f"{', '.join(f'{x:.3f}' for x in share)}, the directions' own within {diff:.0e}"))
    return out


def mutated(mod, old, new, name, tmp):
    """A copy of mod's source with old replaced by new once, loaded as its own module, the import path restored after."""
    src = open(mod.__file__, encoding='utf-8').read()
    assert src.count(old) == 1, old[:60]
    path = os.path.join(tmp, name + '.py')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(src.replace(old, new))
    saved = list(sys.path)
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
    finally:
        sys.path[:] = saved
    return m


PART_ARMS = [   # (what, module, old, new, cases, the cases it must turn red, exactly, or None for any)
    ('the pairs and quartets left out of the admission', rc, '        why = pairs(fit.lam[members[i]], g)\n',
     '        why = None\n', pairs_cases, None),
    ("the class line at a tenth of b_g, M8.20's", rc, "    line = CLASS_LINE * g['b']\n", "    line = 0.1 * g['b']\n",
     pairs_cases, set(LINE_CASES)),
    ('the mirror pairing left out', rc, '    if best > b:\n', '    if False:\n', pairs_cases, None),
    ('the mirror line at a tenth of b_g', rc, '    if best > b:\n', '    if best > 0.1 * b:\n', pairs_cases, None),
    ("the refused fit's spectrum not kept", rc,
     '        fits.append(dict(fit=name, fitted=True, admission=dict(ok=False, why=str(e)), **spectrum(fit, stored, radius)))\n',
     '', record_cases, {RECORD_CASES[0], RECORD_CASES[2]}),
    ("a real group's split measured off the imaginary axis", rc, 'split=m(np.abs(im).max())', 'split=m(np.abs(re).max())',
     record_cases, {RECORD_CASES[0], RECORD_CASES[1]}),
    ('the target basis by an unpivoted QR', mb, '    return np.linalg.svd(np.hstack([V.real, V.imag]), full_matrices=False)[0][:, :len(full)]\n',
     '    return np.linalg.qr(np.hstack([V.real, V.imag]))[0]\n', basis_cases, None),
    ('the indices not closed under conjugation', mb,
     '    full = sorted({int(j) for j in idx} | {int(k) for j in idx if lam[j].imag != 0 for k in np.flatnonzero(lam == np.conj(lam[j]))})\n',
     '    full = sorted({int(j) for j in idx})\n', basis_cases, None)]


def parts(c):
    for part, cases in (('the admission', pairs_cases(rc)), ('the record', record_cases(rc)), ('the target basis', basis_cases(mb))):
        for name, ok, det in cases:
            c(f'{part}: {name}', ok, det)
    with tempfile.TemporaryDirectory() as tmp:
        for j, (what, mod, old, new, cases, expect) in enumerate(PART_ARMS):
            red = [name for name, ok, _ in cases(mutated(mod, old, new, f'{mod.__name__}_arm{j}', tmp)) if not ok]
            hit = bool(red) if expect is None else set(red) == expect
            c(f'arm refused: {what}', hit, f"{len(red)} red: {'; '.join(red) if red else 'none'}"
              + ('' if expect is None else f'; {len(expect)} expected, exactly these'))


def main(argv):
    reads = ld.reads()
    pick = [int(a) for a in argv] or list(range(len(reads)))
    print(f'seed {SEED}; {len(pick)} of the {len(reads)} reads', flush=True)
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)
    parts(c)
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
