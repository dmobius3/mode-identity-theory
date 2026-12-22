"""The order g^2 term of E_Q - E_triv: three-vacua-one-loop.md, section V (checks Y20 to Y23; three_vacua_light_modes.py
holds Y17 to Y19 and supplies the one-loop operators and the nine-mode problem).

Setting as three-vacua-one-loop.md: pure SU(2) Yang-Mills on R x S^3/Gamma, radius R, instanton action 8 pi^2/g^2 on S^3.
Units R = 1, f = |Gamma| g^2/(2 pi^2), which is 60 g^2/pi^2 for 2I. The groups 2T and 2O serve as tests.

Method. Second-order perturbation theory about each flat connection in the Coulomb-gauge (Christ-Lee) Hamiltonian. Modes
on S^3 carry (l; k): transverse ones have k = l - 1, curl -2l, or k = l + 1, curl 2l + 2; scalars have k = l, -Laplacian
4l(l + 1). Gamma acts on the l side. About Q the l of a mode is that of the scalar function (l') coupled to the spin 1 of
su(2). In units of f, with w = |curl| and L = 4l(l + 1),
    E = -(1/48) sum P (q1 + q2 + q3)^2/(w1 w2 w3 (w1 + w2 + w3))        cubic term at second order (q = curl)
        + (1/16) sum P/(w1 w2)                                          quartic term (third line: any mode)
        + (1/16) sum T (w1 - w2)^2/(w1 w2 L3)                           Coulomb term
        - (1/4) sum T/L3  (line 2 longitudinal)                         second derivative of ln J
    P = 6 prod(2l + 1)(2k + 1) {9j}^2 r,   T = prod(2l + 1)(2k1 + 1)(2k2 + 1) {6j}^2 r,
with J the gauge-fixing determinant and r the color and Gamma factor. About Q the one mode of frequency 2 also has
tadpoles, from the quartic and cubic terms, and (1/8)(d ln J)^2.

Regulator. A transverse line carries h(w/lam), a scalar line s(sqrt(L)/lam). Four choices: h = s = (1 + a x^2) exp(-x^2)
with a = 0, 1/2 and -1/2, and h with a = 0, s with a = 1/2. This breaks gauge invariance, so the transverse modes need two
local counterterms, alpha w^2 + beta, the same for every Gamma and every flat connection once multiplied by |Gamma|. They
are fixed by frequency shifts, which are physical, against the same shifts in dimensional regularization (background
Feynman gauge). A term linear in lam is left, from the three constant gauge modes that the trivial vacuum has and Q does
not. By hand, from flat-space integrals with one line soft: the three scalar lines missing at the trivial vacuum give
+3 (hh/12 - hs/3 - hs/3), its three extra transverse lines -3 (-hs/3 - ss/6 + hh/12), where hh = int h^2 dx and so on.
In all, -hs + ss/2, times lam/|Gamma|, which is -(1/2) int h^2 dx for h = s.

Checks:
  Y20  exact tests. The couplings are complete: sum_l (2l + 1) r(l1, l2, l) = n(l1) n(l2). With only the nine light modes
       the energies are 0 at the trivial vacuum and -1/2 at Q, and the nine-mode problem solved on gauge-invariant
       functions, with no gauge fixing, gives the same. That tests the terms from J, which a Coulomb-gauge calculation can
       miss (hep-th/0608156, Appendix D). On RP^3 the connection Q is the trivial one in another gauge, and the two
       energies agree at every lam
  Y21  the counterterms are universal: 4 alpha + beta from the frequency-2 modes of the trivial vacuum and from that of Q,
       and alpha from the two light levels of Q, agree on 2T, 2O and 2I
  Y22  the answer, extrapolated to lam = infinity with each regulator, several fit forms and ranges. The spread is the
       quoted error. The linear term, left free, reproduces the value above for each regulator
  Y23  its effect on the crossover of Y19: what the nine-mode problem leaves out is added as a term k f |c|^2/12, which is 0
       at the trivial vacuum and k f at Q. Its shape in between is an assumption. A term of size 5 |k| f peaked at the top
       shows what another shape could do
Run: python3 -I -B three_vacua_two_loop.py [--arms]     (needs numpy and scipy; uses up to four processes, for a minute or more)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import three_vacua_light_modes as lm  # noqa: E402  (sets the thread limits first)
from functools import lru_cache  # noqa: E402
from math import log, pi, sqrt  # noqa: E402
from multiprocessing import get_context  # noqa: E402

import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.linalg import eigh_tridiagonal  # noqa: E402
from scipy.special import digamma  # noqa: E402

ORDER = {"T": 24, "O": 48, "I": 120}
AXES = {"I": (5, 2, np.arctan(2.) / 2), "O": (4, 3, np.arccos(1 / sqrt(3))), "T": (3, 2, np.arccos(1 / sqrt(3)))}
DEGREES = {"I": (6, 10, 15), "O": (4, 6, 9), "T": (3, 4, 6)}                     # invariants of the rotation groups
LMAX = {"T": 84, "O": 84, "I": 92}
SHAPES = {0: (0., 0.), 1: (.5, .5), 2: (-.5, -.5), 3: (0., .5)}                 # a on transverse and on scalar lines
WIDE = {"T": range(12, 27), "O": range(12, 27), "I": range(17, 30)}
SHORT = {"T": range(12, 25), "O": range(12, 25), "I": range(17, 28)}
CUTOFFS = {0: WIDE, 1: SHORT, 2: WIDE, 3: WIDE}
BETA2 = {0: 2 / 3, 1: 1., 2: 1 / 3, 3: 17 / 24}                                 # lam^2 term of beta |Gamma|, tested by Y21


def shape(x, a):
    return np.exp(-x * x) * (1 + a * x * x)


def cutoffs(cut, lam):
    a, b = SHAPES[cut]
    return lambda w: shape(w / lam, a), lambda w: shape(w / lam, b)


# ---- couplings ----------------------------------------------------------------------------------------------------------
def sixj1(a, b, c, cp, bp):
    """{a b c; 1 cp bp}, in closed form"""
    a, b, c, cp, bp = [np.array(x, float) for x in np.broadcast_arrays(a, b, c, cp, bp)]
    out = np.zeros(a.shape)
    tri = lambda x, y, z: (x + y >= z) & (y + z >= x) & (z + x >= y) & (x >= 0) & (y >= 0) & (z >= 0)
    ok = tri(a, b, c) & tri(a, cp, bp) & tri(b, bp, 1.) & tri(c, cp, 1.)

    def rows(f):
        b[f], c[f], cp[f], bp[f] = cp[f].copy(), bp[f].copy(), b[f].copy(), c[f].copy()

    def columns(f):
        b[f], c[f], cp[f], bp[f] = c[f].copy(), b[f].copy(), bp[f].copy(), cp[f].copy()
    for _ in range(2):                                          # bring cp to c - 1, or to cp = c and bp = b
        rows(ok & (cp > c))
        columns(ok & ((cp > c) | ((cp == c) & (bp < b))))
        columns(ok & (cp == c) & (bp > b))
    s = a + b + c
    sg = 1 - 2 * (np.round(s) % 2)
    D = lambda x: (2 * x - 1) * 2 * x * (2 * x + 1)
    for db in (-1, 0, 1):
        k = ok & (cp == c - 1) & (bp == b + db)
        A, B, C, S = a[k], b[k], c[k], s[k]
        num = {-1: S * (S + 1) * (S - 2 * A - 1) * (S - 2 * A), 0: 2 * (S + 1) * (S - 2 * A) * (S - 2 * B) * (S - 2 * C + 1),
               1: (S - 2 * B - 1) * (S - 2 * B) * (S - 2 * C + 1) * (S - 2 * C + 2)}[db]
        den = {-1: D(B), 0: 2 * B * (2 * B + 1) * (2 * B + 2), 1: D(B + 1)}[db] * D(C)
        out[k] = sg[k] * np.sqrt(num / den)
    k = ok & (cp == c) & (bp == b) & (b > 0) & (c > 0)
    A, B, C = a[k], b[k], c[k]
    out[k] = -sg[k] * 2 * (B * (B + 1) + C * (C + 1) - A * (A + 1)) / np.sqrt(
        2 * B * (2 * B + 1) * (2 * B + 2) * 2 * C * (2 * C + 1) * (2 * C + 2))
    return out


def ninej1(l1, l2, l3, k1, k2, k3):
    """{l1 l2 l3; 1 1 1; k1 k2 k3}"""
    return sum((2 * (np.asarray(k2) + d) + 1) * sixj1(k3, k2, k1, l1, k2 + d) * sixj1(l2, 1, k2, k2 + d, 1)
               * sixj1(l1, k2 + d, k3, l3, l2) for d in (-1, 0, 1))


def clebsch(j1, j2, M, defect=None):
    """<j1 m j2 M-m|J M>, columns J ascending, Condon-Shortley signs; eigenvectors of the coupled Casimir operator"""
    m = np.arange(max(-j1, M - j2), min(j1, M + j2) + 1)
    if len(m) == 1:
        return m, np.ones((1, 1))
    n = M - m
    d = j1 * (j1 + 1) + j2 * (j2 + 1) + 2. * m * n
    lam, U = eigh_tridiagonal(d, np.sqrt((j1 * (j1 + 1) - m[:-1] * (m[:-1] + 1.)) * (j2 * (j2 + 1) - n[:-1] * (n[:-1] - 1.))))
    if defect == "sign":
        return m, U * np.sign(U[-1])
    # the last component is positive, but can be below rounding: take the last one that is not. The tail beyond it is
    # classically forbidden, so its signs are constant (eigenvalue above the diagonal) or alternate (below)
    last = len(m) - 1 - np.argmax((np.abs(U) > 1e-10)[::-1], 0)
    tail = np.where((last == len(m) - 1) | (lam > d[-1]), 1., (-1.) ** (len(m) - 1 - last))
    return m, U * np.sign(U[last, np.arange(len(m))]) * tail


@lru_cache(None)
def count(G, l):
    """number of G-invariant vectors of integer spin l; for RP^3 every vector is invariant"""
    if l < 0:
        return 0
    if G == "RP3":
        return 2 * l + 1
    p, q, s = DEGREES[G]
    c = lambda L: sum(1 for a in range(L // p + 1) if (L - p * a) % q == 0) if L >= 0 else 0
    return c(l) + c(l - s)


@lru_cache(None)
def invariant_vectors(G, l):
    n1, n2, th = AXES[G]
    m = np.arange(-l, l + 1)
    p = np.sqrt(l * (l + 1) - m[:-1] * (m[:-1] + 1.))
    w, U = np.linalg.eigh(np.cos(th) * np.diag(m * 1.) + np.sin(th) * (np.diag(p / 2, 1) + np.diag(p / 2, -1)))
    P = U[:, np.abs(np.round(w)).astype(int) % n2 == 0]
    sel = np.where(m % n1 == 0)[0]
    v, X = np.linalg.eigh((P @ P.T)[np.ix_(sel, sel)])
    k = v > 1 - 1e-8
    assert k.sum() == count(G, l)
    out = np.zeros((2 * l + 1, k.sum()))
    out[sel] = X[:, k]
    return out


def coupling_rows(job):
    """r(l1, l2, l) = sum over invariant vectors |3j . v1 v2 v3|^2 for the given l1 <= l2 <= l"""
    G, ones, defect = job
    top, n1, out = LMAX[G], AXES[G][0], []
    for l1 in ones:
        v1 = invariant_vectors(G, l1)
        for l2 in range(l1, top + 1):
            ls = [l for l in range(l2, min(l1 + l2, top) + 1) if count(G, l)]
            if defect == "sign":
                ls = [l for l in range(l2 - l1, min(l1 + l2, top) + 1) if count(G, l)]
            if not count(G, l2) or not ls:
                continue
            v2, acc = invariant_vectors(G, l2), {l: 0. for l in ls}
            for M in range(-ls[-1], ls[-1] + 1):
                if M % n1:
                    continue
                m, U = clebsch(l1, l2, M, defect)
                B = np.tensordot(U.T, v1[m + l1][:, :, None] * v2[M - m + l2][:, None, :], 1)
                for l in ls:
                    if l >= abs(M):
                        acc[l] = acc[l] + B[l - max(abs(M), l2 - l1)][:, :, None] * invariant_vectors(G, l)[M + l] / sqrt(2 * l + 1)
            out += [(l1, l2, l, (acc[l] ** 2).sum()) for l in ls]
    return out


def table(G, rows):
    n = (LMAX[G] if G in LMAX else 12) + 1
    r = np.zeros((n,) * 3)
    for a, b, c, v in rows:
        for p in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
            r[p] = v
    return r


def completeness(G, r):
    w = 2 * np.arange(len(r)) + 1.
    return max(abs((w * r[a, b]).sum() - count(G, a) * count(G, b)) for a in range(len(r)) for b in range(a, len(r) - a))


# ---- second-order perturbation theory about one flat connection ---------------------------------------------------------
def spin_color(l, lp, k):
    """expectation value that couples the frequency-2 mode of Q to a mode (l; k) built on the function l'"""
    return (l * (l + 1) + 2 - lp * (lp + 1)) / (2. * l * (l + 1)) * (k * (k + 1) - l * (l + 1) - 2) / 2


