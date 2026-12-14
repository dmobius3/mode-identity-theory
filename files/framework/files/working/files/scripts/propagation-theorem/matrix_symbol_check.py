#!/usr/bin/env python3
"""matrix_symbol_check.py -- checks for the two notes of 2026-12-13 after section IV of
The Propagation Theorem (propagation-theorem.md): the named open case, matrix principal
symbols, counted for a 1-form field and for a symmetric 2-tensor.

Five claims, each with a mutation arm that must turn it red:

  1. The group. A five-fold and a three-fold rotation of the icosahedron generate 60
     rotations, closed under products: A5, the isotropy's image in SO(3). The product of
     the six five-fold axes' linear forms is invariant: the second sextic.
     Arm: the five-fold rotation alone generates 5.
  2. A 1-form field. Invariant counts, A5 against SO(3), as averages of characters (A5 over
     its 60 rotations, SO(3) by Weyl's integral), for every block of a second-order symbol:
     spatial (k k, omega k, omega^2), time component (k k, omega^2), mixed (k k, omega k,
     omega^2), and a 3x3 constitutive block. A5 leaves each block exactly what SO(3) leaves,
     so an equivariant symbol is invariant under all rotations and its sheets are round.
     Controls: the scalar quartic (1, 1) and sextic (2, 1).
     Arm: the images of 2T and 2O leave the spatial k k block more than SO(3) does.
  3. A symmetric 2-tensor. Its symmetric bilinear spatial symbol k k . h h at second order:
     A5 leaves 5, SO(3) 4. A general symbol, an endomorphism of the 2-tensors: A5 6, SO(3) 5.
     Arm: 2O's image leaves more than 5, so the count is specific to A5.
  4. The split. The second sextic, polarized over the six axes and contracted with
     k k h h, on the transverse-traceless modes: the two eigenvalues differ, by an amount
     that changes with direction; they agree along the five-fold and three-fold axes, and
     differ by sqrt(5)/150 along a two-fold one (this normalization).
     Arm: the isotropic 6-tensor gives equal eigenvalues, the same at every direction.
  5. The constitutive scalars. Plane waves with D = eps E + (s + a) B and
     H = B/mu + (s - a) E: the dispersion is (eps mu w^2 - k^2)^2 + 4 k^2 mu^2 s^2 w^2 = 0,
     free of the axion-like a; for s != 0 and k != 0 it has no real w.
     Arm: s = 0 gives the real double root w^2 = k^2/(eps mu).

Run: python3 matrix_symbol_check.py   (needs numpy and sympy; deterministic output)
"""
import itertools

import numpy as np
import sympy as sp

RNG = np.random.default_rng(0)
PHI = (1 + 5 ** 0.5) / 2
AXES = np.array([[0, 1, PHI], [0, 1, -PHI], [1, PHI, 0], [1, -PHI, 0], [PHI, 0, 1], [-PHI, 0, 1]], float)
AXES /= np.linalg.norm(AXES[0])


def rot(u, th):
    u = np.asarray(u, float) / np.linalg.norm(u)
    K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


def generate(gens):
    G, frontier = [np.eye(3)], [np.eye(3)]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = s @ g
                if not any(np.allclose(h, x) for x in G):
                    G.append(h)
                    new.append(h)
        frontier = new
    return G


def closed(G):
    return all(any(np.allclose(a @ b, c) for c in G) for a in G for b in G)


def angle(g):
    return float(np.arccos(np.clip((np.trace(g) - 1) / 2, -1, 1)))


def chi_l(l, t):
    return 2 * l + 1 if abs(np.sin(t / 2)) < 1e-12 else np.sin((2 * l + 1) * t / 2) / np.sin(t / 2)


