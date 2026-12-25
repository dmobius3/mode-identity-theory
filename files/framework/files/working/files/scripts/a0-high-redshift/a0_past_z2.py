#!/usr/bin/env python3
"""What a sample of discs past z = 2 needs before it can tell a0(z) = a0(0) E(z) from a constant a0.
Every number on working/files/a0-high-redshift.md that is not cited to a paper is printed here.

  python3 a0_past_z2.py > a0_past_z2.out        every table on the page, then the checks (about ten seconds)
  python3 a0_past_z2.py --z 4.5 --speed 250 --speed-error 12 --radius 11 --dispersion 30 --scale 2.5 --discs 12 --shared 0.10
      one sample, from its typical published values: rotation speed before any correction for turbulence (km/s), radius
      where the curves end (kpc), gas dispersion (km/s), disc scale length (kpc, half-light radius / 1.68), number of
      discs, and the error the masses have in common (dex)

No mass is typed or used, and no a0 is fitted to any galaxy.

The law is borrowed: the radial acceleration relation of McGaugh, Lelli & Schombert (2016), g = g_bar / (1 - exp(-sqrt(g_bar/a0))),
with a0(0) = 1.2e-10 m/s^2 and E(z) of flat LCDM at Omega_m = 0.315. For a measured g, a constant a0 allows more ordinary
matter than a0(0) E(z) does. The gap is the ratio of the two, in dex. It depends only on z and on g/a0(0).

Expected strength = gap / sqrt( shared^2 + (s t)^2 + (pi/2) (own^2 + (s v)^2) / N ), the median of N discs, with
  shared  the error all the masses have in common, stars and gas, relative to the local galaxies that set a0(0)
  own     0.30 dex, one disc's own mass error
  v       the speed error, as dex on g
  t       half the turbulence correction, as dex on g, shared: two published recipes (Burkert et al. 2010; Dalcanton &
          Stilp 2010) differ by about that. 0.04 dex where no dispersion is given
  s       d log g_bar / d log g on the a0(0) E(z) curve
"""
import argparse
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.special import iv, kv

A0 = 1.2e-10 / 3.240779e-14                 # a0(0) in (km/s)^2 / kpc
G = 4.30091e-6                              # kpc (km/s)^2 / M_sun
OWN, SPEED, TURB = 0.30, 0.05, 0.04         # dex on one mass; fraction on one speed; dex on g, shared
LOG10 = np.log(10)


def E(z):
    return np.sqrt(0.315 * (1 + z)**3 + 0.685)


def total(y):
    """g/a0 for g_bar/a0 = y"""
    return -y / np.expm1(-np.sqrt(y))


def ln_baryonic(x):
    """ln(g_bar/a0) for g/a0 = x"""
    return brentq(lambda q: total(np.exp(q)) - x, -60, np.log(x) + 1e-9)


def gap(g, z):
    """dex; g in units of a0(0)"""
    return (ln_baryonic(g) - ln_baryonic(g / E(z)) - np.log(E(z))) / LOG10


def slope(g, z):
    return (ln_baryonic(1.01 * g / E(z)) - ln_baryonic(0.99 * g / E(z))) / np.log(1.01 / 0.99)


def strength(g, z, n, shared, own=OWN, v=2 * SPEED / LOG10, t=TURB):
    s = slope(g, z)
    return gap(g, z) / np.sqrt(shared**2 + (s * t)**2 + np.pi / 2 * (own**2 + (s * v)**2) / n)


def limit(z, n, shared, bar=3):
    """the largest g/a0(0) at which the expected strength reaches the bar, or None"""
    f = lambda q: strength(np.exp(q), z, n, shared) - bar
    return np.exp(brentq(f, np.log(0.02), np.log(30))) if f(np.log(0.02)) > 0 else None


def sample(z, speed, speed_error, radius, dispersion, scale, discs, shared):
    """g/a0(0) where the curves end; share of g that is the turbulence correction; gap; strength; strength with endless discs"""
    correction = 2 * dispersion**2 * radius / scale
    v2 = speed**2 + correction
    g, share = v2 / (radius * A0), correction / v2
    kw = dict(v=2 * speed_error / speed * (1 - share) / LOG10, t=0.5 * share / LOG10)
    return g, share, gap(g, z), strength(g, z, discs, shared, **kw), strength(g, z, 10**9, shared, **kw)


