#!/usr/bin/env python3
"""The Möbius-to-ALE bridge, §IV (2026-12-11): the chamber route.

§III descended A5-equivariant bundles V on X1 = T*P^1 to the E8 resolution r: Y~ -> Y = X1/A5 as the full sheaf
D(V) = r*((q_* V)^A5) / torsion, and found no odd d with D(L_d (x) rho) = R_rho, the McKay bundle. Ishii, Ito and
Nolla de Celis build Y~ a second way, as the iterated Hilbert scheme A5-Hilb(X1) with X1 = {+-1}-Hilb(C^2), and give
it a family of 2I-constellations. §IV of the page derives that this family's tautological bundles are
D_rho = D(O (x) rho) for rho through A5 and D_rho = D(L_1 (x) rho) for rho spinorial, where L_1 = L^v is the sign part
of the first stage's clusters. This check computes the D_rho, the Weyl element that carries the McKay dual basis to
them, and tests them against the paper's stability parameter with Craw and Ishii's polarization: for theta in a
chamber C, (x)_rho det(R_rho)^theta(rho) is ample on M_C, where theta-stable means theta > 0 on every proper subsheaf
(Craw and Ishii, arXiv:math/0211360v3, §2.1 and §3.2).

Notation as in §III (descent_check.py): 2 = Q, 2* = Q', 3 = Sym^2 Q, 3* = Sym^2 Q', 4' = Sym^3 Q; L_d = pi*O_E(d),
L = L_-1 the tautological line, L_1 = L^v. The curves are step 3's E1..E8 (E1 = 2, E2 = 3, E3 = 4', E4 = 5, E5 = 6,
E6 = 4, E7 = 2*, E8 = 3*). The spinorial irreducibles, those on which -1 acts by -1, are 2, 4', 6 and 2*, on E1, E3,
E5 and E7; the other four factor through A5. omega_rho is the dual basis, omega_rho . E_b = delta. The Weyl
elements u (L_1 on all four) and u_L (L on all four) are the page's w' and w''.

Exact arithmetic in Q(sqrt5) and Q throughout.
  C1  the eight descents, paired with E1..E8 as in §III: S1's local rule on the chains, and on the centre the
      Mumford pullback, checked against invariant sections (h0 = <Sym^(60n+d) 2, rho>, n = 0..4); §III's four
      rows reproduce;
  C2  the Gram test: for each of the 16 ways to give the four spinorial irreducibles L or L_1, the eight classes have
      the dual basis's Gram matrix M^-1, M the intersection matrix of E1..E8;
  C3  the Weyl element u with u(omega_rho) = c1(D_rho) is integral and preserves M. Its length (the number of positive
      roots it makes negative) is 51 plus the number of irreducibles given L, and giving rho L instead of L_1
      multiplies u on the right by the reflection in E_rho; a reduced word for the all-L_1 element;
  C4  the paper's theta (its Definition 2.4, with N = {+-1}): theta(rho) = theta^N(rho|N) + eps theta^A5(rho) for rho
      through A5 and theta^N(rho|N) for rho spinorial, where theta^N is -1 on N's trivial character and +1 on its
      sign, theta^A5 is positive on A5's nontrivial irreducibles, and 0 < eps << 1. The polarization
      (x) det(D_rho)^theta(rho) is positive on all eight curves, for every such theta^A5 and every small eps, for
      exactly one of the 16 choices: L_1 on all four. Its first-stage part has degree 1 on E5 and 0 on the other
      seven curves, and its eps part is positive on those seven. The first-stage part is the class of D(L_60):
      L_60 has trivial isotropy at the 12, 20 and 30 points, so it descends to Y, and the descent pairs
      (0, 0, 0, 0, 1, 0, 0, 0) by both routes;
  C5  the same chamber, root by root: the positive roots on which theta is negative are exactly the 51 that u makes
      negative. The first-stage part vanishes on 14 positive roots, which u carries onto the positive roots of the
      three chains (A4 + A2 + A1), the curves r contracts. With the McKay bundles in place of the D_rho, the
      polarization is negative on E2, E4, E6 and E8, so theta is not in G-Hilb's chamber (the paper's Corollary 7.4);
  C6  the reflected first stage: theta^N in {+-1}'s other chamber, +1 on the trivial character and -1 on the sign,
      with the same eps part. The paper's Remark 2.8 allows any G/N-invariant generic first-stage parameter, in a
      proof written for threefolds. Exactly one choice passes, L on all four, and its chamber is the all-L
      element's, 55 walls from G-Hilb's; 51 + 55 + 14 = 120. The two pure chambers are 106 walls apart: the 51
      and the 55 are disjoint, and u u_L^-1 has length 106, though u_L = u s1 s3 s5 s7.

Mutation arms: each must make the check it targets fail, for the reason named.
  M1  every spinorial irreducible given L instead of L_1 (C4: E5);
  M2  theta^N reversed, +1 on the trivial character and -1 on the sign (C4: E5);
  M3  the polarization taken as (x) det(D_rho)^-theta(rho) (C4: E5);
  M4  eps = 0, the first stage alone (C4: a chain curve of degree 0);
  M5  one pairing changed, D(O (x) 3*) on E8 (C2: the Gram matrix);
  M6  route two reading Sym^(60n-d) (C1: the centre's two routes);
  M7  the McKay labels built by tensoring with 2* (C1: section III's rows);
  M8  u replaced by its inverse in the root-by-root test (C5: the inversion set);
  M9  the reflection for L multiplied on the left (C3: the right multiplication);
  M10 the reflected first stage tested against the all-L_1 element (C6: the inversion set);
  M11 the four reflections s1 s3 s5 s7 in place of u u_L^-1 (C6: 106 walls);
  M12 L_120 in place of L_60 (C4: the first-stage class).

Usage: python3 -I -B chamber_check.py"""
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
MINUS = IDX[(K(-1), K(0), K(0), K(0))]
assert all(sum(x * x for x in q) == 1 for q in G)


