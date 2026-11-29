"""Development: the members' charges coverage at the registered sizes, planned from the stored records alone, with no
member continued and no evolution (dry.coverage; DRIVER_PLAN.md, test 1). The checks:
- every read's step bound lies below the free-field step, as the step does at amplitude;
- at some slot and cutoff, the longest-duration read differs from the read with the most steps, and the coverage run
  reaches both;
- every member slot and cutoff the terms read has its coverage run;
- every read's m = ||c0||^2 lies below its eps, so that lambda eps bounds its carrier's energy, H(0) = lambda m - V4;
- each coverage run ends at least one free-field step after its longest read, the margin a run rounded up to whole
  observation blocks of h0 needs;
- check_coverage, on a completed charges record built from the schedule as the dry run writes it, at the slot and
  cutoff with the most steps:
  - admits the longest read's own run there, at its bound over its finest step;
  - admits the longest read run at the coarsest step a member can take there, the free-field h0 over its finest step,
    rounded up to a whole observation block of that h0, which ends past the longest duration;
  - refuses a finer step, a run one step past the record's end, a step count that is not a whole number, and a slot
    and cutoff with no record.

The arms:
- the coverage planned at the free-field step, as piece 2's first version planned it, which the first check refuses;
- a read whose m exceeds its eps, which coverage refuses;
- a record without the margin, which refuses the run rounded up to a whole observation block.

Usage: python3 -I -B dev_coverage.py"""
import copy
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dry  # noqa: E402
import qcontrols as qc  # noqa: E402


def checks(cover):
    reads = [(c['slot'], c['N'], r) for c in cover for r in c['reads']]
    below = all(r['h0_bound'] < r['free_h0'] for _, _, r in reads)
    split = []
    for c in cover:
        longest = max(c['reads'], key=lambda r: r['T'])
        most = max(c['reads'], key=lambda r: r['steps'])
        if (longest['member'], longest['eps']) != (most['member'], most['eps']):
            split.append(f"{c['slot']}/{c['N']}: longest {longest['member']} eps={longest['eps']:g}, most steps {most['member']} eps={most['eps']:g}")
    reach = all(c['T'] >= r['T'] and c['steps'] >= r['steps'] for c in cover for r in c['reads'])
    every = {f"{c['slot']}/{c['N']}" for c in cover} == dry.member_keys()
    return [('every read steps below the free-field step', below, f'{len(reads)} reads, the bound at most '
             f"{max(r['h0_bound'] / r['free_h0'] for _, _, r in reads):.3f} of the free-field step"),
            ('the longest read and the most steps differ somewhere, and the coverage reaches both', bool(split) and reach,
             '; '.join(split[:3]) or 'nowhere'),
            ('every member slot and cutoff covered', every, ', '.join(f"{c['slot']}/{c['N']}" for c in cover))]


def verdict(charges, slot, N, steps, h):
    try:
        dry.check_coverage(charges, slot, N, steps, h)
        return 'admitted'
    except dry.Refused:
        return 'refused'


def main():
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    cover = dry.coverage(qc.QREG)
    print('slot   N        T   margin      step      steps   every   reads')
    for x in cover:
        print(f"{x['slot']:4s} {x['N']:3d} {x['T']:8.1f} {x['margin']:8.5f}  {x['h']:.6f}  {x['steps']:9d}  {x['every']:5d}   {len(x['reads'])}", flush=True)
    for name, ok, det in checks(cover):
        c(name, ok, det)
    rs = [(f"{r['member']} eps={r['eps']:g} N={x['N']}", r['m'] / r['eps_reached']) for x in cover for r in x['reads']]
    lo, hi = min(rs, key=lambda q: q[1]), max(rs, key=lambda q: q[1])
    c("every read's m below its eps, so lambda eps bounds its energy", all(q < 1 for _, q in rs),
      f'{len(rs)} reads, m/eps from {lo[1]:.4f} ({lo[0]}) to {hi[1]:.4f} ({hi[0]})')
    gap = [x['steps'] * x['h'] - max(r['T'] for r in x['reads']) - x['margin'] for x in cover]
    c('each coverage run ends at least one free-field step after its longest read',
      all(g >= 0 for g in gap) and all(x['margin'] == dry.free_h0(x['N']) for x in cover), f'the smallest excess {min(gap):.2e}')
    # check_coverage on a completed record, as the dry run writes it
    x = max(cover, key=lambda x: x['steps'])
    key = f"{x['slot']}/{x['N']}"
    charges = {key: dict(x, part='charges', cubic_on=False, floor=0.0, observations=x['steps'] // x['every'])}
    rl = max(x['reads'], key=lambda r: r['T'])
    f = rl['finest']
    h_own = rl['h0_bound'] / f
    k_own = int(math.ceil(rl['T'] / h_own))
    h_free = dry.free_h0(x['N']) / f
    k_al = int(math.ceil(math.ceil(rl['T'] / h_free) / f)) * f
    cases = [('its own run', k_own, h_own), ('rounded up to a whole observation block at the free-field h0', k_al, h_free),
             ('a finer step', 10, 0.99 * x['h']), ('one step past the end', x['steps'] + 1, x['h']),
             ('a step count not a whole number', float(k_own), h_own), ('a step count of True', True, h_own)]
    out = [(what, verdict(charges, x['slot'], x['N'], k, h)) for what, k, h in cases]
    want = ['admitted', 'admitted', 'refused', 'refused', 'refused', 'refused']
    c('check_coverage on a completed record: admits the longest read and its observation-aligned run, refuses the rest',
      [v for _, v in out] == want and k_al * h_free > x['T'],
      f"{key}, {rl['member']} eps={rl['eps']:g} at T {rl['T']:.1f}: {out}; the aligned run ends at {k_al * h_free:.3f}, "
      f"past {x['T']:.3f}")
    c('check_coverage refuses a slot and cutoff with no record', verdict(charges, 'R3', 16, 10, 1.0) == 'refused', 'R3 at N = 16')
    # the arms
    orig = dry.step_bound
    dry.step_bound = lambda P, slot, N, lam, eps: dry.free_h0(N)
    try:
        red = not checks(dry.coverage(qc.QREG))[0][1]
    finally:
        dry.step_bound = orig
    c('arm refused: the coverage at the free-field step', red, 'the first check red')
    first = dry.ld.reads()[0]
    load = dry.ld.load

    def above(stem, N, eps):
        p = load(stem, N, eps)
        if (stem, N, eps) == tuple(first):
            p = copy.copy(p)
            p.m = 2 * p.eps_reached
        return p

    dry.ld.load = above
    try:
        dry.coverage(qc.QREG)
        refused_m = False
    except dry.Refused:
        refused_m = True
    finally:
        dry.ld.load = load
    c('arm refused: a read whose m exceeds its eps', refused_m, f'{first[0]} at N = {first[1]}, eps = {first[2]:g}, by coverage')
    bare = {key: dict(charges[key], steps=int(math.ceil(x['T'] / x['h'])))}
    c('arm refused: a record without the margin, against the observation-aligned run',
      verdict(bare, x['slot'], x['N'], k_al, h_free) == 'refused', f"{key}: its {bare[key]['steps']} steps end at {bare[key]['steps'] * x['h']:.3f}")
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
