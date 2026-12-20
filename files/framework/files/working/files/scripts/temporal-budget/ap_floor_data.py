#!/usr/bin/env python3
"""ap_floor_data.py -- DESI DR2 against the Alcock-Paczynski floor of The Temporal Budget Identity (temporal-budget.md, §XI.A).

The floor itself is DERIVED on the page and checked by ap_floor_check.py. This script computes the INFERRED numbers
beside it and the fixed-matter scope of the page's forecasts. The model is §III's, on the flat effective distances,
with no radiation term: with u = 1 + z and O_L the vacuum fraction held fixed,
    E^2 = (1 - O_L)/(1 - s0^2) u^3 - (1 - O_L) s0^2/(1 - s0^2) u + O_L,   D_M = (c/H0) Int_0^z dz'/E,   D_H = c/H.
The data, embedded below:
  A. DESI's released DR2 BAO likelihood, desi_gaussian_bao_ALL_GCcomb_mean.txt and desi_gaussian_bao_ALL_GCcomb_cov.txt,
     13 values, byte for byte as the Lambda-cos repository carries them at v2.1.0 (data/desi_dr2_bao_source/);
  B. the six anisotropic ratios D_M/D_H of DESI DR2 Results II (arXiv:2503.14738), Table 4, treated as independent;
  C. the Lya forest's full-shape AP at z_eff = 2.33, DESI DR2 Results IV (arXiv:2607.27410), eq. (25), in place of
     B's Lya ratio, its independence of the other five assumed.
Limits are nominal one-sided 95% profile limits on s0 >= 0, at Delta chi2 = 2.706 above the minimum, printed rounded
outward to 3 decimals (an upper limit up, a lower limit down); on A the BAO amplitude c/(H0 r_d) is profiled
analytically. The checks:
  1. the data: A's SHA-256, its 13 values and a positive-definite covariance; flat LCDM on A returns DESI's BAO-only
     Omega_m, 0.2975 +- 0.0086 (Results II, eq. (17));
  2. at O_L = 0.685: every set's best s0 is 0; its limit; and the limit noise-free data at s0 = 0 would give;
  3. the separation of s0 from 0 the sets' errors allow at s0 = 0.067 and 0.171, the median and 95% bound of the
     Lambda-cos SN+BAO fit on A, at O_m = 1 - O_L and with O_m refitted;
  4. at the compressed-prior fits' O_L, 0.696 (Lambda-cos) and 0.691 (non-flat LCDM), no set has a lower limit; and,
     on a 0.001 grid from 0.685, the first O_L at which one appears;
  5. the page's forecasts at O_m = 1 - O_L: the (1+z)^1 term's share of H^2 at z = 1 and the gap in H at z = 1, 1.5
     and 2, at s0 = 0.171; at s0 = 0.15 and 0.5% per bin, the gap in H and the (1+z)^1 term alone at z = 0.9 to 1.8;
     and 13 values at 0.5% each, uncorrelated, at O_m = 1 - O_L and refitted.
Each check has a mutation arm that must turn it red, run after its parent passes.
Needs only Python 3's standard library. Its record is ap_floor_data.out, which it reproduces byte for byte.
"""
import hashlib
import math
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR

