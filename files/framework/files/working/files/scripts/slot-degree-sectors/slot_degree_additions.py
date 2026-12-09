#!/usr/bin/env python3
"""The checks added to The Slot Degree Sectors in v2, after the units' first review.

  1  Lemma 7's multiplicity from the characters, class by class: Q in Sym^11 Q is (24 + 24 + 72)/120 = 1;
     Q' in Sym^13 Q once; no linear map from Q to Q'
  2  the level-11 field G: |G|^2 = 7/25 over a vertex, with ||G||^2 = V, against the sampled least norm
  3  Proposition 9's winding: W(u) = (1/24 pi^2) int_{S^3} tr(U^-1 dU)^3 for the frame U with first column u,
     in the orientation that gives the R1 inclusion degree +1, for the R1 fields of levels 1 and 11, R2's F and an
     R2 member of degree -71: W = deg, so cs = -(1/24 pi^2) int_X tr A^3 = -deg/120
  4  Corollary 8': R2 from level 7 to level 13: the level-13 field has degree 169 and its least norm is positive;
     sin(w13 pi/(2 w7)) = 0.369
  5  the hexagon: the four points of S^3/2I where a D3 of the hexagon lines up with a D3 of A5; the profile
     vanishes at the two where its fixing D3 does and not at the other two; the projector's diagonal there;
     the derivatives' sizes and the Jacobian

Degrees are counted as in the reviewing unit's slot_degree_checks.py, whose group, Sym^n, section and Newton code
this script copies. Python 3 and numpy. Usage: python3 -I -B slot_degree_additions.py [seed]   (default 1)
Arms: four deliberate errors, each of which must be caught."""
import sys
from math import comb, cos, pi, sin, sqrt
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
PHI = (1 + sqrt(5)) / 2
FAIL = []
V = 2 * pi**2 / 120


