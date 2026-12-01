#!/usr/bin/env python3
"""Checks behind projective-completion.md (§VII.3): the equality cases of the R4/R5 common-density bound.

On the lift, the lowest-level fields of R4 and R5 are phi_4(x) = P_3 D3(x) u_4 and phi_5(x) = P_4 D3(x) u_5, with D3 the
spin-3 representation of SU(2) (unit quaternions), P_3 and P_4 the projectors of V_3 onto its 2I-summands of dimension
3 (R4) and 4 (R5), and u_4, u_5 in V_3 free. The page's claim: the combined density |phi_4|^2 + |phi_5|^2 is constant
exactly when the spin-6 parts (u_4 u_4^+)_6 and (u_5 u_5^+)_6 agree, and such pairs exist at charge ratios other than 3:4.

Checks (exit 1 on any failure):
  P1  the binary icosahedral group, by closure from two generators, has 120 elements; D^j is a homomorphism (j = 1/2, 3)
  P2  V_3 restricted to 2I splits 3 + 4; P_3 and P_4 commute with 2I and sum to the identity
  P3  under conjugation End(V_3) holds spins 0 to 6 once each; P_3 has components at spins 0 and 6 only;
      |(P_3)_6|^2 = |(P_4)_6|^2 = 12/7 and (P_3)_6 = -(P_4)_6
  P4  calibration against Standing-Wave Branches: 924 r6 on Table 2's representatives; Lemma 3.1's beta = 28/39 (R4)
      and 21/52 (R5) from |(P)_6|^2 by Schur orthogonality; Monte Carlo Q(v_0) in R4 and the masses 3/7 and 4/7
  P5  time reversal Theta u = exp(-i pi J_y) conj(u): it reverses J, commutes with P_3 and P_4, multiplies the spin-L
      part of uu^+ by (-1)^L, and leaves each slot's density |P D3(x) u| unchanged pointwise
  P6  the criterion: on 400 sampled points the combined density is constant exactly when the spin-6 parts agree, for the
      matched pair and seven others, with the stated mass ratios 3|u_4|^2 : 4|u_5|^2
  P7  arms, which must come out not constant with unequal spin-6 parts
  P8  at equal norms, every converged least-squares solution u_5 of (u_5 u_5^+)_6 = (u_4 u_4^+)_6, for six random u_4,
      is u_4 or Theta u_4 up to phase (a numerical search: INFERRED, not a proof)
  P9  1/924 <= r6 <= 463/924 on sampled unit vectors (a spot check of the least and greatest values Standing-Wave
      Branches cites in its section 1), and every ratio found lies in [3/(4 sqrt 463), 3 sqrt(463)/4]

Python 3 with numpy and scipy; about five seconds.
"""
import sys
from fractions import Fraction

import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares

rng = np.random.default_rng(20261201)
results = []


def report(tag, text, ok):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {tag} {text}")


# P1: 2I by closure; quaternions (w, x, y, z) map to SU(2) as q0 I + i (q3 sx + q2 sy + q1 sz)
phi = (1 + 5 ** 0.5) / 2


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2])


group = [np.array([1., 0, 0, 0])]
frontier = list(group)
gens = [np.array([.5, .5, .5, .5]), np.array([phi / 2, 1 / (2 * phi), .5, 0.])]
while frontier and len(group) <= 200:
    new = []
    for g in frontier:
        for s in gens:
            h = qmul(g, s)
            if not any(np.allclose(h, k, atol=1e-9) for k in group):
                group.append(h)
                new.append(h)
    frontier = new


def spin(j):
    ms = np.arange(j, -j - 1, -1)
    Jp = np.zeros((len(ms), len(ms)), complex)
    for a in range(1, len(ms)):
        Jp[a - 1, a] = np.sqrt(j * (j + 1) - ms[a] * (ms[a] + 1))
    return (Jp + Jp.conj().T) / 2, (Jp - Jp.conj().T) / 2j, np.diag(ms).astype(complex)


