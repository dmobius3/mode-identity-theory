#!/usr/bin/env python3
"""ap_floor_check.py -- the Alcock-Paczynski floor of The Temporal Budget Identity (temporal-budget.md, §XI.A).

The theorem rests on the proof on the page; this script checks its steps. With u = 1 + z, O_L the vacuum
fraction held fixed, O_m = 1 - O_L, and E^2 = H^2/H0^2 as §III writes it:
  1. step 1: E_s^2 = E_0^2 [1 + k(s) g(u)], and E_s^2 - E_0^2 = (1 - O_L) s^2 (u^3 - u)/(1 - s^2);
  2. step 2: dg/du = (1 - O_L) [2 (1 - O_L) u^3 + 3 O_L u^2 - O_L] / E_0^4, with the bracket 2 at u = 1
     and its derivative 6 (1 - O_L) u^2 + 6 O_L u positive;
  3. step 3: for R(g) = (1 + k2 g)/(1 + k1 g), R(g2) - R(g1) = (k2 - k1)(g2 - g1)/((1 + k1 g1)(1 + k1 g2)) > 0;
  4. the corollary: E^2 = 1 + O_m (K - 1), K = (u^3 - s0^2 u)/(1 - s0^2), K(1) = 1, dK/du > 0;
  5. the exact form: E^2 = 1 + alpha [(1+z)^3 - 1] - beta z = 1 + b1 z + b2 z^2 + b3 z^3 with b1 = 3 alpha - beta,
     b2 = 3 alpha and b3 = alpha; s0^2 = 3 (1 - b1/b2) and O_L = 1 - alpha + beta return the inputs; and
     beta z / (alpha (u^3 - 1)) = s0^2/(u^2 + u + 1) <= s0^2/3;
  6. in floating point, on a grid: F_AP = D_M/D_H = E Int_0^z dz'/E rises with s0 at fixed O_L and with O_m at
     fixed s0; step 4's integral form equals the difference F2 - F1; dF/dz = 1 + F dlnE/dz; and E_s/E_0 and
     E_0 (E_s/E_0 - 1) rise with z, Signed direction's gap clause.
Checks 1 to 5 are exact, in rational arithmetic at seeded rational points; check 6 is a floating-point cross-check.
Each check has a mutation arm that must turn it red, run after its parent passes.
Needs only Python 3's standard library. Its record is ap_floor_check.out, which it reproduces byte for byte.
"""
import math
import random
import sys
from fractions import Fraction as Fr

RNG = random.Random(20261218)
PTS = [(Fr(RNG.randint(100, 500), 100), Fr(RNG.randint(0, 99), 100)) for _ in range(40)]  # (u, O_L)
S2S = (Fr(0), Fr(1, 100), Fr(1, 16), Fr(361, 10000), Fr(1, 4), Fr(81, 100))              # values of s^2
ZS = (0.1, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5, 3.0)
NINT = 800                                                                                # Simpson intervals


def e2(u, ol, s2, sign=-1):
    """§III's H^2/H0^2 at u = 1 + z; sign is that of the (1+z)^1 term, -1 on the page."""
    return (1 - ol) / (1 - s2) * u ** 3 + sign * (1 - ol) * s2 / (1 - s2) * u + ol


def e0sq(u, ol):
    return (1 - ol) * u ** 3 + ol


def k_of(s2):
    return s2 / (1 - s2)


def g_of(u, ol):
    return (1 - ol) * (u ** 3 - u) / e0sq(u, ol)


def check1(sign=-1):
    return (all(e2(u, ol, s2, sign) == e0sq(u, ol) * (1 + k_of(s2) * g_of(u, ol)) for u, ol in PTS for s2 in S2S)
            and all(e2(u, ol, s2, sign) - e0sq(u, ol) == (1 - ol) * s2 * (u ** 3 - u) / (1 - s2)
                    for u, ol in PTS for s2 in S2S))


def check2(force_ol=None):
    ok = True
    for u, ol in PTS:
        ol = ol if force_ol is None else force_ol
        bracket = 2 * (1 - ol) * u ** 3 + 3 * ol * u ** 2 - ol
        quotient_rule = (3 * u ** 2 - 1) * e0sq(u, ol) - (u ** 3 - u) * 3 * (1 - ol) * u ** 2
        ok &= quotient_rule == bracket
        ok &= 2 * (1 - ol) + 3 * ol - ol == 2
        ok &= 6 * (1 - ol) * u ** 2 + 6 * ol * u > 0
        ok &= (1 - ol) * bracket / e0sq(u, ol) ** 2 > 0
    return ok


