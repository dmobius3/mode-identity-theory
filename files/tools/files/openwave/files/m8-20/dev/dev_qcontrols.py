"""Development: the controls' contexts at development sizes, a smoke of qcontrols.py before its registered sizes
(DRIVER_PLAN.md, item 4). It runs every context in THE RUN's order on the floors a development dry run measured
(dev_dry.py), from development seed 7300606, as the registered controls will run from the registered seed on the frozen
floors. The rigid families are read at the split's development points: ||phi||^2 = 0.5 at N = 16 in the full run, and
again at 2 in a rigid context of its own; never at 1.

The checks:
- every context runs each of its controls, and each result's verdict is a Python bool;
- each round-off row carries its ceiling, the larger of 1e-10 and ten floors;
- control 6's copy of the read agrees with controls.perturbed_run at h0, which qcontrols checks as it runs.

The arms:
- control 6's kick at half its factor, at h0 in R1, leaves some frequency outside b + 2|e(h0)| of its exact value, with
  b = 1e-3 of the exact value and e(h0) the unmutated read's error, as the registered arm reads it;
- the split refuses, before any evolution, a development rigid context at ||phi||^2 = 1 or at N = 12, and qcontrols.run
  refuses a registered call;
- stand-in failures, with no evolution:
  - control 4 run past C-bar: its cause kept, controls 7 and 8 skipped rather than run on its incomplete runs, and
    control 9 run;
  - control 5 run past C-bar: control 9's drift skipped;
  - with stop_on_failure, as the registered driver calls it, each context ends at its failure.

Usage: python3 -I -B -u dev_qcontrols.py FLOORS_JSON FLOORS_KAPPA2_JSON OUT_DIR"""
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
WANT = {'gates_c1_c2': ('c1', 'c2'), 'gates_R1_R3': ('c3', 'c4', 'c7', 'c8', 'c9'), 'gates_rigid_16': ('c5', 'c6', 'c9'),
        'R2': ('c3', 'c4', 'c7', 'c8', 'c9'), 'R4': ('c3', 'c4', 'c7', 'c8', 'c9'), 'R5': ('c3', 'c4', 'c7', 'c8', 'c9')}


def standin_ok(ctx, floors):
    return dict(passed=True, rows=[], standin=True)


def standin_ceiling(ctx, floors):
    raise qc.ta.Ceiling('stand-in: ||c||^2 above C-bar at step 7')


def refused(f, *a, **kw):
    try:
        f(*a, **kw)
        return False
    except ValueError:
        return True


