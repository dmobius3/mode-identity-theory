"""Checks for "Flat Connections and Their Spectra on S^3/Gamma" (flat-connection-spectra.md).

Setting. Gamma is a finite subgroup of SU(2) acting by left translation on the round S^3 of
radius R = 1, tau is a unitary representation of Gamma, V_m is the (m+1)-dimensional irreducible
representation of SU(2), and F_tau(m) = <V_m restricted to Gamma, tau>. The coexact 1-form level
m >= 2 has eigenvalue m^2 and multiplicity mu_tau(m) = (m-1) F(m) + (m+1) F(m-2).

Groups are generated from explicit unit quaternions. Characters come from the class algebra
(numerical Burnside-Dixon), so no diagram and no character table is imported. Multiplicities are
integers, and each is asserted to be within 1e-6 of one. Ranks are computed modulo a prime, which
bounds the rational rank from below. Where a rank equals k, the number of distinct traces bounds it
from above, so it is exact; the one deficient rank (H3, on D9) is computed over the rationals.

  H1  the inputs: orthogonality, sum of squares, integrality, and the multiplicity 2(m^2 - 1) on S^3
  H2  the curl on V_k (x) V_2 has the eigenvalues k+2, 0, -k, with one sign per summand
  H3  Theorem 1 and its finite form: on the representation ring, F on its first k levels, and mu
      and the signed curl spectrum through level e + 3, all have rank k, the number of distinct
      traces (e is the exponent of Gamma, doubled when odd); and k levels are not enough for mu
  H4  Section V: the groups on which trace separates the classes, and those on which it does so up
      to inversion
  H5  Section V's examples, from explicit matrices: order 16 (rank 2), the binary octahedral group
      (rank 3) with the source of its unheard direction in two cyclic subgroups of order 4, and the
      pair of flat SU(9) connections, with the search that finds none below N = 9
  H6  Theorem 2: equal adjoint spectra if and only if equal adjoints, on every pair of irreducible
      representations; the pairs no character relates; the diagram automorphisms; and, over all
      trees with at most nine vertices, that only affine E8 has cospectral vertices no automorphism
      relates
  H7  the binary dihedral family, in integer arithmetic, n = 2 to 200, and Section IV's table
  H8  Theorem 3: the multiplicity of 4/R^2 is the number of McKay neighbours less one; the end
      nodes; the determinants; the two SU(N) exceptions; the exact summand
  H9  Section VIII's two-sided example, where Theorem 1 fails: Z_q with weights (1, 2) on C^2 and its
      characters chi_1 and chi_2, q odd, 3 to 41, functions and coexact levels to 40

Usage: python3 flat_connection_spectra.py [--arms]
Exit code 0 if every check passes (with --arms: if every planted defect turns its named check red).
Needs numpy. Run times are given in the note's Files section."""
import itertools
import sys
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor
import numpy as np

PLANT = ""                                   # name of the planted defect, set by --arms
PHI = (1 + 5 ** .5) / 2
P = 2 ** 31 - 1                              # prime for exact ranks
DIHEDRAL = range(2, 25)                      # full tables; H7 goes to n = 200 without tables
CYCLIC = range(1, 25)
_cache = {}


# ---------- groups and characters ----------
def qmul(p, q):
    a, b, c, d = np.moveaxis(p, -1, 0)
    e, f, g, h = np.moveaxis(q, -1, 0)
    return np.stack([a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g,
                     a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e], -1)


def key(q):
    return tuple(int(round(x * 1e6)) for x in q)


def generate(gens):
    one = np.array([1., 0, 0, 0])
    els, front = {key(one): one}, [one]
    while front:
        new = []
        for x in front:
            for g in gens:
                y = qmul(x, g)
                if key(y) not in els:
                    els[key(y)] = y
                    new.append(y)
        front = new
    return np.array(list(els.values()))


def generators(name, n):
    s = np.array([.5, .5, .5, .5])
    return {"Z": lambda: [np.array([np.cos(2*np.pi/n), np.sin(2*np.pi/n), 0, 0])],
            "D": lambda: [np.array([np.cos(np.pi/n), np.sin(np.pi/n), 0, 0]), np.array([0, 0, 1., 0])],
            "2T": lambda: [s, np.array([0, 1., 0, 0])],
            "2O": lambda: [s, np.array([2**-.5, 2**-.5, 0, 0])],
            "2I": lambda: [s, np.array([PHI/2, 1/(2*PHI), .5, 0])]}[name]()


