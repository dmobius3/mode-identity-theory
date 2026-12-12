#!/usr/bin/env python3
"""The Möbius-to-ALE bridge, §I (2026-12-11): what the carrier's domain RP^3 can see of the Galois pair.

Exact arithmetic in Q(sqrt5) throughout C1 to C7, C9 and C10's group step; C8 is floating point. Builds
2I as 120 unit quaternions (left multiplication on S^3), its nine irreducible characters and every subgroup, then:

  C1  the central sign tau(-I) of each irreducible: the sector table of the projective carrier's Lemma 1;
  C2  the Galois partners agree exactly off the golden classes (orders 5 and 10) and differ at every golden element,
      for the fundamental pair (2, 2') and the adjoint pair (3, 3');
  C3  the subgroup criterion: for every subgroup H of 2I, 2|H = 2'|H (and 3|H = 3'|H) exactly when H has no element
      of order 5 or 10, equivalently when 5 does not divide |H|; the band's subgroup {+-1} is among them; the 76
      subgroups are A5's 59, lifted, and the 17 of odd order;
  C4  the maximal subgroups that cannot separate the pair;
  C5  induced from the center: each sector of RP^3, read on S^3/2I, holds the partners with equal multiplicity;
  C6  the McKay arms: the tips of the arms of length 4, 2 and 1;
  C7  first occurrences in Sym^n of the defining representation;
  C8  at the extremal pose of the self-intersection page's Theorem 3, which axes reach the first self-meeting width
      (a reading check of a derived result: Theorem 3 is DERIVED, with an exact check at that pose);
  C9  a negative control for pair-only reasoning: three elements of orders 4, 4 and 6, each pair inside a golden-free
      subgroup, that together generate 2I;
  C10 at that pose, the axes' generators reaching the first self-meeting width generate 2I, and so does the adjacent
      three-fold and five-fold pair alone.

Mutation arms: each must make the check it targets fail.
  M1  the Galois automorphism replaced by the identity (C2, C3);
  M2  golden taken as order 10 only (C3);
  M3  the McKay graph built by tensoring with 2' instead of 2 (C6).

Usage: python3 -I -B domain_check.py"""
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
print('2I built: 120 elements, closed; nine irreducible characters, orthonormal; real parts and characters in Q(sqrt5)')

# ---- C1 -----------------------------------------------------------------------------------------------------------
sign = {a: CHI[a][MONE].rational() / CHI[a][ONE].rational() for a in NAMES}
spin = sorted(a for a in NAMES if sign[a] == -1)
assert spin == sorted(["2", "2*", "4'", "6"]) and all(sign[a] == 1 for a in NAMES if a not in spin)
print(f"C1 PASS central sign -1 exactly on {spin}; +1 on the rest (Lemma 1's sector table; 2* = 2', 3* = 3')")


# ---- C2 -----------------------------------------------------------------------------------------------------------
def c2(chi2, chi2p, chi3, chi3p, golden):
    return all((chi2[g] == chi2p[g]) == (ORD[g] not in golden) and (chi3[g] == chi3p[g]) == (ORD[g] not in golden)
               for g in range(120))


assert c2(CHI['2'], CHI['2*'], CHI['3'], CHI['3*'], GOLDEN)
print(f'C2 PASS the partners agree at every element outside orders 5 and 10 and differ at each of the '
      f'{sum(ORD[g] in GOLDEN for g in range(120))} golden elements, for (2, 2*) and for (3, 3*)')

# ---- C3 -----------------------------------------------------------------------------------------------------------
def closure(gens):
    Hs, frontier = {ONE}, [ONE]
    while frontier:
        new = []
        for h in frontier:
            for g in gens:
                k = TAB[h][g]
                if k not in Hs:
                    Hs.add(k)
                    new.append(k)
        frontier = new
    return frozenset(Hs)


SUB = {closure([a, b]) for a in range(120) for b in range(a, 120)}            # every subgroup of 2I is 2-generated


def c3(chi2, chi2p, chi3, chi3p, golden):
    bad = []
    for Hs in SUB:
        free = all(ORD[h] not in golden for h in Hs)
        if (all(chi2[h] == chi2p[h] for h in Hs) != free) or (all(chi3[h] == chi3p[h] for h in Hs) != free):
            bad.append(len(Hs))
    return bad


