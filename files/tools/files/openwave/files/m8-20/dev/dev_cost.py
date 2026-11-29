"""Development: the cost, rebuilt from the schedules qcontrols.py and dry.py run, on the per-step times the timing run
measured (DEVLOG entry 24), with no evolution. INFERRED throughout:
- each part's steps times its measured per-step time;
- each observation at one diagnostics call, an upper bound for the dry run's charges-only observations;
- the members' steps at dry.step_bound, the amplitude step bound, not the free-field step.

The parts:
- the controls: controls 3, 4, 7 and 8 on control 4's runs, control 9's energy order at all six steps, and control 5's
  ladder with control 9's drift and control 6 on (R1)'s ladder in each rigid context;
- the dry run: the multi-level floors, the rigid floors at all six steps for the matched and the continuum-started waves,
  and the members' charges coverage at each slot and cutoff;
- the members' runs: two runs per direction at each step of their ladder, and Verlet's cross-check at h0 at N = 16.

Beside the core-hours it gives the wall time two ways: the idealized one, at four single-thread jobs; and the longest
single context, which on today's code runs on one job, so that the common gates take at least that long.

Usage: python3 -I -B dev_cost.py TIMING_OUT"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dry  # noqa: E402
import loader as ld  # noqa: E402
import qcontrols as qc  # noqa: E402
import score  # noqa: E402

LINE = re.compile(r'^(R\d) N=(\d+): m (\d+), r (\d+); .*?h0 ([\d.]+) \(w-bar [\d.]+\)(?:, rigid h0 ([\d.]+))?; step ([\d.]+) ms, '
                  r'cubic off ([\d.]+) us, diagnostics ([\d.]+) ms;')


def timings(path):
    T = {}
    for l in open(path, encoding='utf-8'):
        m = LINE.match(l)
        if m:
            s, N = m.group(1), int(m.group(2))
            T[(s, N)] = dict(h_ml=float(m.group(5)), h_rig=float(m.group(6)) if m.group(6) else None, fft=float(m.group(7)) / 1e3,
                             zero=float(m.group(8)) / 1e6, diag=float(m.group(9)) / 1e3, spinorial=s in ('R1', 'R2'))
    assert len(T) == 13, sorted(T)
    return T


def cost(T, P):
    L = P['ladder']
    rungs = sum(2 ** j for j in range(L))                              # 63: the six halving steps, h0 to h0/32
    parts = {}
    for N in P['NA']:
        for s in P['slots']:
            t = T[(s, N)]
            K = math.ceil(P['TA'] / t['h_ml'])
            maps = 4 if t['spinorial'] else 3
            parts[(f'context {"gates_R1_R3" if s in P["rigid"] else s}', f'controls 4, 7, 8 in {s} at {N}')] = K * (2 + maps) * t['fft'] + P['nobsA'] * t['diag']
            parts[(f'context {"gates_R1_R3" if s in P["rigid"] else s}', f'control 9 order in {s} at {N}')] = K * rungs * t['fft'] + L * P['nobsA'] * t['diag']
            parts[('dry', f'multi-level floors in {s} at {N}')] = K * (2 + maps + rungs) * t['zero'] + (L + 1) * P['nobsA'] * t['diag']
    for N in P['rigid_N']:
        for s in P['rigid']:
            t = T[(s, N)]
            K0, K6 = P['T9'] / t['h_rig'], math.ceil(P['T6'] / t['h_rig'])
            obs = P['T9'] / P['dtobs9']
            parts[(f'context gates_rigid_{N}', f'control 5 and 9 drift in {s} at {N}')] = (1 + rungs) * K0 * t['fft'] + L * obs * t['diag']
            parts[(f'context gates_rigid_{N}', f'control 6 in {s} at {N}')] = (1 + sum(score.LADDER)) * K6 * t['fft']
            parts[('dry', f'rigid floors in {s} at {N}')] = 2 * rungs * K0 * t['zero'] + 2 * L * obs * t['diag']
    for c in dry.coverage(P):
        t = T[(c['slot'], c['N'])]
        parts[('dry', f"members' charges in {c['slot']} at {c['N']}")] = c['steps'] * t['zero'] + (c['steps'] / c['every']) * t['diag']
    k_of = {'C3': 3, 'T3_R4': 2}
    for c in dry.coverage(P):
        t = T[(c['slot'], c['N'])]
        for r in c['reads']:
            fs = score.LADDER if r['finest'] > 1 else (1,)
            k = k_of.get(r['member'], 1)
            x = 2 * k * sum(r['T'] * f / r['h0_bound'] * t['fft'] + r['T'] / r['h0_bound'] * t['diag'] for f in fs)
            if c['N'] == 16:
                x += 2 * k * r['T'] / r['h0_bound'] * (t['fft'] + t['diag'])
            key = ('members', f"member {r['member']}")
            parts[key] = parts.get(key, 0.0) + x
    return parts


def main():
    T = timings(sys.argv[1])
    P = qc.QREG
    parts = cost(T, P)
    hours = lambda x: x / 3600
    groups = {}
    for (g, name), v in parts.items():
        groups[g] = groups.get(g, 0.0) + v
    print('the cost (INFERRED), core-hours, on the timing run\'s per-step times:')
    for (g, name), v in sorted(parts.items()):
        print(f'  {g}: {name}: {hours(v):.2f}')
    controls = sum(v for g, v in groups.items() if g.startswith('context'))
    total = controls + groups['dry'] + groups['members']
    print(f'in all, the controls: {hours(controls):.1f} core-hours')
    print(f"in all, the dry run: {hours(groups['dry']):.1f} core-hours")
    print(f"in all, the members' runs: {hours(groups['members']):.1f} core-hours")
    print(f'in all: {hours(total):.1f} core-hours; at four single-thread jobs, at least {hours(total) / 4:.1f} hours of wall time')
    top = max((g for g in groups if g.startswith('context')), key=lambda g: groups[g])
    print(f'the longest single context: {top[8:]}, {hours(groups[top]):.1f} core-hours, on one job as today\'s code runs it')
    for g in sorted(groups):
        if g.startswith('context'):
            print(f'  {g[8:]}: {hours(groups[g]):.1f} core-hours')
    return True


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
