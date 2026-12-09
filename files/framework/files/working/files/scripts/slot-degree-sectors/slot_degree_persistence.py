#!/usr/bin/env python3
"""The constants of the persistence step of The Slot Degree Sectors, § III, in R1, with R = c = g4 = 1.

The step proves that the solution of the frozen field equation with data a(F1, w11 G + i beta F1) carries
degree 1 at T = 0 and degree 121 at T* = pi/(2 w1) whenever a < a_*, so it vanishes somewhere in between.
Its proof needs four numbers, and this script computes them; the proof does not depend on their values
beyond their being finite and positive.

  K      the constant of ||phi||_inf <= K ||L phi|| on R1 sections, L = -Delta: the series
         K^2 = sum_k m_k / (V lambda_k^2) over the levels k at which R1 occurs, m_k their dimensions,
         summed numerically to k = KMAX with the character multiplicities rounded to integers, and its tail
         bounded by 1/(2 V KMAX); then the inequality itself on random R1 sections of levels 1, 11 and 13
  s      sin(w11 T*), the level-11 part's coefficient at T*
  mu     the least norm of G on S^3, G the holomorphic level-11 section with ||G||^2 = V: sampled and refined,
         an estimate, not a certified lower bound
  B      the norm of the data, |||(phi, pi)|||^2 = ||L phi||^2 + ||L^(1/2) pi||^2

and then a_* from § III's two inequalities, an estimate since mu is. The theorem needs only mu > 0, which
Lemma 7 proves, and K finite. Arms: four deliberate errors, each of which must be caught.

Self-contained, Python 3 and numpy. The group and Sym^n follow the reviewing unit's slot_degree_checks.py.
Usage: python3 -I -B slot_degree_persistence.py [seed]   (default 1)"""
import sys
from math import comb, cos, pi, sin, sqrt
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
FAIL = []


def check(name, ok, note=''):
    print(f"{'ok  ' if ok else 'FAIL'} {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAIL.append(name)


def arm(name, caught):
    print(f"arm  {name}: {'caught, as it must be' if caught else 'NOT CAUGHT'}", flush=True)
    if not caught:
        FAIL.append('arm: ' + name)


V = 2 * pi**2 / 120                                   # the volume of S^3/2I at R = 1
lam = lambda k: k * (k + 2)                            # the levels of -Delta at R = 1

# ---------------------------------------------------------------- 1. the levels of R1, from the characters
# Conjugacy classes of 2I by rotation half-angle theta (eigenvalues e^{+-i theta}) and size.
CLASSES = [(0, 1), (pi, 1), (pi/5, 12), (2*pi/5, 12), (3*pi/5, 12), (4*pi/5, 12), (pi/3, 20), (2*pi/3, 20), (pi/2, 30)]


def mult(k, chi):
    """Multiplicity in Sym^k of the irrep with character chi(theta)."""
    tot = 0.
    for th, n in CLASSES:
        ch_k = (k + 1) * (1 if th == 0 else (-1)**k) if th in (0, pi) else sin((k + 1) * th) / sin(th)
        tot += n * ch_k * chi(th)
    return tot / 120


chiQ = lambda th: 2 * cos(th)
check('the class sizes sum to 120', sum(n for _, n in CLASSES) == 120)
m = [round(mult(k, chiQ)) for k in range(0, 31)]
check('R1 occurs at levels 1, 11 and 13 first, once each, and never at an even level',
      [k for k in range(31) if m[k]][:3] == [1, 11, 13] and m[1] == m[11] == m[13] == 1 and all(m[k] == 0 for k in range(0, 31, 2)),
      str({k: m[k] for k in range(31) if m[k]}))

KMAX = 200000
ks = np.arange(1, KMAX + 1)
mk = np.zeros(KMAX)
for th, n in CLASSES:
    if th == 0:
        ch = ks + 1.
    elif th == pi:
        ch = (ks + 1.) * (-1.)**ks
    else:
        ch = np.sin((ks + 1) * th) / np.sin(th)
    mk += n * ch * 2 * cos(th)
mk = np.rint(mk / 120)
check('the multiplicities are nonnegative integers and at most (k+1)/2', (mk >= 0).all() and (mk <= (ks + 1) / 2).all())
dims = (ks + 1) * mk                                   # the dimension of R1's level-k space
K2 = (dims / (V * (ks * (ks + 2.))**2)).sum()
tail = 1 / (2 * V * KMAX)
K = sqrt(K2 + tail)
check('K^2: the numerical sum to level 200000, and the tail bound', K2 > 0 and tail < 1e-4 * K2,
      f'sum {K2:.6f}, tail at most {tail:.1e}, K = {K:.6f}')
check('the lowest level alone gives 2/(9V) of it', abs(dims[0] / (V * 9) - 2 / (9 * V)) < 1e-12 and dims[0] / (V * 9) / K2 > .9,
      f'{2/(9*V):.6f}')

# ---------------------------------------------------------------- 2. SU(2), 2I, Sym^n and the sections F1, G
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def su2(q):
    q = np.asarray(q, float)
    return q[..., 0, None, None] * np.eye(2) - 1j * np.einsum('...i,ijk->...jk', q[..., 1:], SIG)


def qmul(a, b):
    a, b = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float))
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0)
    b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0], -1)


