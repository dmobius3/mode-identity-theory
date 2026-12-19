#!/usr/bin/env python3
"""Table check for The Flat Twist and the Selection of 2I (sections III and IV).

For every finite subgroup Gamma of SU(2) up to the listed orders, acting by left
translation (the homogeneous spherical space forms S^3/Gamma), this recomputes from
characters computed numerically (Burnside-Dixon), not from tables:

  h1      |H_1| = number of linear characters; exp = exponent of H_1
  spin    spin structures = |Hom(H_1, Z_2)| = number of real linear characters
  spinc   spin^c structures = flat U(1) connections = line bundles = |H_1|, set from
          the dictionary (the page's section II, items 1 to 3), not computed separately
  SU(2)   flat SU(2) connections up to conjugacy:
            red_su2  reducible chi + conj(chi) with chi real (stabilizer SU(2))
            red_u1   reducible chi + conj(chi) with chi not real (stabilizer U(1))
            irr      two-dimensional irreducibles of determinant one
  -I      whether -I lies in Gamma; sign: whether some linear character sends -I to -1
  levels  for each nontrivial linear character chi, the first a with chi inside
          V_a|Gamma (V_a = Sym^a C^2): a charged scalar in that twisted sector has
          first eigenvalue a(a+2)/R^2

It compares each row with hand predictions written below (not frozen from a run),
then checks six selection statements S1 to S6.

Usage:   python3 -I -B flat_twist_table.py   (from this folder, or give its path)
Planted defects (run by the builder; no need to rerun):   ... --arms
"""
import math
import sys

import numpy as np


def q2m(a, b, c, d):
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]], dtype=complex)


def key(m):
    v = np.concatenate([m.real.ravel(), m.imag.ravel()])
    return tuple((np.round(v, 6) + 0.0).tolist())


def close(gens):
    eye = np.eye(2, dtype=complex)
    elems, frontier = {key(eye): eye}, [eye]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = g @ s
                k = key(h)
                if k not in elems:
                    elems[k] = h
                    new.append(h)
        frontier = new
    return list(elems.values())


def characters(G):
    n = len(G)
    idx = {key(g): i for i, g in enumerate(G)}
    mul = np.array([[idx[key(g @ h)] for h in G] for g in G])
    e = idx[key(np.eye(2, dtype=complex))]
    inv = [int(np.where(mul[i] == e)[0][0]) for i in range(n)]
    cls_of, classes = [-1] * n, []
    for i in range(n):
        if cls_of[i] < 0:
            c = sorted({int(mul[mul[h, i], inv[h]]) for h in range(n)})
            for x in c:
                cls_of[x] = len(classes)
            classes.append(c)
    r = len(classes)
    reps = [c[0] for c in classes]
    a = np.zeros((r, r, r))
    for j in range(r):
        for x in classes[j]:
            for i in range(r):
                for y in classes[i]:
                    z = mul[x, y]
                    if z == reps[cls_of[z]]:
                        a[j, i, cls_of[z]] += 1
    B = np.tensordot(np.random.default_rng(7).normal(size=r), a, axes=(0, 0))
    _, vecs = np.linalg.eig(B)
    sizes = np.array([len(c) for c in classes], dtype=float)
    ce = cls_of[e]
    chars = []
    for t in range(r):
        u = vecs[:, t] / vecs[ce, t]
        chars.append(math.sqrt(n / np.sum(np.abs(u) ** 2 / sizes)) * u / sizes)
    degs = [int(round(ch[ce].real)) for ch in chars]
    assert sum(d * d for d in degs) == n and len(chars) == r, "character table incomplete"
    sq = [cls_of[mul[reps[i], reps[i]]] for i in range(r)]
    m = idx.get(key(-np.eye(2, dtype=complex)))
    return dict(n=n, reps=reps, sizes=sizes, chars=chars, degs=degs, sq=sq,
                cls_mI=(cls_of[m] if m is not None else None))


def char_order(ch):
    for k in range(1, 241):
        if np.max(np.abs(ch ** k - 1)) < 1e-6:
            return k
    raise ValueError("order not found")


def va_char(g, a):
    lam = np.linalg.eigvals(g)
    return sum(lam[0] ** (a - k) * lam[1] ** k for k in range(a + 1))


