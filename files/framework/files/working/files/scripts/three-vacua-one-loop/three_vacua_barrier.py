"""How weak the coupling must be for the trivial vacuum and Q to be separate: three-vacua-one-loop.md, sections V and
VII (checks Y13 to Y16; three_vacua_energy.py holds Y1 to Y6 and three_vacua_degeneracy.py Y7 to Y12).

Setting as three-vacua-one-loop.md: pure SU(2) Yang-Mills on R x S^3/2I, radius R, E = (1/(2 g^2)) sum_a int |F^a|^2,
instanton action 8 pi^2/g^2. The left-invariant forms th^i (g^-1 dg = sum_i t_i th^i, t_i = i sigma_i) descend to
S^3/2I, so A = sum M_ai t_a th^i, with M a constant real 3 x 3 matrix, is a connection there: the homogeneous fields.
M = lam * 1 is the path of section V. K = 2 pi^2/(5 g^2 R), and S = pi^2/(15 g^2) is the action of the parent page's
instanton along the path.

Checks:
  Y13  from the curvature, for a general M: E(M) = (K/3) |M - cof M|^2; on the path it is K lam^2 (1 - lam)^2; the top is
       pi^2/(40 g^2 R) = (3 S/8)(1/R), with 1/R the zero-point energy of the path's mode at either end. On S^3 the
       potential is in print: P. van Baal and N. D. Hari Dass, Nucl. Phys. B 385 (1992) 185, eq. (64), with c = -2M
  Y14  the lowest pass from 0 to 1 in the family, and the critical points of E(M). E depends on the singular values, so
       take M = diag(x_1, x_2, x_3) with signs, y_i = x_i^2, s = y_1 + y_2 + y_3 and p = x_1 x_2 x_3.
       The pass, by hand: |cof M|^2 = y_1 y_2 + y_2 y_3 + y_3 y_1 <= |M|^4/3. Every path from 0 to 1 crosses
       |M| = sqrt(3)/2, where |M - cof M| >= |M| - |M|^2/sqrt(3) = sqrt(3)/4, so E >= K/16, which is E at M = 1/2, the
       top of the path. The critical points, by hand: x_i dE/dx_i is proportional to y_i (1 + s - y_i) - 3p, and the
       difference of two of these is (y_i - y_j)(1 + y_k), so all y_i are equal; then |x| = 0, 1/2 or 1, with p > 0
       unless x = 0. So up to rotations M is 0, 1/2 or 1. The identities are checked symbolically, and Newton's method
       from 400 random starts finds no other point. The squared frequencies: 4/R^2 nine times at 0; 4/R^2 once,
       16/R^2 five times and 0 three times (gauge) at 1; one negative, -2/R^2, at 1/2. The counts at 0 and 1 equal
       N_triv(2) = 9, N_Q(2) = 1 and N_Q(4) = 5 of section III, recomputed from the class table of section V
  Y15  one-loop running, 8 pi^2/g^2(1/R) = (22/3) ln(1/(R Lam)): exp(-S) = (R Lam)^(11/180) on S^3/2I. The same count
       gives (R Lam)^(11/3) for the half instanton on RP^3, the power in M. M. Anber, arXiv:2611.21743, eq. (12).
       S = 1 is R Lam = exp(-180/11), about 10^-7
  Y16  the path's mode alone, a double well: H R = -kap d^2/dlam^2 + lam^2 (1 - lam)^2/kap, kap = 5 g^2/(2 pi^2) =
       1/(6 S). Solved on a sinc grid; two grids agree. Anchors: the ground energy is 1 - 2 kap + O(kap^2), by hand in
       second-order perturbation theory, and the splitting tends to 4 sqrt(6 S/pi) exp(-S), the textbook result. Then the
       couplings at which the ground pair's splitting reaches 7/90 and its mean energy reaches the top. They describe one
       mode and are not thresholds of the field theory. The next pair is left out: it joins the partner mode at Q to one
       quantum at the trivial vacuum, which Gauss's law excludes (section II, item 3)
Run: python3 -I -B three_vacua_barrier.py [--arms]
"""
import sys
from fractions import Fraction as F
from math import exp, log, pi, sqrt