class Sector:
    """rho = 'triv' or 'Q'; light = True keeps only the nine light modes; soft = True keeps l1 = 0 (trivial vacuum)"""
    def __init__(s, G, rho, r=None, top=None, light=False, soft=False):
        s.G, s.rho, s.light = G, rho, light
        s.top = top = top or len(r) - 1
        if soft:
            l = np.array([x for x in range(1, top + 1) if count(G, x)])
            a, b, c, R = 0 * l, l, l, 6 * np.array([count(G, x) / (2 * x + 1.) for x in l])
        else:
            l = np.arange(top + 1)
            a, b, c = [x.ravel() for x in np.meshgrid(l, l, l, indexing="ij")]
            if light:
                k = (a == light - 1) & (b == light - 1) & (c == light - 1)
            else:
                k = (c >= abs(a - b)) & (c <= a + b)
            a, b, c = a[k], b[k], c[k]
            if rho == "triv":
                R = 6 * r[a, b, c]
            else:
                R = np.zeros(len(a))
                for d in np.ndindex(3, 3, 3):
                    x, y, z = a + d[0] - 1, b + d[1] - 1, c + d[2] - 1
                    g = (np.minimum(np.minimum(x, y), z) >= 0) & (np.maximum(np.maximum(x, y), z) <= top)
                    g[g] &= r[x[g], y[g], z[g]] > 1e-14
                    X = [u[g] for u in (a, b, c, x, y, z)]
                    if len(X[0]):
                        R[g] += 6 * (2 * X[3] + 1) * (2 * X[4] + 1) * (2 * X[5] + 1) * ninej1(*X) ** 2 * r[X[3], X[4], X[5]]
            k = R > 1e-13
            a, b, c, R = a[k], b[k], c[k], R[k]
        dim, s.P, s.T, s.J = (2. * a + 1) * (2 * b + 1) * (2 * c + 1) * R, [], [], []
        lines = lambda l: ((l - 1, -2. * l), (l + 1, 2. * l + 2))
        good = lambda l, k: (k >= 0) & (l + k >= 1)
        for k1, q1 in lines(a):
            for k2, q2 in lines(b):
                for k3, q3 in lines(c) + ((c, None),):
                    i = np.where(good(a, k1) & good(b, k2) & good(c, k3))[0]
                    P = 6 * dim[i] * (2 * k1[i] + 1) * (2 * k2[i] + 1) * (2 * k3[i] + 1) * ninej1(a[i], b[i], c[i], k1[i], k2[i], k3[i]) ** 2
                    i, P = i[P > 1e-13], P[P > 1e-13]
                    s.P.append((P, a[i], k1[i], q1[i], q2[i], None if q3 is None else q3[i]))
                i = np.where(good(a, k1) & good(b, k2) & (c > 0))[0]
                s.T.append((dim[i] * (2 * k1[i] + 1) * (2 * k2[i] + 1) * sixj1(c[i], k1[i], k2[i], b[i], a[i]) ** 2,
                            a[i], k1[i], q1[i], q2[i], 4. * c[i] * (c[i] + 1)))
            i = np.where(good(a, k1) & (b > 0) & (c > 0))[0]
            s.J.append((dim[i] * (2 * k1[i] + 1) * (2 * b[i] + 1) * sixj1(c[i], k1[i], b[i], b[i], a[i]) ** 2,
                        q1[i], 4. * b[i] * (b[i] + 1), 4. * c[i] * (c[i] + 1)))

    def levels(s):
        """transverse levels (l, k, curl, number of invariant vectors)"""
        for l in range(s.top + 1):
            m = 3 * count(s.G, l) if s.rho == "triv" else sum(count(s.G, l + d) for d in (-1, 0, 1) if l or d == 1)
            for k, q in ((l - 1, -2 * l), (l + 1, 2 * l + 2)):
                if m and k >= 0 and l + k >= 1:
                    yield l, k, q, m

    def tadpole(s, h, num):
        pairs = ((1, 0),) if s.light else ((l, l + d) for l in range(1, s.top + 1) for d in (-1, 0, 1))
        return -sum(count(s.G, lp) * (2 * k + 1) * spin_color(l, lp, k) * num(q) / (2 * abs(q)) * h(abs(q))
                    for l, lp in pairs if count(s.G, lp) for k, q in ((l - 1, -2 * l), (l + 1, 2 * l + 2))) / sqrt(3)

    def slope_ln_j(s, h):
        """derivative of ln J along c = x 1 at Q"""
        pairs = ((1, 0),) if s.light else ((l, l + d) for l in range(1, s.top + 1) for d in (-1, 0, 1))
        return -sum(count(s.G, lp) * (2 * l + 1) * (l * (l + 1) + 2 - lp * (lp + 1)) / (4. * l * (l + 1)) * h(sqrt(4. * l * (l + 1)))
                    for l, lp in pairs)

    def energy(s, h, hs):
        """cubic, quartic, Coulomb, ln J'' and, at Q, tadpoles and (ln J')^2/8"""
        e = np.zeros(6)
        for P, _, _, q1, q2, q3 in s.P:
            w1, w2 = abs(q1), abs(q2)
            e[1] += np.sum(P * h(w1) * h(w2) / (w1 * w2)) / 16
            if q3 is not None:
                w3 = abs(q3)
                e[0] -= np.sum(P * (q1 + q2 + q3) ** 2 * h(w1) * h(w2) * h(w3) / (w1 * w2 * w3 * (w1 + w2 + w3))) / 48
        for T, _, _, q1, q2, L in s.T:
            w1, w2 = abs(q1), abs(q2)
            e[2] += np.sum(T * (w1 - w2) ** 2 * h(w1) * h(w2) * hs(np.sqrt(L)) / (w1 * w2 * L)) / 16
        for T, q1, L2, L in s.J:
            e[3] -= np.sum(T * h(abs(q1)) * hs(np.sqrt(L)) * hs(np.sqrt(L2)) / L) / 4
        if s.rho == "Q":
            X, Y = s.tadpole(h, lambda q: 1.), s.tadpole(h, lambda q: -2 + 2. * q)
            e[4], e[5] = X * X / 8 - Y * Y / 32 * h(2.), s.slope_ln_j(hs) ** 2 / 24 * h(2.)
        return e

    def shift(s, l, k, h, hs):
        """shift of the energy of one quantum in the level (l; k)"""
        q = -2. * l if k == l - 1 else 2. * l + 2
        w, self_energy, coulomb = abs(q), 0., 0.
        n = (2 * k + 1) * next(m for L, K, _, m in s.levels() if (L, K) == (l, k))
        for P, a, k1, _, q2, q3 in s.P:
            j = (a == l) & (k1 == k)
            P, q2 = P[j], q2[j]
            w2 = abs(q2)
            self_energy += np.sum(P * h(w2) / (2 * w2))
            if q3 is not None:
                w3 = abs(q3[j])
                self_energy -= .5 * np.sum(P * (q + q2 + q3[j]) ** 2 * h(w2) * h(w3) * (w2 + w3) / (2 * w2 * w3 * ((w2 + w3) ** 2 - w * w)))
        for T, a, k1, _, q2, L in s.T:
            j = (a == l) & (k1 == k)
            w2 = abs(q2[j])
            coulomb += np.sum(T[j] * (w2 ** 2 + w * w) * h(w2) * hs(np.sqrt(L[j])) / (w2 * w * L[j])) / 4
        if s.rho == "Q":
            X, Y = s.tadpole(h, lambda q: 1.), s.tadpole(h, lambda q: -2 + 2. * q)
            E = -sum(count(s.G, l + d) * (2 * k + 1) * spin_color(l, l + d, k) for d in (-1, 0, 1)) / sqrt(3)
            self_energy += .5 * E * X - (-2 + 2 * q) * E * Y / 8
        return (self_energy / (2 * w) + coulomb) / n


