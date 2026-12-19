#!/usr/bin/env python3
"""Charged-matter check for The Flat Twist and the Selection of 2I (section IX).

Claim. In free Maxwell theory on a spherical M the vacuum
is |H1|-fold degenerate: tensoring with a flat line bundle maps the flux sectors onto each
other. A charged field breaks that map. In the sector of a linear character chi of Gamma it
is a section of the flat line bundle L_chi, and its zero-point energy depends on chi. This
computes that dependence for two charged fields on R x S^3/Gamma, radius R = 1, Gamma acting
by left translation, with m_a(chi) the multiplicity of chi in V_a|Gamma (V_a = Sym^a C^2)
and n = a + 1:

  scalar   conformally coupled complex scalar: frequency n, with n m_a(chi) modes, so
             E_B(chi) = sum_a n^2 m_a(chi)
  fermion  massless two-component fermion, spinors framed by left-invariant fields, which
           Gamma preserves: L^2(S^3, C^2) = sum_a V_a (x) (V_{a+1} + V_{a-1}), Gamma acting
           on V_a, with |eigenvalue| a + 3/2 on V_{a+1} and a + 1/2 on V_{a-1}, so
             E_F(chi) = -(1/2) sum_a m_a(chi) [(a+2)(a+3/2) + a(a+1/2)]
           (the |eigenvalue| assignment is forced by the S^3 multiplicities; C5 checks it).
           A charged Dirac field, which avoids the gauge anomaly of a single charged
           two-component field, is two such halves and has twice E_F.

Only differences between sectors enter C1 to C4. The identity element carries every
divergence, with the same weight 1/|Gamma| in each sector, so it cancels. Each difference is
computed two independent ways, over gamma != 1 with eigenvalues exp(+-i theta):
  closed  Abel sums in closed form,
            sum_n n^2 sin(n theta)/sin(theta) = -1/(8 sin^4(theta/2)),
            sum_n     sin(n theta)/sin(theta) =  1/(4 sin^2(theta/2)),
          continuous at theta = pi (gamma = -I), where the terms are (-1)^(n-1) n^3 and
          (-1)^(n-1) n
  zeta    Hurwitz zeta on the periodic coefficients, zeta(-k, x) = -B_(k+1)(x)/(k+1)

Together they give, per complex scalar and per two-component fermion,
  E_B(chi) - E_B(1) =  (1/(8|Gamma|)) sum_{gamma != 1} (1 - Re chi(gamma)) / sin^4(theta/2)
  E_F(chi) - E_F(1) = -(1/(8|Gamma|)) sum_{gamma != 1} (1 - Re chi(gamma)) cos^2(theta/2) / sin^4(theta/2)

Checks:
  C1  closed and zeta agree, for every group and sector
  C2  scalar: E_B(chi) > E_B(1) for every nontrivial chi, so the untwisted sector is the
      unique minimum
  C3  fermion: E_F(chi) < E_F(1) for every nontrivial chi, except on RP^3 (Gamma = Z2),
      where the two sectors tie
  C4  E(chi) = E(conj chi) for both fields, with no imaginary part (the closed forms see chi
      only through Re chi)
  C5  S^3 anchors: the scalar sum is zeta(-3) = 1/120, so 1/240 per real field; the fermion
      bookkeeping reproduces the S^3 Dirac multiplicities 2(k+1)(k+2) at |eigenvalue| k + 3/2,
      whose zero-point energy is 17/960

Usage:   python3 -I -B flat_twist_casimir.py   (from this folder, or give its path)
Planted defects (run by the builder; no need to rerun):   ... --arms
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flat_twist_table as cp  # noqa: E402  (the table's own groups and character tables)

TOL = 1e-9


def bern(k, x):
    return {1: x - 0.5, 2: x * x - x + 1 / 6, 3: x ** 3 - 1.5 * x * x + 0.5 * x,
            4: x ** 4 - 2 * x ** 3 + x * x - 1 / 30}[k]


def hz(k, x):
    """Hurwitz zeta(-k, x)."""
    return -bern(k + 1, x) / (k + 1)


def angle_order(g):
    theta = math.acos(max(-1.0, min(1.0, np.trace(g).real / 2)))
    m, q = g.copy(), 1
    while np.max(np.abs(m - np.eye(2))) > 1e-8:
        m, q = m @ g, q + 1
    return theta, q


def closed(theta, defects):
    """(sum n^2 c(n), sum c(n)) for c(n) = sin(n theta)/sin(theta), Abel-summed."""
    if "no-minus-I" in defects and abs(theta - math.pi) < 1e-9:
        return 0.0, 0.0
    s2 = math.sin(theta / 2) ** 2
    return -1 / (8 * s2 * s2), 1 / (4 * s2)


def zeta(theta, q):
    """The same two sums by Hurwitz zeta on the periodic coefficients."""
    if abs(theta - math.pi) < 1e-9:  # c(n) = (-1)^(n-1) n: period 2 on n^(j+1)
        return (sum((-1) ** (r - 1) * 2 ** 3 * hz(3, r / 2) for r in (1, 2)),
                sum((-1) ** (r - 1) * 2 * hz(1, r / 2) for r in (1, 2)))
    c = [math.sin(r * theta) / math.sin(theta) for r in range(1, q + 1)]
    return (sum(c[r - 1] * q ** 2 * hz(2, r / q) for r in range(1, q + 1)),
            sum(c[r - 1] * hz(0, r / q) for r in range(1, q + 1)))


def pairing(defects):
    """|eigenvalue| offsets on V_{a+1} and V_{a-1}; the fermion weight is 2n^2 + beta."""
    up, down = (0.5, 1.5) if "pairing" in defects else (1.5, 0.5)
    u, d = up - 1, down - 1
    assert abs(u + d) < 1e-12  # (n+1)(n+u) + (n-1)(n+d) has no linear term
    return up, down, u - d


def sectors(G, T, defects):
    """Per nontrivial linear character: (dE_B, dE_F) by the closed form and by zeta."""
    n, (_, _, beta) = T["n"], pairing(defects)
    data = []
    for c, rep in enumerate(T["reps"]):
        theta, q = angle_order(G[rep])
        if theta > 1e-9:  # the identity is common to every sector
            data.append((T["sizes"][c], c, closed(theta, defects), zeta(theta, q)))
    fsign = 1.0 if "fermion-sign" in defects else -1.0
    out = []
    for ch, d in zip(T["chars"], T["degs"]):
        if d != 1 or np.max(np.abs(ch - 1)) < 1e-6:
            continue
        s = dict(ch=ch, real=bool(np.max(np.abs(ch.imag)) < 1e-6), order=cp.char_order(ch))
        for label, k in (("closed", 2), ("zeta", 3)):
            sb = sum(e[0] * (np.conj(ch[e[1]]) - 1) * e[k][0] for e in data) / n
            sf = sum(e[0] * (np.conj(ch[e[1]]) - 1) * (2 * e[k][0] + beta * e[k][1]) for e in data) / n
            s[label] = (sb, fsign * sf / 2)
        out.append(s)
    return out


def anchors(defects):
    up, down, _ = pairing(defects)
    A, mult = 60, {}
    for a in range(A + 1):
        for off, dim in ((up, a + 2), (down, a)):
            if dim:
                mult[a + off] = mult.get(a + off, 0) + (a + 1) * dim  # m_a = a + 1 on S^3
    want = {k + 1.5: 2 * (k + 1) * (k + 2) for k in range(A - 1)}
    low = {lam: m for lam, m in mult.items() if lam <= A - 0.5}
    mult_ok = low == want
    e_scalar = hz(3, 1.0)                        # sum n^3 = zeta(-3)
    e_fermion = -(hz(3, 1.5) - hz(1, 1.5) / 4)   # -(1/2) sum 2(m^2 - 1/4) m, m = k + 3/2
    return e_scalar, mult_ok, e_fermion


def run(defects=(), out=print):
    fails, worst = set(), 0.0
    out(f"{'group':6s} {'space':8s} {'|H1|':>4s}  {'scalar: least dE':>16s}  "
        f"{'fermion: least dE':>17s}  fermion ground sector(s)")
    for gid, name, gens, order in cp.groups():
        G = cp.close(gens)
        T = cp.characters(G)
        secs = sectors(G, T, defects)
        for s in secs:
            (bc, fc), (bz, fz) = s["closed"], s["zeta"]
            worst = max(worst, abs(bc - bz), abs(fc - fz))
            if abs(bc - bz) > TOL or abs(fc - fz) > TOL:
                fails.add("C1")
            if abs(bc.imag) > TOL or abs(fc.imag) > TOL:
                fails.add("C4")
            if not bc.real > TOL:
                fails.add("C2")
            if (abs(fc.real) > TOL) if gid == "Z2" else not (fc.real < -TOL):
                fails.add("C3")
            mates = [t for t in secs if np.max(np.abs(t["ch"] - np.conj(s["ch"]))) < 1e-6]
            if len(mates) != 1 or max(abs(mates[0]["closed"][i] - s["closed"][i]) for i in (0, 1)) > TOL:
                fails.add("C4")
        if not secs:
            out(f"{gid:6s} {name:8s} {1:4d}  no twisted sector")
            continue
        fvals = [(0.0, None)] + [(s["closed"][1].real, s) for s in secs]
        fmin = min(v for v, _ in fvals)
        ground = [s for v, s in fvals if abs(v - fmin) < 1e-9]
        words = ["untwisted" if s is None else f"order {s['order']}{'' if s['real'] else ' (complex)'}"
                 for s in ground]
        out(f"{gid:6s} {name:8s} {1 + len(secs):4d}  {min(s['closed'][0].real for s in secs):+16.6f}  "
            f"{fmin:+17.6f}  {len(ground)}: {', '.join(words)}")
    e_s, mult_ok, e_f = anchors(defects)
    c5 = abs(e_s - 1 / 120) < TOL and mult_ok and abs(e_f - 17 / 960) < TOL
    if not c5:
        fails.add("C5")
    yes = lambda c: "ok" if c not in fails else "FAIL"
    out("")
    out(f"C1 closed form and Hurwitz zeta agree for every group and sector: {yes('C1')}  "
        f"(largest difference {worst:.1e})")
    out(f"C2 scalar: the untwisted sector is strictly lowest on every row: {yes('C2')}")
    out(f"C3 fermion: every twisted sector strictly lower, the two tied on RP^3: {yes('C3')}")
    out(f"C4 conjugate sectors equal, no imaginary part: {yes('C4')}")
    out(f"C5 S^3 anchors: scalar {e_s:.9f} (1/120); fermion multiplicities "
        f"{'match' if mult_ok else 'DO NOT MATCH'} 2(k+1)(k+2); fermion energy {e_f:.9f} (17/960 = "
        f"{17 / 960:.9f}): {yes('C5')}")
    out("")
    out("5 of 5 checks ok" if not fails else f"FAILED: {', '.join(sorted(fails))}")
    return sorted(fails)


ARMS = [  # (planted defect, the check that must go red, the reason)
    ("no-minus-I", "C1", "the -I term dropped from the closed form"),
    ("fermion-sign", "C3", "the fermion zero-point energy given the scalar's sign"),
    ("pairing", "C5", "the fermion |eigenvalue|s swapped between V_{a+1} and V_{a-1}"),
]

if __name__ == "__main__":
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
    if "--arms" in sys.argv:
        bad = 0
        for d, target, why in ARMS:
            fails = run((d,), out=lambda *a, **k: None)
            hit = target in fails
            bad += not hit
            print(f"arm {d:13s} {'RED as planned' if hit else 'GREEN: DEFECT NOT CAUGHT'}  "
                  f"({target}; {why}){'' if hit else '  fails seen: ' + ', '.join(fails)}")
        print(f"{len(ARMS) - bad} of {len(ARMS)} arms red for their named reason")
        sys.exit(1 if bad else 0)
    sys.exit(1 if run() else 0)
