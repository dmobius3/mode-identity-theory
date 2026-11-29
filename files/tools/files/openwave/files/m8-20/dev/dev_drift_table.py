"""Development: control 9's drift near the floor at the registered sizes, estimated from stored records alone, with no
state evolved (DRIVER_PLAN.md, test 1; DEVLOG entries 27 and 32).

Control 9 reads the drift of the continuum-started rigid wave's energy at each step of control 5's ladder, over 2,000
time units, wherever its largest oscillation A exceeds ten floors F, and passes a read step when its drift D is at most
1e-2 of A (qcontrols.c9_drift). For each rigid slot, cutoff and step of the full dry run (entry 32), this gives:
- F, that wave's energy floor with the cubic off, and D0, its drift there, from the dry run's floors.json;
- A_est = C h^4, the largest oscillation with the cubic on at the rigid point, at the dry run's step h (INFERRED);
- A_est/F, against the ten floors above which control 9 reads the step;
- D0/(0.01 A_est), the cubic-off drift against the line a read step's drift is held to.

C is fitted per slot from the prototype's registered record at the rigid point, record/09_c9.json, at N = 12 over
2,000 time units: the median of A/h^4 over its five steps of the splitting, where A falls sixteenfold at each halving.
Taking C as independent of N is INFERRED: no record holds the rigid point at N = 16 or 24. The development smoke's
records at N = 16 over 100 time units, at the split's points 0.5 and 2 (entry 27), give a check: if C is a power of
kappa, their geometric mean is C at 1, to be set beside the record's at N = 12.

The registered run's state has its own direction on E0, so its steps differ from the dry run's a little, and its drift
is its own; D0 stands in for it as the round-off drift's scale, not its value.

Usage: python3 -I -B dev_drift_table.py FLOORS_JSON PROTOTYPE_C9 SMOKE_C9_KAPPA_05 SMOKE_C9_KAPPA_2"""
import json
import math
import statistics
import sys

READ_FLOORS = 10.0            # control 9 reads a step whose largest oscillation exceeds ten floors (REG's floor)
DRIFT_LINE = 1e-2             # ... and holds its drift to 1e-2 of that oscillation (REG's drift)


def strang_rows(path):
    with open(path, encoding='utf-8') as f:
        r = json.load(f)
    rows = {x['slot']: x for x in r['result']['rows'] if x.get('part') == 'energy drift' and x.get('kind') == 'strang'}
    return r['params'], rows


def coefficients(rows):
    return {s: [d['largest'] / d['h'] ** 4 for d in x['drift']] for s, x in rows.items()}


def main():
    floors_path, proto, smoke05, smoke2 = sys.argv[1:5]
    with open(floors_path, encoding='utf-8') as f:
        B = json.load(f)['B']
    pp, pr = strang_rows(proto)
    assert pp['kappa'] == 1.0 and pp['NB'] == 12 and pp['T9'] == 2000.0, 'the prototype record is not at the rigid point'
    assert pp['floor'] == READ_FLOORS and pp['drift'] == DRIFT_LINE
    halving = {s: [x['drift'][i]['largest'] / x['drift'][i + 1]['largest'] for i in range(len(x['drift']) - 1)] for s, x in pr.items()}
    C = {s: statistics.median(v) for s, v in coefficients(pr).items()}
    print("the prototype's registered record, at kappa = 1, N = 12, over 2,000 time units, the splitting:")
    for s in sorted(pr):
        cs = coefficients(pr)[s]
        print(f"  {s}: A/h^4 from {min(cs):.4e} to {max(cs):.4e}, median C = {C[s]:.4e}; A's ratio at each halving "
              + ', '.join(f'{q:.2f}' for q in halving[s]), flush=True)
    s05, r05 = strang_rows(smoke05)
    s2, r2 = strang_rows(smoke2)
    assert (s05['kappa'], s2['kappa'], s05['NB'], s2['NB']) == (0.5, 2.0, 16, 16)
    print(f"the check, the development smoke at N = 16 over {s05['T9']:.0f} time units:")
    for s in sorted(pr):
        c05, c2 = statistics.median(coefficients(r05)[s]), statistics.median(coefficients(r2)[s])
        g = math.sqrt(c05 * c2)
        print(f'  {s}: C at kappa 0.5 {c05:.4e} and at 2 {c2:.4e}, so kappa^{math.log(c2 / c05) / math.log(4):.2f}; '
              f'their geometric mean {g:.4e}, {g / C[s]:.3f} of the record\'s C at N = 12', flush=True)
    print('the registered sizes, kappa = 1 over 2,000 time units, at the dry run\'s steps (INFERRED):')
    print('  cutoff slot step: h, F, D0, A_est, A_est/F, read, D0/(0.01 A_est)', flush=True)
    worst = []
    for N in sorted(B, key=int):
        for key, v in B[N].items():
            slot, kind, j = key.split('/')
            A = C[slot] * v['h'] ** 4
            read = A > READ_FLOORS * v['energy']
            q = v['energy_drift'] / (DRIFT_LINE * A)
            if read:
                worst.append((q, N, key, A / v['energy']))
            print(f"  N={N} {slot} h0/{2 ** int(j)}: h {v['h']:.5f}, F {v['energy']:.2e}, D0 {v['energy_drift']:.2e}, A_est {A:.2e}, "
                  f"A_est/F {A / v['energy']:.3g}, {'read' if read else 'not read'}, D0/(0.01 A_est) {q:.3g}", flush=True)
    worst.sort(reverse=True)
    print('the read steps where D0 exceeds 1e-2 of A_est: '
          + ('; '.join(f'N={N} {k}, {q:.3g} of the line at {af:.3g} floors' for q, N, k, af in worst if q > 1) or 'none'), flush=True)
    return True


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