def scan(job):
    """regulated sums at each lam, for each regulator: shifts of the two light levels of Q, sum w h and sum h/w over the levels
    (Q minus trivial), and the energies"""
    G, r = job
    Q, T, out = Sector(G, "Q", r), Sector(G, "triv", r), {cut: [] for cut in SHAPES}
    for cut in out:
        for lam in CUTOFFS[cut][G]:
            h, hs = cutoffs(cut, lam)
            sums = [[sum(n * (2 * k + 1) * h(abs(q)) * abs(float(q)) ** p for _, k, q, n in s.levels()) for p in (1, -1)] for s in (Q, T)]
            out[cut].append([lam, Q.shift(1, 0, h, hs), Q.shift(1, 2, h, hs)] + list(np.subtract(*sums))
                            + list(Q.energy(h, hs)) + list(T.energy(h, hs)))
    return {cut: np.array(v, float) for cut, v in out.items()}


# ---- the same shifts in dimensional regularization ----------------------------------------------------------------------
def dimreg(job):
    """at Q: the frequency-2 mode and the frequency-4 quintet; at the trivial vacuum: the heavy loops on the nine modes"""
    G, defect = job
    P, H, n0 = ORDER[G] // 4, lm.hurwitz, (41, 45, 49, 53, 57)
    rest = [((2 * r + 1) / (2 * P), count(G, r)) for r in range(P)]             # l = P N + r, multiplicity N + n(r)
    S = {q: sum((2. * P) ** (2 - 2 * q) * (H(2 * q - 3, 1 + a) + (n - a) * H(2 * q - 2, 1 + a)) for a, n in rest)
         for q in range(lm.ORDER + 1) if q != 2}
    F = sum((2. * P) ** -2 * (-digamma(1 + a) - log(2 * P) + (n - a) * H(2, 1 + a)) for a, n in rest)
    tail, terms = (S, F, 1 / (4. * P)), [(2 * l + 1, count(G, l)) for l in range(P) if count(G, l)]
    pair = lambda p, r, q: np.add.outer(p, r) / (2 * np.outer(p, r) * (np.add.outer(p, r) ** 2 + q))

    def loops(n, x, d, q):
        """one block's part of the self-energy that is not in the potential or its kinetic term"""
        a, b, g1, w1, m = lm.block_data(n, x, d)
        at = lambda q: -.5 * np.sum(w1 * pair(b, b, q)) + .5 * np.sum(g1 * pair(a, a, q)) - 4 * q * np.sum(m * pair(b, a, q))
        return at(q) - at(0.) - 2 * q * lm.kinetic_block(n, x, d).sum()

    def fitted(y, powers):
        return np.linalg.solve(np.array([[n ** -float(p) for p in powers] for n in n0]), y)

    def frequency_shift(x0, e, w, terms, slope, cubic):
        V = lambda t: lm.loop_energy(tuple(x0 + t * e), terms, tail)[0]
        second = (-V(.04) + 16 * V(.02) - 30 * V(0.) + 16 * V(-.02) - V(-.04)) / (12 * .02 ** 2)
        y = np.array([lm.kinetic_block(n, x0, e) for n in n0])
        c = [fitted(y[:, i], (2, 4, 6, 8, 10)) for i in (0, 1)]
        cr = fitted(np.array([loops(n, x0, e, -w * w) for n in n0]), (4, 6, 8, 10, 12))
        K = sum(m * lm.kinetic_block(n, x0, e).sum() for n, m in terms)
        rem = sum(m * loops(n, x0, e, -w * w) for n, m in terms)
        for a, n in rest:
            A, d = 1 + a, n - a
            K += sum(c[i][0] * (2. * P) ** -2 * (-digamma(A) - log(2 * P) + d * H(2, A) + .5 * digamma(z)) for i, z in ((0, 1.5), (1, 2.5)))
            K += sum(c[i][j] * (2. * P) ** -(2 * j + 2) * (H(2 * j + 1, A) + d * H(2 * j + 2, A)) for i in (0, 1) for j in range(1, 5))
            rem += sum(cr[j] * (2. * P) ** -(2 * j + 4) * (H(2 * j + 3, A) + d * H(2 * j + 4, A)) for j in range(5))
        return (second - 2 * w * w * K * (0 if defect == "kinetic" else 1) + rem - cubic * slope / 4) / (2 * w)

    q, s, t = np.full(3, -2.), np.full(3, -1 / sqrt(3)), .02
    U = lambda u: lm.loop_energy(tuple(q + u * s), terms, tail)[0]
    slope = (8 * (U(t) - U(-t)) - U(2 * t) + U(-2 * t)) / (12 * t)
    out = []
    for e, w in ((s, 2.), (np.array([1., -1, 0]) / sqrt(2), 4.)):
        C = lambda u, v: lm.v_cl(q + .01 * (u * e + v * s))
        cubic = (C(1, 1) + C(-1, 1) - 2 * C(0, 1) - C(1, -1) - C(-1, -1) + 2 * C(0, -1)) / (2 * .01 ** 3)
        out.append(frequency_shift(q, e, w, terms, slope, cubic))
    return out + [frequency_shift(np.zeros(3), np.array([1., 0, 0]), 2., terms[1:], 0., 0.)]