def row(gens, order, defects=()):
    G = close(gens)
    if len(G) != order:
        return {"order": len(G)}
    T = characters(G)
    chars, degs, sizes, n = T["chars"], T["degs"], T["sizes"], T["n"]
    lin = [ch for ch, d in zip(chars, degs) if d == 1]
    real = [ch for ch in lin if np.max(np.abs(ch.imag)) < 1e-6]
    h1 = len(lin)
    pairs = (h1 - len(real)) // 2
    if "stabilizer" in defects:
        red_su2, red_u1 = 1, (len(real) - 1) + pairs
    else:
        red_su2, red_u1 = len(real), pairs
    irr = 0
    for ch, d in zip(chars, degs):
        if d == 2:
            det = (ch ** 2 - ch[T["sq"]]) / 2
            if "det-test" in defects or np.max(np.abs(det - 1)) < 1e-6:
                irr += 1
    minus_I = T["cls_mI"] is not None
    sign = bool(minus_I and any(abs(ch[T["cls_mI"]] + 1) < 1e-6 for ch in lin))
    shift = 1 if "level" in defects else 0
    levels = []
    for ch in lin:
        if np.max(np.abs(ch - 1)) < 1e-6:
            continue
        for a in range(40):
            vals = np.array([va_char(G[i], a + shift) for i in T["reps"]])
            if abs(np.sum(sizes * np.conj(ch) * vals) / n) > 0.5:
                levels.append(a)
                break
        else:
            levels.append(None)
    return dict(order=n, h1=h1, exp=max(char_order(ch) for ch in lin),
                spin=(h1 if "spin-count" in defects else len(real)), spinc=h1, flat_u1=h1,
                red_su2=red_su2, red_u1=red_u1, irr=irr, total=red_su2 + red_u1 + irr,
                minus_I=minus_I, sign=sign, levels=sorted(levels))


PHI = (1 + 5 ** 0.5) / 2


def groups(defects=()):
    out = []
    for n in range(1, 13):
        z = np.exp(2j * np.pi / n)
        out.append((f"Z{n}", "S^3" if n == 1 else f"L({n},1)", [np.diag([z, z.conjugate()])], n))
    for n in range(2, 11):
        z = np.exp(1j * np.pi / n)
        out.append((f"Dic{n}", "prism", [np.diag([z, z.conjugate()]), q2m(0, 0, 1, 0)], 4 * n))
    g = q2m(2 ** -0.5, 2 ** -0.5, 0, 0) if "generator" in defects else q2m(0, 1, 0, 0)
    out.append(("2T", "S^3/2T", [q2m(.5, .5, .5, .5), g], 24))
    out.append(("2O", "S^3/2O", [q2m(.5, .5, .5, .5), q2m(2 ** -0.5, 2 ** -0.5, 0, 0)], 48))
    out.append(("2I", "S^3/2I", [q2m(.5, .5, .5, .5), q2m(PHI / 2, 1 / (2 * PHI), .5, 0)], 120))
    return out