# Genzel et al. 2020, arXiv:2006.03046, the 17 of RC41 past z = 2. Table 1: z, neighbours. Table D1: circular speed at the
# half-light radius (km/s, already corrected for turbulence), half-light radius (kpc), curve length / half-light radius, dispersion (km/s).
RC41 = [("K20_ID9", 2.04, 250, 7.1, 1.9, 18, ""), ("zC_405501", 2.15, 139, 5.0, 2.4, 60, "listed"), ("SSA22_MD41", 2.17, 189, 7.1, 2.1, 71, ""),
        ("BX389", 2.18, 331, 7.4, 1.5, 76, "listed"), ("zC_407302", 2.18, 280, 4.0, 2.4, 22, "listed"), ("GS3_24273", 2.19, 222, 7.0, 2.4, 20, ""),
        ("zC_406690", 2.20, 301, 4.5, 2.4, 68, "listed"), ("BX610", 2.21, 327, 4.9, 2.0, 65, ""), ("K20_ID7", 2.23, 308, 8.2, 1.7, 68, "queried"),
        ("K20_ID6", 2.24, 162, 5.0, 1.8, 60, "listed"), ("zC_400569", 2.24, 289, 4.0, 2.0, 45, "listed"), ("BX482", 2.26, 293, 5.8, 2.0, 67, "listed"),
        ("COS4_02672", 2.31, 190, 7.4, 1.7, 55, "listed"), ("D3a_15504", 2.38, 268, 6.1, 2.4, 68, "listed"), ("D3a_6004", 2.39, 416, 5.3, 1.8, 68, "queried"),
        ("GS4_37124", 2.43, 260, 3.2, 3.5, 50, ""), ("GS4_42930", 2.45, 171, 2.8, 1.7, 40, "")]

# Lee et al. 2025, arXiv:2507.11600, the 14 modelled discs. Table 1: z. Table 2: half-light radius (kpc), rotation speed there
# and its mean error (km/s), dispersion (km/s), curve length / half-light radius.
CRISTAL = [("02", 5.294, 2.7, 129.0, 36.9, 67.1, 3.0), ("03", 5.689, 1.5, 165.3, 43.1, 77.8, 2.3), ("06b", 4.562, 1.8, 136.3, 90.5, 80.8, 2.3),
           ("07a", 5.154, 3.0, 132.6, 57.6, 63.1, 1.4), ("08", 4.430, 3.4, 183.6, 55.6, 62.4, 2.6), ("09", 5.575, 1.2, 153.1, 111.6, 93.2, 3.1),
           ("10a-E", 5.671, 1.3, 111.8, 30.5, 79.2, 2.2), ("11", 4.439, 1.5, 160.3, 73.4, 107.8, 2.9), ("12", 5.572, 1.5, 69.6, 51.3, 48.5, 2.6),
           ("15", 4.580, 1.7, 117.8, 81.5, 100.5, 2.4), ("19", 5.233, 2.3, 156.0, 65.9, 70.3, 1.7), ("20", 5.545, 3.5, 98.7, 35.6, 61.2, 1.5),
           ("23b", 4.562, 1.4, 93.3, 25.7, 66.8, 2.5), ("23c", 4.565, 0.4, 114.4, 26.1, 56.5, 9.2)]

# Wang et al. 2025, doi:10.1038/s41550-025-02500-2 (the preprint, arXiv:2409.17956, has 280 km/s): z, speed and its error (km/s) at one half-light radius (kpc), dispersion (km/s), scale length (kpc), discs.
OTHERS = [("the disc at z = 3.25", 3.245, 331, 30, 9.6, 61, 9.6 / 1.68, 1)]