def sym(n, g):
    """Sym^n of g (..., 2, 2) in the orthonormal weight basis."""
    a, b, c, d = g[..., 0, 0], g[..., 0, 1], g[..., 1, 0], g[..., 1, 1]
    out = np.zeros(g.shape[:-2] + (n + 1, n + 1), complex)
    for mm in range(n + 1):
        for i in range(n - mm + 1):
            for j in range(mm + 1):
                out[..., i + j, mm] += (comb(n - mm, i) * comb(mm, j) * sqrt(comb(n, mm) / comb(n, i + j))
                                        * a**(n - mm - i) * c**i * b**(mm - j) * d**j)
    return out


def group(s, t):
    els, k = [np.array([1., 0, 0, 0])], 0
    while k < len(els):
        for g in (s, t):
            h = qmul(els[k], g)
            if min(np.abs(np.array(els) - h).max(1)) > 1e-9:
                els.append(h)
        k += 1
    return np.array(els)


PHI = (1 + sqrt(5)) / 2
QEL = group(np.array([.5, .5, .5, .5]), np.array([PHI / 2, 1 / (2 * PHI), .5, 0]))
G2 = su2(QEL)
check('2I: 120 unit quaternions', len(QEL) == 120)


def intertwiner(n):
    P = np.einsum('gab,gcd->acbd', G2, sym(n, G2).conj()).reshape((2 * (n + 1),) * 2) / len(G2)
    w, v = np.linalg.eigh((P + P.conj().T) / 2)
    return [v[:, i].reshape(2, n + 1) for i in range(len(w)) if w[i] > .5]


T1, T11 = intertwiner(1), intertwiner(11)
check('one intertwiner Sym^1 -> Q and one Sym^11 -> Q', len(T1) == 1 and len(T11) == 1)
T1, T11 = T1[0], T11[0]
sec = lambda T, n, x: np.einsum('ij,kj->ki', T, sym(n, su2(x))[:, :, 0])   # x -> T pi_n(x) e_0, the holomorphic member

# Quadrature on S^3, exact for the polynomial degrees used here: Hopf coordinates, Gauss-Legendre in |z2|^2.
u, wq = np.polynomial.legendre.leggauss(40)
ang = 2 * pi * np.arange(48) / 48
A, Bq = (mm.ravel() for mm in np.meshgrid(ang, ang))
PTS, WTS = [], []
for uu, ww in zip((u + 1) / 2, wq / 2):
    c_, s_ = sqrt(1 - uu), sqrt(uu)
    PTS.append(np.column_stack([c_*np.cos(A), c_*np.sin(A), s_*np.cos(Bq), s_*np.sin(Bq)]))
    WTS.append(np.full(len(A), ww / len(A)))
PTS, WTS = np.vstack(PTS), np.concatenate(WTS)        # the weights average over S^3
mean_sq = lambda f: float((WTS * (np.abs(f)**2).sum(1)).sum())

F1 = sec(T1, 1, PTS)
check('F1 has constant norm (rigid slot); scaled to |F1| = 1, so ||F1||^2 = V', np.ptp(np.linalg.norm(F1, axis=1)) < 1e-12)
F1 /= np.linalg.norm(F1, axis=1)[:, None]

Graw = sec(T11, 11, PTS)
scaleG = 1 / sqrt(mean_sq(Graw))                      # ||G||^2 = V: mean square 1
G = Graw * scaleG
check('F1 and G are orthogonal in L^2 (different levels)', abs((WTS[:, None] * F1.conj() * G).sum()) < 1e-12)

# The least norm of G on S^3: a dense sample, then a local minimisation of |G|^2 from the 200 lowest points.
x = rng.normal(size=(200000, 4))
x /= np.linalg.norm(x, axis=1)[:, None]
nG = lambda x: np.linalg.norm(sec(T11, 11, x), axis=1) * scaleG
v = nG(x)
start = x[np.argsort(v)[:200]]
best = v.min()
for p in start:
    for _ in range(200):
        h = 1e-6
        f0 = nG(p[None])[0]
        grad = np.array([(nG((p + h * e)[None])[0] - f0) / h for e in np.eye(4)])
        grad -= (grad @ p) * p
        q = p - .02 * grad
        q /= np.linalg.norm(q)
        if nG(q[None])[0] < f0:
            p = q
        else:
            break
    best = min(best, nG(p[None])[0])