# ---- extrapolation ------------------------------------------------------------------------------------------------------
EVEN = ((-2, 0), (-2, 1), (-4, 0), (-4, 1), (-6, 0))           # powers of lam, with or without log(lam)


def lsq(rows, y):
    A = np.array(rows, float)
    s = np.abs(A).max(0)
    c = np.linalg.lstsq(A / s, np.array(y), rcond=None)[0]
    return c / s, np.abs(A / s @ c - y).max()


def even(l, n):
    return [l ** p * log(l) ** e for p, e in EVEN[:n]]


def linear_term(cut, defect=None):
    a, b = SHAPES[cut]
    if defect == "soft":
        b = a
    return quad(lambda x: shape(x, b) * (shape(x, b) / 2 - shape(x, a)), 0, 12)[0]


def counterterms(D, cut, shifts):
    """(4 alpha + beta)|Gamma| from the trivial vacuum's nine modes and from Q's frequency-2 mode, alpha |Gamma| from Q"""
    out = {}
    for G in ORDER:
        s, n, lams = Sector(G, "triv", top=330, soft=True), ORDER[G], (30, 34, 38, 42, 46, 50, 55, 60, 65, 70)
        y = [4 * n * (s.shift(0, 1, *cutoffs(cut, x)) - shifts[G][2]) for x in lams]
        c = lsq([[x ** 2, 1.] + even(x, 4) for x in lams], y)[0]
        d = D[G, cut]
        l = d[:, 0]
        y2, y4 = (4 * n * (d[:, 1] - shifts[G][0]) - BETA2[cut] * l ** 2, 8 * n * (d[:, 2] - shifts[G][1]) - BETA2[cut] * l ** 2)
        rows = [[1.] + even(x, 5) for x in l]
        out[G] = c[1], lsq(rows, y2)[0][0], lsq(rows, (y4 - y2) / 12)[0][0], c[0]
    return out