class Group:
    def __init__(self, name, n=0):
        self.name, self.n = name, n
        E = self.E = generate(generators(name, n))
        N = self.N = len(E)
        idx = {key(e): i for i, e in enumerate(E)}
        prod = qmul(E[:, None, :], E[None, :, :])
        M = self.M = np.array([[idx[key(y)] for y in row] for row in prod])
        inv = np.array([idx[key(e * np.array([1, -1, -1, -1]))] for e in E])
        cls, reps = -np.ones(N, int), []
        for i in range(N):
            if cls[i] < 0:
                cls[M[M[:, i], inv]] = len(reps)
                reps.append(i)
        self.cls, self.reps, r = cls, reps, len(reps)
        self.size = np.bincount(cls)
        A = np.zeros((r, r, r))              # K_i K_j = sum_k A_ijk K_k
        for k, z in enumerate(reps):
            np.add.at(A, (cls, cls[M[inv, z]], k), 1)
        w = np.random.default_rng(1).normal(size=r)
        V = np.linalg.eig(np.tensordot(w, A, axes=(0, 0)))[1]
        one = self.one = cls[idx[key(np.array([1., 0, 0, 0]))]]
        X = []
        for c in range(r):
            v = V[:, c] / V[one, c]
            chi = v / self.size
            X.append(chi * np.sqrt(N / np.sum(self.size * abs(chi) ** 2)))
        X = np.array(X)
        self.X = X[np.lexsort((X.real.round(6).T[::-1]))]
        self.dim = self.X[:, one].real.round().astype(int)
        self.tr = 2 * E[reps, 0]
        self.invcls = cls[inv[reps]]
        self.traces = sorted(set(self.tr.round(6)))
        self.label = name + (str(n) if n else "")

    def ip(self, f, g):
        return (self.size * f) @ np.conj(g) / self.N

    def V(self, top):                        # characters of V_0 .. V_top
        out = [np.ones_like(self.tr), self.tr.copy()]
        while len(out) <= top:
            out.append(self.tr * out[-1] - out[-2])
        return np.array(out[:top + 1])

    def F(self, chars, top):                 # integer multiplicities, rows = characters
        f = (np.atleast_2d(chars) * self.size) @ self.V(top).T / self.N
        assert np.abs(f - f.real.round()).max() < 1e-6, "multiplicity not an integer"
        return f.real.round().astype(int)

    def power(self, k):                      # class of g^k for each class
        out = []
        for i in self.reps:
            j = i
            for _ in range(k - 1):
                j = self.M[j, i]
            out.append(self.cls[j])
        return np.array(out)

    def det(self, chi):                      # determinant character, by Newton's identities
        d = int(round(chi[self.one].real))
        p = [None] + [chi[self.power(k)] for k in range(1, d + 1)]
        e = [np.ones(len(chi), complex)]
        for k in range(1, d + 1):
            e.append(sum((-1) ** (i - 1) * e[k - i] * p[i] for i in range(1, k + 1)) / k)
        return e[d]

    def cutoff(self):                        # e + 3, with e the exponent, doubled when odd
        e, j = 1, np.array(self.reps)
        while not np.all(self.cls[j] == self.one):
            j, e = self.M[j, self.reps], e + 1
        return (2 * e if e % 2 else e) + 3

    def mckay(self):
        return self.F_matrix((self.tr * self.X))

    def F_matrix(self, chars):
        a = (chars * self.size) @ self.X.conj().T / self.N
        assert np.abs(a - a.real.round()).max() < 1e-6
        return a.real.round().astype(int)


def group(name, n=0):
    if (name, n) not in _cache:
        _cache[name, n] = Group(name, n)
    return _cache[name, n]


def groups(kinds="ZDTOI"):
    out = []
    if "Z" in kinds:
        out += [group("Z", n) for n in CYCLIC]
    if "D" in kinds:
        out += [group("D", n) for n in DIHEDRAL]
    return out + [group(g) for k, g in (("T", "2T"), ("O", "2O"), ("I", "2I")) if k in kinds]