def order(i):
    k, j = 1, i
    while j != ONE:
        j, k = TAB[j][i], k + 1
    return k


ORD = [order(i) for i in range(120)]

# ---- characters -----------------------------------------------------------------------------------------------------
t = [2 * q[0] for q in G]                                                     # chi_2: twice the real part
S = [[K(1)] * 120, t[:]]
while len(S) < 400:                                                           # route 2 reaches Sym^(240 + d)
    S.append([t[g] * S[-1][g] - S[-2][g] for g in range(120)])                # Sym^n: Chebyshev recursion
sig = lambda chi: [x.sigma() for x in chi]
CHI = {'1': S[0], '2': S[1], '3': S[2], "4'": S[3], '5': S[4], '6': S[5], "2*": sig(S[1]), "3*": sig(S[2])}
CHI['4'] = [S[6][g] - CHI['3*'][g] for g in range(120)]
NAMES = ['1', '2', '3', "4'", '5', '6', '4', '3*', '2*']                     # * marks a Galois partner


def ip(x, y):
    return (sum((x[g] * y[g] for g in range(120)), K(0)) * K(Fr(1, 120))).rational()


assert all(ip(CHI[a], CHI[b]) == (a == b) for a in NAMES for b in NAMES), 'not orthonormal'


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


# ---- linear algebra over Q ------------------------------------------------------------------------------------------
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


