#!/usr/bin/env python3
"""UB's checks for the row 1 recon of 2026-12-08, Finding 4: degrees and zeros of slot sections on S^3/2I.

Written for round 2. Round 1 integrated a pulled-back volume form; this script counts preimages and zeros,
so every degree comes out as an integer, and keeps the integral as a second method in part 3. Nothing is read
from either repository. Python 3 and numpy. Usage: python3 -I -B slot_degree_checks.py [seed]   (default 1)

Conventions. 2I acts on S^3 = SU(2) by left translation. A section of E_rho at level n is
psi(x) = T pi_n(x) w, with pi_n = Sym^n, T : Sym^n -> V_rho a 2I-intertwiner and w in Sym^n.
Then psi(gx) = rho(g) psi(x). Degrees are normalised so that the R1 inclusion has degree +1.

What each part shows
  1  the group, its Galois twin, and the first levels of Q, Q' and Sym^2 Q'
  2  R1: the lowest level has degree 1; the holomorphic level-11 member has degree 121
  3  R2: the degree-7 map has degree 49; three weight states vanish at symmetry points; a member of degree -71
  4  R4 zonal: the explicit cubic map, nowhere zero, seven preimages of one sign, so degree 7 and Hopf invariant 49
  5  R4: charge conjugation fixes the zonal and hexagon rays up to a phase, so both profiles are real
  6  R4 hexagon: two zeros on S^3/2I, forced by D3, of index +1 and -1, and no others found
  7  R1: the free solution that carries the degree from 1 to 121
Parts 1, 4, 5 and 7, and the zeros of part 6 that D3 forces, can be checked by hand. That part 6 finds every zero,
and the degree -71 of part 3, are numerical. Arms: four deliberate errors, each of which must be caught."""
import sys
from math import comb, pi, sin, sqrt
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
PHI = (1 + sqrt(5)) / 2
FAIL = []


