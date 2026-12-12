#!/usr/bin/env python3
"""The Möbius-to-ALE bridge, §VI (2026-12-11): the Kronheimer-Nakajima dictionary.

§VI of the page reads Kronheimer and Nakajima (KN, Math. Ann. 288 (1990) 263-307), Ito and Nakajima
(IN, arXiv:math/9803120v1) and Gonzalez-Sprinberg and Verdier (GSV, Ann. Sci. ENS (4) 16 (1983) 409-449) against
six conditions. Its Proposition D, proved there: at a real level positive on every nontrivial isotypic
block, with complex level 0, KN's quotient is G-Hilb and their bundle is G-Hilb's tautological bundle. Two facts
§VI uses are computations, and this check makes them, in exact arithmetic over Q(sqrt5) and Q:
  P1  the dual conventions. KN's R_i is the multiplicity bundle of R_i*, with flat limit R_i; IN's R_k, which is
      §V's T_rho, is rho_k's. They agree label for label when every irreducible is self-dual. The nine
      characters, built from 2 = Q and its Galois conjugate 2* = Q' (Sym^d 2 for d <= 5, 2*, 3* = Sym^2 2* and
      4 = 2 (x) 2*), satisfy chi(g^-1) = chi(g) on all 120 elements, are orthonormal, and their squared degrees
      add to 120. Tensoring with 2 gives the extended E8 graph on Step 3's names, 1 - 2 - 3 - 4' - 5 - 6,
      6 - 4 - 2* and 6 - 3*, so E1..E8 = 2, 3, 4', 5, 6, 4, 2*, 3*;
  P2  the pairing. Galois Pair cites KN's Theorem A.7 for <c1(R_a), [E_b]> = delta. A.7 states a Gram matrix,
      -(int c1(R_i) c1(R_j)) = C^-1 with C the E8 Cartan matrix, and the check recomputes it from KN's (A.2), whose
      right side is X_ij (the page's chi_ij) = (1/120) sum over g != 1 of chi_i(g) chi_j(g^-1) / (2 - chi_2(g)). X_00 is Galois Pair's
      D_1 = 1079/1440 (Lemma 5.1). X satisfies KN's Lemma A.3, C~ X = I - n n^T / 120, with C~ the extended Cartan
      matrix and n the degrees. With R_0 trivial, the degree-four part of ch(E (x) F*) A-hat gives
      -(int c1(R_i) c1(R_j)) = X_ij - n_j X_i0 - n_i X_0j + n_i n_j X_00, and this is C^-1 on E1..E8. No zeta
      enters X. The dual basis omega has this Gram matrix, the inverse of H_2's form -C. Each simple reflection
      s_j keeps it and pairs s_j(omega_j) with E_j as -1; the longest element w0, reached from the Weyl vector in
      120 reflections, is -1, so -omega has the same Gram matrix and pairs as -delta. A.7 does not fix the pairing.

Mutation arms: each must make the check it targets fail, for the reason named.
  M1  2 and 2* swapped in the labels (P1: the McKay graph);
  M2  4 built as 2 (x) 2 (P1: orthonormal);
  M3  the test run on the cyclic group of order 5 in SU(2), whose characters z^a, z^5 = 1, are written by their
      exponents (P1: self-dual);
  M4  (A.2) normalized by 1/60, the order of A5 (P2: D_1);
  M5  (A.2)'s denominator read as 2 - chi_2*(g) (P2: Lemma A.3);
  M6  X_00's term dropped from the Chern-character algebra (P2: Theorem A.7);
  M7  each reflection doubled (P2: the Gram matrix kept);
  M8  each reflection replaced by the identity (P2: the pairing moves);
  M9  w0's word cut by its last reflection (P2: w0 is -1).

Usage: python3 -I -B dictionary_check.py"""

import itertools
import math
from fractions import Fraction as Fr


