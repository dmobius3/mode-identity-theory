"""Development: the controls' contexts at development sizes, a smoke of qcontrols.py before its registered sizes
(DRIVER_PLAN.md, item 4). It runs every context in THE RUN's order on the floors a development dry run measured
(dev_dry.py), at that run's sizes and durations, from development seed 7300606, as the registered controls will run from
the registered seed on the frozen floors. The checks:
- every context runs each of its controls, and each result's verdict is a Python bool;
- the copy of control 6's read agrees with controls.perturbed_run at h0, which qcontrols checks as it runs;
- each round-off row carries its ceiling, the larger of 1e-10 and ten floors.

The arm: control 6's kick at half its factor, at h0 in R1, leaves some frequency outside b + 2|e(h0)| of its exact
value. Here b = 1e-3 of the exact value, and e(h0) is the unmutated read's error, as the registered arm reads it.

Usage: python3 -I -B -u dev_qcontrols.py FLOORS_JSON OUT_DIR"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))         # dev_dry, beside this script
import numpy as np  # noqa: E402
import qcontrols as qc  # noqa: E402
import dev_dry  # noqa: E402  (the same development sizes and durations)

SEED = 7300606
P = dict(dev_dry.P, seed=SEED)
WANT = {'gates_c1_c2': ('c1', 'c2'), 'gates_R1_R3': ('c3', 'c4', 'c7', 'c8', 'c9'), 'gates_rigid_12': ('c5', 'c6', 'c9'),
        'R2': ('c3', 'c4', 'c7', 'c8', 'c9'), 'R4': ('c3', 'c4', 'c7', 'c8', 'c9'), 'R5': ('c3', 'c4', 'c7', 'c8', 'c9')}


def main():
    floors_path, out = sys.argv[1:3]
    with open(floors_path, encoding='utf-8') as f:
        floors = json.load(f)
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    r = qc.run(P, floors, out, dev=True)
    c('every context runs each of its controls', {k: tuple(v) for k, v in r.items()} == WANT, f'{sorted(r)}')
    verdicts = {f'{k}/{n}': x.get('passed') for k, v in r.items() for n, x in v.items()}
    c("every control's verdict a Python bool", all(type(x) is bool for x in verdicts.values()),
      ', '.join(f'{k} {"pass" if x else "FAIL" if x is False else x}' for k, x in verdicts.items()))
    rows = [(k, n, row) for k, v in r.items() for n, x in v.items() if n in ('c3', 'c4', 'c7', 'c8') for row in x['rows']]
    c('each round-off row on its ceiling, the larger of 1e-10 and ten floors',
      rows and all(row['ceiling'] == max(1e-10, 10 * row['floor']) for _, _, row in rows), f'{len(rows)} rows')
    c5 = r['gates_rigid_12']['c5']['rows']
    c("control 5's matched waves on their ceilings", all(x['matched_ceiling'] == max(1e-10, 10 * x['matched_floor']) for x in c5),
      ', '.join(f"{x['slot']} {x['matched']['max']:.1e} against {x['matched_ceiling']:.1e}" for x in c5))
    # the arm: the kick at half its factor, at h0 in R1, against the unmutated read at h0
    c6 = {x['slot']: x for x in r['gates_rigid_12']['c6']['rows']}
    ctx = qc.QCtx(dict(P, NB=12), os.path.join(out, 'arm_kick_half'), dev=True)
    half = qc.c6(ctx, qc.floors_for(floors, ctx.P), factor=0.5, slots=('R1',), steps=(1,))['rows'][0]['reads']['1']
    unm = c6['R1']['reads']['1']
    exp = np.asarray(unm['expected'])
    e0 = np.abs(np.asarray(unm['full']['frequencies']) - exp)
    fh = np.asarray(half['full']['frequencies'])
    outside = (not half['full']['read']) or bool(np.any(np.abs(fh - exp) > 1e-3 * exp + 2 * e0))
    c('arm refused: the kick at half its factor, at h0 in R1', outside,
      f"read {half['full']['read']}; frequencies {', '.join(f'{x:.6f}' for x in fh)} against {', '.join(f'{x:.6f}' for x in exp)}")
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