def mul(A, B):
    return [[sum(Fr(A[i][k]) * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return [list(r) for r in zip(*A)]


def app(U, v):
    return tuple(sum(U[i][k] * v[k] for k in range(len(v))) for i in range(len(U)))


I8 = [[Fr(int(i == j)) for j in range(8)] for i in range(8)]


def pw(g, e):
    x = ONE
    for _ in range(e % ORD[g]):
        x = TAB[x][g]
    return x


COS = {5: PH, 3: H, 2: K(0)}                                                   # cos(pi/m): the axis generators
CLS = {m: [g for g in range(120) if G[g][0] == COS[m]] for m in (5, 3, 2)}
assert {m: len(v) for m, v in CLS.items()} == {5: 12, 3: 20, 2: 30}
assert all(ORD[g] == 2 * m for m, v in CLS.items() for g in v)
GEN = {m: v[0] for m, v in CLS.items()}
ARMS = ((5, 4), (3, 2), (2, 1))                                                # the orbit's m, its chain's length


# ---- §III's rule (descent_check.py's S1, S2, S3 and S5) ----------------------------------------------------------
def local_rule(m, k):
    """The full sheaf of M_k = {f : f(g p) = zeta^k f(p)} on the minimal resolution of C^2/C_m, toric, as in §III:
    the degrees on the curves at distance 1..m-1 from E's strict transform, and the generator next to it."""
    mons = [(a, b) for a in range(2 * m + 1) for b in range(2 * m + 1) if (a - b - k) % m == 0]
    pair = lambda j, u: Fr(j * u[0] + (m - j) * u[1], m)
    phi = [min(pair(j, u) for u in mons) for j in range(m + 1)]
    gen = []
    for j in range(m):
        best = [u for u in mons if pair(j, u) == phi[j] and pair(j + 1, u) == phi[j + 1]]
        assert len(best) == 1, ('not invertible on a chart', m, k, j, best)
        gen.append(best[0])
    deg = {j: 2 * phi[j] - phi[j - 1] - phi[j + 1] for j in range(1, m)}
    return [deg[m - s] for s in range(1, m)], gen[m - 1]


for _m, _ in ARMS:
    for _k in range(_m):
        assert local_rule(_m, _k) == ([int(s == _k) for s in range(1, _m)], (0, (_m - _k) % _m)), (_m, _k)


def eig_mult(chi, g, s):
    """multiplicity of lambda^s as an eigenvalue of rho(g), lambda = e^(i pi/m)"""
    n = ORD[g]
    return (sum((chi[pw(g, j)] * t[pw(g, s * j)] for j in range(n)), K(0)) * K(Fr(1, 2 * n))).rational()


def isotropy(chi, d):
    """multiplicities of zeta^k, k = 0..m-1, on the fibre of L_d (x) rho at the point of GEN[m]; L_d has weight
    lambda^-d there (L_-1 is the line, on which the generator acts by lambda)"""
    out = {}
    for m, _ in ARMS:
        mult = [eig_mult(chi, GEN[m], 2 * k + d) for k in range(m)]
        assert sum(mult) == chi[ONE].rational(), (m, mult)
        out[m] = [int(x) for x in mult]
    return out


def chain_solve(a):
    n = len(a)
    A = [[-2 if i == j else 1 if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]
    return solve(A, a)


def route1(iso, deg_E):
    """the centre by the Mumford pullback, deg(V|E)/60, plus the chain solves; the chains' pairings are S1's"""
    total, pairs = Fr(deg_E, 60), {}
    for m, _ in ARMS:
        a = [0] * (m - 1)
        for k in range(1, m):
            a[k - 1] += iso[m][k]
        pairs[m] = a
        total += chain_solve(a)[0]
    return total, pairs


def h0(rho, e):
    return 0 if e < 0 else int(ip(S[e], CHI[rho]))


def route2(rho, d, sign=1, N=5):
    """the centre by invariant sections: h(n) = h0(F~|C~ (x) O(n)) = <Sym^(60n+d) 2, rho>. If every summand of the
    splitting is at least 1 - N, then h(N-1) - h(N-2) is the rank and the degree is h(N-1) - N rank"""
    rank = int(CHI[rho][ONE].rational())
    hs = [h0(rho, 60 * n + sign * d) for n in range(N)]
    assert hs[N - 1] - hs[N - 2] == rank, ('C1 centre: a summand below', 1 - N, rho, d, hs)
    return hs[N - 1] - N * rank, hs


REC_ORDER = ['2', '3', "4'", '5', '6', '4', '2*', '3*']                          # step 3's E1..E8
ADJ = {(a, b) for a in REC_ORDER for b in REC_ORDER if a != b and ip([CHI[a][g] * t[g] for g in range(120)], CHI[b]) > 0}
MREC = [[-2 if a == b else int((a, b) in ADJ) for b in REC_ORDER] for a in REC_ORDER]
assert det([[-x for x in row] for row in MREC]) == 1
DIST, frontier = {'1': 0}, ['1']                                                 # McKay distance from the trivial node
while frontier:
    nxt = []
    for a in frontier:
        for b in NAMES:
            if b not in DIST and ip([CHI[a][g] * t[g] for g in range(120)], CHI[b]) > 0:
                DIST[b] = DIST[a] + 1
                nxt.append(b)
    frontier = nxt
assert [DIST[x] for x in REC_ORDER[:7]] == list(range(1, 8)) and ('3*', '6') in ADJ, 'not step 3\'s E1..E8'
DIM = {r: int(CHI[r][ONE].rational()) for r in REC_ORDER}
SPIN = [r for r in REC_ORDER if CHI[r][MINUS] == -DIM[r]]                       # -1 acts by -1
assert SPIN == ['2', "4'", '6', '2*'] and all(CHI[r][MINUS] == DIM[r] for r in REC_ORDER if r not in SPIN), SPIN
NONSP = [r for r in REC_ORDER if r not in SPIN]
assert [REC_ORDER.index(r) for r in SPIN] == [0, 2, 4, 6]                         # E1, E3, E5, E7


def labels(tensor_with):
    centre, arm = arms(tensor_with)
    lab = {'C': centre}
    for m, n in ARMS:
        for s in range(1, n + 1):
            lab[(m, s)] = arm[n][s - 1]
    return lab


def pairing_vec(c, pairs, lab):
    p = {lab['C']: c}
    for m, n in ARMS:
        for s in range(1, n + 1):
            p[lab[(m, s)]] = pairs[m][s - 1]
    assert all(Fr(x).denominator == 1 for x in p.values()), p
    return [int(p[x]) for x in REC_ORDER]


LAB = labels(CHI['2'])
DESCENT_ROWS = {('2', -1): [0, 0, 0, 1, -2, 1, 0, 1], ('2*', -1): [1, 0, 1, 0, -2, 1, 0, 1],
            ('2', 1): [1, 0, 0, 0, -1, 0, 1, 1], ('2*', 1): [0, 1, 0, 1, -2, 0, 1, 1]}


# ---- C1 -------------------------------------------------------------------------------------------------------------
def c1(lab=LAB, sign=1):
    rows, hs = {}, {}
    for r in REC_ORDER:
        for d in ((-1, 1) if r in SPIN else (0,)):
            iso = isotropy(CHI[r], d)
            c, pairs = route1(iso, DIM[r] * d)
            corr = Fr(DIM[r] * d, 60) - sum(Fr(iso[m][k] * (m - k), m) for m, _ in ARMS for k in range(1, m))
            c2, hs[(r, d)] = route2(r, d, sign)
            assert c == corr == c2, ('C1 centre: the two routes differ', r, d, c, corr, c2)
            rows[(r, d)] = pairing_vec(c, pairs, lab)
    for key, want in DESCENT_ROWS.items():
        assert rows[key] == want, ("C1 section III's rows", key, rows[key], want)
    return rows, hs


ROWS, HS = c1()
fmt = lambda r, d: (f'O (x) {r}' if d == 0 else f'{"L" if d < 0 else "L_1"} (x) {r}')
print('C1 PASS the eight descents, pairings with E1..E8 (the centre E5 by the Mumford pullback and by invariant '
      'sections, which agree; section III\'s four rows reproduce): ' +
      '; '.join(f'{fmt(r, d)}: {ROWS[(r, d)]}' for r in REC_ORDER for d in ((-1, 1) if r in SPIN else (0,))))

# ---- C2 -------------------------------------------------------------------------------------------------------------
MINV = tr([solve(MREC, [int(i == j) for i in range(8)]) for j in range(8)])
assert mul(MREC, MINV) == I8
CHOICES = [dict(zip(SPIN, ds)) for ds in itertools.product((1, -1), repeat=4)]        # 1: L_1, -1: L
ALL_L1 = {r: 1 for r in SPIN}


def pmat(rows, choice):
    return [rows[(r, choice[r])] if r in SPIN else rows[(r, 0)] for r in REC_ORDER]


def c2(rows, poke=None):
    dets = {}
    for ch in CHOICES:
        P = pmat(rows, ch)
        if poke:
            P = poke(P)
        assert mul(mul(P, MINV), tr(P)) == MINV, ('C2 Gram', ch)
        dets[tuple(ch.values())] = det(P)
    return dets


DETS = c2(ROWS)
print('C2 PASS for all 16 ways to give 2, 4\', 6, 2* the line L or L_1, the eight classes have the dual basis\'s Gram '
      'matrix M^-1 (M the intersection matrix of E1..E8); det of the pairing matrix: '
      f'{int(DETS[(1, 1, 1, 1)])} for L_1 on all four, {int(DETS[(-1, -1, -1, -1)])} for L on all four')

# ---- C3 -------------------------------------------------------------------------------------------------------------
REFL = [[[Fr(int(a == b)) + (MREC[i][b] if a == i else 0) for b in range(8)] for a in range(8)] for i in range(8)]


def weyl(P):
    U = mul(mul(MINV, tr(P)), MREC)
    assert all(x.denominator == 1 for row in U for x in row), 'C3 not integral'
    assert mul(mul(tr(U), MREC), U) == [[Fr(x) for x in row] for row in MREC], 'C3 not an isometry'
    return U


ROOTS, frontier = set(), [tuple(Fr(int(i == j)) for j in range(8)) for i in range(8)]
while frontier:
    nxt = []
    for a in frontier:
        if a not in ROOTS:
            ROOTS.add(a)
            nxt.extend(app(R, a) for R in REFL)
    frontier = nxt
POS = sorted(a for a in ROOTS if all(x >= 0 for x in a))
assert len(ROOTS) == 240 and len(POS) == 120 and max(POS, key=sum) == tuple(Fr(DIM[r]) for r in REC_ORDER)
negative = lambda v: all(x <= 0 for x in v)
inversions = lambda U: [a for a in POS if negative(app(U, a))]


def c3(rows, left=False):
    U1 = weyl(pmat(rows, ALL_L1))
    lengths = {}
    for ch in CHOICES:
        U = weyl(pmat(rows, ch))
        flipped = [REC_ORDER.index(r) for r in SPIN if ch[r] == -1]
        V = U1
        for i in flipped:
            V = mul(REFL[i], V) if left else mul(V, REFL[i])
        assert U == V, ('C3 the right multiplication', ch)
        lengths[tuple(ch.values())] = len(inversions(U))
        assert lengths[tuple(ch.values())] == 51 + len(flipped), ('C3 length', ch, lengths[tuple(ch.values())])
    word, V = [], U1
    while V != I8:
        i = next(i for i in range(8) if negative([V[a][i] for a in range(8)]))
        V = mul(V, REFL[i])
        word.append(i + 1)
    word.reverse()
    W = I8
    for i in word:
        W = mul(W, REFL[i - 1])
    assert W == U1 and len(word) == 51, 'C3 reduced word'
    return U1, lengths, word


U1, LENGTHS, WORD = c3(ROWS)
print('C3 PASS the Weyl element u with u(omega_rho) = c1(D_rho) is integral and an isometry for all 16 choices; its '
      'length (positive roots made negative, of the 120) is 51 plus the number of irreducibles given L: '
      f'{sorted(set(LENGTHS.values()))}; giving rho L multiplies u on the right by the reflection in E_rho. For L_1 '
      f'on all four, u = s_i1 s_i2 ... s_i51 with i = {"".join(str(i) for i in WORD)} (s_i the reflection in E_i)')

# ---- C4 -------------------------------------------------------------------------------------------------------------
def theta_first(tN=(-1, 1)):
    """theta^N(rho|N) for each rho in step 3's order: rho|N is dim(rho) copies of the trivial character or the sign"""
    return [DIM[r] * (tN[1] if r in SPIN else tN[0]) for r in REC_ORDER]


def polar(P, tN=(-1, 1), sgn=1, eps_on=True):
    """the curves on which (x) det(D_rho)^(sgn theta(rho)) fails to be positive for some theta^A5 positive on A5's
    nontrivial irreducibles or some small eps > 0. Degree on E_i: a_i + eps b_i, a_i = sum theta^N(rho|N) P[rho][i],
    b_i = sum theta^A5(rho) P[rho][i] over rho through A5"""
    thN, bad, parts = theta_first(tN), [], []
    for i in range(8):
        a = sgn * sum(thN[j] * P[j][i] for j in range(8))
        col = [sgn * P[REC_ORDER.index(r)][i] for r in NONSP]
        ok = a > 0 or (eps_on and a == 0 and min(col) >= 0 and max(col) > 0)
        parts.append((a, col))
        if not ok:
            bad.append(i + 1)
    return bad, parts


def theta_full(tN, thA5, eps):
    """the paper's theta on every irreducible, the trivial one included, and its sum over the regular representation"""
    th = {r: Fr(DIM[r] * (tN[1] if r in SPIN else tN[0])) for r in REC_ORDER}
    for r, x in zip(NONSP, thA5):
        th[r] += eps * x
    th['1'] = tN[0] - eps * sum(DIM[r] * x for r, x in zip(NONSP, thA5))     # theta^A5 vanishes on A5's regular rep
    assert th['1'] + sum(DIM[r] * th[r] for r in REC_ORDER) == 0
    return th


SAMPLES = [(1, 1, 1, 1), (1, 2, 3, 4), (7, 1, 1, 5)]                            # theta^A5 on 3, 5, 4, 3*
EPS = Fr(1, 1000)


def c4(rows, tN=(-1, 1), sgn=1, eps_on=True, give=None, expect=(1, 1, 1, 1), tag='C4'):
    fails, parts = {}, {}
    for ch in CHOICES:
        key = tuple(ch.values())
        fails[key], parts[key] = polar(pmat(rows, give or ch), tN, sgn, eps_on)
    bad, a = fails[expect], [x for x, _ in parts[expect]]
    if bad:
        reason = (f'{tag} E5' if 5 in bad else f'{tag} a chain curve of degree 0' if all(a[i - 1] == 0 for i in bad)
                  else f'{tag} a chain curve')
        raise AssertionError((reason, bad, a))
    passing = [k for k, b in fails.items() if not b]
    assert passing == [expect], (f'{tag} more than one choice passes', passing)
    assert a == [0, 0, 0, 0, 1, 0, 0, 0], (f'{tag} first-stage part', a)
    for ch in CHOICES:                                                          # the same verdicts at explicit theta
        P = pmat(rows, give or ch)
        for thA5 in SAMPLES:
            th = theta_full(tN, thA5, EPS)
            deg = [sgn * sum(th[r] * P[j][i] for j, r in enumerate(REC_ORDER)) for i in range(8)]
            assert (min(deg) > 0) == (tuple(ch.values()) == expect), (f'{tag} explicit theta', ch, thA5, deg)
    return fails, parts[expect]


FAILS, PARTS = c4(ROWS)


def first_class(d=60):
    """the first-stage part as a descended line bundle: L_d (x) 1, its isotropy, and its pairings by both routes"""
    iso = isotropy(CHI['1'], d)
    assert all(iso[m] == [1] + [0] * (m - 1) for m, _ in ARMS), ('C4 L_d isotropy', d, iso)
    c, pairs = route1(iso, d)
    c2, _ = route2('1', d)
    assert c == c2, ('C1 centre: the two routes differ', d, c, c2)
    vec = pairing_vec(c, pairs, LAB)
    assert vec == [int(a) for a, _ in PARTS], ('C4 the first-stage class', d, vec)
    return vec


V60 = first_class()
print('C4 PASS the paper\'s theta (Definition 2.4: theta^N = -1, +1 on N\'s trivial character and sign; theta^A5 > 0 '
      'on A5\'s nontrivial irreducibles; 0 < eps << 1) makes (x) det(D_rho)^theta(rho) positive on all eight curves '
      'for exactly one of the 16 choices, L_1 on all four, for every such theta^A5 (spot values '
      f'{SAMPLES} on 3, 5, 4, 3* at eps = {EPS} agree). Its first-stage part has degrees '
      f'{[int(a) for a, _ in PARTS]} on E1..E8; the eps part\'s coefficients on (3, 5, 4, 3*) are, curve by curve, '
      f'{[c for _, c in PARTS]}, so non-negative and nonzero on the seven curves where the first-stage part is 0. '
      f'L on all four fails on ' + ', '.join(f'E{i}' for i in FAILS[(-1, -1, -1, -1)]) + ', where its first-stage '
      f'part has degrees {[int(a) for a, _ in polar(pmat(ROWS, {r: -1 for r in SPIN}))[1]]}. The first-stage part '
      f'is the class of D(L_60): L_60 has trivial isotropy at the 12, 20 and 30 points, so it descends to Y, and '
      f'the descent pairs {V60} by both routes')


# ---- C5 -------------------------------------------------------------------------------------------------------------
CHAIN_ROOTS = sorted(a for a in POS if a[REC_ORDER.index('6')] == 0)            # positive roots without E5


def c5(U, tN=(-1, 1), tag='C5'):
    thN = theta_first(tN)
    first = lambda a: sum(thN[j] * a[j] for j in range(8))
    ties = [a for a in POS if first(a) == 0]
    for a in ties:                                                              # eps decides: theta^A5 > 0 there
        assert any(a[REC_ORDER.index(r)] > 0 for r in NONSP), (f'{tag} tie on spinorial support', a)
    inv_theta = [a for a in POS if first(a) < 0]
    for thA5 in SAMPLES:
        th = theta_full(tN, thA5, EPS)
        vals = [sum(th[r] * a[j] for j, r in enumerate(REC_ORDER)) for a in POS]
        assert 0 not in vals and [a for a, v in zip(POS, vals) if v < 0] == inv_theta, (f'{tag} explicit theta', thA5)
    assert inv_theta == inversions(U), (f'{tag} inversion set', len(inv_theta), len(inversions(U)))
    assert len(CHAIN_ROOTS) == 14 and sorted(app(U, a) for a in ties) == CHAIN_ROOTS, (f'{tag} the face', len(ties))
    return inv_theta, ties


INV_THETA, TIES = c5(U1)
MCKAY = polar(I8)[0]                                                            # the McKay pairing matrix is I
assert MCKAY == [2, 4, 6, 8], ('C5 McKay', MCKAY)
print(f'C5 PASS root by root: the positive roots on which the paper\'s theta is negative (where its first-stage part '
      f'is negative; where that part is 0, each root has support on an irreducible through A5, so the eps part '
      f'decides, positively) are exactly the {len(INV_THETA)} that u makes negative, and no root lies on a wall at '
      f'the spot values. The first-stage part is 0 on {len(TIES)} positive roots, which u carries onto the positive '
      f'roots without E5, those of the three chains (A4 + A2 + A1: 10 + 3 + 1). With the McKay bundles in place of '
      f'the D_rho, the polarization is negative on {", ".join(f"E{i}" for i in MCKAY)}, where theta is negative: '
      f'theta is not in G-Hilb\'s '
      f'chamber (Corollary 7.4)')


# ---- C6 -------------------------------------------------------------------------------------------------------------
UL = weyl(pmat(ROWS, {r: -1 for r in SPIN}))
FAILS6, PARTS6 = c4(ROWS, tN=(1, -1), expect=(-1, -1, -1, -1), tag='C6')
INV6, TIES6 = c5(UL, tN=(1, -1), tag='C6')
assert TIES6 == TIES and len(INV6) + len(INV_THETA) + len(TIES) == 120, (len(INV6), len(INV_THETA), len(TIES))
UL_INV = mul(mul(MINV, tr(UL)), MREC)                                           # an isometry's inverse
S1357 = mul(mul(REFL[0], REFL[2]), mul(REFL[4], REFL[6]))                       # the four spinorial reflections
assert mul(U1, S1357) == UL


def gap(W):
    """the two pure chambers: the roots that separate them, and the length of the element W between them"""
    sep = set(INV_THETA) | set(INV6)
    assert not set(INV_THETA) & set(INV6) and len(sep) == 106, ('C6 separating roots', len(sep))
    assert len(inversions(W)) == 106, ('C6 106 walls', len(inversions(W)))
    return len(sep)


GAP = gap(mul(U1, UL_INV))
print(f'C6 PASS the reflected first stage, theta^N = +1 on N\'s trivial character and -1 on its sign (the other '
      f'chamber of {{+-1}}, which Remark 2.8 allows in a proof written for threefolds), with the same eps part: '
      f'exactly one of the 16 choices passes, L on all four, with first-stage degrees '
      f'{[int(a) for a, _ in PARTS6]}; root by root its chamber is the all-L element\'s, {len(INV6)} walls from '
      f'G-Hilb\'s. The paper\'s first-stage part is negative on {len(INV_THETA)} positive roots, positive on '
      f'{len(INV6)} and 0 on {len(TIES)}: {len(INV_THETA)} + {len(INV6)} + {len(TIES)} = 120. The two pure chambers '
      f'are {GAP} walls apart: the {len(INV_THETA)} and the {len(INV6)} are disjoint, and u u_L^-1 has length '
      f'{len(inversions(mul(U1, UL_INV)))}, though u_L = u s1 s3 s5 s7')


# ---- mutation arms --------------------------------------------------------------------------------------------------
def fires(reason, f, *a, **kw):
    """the arm fires when f raises an AssertionError whose first argument names the reason"""
    try:
        f(*a, **kw)
    except AssertionError as e:
        msg = e.args[0] if e.args else ''
        msg = msg[0] if isinstance(msg, tuple) else msg
        return isinstance(msg, str) and msg.startswith(reason), msg
    return False, 'no failure'


def poke(P):
    Q = [row[:] for row in P]
    Q[7][7] -= 1
    return Q


ARMS_RUN = {
    'M1': fires('C4 E5', c4, ROWS, give={r: -1 for r in SPIN}),
    'M2': fires('C4 E5', c4, ROWS, tN=(1, -1)),
    'M3': fires('C4 E5', c4, ROWS, sgn=-1),
    'M4': fires('C4 a chain curve of degree 0', c4, ROWS, eps_on=False),
    'M5': fires('C2 Gram', c2, ROWS, poke=poke),
    'M6': fires('C1 centre', c1, sign=-1),
    'M7': fires("C1 section III's rows", c1, lab=labels(CHI['2*'])),
    'M8': fires('C5 inversion set', c5, mul(mul(MINV, tr(U1)), MREC)),
    'M9': fires('C3 the right multiplication', c3, ROWS, left=True),
    'M10': fires('C6 inversion set', c5, U1, tN=(1, -1), tag='C6'),
    'M11': fires('C6 106 walls', gap, S1357),
    'M12': fires('C4 the first-stage class', first_class, 120),
}
assert all(ok for ok, _ in ARMS_RUN.values()), {k: v for k, v in ARMS_RUN.items() if not v[0]}
print('mutation arms, each red for the reason named: ' + '; '.join(f'{k} ({v[1]})' for k, v in ARMS_RUN.items()))
print('ALL PASS')