mu = best
mx = v.max()
check('G: estimated least norm on S^3 (sampled, then refined)', mu > .05, f'mu = {mu:.6f}, max {mx:.6f}')

T13 = intertwiner(13)[0]
nrm2 = lambda f: V * mean_sq(f)                       # the L^2 norm squared over S^3/2I


def sup_ratio(coef, Kc):
    """sup|phi| over 20000 random points against Kc ||L phi||, for phi = sum of the given levels."""
    xs = rng.normal(size=(20000, 4))
    xs /= np.linalg.norm(xs, axis=1)[:, None]
    parts = [(T1, 1, coef[0]), (T11, 11, coef[1]), (T13, 13, coef[2])]
    val = sum(np.einsum('ij,kjl,l->ki', T, sym(n, su2(xs)), w) for T, n, w in parts)
    Lnorm = sqrt(sum(lam(n)**2 * nrm2(np.einsum('ij,kjl,l->ki', T, sym(n, su2(PTS)), w)) for T, n, w in parts))
    return np.linalg.norm(val, axis=1).max() / (Kc * Lnorm)


rc = lambda n: rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
ratios = [sup_ratio((rc(1), rc(11), rc(13)), K) for _ in range(5)] + [sup_ratio((rc(1), 0 * rc(11), 0 * rc(13)), K)]
check('||phi||_inf <= K ||L phi|| on five random sections of levels 1, 11 and 13 and one of level 1 (sampled sup)',
      max(ratios) <= 1, f'largest ratio {max(ratios):.4f}')

# ---------------------------------------------------------------- 3. the persistence constants
w1, w11 = sqrt(lam(1)), sqrt(lam(11))
Ts = pi / (2 * w1)
s = sin(w11 * Ts)
check('at T* = pi/(2 w1): cos(w1 T*) = 0 and |sin(w11 T*)| close to 1', abs(cos(w1 * Ts)) < 1e-15 and abs(s) > .98, f's = {s:.6f}')


def a_star(beta):
    """§ III's bound: a < a_* gives degree 1 at T = 0 and 121 at T*, for data a(F1, w11 G + i beta F1)."""
    B = sqrt(lam(1)**2 * V + lam(11)**2 * V + lam(1) * beta**2 * V)      # |||data|||, with ||F1||^2 = ||G||^2 = V
    margin = abs(s) * mu - abs(beta) / w1                                 # the least norm of psi_lin(T*)/a
    if margin <= 0:
        return 0., B, margin
    C = 3 * K**2 * Ts / sqrt(lam(1)) * (2 * B)**3                          # |||error||| <= C a^2 while M <= 2B
    return sqrt(min(B / C, margin / (K * C))), B, margin


a0, B0, mg0 = a_star(0.)
check('beta = 0: a positive a_*', a0 > 0, f'B = {B0:.4f}, margin {mg0:.6f}, a_* = {a0:.3e}')
bmax = abs(s) * mu * w1
ab, Bb, mgb = a_star(bmax / 2)
check('beta = half of |s| mu w1: a positive a_*, and the charge a^2 beta V is nonzero', ab > 0 and bmax > 0,
      f'beta = {bmax/2:.6f}, a_* = {ab:.3e}, charge at a = a_*/2: {(ab/2)**2 * bmax/2 * V:.3e}')
lin = lambda T, beta: (cos(w1 * T) * F1 + 1j * beta / w1 * sin(w1 * T) * F1 + sin(w11 * T) * G)
check('the free solution at T*: least norm at least the margin, on the quadrature points',
      np.linalg.norm(lin(Ts, 0.), axis=1).min() >= mg0 - 1e-9 and np.linalg.norm(lin(Ts, bmax/2), axis=1).min() >= mgb - 1e-9)

# ---------------------------------------------------------------- arms
arm('a level-1 frequency w1 = 3 in place of sqrt 3: the level-1 part survives at T*', abs(cos(3 * Ts)) > .1)
arm('beta past |s| mu w1: no margin, no a_*', a_star(1.01 * bmax)[0] == 0)
arm("R1's level 9 in place of 11: no intertwiner", not intertwiner(9))
arm('K/2 in place of K: F1 alone breaks the bound', sup_ratio((np.array([1., 0]), np.zeros(12), np.zeros(14)), K / 2) > 1)
print('FAILED: ' + '; '.join(FAIL) if FAIL else 'all checks hold; all four arms caught')
sys.exit(bool(FAIL))
