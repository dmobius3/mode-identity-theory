"""When the trivial vacuum and Q stop being separate: three-vacua-one-loop.md, section V (checks Y17 to Y19;
three_vacua_energy.py holds Y1 to Y6, three_vacua_degeneracy.py Y7 to Y12, three_vacua_barrier.py Y13 to Y16).

Setting as three-vacua-one-loop.md: pure SU(2) Yang-Mills on R x S^3/2I, radius R, instanton action 8 pi^2/g^2. The
homogeneous fields of section V are A = c^a_i e^i sigma_a/2 with c = -2M a constant real 3 x 3 matrix: c = 0 is the
trivial vacuum, c = -1 the top of the path, c = -2 is Q (each times the unit matrix). Units R = 1, f = 60 g^2/pi^2.

The model. All other modes start at frequency 12 at the trivial vacuum and 10 at Q (section III), so they are
integrated out at one loop, as in B. van den Heuvel, hep-lat/9608101, which does S^3. On S^3/2I the constant functions
are the only scalars below l = 6, so the nine c's are the only light modes, and
    H = -(f/2) Lap_c + V_cl(c)/f + V_1(c),   V_cl = 2 |c|^2 + 6 det c + |cof c|^2/2 = (K f/3) |M - cof M|^2,
on functions of c invariant under gauge rotations and, for the ground state, under the isometries. V_1 is the one-loop
energy of the other modes in the background c, in dimensional regularization, with g^2 defined by the kinetic term of c
at c = 0. In the blocks n = 2l + 1 of his operators (75) and (79), for c = diag(x) with y_k = x_i x_j,
    G = 4 L^2 - 4 x_k L_k T_k + x_k^2 T_k^2          (scalars and ghosts)
    W = 4 L^2 + 4 L.S + 4 - 4 x_k L_k T_k - (6 x_k + 2 y_k) S_k T_k + x_k^2 T_k^2          (vectors)
and V_1 = (1/2) sum_l n_l [tr sqrt(W) - tr sqrt(G)], with n_l the number of 2I-invariant vectors of spin l.

Checks:
  Y17  the operators and the regulator. On S^3 they give the paper's vacuum value (88), the pole (11/6) V_cl, its
       kappa_0 and, from its Table 1, the value at the sphaleron. On S^3/2I they give the page's energies with the light
       modes' zero-point energies removed, -349/225 - 9 at c = 0 and -221/150 - 11 at Q
  Y18  the potential V_1: a polynomial in |c|^2, det c and |cof c|^2 fits it, tested on held-out points; its values at the
       top and at Q; the kinetic term is constant along the path to 3e-4; no other mode comes near zero frequency
  Y19  the nine-mode problem, solved in a polynomial basis. Two bases agree. Each well by itself gives E_Q - E_triv =
       7/90 + 0.1076 f + ...; the whole problem gives the ground state's weight on the side of Q (nearer to the gauge
       orbit of Q than to 0), and the couplings at which it is a tenth and a half, and at which the ground energy reaches
       the top (V_cl/f + V_1 there, plus the five transverse modes' zero-point energy, (5/2) sqrt(10)). Part of that
       weight is spreading: the same measure around c = +2, which is no vacuum, is printed with it. The first excited
       state's energy at the top is a second marker
Run: python3 -I -B three_vacua_light_modes.py [--arms]     (needs numpy and scipy; uses up to four processes)
"""
import os
import sys

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
from functools import lru_cache, partial  # noqa: E402
from math import log, pi, sqrt  # noqa: E402
from multiprocessing import get_context  # noqa: E402

import numpy as np  # noqa: E402
from scipy.linalg import eigh  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.special import binom, digamma, zeta  # noqa: E402

F_PER_G2 = 60 / pi ** 2
RCUT = 5.2                                                     # V_1 is fitted for |c| up to here, and frozen beyond
KAPPA0, TABLE1 = 0.0566264741439181, (-.2453459985179565, 3.66869179814223, .500703203096610, -.839359633413003,
                                      -.849965412245339, -.06550330854836428)   # hep-lat/9608101, Table 1