V = lambda t: chi_l(1, t)
ONE = lambda t: 1.0
sym2 = lambda ch: (lambda t: (ch(t) ** 2 + ch(2 * t)) / 2)
S2V = sym2(V)
END = lambda t: V(t) ** 2
BLOCKS = [  # (name, character of the coefficient space)
    ('spatial k k', lambda t: S2V(t) * END(t)),
    ('spatial omega k', lambda t: V(t) * END(t)),
    ('spatial omega^2', END),
    ('time component k k', S2V),
    ('time component omega^2', ONE),
    ('mixed k k', lambda t: S2V(t) * V(t)),
    ('mixed omega k', lambda t: V(t) * V(t)),
    ('mixed omega^2', V),
    ('constitutive block', lambda t: V(t) ** 2),
]
TENSOR = lambda t: S2V(t) * sym2(S2V)(t)
TENSOR_GEN = lambda t: S2V(t) * S2V(t) ** 2
QUARTIC = lambda t: sum(chi_l(l, t) for l in (4, 2, 0))
SEXTIC = lambda t: sum(chi_l(l, t) for l in (6, 4, 2, 0))


def count(G, ch):
    return round(float(sum(ch(angle(g)) for g in G) / len(G)), 6) + 0.0


def count_so3(ch, n=40000):
    t = (np.arange(n) + 0.5) * np.pi / n
    return round(float(np.sum(np.array([ch(x) for x in t]) * (1 - np.cos(t))) / n), 3) + 0.0


def polarize(vecs):
    T = np.zeros((3,) * 6)
    for perm in itertools.permutations(range(6)):
        t = vecs[perm[0]]
        for j in perm[1:]:
            t = np.multiply.outer(t, vecs[j])
        T += t
    return T / 720


def tt_split(T, k):
    k = np.asarray(k, float) / np.linalg.norm(k)
    e1 = np.cross(k, RNG.standard_normal(3))
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(k, e1)
    basis = [(np.outer(e1, e1) - np.outer(e2, e2)) / 2 ** 0.5, (np.outer(e1, e2) + np.outer(e2, e1)) / 2 ** 0.5]
    M = np.array([[np.einsum('ijklmn,i,j,kl,mn', T, k, k, a, b) for b in basis] for a in basis])
    lo, hi = np.linalg.eigvalsh(M)
    return lo, hi - lo