def extrapolate(D, con, cuts, low, odd, ev, weight, groups="TOI", free=False):
    """one energy per group, shared by the cutoffs; odd powers of lam shared by the groups; even powers separate"""
    ng, nf = len(groups), odd + free
    rows, y = [], []
    for i, cut in enumerate(cuts):
        s4, al = con[cut]["T"][0], con[cut]["T"][2]
        for g, G in enumerate(groups):
            for d in D[G, cut]:
                lam, n = d[0], ORDER[G]
                if lam < low[G]:
                    continue
                v = weight @ d[5:11] - weight @ d[11:17] - (al * d[3] + (BETA2[cut] * lam ** 2 + s4 - 4 * al) * d[4]) / (4 * n)
                row = np.zeros(ng + len(cuts) * (nf + ng * ev))
                row[g], o = 1., ng + i * (nf + ng * ev)
                row[o:o + nf] = [lam / n] * free + [lam ** -(2 * k + 1.) / n for k in range(odd)]
                row[o + nf + g * ev:o + nf + (g + 1) * ev] = even(lam, ev)
                rows.append(row)
                y.append(v - (0 if free else linear_term(cut) * lam / n))
    c, res = lsq(rows, y)
    return c, res


# ---- the checks ---------------------------------------------------------------------------------------------------------
@lru_cache(None)
def data():
    ctx = get_context("spawn")
    with ctx.Pool(min(4, os.cpu_count() or 1)) as pool:
        dr = {G: pool.apply_async(dimreg, ((G, None),)) for G in ORDER}
        jobs = [(G, [l for l in range(i, LMAX[G] + 1, 6) if count(G, l)], None) for G in ORDER for i in range(6)]
        rows = pool.map(coupling_rows, jobs, chunksize=1)
        r = {G: table(G, [x for j, y in zip(jobs, rows) if j[0] == G for x in y]) for G in ORDER}
        done = pool.map(scan, [(G, r[G]) for G in "IOT"], chunksize=1)
        D = {(G, cut): v for G, d in zip("IOT", done) for cut, v in d.items()}
        return r, D, {G: v.get() for G, v in dr.items()}