def check(name, ok, note=''):
    print(f"{'ok  ' if ok else 'FAIL'} {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAIL.append(name)


def arm(name, caught):
    print(f"arm  {name}: {'caught, as it must be' if caught else 'NOT CAUGHT'}", flush=True)
    if not caught:
        FAIL.append('arm: ' + name)


# ---------------------------------------------------------------- 1. characters
CLASSES = [(0, 1), (pi, 1), (pi/5, 12), (2*pi/5, 12), (3*pi/5, 12), (4*pi/5, 12), (pi/3, 20), (2*pi/3, 20), (pi/2, 30)]
chi_k = lambda k, th: (k + 1.) if th == 0 else (k + 1.) * (-1)**k if th == pi else sin((k + 1) * th) / sin(th)
chiQ = lambda th: 2 * cos(th)
chiQp = lambda th: 2 * cos(3 * th) if th in (pi/5, 2*pi/5, 3*pi/5, 4*pi/5) else 2 * cos(th)   # Galois twin: pi/5 <-> 3pi/5


def contrib(k, chi):
    return [n * chi_k(k, th) * chi(th) for th, n in CLASSES]


print('1  the characters')
c = contrib(11, chiQ)
check('Q in Sym^11 Q: identity 24, central element 24, the four five-fold classes 72, the rest 0',
      abs(c[0] - 24) < 1e-9 and abs(c[1] - 24) < 1e-9 and abs(sum(c[2:6]) - 72) < 1e-9 and max(map(abs, c[6:])) < 1e-9,
      f'{[round(v, 9) + 0 for v in c]}')
mQp = lambda k: round(sum(contrib(k, chiQp)) / 120, 9)
check("Q' in Sym^k Q: 0 at k = 1, once at k = 7 and at k = 13", mQp(1) == 0 and mQp(7) == 1 and mQp(13) == 1,
      f'{[mQp(k) for k in (1, 7, 13)]}')

# ---------------------------------------------------------------- SU(2), 2I, its twin, Sym^n, sections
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
    a, b, c_, d = g[..., 0, 0], g[..., 0, 1], g[..., 1, 0], g[..., 1, 1]
    out = np.zeros(g.shape[:-2] + (n + 1, n + 1), complex)
    for m in range(n + 1):
        for i in range(n - m + 1):
            for j in range(m + 1):
                out[..., i + j, m] += (comb(n - m, i) * comb(m, j) * sqrt(comb(n, m) / comb(n, i + j))
                                       * a**(n - m - i) * c_**i * b**(m - j) * d**j)
    return out


def dsym(n):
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
G2, GP = su2(QEL), su2(QTW)
rot = lambda U: np.real(np.einsum('iab,...bc,jcd,...ad->...ij', SIG, U, SIG, U.conj())) / 2
R4 = rot(GP)


def intertwiners(n, R):
    P = np.einsum('gab,gcd->acbd', R.astype(complex), sym(n, G2).conj()).reshape((R.shape[1] * (n + 1),) * 2) / len(G2)
    w, v = np.linalg.eigh((P + P.conj().T) / 2)
    return [v[:, i].reshape(R.shape[1], n + 1) for i in range(len(w)) if w[i] > .5]


class Section:
    def __init__(self, T, n, w):
        self.T, self.n, self.W = T, n, np.column_stack([w] + [d @ w for d in dsym(n)])

    def jet(self, x):
        return np.einsum('ij,kjl,lm->kim', self.T, sym(self.n, su2(x)), self.W)


def distinct(z, tol=1e-5):
    out = np.zeros((0, 4))
    for p in z:
        if not len(out) or np.abs(out - p).max(1).min() > tol:
            out = np.vstack([out, p])
    return out


def newton(fun, starts, steps=60):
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
    return x[np.linalg.norm(f, axis=1) < 1e-9]


real4 = lambda z: np.stack([z[:, 0].real, z[:, 0].imag, z[:, 1].real, z[:, 1].imag], 1)


def degree(sec, starts=6000):
    y = rng.normal(size=4)
    y /= np.linalg.norm(y)
    N = np.linalg.svd(y[None])[2][1:]
    if np.linalg.det(np.vstack([y, N])) < 0:
        N[0] *= -1

    def fun(x):
        j = real4(sec.jet(x))
        r = j[:, :, 0] @ y
        t = np.einsum('ai,kim->kam', N, j)
        s = np.einsum('i,kim->km', y, j)[:, None, 1:]
        sg = np.where(np.abs(r) < 1e-9, 1e-9, r)[:, None, None]
        return t[:, :, 0] / sg[:, :, 0], (t[:, :, 1:] - t[:, :, :1] * s / sg) / sg
    z = newton(fun, starts)
    z = distinct(z[real4(sec.jet(z))[:, :, 0] @ y > 0])
    return int(np.sign(np.linalg.det(fun(z)[1])).sum()), len(z)


unit = lambda n, k: np.eye(n + 1, dtype=complex)[k]
I1, I11 = intertwiners(1, G2)[0], intertwiners(11, G2)[0]
T7, T13 = intertwiners(7, GP)[0], intertwiners(13, GP)[0]
F1s, Gs = Section(I1, 1, unit(1, 0)), Section(I11, 11, unit(11, 0))
OR = degree(F1s, 300)[0]                                  # orientation: the R1 inclusion has degree +1

# Quadrature on S^3 (Hopf coordinates; exact for the degrees used), with weights averaging over S^3.
u, wq = np.polynomial.legendre.leggauss(48)
ang = 2 * pi * np.arange(64) / 64
A_, B_ = (m.ravel() for m in np.meshgrid(ang, ang))
PTS, WTS = [], []
for uu, ww in zip((u + 1) / 2, wq / 2):
    c0, s0 = sqrt(1 - uu), sqrt(uu)
    PTS.append(np.column_stack([c0*np.cos(A_), c0*np.sin(A_), s0*np.cos(B_), s0*np.sin(B_)]))
    WTS.append(np.full(len(A_), ww / len(A_)))
PTS, WTS = np.vstack(PTS), np.concatenate(WTS)

# ---------------------------------------------------------------- 2. |G| over a vertex
print('2  the level-11 field')
gv = Gs.jet(PTS)[:, :, 0]
scaleG = 1 / sqrt(float((WTS * (np.abs(gv)**2).sum(1)).sum()))
axes5 = [q[1:] / np.linalg.norm(q[1:]) for q in QEL if abs(abs(q[0]) - cos(pi/5)) < 1e-9]


def carry(a):
    h = np.r_[1 + a[2], np.cross([0, 0, 1], a)]
    return h / np.linalg.norm(h)


atv = [float(np.linalg.norm(Gs.jet(carry(a)[None])[0, :, 0]) * scaleG) for a in axes5]
x = rng.normal(size=(200000, 4))
x /= np.linalg.norm(x, axis=1)[:, None]
smin = float(np.linalg.norm(Gs.jet(x)[:, :, 0], axis=1).min() * scaleG)
check('|G|^2 = 7/25 over every vertex (the 12 five-fold directions), with ||G||^2 = V',
      max(abs(v**2 - 7/25) for v in atv) < 1e-10, f'{atv[0]**2:.12f}')
check('no sampled point lies below the vertex value (200000 points); that the vertices are the minimum is numerical',
      smin >= sqrt(7)/5 - 1e-9, f'sampled least {smin:.6f}, sqrt7/5 = {sqrt(7)/5:.6f}')

# ---------------------------------------------------------------- 3. the winding of the frame
print('3  the winding of the frame')


def winding(sec, normalise=True, Nc=72, Na=144, factor=3):
    """(1/24 pi^2) int_{S^3} tr(U^-1 dU)^3, U the SU(2) frame with first column u = psi/|psi|: Hopf coordinates,
    Gauss-Legendre in |z2|^2, looped over its nodes. With normalise=False, psi is divided by its root-mean-square."""
    uu_, ww_ = np.polynomial.legendre.leggauss(Nc)
    a = 2 * pi * np.arange(Na) / Na
    Aa, Bb = (m.ravel() for m in np.meshgrid(a, a))
    rms = 1.
    if not normalise:
        rms = sqrt(float((WTS * (np.abs(sec.jet(PTS)[:, :, 0])**2).sum(1)).sum()))
    tot = 0.
    for uu, ww in zip((uu_ + 1) / 2, ww_ / 2):
        c0, s0 = sqrt(1 - uu), sqrt(uu)
        j = sec.jet(np.column_stack([c0*np.cos(Aa), c0*np.sin(Aa), s0*np.cos(Bb), s0*np.sin(Bb)]))
        p = j[:, :, 0]
        r = np.linalg.norm(p, axis=1) if normalise else np.full(len(p), rms)
        un = p / r[:, None]
        du = j[:, :, 1:] / r[:, None, None]
        if normalise:
            du = du - un[:, :, None] * np.real(np.einsum('ki,kim->km', un.conj(), j[:, :, 1:]))[:, None, :] / r[:, None, None]
        U = np.stack([np.stack([un[:, 0], -un[:, 1].conj()], 1), np.stack([un[:, 1], un[:, 0].conj()], 1)], 1)
        dU = np.stack([np.stack([du[:, 0], -du[:, 1].conj()], 1), np.stack([du[:, 1], du[:, 0].conj()], 1)], 1)
        Ui = np.conj(np.swapaxes(U, 1, 2)) if normalise else np.linalg.inv(U)
        A = [Ui @ dU[:, :, :, i] for i in range(3)]
        tr3 = factor * np.trace(A[0] @ (A[1] @ A[2] - A[2] @ A[1]), axis1=1, axis2=2)
        tot += ww * float(np.real(tr3).mean())
    return float(tot * 2 * pi**2 / (24 * pi**2))


W71 = np.array([2 - 1j, 1 - 2j, 1 + 2j, -1 - 2j, 1 + 2j, -1 - 1j, -1 + 2j, -1j])
ws = [OR * winding(s_) for s_ in (F1s, Gs, Section(T7, 7, unit(7, 0)), Section(T7, 7, W71 / np.linalg.norm(W71)))]
check('W = deg: 1, 121, 49 and -71, each within 0.5 (a quadrature); the right-translation frame has orientation sign OR', all(abs(w - t) < .5 for w, t in zip(ws, (1, 121, 49, -71))),
      f'{[round(w, 4) for w in ws]}, OR = {OR}')

# ---------------------------------------------------------------- 4. R2 from level 7 to level 13
print("4  R2, from degree 49 to degree 169")
H13 = Section(T13, 13, unit(13, 0))
d13, n13 = degree(H13, 14000)
check('the holomorphic level-13 field has degree 169 = 13^2 = 49 + 120', OR * d13 == 169, f'{OR*d13}, from {n13} preimages')
m13 = float(np.linalg.norm(H13.jet(x)[:, :, 0], axis=1).min() / sqrt(float((WTS * (np.abs(H13.jet(PTS)[:, :, 0])**2).sum(1)).sum())))
check('its sampled least norm is positive (relative to its root-mean-square)', m13 > .05, f'{m13:.6f}')
s13 = sin(sqrt(13 * 15) * pi / (2 * sqrt(7 * 9)))
check('at T = pi/(2 w7) the level-7 part is gone and sin(w13 T) is not 0', abs(cos(sqrt(63) * pi / (2 * sqrt(63)))) < 1e-15 and abs(s13) > .3,
      f'sin(w13 T) = {s13:.4f}')

# ---------------------------------------------------------------- 5. the hexagon
print('5  the hexagon')
T6 = intertwiners(6, R4)[0]
hexa = (unit(6, 0) + unit(6, 6)) / sqrt(2)
H6 = Section(T6, 6, hexa)
s0 = (H6.jet(x[:4000])[:, :, 0]**2).sum(1)
PH6 = np.exp(-.5j * np.angle(s0[np.argmax(np.abs(s0))]))
rz = lambda t: np.r_[np.cos(t / 2), 0, 0, np.sin(t / 2)]
half = lambda t: np.r_[0, np.cos(t / 2), np.sin(t / 2), 0]
D3 = {'a': [rz(0), rz(2*pi/3), rz(4*pi/3), half(0), half(2*pi/3), half(4*pi/3)],
      'b': [rz(0), rz(2*pi/3), rz(4*pi/3), half(pi/3), half(pi), half(5*pi/3)]}
y = x[:50]
act = {k: [('+' if np.allclose(H6.jet(qmul(y, r))[:, :, 0], H6.jet(y)[:, :, 0]) else
            '-' if np.allclose(H6.jet(qmul(y, r))[:, :, 0], -H6.jet(y)[:, :, 0]) else '?') for r in D[3:]] for k, D in D3.items()}
check("of the hexagon's two D3 subgroups about its axis, one fixes the profile and the other's half-turns reverse it",
      sorted(map(tuple, act.values())) == [('+',) * 3, ('-',) * 3], str(act))
fix = [k for k in act if act[k][0] == '+'][0]
inA5 = lambda c: min(np.abs(QEL - c).max(1).min(), np.abs(QEL + c).max(1).min()) < 1e-6
ax3 = [q[1:] / np.linalg.norm(q[1:]) for q in QEL if abs(abs(q[0]) - .5) < 1e-9]
ax2 = [q[1:] for q in QEL if abs(q[0]) < 1e-9]


def frame(a, b):
    M = np.column_stack([b, np.cross(a, b), a])
    K = np.array([[M[0, 0]-M[1, 1]-M[2, 2], M[0, 1]+M[1, 0], M[0, 2]+M[2, 0], M[2, 1]-M[1, 2]],
                  [M[0, 1]+M[1, 0], M[1, 1]-M[0, 0]-M[2, 2], M[1, 2]+M[2, 1], M[0, 2]-M[2, 0]],
                  [M[0, 2]+M[2, 0], M[1, 2]+M[2, 1], M[2, 2]-M[0, 0]-M[1, 1], M[1, 0]-M[0, 1]],
                  [M[2, 1]-M[1, 2], M[0, 2]-M[2, 0], M[1, 0]-M[0, 1], M[0, 0]+M[1, 1]+M[2, 2]]]) / 3
    v = np.linalg.eigh(K)[1][:, -1]
    return np.r_[v[3], v[0], v[1], v[2]]


cands = [qmul(frame(a, s * b), rz(t)) for a in ax3 for b in ax2 if abs(a @ b) < 1e-9 for s in (1, -1)
         for t in (0, pi/6, -pi/6, pi/2, -pi/2, pi)]


def reps(ps):
    out = []
    for p in ps:
        if not any(min(np.abs(qmul(QEL, r) - p).max(1).min(), np.abs(qmul(QEL, r) + p).max(1).min()) < 1e-6 for r in out):
            out.append(p)
    return out


pts = {k: reps([p for p in cands if all(inA5(qmul(qmul(p, r), p * [1, -1, -1, -1])) for r in D)]) for k, D in D3.items()}
nrm = {k: [float(np.linalg.norm(H6.jet(p[None])[0, :, 0])) for p in v] for k, v in pts.items()}
other = [k for k in D3 if k != fix][0]
check('two points of S^3/2I for each D3: the profile vanishes at the fixing one\'s and not at the other\'s',
      len(pts[fix]) == 2 and len(pts[other]) == 2 and max(nrm[fix]) < 1e-12 and min(nrm[other]) > .1,
      f'norms {[round(v, 4) for v in nrm[fix]]} and {[round(v, 4) for v in nrm[other]]}')
p = pts[fix][0]
P = sym(6, su2(p[None]))[0]
Pd = 3 * np.real(np.diag(P.conj().T @ (T6.conj().T @ T6) @ P))
check("R4's projector in spin 3 at a zero, scaled to rank 3: diagonal 4/9, 1/3, 2/3, 1/9 at weights +-3, +-2, +-1, 0",
      np.allclose(Pd, [4/9, 1/3, 2/3, 1/9, 2/3, 1/3, 4/9], atol=1e-9), str(np.round(Pd, 9)))
j = (PH6 * H6.jet(p[None])[0]).real
sz = (j[:, 1:]**2).sum(0)
dets = [float(np.linalg.det((PH6 * H6.jet(q[None])[0]).real[:, 1:])) for q in pts[fix]]
check('the derivatives across and along the axis are nonzero, and the Jacobians at the two zeros are opposite and nonzero',
      min(sz) > .1 and abs(dets[0] + dets[1]) < 1e-9 and abs(dets[0]) > .1,
      f'squared sizes {np.round(sz, 6)}, Jacobians {np.round(dets, 4)}')

# ---------------------------------------------------------------- arms
print('arms')
arm("the trivial character in place of Q's: no multiplicity one at level 11", round(sum(contrib(11, lambda th: 1.)) / 120, 9) != 1)
arm('|G|^2 = 1/4 in place of 7/25 over a vertex', abs(atv[0]**2 - 1/4) > 1e-3)
arm('the factor 3 of the antisymmetrised trace dropped: the inclusion\'s winding is not an integer',
    abs(abs(winding(F1s, Nc=16, Na=32, factor=1)) - 1) > .5)
arm("the other D3's points in place of the fixing one's: the profile does not vanish", min(nrm[other]) > .1)
print('FAILED: ' + '; '.join(FAIL) if FAIL else 'all checks hold; all four arms caught')
sys.exit(bool(FAIL))
