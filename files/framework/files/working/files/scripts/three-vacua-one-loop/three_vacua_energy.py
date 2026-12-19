#!/usr/bin/env python3
"""The one-loop vacuum energies for The Three Vacua at One Loop (three-vacua-one-loop.md).

Setting (section II). Space M = S^3/Gamma of radius R (units hbar = c = 1), Gamma = 2I acting on
S^3 = SU(2) by left translation, gauge group SU(2). The flat connections are the homomorphisms
rho: 2I -> SU(2) up to conjugacy: triv (the trivial connection), Q (the inclusion) and Q' (its Galois conjugate).
Around a flat connection the physical one-loop modes are the coexact 1-forms valued in the adjoint
bundle ad(rho) = S^3 x_Gamma su(2), with frequencies m/R, where m^2/R^2 (m >= 2) are the twisted
Laplacian's coexact eigenvalues.

Spectrum (section III). On S^3 the coexact 1-forms of eigenvalue m^2/R^2 are
V_m (x) V_(m-2) + V_(m-2) (x) V_m under SU(2)_L x SU(2)_R, with V_j of dimension j + 1, and left
translation acts on the left factor. So the multiplicity in ad(rho) is (Coexact Gap, Proposition 3.1)

    N_rho(m) = (m - 1) <V_m, ad rho> + (m + 1) <V_(m-2), ad rho>,   <A, B> = (1/|Gamma|) sum_g chi_A(g) chi_B(g),

with chi_j(g) = U_j(t/2), U the Chebyshev polynomials of the second kind and t the trace of g.

Energy (section IV). E_rho = (1/2R) sum_(m >= 2) N_rho(m) m, zeta-regularized. Exchanging the sums
gives the image form

    E_rho R = (1/(2|Gamma|)) [ chi_ad(1) * 11/60 + sum_(g != 1) chi_ad(g) f(g) ],   f = (1 - t)/(1 - t/2)^2,

where 11/60 = 2 zeta(-3) - 2 zeta(-1) is the g = 1 sum and f is the Abel sum of
sum_m m [(m - 1) chi_m(g) + (m + 1) chi_(m-2)(g)] for g != 1 (regular at g = -1, where f = 3/4).
chi_ad(g) = t_rho(g)^2 - 1, with t_rho the trace of rho(g). For the untwisted Maxwell field this is
the angle form of Dowker, Class. Quantum Grav. 21 (2004) 4247, eq. (96).

Checks:
  Y1  the spectrum (section III): the multiplicities are integers; the second two-dimensional
      irreducible character in the table is the Galois conjugate of the trace; ad Q and ad Q' are
      the two three-dimensional irreducibles; the first coexact levels are m = 2, 2, 6 (gaps 4, 4,
      36 over R^2)
  Y2  the closed form, exact in Q(sqrt 5) (section V): E R = -349/225, -221/150, 79/150 for triv,
      Q, Q'; and E_Q' - E_Q equals the lowest frequency of Q, m = 2, whose multiplicity is 1
  Y3  Hurwitz zeta on the spectrum (section IV): per residue class mod 60, N is a quadratic in m;
      summing it with zeta_H(-j, x) = -B_(j+1)(x)/(j+1) in exact rationals gives the same values
  Y4  an exponential cutoff (section VI): the residue-class averages of the quadratics, which set
      the divergent terms, agree across the vacua, and sum (N_rho - N_triv)(m) m e^(-eps m),
      extrapolated to eps = 0 from five values (Richardson), agrees with 2(E_rho - E_triv)R =
      7/45, 187/45 to 1e-6
  Y5  anchors, by both methods (sections V, VIII): the Maxwell field (trivial line bundle) gives
      11/120 on S^3 (by hand), and 7/30 on RP^3 and -698/1350 on S^3/2I, the values of Dowker,
      eq. (95)
  Y6  the SU(3) sectors (section VIII): for the five flat SU(3) connections (trivial, Q + 1,
      Q' + 1, R3, R4), closed form and Hurwitz zeta agree on each; the R3 and R4 sectors, whose
      adjoints share R7, differ by E_Q' - E_Q; the untwisted energy minus each twisted one is
      printed

Arms (--arms), each red for its named reason, after the unplanted run is confirmed green:
  one-curl      keep only the (m - 1) <V_m> piece of the spectrum      -> Y5 (S^3 anchor by Hurwitz zeta)
  fundamental   twist by rho instead of ad rho                         -> Y1 (first levels)
  no-galois     take Q' to have the traces of Q                        -> Y1 (Galois conjugate)
  scalar-image  use the scalar image term -1/(2(1 - t/2)^2) for f      -> Y3 (closed form against Hurwitz zeta)
  pi-term       drop the g = -1 image term                             -> Y5 (RP^3 anchor by the closed form)
  su3-drop      drop the shared R7 from the SU(3) R4 sector's adjoint  -> Y6 (the R3 and R4 sectors share R7)

Usage:   python3 -I -B three_vacua_energy.py   (from this folder, or give its path; needs numpy)
Planted defects (run by the builder; no need to rerun):   ... --arms
"""

