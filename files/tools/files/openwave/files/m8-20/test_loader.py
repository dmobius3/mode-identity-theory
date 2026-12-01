"""The loader on M8.16.1's stored records (the terms, THE TESTS BEFORE THE FREEZE, test 3; DRIVER_PLAN.md, test 3), with no
evolution. It is dev/dev_loader.py's check, with two additions:
- every stored record's fast eigenvalues lie outside the slow circle, which THE READ step 6 states: at each of the 41 reads'
  stored points, read from the pinned record's JSON apart from the loader, the groups inside the circle are exactly those
  the loader pairs with the frozen slow spectrum, and the nearest fast group lies outside it;
- every duration is reproduced from its record by step 7's rule, recomputed from the JSON apart from the loader.
Its arms, each refused before any value is compared: the terms' own, N = 16's record supplied for a read at N = 24; and
three more, a record at another amplitude, another member's, and one that is not the pinned record.

Usage: python3 -I -B test_loader.py"""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loader as ld  # noqa: E402


def raw_point(stem, N, eps):
    """The stored point straight from the pinned JSON, every group with its centre, read apart from the loader."""
    rel = f'run/out/{stem}.json'
    path = os.path.join(ld.M8161, rel)
    assert ld._sha(path) == ld.PINS[rel], rel
    with open(path, encoding='utf-8') as f:
        cut = json.load(f)['cutoffs'][str(N)]
    keys = [k for k in cut['points'] if abs(float(k) - eps) < 1e-9]
    assert len(keys) == 1, (stem, N, eps)
    return cut['points'][keys[0]]


def step7(groups):
    """Step 7's duration from slow groups given as (centre, class): one period of the slowest imaginary group and three
    e-foldings of the smallest positive real part, the larger."""
    im = [abs(c.imag) for c, cls in groups if cls == 'imag']
    re_ = [abs(c.real) for c, cls in groups if cls in ('real', 'complex')]
    return max(([2 * math.pi / min(im)] if im else []) + ([3 / min(re_)] if re_ else []))


def main():
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}')

    reads = ld.reads()
    n, worst_rel = 0, []
    for stem, N, eps in reads:
        p = ld.load(stem, N, eps)
        ld.check(p, stem, N, eps)
        pl = ld.pair_leading(p)
        assert abs(p.eps_reached - eps) < 1e-5 * max(1, eps), (stem, N, eps, p.eps_reached)
        worst_rel.append(max(abs(g['c'] - g['L']) / abs(g['L']) for g in pl))
        n += 1
    c('every planned read loads and pairs with the frozen spectrum', n == 41, f'{n} points; deviation from leading order up to {100 * max(worst_rel):.1f} %')
    # M8.16.1's recorded deviations, reproduced: C2a's controls row at each eps and cutoff
    with open(os.path.join(ld.M8161, 'RECORD.md'), encoding='utf-8') as f:
        rec = f.read()
    row = {l.split('|')[3].strip(): [float(x) for x in re.findall(r'([\d.]+)%', l.split('|')[5])] for l in rec.split('\n') if re.match(r'\| C2a \| `R4` \| [\d.]+ \|', l)}
    got = {}
    for e in (1.0, 2.0):
        got[e] = [round(100 * max(abs(g['c'] - g['L']) / abs(g['L']) for g in ld.pair_leading(ld.load('C2a', N, e))), 2) for N in (16, 24, 32)]
    c("C2a's recorded deviations reproduced", all(got[e] == row[str(int(e))] for e in (1.0, 2.0)), f'computed {got}, RECORD.md {{1: {row["1"]}, 2: {row["2"]}}}')
    # the slow circle, from the JSON apart from the loader
    inside_ok, slow_max, fast_min, counts = True, 0.0, float('inf'), []
    for stem, N, eps in reads:
        raw = raw_point(stem, N, eps)
        cs = [complex(*g['c']) for g in raw['groups']]
        inside = [z for z in cs if abs(z) < ld.SLOW_RADIUS]
        outside = [z for z in cs if abs(z) >= ld.SLOW_RADIUS]
        paired = len(ld.pair_leading(ld.load(stem, N, eps)))
        inside_ok &= len(inside) == paired and len(inside) == len(ld.load(stem, N, eps).groups)
        slow_max, fast_min = max(slow_max, max(abs(z) for z in inside)), min(fast_min, min(abs(z) for z in outside))
        counts.append(len(inside))
    c('every fast group lies outside the slow circle', inside_ok and slow_max < ld.SLOW_RADIUS <= fast_min,
      f'at all 41 points the groups inside the circle are those paired with the frozen slow spectrum, {min(counts)} to {max(counts)} of them; '
      f'the largest slow modulus {slow_max:.4g}, the smallest fast one {fast_min:.4g}')
    # every duration, by step 7's rule, from the JSON apart from the loader
    worst, ts = 0.0, []
    for stem, N, eps in reads:
        raw = raw_point(stem, N, eps)
        slow = [(complex(*g['c']), g['cls']) for g in raw['groups'] if abs(complex(*g['c'])) < ld.SLOW_RADIUS]
        t_raw, t_ld = step7(slow), ld.duration(ld.load(stem, N, eps))
        worst = max(worst, abs(t_raw - t_ld) / t_ld)
        ts.append(t_ld)
    c("every duration reproduced by step 7's rule", worst == 0.0, f'41 durations from {min(ts):.1f} to {max(ts):.1f} time units, the largest relative difference {worst:.1e}')
    # the arms
    p16 = ld.load('C2a', 16, 1.0)
    for what, args in (('N = 16 for a read at N = 24', ('C2a', 24, 1.0)), ('eps = 1 for a read at eps = 2', ('C2a', 16, 2.0)),
                       ('another member', ('C2b', 16, 1.0))):
        try:
            ld.check(p16, *args)
            refused = False
        except ld.Refused:
            refused = True
        c(f'arm refused: {what}', refused, 'by its case, cutoff or amplitude, before any value')
    p16.sha = '0' * 64
    try:
        ld.check(p16, 'C2a', 16, 1.0)
        refused = False
    except ld.Refused:
        refused = True
    c('arm refused: a record that is not the pinned one', refused, 'by its SHA-256')
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
