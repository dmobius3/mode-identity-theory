#!/usr/bin/env python3
"""Instanton check for The Flat Twist and the Selection of 2I (section VIII).

Claim. The BPST instanton on R^4 in regular gauge,
    A = Im(conj(x) dx) / (|x|^2 + rho^2),        x a quaternion,
is invariant under left multiplication x -> q x by every unit quaternion q, with no gauge
transformation. So it descends to (R^4 - 0)/2I, which is conformal to the cylinder
R x S^3/2I (r = R e^(tau/R)). There it reads A(tau) = f(tau) g^-1 dg with g = x/r and
f = r^2/(r^2 + rho^2), and it has no dtau component. Checked:

  I1  invariance: the pullback of A by left multiplication by each 2I generator equals A
  I2  duality: F = s *F at sample points for exactly one sign s, here s = -1 (anti-self-dual)
      with eps_0123 = +1 on the coordinates of x = x0 + x1 i + x2 j + x3 k; the sign is a
      convention of orientation
  I3  instanton number: the density is radial; its integral gives |c2| = 1 on R^4, so
      |c2| = 1/120 on the quotient (density invariant, action free, measure divided by 120)
  I4  end holonomies on S^3/2I, along the loop from x to g x: the identity as r -> 0; as
      r -> infinity the character of the standard connection Q, so trace phi on the
      order-10 generator, where the Galois conjugate Q' would give 1 - phi
  I5  Helle's equation (G. O. Helle, arXiv:2203.09471, Lemma 4.4): an instanton on
      R x S^3/Gamma between flat connections alpha and beta has relative Chern number
      k/|Gamma|, k the augmentation of the virtual representation H with
      (2 - Q)H = alpha - beta; solutions differ by multiples of the regular representation
      (Lemma 4.5), and the moduli space is empty unless H is actual (Theorem 4.6). From the
      characters of 2I computed here, the minimal actual solutions have k = 1 (theta, Q),
      48 (Q, Q'), 72 (Q', Q), and 49 = 1 + 48 (theta, Q'), the sum of the first two as in
      Corollary 4.14. For the three adjacent pairs, |Gamma'| = 1 + the sum of the squared
      multiplicities of H (Proposition 4.12) is 2, 24, 48, and 2k/|Gamma'| is 1, 4, 3,
      Helle's edge labels 1 and (3|4) (Proposition 4.25). The nonempty moduli spaces
      themselves are Helle's (Theorem 4.1, Proposition 4.16), not checked here.
  I6  Chern-Simons shifts by a real character (section IV, the theta = pi item). Helle's
      equation with alpha = 2 (trivial) and beta = 2 chi gives the shift k/|Gamma| mod 1,
      which is 0 or 1/2; at 1/2 the center symmetry anticommutes with time reversal at
      theta = pi (M. M. Anber, arXiv:2611.21743). Two tests: on S^3/Z_n, n = 2 to 12, the
      solution for chi^m + chi^-m equals m^2/n mod 1 for every m, the known lens-space
      value; and on every row of the table the shifts equal hand values. By hand: n/4 on
      L(n,1), n even; on the prism space of order 4n, 0 for the character with cyclic
      kernel of order 2n and, for n even, (2 - n)/4 for the other two (on the affine D
      diagram, with a the multiplicity of the trivial representation in H, dim H is
      4n(a - 1) and 4na - n(n + 2)); 1/2 on S^3/2O (on the affine E7 diagram dim H is
      48a - 72); no such character on S^3/2T, S^3/2I
  I7  the pullback to RP^3 along the 60-sheeted covering of S^3/2I: charge 60 c2/120 = 1/2,
      equal mod 1 to I6's shift on RP^3, and, along the loop from x to -x, holonomy the
      identity as r -> 0 and -I as r -> infinity

Usage:   python3 -I -B flat_twist_instanton.py   (from this folder, or give its path)
Planted defects (run by the builder; no need to rerun):   ... --arms
"""
import math
import os
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flat_twist_table as cp  # noqa: E402  (the table's group closure and character tables)

PHI = (1 + 5 ** 0.5) / 2
RHO = 1.0


def q2m(a, b, c, d):
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]], dtype=complex)