def made_up_discs(n, shared, trials=3000, seed=5):
    """The same test on made-up exponential discs, a constant a0 true: z = 2 to 2.5, 10^10.6 to 10^11.3 M_sun, read at 10 to 15 kpc.
    Median g/a0(0), median z, and the strength found by counting the matter against what a0(0) E(z) allows."""
    rng = np.random.default_rng(seed)
    z, M = rng.uniform(2, 2.5, (trials, n)), 10**rng.uniform(10.6, 11.3, (trials, n))
    h, R = rng.uniform(2.8, 4.4, (trials, n)), rng.uniform(10, 15, (trials, n))
    y = R / (2 * h)
    unit = 2 * G / h * y * y * (iv(0, y) * kv(0, y) - iv(1, y) * kv(1, y)) / R      # g_bar per M_sun
    g = A0 * total(M * unit / A0)
    seen = g * 10**(2 * SPEED / LOG10 * rng.normal(size=(trials, n)) + TURB * rng.normal(size=(trials, 1)))
    lo, hi = np.full_like(seen, -30.0), np.log(seen / (A0 * E(z)))
    for _ in range(60):
        q = (lo + hi) / 2
        above = total(np.exp(q)) * A0 * E(z) > seen
        lo, hi = np.where(above, lo, q), np.where(above, q, hi)
    room = A0 * E(z) * np.exp((lo + hi) / 2) / unit
    excess = np.median(np.log10(M / room) + OWN * rng.normal(size=(trials, n)), axis=1) + shared * rng.normal(size=trials)
    return np.median(g / A0), np.median(z), np.median(excess) / excess.std()