assert c3(CHI['2'], CHI['2*'], CHI['3'], CHI['3*'], GOLDEN) == []
assert all(all(ORD[h] not in GOLDEN for h in Hs) == (len(Hs) % 5 != 0) for Hs in SUB)
assert sum(MONE in Hs for Hs in SUB) == 59 and sorted(len(Hs) for Hs in SUB if MONE not in Hs) == [1] + [3] * 10 + [5] * 6
by = {}
for Hs in SUB:
    by.setdefault(len(Hs), []).append(all(ORD[h] not in GOLDEN for h in Hs))
band = frozenset({ONE, MONE})
assert band in SUB and all(CHI['2'][h] == CHI['2*'][h] for h in band)
print(f'C3 PASS {len(SUB)} subgroups (59 containing -1, lifted from A5, and 17 of odd order); at each, 2 = 2* and '
      f'3 = 3* on it exactly when it has no element of order 5 or 10, exactly when 5 does not divide its order. By order (count, golden-free): ' + ', '.join(f'{n}: {len(v)}{" free" if all(v) else ""}'
                                                            for n, v in sorted(by.items())))

# ---- C4 -----------------------------------------------------------------------------------------------------------
free = [Hs for Hs in SUB if all(ORD[h] not in GOLDEN for h in Hs)]
maximal = [Hs for Hs in free if not any(Hs < F for F in free)]
mx = sorted(len(Hs) for Hs in maximal)
assert mx == [12] * 10 + [24] * 5, mx
d12 = [Hs for Hs in maximal if len(Hs) == 12][0]
assert sorted(ORD[h] for h in d12).count(4) == 6
print('C4 PASS the maximal golden-free subgroups: the 5 binary tetrahedral (order 24) and the 10 binary dihedral of '
      'order 12; every other golden-free subgroup lies in one of them')

# ---- C5 -----------------------------------------------------------------------------------------------------------
ind = {s: {a: (CHI[a][ONE] + s * CHI[a][MONE]).rational() / 2 for a in NAMES} for s in (1, -1)}
for s in (1, -1):
    assert ind[s]['2'] == ind[s]['2*'] and ind[s]['3'] == ind[s]['3*']
    assert sum(m * CHI[a][ONE].rational() for a, m in ind[s].items()) == 60
fmt = lambda d: ' + '.join(f'{m}x{a}' for a, m in d.items() if m)
print(f'C5 PASS induced to 2I from the center: sign sector = {fmt(ind[-1])}; periodic sector = {fmt(ind[1])} '
      f'(dimension 60 each); partners with equal multiplicity')


# ---- C6 -----------------------------------------------------------------------------------------------------------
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


centre, ARMS = arms(CHI['2'])
assert centre == '6' and {n: p[-1] for n, p in ARMS.items()} == {4: '2', 2: '2*', 1: '3*'}
print(f'C6 PASS McKay arms from the trivalent node {centre}: ' +
      '; '.join(f'length {n} {"-".join(p)} (tip {p[-1]})' for n, p in sorted(ARMS.items(), reverse=True)))

# ---- C7 -----------------------------------------------------------------------------------------------------------
first = {a: next(n for n in range(13) if ip(S[n], CHI[a]) > 0) for a in NAMES}
assert first == {'1': 0, '2': 1, '3': 2, "4'": 3, '5': 4, '6': 5, '4': 6, '3*': 6, '2*': 7}
print(f'C7 PASS first occurrence in Sym^n: ' + ', '.join(f'{a} at {n}' for a, n in first.items()))

# ---- C8 (floating point) ------------------------------------------------------------------------------------------
axes = {}
for q in G:
    v = [float(x) for x in q[1:]]
    r = math.sqrt(sum(x * x for x in v))
    if r < 1e-12:
        continue
    u = tuple(x / r for x in v)
    u = max(u, tuple(-x for x in u))
    key = tuple(round(x, 9) for x in u)
    ent = axes.setdefault(key, [u, set(), []])
    ent[1].add(ORD[IDX[q]])
    ent[2].append(IDX[q])
AX = {v[0]: (2 if v[1] <= {4} else 3 if v[1] <= {3, 6} else 5) for v in axes.values()}
GEN = {v[0]: max(v[2], key=lambda i: float(G[i][0])) for v in axes.values()}             # angle pi/m on the axis
assert sorted(list(AX.values()).count(m) for m in (2, 3, 5)) == [6, 10, 15] and len(AX) == 31
dot = lambda x, y: sum(a * b for a, b in zip(x, y))
cross = lambda x, y: (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])
unit = lambda x: tuple(c / math.sqrt(dot(x, x)) for c in x)
THETA = math.atan(3 - math.sqrt(5))
a3, a5 = min(((a, b) for a in AX for b in AX if AX[a] == 3 and AX[b] == 5),
             key=lambda ab: abs(math.acos(abs(dot(*ab))) - THETA))