import numpy as np
import sympy as sp

PHI = (1 + sqrt(5)) / 2
CLASSES = [(1, 2.0), (12, PHI), (20, 1.0), (12, 1 / PHI), (30, 0.0), (12, -1 / PHI), (20, -1.0), (12, -PHI), (1, -2.0)]


def multiplicity(level, chi):
    """N(m) = (m - 1)<V_m, ad> + (m + 1)<V_(m-2), ad>, from the class table of 2I."""
    def u(j, t):
        a, b = 0.0, 1.0
        for _ in range(j):
            a, b = b, t * b - a
        return b
    def inner(j):
        return sum(n * u(j, t) * chi(t) for n, t in CLASSES) / 120
    return round((level - 1) * inner(level) + (level + 1) * inner(level - 2), 9)


def energy(M, defect):
    """|M - cof M|^2-type energy density from F = dA + A^A, in units of K/3."""
    eps = sp.LeviCivita
    q = 2 if defect == "quadratic" else 1
    total = 0
    for b, c in ((0, 1), (1, 2), (2, 0)):
        for a in range(3):
            d = sum(M[a, i] * 2 * eps(b, c, i) for i in range(3))                       # d th^i = eps_ibc th^b th^c
            w = -2 * q * sum(M[m, b] * M[n, c] * eps(m, n, a) for m in range(3) for n in range(3))  # [t_m, t_n]
            total += (2 * (d + w)) ** 2                                                 # F^a in the basis t_a/2
    return sp.expand(total / 16)     # (1/2g^2)(2 pi^2/120) * 16 = K/3


def well(kap, n, defect):
    pad = 8 * sqrt(kap)
    x = np.linspace(-pad, 1 + pad, n)
    h = x[1] - x[0]
    d = np.subtract.outer(np.arange(n), np.arange(n))
    off = np.where(d == 0, 1, d)
    T = np.where(d == 0, pi ** 2 / 3, 2.0 * (-1.0) ** d / off ** 2) / h ** 2
    v = x ** 2 * (1 - x) ** 2 / kap * (2 if defect == "well" else 1)
    return np.linalg.eigvalsh(kap * T + np.diag(v))[:2]


def crossing(fn, lo, hi):
    up = fn(lo) > 0
    for _ in range(34):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (fn(mid) > 0) == up else (lo, mid)
    return (lo + hi) / 2