import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "flat-twist-selection"))
import numpy as np  # noqa: E402
import flat_twist_table as cp  # noqa: E402  (the flat-twist page's groups and character tables)

L = 60  # a common period of the characters chi_j(g) in j for every g in 2I (element orders 1..10)


class Q5:
    """a + b sqrt(5) with rational a, b."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(s, o):
        o = q5(o)
        return Q5(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = q5(o)
        return Q5(s.a - o.a, s.b - o.b)

    def __rsub__(s, o):
        return q5(o) - s

    def __mul__(s, o):
        o = q5(o)
        return Q5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def __truediv__(s, o):
        o = q5(o)
        d = o.a * o.a - 5 * o.b * o.b
        return s * Q5(o.a / d, -o.b / d)

    def conj(s):
        return Q5(s.a, -s.b)

    def __eq__(s, o):
        o = q5(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def __float__(s):
        return float(s.a) + float(s.b) * math.sqrt(5)

    def rational(s):
        assert s.b == 0, f"irrational value {s.a} + {s.b} sqrt5"
        return s.a


def q5(x):
    return x if isinstance(x, Q5) else Q5(x)


HALF = F(1, 2)
TRACES = [Q5(2), Q5(-2), Q5(0), Q5(1), Q5(-1), Q5(HALF, HALF), Q5(-HALF, -HALF), Q5(-HALF, HALF), Q5(HALF, -HALF)]


def exact_trace(x):
    best = min(TRACES, key=lambda T: abs(float(T) - x))
    assert abs(float(best) - x) < 1e-9, f"trace {x} not in Q(sqrt5) list"
    return best


def group(name):
    gens = next(g for (n, _, g, _) in cp.groups() if n == name)
    G = cp.close(gens)
    classes = {}
    for g in G:
        T = exact_trace(np.trace(g).real)
        classes[T] = classes.get(T, 0) + 1
    return G, classes  # for these groups the trace determines the conjugacy class


def vacua(defects=()):
    """Adjoint characters of triv, Q, Q' as functions of the exact trace T of g."""
    galois = (lambda T: T) if "no-galois" in defects else (lambda T: T.conj())
    if "fundamental" in defects:
        return {"triv": lambda T: Q5(2), "Q": lambda T: T, "Q'": lambda T: galois(T)}
    return {"triv": lambda T: Q5(3), "Q": lambda T: T * T - 1, "Q'": lambda T: galois(T) * galois(T) - 1}


def su3_sectors(defects=()):
    """Characters of the five flat SU(3) connections' three-dimensional representations, and their adjoints."""
    rho = {"trivial": lambda T: Q5(3), "Q+1": lambda T: T + 1, "Q'+1": lambda T: T.conj() + 1,
           "R3": lambda T: T * T - 1, "R4": lambda T: T.conj() * T.conj() - 1}
    ad = {k: (lambda r: (lambda T: r(T) * r(T) - 1))(r) for k, r in rho.items()}
    if "su3-drop" in defects:
        ad["R4"] = rho["R4"]  # R4 alone, the shared R7 dropped
    return ad


def image(T, defects=()):
    c = T / 2
    if "pi-term" in defects and T == Q5(-2):
        return Q5(0)
    if "scalar-image" in defects:
        return Q5(-HALF) / ((1 - c) * (1 - c))
    return (1 - T) / ((1 - c) * (1 - c))


def energy_closed(classes, chi, defects=()):
    n = sum(classes.values())
    tot = chi(Q5(2)) * F(11, 60)
    for T, size in classes.items():
        if T == Q5(2):
            continue
        tot = tot + size * chi(T) * image(T, defects)
    return (tot / (2 * n)).rational()


def chebyshev(T, kmax):
    U = [Q5(1), T]
    while len(U) <= kmax + 1:
        U.append(T * U[-1] - U[-2])
    return U