@lru_cache(None)
def constants():
    _, D, shifts = data()
    return {cut: counterterms(D, cut, shifts) for cut in SHAPES}


def y20(defect, out):
    r = data()[0]
    if defect == "sign":
        rows = coupling_rows(("T", (42,), "sign"))
        comp = abs(sum((2 * l + 1) * v for _, b, l, v in rows if b == 42) - count("T", 42) ** 2)
    else:
        comp = max(completeness(G, r[G]) for G in ORDER)
    one = lambda w: 1.
    w = np.array([1, 1, 1, 0 if defect == "ghost" else 1, 1, 0 if defect == "jacobian" else 1.])
    slopes = [w @ Sector("I", rho, r["I"], top=3, light=l + 1).energy(one, one) for rho, l in (("triv", 0), ("Q", 1))]
    fs, tree = np.array([.01, .02, .03, .04]), [(p, 0.) for p, _ in lm.v1_fit()[0]]
    free = [np.polyfit(fs, [lm.well(c, f, d, tree) for f in fs], 3)[2] for c, d in (("triv", 10), ("Q", 8))]
    g = np.arange(17)
    a, b, c = np.meshgrid(g, g, g, indexing="ij")
    pair = [Sector("RP3", rho, ((c >= abs(a - b)) & (c <= a + b)) * 1.) for rho in ("Q", "triv")]
    diff = max(abs(np.subtract(*[s.energy(*cutoffs(0, lam)).sum() for s in pair])) for lam in (3., 4.))
    out(f"Y20 couplings complete to {'1e-10' if comp < 1e-10 else format(comp, '.1e')} on 2T, 2O, 2I; light modes only: "
        f"{slopes[0] + 0.:.10f} at the trivial vacuum, {slopes[1]:.10f} at Q"
        f" ({free[0] + 0.:.4f} and {free[1]:.4f} with no gauge fixing); RP^3: Q and the trivial vacuum agree to "
        f"{'1e-10' if diff < 1e-10 else format(diff, '.1e')}")
    return comp < 1e-10 and abs(slopes[0]) < 1e-10 and abs(slopes[1] + .5) < 1e-10 and diff < 1e-10 and abs(np.subtract(free, slopes)).max() < 1e-4