def run(defect=None, out=print):
    flag = {}
    # Y13
    M = sp.Matrix(3, 3, sp.symbols("m0:9", real=True))
    W = energy(M, defect)
    target = sp.expand(sum(e ** 2 for e in (M - M.cofactor_matrix())))
    lam = sp.symbols("lam", real=True)
    on = lambda D: {M[i, j]: (D[i] if i == j else 0) for i in range(3) for j in range(3)}
    path = sp.factor(W.subs(on([lam] * 3)) / 3)
    top = path.subs(lam, sp.Rational(1, 2))
    g2 = sp.symbols("g2", positive=True)
    K, S = 2 * sp.pi ** 2 / (5 * g2), sp.pi ** 2 / (15 * g2)
    flag["Y13"] = (sp.expand(W - target) == 0 and sp.expand(path - lam ** 2 * (1 - lam) ** 2) == 0
                   and sp.simplify(K * top - 3 * S / 8) == 0 and sp.simplify(K * top - sp.pi ** 2 / (40 * g2)) == 0)
    out(f"Y13 E(M) = (K/3)|M - cof M|^2: {sp.expand(W - target) == 0}; path E/K = {path}; top = {sp.simplify(K * top)}/R "
        f"= (3/8) S/R")

    # Y14
    x = sp.symbols("x1:4", real=True)
    D = W.subs(on(x))
    y, s, p = [v ** 2 for v in x], sum(v ** 2 for v in x), x[0] * x[1] * x[2]
    lhs = [sp.expand(x[i] * sp.diff(D, x[i]) / 2) for i in range(3)]
    ident = all(sp.expand(lhs[i] - (y[i] * (1 + s - y[i]) - 3 * p)) == 0 for i in range(3))
    diff = all(sp.expand(lhs[i] - lhs[j] - (y[i] - y[j]) * (1 + y[k])) == 0 for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
    a = sp.symbols("a", positive=True)
    plus, minus = (sp.solve(a ** 2 * (1 + 2 * a ** 2) - 3 * sg * a ** 3, a) for sg in (1, -1))
    grad = sp.lambdify(x, [sp.diff(D, v) for v in x], "numpy")
    jac = sp.lambdify(x, sp.hessian(D, x), "numpy")
    rng, found, lost = np.random.default_rng(5), set(), 0
    for _ in range(400):
        z = rng.uniform(-2, 2, 3)
        for _ in range(100):
            z = z - np.linalg.lstsq(np.array(jac(*z), float), np.array(grad(*z), float), rcond=None)[0]
            if not np.abs(z).max() < 1e6:
                break
        if np.abs(z).max() < 1e6 and np.abs(np.array(grad(*z), float)).max() < 1e-10:
            found.add(tuple(float(round(v, 6)) + 0.0 for v in z))
        else:
            lost += 1
    cof2 = sp.expand(sum(e ** 2 for e in M.cofactor_matrix()))
    e2 = sp.expand((sum(e ** 2 for e in M) ** 2 - sum(e ** 2 for e in M.T * M)) / 2)              # the general M
    squares = sp.expand(s ** 2 - 3 * (y[0] * y[1] + y[1] * y[2] + y[2] * y[0])
                        - ((y[0] - y[1]) ** 2 + (y[1] - y[2]) ** 2 + (y[2] - y[0]) ** 2) / 2) == 0
    u = rng.normal(size=(3, 100000))
    u *= sqrt(3) / 2 / np.linalg.norm(u, axis=0)
    low = float(sp.lambdify(x, D, "numpy")(*u).min())                                             # on |M| = sqrt(3)/2
    bound = (sp.expand(cof2 - e2) == 0 and squares and D.subs(dict(zip(x, [sp.Rational(1, 2)] * 3))) == sp.Rational(3, 16)
             and 3 / 16 - 1e-9 < low < 3 / 16 + 1e-3)
    want = {(0.0, 0.0, 0.0)} | {(r * i, r * j, r * i * j) for r in (0.5, 1.0) for i in (1, -1) for j in (1, -1)}
    hess = sp.hessian(W, list(M))
    # kinetic term (K R^2/12) sum Mdot^2, so omega^2 R^2 = 2 * (eigenvalue of the Hessian of |M - cof M|^2)
    freq = {r: {int(2 * k): v for k, v in hess.subs(on([r] * 3)).eigenvals().items()} for r in (0, sp.Rational(1, 2), 1)}
    n_triv = multiplicity(2, lambda t: 3.0)
    n_q = [multiplicity(m, lambda t: t * t - 1) for m in (2, 4)]
    flag["Y14"] = (bound and ident and diff and sorted(plus) == [sp.Rational(1, 2), 1] and minus == [] and found == want
                   and freq[0] == {4: 9} and freq[1] == {4: 1, 16: 5, 0: 3} and freq[sp.Rational(1, 2)] == {-2: 1, 10: 5, 0: 3}
                   and n_triv == 9 and n_q == [1, 5])
    out(f"Y14 lowest pass: E >= K/16 on |M| = sqrt(3)/2, with equality at M = 1/2: {bound}")
    out(f"   critical points: identities: {ident and diff}; |x| for p > 0: {sorted(plus)}, p < 0: {minus}; Newton: {len(found)} points, "
        f"as predicted: {found == want} ({lost} of 400 starts not converged)")
    out("   omega^2 R^2, with multiplicity: " + "; ".join(f"M = {r}: {freq[r]}" for r in freq)
        + f"; N_triv(2) = {n_triv:.0f}, N_Q(2), N_Q(4) = {n_q[0]:.0f}, {n_q[1]:.0f}")
    out("   zero-point energy of the homogeneous modes alone: 9/R at the trivial vacuum, 1/R + 5(2/R) = 11/R at Q")

    # Y15
    b0 = F(11, 3) if defect == "beta" else F(22, 3)
    charge = F(1, 60) if defect == "charge" else F(1, 120)
    power = {"S3": b0, "RP3": b0 * F(1, 2), "2I": b0 * charge}      # exp(-Q 8 pi^2/g^2) = (R Lam)^(Q b0)
    flag["Y15"] = power["2I"] == F(11, 180) and power["RP3"] == F(11, 3)
    one = -float(1 / power["2I"]) / log(10)                         # log10(R Lam) at S = 1
    flag["Y15"] = flag["Y15"] and round(one) == -7
    dec = lambda c: -8 * pi ** 2 / c / float(b0) / log(10)           # log10(R Lam) at g^2(1/R) = c
    out(f"Y15 exp(-S) = (R Lam)^({power['2I']}) on S^3/2I, ({power['RP3']}) on RP^3, ({power['S3']}) on S^3; "
        f"each factor of ten in exp(-S) is 10^{float(1 / power['2I']):.2f} in R Lam; S = 1 is R Lam = 10^{one:.2f}")

    # Y16
    k1, k2 = 0.004, 0.015
    e1, e2 = well(k1, 220, defect), well(k2, 220, defect)
    series = (e1[0] - 1) / k1                                        # -2 - 9 kap - ...
    ratio = (e2[1] - e2[0]) / (4 * sqrt(1 / (pi * k2)) * exp(-1 / (6 * k2)))
    ratio2 = np.diff(well(k2 / 1.5, 220, defect)[:2])[0] / (4 * sqrt(1.5 / (pi * k2)) * exp(-1.5 / (6 * k2)))
    anchors = abs(series + 2) < 0.05 and 0.75 < ratio < ratio2 < 1
    goals = {"splitting of the ground pair = 7/90": lambda k, n: 7 / 90 - np.diff(well(k, n, defect)[:2])[0],
             "mean of the ground pair = top": lambda k, n: 1 / (16 * k) - well(k, n, defect)[:2].mean()}
    res, grid = {}, 0.0
    for name, fn in goals.items():
        ka, kb = (crossing(lambda k: fn(k, n), 0.01, 0.15) for n in (100, 140))
        res[name], grid = 2 * pi ** 2 * kb / 5, max(grid, abs(ka - kb) / kb)
    got = [round(v, 2) for v in res.values()]
    flag["Y16"] = anchors and grid < 1e-6 and got == [0.14, 0.28]
    out(f"Y16 anchors: (E_0 - 1)/kap = {series:.4f} at kap = {k1}; splitting over its leading form {ratio2:.3f}, {ratio:.3f} at "
        f"kap = {k2 / 1.5:.3f}, {k2}; grids agree to {'1e-6' if grid < 1e-6 else format(grid, '.1e')}")
    for name, v in res.items():
        out(f"   {name}: g^2 = {v:.4f}, S = {pi ** 2 / (15 * v):.2f}, R Lam = 10^{dec(v):.1f}")
    for k in flag:
        out(f"{k}: {'ok' if flag[k] else 'FAIL'}")
    out(f"{sum(map(bool, flag.values()))} of {len(flag)} checks ok")
    return flag


ARMS = [("quadratic", "Y13", "the commutator term of F doubled, so M = 1 is not flat"),
        ("quadratic", "Y14", "the same defect, which moves the pass and the critical points"),
        ("beta", "Y15", "the one-loop coefficient 22/3 halved"),
        ("charge", "Y15", "the instanton number 1/120 taken as 1/60"),
        ("well", "Y16", "the double well's potential doubled")]


def arms():
    base = run(out=lambda s: None)
    print(f"unplanted run: {sum(map(bool, base.values()))} of {len(base)} checks ok")
    if not all(base.values()):
        print("the unplanted run is not green, so no arm is counted")
        return False
    red = 0
    for d, target, why in ARMS:
        fired = not run(defect=d, out=lambda s: None)[target]
        red += fired
        print(f"arm {d}: {target} {'red' if fired else 'NOT RED'} ({why})")
    print(f"{red} of {len(ARMS)} arms red for their named reason")
    return red == len(ARMS)


if __name__ == "__main__":
    if "--arms" in sys.argv:
        sys.exit(0 if arms() else 1)
    sys.exit(0 if all(run().values()) else 1)