def multiplicities(classes, chi, kmax):
    n = sum(classes.values())
    tabs = {T: chebyshev(T, kmax) for T in classes}
    out = []
    for k in range(kmax + 1):
        s = Q5(0)
        for T, size in classes.items():
            s = s + size * tabs[T][k] * chi(T)
        v = (s / n).rational()
        assert v.denominator == 1 and v >= 0, f"<V_{k}, tau> = {v} is not a nonnegative integer"
        out.append(int(v))
    return out


def spectrum(classes, chi, mmax, defects=()):
    mu = multiplicities(classes, chi, mmax)
    N = {}
    for m in range(1, mmax + 1):
        lower = mu[m - 2] if m >= 2 else 0
        N[m] = (m - 1) * mu[m] + (0 if "one-curl" in defects else (m + 1) * lower)
    return N


def lagrange(points):
    """Exact quadratic a m^2 + b m + c through three (m, N) points."""
    (x0, y0), (x1, y1), (x2, y2) = [(F(x), F(y)) for x, y in points]
    a = (y0 / ((x0 - x1) * (x0 - x2)) + y1 / ((x1 - x0) * (x1 - x2)) + y2 / ((x2 - x0) * (x2 - x1)))
    b = -(y0 * (x1 + x2) / ((x0 - x1) * (x0 - x2)) + y1 * (x0 + x2) / ((x1 - x0) * (x1 - x2))
          + y2 * (x0 + x1) / ((x2 - x0) * (x2 - x1)))
    c = (y0 * x1 * x2 / ((x0 - x1) * (x0 - x2)) + y1 * x0 * x2 / ((x1 - x0) * (x1 - x2))
         + y2 * x0 * x1 / ((x2 - x0) * (x2 - x1)))
    return a, b, c


def B(j, x):
    return {2: x * x - x + F(1, 6), 3: x ** 3 - F(3, 2) * x * x + x / 2, 4: x ** 4 - 2 * x ** 3 + x * x - F(1, 30)}[j]


def quasi(classes, chi, defects=()):
    N = spectrum(classes, chi, 12 * L + 2, defects)
    polys = {}
    for r in range(1, L + 1):
        polys[r] = lagrange([(r + L * q, N[r + L * q]) for q in (1, 2, 3)])
        for q in range(0, 11):
            m = r + L * q
            a, b, c = polys[r]
            assert a * m * m + b * m + c == N[m], f"quasi-polynomial fails at m = {m}"
    return N, polys


def energy_hurwitz(classes, chi, defects=()):
    N, polys = quasi(classes, chi, defects)
    tot = F(0)
    for r, (a, b, c) in polys.items():
        x = F(r, L)
        tot += a * (-F(L) ** 3 * B(4, x) / 4) + b * (-F(L) ** 2 * B(3, x) / 3) + c * (-F(L) * B(2, x) / 2)
    a1, b1, c1 = polys[1]
    tot -= (a1 + b1 + c1) * 1  # the class r = 1 starts at m = 1, which the sum excludes
    return tot / 2, N, polys