def tables():
    zs = (2, 2.25, 2.5, 3, 3.5, 4, 4.5, 5)
    print("T1  The gap in dex, by redshift and by g/a0(0) at the end of the curve. Brackets: radius for a circular speed of 250 km/s")
    print("    g/a0(0)          " + "".join(f"z={z:<6}" for z in zs))
    for g in (5, 3, 2, 1.5, 1, 0.5, 0.25, 0.1):
        print(f"    {g:<5} ({250**2 / (g * A0):4.0f} kpc) " + "".join(f"{gap(g, z):<8.2f}" for z in zs))
    print("    far-out limit    " + "".join(f"{np.log10(E(z)):<8.2f}" for z in zs))

    print("\nT2  The bar: g/a0(0) at the end of the curve must be below this for an expected 3 sigma, cold gas, 5% on each speed.")
    print("    Brackets: radius for a circular speed of 250 km/s, or the most the sample could reach")
    for shared in (0.05, 0.10, 0.15, 0.20):
        for n in (12, 40):
            row = []
            for z in (2, 2.5, 3, 4, 5):
                g = limit(z, n, shared)
                row.append(f"z={z}: " + (f"{g:.2f} ({250**2 / (g * A0):.0f} kpc)" if g else f"never ({strength(0.02, z, n, shared):.1f})"))
            print(f"    masses to {shared:.2f} dex, {n} discs:  " + ",  ".join(row))

    print("\nT3  KMOS3D (Uebler et al. 2017, arXiv:1703.04321), at its radii (sample medians: 2.5 a0(0) at z = 0.9, 3.5 a0(0) at z = 2.3)")
    near, far = gap(2.5, 0.9), gap(3.5, 2.3)
    print(f"    the laws are {near:.2f} dex apart at z = 0.9 and {far:.2f} at z = 2.3, so {far - near:.2f} apart in the change between them")
    print(f"    2 sigma at z = 2.3 alone needs a total error of {far / 2:.2f} dex; 2 sigma on the change needs {(far - near) / 2:.2f}")
    # Uebler et al.: offsets -0.44 +- 0.04 and -0.27 +- 0.05. The laws' own changes, -0.22 and -0.10, are from the paper's correction
    # of 24 December 2026, item 2. 0.10 dex on each bin is the velocity error in the paper's widest budget (Table 4.1).
    seen, plain = -0.27 + 0.44, np.hypot(0.04, 0.05)
    wide = np.sqrt(plain**2 + 2 * 0.10**2)
    print(f"    measured change {seen:+.2f} +- {plain:.2f}; a0(0) E(z) gives -0.22, a constant a0 gives -0.10")
    print(f"    the rise alone is {seen / plain:.1f} sigma from none; a mass error drifting by 0.10 dex between the bins takes a0(0) E(z)'s miss to {(seen + 0.22) / np.hypot(plain, 0.10):.1f} sigma")
    for name, d in (("a0(0) E(z)", seen + 0.22), ("a constant a0", seen + 0.10)):
        print(f"    {name} misses by {d:.2f} dex: {d / plain:.1f} sigma, {d / wide:.1f} with 0.10 dex more on each bin, independent")

    print("\nT4  RC41 past z = 2: g where the curve ends, taking the circular speed at the half-light radius as flat")
    ends = []
    for name, z, v, re, k, s, near_by in RC41:
        ends.append((z, k * re, v**2 / (k * re * A0), near_by, 2 * 1.68 * k * s**2 / v**2, name))
        print(f"    {name:11s} z = {z:.2f}  curve to {k * re:4.1f} kpc  g = {ends[-1][2]:.2f} a0(0), {ends[-1][4]:.0%} of it the correction  {('neighbour ' + near_by) if near_by else ''}".rstrip())
    long = [e for e in ends if e[1] >= 10]
    count = lambda w: sum(e[3] == w for e in long)
    use = [e for e in long if e[4] < 0.9]                             # the others would have no rotation left at the end of the curve
    z, g, share = (np.median([e[i] for e in use]) for i in (0, 2, 4))
    forecast = lambda z, g, share, n: strength(g, z, n, 0.10, t=0.5 * share / LOG10)
    print(f"    {len(long)} of {len(ends)} reach 10 kpc: {count('')} with no neighbour in the table, {count('queried')} queried, {count('listed')} listed; they end at {min(e[1] for e in long):.0f} to {max(e[1] for e in long):.0f} kpc")
    print(f"    in {len(long) - len(use)} of them the correction would take up all of g there or nearly, so the forecast leaves them out: {', '.join(e[5] for e in long if e not in use)}")
    print(f"    medians of the other {len(use)}: z = {z:.2f}, g = {g:.2f} a0(0), {share:.0%} of it the correction, the laws {gap(g, z):.2f} dex apart")
    print(f"    expected at the medians, masses to 0.10 dex: {forecast(z, g, share, len(use)):.1f} sigma, {forecast(z, g, share, 10**9):.1f} with endless discs like them")
    print("    one kind of disc at a time, in endless numbers: " + ", ".join(f"{e[5]} {forecast(e[0], e[2], e[4], 10**9):.1f}" for e in use))
    print(f"    at that g the laws are {gap(g, 0.9):.2f} dex apart at z = 0.9, so {gap(g, z) - gap(g, 0.9):.2f} apart in the change to z = {z:.2f}")
    print(f"    the bar at z = {z:.2f}, cold gas, masses to 0.10 dex: 40 discs at 250 km/s need curves to {250**2 / (limit(z, 40, 0.10) * A0):.0f} kpc; "
          + (f"12 need {250**2 / (limit(z, 12, 0.10) * A0):.0f} kpc" if limit(z, 12, 0.10) else f"12 never get there ({strength(0.02, z, 12, 0.10):.1f} at most)"))

    print("\nT5  CRISTAL, z = 4.4 to 5.7: rotation speed at the half-light radius taken as flat, turbulence correction added")
    rows = []
    for name, z, re, v, dv, s, k in CRISTAL:
        g, share, d, _, _ = sample(z, v, dv, k * re, s, re / 1.68, 1, 0.10)
        rows.append((z, v, dv, k * re, s, re / 1.68, share))
        print(f"    {name:6s} z = {z:.2f}  curve to {k * re:3.1f} kpc  g = {g:5.1f} a0(0), {share:.0%} of it the correction, the laws {d:.2f} dex apart")
    rows = np.array(rows)
    print(f"    curves end at {rows[:, 3].min():.1f} to {rows[:, 3].max():.1f} kpc; the correction is {rows[:, 6].min():.0%} to {rows[:, 6].max():.0%} of g")
    typical = np.median(rows, axis=0)[:6]
    print(f"    expected from the medians, all {len(rows)} discs, masses to 0.10 dex: {sample(*typical, len(rows), 0.10)[3]:.1f} sigma, "
          f"{sample(*typical, 10**9, 0.10)[3]:.1f} with endless discs like them")

    print("\nT6  The five discs of arXiv:2611.07064: rotation / dispersion is 0.9 to 1.9 at 2.2 scale lengths")
    share = lambda r: 4.4 / (r**2 + 4.4)
    print(f"    so the turbulence correction is {share(1.9):.0%} to {share(0.9):.0%} of g")

    print("\nT7  A twelve-disc sample that would do at z = 4.5 (250 km/s, 11 kpc), against its shared mass error")
    print("    " + ",  ".join(f"{m:.2f} dex: {strength(250**2 / (11 * A0), 4.5, 12, m):.1f} sigma" for m in (0.05, 0.10, 0.15, 0.20, 0.23)))

    print("\nT8  How the entry condition leans. The disc of T7, its matter held fixed, if the other law sets its speed")
    x = 250**2 / (11 * A0)
    y = np.exp(ln_baryonic(x))                                       # g_bar/a0(0) if a constant a0 gave 250 km/s
    v = 250 * np.sqrt(E(4.5) * total(y / E(4.5)) / x)
    print(f"    250 km/s under a constant a0 is {v:.0f} km/s under a0(0) E(z), {v / 250:.2f} times as fast; "
          f"expected {strength(x, 4.5, 12, 0.10):.1f} sigma from the first speed, {strength(v**2 / (11 * A0), 4.5, 12, 0.10):.1f} from the second")

    print("\nT9  Other discs in print past z = 2, from published speeds and radii")
    for name, z, v, dv, radius, dispersion, scale, discs in OTHERS:
        g, share, d, st, _ = sample(z, v, dv, radius, dispersion, scale, discs, 0.10)
        print(f"    {name}: g = {g:.1f} a0(0), {share:.0%} of it the correction, the laws {d:.2f} dex apart, {st:.1f} sigma")
    for z, v in ((2.5, 300), (4.5, 300)):
        g = limit(z, 12, 0.10)
        print(f"    twelve cold discs turning at {v} km/s at z = {z} need curves to {v**2 / (g * A0):.0f} kpc")