# ---- one-loop operators, block by block ------------------------------------------------------------------------------
def spin(j):
    n = int(round(2 * j)) + 1
    m = j - np.arange(n)
    p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return (p + p.T) / 2, (p - p.T) / 2, np.diag(m)            # x, i y (kept real), z; a product y.y carries the sign -1


SG = (1, -1, 1)


@lru_cache(None)
def parts(n):
    L, T, one, unit = spin((n - 1) / 2), spin(1), np.eye(3), np.eye(n)
    k3 = lambda a, b, c: np.kron(np.kron(a, b), c)
    return ([s * np.kron(L[k], T[k]) for k, s in enumerate(SG)], [s * np.kron(unit, T[k] @ T[k]) for k, s in enumerate(SG)],
            sum(s * k3(L[k], T[k], one) for k, s in enumerate(SG)), [s * k3(L[k], one, T[k]) for k, s in enumerate(SG)],
            [s * k3(unit, T[k], T[k]) for k, s in enumerate(SG)], [s * k3(unit, one, T[k] @ T[k]) for k, s in enumerate(SG)])


def ops(n, x, spin_coupling=6.0):
    LT, TT, LS, LT9, ST, TT9 = parts(n)
    y = (x[1] * x[2], x[2] * x[0], x[0] * x[1])
    G = (n * n - 1) * np.eye(3 * n) + sum(-4 * x[k] * LT[k] + x[k] ** 2 * TT[k] for k in range(3))
    W = (n * n + 3) * np.eye(9 * n) + 4 * LS + sum(-4 * x[k] * LT9[k] - (spin_coupling * x[k] + 2 * y[k]) * ST[k]
                                                   + x[k] ** 2 * TT9[k] for k in range(3))
    return G, W


# ---- dimensional regularization: tr A^((1+e)/2) at large n, summed with the Hurwitz zeta function ---------------------
def hurwitz(s, a):
    if s > 1:
        return float(zeta(s, a))
    return {0: lambda: 0.5 - a, -1: lambda: -(a * a - a + 1 / 6) / 2, -2: lambda: -(a ** 3 - 1.5 * a * a + .5 * a) / 3,
            -3: lambda: -(a ** 4 - 2 * a ** 3 + a * a - 1 / 30) / 4}[int(round(s))]()


ORDER = 4
C1 = -0.5 * (-np.euler_gamma - 2 * log(2) + 2)