def main():
    floors_path, floors2_path, out = sys.argv[1:4]
    with open(floors_path, encoding='utf-8') as f:
        floors = json.load(f)
    with open(floors2_path, encoding='utf-8') as f:
        floors2 = dict(floors, B=json.load(f)['B'])
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    r = qc.run(P, floors, out, dev=True)
    r2 = qc.run(dict(P, kappa=2.0), floors2, os.path.join(out, 'kappa2'), dev=True, only=['gates_rigid_16'])
    c('every context runs each of its controls', {k: tuple(v) for k, v in r.items()} == WANT and tuple(r2['gates_rigid_16']) == WANT['gates_rigid_16'],
      f'{sorted(r)}, and the rigid context again at 2')
    verdicts = {f'{k}/{n}': x.get('passed') for k, v in r.items() for n, x in v.items()}
    verdicts.update({f'kappa2/gates_rigid_16/{n}': x.get('passed') for n, x in r2['gates_rigid_16'].items()})
    c("every control's verdict a Python bool", all(type(x) is bool for x in verdicts.values()),
      ', '.join(f'{k} {"pass" if x else "FAIL" if x is False else x}' for k, x in verdicts.items()))
    rows = [row for v in r.values() for n, x in v.items() if n in ('c3', 'c4', 'c7', 'c8') for row in x['rows']]
    c('each round-off row on its ceiling, the larger of 1e-10 and ten floors',
      rows and all(row['ceiling'] == max(1e-10, 10 * row['floor']) for row in rows), f'{len(rows)} rows')
    c5 = r['gates_rigid_16']['c5']['rows'] + r2['gates_rigid_16']['c5']['rows']
    c("control 5's matched waves on their ceilings", all(x['matched_ceiling'] == max(1e-10, 10 * x['matched_floor']) for x in c5),
      ', '.join(f"{x['slot']} {x['matched']['max']:.1e} against {x['matched_ceiling']:.1e}" for x in c5))
    # the arm: the kick at half its factor, at h0 in R1, against the unmutated read at h0
    c6 = {x['slot']: x for x in r['gates_rigid_16']['c6']['rows']}
    ctx = qc.QCtx(dict(P, NB=16), os.path.join(out, 'arm_kick_half'), dev=True)
    half = qc.c6(ctx, qc.floors_for(floors, ctx.P), factor=0.5, slots=('R1',), steps=(1,))['rows'][0]['reads']['1']
    unm = c6['R1']['reads']['1']
    exp = np.asarray(unm['expected'])
    e0 = np.abs(np.asarray(unm['full']['frequencies']) - exp)
    fh = np.asarray(half['full']['frequencies'])
    outside = (not half['full']['read']) or bool(np.any(np.abs(fh - exp) > 1e-3 * exp + 2 * e0))
    c('arm refused: the kick at half its factor, at h0 in R1', outside,
      f"read {half['full']['read']}; frequencies {', '.join(f'{x:.6f}' for x in fh)} against {', '.join(f'{x:.6f}' for x in exp)}")
    # the split, before any evolution
    split = []
    for what, Pc in (('at 1', dict(P, kappa=1.0, NB=16)), ('at N = 12', dict(P, NB=12))):
        cx = qc.QCtx(Pc, os.path.join(out, 'arm_split_' + what.replace(' ', '_').replace('=', '')), dev=True)
        split.append((what, refused(qc.c5, cx, qc.floors_for(floors, dict(Pc, NB=16))) and refused(qc.c6, cx, None)))
    c('arm refused: a development rigid context outside the split, before any evolution', all(ok for _, ok in split), f'{split}')
    c('arm refused: qcontrols.run called as the registered run', refused(qc.run, P, floors, os.path.join(out, 'arm_registered'), dev=False), 'it is for development runs')
    # stand-in failures, with no evolution
    multi = (('c3', standin_ok), ('c4', standin_ceiling), ('c7', qc.c7), ('c8', qc.c8), ('c9', standin_ok))
    rig = (('c5', standin_ceiling), ('c6', standin_ok), ('c9', qc.c9_drift))
    a, fa = qc.run_context('standin_c4_dev', dict(P, slots=('R4',)), multi, floors, out, True, stop_on_failure=False)
    b, fb = qc.run_context('standin_c4_stop', dict(P, slots=('R4',)), multi, floors, out, True, stop_on_failure=True)
    d, fd = qc.run_context('standin_c5_dev', dict(P, NB=16), rig, floors, out, True, stop_on_failure=False)
    e, fe = qc.run_context('standin_c5_stop', dict(P, NB=16), rig, floors, out, True, stop_on_failure=True)
    ok4 = (fa == 'c4' and 'stand-in' in a['c4']['ceiling'] and 'skipped' in a['c7'] and 'skipped' in a['c8'] and a['c9']['passed'] is True
           and fb == 'c4' and list(b) == ['c3', 'c4'])
    ok5 = (fd == 'c5' and 'stand-in' in d['c5']['ceiling'] and d['c6']['passed'] is True and 'skipped' in d['c9'] and fe == 'c5' and list(e) == ['c5'])
    c("a control 4 run past C-bar: its cause kept, controls 7 and 8 skipped; with the stop, the context ends there", ok4,
      f"development {list(a)}, {a['c7'].get('skipped')}; stopped {list(b)}")
    c("a control 5 run past C-bar: control 9's drift skipped; with the stop, the context ends there", ok5,
      f"development {list(d)}; stopped {list(e)}")
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