def mu(F):
    """Coexact multiplicities at m = 2 .. top, from rows of F(0..top)."""
    F = np.atleast_2d(F)
    m = np.arange(2, F.shape[1])
    a, b = (m + 1, m - 1) if PLANT == "swapped right factors" else (m - 1, m + 1)
    return a * F[:, 2:] + b * F[:, :-2]


def signed(F):
    F = np.atleast_2d(F)
    m = np.arange(2, F.shape[1])
    return np.concatenate([(m + 1) * F[:, :-2], (m - 1) * F[:, 2:]], axis=1)


def rank(A):
    """Rank over Q: rank modulo P is a lower bound, and the callers compare it with an upper one."""
    A = [[int(x) % P for x in row] for row in np.atleast_2d(A)]
    r, cols = 0, len(A[0])
    for c in range(cols):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        iv = pow(A[r][c], P - 2, P)
        A[r] = [x * iv % P for x in A[r]]
        for i in range(r + 1, len(A)):
            if A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % P for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r


def rank_exact(A):
    """Rank over Q, by elimination in rational arithmetic."""
    A = [[Fraction(int(x)) for x in row] for row in A]
    r = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, len(A)):
            if A[i][c]:
                f = A[i][c] / A[r][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        r += 1
    return r


# ---------- the checks ----------
def h1():
    ok, tot = True, 0
    for g in groups():
        gram = (g.X * g.size) @ g.X.conj().T / g.N
        ok &= np.allclose(gram, np.eye(len(g.X)), atol=1e-8) and (g.dim ** 2).sum() == g.N
        g.F(g.X, 30)
        tot += 1
    F = np.arange(1, 42)                     # trivial group, trivial bundle: F(m) = m + 1
    m = np.arange(2, 41)
    s3 = np.array_equal(mu(F)[0], 2 * (m ** 2 - 1))
    return ok and s3, f"{tot} groups, characters orthonormal, sum of squares |Gamma|; S^3 level multiplicity 2(m^2-1), m = 2..40: {s3}"


def h2():
    ok = True
    for k in range(0, 13):
        j = k / 2
        z = np.diag(np.arange(j, -j - 1, -1)).astype(complex)
        up = np.diag([np.sqrt(j*(j+1) - q*(q+1)) for q in np.arange(j - 1, -j - 1, -1)], 1) if k else np.zeros((1, 1))
        T = [(up + up.T) / 2, (up - up.T) / 2j, z]
        S = []
        for a in range(3):
            s = np.zeros((3, 3), complex)
            for b in range(3):
                for c in range(3):
                    s[b, c] = -1j * (a - b) * (b - c) * (c - a) / 2
            S.append(s)
        C = 2 * np.eye(3 * (k + 1)) + 2 * sum(np.kron(t, s) for t, s in zip(T, S))
        ev = np.sort(np.linalg.eigvalsh(C))
        want = sorted([k + 2] * (k + 3) + ([0] * (k + 1) if k else []) + ([-k] * (k - 1) if k > 1 else []))
        if PLANT == "curl sign flipped":
            want = sorted(-x for x in want)
        ok &= len(ev) == len(want) and np.allclose(ev, want, atol=1e-9)
    return ok, "curl on V_k (x) V_2, k = 0..12: k+2 on V_(k+2), 0 on V_k, -k on V_(k-2)"


def h3():
    bad, n = [], 0
    for g in groups():
        k = len(g.traces)
        F = g.F(g.X, max(k, g.cutoff()))
        r = (rank(F[:, :k]), rank(F), rank(mu(F)), rank(signed(F)))
        want = len(g.X) if PLANT == "every class heard" else k
        if set(r) != {want}:
            bad.append((g.label, r, want))
        n += 1
    g = group("D", 9)
    F = g.F(g.X, 18)
    short = (len(g.traces), rank_exact(mu(F[:, :18])), rank_exact(mu(F)))
    return not bad and short == (11, 10, 11), (
        f"{n} groups: rank k, the number of distinct traces, for F on its first k levels and for F, mu and the signed spectrum "
        f"through level e+3; failures {bad[:3]}; on D9 (k, exact rank of mu through level 17, through level 18) {short}")


def h4():
    sep, sep_inv, rows = [], [], []
    for g in groups():
        k = len(g.traces)
        orbits = len({frozenset((c, int(g.invcls[c]))) for c in range(len(g.X))})
        if len(g.X) == k:
            sep.append(g.label)
        if orbits == k:
            sep_inv.append(g.label)
        if g.name in ("2T", "2O", "2I"):
            rows.append((g.label, len(g.X), k, len(g.X) - k))
    want = ["Z1", "Z2", "2I"]
    want_inv = [f"Z{n}" for n in CYCLIC] + [f"D{n}" for n in DIHEDRAL if n % 2] + ["2T", "2I"]
    if PLANT == "octahedral classes separated":
        want.append("2O")
    ok = sorted(sep) == sorted(want) and sorted(sep_inv) == sorted(want_inv)
    form = all(len(g.X) - len(g.traces) == ((g.n - 1) // 2 if g.name == "Z" else 1 if g.n % 2 else 2)
               for g in groups("ZD"))
    ok &= form
    return ok, (f"trace separates the classes on {sep} only; up to inversion on every cyclic group, D_n* with n odd, 2T and 2I only: "
                f"{sorted(sep_inv) == sorted(want_inv)}; (group, classes, traces, unheard rank) {rows}; "
                f"unheard rank floor((n-1)/2) on Z_n, and 1 or 2 on D_n* for n odd or even: {form}")


def explicit(name):
    """Explicit matrices, one per element, for the examples of Section V."""
    if name == "D4":
        g = group("D", 4)
        out = []
        for q in g.E:
            in_a = abs(q[2]) + abs(q[3]) < 1e-9
            z = complex(q[0], q[1]) if in_a else complex(q[2], q[3])      # a^k, or a^k b
            k = int(round(np.angle(z) / (np.pi / 4))) % 8
            t2 = np.diag([1j ** k, (-1j) ** k]) @ (np.eye(2) if in_a else np.array([[0, 1], [1, 0]]))
            epsD = 1 if in_a else -1
            minus = (-1) ** k * epsD
            out.append((t2, np.diag([epsD, minus])))
        return g, out
    g = group("2O")
    diag = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]]) / 3 ** .5
    B = np.linalg.svd(np.ones((1, 4)))[2][1:]                               # basis of the standard representation
    pair = [({0, 1}, {2, 3}), ({0, 2}, {1, 3}), ({0, 3}, {1, 2})]
    B3 = np.linalg.svd(np.ones((1, 3)))[2][1:]
    out = []
    for q in g.E:
        w, v = q[0], q[1:]
        rot = lambda x: (w*w - v @ v) * x + 2 * (v @ x) * v + 2 * w * np.cross(v, x)
        perm = [int(np.argmax(np.abs(diag @ rot(d)))) for d in diag]
        Pm = np.zeros((4, 4))
        Pm[perm, range(4)] = 1
        P3 = np.zeros((3, 3))
        for c, (x, _) in enumerate(pair):
            im = {perm[i] for i in x}
            P3[next(r for r, y in enumerate(pair) if im in y), c] = 1
        sgn = round(np.linalg.det(Pm))
        std, E2 = B @ Pm @ B.T, B3 @ P3 @ B3.T
        if PLANT == "the wrong rank-3 representation":
            std = sgn * std
        out.append((std, np.block([[np.array([[sgn]]), np.zeros((1, 2))], [np.zeros((2, 1)), E2]])))
    return g, out