def asymptotics(x, sc):
    """coefficients of n^(2-2q+e) in tr W^((1+e)/2) - tr G^((1+e)/2): value and d/de at e = 0"""
    K, ns = 2 * ORDER, np.arange(1, ORDER + 2)
    a, da = np.zeros(ORDER + 1), np.zeros(ORDER + 1)
    vander = np.vander(ns.astype(float) ** 2, increasing=True)
    for sgn, idx in ((1, 1), (-1, 0)):
        tr = np.zeros((K + 1, len(ns)))
        for i, n in enumerate(ns):
            e = np.linalg.eigvalsh(ops(int(n), x, sc)[idx] - n * n * np.eye((9 if idx else 3) * n))
            tr[:, i] = [np.sum(e ** k) / n for k in range(K + 1)]
        for k in range(K + 1):
            c, h = np.linalg.solve(vander, tr[k]), 1e-4
            db = (binom(.5 + h / 2, k) - binom(.5 - h / 2, k)) / (2 * h)
            for j in range(k // 2 + 1):
                if k - j <= ORDER:
                    a[k - j] += sgn * binom(.5, k) * c[j]
                    da[k - j] += sgn * db * c[j]
    return a, da


def invariants(l):
    return sum(1 for a in range(l // 6 + 1) for b in range(l // 10 + 1) if 6 * a + 10 * b in (l, l - 15))


def tail_2I():
    """sums over l >= 30, where n_(l+30) = n_l + 1"""
    S, F = {q: 0. for q in range(ORDER + 1) if q != 2}, 0.
    for r in range(30):
        ar = (2 * r + 1) / 60
        A, d = 1 + ar, invariants(r) - ar
        for q in S:
            p = 2 - 2 * q
            S[q] += 60. ** p * (hurwitz(-p - 1, A) + d * hurwitz(-p, A))
        F += 60. ** -2 * (-digamma(A) - log(60) + d * hurwitz(2, A))
    return S, F, 30 / 3600


TERMS_2I, TAIL_2I = [(2 * l + 1, invariants(l)) for l in range(1, 30) if invariants(l)], tail_2I()
TERMS_S3 = [(n, n) for n in range(2, 41)]
TAIL_S3 = ({q: hurwitz(-(2 - 2 * q) - 1, 41) for q in range(ORDER + 1) if q != 2}, -digamma(41), 1.0)


def loop_energy(x, terms, tail, defect=None):
    """(1/2) sum_l n_l [tr sqrt W - tr sqrt G] without the pole; returns the finite part and the pole"""
    sc = 5.9 if defect == "spin" else 6.0
    if defect == "shell" and terms is TERMS_2I:
        terms = terms[1:]
    tot = 0.
    for n, m in terms:
        G, W = ops(n, x, sc)
        tot += m * (np.sum(np.sqrt(np.linalg.eigvalsh(W))) - np.sum(np.sqrt(np.linalg.eigvalsh(G))))
    a, da = asymptotics(x, sc)
    S, F, pole = tail
    tot += sum(a[q] * S[q] for q in S) + a[2] * F - pole * (da[2] + a[2] * (0. if defect == "regulator" else C1))
    return tot / 2, -pole * a[2] / 2


def v_cl(x):
    X = np.asarray(x, float) ** 2
    return 2 * X.sum() + 6 * np.prod(x) + .5 * (X[0] * X[1] + X[1] * X[2] + X[2] * X[0])


def s3_energy(x, defect=None):
    """as in the paper: the l = 0 modes and his nine d modes (l = 1, k = 0) are left out of W; projected ghost at l = 1"""
    v, p = loop_energy(x, TERMS_S3, TAIL_S3, defect)
    G, W = ops(3, x, 5.9 if defect == "spin" else 6.0)
    e, U = np.linalg.eigh(parts(3)[2])
    keep = U[:, e > -1.5]
    tr = lambda A: np.sum(np.sqrt(np.linalg.eigvalsh(A)))
    s = spin(1)
    L = [s[0] + 0j, -1j * s[1], s[2] + 0j]
    D = sum(x[a] * x[b] * np.kron(np.eye(3) * (a == b) - L[b] @ L[a], L[a] @ L[b]) for a in range(3) for b in range(3)) / 3
    return v + 3 * (tr(keep.T @ W @ keep) - tr(W)) / 2 - 3 * (tr(G - D) - tr(G)), p


# ---- the kinetic term of c at one loop ---------------------------------------------------------------------------------
def block_data(n, x, d, drop=False):
    """frequencies of the scalars and vectors in one block, and the squared matrix elements of the change of G, of W and of
    the A_0-A_i mixing when c = diag(x) moves along diag(d)"""
    G, W = ops(n, x)
    LT, TT, LS, LT9, ST, TT9 = parts(n)
    x, d = np.array(x, float), np.array(d, float)
    dy = np.array([d[1] * x[2] + x[1] * d[2], d[2] * x[0] + x[2] * d[0], d[0] * x[1] + x[0] * d[1]])
    G1 = sum(-4 * d[k] * LT[k] + 2 * x[k] * d[k] * TT[k] for k in range(3))
    W1 = sum(-4 * d[k] * LT9[k] - (6 * d[k] + 2 * dy[k]) * ST[k] + 2 * x[k] * d[k] * TT9[k] for k in range(3))
    eg, Ug = np.linalg.eigh(G)
    ew, Uw = np.linalg.eigh(W)
    if drop:
        e, U = np.linalg.eigh(LS)
        keep = U[:, e > -1.5]
        ew, V = np.linalg.eigh(keep.T @ W @ keep)
        Uw = keep @ V
    T, r = spin(1), 1 / sqrt(2)
    Tc, cart = [T[0] + 0j, -1j * T[1], T[2] + 0j], np.array([[-r, 1j * r, 0], [0, 0, 1], [r, 1j * r, 0]])
    mix = sum(d[k] * np.kron(np.eye(n), np.kron(cart[:, [k]], Tc[k])) for k in range(3))
    return np.sqrt(eg), np.sqrt(ew), (Ug.T @ G1 @ Ug) ** 2, (Uw.T @ W1 @ Uw) ** 2, np.abs(Uw.T @ mix @ Ug) ** 2


def kinetic_block(n, x, d, drop=False):
    """coefficient of |dc/dt|^2 from one block, for dc/dt along diag(d): mixing of A_0 with A_i, and the rest"""
    a, b, g1, w1, m = block_data(n, x, d, drop)
    f3 = lambda p, q: 1 / (2 * np.outer(p, q) * np.add.outer(p, q))
    f5 = lambda p, q: 1 / (2 * np.outer(p, q) * np.add.outer(p, q) ** 3)
    return np.array([-2 * np.sum(m * f3(b, a)), np.sum(w1 * f5(b, b)) / 4 - np.sum(g1 * f5(a, a)) / 4])


def kinetic(x, d, where="2I", defect=None):
    ns = (41, 45, 49, 53, 57)
    y = np.array([kinetic_block(n, x, d) for n in ns])
    c = [np.linalg.solve(np.array([[n ** -float(p) for p in (2, 4, 6, 8, 10)] for n in ns]), y[:, i]) for i in (0, 1)]
    if where == "S3":
        tot = sum(n * kinetic_block(n, x, d, drop=(n == 3)).sum() for n in range(2, 31))
        for i, h in ((0, 1.5), (1, 2.5)):
            tot += c[i][0] * (-digamma(31) + .5 * digamma(h)) + sum(c[i][j] * hurwitz(2 * j + 1, 31) for j in range(1, 5))
    else:
        tot = sum(m * kinetic_block(n, x, d).sum() for n, m in (TERMS_2I[1:] if defect == "shell" else TERMS_2I))
        for r in range(30):
            ar = (2 * r + 1) / 60
            A, dd = 1 + ar, invariants(r) - ar
            for i, h in ((0, 1.5), (1, 2.5)):
                tot += c[i][0] / 3600 * (-digamma(A) - log(60) + dd * hurwitz(2, A) + .5 * digamma(h))
                tot += sum(c[i][j] * 60. ** -(2 * j + 2) * (hurwitz(2 * j + 1, A) + dd * hurwitz(2 * j + 2, A)) for j in range(1, 5))
    return tot / np.dot(d, d)


# ---- the potential V_1 as a polynomial ---------------------------------------------------------------------------------
MONOMIALS = [(a, b, c) for w in range(1, 9) for a in range(5) for b in range(3) for c in range(3) if 2 * a + 3 * b + 4 * c == w]


def invariant(x):
    X = np.asarray(x) ** 2
    return X.sum(-1), np.prod(x, -1), X[..., 0] * X[..., 1] + X[..., 1] * X[..., 2] + X[..., 2] * X[..., 0]


def raw_v1(x, k0):
    """the kinetic term is |dc/dt|^2/(2f), so its one-loop part k0 |dc/dt|^2 shifts 1/f by 2 k0, in V_cl/f too"""
    return loop_energy(x, TERMS_2I, TAIL_2I)[0] - 2 * k0 * v_cl(x)


def heavy_floor(x):
    return min(min(np.linalg.eigvalsh(A)[0] for A in ops(n, x)) for n in (13, 21))


@lru_cache(None)
def v1_samples():
    """k0 (the kinetic coefficient at c = 0), 200 points to fit, 60 held out, 15 on the path; and the lowest other mode"""
    k0 = kinetic((0, 0, 0), (0, 0, 1))
    rng = np.random.default_rng(7)
    D = rng.normal(size=(260, 3))
    P = np.vstack([D / np.linalg.norm(D, axis=1)[:, None] * (RCUT * rng.random(260) ** .6)[:, None],
                   [[-u] * 3 for u in np.linspace(.2, 3, 15)], [[0.] * 3, [-1.] * 3, [-2.] * 3]])
    with get_context("spawn").Pool(min(4, os.cpu_count() or 1)) as pool:
        v = np.array(pool.map(partial(raw_v1, k0=k0), [tuple(p) for p in P], chunksize=4))
        low = min(pool.map(heavy_floor, [tuple(p) for p in P[:260]], chunksize=8))
    return k0, P, v - v[275], low


@lru_cache(None)
def v1_fit(defect=None):
    k0, P, v, _ = v1_samples()
    mons = [m for m in MONOMIALS if not (defect == "invariant" and m[1])]
    r, d, e = invariant(P)
    A = np.array([r ** a * d ** b * e ** c for a, b, c in mons]).T
    tr, te = np.r_[np.arange(200), np.arange(260, 275)], np.arange(200, 260)
    s = np.abs(A[tr]).max(0)
    co = np.linalg.lstsq(A[tr] / s, v[tr], rcond=None)[0] / s
    return tuple(zip(mons, co)), np.abs(A[te] @ co - v[te]).max()


def v1(r, d, e, fit):
    return sum(c * r ** a * d ** b * e ** k for (a, b, k), c in fit)


# ---- the nine-mode problem, on functions of the signed singular values x1 >= x2 >= |x3| of c ---------------------------
def gauss(n, lo, hi):
    a, w = np.polynomial.legendre.leggauss(n)
    return lo + (a + 1) * (hi - lo) / 2, w * (hi - lo) / 2


def orthonormal(gen, start, dlog, deg):
    """polynomials in three generators (degree, values, gradient) times a Gaussian, orthonormalized, with their gradients"""
    dg = [g[0] for g in gen]
    mons = sorted((dg[0] * a + dg[1] * b + dg[2] * c, a, b, c) for a in range(deg // dg[0] + 1) for b in range(deg // dg[1] + 1)
                  for c in range(deg // dg[2] + 1) if dg[0] * a + dg[1] * b + dg[2] * c <= deg)
    idx = {m[1:]: i for i, m in enumerate(mons)}
    F, D = np.empty((len(mons), len(start))), np.empty((3, len(mons), len(start)))
    for i, (_, a, b, c) in enumerate(mons):
        if i == 0:
            f, g = start.copy(), dlog * start
        else:
            k, par = (0, (a - 1, b, c)) if a else ((1, (a, b - 1, c)) if b else (2, (a, b, c - 1)))
            f = gen[k][1] * F[idx[par]]
            g = gen[k][1] * D[:, idx[par]] + gen[k][2] * F[idx[par]]
            for _ in range(2):
                h = F[:i] @ f
                f, g = f - h @ F[:i], g - np.array([h @ D[m, :i] for m in range(3)])
        nn = np.sqrt(f @ f)
        F[i], D[:, i] = f / nn, g / nn
    return F, sum(D[m] @ D[m].T for m in range(3))


class NineModes:
    def __init__(self, beta, deg, fit):
        (t, wt), (p, wp), (q, wq) = gauss(64, 0, np.sqrt((2 * deg + 40) / beta)), gauss(26, 0, 1), gauss(30, -1, 1)
        T, P, Q = np.meshgrid(t, p, q, indexing="ij")
        x = np.array([T.ravel(), (T * P).ravel(), (T * P * Q).ravel()])
        X = x * x
        w = (wt[:, None, None] * wp[None, :, None] * wq[None, None, :] * T * T * P).ravel()
        w = w * (X[0] - X[1]) * (X[1] - X[2]) * (X[0] - X[2])
        r, d, e = invariant(x.T)
        gen = [(2, r, 2 * x), (3, d, np.array([x[1] * x[2], x[2] * x[0], x[0] * x[1]])), (4, e, 2 * x * (r - X))]
        F, self.kin = orthonormal(gen, np.sqrt(w) * np.exp(-beta * r / 2), -beta * x, deg)
        s = np.minimum(1, RCUT / np.sqrt(r))
        self.cl = (F * (2 * r + 6 * d + .5 * e)) @ F.T
        self.loop = (F * v1(r * s ** 2, d * s ** 3, e * s ** 4, fit)) @ F.T
        self.tilt = (F * (r / 12)) @ F.T                                         # 0 at the trivial vacuum, 1 at Q
        near = x[0] + x[1] - x[2] > 3                                            # nearer to the orbit of Q than to 0
        self.side = F[:, near] @ F[:, near].T
        mirror = x.sum(0) > 3                                                    # nearer to the orbit of c = +2, no vacuum
        self.mirror = F[:, mirror] @ F[:, mirror].T
        self.bump = (F * np.exp(-2 * (r + 3 - 2 * (x[0] + x[1] - x[2])))) @ F.T  # 1 on the orbit of the top, width 1/2

    def solve(self, f, k=0., loop=1., b=0.):
        E, v = eigh(.5 * f * self.kin + self.cl / f + loop * self.loop + f * (k * self.tilt + b * self.bump), subset_by_index=[0, 1])
        return E, v[:, 0] @ self.side @ v[:, 0], v[:, 0] @ self.mirror @ v[:, 0]


def well(center, f, deg, fit):
    """ground energy of one well by itself, in a basis built on its own oscillator"""
    if center == "triv":
        (t, wt), (p, wp), (q, wq) = gauss(44, 0, np.sqrt((2 * deg + 34) * f / 2)), gauss(22, 0, 1), gauss(26, -1, 1)
        T, P, Q = np.meshgrid(t, p, q, indexing="ij")
        x = np.array([T.ravel(), (T * P).ravel(), (T * P * Q).ravel()])
        X = x * x
        w = (wt[:, None, None] * wp[None, :, None] * wq[None, None, :] * T * T * P).ravel()
        w = w * (X[0] - X[1]) * (X[1] - X[2]) * (X[0] - X[2])
        r = X.sum(0)
        gen = [(2, r, 2 * x), (3, x.prod(0), np.array([x[1] * x[2], x[2] * x[0], x[0] * x[1]])), (4, invariant(x.T)[2], 2 * x * (r - X))]
        logw, dlog = -r / f, -2 * x / f
    else:                                                       # c = -(rotation) x h, h symmetric with eigenvalues near 2
        s0 = 2 * sqrt(3)
        (s, ws), (q, wq), (t, wt) = (gauss(40, s0 - np.sqrt((2 * deg + 30) * f / 2), s0 + np.sqrt((2 * deg + 30) * f / 2)),
                                     gauss(40, 0, np.sqrt((2 * deg + 30) * f / 4)), gauss(20, 0, pi / 3))
        S, Q, T = np.meshgrid(s, q, t, indexing="ij")
        w = (ws[:, None, None] * wq[None, :, None] * wt[None, None, :] * Q).ravel()
        x = np.array([(S / sqrt(3) + Q * np.cos(T + a) * sqrt(2 / 3)).ravel() for a in (0, -2 * pi / 3, 2 * pi / 3)])
        x, w = x[:, x.min(0) > 0], w[x.min(0) > 0]
        X = x * x
        w = w * np.abs((X[0] - X[1]) * (X[1] - X[2]) * (X[0] - X[2]))
        u, one = x.sum(0) / sqrt(3) - s0, np.ones_like(x)
        z = x - x.mean(0)
        q2 = (z * z).sum(0)
        gen = [(1, u, one / sqrt(3)), (2, q2, 2 * z), (3, (z ** 3).sum(0), 3 * (z * z - (z * z).mean(0)))]
        logw, dlog = -u ** 2 / f - 2 * q2 / f, -2 * u * one / sqrt(3) / f - 4 * z / f
        x = x * np.array([1, 1, -1])[:, None]                   # det c < 0 on this side; |gradient| is unchanged
    F, kin = orthonormal(gen, np.sqrt(w) * np.exp(logw - logw.max()), dlog, deg)
    r, d, e = invariant(x.T)
    return eigh(.5 * f * kin + (F * ((2 * r + 6 * d + .5 * e) / f + v1(r, d, e, fit))) @ F.T, subset_by_index=[0, 0])[0][0]


@lru_cache(None)
def model(beta, deg):
    return NineModes(beta, deg, v1_fit()[0])


def at_top(N, k=0., loop=1., b=0., level=0):
    """g^2 at which a level's energy reaches the top"""
    fit = v1_fit()[0]
    top = lambda f: 1.5 / f + loop * v1(3., -1., 3., fit) + (k / 4 + b) * f + 2.5 * sqrt(10)
    return brentq(lambda f: N.solve(f, k, loop, b)[0][level] - top(f), .8, 2.8, xtol=1e-4) / F_PER_G2


def crossings(N, k=0., loop=1., b=0.):
    """g^2 at which the ground state's weight on the side of Q is 0.1 and 0.5, and at which its energy reaches the top"""
    out = [brentq(lambda f: N.solve(f, k, loop, b)[1] - w, .54, 2.8, xtol=1e-4) / F_PER_G2 for w in (.1, .5)]
    return out + [at_top(N, k, loop, b)]


# ---- the checks --------------------------------------------------------------------------------------------------------
def y17(defect, out):
    zero, top, q, gen = (0., 0., 0.), (-1., -1., -1.), (-2., -2., -2.), (.7, -.4, 1.1)
    s0, s1 = s3_energy(zero, defect)[0], s3_energy(top, defect)[0]
    k = TABLE1
    want = 3 * k[0] - k[1] + 9 * k[2] + 3 * k[3] - 3 * k[4] + 27 * k[5]
    got = s1 - s0 - 2 * pi ** 2 * KAPPA0 * v_cl(top)
    pole = max(abs(s3_energy(x, defect)[1] / v_cl(x) - 11 / 6) for x in (top, gen))
    k0 = kinetic(zero, (0, 0, 1), "S3") / pi ** 2
    a, b = loop_energy(zero, TERMS_2I, TAIL_2I, defect), loop_energy(q, TERMS_2I, TAIL_2I, defect)
    ok = (abs(s0 + 17.725) < 1e-6 and pole < 1e-7 and abs(got - want) < 2e-5 and abs(k0 - KAPPA0) < 1e-8
          and abs(a[0] + 349 / 225 + 9) < 1e-7 and abs(b[0] + 221 / 150 + 11) < 1e-7 and abs(b[1]) < 1e-7)
    out(f"Y17 S^3, against hep-lat/9608101: vacuum {s0:.6f} (eq. (88): -17.725); pole over V_cl off 11/6 by "
        f"{'under 1e-7' if pole < 1e-7 else format(pole, '.1e')}; kappa_0 = {k0:.9f} ({KAPPA0:.9f}); sphaleron {got:.5f} (Table 1: {want:.5f})")
    out(f"   S^3/2I: {a[0]:.7f} at c = 0, that is E_triv - 9; {b[0]:.7f} at Q, that is E_Q - 11")
    return ok


def y18(defect, out):
    k0, P, v, low = v1_samples()
    fit, err = v1_fit(defect)
    path = max(abs(kinetic((-u,) * 3, (1, 1, 1)) - k0) for u in (1., 2.))
    lead = dict(fit)
    out(f"Y18 V_1(c) - V_1(0) = {lead[(1, 0, 0)]:.4f} |c|^2 + {lead.get((0, 1, 0), 0):.4f} det c + ...; held-out error "
        f"{'under 5e-4' if err < 5e-4 else format(err, '.1e')} for |c| up to {RCUT}; {v[276]:.4f} at the top, {v[277]:.4f} at Q "
        f"(7/90 - 2 = {7 / 90 - 2:.4f})")
    out(f"   kinetic term: changes by {'under 3e-4' if path < 3e-4 else format(path, '.1e')} along the path; lowest squared frequency "
        f"of any other mode over {260} points: {low:.0f}")
    return err < 5e-4 and abs(v[277] - 7 / 90 + 2) < 1e-6 and path < 3e-4 and low > 60


def y19(defect, out):
    fit, loop = v1_fit()[0], 0. if defect == "tree" else 1.
    N, N2 = model(2.0, 34), model(1.6, 28)
    fs = np.array([.01, .02, .03, .04])
    wells = {c: np.polyfit(fs, [well(c, f, d, fit) for f in fs], 3)[::-1] for c, d in (("triv", 10), ("Q", 8))}
    off = wells["Q"] - wells["triv"]
    try:
        g = crossings(N, loop=loop)
        first, first2 = at_top(N, loop=loop, level=1), at_top(N2, loop=loop, level=1)
    except ValueError:
        out("Y19 no crossing found")
        return False
    same = max(abs(N.solve(f, loop=loop)[0][0] - N2.solve(f, loop=loop)[0][0]) for f in (1., 1.5, 2.))
    out(f"Y19 wells by themselves: E = 9 and 9 + {off[0]:.4f} (7/90 = {7 / 90:.4f}) at f = 0; slopes in f {wells['triv'][1]:.4f} at the "
        f"trivial vacuum, {wells['Q'][1]:.4f} at Q, difference {off[1]:.4f}")
    out(f"   ground state's weight on the side of Q: 0.1 at g^2 = {g[0]:.3f}, 0.5 at g^2 = {g[1]:.3f}; its energy reaches the top at "
        f"g^2 = {g[2]:.3f}")
    out(f"   the first excited state's energy reaches the top at g^2 = {first:.2f}; weight nearer to c = +2, where there is no "
        f"vacuum, at the three couplings: " + ", ".join(f"{N.solve(x * F_PER_G2, loop=loop)[2]:.2f}" for x in g))
    out("   weight at g^2 = 0.08, 0.12, 0.16, 0.20, 0.25, 0.30: "
        + ", ".join(f"{N.solve(x * F_PER_G2, loop=loop)[1]:.2f}" for x in (.08, .12, .16, .20, .25, .30)))
    out(f"   S = pi^2/(15 g^2) there: " + ", ".join(f"{pi ** 2 / 15 / x:.1f}" for x in g) + "; R Lam by section VII's running: "
        + ", ".join(f"10^{-8 * pi ** 2 / x * 3 / 22 / log(10):.0f}" for x in g)
        + f"; ground energies in two bases agree to {'1e-3' if same < 1e-3 else format(same, '.1e')}")
    out("   a factor of two in the scale at which g^2 is defined moves them by "
        + ", ".join(f"{100 * 11 * log(2) / (12 * pi ** 2) * x:.1f}" for x in g) + " percent, by one-loop running")
    return (same < 1e-3 and abs(off[0] - 7 / 90) < 1e-4 and abs(off[1] - .1076) < 1e-3 and [round(x, 2) for x in g] == [.10, .17, .31]
            and abs(first - .160) < 2e-3 and abs(first2 - first) < 2e-3)


CHECKS = {"Y17": y17, "Y18": y18, "Y19": y19}
ARMS = [("spin", "Y17", "the coupling 6 of the vector operator taken as 5.9"),
        ("regulator", "Y17", "the regulator's finite part dropped"),
        ("shell", "Y17", "the l = 6 modes left out"),
        ("invariant", "Y18", "det c left out of the fit"),
        ("tree", "Y19", "V_1 left out of the nine-mode problem")]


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
