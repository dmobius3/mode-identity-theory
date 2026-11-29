"""Development: the members' charges coverage at the registered sizes, planned from the stored records alone, with no
member continued and no evolution (dry.coverage; DRIVER_PLAN.md, test 1). The checks:
- every read's step bound lies below the free-field step, as the step does at amplitude;
- at some slot and cutoff, the longest-duration read differs from the read with the most steps, and the coverage run
  reaches both;
- every member slot and cutoff the terms read has its coverage run;
- check_coverage refuses a run at a finer step or for a longer duration than its coverage, and admits one inside it.

The arm: the coverage planned at the free-field step, as piece 2's first version planned it, which the first check
refuses.

Usage: python3 -I -B dev_coverage.py"""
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


def main():
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    cover = dry.coverage(qc.QREG)
    print('slot   N        T        step      steps   every   reads')
    for x in cover:
        print(f"{x['slot']:4s} {x['N']:3d} {x['T']:8.1f}  {x['h']:.6f}  {x['steps']:9d}  {x['every']:5d}   {len(x['reads'])}", flush=True)
    for name, ok, det in checks(cover):
        c(name, ok, det)
    x = max(cover, key=lambda x: x['steps'])
    out = []
    for what, T, h in (('inside', x['T'], x['h']), ('a finer step', x['T'], 0.99 * x['h']), ('a longer duration', 1.01 * x['T'], x['h'])):
        try:
            dry.check_coverage(cover, x['slot'], x['N'], T, h)
            out.append((what, 'admitted'))
        except dry.Refused:
            out.append((what, 'refused'))
    c('check_coverage admits a run inside its coverage, and refuses a finer step and a longer duration',
      out == [('inside', 'admitted'), ('a finer step', 'refused'), ('a longer duration', 'refused')], f"{x['slot']}/{x['N']}: {out}")
    try:
        dry.check_coverage(cover, 'R3', 16, 1.0, 1.0)
        none = False
    except dry.Refused:
        none = True
    c('check_coverage refuses a slot and cutoff with no coverage', none, 'R3 at N = 16')
    orig = dry.step_bound
    dry.step_bound = lambda P, slot, N, lam, eps: dry.free_h0(N)
    try:
        red = not checks(dry.coverage(qc.QREG))[0][1]
    finally:
        dry.step_bound = orig
    c('arm refused: the coverage at the free-field step', red, 'the first check red')
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