def check(name, ok, note=''):
    print(f"{'ok  ' if ok else 'FAIL'} {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAIL.append(name)


def arm(name, caught):
    print(f"arm  {name}: {'caught, as it must be' if caught else 'NOT CAUGHT'}", flush=True)
    if not caught:
        FAIL.append('arm: ' + name)


# ---------------------------------------------------------------- SU(2), 2I and Sym^n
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
    """Sym^n of g (..., 2, 2) in the orthonormal weight basis e_0 (weight n) ... e_n (weight -n)."""
    a, b, c, d = g[..., 0, 0], g[..., 0, 1], g[..., 1, 0], g[..., 1, 1]
    out = np.zeros(g.shape[:-2] + (n + 1, n + 1), complex)
    for m in range(n + 1):
        for i in range(n - m + 1):
            for j in range(m + 1):
                out[..., i + j, m] += (comb(n - m, i) * comb(m, j) * sqrt(comb(n, m) / comb(n, i + j))
                                       * a**(n - m - i) * c**i * b**(m - j) * d**j)
    return out


def dsym(n):
    """The derivative of Sym^n along t -> exp(t e_i), for the unit quaternions e_i = i, j, k."""
    h, out = 1e-4, []
    for i in range(3):
        f = lambda t: sym(n, su2(np.r_[np.cos(t), np.sin(t) * np.eye(3)[i]]))
        out.append((8 * (f(h) - f(-h)) - (f(2*h) - f(-2*h))) / (12 * h))
    return np.array(out)


def group(s, t):
    els, words, k = [np.array([1., 0, 0, 0])], [()], 0
    while k < len(els):
        for i, g in enumerate((s, t)):
            h = qmul(els[k], g)
            if min(np.abs(np.array(els) - h).max(1)) > 1e-9:
                els.append(h)
                words.append(words[k] + (i,))
        k += 1
    return np.array(els), words


S = np.array([.5, .5, .5, .5])
tq = lambda f: np.array([f / 2, 1 / (2 * f), .5, 0])
QEL, WORDS = group(S, tq(PHI))
QTW = []
for w in WORDS:
    e = np.array([1., 0, 0, 0])
    for i in w:
        e = qmul(e, (S, tq(1 - PHI))[i])
    QTW.append(e)
QTW = np.array(QTW)
G, GP = su2(QEL), su2(QTW)
rot = lambda U: np.real(np.einsum('iab,...bc,jcd,...ad->...ij', SIG, U, SIG, U.conj())) / 2
R3, R4 = rot(G), rot(GP)


def intertwiners(n, R):
    P = np.einsum('gab,gcd->acbd', R.astype(complex), sym(n, G).conj()).reshape((R.shape[1] * (n + 1),) * 2) / len(G)
    w, v = np.linalg.eigh((P + P.conj().T) / 2)
    return [v[:, i].reshape(R.shape[1], n + 1) for i in range(len(w)) if w[i] > .5]


print('1  the group')
tab = {tuple(np.round(q, 6) + 0.): k for k, q in enumerate(QEL)}
prod = np.array([[tab[tuple(np.round(qmul(a, b), 6) + 0.)] for b in QEL] for a in QEL[:20]])
check('120 elements; sqrt5 -> -sqrt5 is a homomorphism (20 x 120 products)', len(QEL) == 120
      and all(np.allclose(QTW[prod[a]], qmul(QTW[a], QTW), atol=1e-9) for a in range(20)))
mult = lambda R, ns: [len(intertwiners(n, R)) for n in ns]
check("levels 1, 3, ..., 13: Q occurs at 1, 11, 13 and Q' at 7, 13; Sym^2 Q' occurs once at level 6",
      mult(G, range(1, 14, 2)) == [1, 0, 0, 0, 0, 1, 1] and mult(GP, range(1, 14, 2)) == [0, 0, 0, 1, 0, 0, 1]
      and mult(R4, [2, 4, 6]) == [0, 0, 1])


# ---------------------------------------------------------------- sections and Newton counts
class Section:
    def __init__(self, T, n, w):
        self.T, self.n, self.W = T, n, np.column_stack([w] + [d @ w for d in dsym(n)])

    def jet(self, x):
        """psi(x) and its derivatives along x e_1, x e_2, x e_3, as columns."""
        return np.einsum('ij,kjl,lm->kim', self.T, sym(self.n, su2(x)), self.W)


def distinct(z, tol=1e-5):
    out = np.zeros((0, 4))
    for p in z:
        if not len(out) or np.abs(out - p).max(1).min() > tol:
            out = np.vstack([out, p])
    return out


def newton(fun, starts, steps=60):
    """Solve a 3-component system on S^3 from many starts. fun(x) -> value (k,3), Jacobian (k,3,3)."""
    x = rng.normal(size=(starts, 4))
    x /= np.linalg.norm(x, axis=1)[:, None]
    for _ in range(steps):
        f, J = fun(x)
        st = -np.einsum('kij,kj->ki', np.linalg.pinv(J, rcond=1e-10), f)
        L = np.maximum(np.linalg.norm(st, axis=1), 1e-300)
        st *= (np.minimum(L, .15) / L)[:, None]
        L = np.linalg.norm(st, axis=1)
        x = qmul(x, np.column_stack([np.cos(L), np.sinc(L / pi)[:, None] * st]))
        x /= np.linalg.norm(x, axis=1)[:, None]
    f, J = fun(x)
    ok = np.linalg.norm(f, axis=1) < 1e-9
    return x[ok]


real4 = lambda z: np.stack([z[:, 0].real, z[:, 0].imag, z[:, 1].real, z[:, 1].imag], 1)


def degree(sec, starts=6000):
    """Signed count of the preimages of a random point y of S^3 under psi/|psi|; (degree, number of preimages)."""
    y = rng.normal(size=4)
    y /= np.linalg.norm(y)
    N = np.linalg.svd(y[None])[2][1:]                     # orthonormal basis of y's complement
    if np.linalg.det(np.vstack([y, N])) < 0:
        N[0] *= -1

    def fun(x):
        j = real4(sec.jet(x))                             # (k, 4, 4): value and three derivatives
        r = j[:, :, 0] @ y
        t = np.einsum('ai,kim->kam', N, j)
        s = np.einsum('i,kim->km', y, j)[:, None, 1:]
        sg = np.where(np.abs(r) < 1e-9, 1e-9, r)[:, None, None]
        return t[:, :, 0] / sg[:, :, 0], (t[:, :, 1:] - t[:, :, :1] * s / sg) / sg
    z = newton(fun, starts)
    z = z[real4(sec.jet(z))[:, :, 0] @ y > 0]             # the ray, not the line
    z = distinct(z)
    return int(np.sign(np.linalg.det(fun(z)[1])).sum()), len(z)


print('2  R1')
I1, I11 = intertwiners(1, G)[0], intertwiners(11, G)[0]
unit = lambda n, k: np.eye(n + 1, dtype=complex)[k]
OR = degree(Section(I1, 1, unit(1, 0)), 300)[0]
rnd = lambda n: (lambda z: z / np.linalg.norm(z))(rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1))
d = [OR * degree(Section(I1, 1, rnd(1)), 300)[0] for _ in range(4)]
check('R1 lowest level, four random members: degree 1', abs(OR) == 1 and d == [1] * 4, str(d))
d11, n11 = degree(Section(I11, 11, unit(11, 0)), 12000)
check('R1 level 11, holomorphic member: degree 121 = 11^2', OR * d11 == 121, f'{OR*d11}, from {n11} preimages')