MEAN_TXT = """# [z] [value at z] [quantity]
0.29500000 7.94167639 DV_over_rs
0.51000000 13.58758434 DM_over_rs
0.51000000 21.86294686 DH_over_rs
0.70600000 17.35069094 DM_over_rs
0.70600000 19.45534918 DH_over_rs
0.93400000 21.57563956 DM_over_rs
0.93400000 17.64149464 DH_over_rs
1.32100000 27.60085612 DM_over_rs
1.32100000 14.17602155 DH_over_rs
1.48400000 30.51190063 DM_over_rs
1.48400000 12.81699964 DH_over_rs
2.33 8.631545674846294 DH_over_rs
2.33 38.988973961958784 DM_over_rs
"""
COV_TXT = """5.78998687e-03 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 2.83473742e-02 -3.26062007e-02 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 -3.26062007e-02 1.83928040e-01 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 3.23752442e-02 -2.37445646e-02 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 -2.37445646e-02 1.11469198e-01 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 2.61732816e-02 -1.12938006e-02 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 -1.12938006e-02 4.04183878e-02 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 1.05336516e-01 -2.90308418e-02 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 -2.90308418e-02 5.04233092e-02 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 5.83020277e-01 -1.95215562e-01 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 -1.95215562e-01 2.68336193e-01 0.00000000e+00 0.00000000e+00
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 1.02136194e-02 -2.31395216e-02
0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00 -2.31395216e-02 2.82685779e-01
"""
MEAN_SHA256 = "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585"
COV_SHA256 = "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509"
TABLE4 = ((0.51, 0.622, 0.017), (0.706, 0.892, 0.021), (0.934, 1.223, 0.019), (1.321, 1.948, 0.045), (1.484, 2.386, 0.136), (2.33, 4.518, 0.097))          # (z, D_M/D_H, sigma), Results II Table 4: LRG1, LRG2, LRG3+ELG1, ELG2, QSO, Lya
FULL_SHAPE = (2.33, 4.572, 0.046)      # (z_eff, D_M/D_H, sigma), Results IV eq. (25)
EQ17_OM = (0.2975, 0.0086)       # Results II eq. (17), DESI DR2 BAO alone: Omega_m and its 1-sigma
OL_FID = 0.685                   # temporal-budget's fiducial vacuum fraction
OL_CP = (0.696, 0.691)           # the Lambda-cos paper's compressed-prior fits (section V.E): Lambda-cos, non-flat LCDM
S_TEST = (0.067, 0.171)          # the Lambda-cos SN+BAO median and 95% bound on A
DCHI = 2.706                     # one-sided 95% limit on a parameter bounded below: 1.645^2
NINT = 800                       # Simpson intervals per distance integral


def parse(mean_txt=MEAN_TXT, swap=False):
    rows = [l.split() for l in mean_txt.splitlines() if l.strip() and not l.startswith("#")]
    pts = [(float(z), float(v), q) for z, v, q in rows]
    if swap:                                   # arm 1: D_M and D_H exchanged
        pts = [(z, v, {"DM_over_rs": "DH_over_rs", "DH_over_rs": "DM_over_rs"}.get(q, q)) for z, v, q in pts]
    cov = [[float(x) for x in l.split()] for l in COV_TXT.splitlines() if l.strip()]
    return pts, cov


def e2(z, ol, s0, sign=-1.0):
    u, s2 = 1 + z, s0 * s0
    return (1 - ol) / (1 - s2) * u ** 3 + sign * (1 - ol) * s2 / (1 - s2) * u + ol


def simpson(fn, z, n=NINT):
    h = z / n
    acc = fn(0.0) + fn(z)
    for i in range(1, n):
        acc += (4 if i % 2 else 2) * fn(i * h)
    return acc * h / 3


def integ(z, ol, s0):
    return simpson(lambda x: 1 / math.sqrt(e2(x, ol, s0)), z)


def fap(z, ol, s0):
    return math.sqrt(e2(z, ol, s0)) * integ(z, ol, s0)


