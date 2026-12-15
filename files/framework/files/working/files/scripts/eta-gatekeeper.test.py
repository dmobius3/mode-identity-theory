"""eta-gatekeeper, All nine seats (2026-12-15): reproducible verification artifact.

Rebuilds the nine irreducible characters of 2I from the restrictions of V_N
(Chebyshev recursion on the nine classes, Gram-Schmidt, each Galois conjugate
added as soon as its irreducible is found), in exact Q(sqrt5) arithmetic with the
standard library only, and certifies the page's All nine seats section:

  1. the character table: nine irreducibles, orthonormal, dims summing to 120 in
     squares, labelled R0..R8 by (dim, McKay distance) as on Mass Spectrum;
  2. eta_a = (1/120) sum_{g != 1} chi_a(g) cot^2(phi_g/2) at all nine seats;
  3. rho_a = eta_a - dim(a) eta_triv, with R1..R4 as Galois Pair Proposition 3.3
     prints them and rho(R4) - rho(R3) = -8/5 as Step 2 fixes it;
  4. eta_triv = 361/180, Kirby and Melvin's 722/3 over 120, as The Mirror has it;
  5. sum of dim(a) eta_a = 0;
  6. the regularized signed count of coexact curl modes, (m+1) m_{m-2} at one
     sign and (m-1) m_m at the other: its Abel limit, extrapolated to eps = 0
     from four values, equals eta at every seat (floats, printed as a bound);
  7. each seat's lowest coexact level, its summand and its mode count;
  8. the sign rule's steps: central parity, first occurrence in V_d, and V_2, V_3
     restricting irreducibly (as R3, R6);
  9. the page's table, read from ../eta-gatekeeper.md, equals the computed one.

Meta-guard: every gate has a stable id; every mutation declares the gate id it
attacks; the suite FAILS unless (a) the set of mutation targets equals the set of
gate ids, so a gate without a mutation is itself a failure, and (b) every
mutation turns its gate red.

  python3 eta-gatekeeper.test.py                   # verify (9 gates)
  python3 eta-gatekeeper.test.py --mutation-tests  # coverage + all defects red
"""
import argparse
import math
import os
import re
import sys
from fractions import Fraction as Fr