E = [q2m(1, 0, 0, 0), q2m(0, 1, 0, 0), q2m(0, 0, 1, 0), q2m(0, 0, 0, 1)]
GENS = {"s (order 6)": q2m(.5, .5, .5, .5), "t (order 10)": q2m(PHI / 2, 1 / (2 * PHI), .5, 0)}


def adj(q):
    return q.conj().T


def im(q):
    return (q - adj(q)) / 2


def quat(x):
    return sum(x[m] * E[m] for m in range(4))


def coords(q):
    return np.array([q[0, 0].real, q[0, 0].imag, q[0, 1].real, q[0, 1].imag])


def potential(x, defects, deriv=True):
    """A_mu(x) and, if deriv, d_nu A_mu(x), exactly."""
    X, D = quat(x), x @ x + RHO ** 2
    if "right-form" in defects:      # Im(x conj(dx)): covariant under left multiplication, not invariant
        num = [im(X @ adj(E[m])) for m in range(4)]
        dnum = [[im(E[n] @ adj(E[m])) for m in range(4)] for n in range(4)] if deriv else None
    else:
        num = [im(adj(X) @ E[m]) for m in range(4)]
        dnum = [[im(adj(E[n]) @ E[m]) for m in range(4)] for n in range(4)] if deriv else None
    A = [num[m] / D for m in range(4)]
    if not deriv:
        return A, None
    dA = [[dnum[n][m] / D - 2 * x[n] * num[m] / D ** 2 for m in range(4)] for n in range(4)]
    return A, dA


def curvature(x, defects):
    A, dA = potential(x, defects)
    return [[dA[m][n] - dA[n][m] + A[m] @ A[n] - A[n] @ A[m] for n in range(4)] for m in range(4)]


def levi():
    eps = np.zeros((4, 4, 4, 4))
    for p in __import__("itertools").permutations(range(4)):
        sgn, q = 1, list(p)
        for i in range(4):
            while q[i] != i:
                j = q[i]
                q[i], q[j] = q[j], q[i]
                sgn = -sgn
        eps[p] = sgn
    return eps


EPS = levi()


def dual(F):
    return [[0.5 * sum(EPS[m, n, a, b] * F[a][b] for a in range(4) for b in range(4)) for n in range(4)]
            for m in range(4)]


def density(x):
    F = curvature(x, ())
    return sum(EPS[m, n, a, b] * np.trace(F[m][n] @ F[a][b]).real
               for m in range(4) for n in range(4) for a in range(4) for b in range(4))


def holonomy(x, g, r, defects, steps=400):
    """Parallel transport, d psi/dt = -A(p) p' psi, along the great circle from x to g x at radius r."""
    u = x / np.linalg.norm(x)
    w = coords(g @ quat(u))
    v = w - (w @ u) * u
    if np.linalg.norm(v) < 1e-9:     # g = -1: every half great circle joins x to -x; take one
        v = coords(quat(u) @ E[1])
    v /= np.linalg.norm(v)
    th = math.acos(max(-1.0, min(1.0, w @ u)))

    def rhs(t, psi):
        p = r * (math.cos(t * th) * u + math.sin(t * th) * v)
        dp = r * th * (-math.sin(t * th) * u + math.cos(t * th) * v)
        A, _ = potential(p, defects, deriv=False)
        return -sum(A[m] * dp[m] for m in range(4)) @ psi

    psi, h = np.eye(2, dtype=complex), 1.0 / steps
    for k in range(steps):
        t = k * h
        k1 = rhs(t, psi)
        k2 = rhs(t + h / 2, psi + h / 2 * k1)
        k3 = rhs(t + h / 2, psi + h / 2 * k2)
        k4 = rhs(t + h, psi + h * k3)
        psi = psi + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return psi


