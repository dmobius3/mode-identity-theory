#!/usr/bin/env python3
"""The Möbius-to-ALE bridge, §II (2026-12-11): the staged A1 resolution of C^2/2I.

Stage one resolves C^2/{+-1}: X1 = T*P^1, whose exceptional sphere E = P(C^2) is the Hopf base and whose link is RP^3.
2I acts on C^2 by the defining representation 2 (left multiplication on S^3); -1 acts trivially on X1, so A5 acts.
Stage two takes X1/A5; stage three resolves its singular points. A point of E with a nontrivial stabilizer is an
eigenline of an axis generator g (angle pi/m): model it by g, so that A5-orbits are conjugacy classes and stabilizers
are centralizers. At the eigenline where g acts by lambda, the tangent space of X1 is E's tangent line (weight
lambda^-2) plus the fibre (weight lambda^2): the character t^2 - 2, with t = 2 Re; on the stabilizer, that is
Sym^2 of 2 with its trivial summand removed.

Exact arithmetic in Q(sqrt5) and Q throughout.
  S1  the special points of E: three orbits, of 12, 20 and 30 points, with stabilizers cyclic of order 10, 6 and 4
      in 2I (5, 3 and 2 in A5); each noncentral element fixes exactly two of them; Riemann-Hurwitz gives
      chi(E/A5) = (2 + 48 + 40 + 30)/60 = 2, so genus 0;
  S2  the local action at each: the centre acts trivially, the action lies in SL(2), C_m acts faithfully, and the
      generator has trace 2cos(2pi/m): weights (zeta, zeta^-1), an A_(m-1) point; Hirzebruch-Jung chains [2]^(m-1);
  S3  the central curve's self-intersection, route one: E.E = -2 on X1, divided by |A5| = 60, less the chain
      coefficients (m - 1)/m solved exactly, gives -2;
  S4  route two: 2I is perfect, so the link is a homology sphere; with these arms and centre weight -b the form has
      det(-M) = 30b - 59, so only b = 2 is negative definite with determinant +-1. Then a count, which checks the
      number of curves and not the weight: the Euler characteristic of the quotient X1/A5 plus the seven chain curves
      gives 9, the number of conjugacy classes. The assembled form is E8;
  S5  the McKay labels: the staged graph has one automorphism, so the labels are forced; the fundamental cycle equals
      the labels' dimensions; Q's curve ends the chain over the 12 points, Q' the chain over the 20, and 3' is over the 30;
  S6  the stabilizer representations: Q and Q' (and 3 and 3') differ on the stabilizers of the 12 points and agree on
      the others; the golden elements are exactly the noncentral elements fixing one of the 12 points;
  S7  maps from the extended sign bundle into the pair. For the extension
      L_d = pi*O_E(d), d odd, holomorphic equivariant maps into rho at normal order n are Hom(Sym^(2n-d) of 2, rho):
      for L = L_-1, 2 enters at order 0 and 2' first at order 3, through Sym^7. The orders depend on d: at d = -7,
      2' enters at order 0 and 2 at order 2. So does the pointwise test at the 12 points: 2 passes when d = +-1 mod 10,
      2' when d = +-3 mod 10, neither when d = 5 mod 10.

Mutation arms: each must make the check it targets fail.
  M1  the tangent action taken as 2 itself (S2);
  M2  the tangent action taken from 2' (S2: the trace at the five-fold generator);
  M3  the quotient degree taken as |2I| = 120 (S3);
  M4  the local weights taken as (zeta, zeta), type (1/m)(1, 1) (S3, S4);
  M5  the McKay graph built by tensoring with 2' (S5);
  M6  the Galois automorphism replaced by the identity (S6);
  M7  the tautological line taken in 2' instead of 2 (S7).

Usage: python3 -I -B staged_check.py"""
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

    def __eq__(s, o):
        o = K._k(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def sigma(s):
        return K(s.a, -s.b)

    def rational(s):
        assert s.b == 0, s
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


# ---- 2I: the 120 icosians ----------------------------------------------------------------------------------------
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
MONE = IDX[(K(-1), K(0), K(0), K(0))]
assert all(sum(x * x for x in q) == 1 for q in G)


def order(i):
    k, j = 1, i
    while j != ONE:
        j, k = TAB[j][i], k + 1
    return k


ORD = [order(i) for i in range(120)]
GOLDEN = {5, 10}

# ---- characters ---------------------------------------------------------------------------------------------------
t = [2 * q[0] for q in G]                                                     # chi_2: twice the real part
S = [[K(1)] * 120, t[:]]
for n in range(1, 13):
    S.append([t[g] * S[n][g] - S[n - 1][g] for g in range(120)])              # Sym^n: Chebyshev recursion
sig = lambda chi: [x.sigma() for x in chi]
CHI = {'1': S[0], '2': S[1], '3': S[2], "4'": S[3], '5': S[4], '6': S[5], "2*": sig(S[1]), "3*": sig(S[2])}
CHI['4'] = [S[6][g] - CHI['3*'][g] for g in range(120)]
NAMES = ['1', '2', '3', "4'", '5', '6', '4', '3*', '2*']                     # * marks a Galois partner


def ip(x, y):
    return (sum((x[g] * y[g] for g in range(120)), K(0)) * K(Fr(1, 120))).rational()


assert all(ip(CHI[a], CHI[b]) == (a == b) for a in NAMES for b in NAMES), 'not orthonormal'
assert [S[7][g] == CHI['6'][g] + CHI['2*'][g] for g in range(120)] == [True] * 120

def arms(tensor_with):
    adj = {a: {b for b in NAMES if b != a and
               ip([CHI[a][g] * tensor_with[g] for g in range(120)], CHI[b]) > 0} for a in NAMES}
    fin = {a: adj[a] - {'1'} for a in NAMES if a != '1'}
    centre = [a for a in fin if len(fin[a]) == 3]
    assert len(centre) == 1, centre
    out = {}
    for start in fin[centre[0]]:
        path, prev = [start], centre[0]
        while len(fin[path[-1]] - {prev}) == 1:
            nxt = (fin[path[-1]] - {prev}).pop()
            prev = path[-1]
            path.append(nxt)
        out[len(path)] = path
    return centre[0], out


# ---- helpers ------------------------------------------------------------------------------------------------------
INV = [next(j for j in range(120) if TAB[i][j] == ONE) for i in range(120)]
CEN = [[h for h in range(120) if TAB[h][g] == TAB[g][h]] for g in range(120)]


def closure(gens):
    out, frontier = {ONE}, [ONE]
    while frontier:
        nxt = []
        for x in frontier:
            for s in gens:
                y = TAB[x][s]
                if y not in out:
                    out.add(y)
                    nxt.append(y)
        frontier = nxt
    return frozenset(out)


def det(M):
    A = [[Fr(x) for x in row] for row in M]
    n, d = len(A), Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            A[r] = [A[r][k] - f * A[c][k] for k in range(n)]
    return d


def solve(A, b):
    n = len(A)
    M = [[Fr(x) for x in A[i]] + [Fr(b[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def hj(n, q):
    """Hirzebruch-Jung continued fraction of n/q: the self-intersections (negated) of the chain resolving (1/n)(1, q)."""
    out = []
    while q > 0:
        b = -(-n // q)
        out.append(b)
        n, q = q, b * q - n
    return out


COS = {5: PH, 3: H, 2: K(0)}                                                   # cos(pi/m): the axis generators
CLS = {m: [g for g in range(120) if G[g][0] == COS[m]] for m in (5, 3, 2)}
GOLD = {h for h in range(120) if ORD[h] in GOLDEN}


# ---- S1 -----------------------------------------------------------------------------------------------------------
def s1():
    assert {m: len(v) for m, v in CLS.items()} == {5: 12, 3: 20, 2: 30}
    for m, v in CLS.items():
        g = v[0]
        assert {TAB[TAB[h][g]][INV[h]] for h in range(120)} == set(v), f'the {len(v)} points are not one orbit'
        assert all(len(CEN[x]) == 2 * m and closure([x]) == frozenset(CEN[x]) for x in v), 'stabilizer not cyclic of order 2m'
    special = [g for v in CLS.values() for g in v]
    fixed = {h: sum(h in CEN[g] for g in special) for h in range(120) if h not in (ONE, MONE)}
    assert set(fixed.values()) == {2}, 'a noncentral element fixes other than two special points'
    chi_quot = Fr(2 + sum(len(v) * (m - 1) for m, v in CLS.items()), 60)          # Riemann-Hurwitz, solved for E/A5
    assert chi_quot == 2
    return fixed


FIXED = s1()
print('S1 PASS the points of the A1 sphere with a nontrivial stabilizer form three A5-orbits: 12 with stabilizer of '
      'order 10 in 2I (5 in A5), 20 with order 6 (3), 30 with order 4 (2); each noncentral element fixes exactly two; '
      'Riemann-Hurwitz gives chi(E/A5) = (2 + 48 + 40 + 30)/60 = 2, so genus 0')


# ---- S2 -----------------------------------------------------------------------------------------------------------
def s2(tangent):
    tr = {}
    for m, v in CLS.items():
        g = v[0]
        assert tangent(ONE) == 2 and tangent(MONE) == 2, 'the centre does not act trivially on X1'
        for h in CEN[g]:
            x = tangent(h)
            assert (x * x - tangent(TAB[h][h])) * K(Fr(1, 2)) == 1, 'not in SL(2)'
            assert (x == 2) == (h in (ONE, MONE)), 'C_m does not act faithfully'
        tr[m] = tangent(g)
    assert tr == {5: K(Fr(-1, 2), Fr(1, 2)), 3: K(-1), 2: K(-2)}, tr            # 2cos(2pi/m): zeta_m^(+-1)
    return {m: hj(m, m - 1) for m in CLS}                                       # weights (zeta, zeta^-1): (1/m)(1, m-1)


TANGENT = lambda h: t[h] * t[h] - 2                                # on the stabilizer: Sym^2(2) less its trivial summand
CHAINS = s2(TANGENT)
assert CHAINS == {5: [2, 2, 2, 2], 3: [2, 2], 2: [2]}
print('S2 PASS at each special point the centre acts trivially, the stabilizer acts in SL(2) and faithfully modulo '
      '+-1, and the generator has trace 2cos(2pi/m): weights (zeta, zeta^-1), so A4, A2 and A1 points, resolved by '
      'chains of 4, 2 and 1 (-2)-curves')


# ---- S3 -----------------------------------------------------------------------------------------------------------
def chain_a1(ws):
    n = len(ws)
    A = [[-ws[i] if i == j else 1 if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]
    return solve(A, [-1] + [0] * (n - 1))[0]                                   # (C + sum a_i E_i).E_j = 0


def s3(order, chains):
    cbar2 = Fr(-2, order)                                                      # E.E = -2, pulled back unramified
    a1 = {m: chain_a1(ws) for m, ws in chains.items()}
    c2 = cbar2 - sum(a1.values())
    assert c2 == -2, f'central self-intersection {c2}'
    return cbar2, a1


CBAR2, A1 = s3(60, CHAINS)
assert A1 == {5: Fr(4, 5), 3: Fr(2, 3), 2: Fr(1, 2)}
print(f'S3 PASS route one: on X1/A5 the central curve has square -2/60 = {CBAR2}; the chain coefficients are '
      f'{", ".join(str(A1[m]) for m in (5, 3, 2))}; so the resolved central curve has square {CBAR2} - 59/30 = -2')


# ---- S4 -----------------------------------------------------------------------------------------------------------
def star(b, chains):
    ws = [b] + [w for m in (5, 3, 2) for w in chains[m]]
    n = len(ws)
    M = [[-ws[i] if i == j else 0 for j in range(n)] for i in range(n)]
    k = 1
    for m in (5, 3, 2):
        for i in range(len(chains[m])):
            a, c = (0 if i == 0 else k + i - 1), k + i
            M[a][c] = M[c][a] = 1
        k += len(chains[m])
    return M


def negdef(M):
    return all(det([[-x for x in row[:k]] for row in M[:k]]) > 0 for k in range(1, len(M) + 1))


COMM = {TAB[TAB[TAB[g][h]][INV[g]]][INV[h]] for g in range(120) for h in range(120)}
PERFECT = len(closure(sorted(COMM))) == 120
CLASSES = len({frozenset(TAB[TAB[h][g]][INV[h]] for h in range(120)) for g in range(120)})


def s4(chains):
    assert PERFECT, '2I is not perfect'
    ok = [b for b in range(1, 6) if negdef(star(b, chains)) and abs(det(star(b, chains))) == 1]
    assert ok == [2], ok
    chi = Fr(1, 60) * (2 + Fr(sum(FIXED.values()), 2)) + sum(len(ws) for ws in chains.values())
    assert chi == CLASSES == 9 == 1 + len(star(2, chains)), (chi, CLASSES)
    M = star(2, chains)
    assert det([[-x for x in row] for row in M]) == 1 and negdef(M) and all(M[i][i] == -2 for i in range(8))
    return M


M8 = s4(CHAINS)
assert [det([[-x for x in row] for row in star(b, CHAINS)]) for b in range(1, 11)] == [30 * b - 59 for b in range(1, 11)]
print(f'S4 PASS route two: 2I is perfect, so the link has H1 = 0; with centre weight -b the form has det(-M) = 30b - 59 '
      f'(checked for b = 1 to 10), so only b = 2 is negative definite with determinant +-1. A count, not a second '
      f'derivation of the weight: the Euler characteristic of the quotient X1/A5, (2 + 118)/60 = 2, plus 7 chain curves, '
      f'is 9 = the {CLASSES} conjugacy classes of 2I. The form is even, unimodular and definite: E8')


# ---- S5 -----------------------------------------------------------------------------------------------------------
NODES = ['C'] + [(m, i) for m in (5, 3, 2) for i in range(1, len(CHAINS[m]) + 1)]
EDGES = {frozenset((NODES[a], NODES[c])) for a in range(8) for c in range(8) if a < c and M8[a][c] == 1}
AUT = sum(all(frozenset((p[NODES.index(x)], p[NODES.index(y)])) in EDGES for x, y in map(tuple, EDGES))
          for p in itertools.permutations(NODES))


def laufer(M):
    Z = [1] * len(M)
    while True:
        bad = [j for j in range(len(M)) if sum(Z[i] * M[i][j] for i in range(len(M))) > 0]
        if not bad:
            return Z
        Z[bad[0]] += 1


def s5(tensor_with):
    centre, arms_ = arms(tensor_with)
    label = {'C': centre}
    for m, n in ((5, 4), (3, 2), (2, 1)):
        for i in range(1, n + 1):
            label[(m, i)] = arms_[n][i - 1]
    assert {frozenset(label[x] for x in e) for e in EDGES} == \
        {frozenset((a, b)) for a in NAMES for b in NAMES if a < b and a != '1' and b != '1' and
         ip([CHI[a][g] * tensor_with[g] for g in range(120)], CHI[b]) > 0}, 'not a graph isomorphism'
    Z = laufer(M8)
    assert [Z[NODES.index(x)] for x in NODES] == [CHI[label[x]][ONE].rational() for x in NODES], 'cycle != dims'
    assert (label[(5, 4)], label[(3, 2)], label[(2, 1)]) == ('2', '2*', '3*'), 'tips'
    return label, Z


assert AUT == 1, AUT
LABEL, ZF = s5(CHI['2'])
print(f'S5 PASS the staged graph has {AUT} automorphism, so the McKay labels are forced: the central curve is '
      f'{LABEL["C"]}; the chain over the 12 points is {"-".join(LABEL[(5, i)] for i in range(1, 5))} outward, the '
      f'chain over the 20 is {"-".join(LABEL[(3, i)] for i in range(1, 3))}, the curve over the 30 is '
      f'{LABEL[(2, 1)]}; the fundamental cycle {ZF} equals the labels\' dimensions')


# ---- S6 -----------------------------------------------------------------------------------------------------------
def s6(chi2p, chi3p):
    rows = {}
    for m, v in CLS.items():
        C = CEN[v[0]]
        rows[m] = (sum(h in GOLD for h in C), all(CHI['2'][h] == chi2p[h] for h in C), all(CHI['3'][h] == chi3p[h] for h in C))
    assert rows == {5: (8, False, False), 3: (0, True, True), 2: (0, True, True)}, rows
    fix12 = {h for g in CLS[5] for h in CEN[g]} - {ONE, MONE}
    assert fix12 == GOLD and len(GOLD) == 48 and all(sum(h in CEN[g] for g in CLS[5]) == 2 for h in GOLD)
    return rows


ROWS = s6(CHI['2*'], CHI['3*'])
print('S6 PASS on the stabilizers of the 12 points (8 golden elements each) 2 and 2\' differ, and so do 3 and 3\'; on '
      'those of the 20 and the 30 (no golden element) they agree. The golden elements are exactly the noncentral '
      'elements fixing one of the 12 points, each fixing two of them: 6 x 8 = 48')

# ---- S7 -----------------------------------------------------------------------------------------------------------
while len(S) < 48:
    S.append([t[g] * S[-1][g] - S[-2][g] for g in range(120)])


def pw(g, e):
    x = ONE
    for _ in range(e % ORD[g]):
        x = TAB[x][g]
    return x


def passes(chi_rho, d, g):
    """Does rho(g) have the eigenvalue lambda^-d, the weight of L_d at g's eigenline? (real characters: test with
    lambda^d + lambda^-d = t(g^d), which counts lambda^d and lambda^-d together)"""
    return (sum((chi_rho[pw(g, k)] * t[pw(g, d * k)] for k in range(ORD[g])), K(0)) * K(Fr(1, ORD[g]))).rational() > 0


DEGREES = [1, -1, -3, -5, -7, -9, -11]


def s7(sym):
    mult = lambda rho, k: ip(sym[k], CHI[rho])
    table = [(mult('2', 2 * n + 1), mult('2*', 2 * n + 1)) for n in range(6)]
    assert table == [(1, 0), (0, 0), (0, 0), (0, 1), (0, 0), (1, 0)], table
    first = {d: tuple(next(n for n in range(24) if 2 * n - d >= 0 and mult(r, 2 * n - d) > 0) for r in ('2', '2*'))
             for d in DEGREES}
    assert first[-1] == (0, 3) and first[-7] == (2, 0) and mult('2*', 7) == 1, first
    return table, first


TABLE7, FIRST = s7(S)
TABLE7 = [(int(a), int(b)) for a, b in TABLE7]
g10, g6, g4 = CLS[5][0], CLS[3][0], CLS[2][0]
for d in range(-11, 12, 2):
    q, qp = passes(CHI['2'], d, g10), passes(CHI['2*'], d, g10)
    assert (q, qp) == (d % 10 in (1, 9), d % 10 in (3, 7)), (d, q, qp)
    assert passes(CHI['2'], d, g6) == passes(CHI['2*'], d, g6) and passes(CHI['2'], d, g4) == passes(CHI['2*'], d, g4)
assert all(passes(CHI['2'], -1, g) for g in (g6, g4))
print(f'S7 PASS for L = L_-1, holomorphic equivariant maps into 2 begin at normal order 0 and into 2\' at order 3 '
      f'(Sym^7 holds one copy of 2\'); multiplicities (2, 2\') at n = 0..5: {TABLE7}. First orders (2, 2\') by '
      f'degree d: {FIRST}. Pointwise at the 12 points, 2 passes exactly when d = +-1 mod 10, 2\' exactly when '
      f'd = +-3 mod 10, neither when d = 5 mod 10; at the 20 and the 30 points the two agree for every odd d')

# ---- mutation arms ------------------------------------------------------------------------------------------------
def fires(f, *a):
    try:
        f(*a)
    except AssertionError:
        return True
    return False


arms_fired = {
    'M1': fires(s2, lambda h: t[h]),
    'M2': fires(s2, lambda h: CHI['2*'][h] * CHI['2*'][h] - 2),
    'M3': fires(s3, 120, CHAINS),
    'M4': fires(s3, 60, {m: hj(m, 1) for m in CLS}) and fires(s4, {m: hj(m, 1) for m in CLS}),
    'M5': fires(s5, CHI['2*']),
    'M6': fires(s6, CHI['2'], CHI['3']),
    'M7': fires(s7, [sig(x) for x in S]),
}
assert all(arms_fired.values()), arms_fired
print('mutation arms: ' + ', '.join(arms_fired) + ' each fire')
print('ALL PASS')