J3, Jh = spin(3), spin(0.5)


def D(q, J):
    v = np.array([q[3], q[2], q[1]])
    s = np.linalg.norm(v)
    if s < 1e-14:
        return np.eye(J[0].shape[0]) * (1.0 if q[0] > 0 else (-1.0) ** round(2 * J[2][0, 0].real))
    theta = 2 * np.arctan2(s, q[0])
    n = v / s
    return expm(1j * theta * (n[0] * J[0] + n[1] * J[1] + n[2] * J[2]))


def haar():
    q = rng.normal(size=4)
    return q / np.linalg.norm(q)


err = max(np.abs(D(qmul(p, q), J) - D(p, J) @ D(q, J)).max()
          for p, q in ((haar(), haar()) for _ in range(20)) for J in (Jh, J3))
report('P1', f'2I has {len(group)} elements; D^(1/2) and D^3 are homomorphisms', len(group) == 120 and err < 1e-10)

# P2: the 2I-summands, from the average of a random Hermitian matrix over 2I
DG = [D(g, J3) for g in group]
H = rng.normal(size=(7, 7)) + 1j * rng.normal(size=(7, 7))
w, V = np.linalg.eigh(sum(d @ (H + H.conj().T) @ d.conj().T for d in DG) / 120)
cut = int(np.argmax(np.diff(w))) + 1
lo, hi = V[:, :cut], V[:, cut:]
B3, B4 = (lo, hi) if lo.shape[1] == 3 else (hi, lo)
P3, P4 = B3 @ B3.conj().T, B4 @ B4.conj().T
ok = sorted((lo.shape[1], hi.shape[1])) == [3, 4] and np.ptp(w[:cut]) < 1e-9 and np.ptp(w[cut:]) < 1e-9
ok = ok and np.abs(P3 + P4 - np.eye(7)).max() < 1e-9 and max(np.abs(d @ P3 - P3 @ d).max() for d in DG) < 1e-9
report('P2', 'V_3 restricted to 2I splits 3 + 4; P_3 and P_4 commute with 2I and sum to the identity', ok)