def h5():
    notes, ok = [], True
    for name, top in (("D4", 200), ("2O", 200)):
        g, mats = explicit(name)
        hom = True
        for s in (0, 1):
            m = np.array([x[s] for x in mats])
            hom &= np.allclose(m[g.M], m[:, None] @ m[None], atol=1e-9)
        ch = np.array([[np.trace(m[s]) for m in mats] for s in (0, 1)])
        cl = ch[:, g.reps]
        F = g.F(cl, top)
        same = np.array_equal(mu(F)[0], mu(F)[1]) and np.array_equal(F[0], F[1])
        norms = [int(round(g.ip(c, c).real)) for c in cl]
        dets = [np.array([round(np.linalg.det(m[s]).real) for m in mats]) for s in (0, 1)]
        orient = [bool((d == 1).all()) for d in dets]
        gap = 2 + int(np.argmax(mu(F)[0] > 0))
        ok &= hom and same and norms == [1, 2]
        notes.append(f"{name}: homomorphisms {hom}, isospectral to level {top} {same}, constituents {norms}, "
                     f"determinant one {orient}, lowest level {gap}")
        if name == "2O":
            E = cl[1] - np.array([round(np.linalg.det(mats[i][0])) for i in g.reps])
            adE = np.allclose(E * E.conj() - 1, cl[1])
            low = g.F(g.X, 12)
            K = [v for v in itertools.product((-1, 0, 1), repeat=len(g.X))
                 if any(v) and v[next(i for i, x in enumerate(v) if x)] > 0 and not np.any(np.array(v) @ low)]
            v = np.array(K[0]) @ g.X if len(K) == 1 else None
            gen = v is not None and (np.allclose(v, cl[0] - cl[1]) or np.allclose(v, cl[1] - cl[0]))
            ok &= adE and gen and orient == [False, True] and gap == 4
            notes.append(f"the sum is ad sigma_2: {adE}; the one unheard direction is sigma_3 - eps - sigma_2: {gen}")
        else:
            ok &= gap == 2
    # flat U(N) connections on S^3/2O with isospectral, distinct adjoints: the smallest N
    g = group("2O")
    zero = np.abs(g.tr) < 1e-9
    first = None
    for N in range(2, 10):
        reps = [v for v in itertools.product(*[range(N // d + 1) for d in g.dim]) if np.dot(v, g.dim) == N]
        sq = np.abs(np.array(reps) @ g.X) ** 2
        by = {}
        for v, s in zip(reps, sq):
            k = tuple(s[~zero].round(4)) + (round(float(s[zero] @ g.size[zero]), 4),)
            by.setdefault(k, []).append((v, s))
        for lst in by.values():
            for (v, s), (w, t) in itertools.combinations(lst, 2):
                if not np.allclose(s, t):
                    first = first or (N, v, w, s, t)
        if first:
            break
    N, v, w, s, t = first
    F = g.F(np.array([s - 1, t - 1]), 60)
    iso = np.array_equal(mu(F)[0], mu(F)[1])
    det1 = all(np.allclose(np.prod([g.det(g.X[i]) ** int(c) for i, c in enumerate(u)], axis=0), 1) for u in (v, w))
    parts = sorted(sorted((int(g.dim[i]), int(c)) for i, c in enumerate(u) if c) for u in (v, w))
    s2 = next(i for i in range(len(g.X)) if g.dim[i] == 2 and np.allclose(g.X[i][zero], g.X[i][zero].real)
              and g.X[i][int(np.argmin(g.tr))].real > 0)                 # -I acts trivially: sigma_2
    chi = g.tr ** 2 - 1                                                  # Sym^2 Q
    pair = np.array([3 * chi, 2 + 2 * g.X[s2] + chi])                    # the pair as the note names it
    pF = g.F(np.abs(pair) ** 2 - 1, 60)
    named = np.array_equal(pF[0], pF[1]) and not np.allclose(abs(pair[0]), abs(pair[1])) and all(np.allclose(g.det(c), 1) for c in pair)
    ends = [next(i for i in range(len(g.X)) if zero[i] and g.size[i] == z) for z in (6, 12)]
    eps = next(x for x, d in zip(g.X, g.dim) if d == 1 and not np.allclose(x, 1))
    v = chi * eps - eps - g.X[s2]                                        # sigma_3 - eps - sigma_2
    four = np.allclose(abs(pair[0]) ** 2 - abs(pair[1]) ** 2, 4 * v)
    ind = []                                                             # induced from <g> of order 4
    for c in ends:
        sub = [g.one, int(np.argmin(g.tr)), c, c]
        ind.append(np.array([sub.count(x) * g.N / g.size[x] / 4 for x in range(len(g.tr))]))
    source = np.allclose(ind[1] - ind[0], -v if PLANT == "the two subgroups exchanged" else v)
    ok &= four and source and N == 9 and iso and det1 and named and parts == [[(1, 2), (2, 2), (3, 1)], [(3, 3)]]
    notes.append(f"flat U(N) on 2O: none for N <= {N-1}; at N = {N} (dim, multiplicity) {parts}, isospectral {iso}, both in SU({N}) {det1}; the pair 3 Sym^2 Q and 2(1) + 2 sigma_2 + Sym^2 Q {named}, "
                 f"their adjoints differing by 4(sigma_3 - eps - sigma_2) {four}; "
                 f"that direction is Ind_B 1 - Ind_A 1 for the two classes of cyclic subgroups of order 4 {source}")
    return ok, "; ".join(notes)


def rooted(t, r):                            # canonical form of the tree t rooted at r
    def form(v, up):
        return "(" + "".join(sorted(form(w, v) for w in t[v] if w != up)) + ")"
    return form(r, -1)


def tree_scan(top):
    """All trees on at most `top` vertices with two vertices that have equal closed-walk counts and
    that no automorphism exchanges, as (tree, pairs). Two vertices are exchanged by an
    automorphism exactly when the rooted canonical forms agree."""
    level, hits = {"()": {0: []}}, []
    for k in range(1, top):
        new = {}
        for t in level.values():
            for v in range(k):
                u = {a: list(b) for a, b in t.items()}
                u[v].append(k)
                u[k] = [v]
                new.setdefault(min(rooted(u, r) for r in u), u)
        level = new
        for t in level.values():
            n = len(t)
            A = np.zeros((n, n), dtype=object)
            for a in t:
                A[a, t[a]] = 1
            B, w = A, []
            for _ in range(2 * n):
                B = B.dot(A)
                w.append([B[i, i] for i in range(n)])
            w, c = list(zip(*w)), [rooted(t, r) for r in t]
            pairs = [(i, j) for i, j in itertools.combinations(range(n), 2) if w[i] == w[j] and c[i] != c[j]]
            if pairs:
                hits.append((t, pairs))
    return hits


def h6():
    pairs, wrong, no_twist, no_auto, twist_not_ad = 0, [], [], [], 0
    for g in groups("DTOI"):
        big = [i for i in range(len(g.X)) if g.dim[i] > 1]
        chars = [g.X[i] for i in range(len(g.X)) if g.dim[i] == 1]
        A = g.mckay()
        tree = {i: [int(j) for j in np.flatnonzero(A[i])] for i in range(len(A))}
        assert A.max() == 1 and A.sum() == 2 * (len(A) - 1), "affine D and E diagrams are trees"
        form = [rooted(tree, i) for i in tree]
        exchanged = lambda i, j: form[i] == form[j]                      # by a diagram automorphism
        ad = np.abs(g.X) ** 2 - 1
        spec = mu(g.F(ad, g.cutoff()))
        for i, j in itertools.combinations(big, 2):
            pairs += 1
            same_ad = np.allclose(ad[i], ad[j])
            same_sp = np.array_equal(spec[i], spec[j])
            if PLANT == "gap in place of spectrum":
                same_sp = np.argmax(spec[i] > 0) == np.argmax(spec[j] > 0)
            tw = any(np.allclose(g.X[i] * c, g.X[j]) for c in chars)
            if same_ad != same_sp:
                wrong.append((g.label, i, j))
            twist_not_ad += tw and not same_ad
            if same_ad and not tw:
                no_twist.append((g.label, int(g.dim[i]), int(g.dim[j])))
            if same_sp != exchanged(i, j):
                no_auto.append((g.label, int(g.dim[i]), int(g.dim[j])))
    hits = tree_scan(9)
    E8 = {i: [] for i in range(9)}
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (5, 8)]:   # marks 1 2 3 4 5 6 4 2, 3
        E8[a].append(b)
        E8[b].append(a)
    t, pr = hits[0]
    ends = (3, 5) if PLANT == "the wrong node of affine E8" else (3, 6)
    only = (len(hits) == 1 and len(pr) == 1
            and sorted(rooted(t, x) for x in pr[0]) == sorted(rooted(E8, x) for x in ends))
    ok = only and not wrong and not twist_not_ad and no_twist == [("2I", 4, 4)] and no_auto == [("2I", 4, 4)]
    return ok, (f"{pairs} pairs of irreducible representations of rank >= 2: equal spectra and equal adjoints disagree on {len(wrong)}; "
                f"equal adjoints with no character relating them {no_twist}; equal spectra with no diagram automorphism {no_auto[:3]}; "
                f"of the trees on at most 9 vertices only affine E8, at its two nodes of mark 4, has such a pair {only}")


def h7():
    """ad tau_l = eps_D + tau_2l. The multiplicity of tau_j in V_m is the number of weights
    w in {m, m-2, .., -m} with w = j mod 2n (for j = n: of its two characters together)."""
    pairs = bad = badbottom = 0
    for n in range(2, 201):
        first = {}
        for l in range(1, n):
            d = 2 * l if PLANT == "distance without the fold" else min(2 * l, 2 * n - 2 * l)
            j = 2 * l
            f = [sum((w - j) % (2 * n) == 0 for w in range(-m, m + 1, 2)) for m in range(0, 5)] if n <= 40 else None
            lo = next(m for m in range(0, 2 * n + 1, 2) if (m - j) % (2 * n) == 0 or (-m - j) % (2 * n) == 0)
            bad += lo != d or lo < 2
            if f is not None and n >= 3:
                badbottom += (1 + f[2] == 2) != (d == 2)      # eps_D gives one, tau_2l the rest
            first.setdefault(lo, []).append(l)
        for ls in first.values():
            bad += not (len(ls) == 1 and 2 * ls[0] == n or len(ls) == 2 and sum(ls) == n)
        pairs += (n - 1) * (n - 2) // 2
    odd = {n: len({min(2 * l, 2 * n - 2 * l) for l in range(1, n, 2)}) for n in range(2, 201)}
    count = all(c == ((n - 1) // 2 if n % 2 else -(-n // 4)) for n, c in odd.items())
    g = group("D", 7)
    at_a = int(np.argmin(abs(g.tr - 2 * np.cos(np.pi / 7))))
    rows = []
    for l in (1, 3, 5):
        i = next(i for i in range(len(g.X)) if g.dim[i] == 2 and abs(g.X[i][at_a] - 2 * np.cos(np.pi * l / 7)) < 1e-9)
        rows.append([int(x) for x in mu(g.F(abs(g.X[i]) ** 2 - 1, 12))[0][::2]])
    table = rows == [[2, 13, 17, 25, 29, 48], [1, 5, 10, 32, 49, 61], [1, 8, 17, 25, 38, 61]]   # by hand, from the weights
    return not bad and not badbottom and count and table, (f"n = 2..200, {pairs} pairs: tau_2l first occurs at min(2l, 2n-2l), and that level fixes l up to n-l; "
            f"multiplicity 2 at level 2 only for l = 1, n-1 (3 <= n <= 40); number of distinct SU(2) adjoints (n-1)/2 for n odd, ceil(n/4) for n even: {count}; "
            f"D7, l = 1, 3, 5, multiplicities at m = 2, 4, .., 12: {rows}")


def h8():
    bad, ends, su, n, exact_bad = [], [], [], 0, 0
    for g in groups("DTOI"):
        A = g.mckay()
        deg = A.sum(1)
        for i in range(len(g.X)):
            if g.dim[i] < 2:
                continue
            n += 1
            ad = np.abs(g.X[i]) ** 2 - 1
            F = g.F(ad, g.cutoff())[0]
            m2 = mu(F)[0]
            want = deg[i] if PLANT == "neighbours not less one" else deg[i] - 1
            if m2[0] != want or F[0] != 0:
                bad.append((g.label, int(g.dim[i])))
            q = 2 + int(np.argmax(m2 > 0))
            k = next(k for k in range(1, len(F)) if F[k])
            exact_bad += not k * (k + 2) > q * q
            det1 = np.allclose(g.det(g.X[i]), 1) or PLANT == "determinant ignored"
            if q > 2:
                ends.append((g.label, int(g.dim[i]), int(deg[i]), q * q, bool(det1)))
                if det1:
                    su.append((g.label, int(g.dim[i]), q * q))
    ok = not bad and not exact_bad and sorted(su) == [("2I", 2, 36), ("2I", 3, 16)] and all(e[2] == 1 for e in ends)
    return ok, (f"{n} irreducible representations of rank >= 2: multiplicity of 4/R^2 equals McKay neighbours less one, failures {bad[:3]}; "
                f"gap above 4 only at (group, rank, neighbours, gap R^2, det one) {sorted(ends)}; irreducible SU(N) exceptions {sorted(su)}; "
                f"exact bottom above the coexact one in every case: {exact_bad == 0}")


def h9():
    """On V_a (x) V_b the generator acts by exp(2 pi i (3x + y)/2q) on the weights x of V_a, y of V_b,
    so that V_1 (x) V_1 carries the characters +-1 and +-2 of the coordinates."""
    left = 1 if PLANT == "the wrong left weight" else 3

    def count(a, b, u, q):
        return sum(((left * x + y) // 2 - u) % q == 0 for x in range(-a, a + 1, 2) for y in range(-b, b + 1, 2))
    levels, found = range(2, 41), {}
    for q in range(3, 42, 2):
        fn = all(count(m, m, 1, q) == count(m, m, 2, q) for m in range(41))
        one, two = ([(count(m, m - 2, u, q), count(m - 2, m, u, q)) for m in levels] for u in (1, 2))
        found[q] = (fn, [sum(x) for x in one] == [sum(x) for x in two], one == two, one == [x[::-1] for x in two],
                    sum(one[0]), sum(two[0]))
    big = [found[q] for q in found if q >= 7]
    ok = (all(v[0] for v in found.values()) and all(not v[1] and v[4:] == (1, 0) for v in big)
          and found[5][1:4] == (True, False, True) and found[3][1:3] == (True, True))
    return ok, (f"q odd, 3 to {max(found)}: function spectra equal {all(v[0] for v in found.values())}; for q >= 7 coexact spectra "
                f"equal {any(v[1] for v in big)}, level 2 multiplicities {sorted({v[4:] for v in big})}; for q = 5 coexact equal "
                f"{found[5][1]}, curl equal {found[5][2]}, curl signs opposite {found[5][3]}")


CHECKS = [("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4), ("H5", h5), ("H6", h6), ("H7", h7), ("H8", h8), ("H9", h9)]
ARMS = [("swapped right factors", "H1"), ("curl sign flipped", "H2"), ("every class heard", "H3"),
        ("octahedral classes separated", "H4"), ("the wrong rank-3 representation", "H5"),
        ("the two subgroups exchanged", "H5"), ("gap in place of spectrum", "H6"),
        ("the wrong node of affine E8", "H6"), ("distance without the fold", "H7"),
        ("neighbours not less one", "H8"), ("determinant ignored", "H8"),
        ("the wrong left weight", "H9")]


def run_arm(plant):
    global PLANT
    PLANT = plant
    red = []
    for name, f in CHECKS:
        try:
            ok = f()[0]
        except Exception:                    # a planted defect may break a step outright
            ok = False
        if not ok:
            red.append(name)
    return red


def main():
    green = True
    for name, f in CHECKS:
        ok, msg = f()
        green &= bool(ok)
        print(f"{name} {'ok' if ok else 'FAIL'}: {msg}", flush=True)
    print("ALL CHECKS PASS" if green else "SOME CHECK FAILED")
    if "--arms" not in sys.argv:
        return 0 if green else 1
    if not green:
        print("arms not run: the unplanted run is not green")
        return 1
    fine = True
    with ProcessPoolExecutor(4) as pool:
        for (plant, target), red in zip(ARMS, pool.map(run_arm, [a for a, _ in ARMS])):
            hit = target in red
            fine &= hit
            print(f"arm '{plant}': {'red' if hit else 'NOT RED'} at {target}; red checks {red}", flush=True)
    print(f"{len(ARMS)} ARMS, ALL RED AS NAMED" if fine else "SOME ARM DID NOT GO RED")
    return 0 if fine else 1


if __name__ == "__main__":
    sys.exit(main())