def run(defects=(), out=print):
    rng = np.random.default_rng(11)
    fails = []
    pts = [rng.normal(size=4) for _ in range(6)]
    pts = [p / np.linalg.norm(p) * r for p, r in zip(pts, [0.1, 0.5, 1.0, 2.0, 5.0, 20.0])]

    # I1 invariance
    dev = 0.0
    for g in GENS.values():
        J = np.column_stack([coords(g @ E[m]) for m in range(4)])
        for x in pts:
            A, _ = potential(x, defects)
            Ag, _ = potential(coords(g @ quat(x)), defects)
            pull = [sum(Ag[n] * J[n, m] for n in range(4)) for m in range(4)]
            dev = max(dev, max(np.abs(pull[m] - A[m]).max() for m in range(4)))
    ok = dev < 1e-12
    fails += [] if ok else ["I1"]
    out(f"I1 pullback by left multiplication equals A, for both 2I generators: {'ok' if ok else 'FAIL'}  (max deviation {dev:.1e})")

    # I2 duality
    errs = {}
    for s in (+1, -1):
        e = 0.0
        for x in pts:
            F = curvature(x, ())
            Fd = dual(F)
            scale = max(np.abs(F[m][n]).max() for m in range(4) for n in range(4))
            e = max(e, max(np.abs(F[m][n] - s * Fd[m][n]).max() for m in range(4) for n in range(4)) / scale)
        errs[s] = e
    want = +1 if "duality" in defects else -1     # anti-self-dual in this orientation (see I2 below)
    ok = errs[want] < 1e-12 and errs[-want] > 0.5
    fails += [] if ok else ["I2"]
    out(f"I2 F = (+1)*F to {errs[+1]:.1e}; F = (-1)*F to {errs[-1]:.1e}; required sign {want:+d}: {'ok' if ok else 'FAIL'}")

    # I3 instanton number
    spread = 0.0
    for r in (0.3, 1.0, 3.0):
        vals = [density(d / np.linalg.norm(d) * r) for d in rng.normal(size=(5, 4))]
        spread = max(spread, (max(vals) - min(vals)) / abs(np.mean(vals)))
    u = rng.normal(size=4)
    u /= np.linalg.norm(u)
    nodes, weights = np.polynomial.legendre.leggauss(60)
    th = (nodes + 1) * math.pi / 4                       # theta in (0, pi/2), r = rho tan(theta)
    integral = sum(w * (math.pi / 4) * 2 * math.pi ** 2 * (RHO * math.tan(t)) ** 3 * density(u * RHO * math.tan(t))
                   * RHO / math.cos(t) ** 2 for t, w in zip(th, weights))
    c2 = integral / (32 * math.pi ** 2)
    ok = spread < 1e-12 and abs(abs(c2) - 1) < 1e-10
    fails += [] if ok else ["I3"]
    out(f"I3 density radial (spread {spread:.1e}); c2 on R^4 = {c2:+.12f}; on the quotient c2/120 = {c2 / 120:+.6f}: {'ok' if ok else 'FAIL'}")

    # I4 end holonomies
    x0 = pts[2] / np.linalg.norm(pts[2])
    rows, ok = [], True
    for name, g in GENS.items():
        tr_q = np.trace(g).real
        tr_target = (1 - PHI) if ("galois" in defects and name.startswith("t")) else tr_q
        small = np.trace(holonomy(x0, g, 1e-4, defects)).real
        large = np.trace(holonomy(x0, g, 1e4, defects)).real
        good = abs(small - 2) < 1e-6 and abs(large - tr_target) < 1e-6
        ok &= good
        rows.append(f"{name}: tr hol(r->0) = {small:.8f}, tr hol(r->inf) = {large:.8f}, target {tr_target:.8f}")
    fails += [] if ok else ["I4"]
    out(f"I4 end holonomies: {'ok' if ok else 'FAIL'}")
    for line in rows:
        out("   " + line)

    # I5 Helle's equation (2 - Q)H = alpha - beta in R(2I)
    sol = helle(defects)
    want = {("theta", "Q"): (1, 2, 1), ("Q", "Q'"): (48, 24, 4), ("Q'", "Q"): (72, 48, 3)}
    ok = all(sol[p][:3] == w for p, w in want.items())
    k49, H49 = sol[("theta", "Q'")][0], sol[("theta", "Q'")][3]
    ok &= k49 == 49 and (H49 == sol[("theta", "Q")][3] + sol[("Q", "Q'")][3]).all()
    fails += [] if ok else ["I5"]
    out(f"I5 Helle's equation (2-Q)H = alpha - beta on R(2I), minimal actual H: {'ok' if ok else 'FAIL'}")
    for (a, b), (k, gp, lab, _) in sol.items():
        extra = "  (not adjacent: sum of the two edges)" if gp is None else f", |Gamma'| = {gp}, 2k/|Gamma'| = {lab}"
        out(f"   ({a}, {b}): k = {k}, k/120 = {k / 120:.6f}{extra}")
    # I6 Chern-Simons shifts by real characters
    lens_bad, n_lens = [], 0
    for n in range(2, 13):
        gens = [g for gid, _, g, _ in cp.groups() if gid == f"Z{n}"][0]
        for m in range(n):
            k = relative_charge(gens, lambda T, G: 2 * cos_char(T, G, n, m))
            n_lens += 1
            want = Fraction(m if "lens" in defects else m * m, n) % 1
            if k != want:
                lens_bad.append((n, m))
    want_shift = {"2T": [], "2O": [Fraction(1, 2)], "2I": []}
    for n in range(2, 13):
        want_shift[f"Z{n}"] = [Fraction(n, 4) % 1] if n % 2 == 0 else []
    for n in range(2, 11):
        s = Fraction(2 - n, 4) % 1
        want_shift[f"Dic{n}"] = sorted([Fraction(0), s, s]) if n % 2 == 0 else [Fraction(0)]
    if "center" in defects:
        want_shift["2O"] = [Fraction(0)]
    got, names = {}, {}
    for gid, name, gens, order in cp.groups():
        if gid == "Z1":
            continue
        got[gid] = center_shifts(gens)
        names[gid] = name if name != "prism" else f"prism {order}"
    half = [names[g] for g in got if Fraction(1, 2) in got[g]]
    ok = not lens_bad and got == want_shift
    fails += [] if ok else ["I6"]
    out(f"I6 shifts by real characters: {'ok' if ok else 'FAIL'}  ({n_lens} lens values m^2/n, {len(lens_bad)} off; "
        f"{len(got)} rows, {sum(got[g] != want_shift[g] for g in got)} off)")
    out(f"   shift 1/2 on: {', '.join(half)}")

    # I7 pullback to RP^3
    sheets = 120 if "cover" in defects else 60
    charge = sheets * c2 / 120
    small, large = (holonomy(x0, -np.eye(2, dtype=complex), r, defects) for r in (1e-4, 1e4))
    eye = np.eye(2)
    ok = (abs(abs(charge) - 0.5) < 1e-10 and got["Z2"] == [Fraction(1, 2)]
          and np.abs(small - eye).max() < 1e-6 and np.abs(large + eye).max() < 1e-6)
    fails += [] if ok else ["I7"]
    out(f"I7 pullback to RP^3: charge {charge:+.12f}; tr hol(r->0) = {np.trace(small).real:.8f}, "
        f"tr hol(r->inf) = {np.trace(large).real:.8f}, target -2: {'ok' if ok else 'FAIL'}")
    out("")
    out("7 of 7 checks ok" if not fails else f"FAILED: {', '.join(fails)}")
    return fails