def check3(swap=False):
    ok = True
    ks = ((Fr(0), Fr(1, 10)), (Fr(1, 10), Fr(1, 3)), (Fr(1, 3), Fr(4)))
    gs = ((Fr(0), Fr(1, 7)), (Fr(1, 5), Fr(2, 3)), (Fr(2, 3), Fr(9, 2)))
    for k1, k2 in ks:
        if swap:
            k1, k2 = k2, k1
        for g1, g2 in gs:
            diff = (1 + k2 * g2) / (1 + k1 * g2) - (1 + k2 * g1) / (1 + k1 * g1)
            ok &= diff == (k2 - k1) * (g2 - g1) / ((1 + k1 * g1) * (1 + k1 * g2))
            ok &= diff > 0
    return ok


def check4(sign=-1):
    ok = True
    for u, ol in PTS:
        for s2 in S2S:
            kern = (u ** 3 + sign * s2 * u) / (1 - s2)
            ok &= e2(u, ol, s2) == 1 + (1 - ol) * (kern - 1)
            ok &= (1 + sign * s2) / (1 - s2) == 1
            ok &= kern - 1 >= 0 and (3 * u ** 2 + sign * s2) / (1 - s2) > 0
    return ok


def check5(b1_sign=-1):
    ok = True
    for u, ol in PTS:
        z = u - 1
        for s2 in S2S:
            alpha = (1 - ol) / (1 - s2)
            beta = alpha * s2
            b1, b2, b3 = 3 * alpha + b1_sign * beta, 3 * alpha, alpha
            ok &= e2(u, ol, s2) == 1 + alpha * ((1 + z) ** 3 - 1) - beta * z == 1 + b1 * z + b2 * z ** 2 + b3 * z ** 3
            ok &= 3 * (1 - b1 / b2) == s2 and 1 - alpha + beta == ol
            if z > 0:
                ok &= beta * z / (alpha * (u ** 3 - 1)) == s2 / (u ** 2 + u + 1) <= s2 / 3
    return ok


def simpson(fn, z, n=NINT):
    h = z / n
    acc = fn(0.0) + fn(z)
    for i in range(1, n):
        acc += (4 if i % 2 else 2) * fn(i * h)
    return acc * h / 3


def efl(z, ol, s0, scale=1.0):
    return scale * math.sqrt(e2(1 + z, ol, s0 * s0))


def fap(z, ol, s0, scale=1.0, n=NINT):
    return efl(z, ol, s0, scale) * simpson(lambda x: 1 / efl(x, ol, s0, scale), z, n)


def check6(s_second=0.2, scale=1.0):
    worst_s = worst_m = 1e9
    for ol in (0.60, 0.685, 0.75):
        for z in ZS:
            v = [fap(z, ol, 0.05 * i) for i in range(20)]
            worst_s = min(worst_s, min(b / a - 1 for a, b in zip(v, v[1:])))
    for s0 in (0.0, 0.1, 0.2, 0.5):
        for z in ZS:
            v = [fap(z, 1 - om, s0) for om in (0.20, 0.25, 0.28, 0.30, 0.315, 0.33, 0.36, 0.40)]
            worst_m = min(worst_m, min(b / a - 1 for a, b in zip(v, v[1:])))
    worst_f = worst_id = 0.0
    floor = 1e9
    for ol in (0.60, 0.685, 0.75):
        for z in ZS:
            f1, f2 = fap(z, ol, 0.0), fap(z, ol, s_second, scale)
            q = lambda x: efl(x, ol, s_second, scale) / efl(x, ol, 0.0)
            form = efl(z, ol, 0.0) * simpson(lambda x: (q(z) / q(x) - 1) / efl(x, ol, 0.0), z)
            worst_f = max(worst_f, abs((f2 - f1) - form) / f1)
            floor = min(floor, (f2 - f1) / f1)
            h = 1e-4
            dfdz = (fap(z + h, ol, 0.2, n=2000) - fap(z - h, ol, 0.2, n=2000)) / (2 * h)
            alpha = (1 - ol) / (1 - 0.04)
            dlne = (3 * alpha * (1 + z) ** 2 - alpha * 0.04) / (2 * efl(z, ol, 0.2) ** 2)
            worst_id = max(worst_id, abs(dfdz - 1 - fap(z, ol, 0.2, n=2000) * dlne))
    gap_ok = True
    zg = [0.05 * i for i in range(61)]
    for ol in (0.60, 0.685, 0.75):
        for s0 in (0.1, 0.2, 0.389, 0.9):
            q = [efl(z, ol, s0) / efl(z, ol, 0.0) for z in zg]
            d = [efl(z, ol, 0.0) * (qq - 1) for z, qq in zip(zg, q)]
            gap_ok &= all(b > a for a, b in zip(q, q[1:])) and all(b > a for a, b in zip(d, d[1:]))
    ok = worst_s > 0 and worst_m > 0 and worst_f < 1e-12 and floor > 1e-6 and worst_id < 1e-6 and gap_ok
    return ok, worst_s, worst_m, floor