def run(defects=(), out=print):
    ok, flag = [], {}
    G2I, I = group("2I")
    V = vacua(defects)

    # Y1: the spectrum
    ct = cp.characters(G2I)
    reps = [exact_trace(np.trace(G2I[i]).real) for i in ct["reps"]]
    two = [ch for ch, d in zip(ct["chars"], ct["degs"]) if d == 2]
    three = [ch for ch, d in zip(ct["chars"], ct["degs"]) if d == 3]
    other = [ch for ch in two if max(abs(ch[i] - float(T)) for i, T in enumerate(reps)) > 1e-6]
    qprime = (lambda T: T) if "no-galois" in defects else (lambda T: T.conj())
    flag["Y1.galois"] = len(other) == 1 and max(abs(other[0][i] - float(qprime(T))) for i, T in enumerate(reps)) < 1e-6
    flag["Y1.adjoint"] = all(any(max(abs(ch[i] - float(V[v](T))) for i, T in enumerate(reps)) < 1e-6 for ch in three)
                             for v in ("Q", "Q'"))
    spectra = {v: spectrum(I, chi, 40, defects) for v, chi in V.items()}
    first = {v: min(m for m in range(2, 41) if spectra[v][m] > 0) for v in V}
    flag["Y1.levels"] = (first["triv"], first["Q"], first["Q'"]) == (2, 2, 6)
    y1 = flag["Y1.galois"] and flag["Y1.adjoint"] and flag["Y1.levels"]
    out(f"Y1 {'ok' if y1 else 'FAIL'}: second doublet in the table is the Galois conjugate {flag['Y1.galois']}; "
        f"ad Q and ad Q' are three-dimensional irreducibles {flag['Y1.adjoint']}; first levels m = "
        f"{first['triv']}, {first['Q']}, {first['Q' + chr(39)]}")
    for v in V:
        out(f"   N_{v}(m), m = 2..12: {[spectra[v][m] for m in range(2, 13)]}")
    ok.append(y1)

    # Y2: closed form, with the per-class terms printed for a hand check
    out("   classes of 2I (size, trace t, image term f, chi_ad for triv, Q, Q'):")
    for T in sorted(I, key=lambda T: -float(T)):
        f = "(g = 1: 11/60)" if T == Q5(2) else f"{float(image(T, defects)):+.6f}"
        out(f"     {I[T]:>2}  t = {float(T):+.6f}  f = {f}  chi_ad = "
            + ", ".join(f"{float(V[v](T)):+.6f}" for v in V))
    target = {"triv": F(-349, 225), "Q": F(-221, 150), "Q'": F(79, 150)}
    Ec = {v: energy_closed(I, chi, defects) for v, chi in V.items()}
    flag["Y2.values"] = Ec == target
    gap = Ec["Q'"] - Ec["Q"]
    flag["Y2.excitation"] = gap == first["Q"] and spectra["Q"][first["Q"]] == 1
    y2 = flag["Y2.values"] and flag["Y2.excitation"]
    out(f"Y2 {'ok' if y2 else 'FAIL'}: closed form E R = "
        + ", ".join(f"{v} {Ec[v]} ({float(Ec[v]):.6f})" for v in V)
        + f"; (E_Q' - E_Q) R = {gap}, against Q's lowest level m = {first['Q']}, "
        f"of multiplicity {spectra['Q'][first['Q']]}: equal {flag['Y2.excitation']}")
    ok.append(y2)

    # Y3: Hurwitz zeta on the spectrum
    Eh, data = {}, {}
    for v, chi in V.items():
        Eh[v], Nv, polys = energy_hurwitz(I, chi, defects)
        data[v] = (Nv, polys)
    flag["Y3"] = Eh == Ec
    out(f"Y3 {'ok' if flag['Y3'] else 'FAIL'}: Hurwitz zeta E R = " + ", ".join(f"{v} {Eh[v]}" for v in V)
        + ("; equal to the closed form" if flag["Y3"] else "; differs from the closed form"))
    ok.append(flag["Y3"])

    # Y4: exponential cutoff (an independent regulator on the spectrum alone); roundoff-level
    # quantities are printed as bounds, so the record does not depend on the machine
    avgs = {v: tuple(sum(p[i] for p in data[v][1].values()) / L for i in range(3)) for v in V}
    flag["Y4.averages"] = len(set(avgs.values())) == 1
    res, conv = {}, {}
    eps = [0.02 / 2 ** k for k in range(5)]
    mmax = int(60 / eps[-1])
    for v in ("Q", "Q'"):
        pv, p0 = data[v][1], data["triv"][1]
        diff = [0, 0]
        for m in range(2, mmax + 1):
            r = (m - 1) % L + 1
            a, b, c = pv[r]
            a0, b0, c0 = p0[r]
            diff.append(int((a - a0) * m * m + (b - b0) * m + (c - c0)))
        D = [math.fsum(diff[m] * m * math.exp(-e * m) for m in range(2, mmax + 1)) for e in eps]
        R1 = [2 * D[k + 1] - D[k] for k in range(4)]
        R2 = [(4 * R1[k + 1] - R1[k]) / 3 for k in range(3)]
        R3 = [(8 * R2[k + 1] - R2[k]) / 7 for k in range(2)]
        res[v] = (16 * R3[1] - R3[0]) / 15
        conv[v] = abs(R3[1] - res[v])
    want = {"Q": 2 * (target["Q"] - target["triv"]), "Q'": 2 * (target["Q'"] - target["triv"])}
    flag["Y4.limits"] = all(abs(res[v] - float(want[v])) < 1e-6 for v in res)
    y4 = flag["Y4.averages"] and flag["Y4.limits"]
    out(f"Y4 {'ok' if y4 else 'FAIL'}: class averages (a, b, c) equal across vacua {flag['Y4.averages']} "
        f"({', '.join(str(x) for x in avgs['triv'])}); cutoff limits of 2(E - E_triv)R, eps = 0.02 to 0.00125 "
        "with four Richardson steps: "
        + ", ".join(f"{v} within 1e-6 of {want[v]} {abs(res[v] - float(want[v])) < 1e-6} "
                    f"(last step below 1e-6 {conv[v] < 1e-6})" for v in res))
    ok.append(y4)

    # Y5: anchors, the Maxwell field (trivial line bundle). S^3 by hand, 2(zeta(-3) - zeta(-1))/2 = 11/120;
    # RP^3 and S^3/2I from Dowker, Class. Quantum Grav. 21 (2004) 4247, eq. (95): E_Z2q at q = 1 is 7/30, E_Y' = -698/1350
    line = lambda T: Q5(1)  # noqa: E731  (the trivial line bundle)
    anchors = {"S3": (group("Z1")[1], F(11, 120)), "RP3": (group("Z2")[1], F(7, 30)), "2I": (I, F(-698, 1350))}
    vals = {}
    for k, (cls, w) in anchors.items():
        c, h = energy_closed(cls, line, defects), energy_hurwitz(cls, line, defects)[0]
        vals[k] = (c, h, w)
        flag[f"Y5.{k}.closed"], flag[f"Y5.{k}.hurwitz"] = c == w, h == w
    y5 = all(flag[k] for k in flag if k.startswith("Y5."))
    out(f"Y5 {'ok' if y5 else 'FAIL'}: Maxwell anchors (closed, Hurwitz, expected): "
        + "; ".join(f"{k} {c}, {h}, {w}" for k, (c, h, w) in vals.items()))
    ok.append(y5)

    # Y6: the SU(3) sectors on S^3/2I, by the same method
    E3 = {}
    agree = True
    for k, chi in su3_sectors(defects).items():
        c, h = energy_closed(I, chi, defects), energy_hurwitz(I, chi, defects)[0]
        agree = agree and c == h
        E3[k] = c
    flag["Y6.routes"] = agree
    flag["Y6.shared"] = E3["R4"] - E3["R3"] == Ec["Q'"] - Ec["Q"]
    y6 = flag["Y6.routes"] and flag["Y6.shared"]
    out(f"Y6 {'ok' if y6 else 'FAIL'}: SU(3) sectors, closed form equal to Hurwitz zeta {flag['Y6.routes']}; "
        f"untwisted E R = {E3['trivial']}; untwisted minus twisted: "
        + ", ".join(f"{k} {E3['trivial'] - E3[k]}" for k in ("Q+1", "Q'+1", "R3", "R4"))
        + f"; (R4) - (R3) = {E3['R4'] - E3['R3']}, equal to (E_Q' - E_Q) R {flag['Y6.shared']}")
    ok.append(y6)

    out(f"   differences: E_Q - E_triv = {target['Q'] - target['triv']} / R, "
        f"E_Q' - E_triv = {target['Q' + chr(39)] - target['triv']} / R, "
        f"E_Q' - E_Q = {target['Q' + chr(39)] - target['Q']} / R")
    out(f"{sum(ok)} of {len(ok)} checks ok")
    return [bool(x) for x in ok], {k: bool(v) for k, v in flag.items()}


