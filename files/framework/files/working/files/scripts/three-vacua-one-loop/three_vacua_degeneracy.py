"""The degeneracy of three-vacua-one-loop.md, section V: E_Q' = E_Q + omega_(Q,1), its partner mode, its origin and
a family scan (checks Y7 to Y12; three_vacua_energy.py holds Y1 to Y6).

Setting as three-vacua-one-loop.md: Gamma in SU(2) acts on the round S^3 of radius R by left translation; a flat SU(2)
connection rho has one-loop energy E_rho R = (1/2) sum_m m N_rho(m) (zeta-regularized), with
N_rho(m) = (m - 1)<V_m, ad rho> + (m + 1)<V_{m-2}, ad rho> (Coexact Gap, Prop. 3.1).

Two routes for every energy, required to agree:
  exact:  N_rho is a quadratic quasi-polynomial in m of period P = lcm of element orders; fit it on each residue class
          and sum by Hurwitz zeta (Bernoulli polynomials), in rational arithmetic;
  image:  E_rho R = (1/(2|Gamma|)) [3 * 11/60 + sum_{g != 1} chi_ad(g) f(t_g)],  f(t) = (1 - t)/(1 - t/2)^2.

Checks:
  Y7  2I: the three energies reproduce three-vacua-one-loop.md (-349/225, -221/150, 79/150), both routes;
  Y8  the classical path A_lam = lam * theta_L (theta_L = g^-1 dg, left-invariant): F = (lam^2 - lam) theta_L ^ theta_L,
      E(lam) = (24 Vol/(g^2 R^4)) lam^2 (1 - lam)^2, mode frequency at lam = 1 (and 0) equal to 2/R, critical value at
      lam = 1/2 equal to 3 pi^2/(|Gamma| g^2 R), and there omega^2 = -2/R^2 (for |Gamma| = 1: Smilga, Nucl. Phys. B 459
      (1996) 263, eqs. (3.18) and (3.20), mu = sqrt(2)/R);
  Y9  for every Gamma, Q's level m = 2 holds <V_2, V_2>_Gamma modes with right factor V_0 (isometry singlets), exactly
      one iff V_2|Gamma is irreducible (2T, 2O, 2I here), plus 3<V_0, ad Q> modes where Q is reducible (cyclic Gamma);
  Y10  family scan: for the Galois conjugates Q^s of the standard connection Q with ad Q^s != ad Q, on S^3/Z_n
      (n <= 60) and S^3/D*_4n (n <= 30), record (E_Q^s - E_Q) R: 621 pairs, integer in 115, in 2Z in 103, and
      equal to 2 in one, D*_20 with k = 3;
  Y11  every energy here: the two routes agree to 1e-9;
  Y12  for the pair (Q, Q^s) whose characters differ only on elements of orders 5 and 10, the order-5 terms cancel and
      each order-10 pair averages 20, so (E_Q^s - E_Q) R = 10 n_10/|Gamma|: checked on 2I, D*_20, Z_10 and Z_5.
Run: python3 -I -B three_vacua_degeneracy.py [--arms]
"""
import sys
from fractions import Fraction as F
from math import comb, cos, gcd, pi, sqrt

import sympy as sp

PHI = (1 + sqrt(5)) / 2
BERN = [F(1), F(-1, 2), F(1, 6), F(0), F(-1, 30), F(0), F(1, 42)]


def bpoly(n, x):
    return sum(comb(n, k) * BERN[k] * x ** (n - k) for k in range(n + 1))


def lcm(a, b):
    return a * b // gcd(a, b)


