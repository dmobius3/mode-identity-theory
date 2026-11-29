"""Development: THE READ step 7's durations on M8.16.1's stored records, with no evolution (DRIVER_PLAN.md, item 8). For
each of the terms' 41 reads, loader.duration gives T, the larger of one period of the slowest imaginary slow group and
three e-foldings of the smallest positive real part. Beside it are its step counts at the free-field step,
h0 = 1.6/sqrt(N(N+2)), as the terms' COMPUTE counts them: T/h0, and T/(h0/32) where (R1) places a ladder. The step is
smaller at amplitude, so these counts are lower bounds. The checks: every read has a duration; the shortest is C3's at
eps = 2 and the longest P5's at eps = 1, each within 5 % of the terms' "about 160" and "about 6,700". The arm: the rule
with the fastest imaginary group in place of the slowest, which the longest-duration check must refuse.

Usage: python3 -I -B dev_durations.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import loader as ld  # noqa: E402
import score  # noqa: E402  (has_ladder, (R1)'s placement)


def free_h0(N):
    return 1.6 / math.sqrt(N * (N + 2))


def fastest(point):
    """The arm: step 7's rule with the fastest imaginary group in place of the slowest."""
    im = [abs(g['c'].imag) for g in point.groups if g['cls'] == 'imag']
    re_ = [abs(g['c'].real) for g in point.groups if g['cls'] in ('real', 'complex')]
    return max(([2 * math.pi / max(im)] if im else []) + ([3 / min(re_)] if re_ else []))


def table(rule):
    rows = []
    for stem, N, eps in ld.reads():
        p = ld.load(stem, N, eps)
        ld.check(p, stem, N, eps)
        T = rule(p)
        lad = score.has_ladder(dict(member=stem, N=N, eps=eps))
        h = free_h0(N)
        rows.append(dict(stem=stem, N=N, eps=eps, T=T, ladder=lad, steps_h0=T / h, steps_finest=T / (h / 32) if lad else T / h))
    return rows


def checks(rows):
    lo, hi = min(rows, key=lambda r: r['T']), max(rows, key=lambda r: r['T'])
    return [('every one of the 41 reads has a duration', len(rows) == 41 and all(r['T'] > 0 for r in rows), f'{len(rows)} reads'),
            ("the shortest, C3's at eps = 2, about 160", (lo['stem'], lo['eps']) == ('C3', 2.0) and abs(lo['T'] - 160) <= 0.05 * 160,
             f"{lo['stem']} eps={lo['eps']:g} N={lo['N']}: T = {lo['T']:.1f}"),
            ("the longest, P5's at eps = 1, about 6,700", (hi['stem'], hi['eps']) == ('P5', 1.0) and abs(hi['T'] - 6700) <= 0.05 * 6700,
             f"{hi['stem']} eps={hi['eps']:g} N={hi['N']}: T = {hi['T']:.1f}")]


def main():
    res = []
    rows = table(ld.duration)
    print('member   eps    N   ladder        T   steps at h0   steps at the finest step')
    for r in rows:
        print(f"{r['stem']:7s} {r['eps']:5.2f} {r['N']:4d}   {'h0/32' if r['ladder'] else 'h0   '}  {r['T']:8.1f}   {r['steps_h0']:11.0f}   {r['steps_finest']:11.0f}")
    for name, ok, det in checks(rows):
        res.append(ok)
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}')
    for N in (16, 24, 32):
        top = max((r for r in rows if r['N'] == N), key=lambda r: r['steps_finest'])
        print(f"most steps of any member's run at N = {N}: {top['steps_finest']:.0f}, {top['stem']} eps={top['eps']:g}, "
              f"T = {top['T']:.1f} at {'h0/32' if top['ladder'] else 'h0'}, free-field h0 = {free_h0(N):.4f}")
    arm = dict((name, ok) for name, ok, _ in checks(table(fastest)))
    red = not arm["the longest, P5's at eps = 1, about 6,700"]
    res.append(red)
    print(f'{"PASS" if red else "FAIL"}  arm refused: the fastest imaginary group for the slowest -> the longest-duration check red')
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