a5_key = a5
if dot(a3, a5) < 0:
    a5 = tuple(-x for x in a5)
assert abs(math.acos(dot(a3, a5)) - THETA) < 1e-9
b = unit(tuple(x + y for x, y in zip(a3, a5)))
N = unit(cross(a3, a5))
e = cross(b, N)
assert abs(dot(cross(N, e), b) - 1) < 1e-12
cm = {2: 0.0, 3: 1 / math.sqrt(3), 5: 1 / math.tan(math.pi / 5)}


def Tn(n, m):
    nb, ne, nN = dot(n, b), dot(n, e), dot(n, N)
    if abs(1 - nb * nb) < 1e-15:
        return 0.0
    if abs(1 - ne * ne) < 1e-15:
        return math.inf
    return (1 - nb * nb) / (math.sqrt(cm[m] ** 2 * nN ** 2 + (1 - ne * ne) * (1 - nb * nb)) + cm[m] * abs(nN))


W = {k: math.atan(Tn(k, m)) for k, m in AX.items()}
wmin = min(W.values())
hit = sorted(AX[k] for k, w in W.items() if abs(w - wmin) < 1e-12)
assert abs(wmin - THETA / 2) < 1e-12 and abs(W[a3] - wmin) < 1e-12 and abs(W[a5_key] - wmin) < 1e-12, (wmin, hit)
assert hit == [2, 2, 3, 3, 3, 5, 5, 5, 5, 5], hit
print(f'C8 PASS at the extremal pose the first self-meeting width is {wmin:.6f} = theta/2, reached by the adjacent '
      f'three-fold and five-fold pair and by eight more axes, orders {hit}: the ten Theorem 3 finds in exact arithmetic, '
      f'here in floating point. At a five-fold entry the meeting points differ by an element of angle pi/5, order 10')

# ---- C9 -----------------------------------------------------------------------------------------------------------
qa = IDX[(K(0), K(-1), K(0), K(0))]                                           # -i
qb = IDX[(K(0), K(Fr(-1, 2)), K(Fr(1, 4), Fr(-1, 4)), K(Fr(-1, 4), Fr(-1, 4)))]  # -i/2 + (1-r5)/4 j - (1+r5)/4 k
qc = IDX[(K(Fr(1, 2)), K(Fr(-1, 2)), K(Fr(-1, 2)), K(Fr(1, 2)))]              # (1 - i - j + k)/2
pairs = {(x, y): closure([u, v]) for (x, u), (y, v) in itertools.combinations([('a', qa), ('b', qb), ('c', qc)], 2)}
assert [ORD[qa], ORD[qb], ORD[qc]] == [4, 4, 6]
assert {k: len(v) for k, v in pairs.items()} == {('a', 'b'): 12, ('a', 'c'): 24, ('b', 'c'): 12}
assert all(all(ORD[h] not in GOLDEN for h in v) for v in pairs.values()) and len(closure([qa, qb, qc])) == 120
print('C9 PASS orders 4, 4, 6; the pairs generate golden-free subgroups of orders 12, 24 and 12; all three generate 2I')

# ---- C10 ----------------------------------------------------------------------------------------------------------
tied = [k for k, w in W.items() if abs(w - wmin) < 1e-12]
assert all(abs(float(G[GEN[k]][0]) - math.cos(math.pi / AX[k])) < 1e-12 for k in tied)
assert len(closure([GEN[k] for k in tied])) == 120 and len(closure([GEN[a3], GEN[a5_key]])) == 120
print(f'C10 PASS at the extremal pose the generators (angle pi/m) of the {len(tied)} axes at the first self-meeting width '
      f'generate 2I; the adjacent three-fold and five-fold pair alone does too')

# ---- mutation arms ------------------------------------------------------------------------------------------------
assert not c2(CHI['2'], CHI['2'], CHI['3'], CHI['3'], GOLDEN), 'M1 did not fire on C2'
assert c3(CHI['2'], CHI['2'], CHI['3'], CHI['3'], GOLDEN), 'M1 did not fire on C3'
assert c3(CHI['2'], CHI['2*'], CHI['3'], CHI['3*'], {10}), 'M2 did not fire on C3'
try:
    c_m3, arms_m3 = arms(CHI['2*'])
    fired = {n: p[-1] for n, p in arms_m3.items()} != {4: '2', 2: '2*', 1: '3*'}
except AssertionError:
    fired = True
assert fired, 'M3 did not fire on C6'
print('mutation arms: M1, M2 and M3 each fire')
print('ALL PASS')