def helle(defects=()):
    """Minimal actual H with (2 - Q)H = alpha - beta in R(2I), from characters computed here."""
    gens = [g for gid, _, g, _ in cp.groups() if gid == "2I"][0]
    G = cp.close(gens)
    T = cp.characters(G)
    sizes, chars, degs, r = T["sizes"], T["chars"], T["degs"], len(T["chars"])
    chi_q = np.array([np.trace(G[i]) for i in T["reps"]])
    adj_f = np.array([[np.sum(sizes * chi_q * chars[i] * np.conj(chars[j])).real / T["n"]
                       for j in range(r)] for i in range(r)])
    mckay = np.rint(adj_f).astype(int)
    assert np.abs(adj_f - mckay).max() < 1e-6, "McKay graph not integral"
    d = np.array(degs)
    triv = degs.index(1)                       # 2I is perfect: one 1-dimensional representation
    i_q = [i for i in range(r) if degs[i] == 2 and np.abs(chars[i] - chi_q).max() < 1e-6][0]
    i_qp = [i for i in range(r) if degs[i] == 2 and i != i_q][0]
    vac = {"theta": 2 * np.eye(r, dtype=int)[triv], "Q": np.eye(r, dtype=int)[i_q],
           "Q'": np.eye(r, dtype=int)[i_qp]}
    cart = 2 * np.eye(r, dtype=int) - mckay   # multiplication by 2 - Q; kernel spanned by d
    keep = [i for i in range(r) if i != triv]

    def minimal(a, b):
        rhs = vac[a] - vac[b]
        x = np.linalg.solve(cart[np.ix_(keep, keep)].astype(float), rhs[keep].astype(float))
        h0 = np.zeros(r, dtype=int)
        h0[keep] = np.rint(x).astype(int)
        assert (cart @ h0 == rhs).all(), "no integral solution"
        shifts = [h0 + m * d for m in range(-8, 9)]
        return min((h for h in shifts if (h >= 0).all() and h @ d > 0), key=lambda h: h @ d)

    out = {}
    for a, b in [("theta", "Q"), ("Q", "Q'"), ("Q'", "Q")]:
        h = minimal(b, a) if ("direction" in defects and (a, b) == ("Q", "Q'")) else minimal(a, b)
        gp = 1 + int(h @ h)                    # Proposition 4.12: H's multiplicities are dims of Gamma'
        out[(a, b)] = (int(h @ d), gp, 2 * int(h @ d) // gp if (2 * int(h @ d)) % gp == 0 else None, h)
    h = minimal("theta", "Q'")
    out[("theta", "Q'")] = (int(h @ d), None, None, h)
    return out


def cos_char(T, G, n, m):
    """Re chi^m on Z_n's classes, with chi the generator's eigenvalue character."""
    ang = np.array([np.angle(G[i][0, 0]) for i in T["reps"]])
    return np.cos(m * ang)


def relative_charge(gens, beta):
    """k/|Gamma| mod 1 with (2 - Q)H = 2 - beta in R(Gamma); beta gives a character on T's classes."""
    G = cp.close(gens)
    T = cp.characters(G)
    sizes, chars, r, n = T["sizes"], T["chars"], len(T["chars"]), T["n"]
    chi_q = np.array([np.trace(G[i]) for i in T["reps"]])

    def mult(f):
        m = np.array([np.sum(sizes * f * np.conj(c)) / n for c in chars])
        assert np.abs(m - np.rint(m.real)).max() < 1e-6, "not a virtual character"
        return np.rint(m.real).astype(int)

    cart = 2 * np.eye(r, dtype=int) - np.array([mult(chi_q * c) for c in chars])
    d = np.array(T["degs"])
    triv = [i for i in range(r) if np.abs(chars[i] - 1).max() < 1e-6][0]
    rhs = mult(2 * np.ones(r) - beta(T, G))
    keep = [i for i in range(r) if i != triv]   # the kernel is spanned by d, and d[triv] = 1
    h = np.zeros(r, dtype=int)
    h[keep] = np.rint(np.linalg.solve(cart[np.ix_(keep, keep)].T.astype(float), rhs[keep].astype(float))).astype(int)
    assert (cart.T @ h == rhs).all(), "no integral solution"
    return Fraction(int(h @ d), n) % 1


def center_shifts(gens):
    """The shifts k/|Gamma| mod 1 from the trivial connection to chi + chi, over the nontrivial real chi."""
    T = cp.characters(cp.close(gens))
    real = [c.real for c, d in zip(T["chars"], T["degs"])
            if d == 1 and np.abs(c.imag).max() < 1e-6 and np.abs(c - 1).max() > 1e-6]
    return sorted(relative_charge(gens, lambda T, G, c=c: 2 * c) for c in real)


ARMS = [  # (planted defect, the check that must go red, the reason)
    ("right-form", "I1", "A = Im(x conj(dx))/(|x|^2+rho^2), which left multiplication conjugates"),
    ("duality", "I2", "self-duality required, the opposite of the sign that holds in this orientation"),
    ("galois", "I4", "the r -> infinity trace on t compared with the Galois conjugate's 1 - phi"),
    ("direction", "I5", "the (Q, Q') minimum solved with alpha and beta exchanged, which gives 72"),
    ("lens", "I6", "the lens values taken as m/n in place of m^2/n"),
    ("center", "I6", "the shift on S^3/2O taken as 0"),
    ("cover", "I7", "the pullback taken along 120 sheets, the covering by S^3"),
]

if __name__ == "__main__":
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
    if "--arms" in sys.argv:
        bad = 0
        for d, target, why in ARMS:
            fails = run((d,), out=lambda *a, **k: None)
            hit = target in fails
            bad += not hit
            print(f"arm {d:11s} {'RED as planned' if hit else 'GREEN: DEFECT NOT CAUGHT'}  ({target}; {why})"
                  + ("" if hit else "  fails seen: " + ", ".join(fails)))
        print(f"{len(ARMS) - bad} of {len(ARMS)} arms red for their named reason")
        sys.exit(1 if bad else 0)
    sys.exit(1 if run() else 0)