print('3  R2')
T7 = intertwiners(7, GP)[0]
d7, n7 = degree(Section(T7, 7, unit(7, 0)))
check('R2 lowest level, holomorphic member F: degree 49 = 7^2', OR * d7 == 49, f'{OR*d7}, from {n7} preimages')


def carry(axis):
    """x with x z x^-1 = axis."""
    a = np.array(axis, float) / np.linalg.norm(axis)
    h = np.r_[1 + a[2], np.cross([0, 0, 1], a)]
    return (h / np.linalg.norm(h))[None]


axes = {}
for q in QEL:                                             # one axis per rotation order
    if 1e-9 < np.linalg.norm(q[1:]):
        axes.setdefault(round(2 * pi / (2 * np.arccos(min(1, abs(q[0])))), 6), q[1:])
five, three = axes[5.0], axes[3.0]
val = lambda k, ax: np.linalg.norm(Section(T7, 7, unit(7, k)).jet(carry(ax))[:, :, 0])
check('R2 weight states 5 and 1 vanish on a five-fold axis, weight 3 on a three-fold axis',
      max(val(1, five), val(3, five), val(2, three)) < 1e-12 and val(0, five) > .1 and val(0, three) > .1)

def pencil(w, starts=4000, steps=60):
    """Zeros of (1 - t)F + t psi_w on S^3 x (0, 1). They fall in free orbits of 120, so one point per orbit is
    enough; each orbit moves the degree by 120. Returns the degree of psi_w and the number of orbits."""
    A, B = Section(T7, 7, unit(7, 0)), Section(T7, 7, w / np.linalg.norm(w))
    x, t = rng.normal(size=(starts, 4)), rng.uniform(0, 1, starts)
    x /= np.linalg.norm(x, axis=1)[:, None]

    def jet(x, t):
        a, b = real4(A.jet(x)), real4(B.jet(x))
        j = (1 - t)[:, None, None] * a + t[:, None, None] * b
        return j[:, :, 0], np.concatenate([j[:, :, 1:], (b - a)[:, :, :1]], 2)
    for _ in range(steps):
        f0, J = jet(x, t)
        st = -np.einsum('kij,kj->ki', np.linalg.pinv(J, rcond=1e-10), f0)
        L = np.maximum(np.linalg.norm(st, axis=1), 1e-300)
        st *= (np.minimum(L, .15) / L)[:, None]
        L = np.linalg.norm(st[:, :3], axis=1)
        x = qmul(x, np.column_stack([np.cos(L), np.sinc(L / pi)[:, None] * st[:, :3]]))
        x /= np.linalg.norm(x, axis=1)[:, None]
        t = t + st[:, 3]
    f0, J = jet(x, t)
    ok = (np.linalg.norm(f0, axis=1) < 1e-10) & (t > 0) & (t < 1)
    reps = []
    for p, tt, dd in zip(x[ok], t[ok], np.linalg.det(J[ok])):
        if not any(abs(tt - r[1]) < 1e-6 and np.abs(qmul(QEL, r[0]) - p).max(1).min() < 1e-5 for r in reps):
            reps.append((p, tt, dd))
    return 49 - 120 * OR * int(sum(np.sign(r[2]) for r in reps)), len(reps)