# ---- groups: list of (t_g, order_g) per element, connections: name -> list of chi_rho(g) ------------------------
def cyclic(n):
    els = [(2 * cos(2 * pi * j / n), n // gcd(j, n)) for j in range(n)]
    conns = {k: [2 * cos(2 * pi * k * j / n) for j in range(n)] for k in range(n // 2 + 1)}
    return els, conns, n


def dicyclic(n):  # binary dihedral of order 4n: a^j (order 2n/gcd), b a^j (order 4, trace 0)
    els = [(2 * cos(pi * j / n), 2 * n // gcd(j, 2 * n)) for j in range(2 * n)] + [(0.0, 4)] * (2 * n)
    conns = {k: [2 * cos(pi * k * j / n) for j in range(2 * n)] + [0.0] * (2 * n) for k in range(1, n, 2)}
    return els, conns, lcm(2 * n, 4)


def binary_icosahedral():
    # classes: (size, t, order); Q's character is t, Q' its Galois conjugate (sqrt5 -> -sqrt5)
    cl = [(1, 2.0, 1), (1, -2.0, 2), (30, 0.0, 4), (20, 1.0, 6), (20, -1.0, 3),
          (12, PHI, 10), (12, -1 / PHI, 10), (12, 1 / PHI, 5), (12, -PHI, 5)]
    gal = {PHI: -1 / PHI, -1 / PHI: PHI, 1 / PHI: -PHI, -PHI: 1 / PHI}
    els, q, qp = [], [], []
    for size, t, o in cl:
        tp = next((v for k, v in gal.items() if abs(k - t) < 1e-12), t)
        els += [(t, o)] * size; q += [t] * size; qp += [tp] * size
    return els, {"triv": [2.0] * 120, "Q": q, "Q'": qp}, 60


def binary_tetrahedral():  # classes (size, t, order); only Q among irreducible SU(2) connections
    cl = [(1, 2.0, 1), (1, -2.0, 2), (6, 0.0, 4), (4, 1.0, 6), (4, 1.0, 6), (4, -1.0, 3), (4, -1.0, 3)]
    els = [(t, o) for s, t, o in cl for _ in range(s)]
    return els, {"Q": [t for t, _ in els]}, 12


def binary_octahedral():
    r2 = sqrt(2)
    cl = [(1, 2.0, 1), (1, -2.0, 2), (6, 0.0, 4), (12, 0.0, 4), (8, 1.0, 6), (8, -1.0, 3), (6, r2, 8), (6, -r2, 8)]
    els = [(t, o) for s, t, o in cl for _ in range(s)]
    return els, {"Q": [t for t, _ in els]}, 24


# ---- spectra and energies -------------------------------------------------------------------------------------------
def cheb(x, mmax):
    u = [1.0, 2 * x]
    while len(u) <= mmax:
        u.append(2 * x * u[-1] - u[-2])
    return u


def mults(els, chi, mmax, defect=None):
    """<V_m, ad rho>, m = 0..mmax, as exact integers."""
    n = len(els)
    ad = [c * c - 1 for c in chi]
    if defect == "fundamental":
        ad = list(chi)
    us = [cheb(t / 2, mmax) for t, _ in els]
    out = []
    for m in range(mmax + 1):
        x = sum(us[i][m] * ad[i] for i in range(n)) / n
        k = round(x)
        assert abs(x - k) < 1e-6, (m, x)
        out.append(k)
    return out


def spectrum(els, chi, mmax, defect=None):
    mu = mults(els, chi, mmax, defect)
    right = 0 if defect == "no-right" else 1
    return [0] + [(m - 1) * mu[m] + right * (m + 1) * (mu[m - 2] if m >= 2 else 0) for m in range(1, mmax + 1)]


def energy_exact(els, chi, P, defect=None):
    N = spectrum(els, chi, 4 * P, defect)
    tot = F(0)
    for r in range(1, P + 1):
        ms = [r, r + P, r + 2 * P]
        ys = [F(N[m]) for m in ms]
        # quadratic through the three points: N(m) = a m^2 + b m + c
        (m0, m1, m2), (y0, y1, y2) = ms, ys
        a = ((y2 - y1) / (m2 - m1) - (y1 - y0) / (m1 - m0)) / (m2 - m0)
        b = (y1 - y0) / (m1 - m0) - a * (m0 + m1)
        c = y0 - a * m0 * m0 - b * m0
        m3 = r + 3 * P
        assert a * m3 * m3 + b * m3 + c == N[m3], (r, "N is not one quadratic on this residue class")
        z = lambda k: -F(P) ** k * bpoly(k + 1, F(r, P)) / (k + 1)
        tot += a * z(3) + b * z(2) + c * z(1)
    return tot / 2


def energy_image(els, chi, defect=None):
    s = 3 * 11 / 60
    for (t, o), c in zip(els, chi):
        if o == 1:
            continue
        ad = c * c - 1
        s += ad * (1 - t) / (1 - t / 2) ** 2
    return s / (2 * len(els))


def check_quasi(els, chi, P):
    """N_rho fits one quadratic per residue class on four points (guards the period)."""
    N = spectrum(els, chi, 4 * P + 2)
    for r in range(1, P + 1):
        pts = [r + i * P for i in range(4)]
        d3 = N[pts[3]] - 3 * N[pts[2]] + 3 * N[pts[1]] - N[pts[0]]
        if d3 != 0:
            return False
    return True


# ---- Y8: the classical path, from the structure constants -----------------------------------------------------------
def classical_path(defect=None):
    lam, R, g, c, n = sp.symbols("lambda R g c n", positive=True)
    eps = sp.LeviCivita
    # orthonormal left-invariant coframe on S^3 of radius R: de^a = (1/R) eps_abc e^b ^ e^c; theta_L = c e^a T_a,
    # [T_a, T_b] = eps_abc T_c. F^a_{bc} (b < c) = lam c (de^a)_{bc} + lam^2 c^2 eps_{bca}... as components:
    def de(a, b, cc):
        return (sp.Rational(4) if defect == "path" else sp.Rational(2)) / R * eps(a, b, cc)  # on e^b ^ e^c (b < c)

    pairs = [(0, 1), (0, 2), (1, 2)]
    cv = sp.Rational(2) / R  # |c|; the sign is fixed by orientation, and only c^2 enters below
    Fsq = sum((lam * cv * de(a, b, cc) - lam ** 2 * cv ** 2 * eps(b, cc, a)) ** 2 for a in range(3) for b, cc in pairs)
    flat = [sp.simplify(Fsq.subs(lam, v)) for v in (0, 1)]
    vol = 2 * sp.pi ** 2 * R ** 3 / n
    E = sp.simplify(Fsq * vol / (2 * g ** 2))
    M = sp.simplify(3 * cv ** 2 * vol / g ** 2)  # kinetic: (1/2g^2) int |lam' theta|^2 = (M/2) lam'^2
    w2 = [sp.simplify(sp.diff(E, lam, 2).subs(lam, v) / M) for v in (0, 1, sp.Rational(1, 2))]
    Ecrit = sp.simplify(E.subs(lam, sp.Rational(1, 2)))
    shape = sp.factor(sp.simplify(E / (lam ** 2 * (1 - lam) ** 2)))
    return {"flat at 0 and 1": flat, "E/(lam^2 (1-lam)^2)": shape, "omega^2 at 0, 1": w2[:2], "omega^2 at 1/2": w2[2],
            "E(1/2)": Ecrit}


# ---- run --------------------------------------------------------------------------------------------------------------
def run(defect=None, out=print):
    flag = {}
    els, conns, P = binary_icosahedral()
    ex = {k: energy_exact(els, v, P, defect) for k, v in conns.items()}
    im = {k: energy_image(els, v, defect) for k, v in conns.items()}
    want = {"triv": F(-349, 225), "Q": F(-221, 150), "Q'": F(79, 150)}
    flag["Y7"] = ex == want and all(abs(im[k] - float(want[k])) < 1e-9 for k in want)
    out(f"Y7 2I energies (exact): " + ", ".join(f"E_{k} R = {ex[k]}" for k in ex))
    out(f"   E_Q' - E_Q = {ex[chr(81) + chr(39)] - ex['Q']} / R; lowest Q level m = 2, N = "
        f"{spectrum(els, conns['Q'], 4)[2]}")

    cp = classical_path(defect)
    R, g, n = sp.symbols("R g n", positive=True)
    w_ok = all(sp.simplify(w - 4 / R ** 2) == 0 for w in cp["omega^2 at 0, 1"])
    e_ok = sp.simplify(cp["E(1/2)"] - 3 * sp.pi ** 2 / (n * g ** 2 * R)) == 0
    mu_ok = sp.simplify(cp["omega^2 at 1/2"] + 2 / R ** 2) == 0
    flag["Y8"] = all(v == 0 for v in cp["flat at 0 and 1"]) and w_ok and e_ok and mu_ok
    out(f"Y8 path lam*theta_L: flat at lam = 0, 1: {cp['flat at 0 and 1']}; E = ({cp['E/(lam^2 (1-lam)^2)']}) "
        f"lam^2 (1-lam)^2; omega^2 at lam = 0, 1: {cp['omega^2 at 0, 1']}; at 1/2: {cp['omega^2 at 1/2']}; "
        f"E(1/2) = {cp['E(1/2)']}")

    rows, ok3 = [], True
    for name, (e, cs, PP) in [("2T", binary_tetrahedral()), ("2O", binary_octahedral()), ("2I", binary_icosahedral()),
                              ("Z_5", cyclic(5)), ("Z_10", cyclic(10)), ("D*_12", dicyclic(3)), ("D*_20", dicyclic(5))]:
        q = cs["Q"] if "Q" in cs else cs[1]
        mu = mults(e, q, 2, defect)
        v2v2 = mults(e, [t for t, _ in e], 2)[2]  # <V_2, ad Q> with ad Q = V_2|Gamma: equals <V_2, V_2>
        n2 = spectrum(e, q, 2, defect)[2]
        irr = v2v2 == 1
        ok3 &= n2 == mu[2] + 3 * mu[0] and mu[2] == v2v2 and (irr == (name in ("2T", "2O", "2I")))
        rows.append(f"{name}: singlets {mu[2]} + U(1) modes {3 * mu[0]} = N_Q(2) {n2}")
    flag["Y9"] = ok3
    out("Y9 " + "; ".join(rows))

    scan, ok5, even, two = [], True, 0, []
    fams = [(f"Z_{n}", cyclic(n), [k for k in range(2, n // 2 + 1) if gcd(k, n) == 1]) for n in range(3, 61)]
    fams += [(f"D*_{4 * n}", dicyclic(n), [k for k in range(3, n, 2) if gcd(k, 2 * n) == 1]) for n in range(2, 31)]
    for name, (e, cs, PP), ks in fams:
        q = cs[1]
        Eq = energy_exact(e, q, PP)
        ok5 &= abs(energy_image(e, q) - float(Eq)) < 1e-9 and check_quasi(e, q, PP)
        for k in ks:
            adq = [c * c for c in q]; adk = [c * c for c in cs[k]]
            if all(abs(x - y) < 1e-9 for x, y in zip(adq, adk)):
                continue
            Ek = energy_exact(e, cs[k], PP)
            ok5 &= abs(energy_image(e, cs[k]) - float(Ek)) < 1e-9
            d = Ek - Eq
            scan.append((name, k, d))
            if d.denominator == 1 and d.numerator % 2 == 0:
                even += 1
            if d == 2:
                two.append((name, k))
    for k, v in conns.items():
        ok5 &= abs(energy_image(els, v) - float(ex[k])) < 1e-9 and check_quasi(els, v, P)
    ints = [(nm, k, d) for nm, k, d in scan if d.denominator == 1]
    flag["Y10"] = (len(scan), len(ints), even, two) == (621, 115, 103, [("D*_20", 3)])
    law = {}
    for name, (e, cs, PP), k in [("2I", binary_icosahedral(), "Q'"), ("D*_20", dicyclic(5), 3), ("Z_10", cyclic(10), 3),
                                  ("Z_5", cyclic(5), 2)]:
        q = cs["Q"] if "Q" in cs else cs[1]
        n10 = sum(1 for _, o in e if o == 10)
        law[name] = (energy_exact(e, cs[k], PP, defect) - energy_exact(e, q, PP, defect), F(10 * n10, len(e)))
    flag["Y12"] = all(d == w for d, w in law.values())
    flag["Y11"] = ok5
    out(f"Y10 family scan: {len(scan)} Galois pairs with distinct adjoints; (E_Q^s - E_Q) R in 2Z for {even}, "
        f"integer for {len(ints)}, equal to 2 for {len(two)}")
    out("   integer cases: " + (", ".join(f"{nm} k={k}: {d}" for nm, k, d in ints) or "none"))
    out("   first values: " + ", ".join(f"{nm} k={k}: {d}" for nm, k, d in scan[:12]))
    out(f"Y11 the two routes agree on every energy, and every N fits one quadratic per residue class: {ok5}")
    out("Y12 the Galois gap against 10 n_10/|Gamma|: " + "; ".join(f"{k}: {d} vs {w}" for k, (d, w) in law.items()))
    for k in ["Y7", "Y8", "Y9", "Y10", "Y11", "Y12"]:
        out(f"{k}: {'ok' if flag[k] else 'FAIL'}")
    out(f"{sum(flag.values())} of {len(flag)} checks ok")
    return flag


ARMS = [("fundamental", "Y7", "the adjoint replaced by the fundamental"),
        ("no-right", "Y12", "the (m + 1) right-factor term dropped, on the order-10 law"),
        ("no-right", "Y7", "the (m + 1) right-factor term dropped"),
        ("path", "Y8", "the coframe structure constants doubled, so lam = 1 is not flat")]


def arms():
    base = run(out=lambda s: None)
    print(f"unplanted run: {sum(base.values())} of {len(base)} checks ok")
    if not all(base.values()):
        print("the unplanted run is not green, so no arm is counted")
        return False
    red = 0
    for d, target, why in ARMS:
        try:
            f = run(defect=d, out=lambda s: None)
            fired = not f[target]
        except AssertionError:
            fired = False
        red += fired
        print(f"arm {d}: {target} {'red' if fired else 'NOT RED'} ({why})")
    print(f"{red} of {len(ARMS)} arms red for their named reason")
    return red == len(ARMS)


if __name__ == "__main__":
    if "--arms" in sys.argv:
        sys.exit(0 if arms() else 1)
    sys.exit(0 if all(run().values()) else 1)