ARMS = [("one-curl", "Y5.S3.hurwitz", "Y5 (S^3 anchor by Hurwitz zeta)"),
        ("fundamental", "Y1.levels", "Y1 (first levels)"),
        ("no-galois", "Y1.galois", "Y1 (Galois conjugate)"),
        ("scalar-image", "Y3", "Y3 (closed form against Hurwitz zeta)"),
        ("pi-term", "Y5.RP3.closed", "Y5 (RP^3 anchor by the closed form)"),
        ("su3-drop", "Y6.shared", "Y6 (the R3 and R4 sectors share R7)")]


def arms():
    parent, _ = run(out=lambda *a: None)
    print(f"unplanted run: {sum(parent)} of {len(parent)} checks ok")
    if not all(parent):
        print("the unplanted run is not green, so no arm is counted")
        return False
    red = 0
    for name, key, reason in ARMS:
        try:
            _, flag = run(defects=(name,), out=lambda *a: None)
            hit = not flag[key]
        except AssertionError:
            hit = False
        red += hit
        print(f"arm {name}: {'red' if hit else 'NOT RED'} for {reason}")
    print(f"{red} of {len(ARMS)} arms red for their named reason")
    return red == len(ARMS)


if __name__ == "__main__":
    if "--arms" in sys.argv:
        sys.exit(0 if arms() else 1)
    sys.exit(0 if all(run()[0]) else 1)