def golden(fn, a, b, tol=1e-7):
    g = (math.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = fn(c), fn(d)
    while b - a > tol:
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = fn(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = fn(d)
    x = (a + b) / 2
    return x, fn(x)


def bisect(fn, a, b, tol=1e-7):
    fa = fn(a)
    if fa * fn(b) > 0:
        return None
    while b - a > tol:
        m = (a + b) / 2
        fm = fn(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
    return (a + b) / 2


def inv(M):
    n = len(M)
    A = [list(r) + [1.0 if i == j else 0.0 for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [v / pv for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                k = A[r][c]
                A[r] = [x - k * y for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]


def cholesky_ok(M):
    n = len(M)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = M[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                if s <= 0:
                    return False
                L[i][i] = math.sqrt(s)
            else:
                L[i][j] = s / L[j][j]
    return True


def model_vec(pts, ol, s0):
    cache, out = {}, []
    for z, _, q in pts:
        if z not in cache:
            dm, dh = integ(z, ol, s0), 1 / math.sqrt(e2(z, ol, s0))
            cache[z] = {"DM_over_rs": dm, "DH_over_rs": dh, "DV_over_rs": (z * dm * dm * dh) ** (1 / 3)}
        out.append(cache[z][q])
    return out


def make_bao(pts, d, Ci):
    """chi2 with the amplitude c/(H0 r_d) profiled analytically, and that amplitude."""
    n = len(d)
    dCd = sum(d[i] * Ci[i][j] * d[j] for i in range(n) for j in range(n))

    def chi2(ol, s0):
        x = model_vec(pts, ol, s0)
        Cx = [sum(Ci[i][j] * x[j] for j in range(n)) for i in range(n)]
        xCx = sum(x[i] * Cx[i] for i in range(n))
        xCd = sum(d[i] * Cx[i] for i in range(n))
        return dCd - xCd * xCd / xCx, xCd / xCx
    return chi2


def make_ap(points):
    return lambda ol, s0: sum(((F - fap(z, ol, s0)) / s) ** 2 for z, F, s in points)


def fit(fn, lo=0.0, hi=0.9):
    """best s0 on [lo, hi], its chi2, the Delta chi2 of s0 = 0, and the lower and upper limits (None where absent)."""
    x, c = golden(fn, lo, hi)
    if fn(lo) <= c + 1e-9:
        x, c = lo, fn(lo)
    cost = fn(lo) - c
    low = bisect(lambda t: fn(t) - c - DCHI, lo, x) if x > lo and cost > DCHI else None
    up = bisect(lambda t: fn(t) - c - DCHI, x, 0.95) if fn(0.95) - c > DCHI else None
    return x, c, cost, low, up


def fmt(x, spec=".3f"):
    return "none" if x is None else format(x, spec)


def lim(x, upper=True):
    """a limit, rounded outward to 3 decimals"""
    return "none" if x is None else str(Decimal(repr(x)).quantize(Decimal("0.001"), rounding=ROUND_CEILING if upper else ROUND_FLOOR))


class Data:
    def __init__(self, swap=False):
        self.pts, self.cov = parse(swap=swap)
        self.d = [v for _, v, _ in self.pts]
        self.Ci = inv(self.cov)
        self.bao = make_bao(self.pts, self.d, self.Ci)
        self.six = make_ap(TABLE4)
        self.fs = make_ap(TABLE4[:-1] + (FULL_SHAPE,))

    def sets(self, ol):
        return (("six D_M/D_H ratios", lambda s: self.six(ol, s)), ("with the full-shape Lya AP", lambda s: self.fs(ol, s)),
                ("13 BAO values", lambda s: self.bao(ol, s)[0]))


LINES = []


def say(s=""):
    LINES.append(s)


def check1(D, ok_sha=True):
    sha = (hashlib.sha256(MEAN_TXT.encode()).hexdigest(), hashlib.sha256(COV_TXT.encode()).hexdigest())
    good_sha = sha == (MEAN_SHA256, COV_SHA256) if ok_sha else False
    sym = all(abs(D.cov[i][j] - D.cov[j][i]) < 1e-15 for i in range(13) for j in range(13))
    om, c = golden(lambda o: D.bao(1 - o, 0.0)[0], 0.10, 0.60)
    lo = bisect(lambda o: D.bao(1 - o, 0.0)[0] - c - 1, 0.10, om)
    hi = bisect(lambda o: D.bao(1 - o, 0.0)[0] - c - 1, om, 0.60)
    sig = (hi - lo) / 2 if lo is not None and hi is not None else None
    ok = (good_sha and len(D.pts) == 13 and len(D.cov) == 13 and sym and cholesky_ok(D.cov) and sig is not None
          and abs(om - EQ17_OM[0]) < 0.0005 and abs(sig - EQ17_OM[1]) < 0.0005)
    return ok, (f"the data: A's two files match their SHA-256, 13 values, a symmetric positive-definite covariance; flat LCDM"
                f" on A: Omega_m {om:.4f} +- {fmt(sig, '.4f')}, chi2 {c:.2f}, against eq. (17)'s {EQ17_OM[0]} +- {EQ17_OM[1]}")


def check2(D, ol=OL_FID):
    rows, ok = [], True
    om_best = {}
    for name, fn in D.sets(ol):
        x, c, cost, low, up = fit(fn)
        om_best[name] = golden(lambda o, f=fn, n=name: dict(D.sets(1 - o))[n](0.0), 0.05, 0.60)
        rows.append((name, x, up, c))
        ok = ok and x == 0.0 and up is not None and 0.10 < up < 0.35
    _, A0 = D.bao(ol, 0.0)
    exp = {"13 BAO values": fit(lambda s, t=make_bao(D.pts, [A0 * v for v in model_vec(D.pts, ol, 0.0)], D.Ci): t(ol, s)[0])[4]}
    for name, pts in (("six D_M/D_H ratios", TABLE4), ("with the full-shape Lya AP", TABLE4[:-1] + (FULL_SHAPE,))):
        exp[name] = fit(lambda s, t=make_ap([(z, fap(z, ol, 0.0), e) for z, _, e in pts]): t(ol, s))[4]
    notes = []
    for name, x, up, c in rows:
        pen = c - om_best[name][1]
        notes.append(f"{name:27s} best s0 {x:.3f}, limit s0 < {lim(up)}; noise-free data at s0 = 0 would give {lim(exp[name])};"
                     f" s0 = 0 at O_L = {ol} costs Delta chi2 {pen:.2f} against flat LCDM's best (Omega_m {om_best[name][0]:.4f})")
        ok = ok and exp[name] is not None and up <= exp[name] + 1e-6
    return ok, f"at O_L = {ol}: every set's best s0 is 0, each limit lies in (0.10, 0.35) and at or below its noise-free value", notes


def check3(D, refit=True, ol=OL_FID):
    _, A0 = D.bao(ol, 0.0)
    res = {}
    for s in S_TEST:
        for name, pts in (("six D_M/D_H ratios", TABLE4), ("with the full-shape Lya AP", TABLE4[:-1] + (FULL_SHAPE,))):
            truth = [fap(z, ol, s) for z, _, _ in pts]
            fixed = math.sqrt(sum(((t - fap(z, ol, 0.0)) / e) ** 2 for t, (z, _, e) in zip(truth, pts)))
            g = lambda o: sum(((t - fap(z, 1 - o, 0.0)) / e) ** 2 for t, (z, _, e) in zip(truth, pts))
            free = math.sqrt(golden(g, 0.05, 0.60)[1]) if refit else fixed
            res[name, s] = (fixed, free)
        tb = make_bao(D.pts, [A0 * v for v in model_vec(D.pts, ol, s)], D.Ci)
        fixed = math.sqrt(max(0.0, tb(ol, 0.0)[0]))
        free = math.sqrt(max(0.0, golden(lambda o: tb(1 - o, 0.0)[0], 0.05, 0.60)[1])) if refit else fixed
        res["13 BAO values", s] = (fixed, free)
    notes = []
    for s in S_TEST:
        notes.append(f"s0 = {s}: " + "; ".join(f"{n} {res[n, s][0]:.2f} sigma at O_m = 1 - O_L, {res[n, s][1]:.2f} refitted"
                                             for n in ("six D_M/D_H ratios", "with the full-shape Lya AP", "13 BAO values")))
    ok = all(v[0] < 1.0 for (n, s), v in res.items() if s == 0.171) and all(v[1] < 0.2 * v[0] for v in res.values())
    return ok, ("the separation of s0 from 0 at O_L = 0.685: under 1 sigma on every set at s0 = 0.171, and refitting O_m"
                " removes over 80% of every separation"), notes


def check4(D, ols=OL_CP):
    notes, ok = [], True
    for ol in ols:
        row = []
        for name, fn in D.sets(ol):
            x, c, cost, low, up = fit(fn)
            row.append(f"{name} best {x:.3f}, Delta chi2 of s0 = 0 {cost:.2f}, lower limit {lim(low, False)}, upper {lim(up)}")
            ok = ok and low is None
        notes.append(f"O_L = {ol}: " + "; ".join(row))
    first = None
    for k in range(0, 46):
        ol = round(OL_FID + 0.001 * k, 3)
        hits = [name for name, fn in D.sets(ol) if fit(fn)[3] is not None]
        if hits:
            first = (ol, hits)
            break
    notes.append("first O_L on the 0.001 grid with a lower limit: " + (f"{first[0]:.3f} ({', '.join(first[1])})" if first else "none to 0.730"))
    ok = ok and first is not None and 0.700 < first[0] <= 0.715
    return ok, (f"at O_L = {' and '.join(str(o) for o in ols)} no set has a lower limit on s0; on the 0.001 grid one first appears"
                " above 0.700 and at or below 0.715"), notes


def check5(D, half=0.5, ol=OL_FID):
    s = 0.171
    be = (1 - ol) * s * s / (1 - s * s)
    share = be * 2 / e2(1.0, ol, s)
    gaps = [math.sqrt(e2(z, ol, s) / e2(z, ol, 0.0)) - 1 for z in (1.0, 1.5, 2.0)]
    s = 0.15
    be = (1 - ol) * s * s / (1 - s * s)
    zs = (0.9, 1.2, 1.5, 1.8)
    per = [((math.sqrt(e2(z, ol, s) / e2(z, ol, 0.0)) - 1) / 0.005, half * be * (1 + z) / e2(z, ol, s) / 0.005) for z in zs]
    _, A0 = D.bao(ol, 0.0)
    truth = [A0 * v for v in model_vec(D.pts, ol, s)]
    t5 = make_bao(D.pts, truth, inv([[(0.005 * truth[i]) ** 2 if i == j else 0.0 for j in range(13)] for i in range(13)]))
    fixed = math.sqrt(max(0.0, t5(ol, 0.0)[0]))
    om5, c5 = golden(lambda o: t5(1 - o, 0.0)[0], 0.05, 0.60)
    free = math.sqrt(max(0.0, c5))
    notes = [f"s0 = 0.171: the (1+z)^1 term's share of H^2 at z = 1 {100 * share:.3f}%; H_MIT/H_LCDM - 1 at O_m = 1 - O_L: "
             + ", ".join(f"z = {z}: {100 * g:.2f}%" for z, g in zip((1.0, 1.5, 2.0), gaps)),
             "s0 = 0.15, 0.5% per bin: " + "; ".join(f"z = {z}: gap in H {a:.2f} sigma, the (1+z)^1 term alone {b:.2f} sigma"
                                                     for z, (a, b) in zip(zs, per)),
             f"13 values at 0.5% each, uncorrelated, amplitude profiled, s0 = 0.15: {fixed:.2f} sigma at O_m = 1 - O_L,"
             f" {free:.2f} sigma refitted (Omega_m {om5:.4f})"]
    ok = (share < 0.006 and all(0.008 < g < 0.013 for g in gaps) and 1.2 < min(a for a, _ in per) and max(a for a, _ in per) < 1.9
          and max(b for _, b in per) < 0.5 and free < 0.1 * fixed)
    return ok, ("the forecasts at O_m = 1 - O_L: share under 0.6% and gaps of 0.8% to 1.3% at s0 = 0.171; at s0 = 0.15 the gap"
                " in H is 1.2 to 1.9 sigma per 0.5% bin and the (1+z)^1 term alone under 0.5 sigma; refitting O_m removes over"
                " 90% of the 13-value separation"), notes


def main():
    D = Data()
    say("ap_floor_data.py: DESI DR2 against the Alcock-Paczynski floor of temporal-budget.md, section XI.A")
    results = []
    for n, fn in enumerate((check1, check2, check3, check4, check5), 1):
        out = fn(D)
        ok, desc = out[0], out[1]
        results.append(ok)
        say(("[PASS] " if ok else "[FAIL] ") + f"{n} {desc}")
        for line in (out[2] if len(out) > 2 else ()):
            say("       " + line)
    if all(results):
        arms = (
            ("1 with D_M and D_H exchanged in A", lambda: check1(Data(swap=True))[0]),
            ("2 at O_L = 0.715, where the full-shape set's best s0 leaves 0", lambda: check2(D, ol=0.715)[0]),
            ("3 with O_m held at 1 - O_L in the refit", lambda: check3(D, refit=False)[0]),
            ("4 at O_L = 0.715 in place of the compressed-prior values", lambda: check4(D, ols=(0.715,))[0]),
            ("5 with the (1+z)^1 term at its whole share of H^2 rather than half", lambda: check5(D, half=1.0)[0]),
        )
        for desc, fn in arms:
            r = not fn()
            results.append(r)
            say(("[PASS] " if r else "[FAIL] ") + f"arm turns its check red: {desc}")
    say("ALL PASS" if all(results) else "FAILURES")
    text = "\n".join(LINES) + "\n"
    sys.stdout.write(text)
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