def main():
    lines = ["ap_floor_check.py: the Alcock-Paczynski floor of temporal-budget.md, section XI.A"]
    bad = 0

    def report(ok, desc):
        nonlocal bad
        lines.append(f"[{'PASS' if ok else 'FAIL'}] {desc}")
        bad += 0 if ok else 1

    report(check1(), "1 step 1: E_s^2 = E_0^2 [1 + k(s) g(u)] and E_s^2 - E_0^2 = (1 - O_L) s^2 (u^3 - u)/(1 - s^2);"
                     " exact at 40 rational (u, O_L), u in [1, 5], O_L in [0, 0.99], x 6 values of s^2 in [0, 0.81]")
    report(check2(), "2 step 2: the quotient rule gives dg/du = (1 - O_L) [2 (1 - O_L) u^3 + 3 O_L u^2 - O_L]/E_0^4;"
                     " the bracket is 2 at u = 1, its derivative is positive, and dg/du > 0 at every point")
    report(check3(), "3 step 3: R(g2) - R(g1) = (k2 - k1)(g2 - g1)/((1 + k1 g1)(1 + k1 g2)), positive for"
                     " k2 > k1 >= 0 and g2 > g1 >= 0; exact at 9 pairs of pairs")
    report(check4(), "4 the corollary: E^2 = 1 + O_m (K - 1) with K = (u^3 - s0^2 u)/(1 - s0^2), K(1) = 1, K >= 1"
                     " and dK/du = (3u^2 - s0^2)/(1 - s0^2) > 0; exact at the same points")
    report(check5(), "5 the exact form: b1 = 3 alpha - beta, b2 = 3 alpha, b3 = alpha; s0^2 = 3 (1 - b1/b2) and"
                     " O_L = 1 - alpha + beta return the inputs; beta z/(alpha (u^3 - 1)) = s0^2/(u^2 + u + 1) <= s0^2/3")
    ok6, ws, wm, fl = check6()
    report(ok6, "6 floating point, Simpson with 800 intervals: F_AP rises along s0 = 0, 0.05, ..., 0.95"
                f" (O_L = 0.60, 0.685, 0.75; z = 0.1 to 3), smallest relative step {ws:.3g}; and along"
                f" O_m = 0.20, ..., 0.40 (s0 = 0, 0.1, 0.2, 0.5), smallest step {wm:.3g}; step 4's integral form"
                " matches F2 - F1 below 1e-12; dF/dz = 1 + F dlnE/dz below 1e-6; E_s/E_0 and E_0 (E_s/E_0 - 1)"
                " rise on z = 0 to 3")
    lines.append(f"       floor at s0 = 0.2 over s0 = 0: smallest relative gap {fl:.3g} over the 27 (O_L, z) points")
    arms = (
        ("1 with a positive (1+z)^1 coefficient, a wall fluid's sign", lambda: check1(sign=+1)),
        ("2 with O_L = 1, where g vanishes", lambda: check2(force_ol=Fr(1))),
        ("3 with k1 and k2 swapped", lambda: check3(swap=True)),
        ("4 with the kernel's s0^2 term of the wrong sign", lambda: check4(sign=+1)),
        ("5 with b1 = 3 alpha + beta", lambda: check5(b1_sign=+1)),
        ("6 with s0 = 0 against itself at a uniformly larger H, which leaves F_AP unchanged",
         lambda: check6(s_second=0.0, scale=1.1)[0]),
    )
    if bad == 0:
        for desc, fn in arms:
            report(not fn(), f"arm turns its check red: {desc}")
    lines.append("ALL PASS" if bad == 0 else f"{bad} FAILED")
    print("\n".join(lines))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