def volume_degree(sec, Nc=72, Na=144):
    """Round 1's method: the integral of the pulled-back volume form."""
    u, w = np.polynomial.legendre.leggauss(Nc)
    a = 2 * pi * np.arange(Na) / Na
    A, B = (m.ravel() for m in np.meshgrid(a, a))
    tot = 0.
    for uu, ww in zip((u + 1) / 2, w / 2):
        c, s = sqrt(1 - uu), sqrt(uu)
        j = real4(sec.jet(np.column_stack([c*np.cos(A), c*np.sin(A), s*np.cos(B), s*np.sin(B)])))
        tot += ww * (np.linalg.det(j) / np.linalg.norm(j[:, :, 0], axis=1)**4).mean()
    return OR * tot


W49 = np.array([2j, 0, 1 - 2j, 2, -2 - 2j, -1j, -2 + 1j, -1 + 1j])
W71 = np.array([2 - 1j, 1 - 2j, 1 + 2j, -1 - 2j, 1 + 2j, -1 - 1j, -1 + 2j, -1j])
for W, want in ((W49, 49), (W71, -71)):
    a, b, v = pencil(W), pencil(W), volume_degree(Section(T7, 7, W / np.linalg.norm(W)))
    check(f'R2 lowest level, a member of degree {want}: the zero count, run twice, and the volume integral agree',
          a[0] == b[0] == want and abs(v - want) < .5, f'{a[0]} from {a[1]} orbit(s); integral {v:.2f}')
others = [(lambda w: (pencil(w)[0], pencil(w)[0]))(rnd(7)) for _ in range(4)]
check('R2 lowest level, four random members: the count repeats', all(a == b for a, b in others), str([a for a, _ in others]))

print('4  R4, the zonal branch')


def f(n, c=3 * PHI**2):
    x, y, z = np.moveaxis(n, -1, 0)
    return 2 * np.stack([x * (-PHI*x*x + c*y*y - 3*z*z), y * (-PHI*y*y + c*z*z - 3*x*x), z * (-PHI*z*z + c*x*x - 3*y*y)], -1)


n0 = rng.normal(size=(50, 3))
n0 /= np.linalg.norm(n0, axis=1)[:, None]


def aligned(fun):
    """The rotations of this 2I and of the twin, matched to f's axes: try the two cubic settings of the icosahedron."""
    best = 9.
    for P in (np.eye(3), np.eye(3)[[1, 0, 2]]):
        for P2 in (np.eye(3), np.eye(3)[[1, 0, 2]]):
            A, B = P @ R3 @ P.T, P2 @ R4 @ P2.T
            best = min(best, max(np.abs(fun(n0 @ A[k].T) - fun(n0) @ B[k].T).max() for k in range(120)))
    return best


check("f(R3(g)n) = R4(g)f(n) for all 120 elements", aligned(f) < 1e-12, f'{aligned(f):.1e}')
circ = np.linalg.det([[-PHI, 3*PHI**2, -3], [-3, -PHI, 3*PHI**2], [3*PHI**2, -3, -PHI]])
check('f has no zero: the system in (x^2, y^2, z^2) is nonsingular, and the cases with a zero coordinate fail by sign',
      abs(circ) > 1, f'determinant {circ:.3f}')
Y2 = 3 * (PHI**3 + 3) / (10 * PHI**2)
X2 = PHI**2 - PHI * Y2 / 3
pre = [(0, 0, -1)] + [(0, s*sqrt(3*PHI), -1) for s in (1, -1)] + [(s*sqrt(X2), t*sqrt(Y2), 1) for s in (1, -1) for t in (1, -1)]
sg = []
for p in pre:
    p = np.array(p, float) / np.linalg.norm(p)
    u = np.cross(p, [.3, .5, .81])
    u /= np.linalg.norm(u)
    v, h = np.cross(p, u), 1e-6
    v0 = f(p)
    assert abs(v0[0]) + abs(v0[1]) < 1e-12 and v0[2] > 0
    sg.append(int(np.sign(np.linalg.det([v0, f(p + h*u) - f(p - h*u), f(p + h*v) - f(p - h*v)]))))
check('the direction (0, 0, 1) has seven preimages, all of sign +1: degree 7, Hopf invariant 7^2 = 49', sg == [1] * 7, str(sg))
T6 = intertwiners(6, R4)[0]
x = rng.normal(size=(4000, 4))
x /= np.linalg.norm(x, axis=1)[:, None]
zon = Section(T6, 6, unit(6, 3)).jet(x)[:, :, 0]
ax = rot(su2(x))[:, :, 2]
dev = min(np.ptp((np.linalg.norm(zon, axis=1) / np.linalg.norm(f(ax @ P.T), axis=1))) for P in (np.eye(3), np.eye(3)[[1, 0, 2]]))
check('the zonal section v0 of R4 is f(x z x^-1) up to a constant (norms, 4000 points)', dev < 1e-12, f'{dev:.1e}')