class K:
    """a + b*sqrt5 with rational a, b."""
    __slots__ = ('a', 'b')

    def __init__(s, a, b=0):
        s.a, s.b = Fr(a), Fr(b)

    @staticmethod
    def _k(o):
        return o if isinstance(o, K) else K(o)

    def __add__(s, o):
        o = K._k(o)
        return K(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __neg__(s):
        return K(-s.a, -s.b)

    def __sub__(s, o):
        return s + (-K._k(o))

    def __rsub__(s, o):
        return K._k(o) - s

    def __mul__(s, o):
        o = K._k(o)
        return K(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def __truediv__(s, o):
        o = K._k(o)
        nrm = o.a * o.a - 5 * o.b * o.b                                     # 0 only at o = 0, sqrt5 being irrational
        return s * K(o.a / nrm, -o.b / nrm)

    def __eq__(s, o):
        o = K._k(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def sigma(s):
        return K(s.a, -s.b)

    def rational(s):
        assert s.b == 0, f'not rational: {s}'
        return s.a

    def __float__(s):
        return float(s.a) + float(s.b) * math.sqrt(5)

    def __repr__(s):
        return f'{s.a}' if s.b == 0 else f'({s.a}+{s.b}r5)'


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


# ---- 2I: the 120 icosians (as in domain_check.py) ----------------------------------------------------------------------
H, PH, PHI = K(Fr(1, 2)), K(Fr(1, 4), Fr(1, 4)), K(Fr(-1, 4), Fr(1, 4))      # 1/2, phi/2, phi^-1/2
G = set()
for i in range(4):
    for s in (1, -1):
        v = [K(0)] * 4
        v[i] = K(s)
        G.add(tuple(v))
for signs in itertools.product((1, -1), repeat=4):
    G.add(tuple(K(Fr(s, 2)) for s in signs))
EVEN = [p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
base = [K(0), H, PHI, PH]                                                     # (0, 1, phi^-1, phi)/2
for p in EVEN:
    for signs in itertools.product((1, -1), repeat=3):
        v = [None] * 4
        sg = iter(signs)
        for pos, val in zip(p, base):
            v[pos] = val if val == 0 else next(sg) * val
        G.add(tuple(v))
G = sorted(G, key=lambda q: tuple(float(x) for x in q))
assert len(G) == 120, len(G)
IDX = {q: i for i, q in enumerate(G)}
TAB = [[IDX[qmul(p, q)] for q in G] for p in G]                               # KeyError here = not closed
ONE = IDX[(K(1), K(0), K(0), K(0))]
INV = [IDX[(q[0], -q[1], -q[2], -q[3])] for q in G]                          # a unit quaternion's inverse
assert all(sum(x * x for x in q) == 1 for q in G)
assert all(TAB[g][INV[g]] == ONE for g in range(120))

# ---- characters -----------------------------------------------------------------------------------------------------
t = [2 * q[0] for q in G]                                                     # chi_2: twice the real part
S = [[K(1)] * 120, t[:]]
while len(S) < 6:
    S.append([t[g] * S[-1][g] - S[-2][g] for g in range(120)])                # Sym^n: Chebyshev recursion
sig = lambda chi: [x.sigma() for x in chi]                                    # Galois conjugate: sqrt5 -> -sqrt5


def characters(four=None):
    chi = {'1': S[0], '2': S[1], '3': S[2], "4'": S[3], '5': S[4], '6': S[5], '2*': sig(S[1]), '3*': sig(S[2])}
    chi['4'] = [chi['2'][g] * chi['2*'][g] for g in range(120)] if four is None else four
    return chi


CHI = characters()
LABELS = ['2', '3', "4'", '5', '6', '4', '2*', '3*']                          # E1..E8, Step 3's names
NODES = ['1'] + LABELS                                                        # node 0 is the trivial representation
E8 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)]                 # E1-...-E7 and E5-E8


def p1(n, inv, one, chi, tensor, labels):
    """self-dual, orthonormal, complete; tensor (x) - gives the extended E8 on the labels"""
    for a in chi:
        assert all(chi[a][inv[g]] == chi[a][g] for g in range(n)), f'P1 self-dual: {a}'
    ip = lambda x, y: sum((x[g] * y[inv[g]] for g in range(n)), K(0)) * K(Fr(1, n))
    for a in chi:
        for b in chi:
            assert ip(chi[a], chi[b]) == int(a == b), f'P1 orthonormal: <{a}, {b}>'
    deg2 = sum((chi[a][one] * chi[a][one] for a in chi), K(0)).rational()
    assert deg2 == n, 'P1 complete'
    mult = {(a, b): ip([tensor[g] * chi[a][g] for g in range(n)], chi[b]).rational() for a in chi for b in chi}
    got = {frozenset(ab) for ab, m in mult.items() if m}
    want = {frozenset(('1', labels[0]))} | {frozenset((labels[i], labels[j])) for i, j in E8}
    assert all(m in (0, 1) for m in mult.values()) and got == want, 'P1 the McKay graph'
    return sorted(tuple(sorted(e)) for e in got), deg2


# ---- (A.2), Lemma A.3, Theorem A.7 and the Weyl group ---------------------------------------------------------------
CART = [[2 if i == j else 0 for j in range(8)] for i in range(8)]            # E8 on E1..E8
for i, j in E8:
    CART[i][j] = CART[j][i] = -1
CT = [[2 if i == j else 0 for j in range(9)] for i in range(9)]              # extended E8 on 1, E1..E8
for i, j in [(-1, 0)] + E8:
    CT[i + 1][j + 1] = CT[j + 1][i + 1] = -1
DEG = [CHI[a][ONE].rational() for a in NODES]
BASIS = [[Fr(int(i == k)) for k in range(8)] for i in range(8)]              # omega_1..omega_8
D1 = Fr(1079, 1440)                                                           # Galois Pair, Lemma 5.1


def a2(chi, denom='2', order=120):
    """(A.2)'s right side on 1, E1..E8: (1/120) sum over g != 1 of chi_i(g) chi_j(g^-1) / (2 - chi_denom(g))"""
    w = [None if g == ONE else K(1) / (2 - chi[denom][g]) for g in range(120)]
    return [[sum((chi[a][g] * chi[b][INV[g]] * w[g] for g in range(120) if g != ONE), K(0)) * K(Fr(1, order))
             for b in NODES] for a in NODES]


def refl(j, x):
    """s_j on omega-coordinates, (s_j x)_k = x_k - x_j C_jk; coordinate k is the pairing with E_k"""
    return [x[k] - x[j] * CART[j][k] for k in range(8)]


def p2(X, scale=1, ident=False, cut=0, drop00=False):
    """(A.2) gives A.7's Gram matrix with no zeta in it; the Weyl group keeps the Gram matrix and moves the pairing"""
    n = DEG
    assert X[0][0] == D1, f'P2 D_1: {X[0][0]}'
    for i in range(9):
        for j in range(9):
            lhs = sum((CT[i][k] * X[k][j] for k in range(9)), K(0))
            assert lhs == K(int(i == j)) - K(Fr(n[i] * n[j], 120)), f'P2 Lemma A.3: {NODES[i]}, {NODES[j]}'
    keep00 = 0 if drop00 else 1
    Y = [[(X[i][j] - n[j] * X[i][0] - n[i] * X[0][j] + keep00 * n[i] * n[j] * X[0][0]).rational()
          for j in range(1, 9)] for i in range(1, 9)]                       # -(int c1(R_i) c1(R_j))
    for i in range(8):
        for j in range(8):
            assert sum(CART[i][k] * Y[k][j] for k in range(8)) == int(i == j), f'P2 Theorem A.7: E{i + 1}, E{j + 1}'
    gm = [[-y for y in row] for row in Y]                                     # A.7's Gram matrix, -C^-1

    def gram(vs):
        return [[sum(u[a] * gm[a][b] * v[b] for a in range(8) for b in range(8)) for v in vs] for u in vs]

    rf = (lambda j, x: x[:]) if ident else (lambda j, x: [scale * c for c in refl(j, x)])
    g0 = gram(BASIS)
    for j in range(8):
        img = [rf(j, b) for b in BASIS]
        assert gram(img) == g0, f'P2 the Gram matrix kept: s{j + 1}'
        assert img[j][j] == -1, f'P2 the pairing moves: s{j + 1}'
    v, word = [Fr(1)] * 8, []                                                # the Weyl vector, sum of the omega
    while any(c > 0 for c in v):
        j = next(i for i in range(8) if v[i] > 0)
        v, word = refl(j, v), word + [j]
    assert len(word) == 120, 'P2 w0 length'
    word = word[:len(word) - cut]
    w0 = []
    for b in BASIS:
        x = b
        for j in word:
            x = refl(j, x)
        w0.append(x)
    assert w0 == [[-c for c in b] for b in BASIS], 'P2 w0 is -1'
    assert gram(w0) == g0, 'P2 w0 keeps the Gram matrix'
    return len(word)


EDGES, DEG2 = p1(120, INV, ONE, CHI, S[1], LABELS)
X0 = a2(CHI)
NW = p2(X0)

print(f"P1 PASS the dual conventions. The nine characters 1, 2, 3, 4', 5, 6 (Sym^d 2, d = 0..5), 2*, 3* (the Galois "
      f"conjugates of 2 and 3) and 4 = 2 (x) 2* satisfy chi(g^-1) = chi(g) on all 120 elements, so each is "
      f"self-dual; they are orthonormal, and their squared degrees add to {DEG2}: 2I's nine irreducibles. "
      f"2 (x) - joins {', '.join('-'.join(e) for e in EDGES)}: the extended E8, with E1..E8 = {', '.join(LABELS)} "
      f"(Step 3's names) and the trivial representation joined to E1")
print(f"P2 PASS the pairing. (A.2)'s character sums X on 1, E1..E8 have X_00 = {X0[0][0].rational()}, Galois Pair's "
      f"D_1, and satisfy Lemma A.3, C~ X = I - n n^T/120 with n = ({', '.join(str(d) for d in DEG)}). The "
      f"Chern-character algebra, with R_0 trivial, gives -(int c1(R_i) c1(R_j)) = C^-1 on E1..E8: Theorem A.7, with no "
      f"zeta in it. It is the dual basis omega's Gram matrix. Each simple reflection s1..s8 keeps it and pairs "
      f"s_j(omega_j) with E_j as -1. The longest element w0, reached from the Weyl vector in {NW} reflections, is -1, "
      f"so -omega has the same Gram matrix and pairs as -delta. A.7 does not fix the pairing")


# ---- mutation arms --------------------------------------------------------------------------------------------------
def fires(reason, f, *a, **kw):
    """the arm fires when f raises an AssertionError whose first argument names the reason"""
    try:
        f(*a, **kw)
    except AssertionError as e:
        msg = e.args[0] if e.args else ''
        return isinstance(msg, str) and msg.startswith(reason), msg
    return False, 'no failure'


Z5 = {f'z^{a}': [(a * m) % 5 for m in range(5)] for a in range(5)}          # chi_a(g^m) = z^(a m), by its exponent
ARMS_RUN = {
    'M1': fires('P1 the McKay graph', p1, 120, INV, ONE, CHI, S[1], ['2*'] + LABELS[1:6] + ['2', '3*']),
    'M2': fires('P1 orthonormal', p1, 120, INV, ONE, characters(four=[S[1][g] * S[1][g] for g in range(120)]),
                S[1], LABELS),
    'M3': fires('P1 self-dual', p1, 5, [(-m) % 5 for m in range(5)], 0, Z5, None, LABELS),
    'M4': fires('P2 D_1', p2, a2(CHI, order=60)),
    'M5': fires('P2 Lemma A.3', p2, a2(CHI, denom='2*')),
    'M6': fires('P2 Theorem A.7', p2, X0, drop00=True),
    'M7': fires('P2 the Gram matrix kept', p2, X0, scale=2),
    'M8': fires('P2 the pairing moves', p2, X0, ident=True),
    'M9': fires('P2 w0 is -1', p2, X0, cut=1),
}
assert all(ok for ok, _ in ARMS_RUN.values()), {k: v for k, v in ARMS_RUN.items() if not v[0]}
print('mutation arms, each red for the reason named: ' + '; '.join(f'{k} ({v[1]})' for k, v in ARMS_RUN.items()))
print('ALL PASS')