# P3: spins under conjugation, from the Casimir A -> sum_a [J_a, [J_a, A]], eigenvalue L(L+1) on spin L
cas = np.zeros((49, 49), complex)
for k in range(49):
    E = np.zeros((7, 7), complex)
    E[k // 7, k % 7] = 1
    cas[:, k] = sum(Ja @ (Ja @ E - E @ Ja) - (Ja @ E - E @ Ja) @ Ja for Ja in J3).reshape(49)
cw, cv = np.linalg.eigh((cas + cas.conj().T) / 2)


def part(X, L):
    Q = cv[:, np.abs(cw - L * (L + 1)) < 1e-6]
    return (Q @ (Q.conj().T @ X.reshape(49))).reshape(7, 7)


counts = [int(np.sum(np.abs(cw - L * (L + 1)) < 1e-6)) for L in range(7)]
norms = [np.linalg.norm(part(P3, L)) for L in range(7)]
ok = counts == [2 * L + 1 for L in range(7)] and all(norms[L] < 1e-9 for L in range(1, 6))
ok = ok and abs(norms[6] ** 2 - 12 / 7) < 1e-9 and abs(np.linalg.norm(part(P4, 6)) ** 2 - 12 / 7) < 1e-9
ok = ok and np.abs(part(P3, 6) + part(P4, 6)).max() < 1e-9 and abs(norms[0] ** 2 - 9 / 7) < 1e-9
report('P3', 'End(V_3) holds spins 0 to 6 once each; P_3 has spins 0 and 6 only; |(P_3)_6|^2 = 12/7 = |(P_4)_6|^2; '
       '(P_3)_6 = -(P_4)_6', ok)

# P4: calibration against Standing-Wave Branches (Table 2; Lemma 3.1's beta), and Monte Carlo
v = {int(m): np.eye(7)[:, a].astype(complex) for a, m in enumerate(np.diag(J3[2]).real)}


def r6(u):
    return np.linalg.norm(part(np.outer(u, u.conj()), 6)) ** 2 / np.linalg.norm(u) ** 4


table = [(v[3], 1), (v[2], 36), (v[1], 225), (v[0], 400), (v[2] + v[-2], 288), (v[3] + v[-3], 463),
         (v[3] + np.sqrt(23 / 10) * v[0] + v[-3], Fraction(8800, 43))]
ok_t = all(abs(924 * r6(u) - float(val)) < 1e-6 for u, val in table)
beta4, beta5 = (49 / 9) * (12 / 7) / 13, (49 / 16) * (12 / 7) / 13
X = np.array([D(haar(), J3) for _ in range(80000)])


def dens(P, u, Xs=X):
    return np.sum(np.abs(np.einsum('ab,nbc,c->na', P, Xs, u)) ** 2, axis=1)


d0 = dens(P3, v[0])
Q0, Q0x = np.mean(d0 ** 2) / np.mean(d0) ** 2, 1 + 28 / 39 * 400 / 924
uR = rng.normal(size=7) + 1j * rng.normal(size=7)
m3, m4 = np.mean(dens(P3, uR)) / np.linalg.norm(uR) ** 2, np.mean(dens(P4, uR)) / np.linalg.norm(uR) ** 2
ok = ok_t and abs(beta4 - 28 / 39) < 1e-12 and abs(beta5 - 21 / 52) < 1e-12
ok = ok and abs(Q0 / Q0x - 1) < 0.01 and abs(m3 / (3 / 7) - 1) < 0.01 and abs(m4 / (4 / 7) - 1) < 0.01
report('P4', "924 r6 = 1, 36, 225, 400, 288, 463, 8800/43 on Table 2's representatives; beta = 28/39 (R4) and 21/52 "
       "(R5); Monte Carlo Q(v_0) in R4 and the masses 3/7, 4/7 within 1%", ok)

# P5: time reversal
W = expm(-1j * np.pi * J3[1])


def Theta(u):
    return W @ u.conj()


ok = max(np.abs(W @ Ja.conj() @ W.conj().T + Ja).max() for Ja in J3) < 1e-9
ok = ok and max(np.abs(W @ P.conj() @ W.conj().T - P).max() for P in (P3, P4)) < 1e-9
u = rng.normal(size=7) + 1j * rng.normal(size=7)
A, At = np.outer(u, u.conj()), np.outer(Theta(u), Theta(u).conj())
ok = ok and all(np.abs(part(At, L) - (-1) ** L * part(A, L)).max() < 1e-9 for L in range(7))
Y = np.array([D(haar(), J3) for _ in range(400)])
ok = ok and max(np.abs(np.sqrt(dens(P, Theta(u), Y)) - np.sqrt(dens(P, u, Y))).max() for P in (P3, P4)) < 1e-9
report('P5', 'Theta reverses J, commutes with P_3 and P_4, multiplies the spin-L part of uu^+ by (-1)^L, and leaves '
       '|P D3(x) u| unchanged at every sampled point', ok)


# P6, P7: the criterion and its arms
def verdict(u4, u5):
    t = dens(P3, u4, Y) + dens(P4, u5, Y)
    spread = np.ptp(t) / np.mean(t)
    same6 = np.abs(part(np.outer(u4, u4.conj()), 6) - part(np.outer(u5, u5.conj()), 6)).max() < 1e-9
    ratio = Fraction(3 * np.linalg.norm(u4) ** 2 / (4 * np.linalg.norm(u5) ** 2)).limit_denominator(100)
    return spread < 1e-10, same6, spread, f'{ratio.numerator}:{ratio.denominator}'


cases = [('the matched pair (u, u)', u, u, '3:4'), ('(u, Theta u)', u, Theta(u), '3:4'),
         ('(v_1, v_-1)', v[1], v[-1], '3:4'), ('(v_3, v_-3)', v[3], v[-3], '3:4'),
         ('(sqrt15 v_3, v_1)', np.sqrt(15) * v[3], v[1], '45:4'), ('(v_1, sqrt15 v_3)', v[1], np.sqrt(15) * v[3], '1:20'),
         ('(sqrt3 v_0, sqrt10 v_2)', np.sqrt(3) * v[0], np.sqrt(10) * v[2], '9:40'),
         ('(sqrt10 v_2, sqrt3 v_0)', np.sqrt(10) * v[2], np.sqrt(3) * v[0], '5:2')]
found = []
for name, a, b, want in cases:
    const, same6, spread, ratio = verdict(a, b)
    found.append(Fraction(*map(int, ratio.split(':'))))
    report('P6', f'{name}: constant, spin-6 parts equal, masses {ratio}', const and same6 and ratio == want)
z = rng.normal(size=7) + 1j * rng.normal(size=7)
arms = [('two random vectors of equal norm', u, z / np.linalg.norm(z) * np.linalg.norm(u)),
        ('(v_3, v_1) at equal norms', v[3], v[1]),
        ('(6 v_0, sqrt48 v_1), equal spin-6 size, opposite sign', 6 * v[0], np.sqrt(48) * v[1]),
        ('(u, 1.01 u)', u, 1.01 * u)]
for name, a, b in arms:
    const, same6, spread, ratio = verdict(a, b)
    report('P7', f'arm {name}: not constant (relative spread {spread:.1g}), spin-6 parts unequal',
           not const and not same6)


# P8: at equal norms, the solutions of equal spin-6 parts, by least squares from random starts
def resid(x, T6):
    z5 = x[:7] + 1j * x[7:]
    dlt = part(np.outer(z5, z5.conj()), 6) - T6
    return np.concatenate([dlt.real.ravel(), dlt.imag.ravel(), [np.linalg.norm(z5) ** 2 - 1]])


def off_phase(a, b):
    return np.linalg.norm(a - b * np.exp(1j * np.angle(np.vdot(b, a))))


converged, other = 0, 0
for _ in range(6):
    u4 = rng.normal(size=7) + 1j * rng.normal(size=7)
    u4 /= np.linalg.norm(u4)
    T6 = part(np.outer(u4, u4.conj()), 6)
    for _ in range(40):
        sol = least_squares(resid, rng.normal(size=14), args=(T6,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=2000)
        if np.linalg.norm(sol.fun) > 1e-9:
            continue
        converged += 1
        z5 = sol.x[:7] + 1j * sol.x[7:]
        other += off_phase(z5, u4) > 1e-6 and off_phase(z5, Theta(u4)) > 1e-6
report('P8', 'at equal norms every converged solution is u_4 or Theta u_4 up to phase (6 random u_4, 40 starts each; '
       'at least 50 converged)', converged >= 50 and other == 0)

# P9: the bound on r6, and the ratios found against it
r = [r6(rng.normal(size=7) + 1j * rng.normal(size=7)) for _ in range(2000)]
lo_r, hi_r = 3 / (4 * np.sqrt(463)), 3 * np.sqrt(463) / 4
report('P9', f'1/924 <= r6 <= 463/924 on 2000 sampled vectors; the ratios found lie in [3/(4 sqrt 463), 3 sqrt(463)/4] '
       f'= [{lo_r:.4f}, {hi_r:.2f}]', min(r) >= 1 / 924 - 1e-12 and max(r) <= 463 / 924 + 1e-12
       and all(lo_r <= float(f) <= hi_r for f in found))

print('all hold' if all(results) else f'{results.count(False)} FAIL')
sys.exit(0 if all(results) else 1)