print('5  the real structure')
D6 = dsym(6)
TH = np.zeros((7, 7))
for m in range(7):
    TH[6 - m, m] = (-1)**m                                # Theta v = TH conj(v), time reversal on spin 3
comm = max(np.abs(TH @ d.conj() - d @ TH).max() for d in D6)
hexa = (unit(6, 0) + unit(6, 6)) / sqrt(2)
fix = lambda w: min(np.linalg.norm(TH @ w.conj() - s * w) for s in (1, -1))
check('Theta commutes with right SU(2), Theta^2 = 1, and fixes v0 and v3 + v-3 up to sign',
      comm < 1e-9 and np.allclose(TH @ TH, np.eye(7)) and fix(unit(6, 3)) < 1e-12 and fix(hexa) < 1e-12)


def realness(w):
    p = Section(T6, 6, w).jet(x)[:, :, 0]
    s = (p * p).sum(1)
    k = np.argmax(np.abs(s))
    return np.abs((p * np.exp(-.5j * np.angle(s[k]))).imag).max()


check('both sections are real up to one global phase (4000 points)', max(realness(unit(6, 3)), realness(hexa)) < 1e-12)

print('6  R4, the hexagon branch')
H6 = Section(T6, 6, hexa)
s0 = (H6.jet(x)[:, :, 0]**2).sum(1)
PH6 = np.exp(-.5j * np.angle(s0[np.argmax(np.abs(s0))]))


def hfun(y):
    j = (PH6 * H6.jet(y)).real
    return j[:, :, 0], j[:, :, 1:]


z = distinct(newton(hfun, 20000))
det = np.linalg.det(hfun(z)[1])
check('240 zeros on S^3, two on S^3/2I, all simple, 120 of each sign', len(z) == 240 and (det > 0).sum() == 120
      and np.abs(det).min() > .1, f'{len(z)} zeros, |det| from {np.abs(det).min():.4f} to {np.abs(det).max():.4f}')
turn = qmul(z, np.r_[np.cos(pi/6), 0, 0, np.sin(pi/6)])   # rotate by pi/3 about the hexagon's axis
near = np.array([np.abs(z - t).max(1).argmin() for t in turn])
check('the turn by pi/3 carries zeros to zeros of the opposite sign', np.abs(z[near] - turn).max() < 1e-6
      and (np.sign(det[near]) == -np.sign(det)).all())


def stabiliser(p):
    """Order of the group of rotations r in the hexagon's D6 with p r p^-1 in A5."""
    d6 = [np.r_[np.cos(k*pi/6), 0, 0, np.sin(k*pi/6)] for k in range(6)]
    d6 += [np.r_[0, np.cos(k*pi/6), np.sin(k*pi/6), 0] for k in range(6)]
    conj = [qmul(qmul(p, r), p * [1, -1, -1, -1]) for r in d6]
    return sum(min(np.abs(QEL - c).max(1).min(), np.abs(QEL + c).max(1).min()) < 1e-6 for c in conj)


check('every zero sits where a D3 of the hexagon meets a D3 of A5 (order 6)', {stabiliser(p) for p in z} == {6})

print('7  R1, from degree 1 to degree 121')
arg = pi / 2 * sqrt(143 / 3)
check('at T = pi/(2 w1) the level-1 part is gone and the level-11 part remains', abs(sin(arg)) > .9,
      f'sin(w11 T) = {sin(arg):.4f}, with w1 = sqrt(3) c/R and w11 = sqrt(143) c/R')

print('arms')
arm("the degree-7 map typed with Q in place of Q'", not intertwiners(7, G))
arm('f with 3 phi^2 replaced by 3 phi', aligned(lambda n: f(n, 3 * PHI)) > 1e-3)
arm('a generic complex state in place of the hexagon is not real', realness(rnd(6)) > 1e-3)
arm('the R2 map in place of the R1 map at level 7 against degree 1 mod 120', (OR * d7 - 1) % 120 != 0)
print('FAILED: ' + '; '.join(FAIL) if FAIL else 'all checks hold; all four arms caught')
sys.exit(bool(FAIL))