def y21(defect, out):
    con = constants()
    if defect == "kinetic":
        con = {0: counterterms(data()[1], 0, {G: dimreg((G, defect)) if G == "T" else v for G, v in data()[2].items()})}
    ok = True
    for cut in con:
        t, q, al, b2 = (np.array([con[cut][G][i] for G in ORDER]) for i in range(4))
        ok = ok and np.ptp(t) < 5e-4 and np.abs(q - t).max() < (5e-3 if cut == 0 else 2.5e-2) and np.ptp(al) < 2e-3 and np.abs(b2 - BETA2[cut]).max() < 1e-5
        out(f"Y21 regulator {cut + 1}: (4 alpha + beta)|Gamma| on 2T, 2O, 2I from the trivial vacuum " + ", ".join(f"{v:.3f}" for v in t)
            + "; from Q " + ", ".join(f"{v:.3f}" for v in q) + "; alpha |Gamma| " + ", ".join(f"{v:.3f}" for v in al)
            + f"; coefficient of lam^2: {b2[0]:.4f}")
    return ok


FORMS = [(cuts, lo, li, odd, ev) for cuts in ((0,), (1,), (0, 1), (2,), (3,)) for lo in (12, 14) for li in (17, 19) for odd, ev in ((1, 4), (2, 4), (2, 5))]