def expected():
    """Hand predictions (the page's section III), not values frozen from a run."""
    E = {}
    for n in range(1, 13):
        real = 1 if n % 2 else 2
        E[f"Z{n}"] = dict(order=n, h1=n, exp=n, spin=real, spinc=n, flat_u1=n, red_su2=real,
                          red_u1=(n - real) // 2, irr=0, total=n // 2 + 1, minus_I=(n % 2 == 0),
                          sign=(n % 2 == 0), levels=sorted(min(j, n - j) for j in range(1, n)))
    for n in range(2, 11):
        even = n % 2 == 0
        E[f"Dic{n}"] = dict(order=4 * n, h1=4, exp=(2 if even else 4), spin=(4 if even else 2), spinc=4,
                            flat_u1=4, red_su2=(4 if even else 2), red_u1=(0 if even else 1), irr=n // 2,
                            total=((4 + n // 2) if even else (3 + (n - 1) // 2)), minus_I=True,
                            sign=(not even), levels=[2, n, n])
    E["2T"] = dict(order=24, h1=3, exp=3, spin=1, spinc=3, flat_u1=3, red_su2=1, red_u1=1, irr=1,
                   total=3, minus_I=True, sign=False, levels=[4, 4])
    E["2O"] = dict(order=48, h1=2, exp=2, spin=2, spinc=2, flat_u1=2, red_su2=2, red_u1=0, irr=2,
                   total=4, minus_I=True, sign=False, levels=[6])
    E["2I"] = dict(order=120, h1=1, exp=1, spin=1, spinc=1, flat_u1=1, red_su2=1, red_u1=0, irr=2,
                   total=3, minus_I=True, sign=False, levels=[])
    return E


def run(defects=(), out=print):
    E = expected()
    if "expected-total" in defects:
        E["2I"]["total"] = 4
    fails, rows = [], {}
    out(f"{'group':6s} {'space':8s} {'|G|':>4s} {'|H1|':>4s} {'exp':>3s} {'spin':>4s} {'spinc':>5s} "
        f"{'redSU2':>6s} {'redU1':>5s} {'irr':>3s} {'total':>5s} {'-I':>3s} {'sign':>4s}  "
        f"{'levels':14s} check")
    for gid, name, gens, order in groups(defects):
        r = row(gens, order, defects)
        rows[gid] = r
        bad = [k for k in E[gid] if r.get(k) != E[gid][k]]
        fails += [f"{gid}:{k}" for k in bad]
        if "h1" in r:
            yn = lambda b: "yes" if b else "no"
            out(f"{gid:6s} {name:8s} {r['order']:4d} {r['h1']:4d} {r['exp']:3d} {r['spin']:4d} {r['spinc']:5d} "
                f"{r['red_su2']:6d} {r['red_u1']:5d} {r['irr']:3d} {r['total']:5d} {yn(r['minus_I']):>3s} "
                f"{yn(r['sign']):>4s}  {str(r['levels']):14s} "
                + ("ok" if not bad else "FAIL " + "; ".join(f"{k}: expected {E[gid][k]}, got {r.get(k)}" for k in bad)))
        else:
            out(f"{gid:6s} {name:8s} FAIL order: expected {order}, got {r['order']}")
    valid = {g: r for g, r in rows.items() if "h1" in r}

    def S(label, got, want):
        ok = got == want
        if not ok:
            fails.append(label.split()[0])
        out(f"{label}: {'ok' if ok else 'FAIL'}  {sorted(got)}" + ("" if ok else f"  (expected {sorted(want)})"))

    out("")
    S("S1 exactly three flat SU(2) connections",
      {g for g, r in valid.items() if r["total"] == 3}, {"Z4", "Z5", "2T", "2I"})
    cond = (lambda r: r["spin"] == 1) if "selection" in defects else (lambda r: r["h1"] == 1)
    S("S2 H1 = 0 and Gamma nontrivial", {g for g, r in valid.items() if cond(r) and r["order"] > 1}, {"2I"})
    S("S3 rows where H1 = 0 and 'no nontrivial reducible flat SU(2) connection' disagree",
      {g for g, r in valid.items() if (r["h1"] == 1) != (r["red_su2"] + r["red_u1"] == 1)}, set())
    S("S4 unique spin structure", {g for g, r in valid.items() if r["spin"] == 1},
      {"Z1", "Z3", "Z5", "Z7", "Z9", "Z11", "2T", "2I"})
    S("S5 -I in Gamma and no linear character sends -I to -1",
      {g for g, r in valid.items() if r["minus_I"] and not r["sign"]},
      {"Dic2", "Dic4", "Dic6", "Dic8", "Dic10", "2T", "2O", "2I"})
    S("S6 three flat SU(2) connections, -I in Gamma, no linear character sends -I to -1",
      {g for g, r in valid.items() if r["total"] == 3 and r["minus_I"] and not r["sign"]}, {"2T", "2I"})
    out("")
    out(f"{len(groups()) + 6 - len(fails)} of {len(groups()) + 6} checks ok" if not fails
        else f"FAILED: {', '.join(fails)}")
    return fails


ARMS = [  # (planted defect, the check that must go red, the reason)
    ("expected-total", "2I:total", "a wrong hand prediction for 2I's total"),
    ("generator", "2T:order", "2T's second generator swapped for (1+i)/sqrt2, which generates 2O"),
    ("det-test", "2T:irr", "the determinant-one filter dropped, so complex 2-dim irreducibles count"),
    ("spin-count", "Z3:spin", "spin structures counted as |H1| instead of real characters"),
    ("stabilizer", "Z4:red_su2", "every nontrivial reducible connection given stabilizer U(1)"),
    ("level", "Z2:levels", "V_{a+1}'s character used in place of V_a's"),
    ("selection", "S2", "S2 tested with one spin structure instead of H1 = 0"),
]

if __name__ == "__main__":
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
    if "--arms" in sys.argv:
        bad = 0
        for d, target, why in ARMS:
            fails = run((d,), out=lambda *a, **k: None)
            hit = target in fails
            bad += not hit
            print(f"arm {d:15s} {'RED as planned' if hit else 'GREEN: DEFECT NOT CAUGHT'}  "
                  f"({target}; {why}){'' if hit else '  fails seen: ' + ', '.join(fails)}")
        print(f"{len(ARMS) - bad} of {len(ARMS)} arms red for their named reason")
        sys.exit(1 if bad else 0)
    sys.exit(1 if run() else 0)