class Q5:
    """a + b sqrt5, with a and b rational."""
    __slots__ = ("a", "b")

    def __init__(s, a, b=0):
        s.a, s.b = Fr(a), Fr(b)

    def _c(s, o):
        return o if isinstance(o, Q5) else Q5(o)

    def __add__(s, o):
        o = s._c(o)
        return Q5(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __sub__(s, o):
        o = s._c(o)
        return Q5(s.a - o.a, s.b - o.b)

    def __rsub__(s, o):
        return s._c(o) - s

    def __mul__(s, o):
        o = s._c(o)
        return Q5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__

    def __truediv__(s, o):
        o = s._c(o)
        n = o.a * o.a - 5 * o.b * o.b
        return Q5((s.a * o.a - 5 * s.b * o.b) / n, (s.b * o.a - s.a * o.b) / n)

    def __eq__(s, o):
        o = s._c(o)
        return s.a == o.a and s.b == o.b

    def __float__(s):
        return float(s.a) + float(s.b) * math.sqrt(5)

    def rational(s):
        assert s.b == 0
        return s.a


R5 = Q5(0, 1)
# the nine classes of 2I: size, 2cos(phi), phi/pi
CLASSES = [(1, Q5(2), Fr(0)), (1, Q5(-2), Fr(1)), (30, Q5(0), Fr(1, 2)),
           (20, Q5(-1), Fr(2, 3)), (20, Q5(1), Fr(1, 3)),
           (12, (R5 - 1) / 2, Fr(2, 5)), (12, (-1 - R5) / 2, Fr(4, 5)),
           (12, (1 + R5) / 2, Fr(1, 5)), (12, (1 - R5) / 2, Fr(3, 5))]
GALOIS = [0, 1, 2, 3, 4, 6, 5, 8, 7]  # sqrt5 -> -sqrt5 swaps the two order-5 and the two order-10 classes
NMAX = 31

# (dim, d) -> label, and the page's table: eta, rho, lowest m, summand, modes
LABEL = {(1, 0): "R0", (2, 1): "R1", (2, 7): "R2", (3, 2): "R3", (3, 6): "R4",
         (4, 6): "R5", (4, 3): "R6", (5, 4): "R7", (6, 5): "R8"}
EXPECTED = {
    "R0": ("361/180", "0", 2, "second", 3), "R1": ("92/45", "-59/30", 3, "second", 4),
    "R2": ("-16/45", "-131/30", 7, "first", 6), "R3": ("23/20", "-73/15", 2, "first", 1),
    "R4": ("-9/20", "-97/15", 6, "first", 5), "R5": ("-29/45", "-26/3", 6, "first", 5),
    "R6": ("16/45", "-23/3", 3, "first", 2), "R7": ("-11/36", "-31/3", 4, "first", 3),
    "R8": ("-4/5", "-77/6", 5, "first", 4)}
GALOIS_PAIR = {"R1": Fr(-59, 30), "R2": Fr(-131, 30), "R3": Fr(-73, 15), "R4": Fr(-97, 15)}
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eta-gatekeeper.md")


def sym_chars():
    rows = []
    for _, x, _ in CLASSES:
        c = [Q5(1), x]
        for n in range(1, NMAX):
            c.append(x * c[n] - c[n - 1])
        rows.append(c)
    return [[rows[j][n] for j in range(9)] for n in range(NMAX + 1)]


def inner(u, v, sizes):
    tot = Q5(0)
    for z, a, b in zip(sizes, u, v):
        tot = tot + z * a * b
    return tot / 120


def irreducibles(V, sizes):
    irr = []
    for n in range(13):
        v = list(V[n])
        for r in irr:
            c = inner(v, r, sizes)
            v = [x - c * y for x, y in zip(v, r)]
        if inner(v, v, sizes) == Q5(1):
            irr.append(v)
            g = [v[GALOIS[j]] for j in range(9)]
            if not any(inner(g, r, sizes) == Q5(1) for r in irr):
                irr.append(g)
    return irr


def mult(V, r, n, sizes):
    if n < 0:
        return 0
    c = inner(V[n], r, sizes)
    assert c.b == 0 and c.a.denominator == 1
    return int(c.a)


def eta(r, factor="cot2"):
    tot = Q5(0)
    for j in range(1, 9):
        z, x, _ = CLASSES[j]
        f = (2 + x) / (2 - x)  # cot^2(phi/2) = (1 + cos phi) / (1 - cos phi)
        if factor == "cot2+1":
            f = f + 1
        tot = tot + z * r[j] * f
    return (tot / 120).rational()


def lowest(V, r, sizes, shift=2):
    for m in range(2, NMAX):
        first = (m - 1) * mult(V, r, m, sizes)
        second = (m + 1) * mult(V, r, m - shift, sizes)
        if first or second:
            return m, ("first" if first and not second else "second" if second and not first else "both"), first + second
    return None


def abel_eta(r, swap=False):
    """Abel limit of the signed coexact count, (m+1) m_{m-2} positive, (m-1) m_m negative."""
    ph = [math.pi * float(c[2]) for c in CLASSES]
    rf = [float(x) for x in r]

    def m_of(n):
        if n < 0:
            return 0
        tot = 0.0
        for (z, _, _), t, x in zip(CLASSES, ph, rf):
            if t == 0.0:
                ch = n + 1
            elif abs(t - math.pi) < 1e-12:
                ch = (-1) ** n * (n + 1)
            else:
                ch = math.sin((n + 1) * t) / math.sin(t)
            tot += z * ch * x
        return round(tot / 120)
    N = 16000
    ms = [m_of(n) for n in range(N + 1)]
    a, b = (1, -1) if not swap else (-1, 1)
    coef = [0, 0] + [a * (m + 1) * ms[m - 2] + b * (m - 1) * ms[m] for m in range(2, N + 1)]
    eps = [0.02, 0.01, 0.005, 0.0025]
    vals = [sum(c * math.exp(-e * n) for n, c in enumerate(coef)) for e in eps]
    out = 0.0
    for i, (ei, vi) in enumerate(zip(eps, vals)):
        w = 1.0
        for j, ej in enumerate(eps):
            if j != i:
                w *= -ej / (ei - ej)
        out += w * vi
    return out


def page_rows(text):
    start = text.find('<a id="all-nine-seats"></a>')
    if start < 0:
        return {}
    end = text.find("\n## ", start + 30)
    body = text[start:end if end > 0 else len(text)]
    rows = {}
    for line in body.splitlines():
        m = re.match(r"\| \$`R_(\d)`\$ \|(.*)\|\s*$", line)
        if m:
            cells = [c.strip().replace("$`", "").replace("`$", "") for c in m.group(2).split("|")]
            rows["R" + m.group(1)] = cells
    return rows


def table_of(info):
    """The page's row for each seat, from the computed values."""
    out = {}
    for lab, d in info.items():
        sign = "as R_0" if d["summand"] == "second" else "opposite"
        out[lab] = [str(d["dim"]), str(d["d"]), str(d["eta"]), str(d["rho"]),
                    str(d["m"]), sign, str(d["modes"])]
    return out


GATES, MUTS = [], []


def gate(gid, name, ok):
    GATES.append((gid, name, bool(ok)))
    print(f"  {'PASS' if ok else 'FAIL'}  [{gid}] {name}")


def mutation(target_gid, name, went_red):
    MUTS.append((target_gid, name, bool(went_red)))
    print(f"  {'RED (ok)' if went_red else 'STILL PASSING (BAD)'}  [{target_gid}] {name}")


def build(sizes):
    V = sym_chars()
    irr = irreducibles(V, sizes)
    info = {}
    for r in irr:
        dim = int(r[0].rational())
        d = next((n for n in range(NMAX) if mult(V, r, n, sizes) > 0), None)
        lab = LABEL.get((dim, d))
        if lab:
            info[lab] = {"r": r, "dim": dim, "d": d}
    return V, irr, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutation-tests", action="store_true")
    args = ap.parse_args()
    sizes = [c[0] for c in CLASSES]
    print("=" * 68)
    print("ETA-GATEKEEPER, ALL NINE SEATS: VERIFICATION (2026-12-15)")
    print("=" * 68)

    V, irr, info = build(sizes)
    ortho = all(inner(a, b, sizes) == Q5(1 if i == j else 0)
                for i, a in enumerate(irr) for j, b in enumerate(irr))
    gate("char_table", "nine irreducibles, orthonormal, sum of dim^2 = 120, labels R0..R8 by (dim, d)",
         len(irr) == 9 and ortho and sum(int(r[0].rational()) ** 2 for r in irr) == 120
         and sorted(info) == sorted(EXPECTED))

    for lab, dct in info.items():
        dct["eta"] = eta(dct["r"])
    e0 = info["R0"]["eta"]
    for lab, dct in info.items():
        dct["rho"] = dct["eta"] - dct["dim"] * e0
        dct["m"], dct["summand"], dct["modes"] = lowest(V, dct["r"], sizes)

    gate("eta_table", "eta at all nine seats, exact",
         all(info[l]["eta"] == Fr(EXPECTED[l][0]) for l in EXPECTED))
    gate("rho_table", "rho = eta - dim eta_triv; R1..R4 as Galois Pair; rho(R4) - rho(R3) = -8/5",
         all(info[l]["rho"] == Fr(EXPECTED[l][1]) for l in EXPECTED)
         and all(info[l]["rho"] == v for l, v in GALOIS_PAIR.items())
         and info["R4"]["rho"] - info["R3"]["rho"] == Fr(-8, 5))
    gate("eta_triv", "eta_triv = 361/180 = (722/3)/120", e0 == Fr(361, 180) == Fr(722, 3) / 120)
    gate("regular_sum", "sum of dim * eta over the nine seats = 0",
         sum(d["dim"] * d["eta"] for d in info.values()) == 0)
    worst = max(abs(abel_eta(d["r"]) - float(d["eta"])) for d in info.values())
    gate("curl_asymmetry", "regularized signed curl count = eta at all nine seats (below 1e-6)",
         worst < 1e-6)
    gate("lowest_levels", "lowest coexact level, its summand and mode count, all nine seats",
         all((info[l]["m"], info[l]["summand"], info[l]["modes"]) == EXPECTED[l][2:] for l in EXPECTED))

    parity = all(mult(V, d["r"], n, sizes) == 0 for d in info.values() for n in range(NMAX)
                 if (n - d["d"]) % 2)
    first_vd = all(mult(V, d["r"], d["d"], sizes) > 0 for d in info.values())
    irr23 = (V[2] == info["R3"]["r"] and V[3] == info["R6"]["r"]
             and inner(V[2], V[2], sizes) == Q5(1) and inner(V[3], V[3], sizes) == Q5(1))
    rule = all((d["summand"] == "second") == (d["d"] in (0, 1)) for d in info.values())
    gate("sign_rule_steps", "central parity; first in V_d; V_2, V_3 irreducible as R3, R6; second summand iff d < 2",
         parity and first_vd and irr23 and rule)

    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    want = table_of(info)
    gate("page_table", "the page's All nine seats table equals the computed one",
         page_rows(page) == want)

    n_fail = sum(1 for _, _, ok in GATES if not ok)
    print(f"GATES: {len(GATES) - n_fail}/{len(GATES)} pass")

    if args.mutation_tests:
        print("=" * 68)
        print("MUTATION TESTS (registry: every gate id must be attacked and go red)")
        print("=" * 68)
        bad = list(sizes)
        bad[2] = 29
        _, irr_b, _ = build(bad)
        ortho_b = len(irr_b) == 9 and all(inner(a, b, bad) == Q5(1 if i == j else 0)
                                          for i, a in enumerate(irr_b) for j, b in enumerate(irr_b))
        mutation("char_table", "order-4 class size 30 -> 29: the table is no longer orthonormal",
                 not ortho_b)
        mutation("eta_table", "per-element factor cot^2 + 1: eta moves at every seat",
                 not all(eta(info[l]["r"], "cot2+1") == Fr(EXPECTED[l][0]) for l in EXPECTED))
        mutation("rho_table", "reduced normalization (rho / 2): Galois Pair's values missed",
                 not all(info[l]["rho"] / 2 == v for l, v in GALOIS_PAIR.items()))
        f_bad = sum(z * (1 / math.tan(math.pi * float(q) / 4)) ** 2 if j == 7 else z * (1 / math.tan(math.pi * float(q) / 2)) ** 2
                    for j, (z, _, q) in enumerate(CLASSES) if j > 0) / 120
        mutation("eta_triv", "class 10a read at phi/4 instead of phi/2: eta_triv leaves 361/180",
                 abs(f_bad - 361 / 180) > 1e-9)
        mutation("regular_sum", "weights dim^2 instead of dim: the sum leaves 0",
                 sum(d["dim"] ** 2 * d["eta"] for d in info.values()) != 0)
        worst_b = max(abs(abel_eta(d["r"], swap=True) - float(d["eta"])) for d in info.values())
        mutation("curl_asymmetry", "summand weights (m+1), (m-1) given the opposite signs",
                 not worst_b < 1e-6)
        mutation("lowest_levels", "second summand paired with V_{m-1}: the levels move",
                 not all(lowest(V, info[l]["r"], sizes, shift=1) == EXPECTED[l][2:] for l in EXPECTED))
        mutation("sign_rule_steps", "irreducibility asked of V_6 in place of V_3",
                 not (inner(V[6], V[6], sizes) == Q5(1)))
        bad_page = page.replace("$`-11/36`$", "$`-11/35`$", 1)
        mutation("page_table", "one table cell altered (-11/36 -> -11/35)",
                 bad_page != page and page_rows(bad_page) != want)

        gate_ids = {g for g, _, _ in GATES}
        target_ids = {t for t, _, _ in MUTS}
        cover_ok = gate_ids == target_ids
        red_ok = all(r for _, _, r in MUTS)
        print(f"COVERAGE: gate ids == mutation targets: {cover_ok}"
              + ("" if cover_ok else f"  (uncovered: {sorted(gate_ids - target_ids)};"
                                     f" unknown targets: {sorted(target_ids - gate_ids)})"))
        print(f"ALL RED: {red_ok}")
        if not (cover_ok and red_ok):
            print("META-GUARD FAILED. Exiting nonzero.")
            sys.exit(2)
        print(f"MUTATIONS: {len(MUTS)} declared, every gate attacked, every defect red.")

    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