@lru_cache(None)
def answer(defect=None):
    D, w = data()[1], np.ones(6)
    if defect and defect != "soft":
        i, v = {"longitudinal": (3, 0.), "coulomb": (2, 2.), "cubic": (0, 1.01)}[defect]
        w[i] = v
    fit = lambda cuts, lo, li, odd, ev, **k: extrapolate(D, constants(), cuts, {"T": lo, "O": lo, "I": li}, odd, ev, w, **k)
    best, res = fit((0, 1), 14, 19, 1, 4)
    free = [fit((cut,), 14, 19, 1, 4, free=True)[0][3] for cut in SHAPES]
    return best[:3], np.array([fit(*f)[0][:3] for f in FORMS]), res, free


def y22(defect, out):
    best, every, res, free = answer(defect)
    lo, hi = every.min(0), every.max(0)
    out(f"Y22 order f of E_Q - E_triv on S^3/2I: {best[2]:.4f}, from {lo[2]:.4f} to {hi[2]:.4f} over {len(every)} fits "
        f"(2O: {best[1]:.3f}, {lo[1]:.3f} to {hi[1]:.3f}; 2T: {best[0]:.3f}, {lo[0]:.3f} to {hi[0]:.3f}); largest residual "
        f"{'under 1e-6' if res < 1e-6 else format(res, '.1e')}")
    part = {cuts: every[[f[0] == cuts for f in FORMS], 2] for cuts in dict.fromkeys(f[0] for f in FORMS)}
    out("   by regulator: " + "; ".join(f"{' and '.join(str(c + 1) for c in cuts)}: {v.min():.4f} to {v.max():.4f}" for cuts, v in part.items()))
    out("   linear term left free: " + ", ".join(f"{x:.3f}" for x in free) + "; by hand "
        + ", ".join(f"{linear_term(c):.3f}" for c in SHAPES))
    out(f"   in g^2: {best[2] * lm.F_PER_G2:.3f} g^2, from {lo[2] * lm.F_PER_G2:.3f} to {hi[2] * lm.F_PER_G2:.3f}")
    return (abs(best[2] - .1022) < 3e-4 and lo[2] > .0995 and hi[2] < .1049 and res < 1e-6
            and max(abs(x - linear_term(c, defect)) for c, x in enumerate(free)) < 4e-3)


def y23(defect, out):
    N, k = lm.model(2.0, 34), answer()[0][2] - .1076
    a, b = lm.crossings(N), lm.crossings(N, k=k)
    out(f"Y23 the nine-mode problem has 0.1076, so k = {k:.3f}; g^2 for weights 0.1 and 0.5 and for the top: "
        + ", ".join(f"{x:.3f}" for x in a) + " without k, " + ", ".join(f"{x:.3f}" for x in b) + " with k")
    peak = [np.subtract(lm.crossings(N, b=s * 5 * abs(k)), a) for s in (1, -1)]
    out("   a term of +5 |k| f or -5 |k| f peaked at the top moves them by "
        + " or ".join(", ".join(f"{x:+.3f}" for x in p) for p in peak))
    return max(abs(x - y) for x, y in zip(a, b)) < 3e-3


CHECKS = {"Y20": y20, "Y21": y21, "Y22": y22, "Y23": y23}
ARMS = [("sign", "Y20", "Clebsch-Gordan signs read from a component below rounding"),
        ("jacobian", "Y20", "(d ln J)^2 left out at Q"),
        ("ghost", "Y20", "the ln J'' term left out for the light modes"),
        ("kinetic", "Y21", "the one-loop kinetic term left out of the dimensionally regularized shifts on 2T"),
        ("longitudinal", "Y22", "the ln J'' term left out"),
        ("coulomb", "Y22", "the Coulomb term doubled"),
        ("cubic", "Y22", "the cubic term raised by one percent"),
        ("soft", "Y22", "the linear term of regulator 4 taken as if its scalar lines were cut like its transverse ones")]


def main(arms):
    flag = {k: fn(None, (lambda s: None) if arms else print) for k, fn in CHECKS.items()}
    if not arms:
        for k in flag:
            print(f"{k}: {'ok' if flag[k] else 'FAIL'}")
        print(f"{sum(map(bool, flag.values()))} of {len(flag)} checks ok")
        return all(flag.values())
    print(f"unplanted run: {sum(map(bool, flag.values()))} of {len(flag)} checks ok")
    if not all(flag.values()):
        print("the unplanted run is not green, so no arm is counted")
        return False
    red = 0
    for d, target, why in ARMS:
        fired = not CHECKS[target](d, lambda s: None)
        red += fired
        print(f"arm {d}: {target} {'red' if fired else 'NOT RED'} ({why})")
    print(f"{red} of {len(ARMS)} arms red for their named reason")
    return red == len(ARMS)


if __name__ == "__main__":
    sys.exit(0 if main("--arms" in sys.argv) else 1)