def checks():
    print("\nChecks")
    ok = []
    y = np.logspace(-6, 3, 200)
    ok.append(max(abs(ln_baryonic(total(q)) - np.log(q)) for q in y) < 1e-6)
    print(f"  C1  the inverse of the relation returns its input over nine decades: {'pass' if ok[-1] else 'FAIL'}")
    ok.append(all(abs(gap(1e-6, z) - np.log10(E(z))) < 2e-3 and gap(1e4, z) < 1e-3 for z in (2, 3, 5)))
    print(f"  C2  the gap goes to log10 E(z) far out and to zero close in: {'pass' if ok[-1] else 'FAIL'}")
    for n in (12, 20):
        g, z, s = made_up_discs(n, 0.10)
        f = strength(g, z, n, 0.10)
        ok.append(abs(f - s) < 0.15)
        print(f"  C3  {n} made-up discs (median g = {g:.2f} a0(0), z = {z:.2f}): {s:.2f} sigma counted, {f:.2f} from the formula: {'pass' if ok[-1] else 'FAIL'}")
    return all(ok)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
        for a in ("z", "speed", "speed-error", "radius", "dispersion", "scale", "shared"):
            p.add_argument("--" + a, type=float, required=True)
        p.add_argument("--discs", type=int, required=True)
        a = p.parse_args()
        g, share, d, s, top = sample(a.z, a.speed, a.speed_error, a.radius, a.dispersion, a.scale, a.discs, a.shared)
        print(f"g = {g:.2f} a0(0) where the curves end, {share:.0%} of it the turbulence correction; the laws are {d:.2f} dex apart; "
              f"expected {s:.1f} sigma, {top:.1f} with endless discs like these; {'meets' if s >= 3 else 'does not meet'} the 3 sigma bar")
    else:
        tables()
        sys.exit(0 if checks() else 1)
