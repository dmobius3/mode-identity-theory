"""Development: test 2's two thinnest reads, P5 at N = 32, eps = 2 and at N = 24, eps = 1, again at the conservative step
the dry run's coverage computes, dry.step_bound, in place of the free-field step test 2 takes. That step is the design's
section 5 step with C-bar from H(0) bounded by lambda eps, taken a tenth above: a lower bound on a member's h0, as the
free-field step is an upper one. Each read's system, carrier and directions are test 2's own, from the same seed stream,
so only the observation step changes. Synthetic linear systems only: no member and no rigid family.

Usage: python3 -I -B dev_read_step_bound.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import test_read as tr  # noqa: E402
import loader as ld  # noqa: E402
import dry  # noqa: E402  (its step bound and the prototype's REG, read only)

READS = (30, 27)


def main():
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)
    reads = ld.reads()
    for i in READS:
        stem, N, eps = reads[i]
        p = ld.load(stem, N, eps)
        h = dry.step_bound(dry.ct.REG, dry.member_slot(stem), N, p.lam, p.eps_reached)
        free = dry.free_h0(N)
        print(f'read {i}, {stem} at N = {N}, eps = {eps:g}: the step bound {h:.6f} against the free-field {free:.6f}, '
              f'{math.ceil(ld.duration(p) / h) + 1} observations against {math.ceil(ld.duration(p) / free) + 1}', flush=True)
        tr.one_read(i, stem, N, eps, np.random.default_rng([tr.SEED, i]), c, h0=h)
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