def main():
    lines, fails, n_checks, n_arms = [], 0, 0, 0

    def report(ok, text, arm=False):
        nonlocal fails, n_checks, n_arms
        lines.append(('PASS ' if ok else 'FAIL ') + ('arm: ' if arm else '') + text)
        fails += not ok
        if arm:
            n_arms += 1
        else:
            n_checks += 1

    five, three = rot(AXES[0], 2 * np.pi / 5), rot([1, 1, 1], 2 * np.pi / 3)
    A5 = generate([five, three])
    A4 = generate([rot([0, 0, 1], np.pi), three])
    S4 = generate([rot([0, 0, 1], np.pi / 2), three])
    x = RNG.standard_normal(3)
    sextic = lambda y: np.prod(AXES @ y)
    report(len(A5) == 60 and closed(A5) and all(np.isclose(sextic(g @ x), sextic(x)) for g in (five, three)),
           f'1 groups: |A5| = {len(A5)}, |A4| = {len(A4)}, |S4| = {len(S4)}, each closed; the product of the six '
           f'five-fold axes is A5-invariant')
    report(len(generate([five])) == 5, f'the five-fold rotation alone generates {len(generate([five]))}, not 60',
           arm=True)

    rows = [(name, count(A5, ch), count_so3(ch)) for name, ch in BLOCKS]
    report(all(a == s for _, a, s in rows),
           '2 a 1-form field, A5 against SO(3), block by block: '
           + '; '.join(f'{n} ({a:g}, {s:g})' for n, a, s in rows))
    controls = [(count(A5, QUARTIC), count_so3(QUARTIC)), (count(A5, SEXTIC), count_so3(SEXTIC))]
    report(controls == [(1, 1), (2, 1)],
           f'2 controls: scalar quartic ({controls[0][0]:g}, {controls[0][1]:g}), scalar sextic '
           f'({controls[1][0]:g}, {controls[1][1]:g}), as in propagation_check.py')
    a4, s4, so3 = count(A4, BLOCKS[0][1]), count(S4, BLOCKS[0][1]), count_so3(BLOCKS[0][1])
    report(a4 > so3 and s4 > so3, f'spatial k k: A4 (2T) {a4:g}, S4 (2O) {s4:g}, against SO(3) {so3:g}, so the '
           f'1-form count is specific to A5', arm=True)

    t5, ts, t4 = count(A5, TENSOR), count_so3(TENSOR), count(S4, TENSOR)
    g5, gs = count(A5, TENSOR_GEN), count_so3(TENSOR_GEN)
    report((t5, ts, g5, gs) == (5, 4, 6, 5), f'3 a symmetric 2-tensor, symmetric bilinear symbol k k . h h: A5 {t5:g}, '
                                             f'SO(3) {ts:g}; general symbol: A5 {g5:g}, SO(3) {gs:g}')
    report(t4 > 5, f'S4 (2O) leaves {t4:g}, not 5', arm=True)

    T6 = polarize(list(AXES))
    d = np.eye(3)
    base = np.einsum('ab,cd,ef->abcdef', d, d, d)
    Tiso = sum(base.transpose(p) for p in itertools.permutations(range(6))) / 720
    rand = [float(tt_split(T6, RNG.standard_normal(3))[1]) for _ in range(6)]
    s5 = tt_split(T6, AXES[0])[1]
    s3 = tt_split(T6, [1, 1, 1])[1]
    s2 = tt_split(T6, [1, 0, 0])[1]
    ok = (min(rand) > 1e-4 and max(rand) - min(rand) > 1e-4 and abs(s5) < 1e-12 and abs(s3) < 1e-12
          and abs(s2 - 5 ** 0.5 / 150) < 1e-12)
    report(ok, f'4 the sextic on transverse-traceless modes: splits at six random directions '
               f'{[round(v, 6) for v in rand]}; along the five-fold and three-fold axes below 1e-12; along a '
               f'two-fold axis {s2:.8f} = sqrt(5)/150')
    iso = [tt_split(Tiso, RNG.standard_normal(3)) for _ in range(6)]
    report(all(abs(sp_) < 1e-12 for _, sp_ in iso) and np.ptp([lo for lo, _ in iso]) < 1e-12,
           f'the isotropic 6-tensor: eigenvalues {iso[0][0]:.6f}, equal, at every direction', arm=True)

    w, k, eps, mu, a, s = sp.symbols('omega k epsilon mu alpha s', positive=True)
    E1, E2 = sp.symbols('E1 E2')
    kv, E = sp.Matrix([0, 0, k]), sp.Matrix([E1, E2, 0])
    B = kv.cross(E) / w
    D = eps * E + (s + a) * B
    H = B / mu + (s - a) * E
    eqs = kv.cross(H) + w * D
    M = sp.Matrix([[sp.diff(eqs[i], v) for v in (E1, E2)] for i in (0, 1)])
    disp = sp.expand(sp.simplify(M.det() * w ** 2 * mu ** 2))
    target = sp.expand((eps * mu * w ** 2 - k ** 2) ** 2 + 4 * k ** 2 * mu ** 2 * s ** 2 * w ** 2)
    report(sp.simplify(disp - target) == 0 and a not in disp.free_symbols,
           '5 the dispersion is (eps mu w^2 - k^2)^2 + 4 k^2 mu^2 s^2 w^2 = 0, free of the axion-like a: a square '
           'plus a term positive for real w != 0, and k^4 > 0 at w = 0, so no real w when s != 0')
    at0 = sp.factor(disp.subs(s, 0))
    roots = sp.solve(sp.Eq(at0, 0), w)
    report(roots == [k / sp.sqrt(eps * mu)] and sp.simplify(at0 - (eps * mu * w ** 2 - k ** 2) ** 2) == 0,
           f's = 0: the dispersion is the square {at0}, with the real double root w = {roots[0]}', arm=True)

    lines.append(f'{n_checks} checks and {n_arms} arms; {fails} FAIL')
    print('\n'.join(lines))
    return 1 if fails else 0


if __name__ == '__main__':
    raise SystemExit(main())
