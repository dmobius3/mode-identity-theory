"""Development: the failures' interface, qcontrols.run_context, on stand-in controls with no evolution (DRIVER_PLAN.md,
item 4). It reads no floor, since every stand-in passes or fails at once and every real control it holds is skipped
before it reads one. Development seed 7300707, which no stand-in draws from.

The checks:
- control 4 run past C-bar keeps its cause, controls 7 and 8 are skipped and control 9 runs; with the stop, the context
  ends at control 4;
- control 5 run past C-bar leaves control 9's drift skipped; with the stop, the context ends at control 5;
- a control 4 that passes but leaves its runs incomplete: controls 7 and 8 are skipped and the first skip is named;
  with the stop, the context ends at control 7, the skip;
- a registered call without the stop is refused before any context is made, and qcontrols.run refuses a registered
  call.

Usage: python3 -I -B -u dev_interface.py OUT_DIR"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))         # dev_dry, beside this script
import qcontrols as qc  # noqa: E402
import dev_dry  # noqa: E402  (the same development sizes)

SEED = 7300707
P = dict(dev_dry.P, seed=SEED)
FLOORS = dict(A={}, B={'16': {}}, c3={}, charges={}, cubic={})      # read by no stand-in, and by no skipped control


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
    out = sys.argv[1]
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    multi = (('c3', standin_ok), ('c4', standin_ceiling), ('c7', qc.c7), ('c8', qc.c8), ('c9', standin_ok))
    rig = (('c5', standin_ceiling), ('c6', standin_ok), ('c9', qc.c9_drift))
    a, fa = qc.run_context('c4_dev', dict(P, slots=('R4',)), multi, FLOORS, out, True, stop_on_failure=False)
    b, fb = qc.run_context('c4_stop', dict(P, slots=('R4',)), multi, FLOORS, out, True, stop_on_failure=True)
    c("a control 4 run past C-bar: its cause kept, controls 7 and 8 skipped and control 9 run; with the stop, the context ends there",
      fa == 'c4' and 'stand-in' in a['c4']['ceiling'] and a['c4']['passed'] is False and 'skipped' in a['c7'] and 'skipped' in a['c8']
      and a['c9']['passed'] is True and fb == 'c4' and list(b) == ['c3', 'c4'],
      f"development {list(a)}, first {fa}; stopped {list(b)}, first {fb}; its cause: {a['c4']['ceiling']}")
    d, fd = qc.run_context('c5_dev', dict(P, NB=16), rig, FLOORS, out, True, stop_on_failure=False)
    e, fe = qc.run_context('c5_stop', dict(P, NB=16), rig, FLOORS, out, True, stop_on_failure=True)
    c("a control 5 run past C-bar: control 9's drift skipped; with the stop, the context ends there",
      fd == 'c5' and 'stand-in' in d['c5']['ceiling'] and d['c6']['passed'] is True and 'skipped' in d['c9'] and fe == 'c5'
      and list(e) == ['c5'], f'development {list(d)}, first {fd}; stopped {list(e)}, first {fe}')
    quiet = (('c3', standin_ok), ('c4', standin_ok), ('c7', qc.c7), ('c8', qc.c8), ('c9', standin_ok))
    g, fg = qc.run_context('skip_dev', dict(P, slots=('R4',)), quiet, FLOORS, out, True, stop_on_failure=False)
    k, fk = qc.run_context('skip_stop', dict(P, slots=('R4',)), quiet, FLOORS, out, True, stop_on_failure=True)
    c('a control 4 that passes with its runs incomplete: controls 7 and 8 skipped, the first skip named; with the stop, the context ends at it',
      g['c4']['passed'] is True and 'skipped' in g['c7'] and 'skipped' in g['c8'] and fg == 'c7' and fk == 'c7'
      and list(k) == ['c3', 'c4', 'c7'], f'development {list(g)}, first {fg}; stopped {list(k)}, first {fk}')
    made = os.path.join(out, 'registered_no_stop')
    no_stop = refused(qc.run_context, 'registered_no_stop', dict(P, slots=('R4',)), quiet, FLOORS, out, False, stop_on_failure=False)
    c('arm refused: a registered context without the stop, before any context is made', no_stop and not os.path.exists(made),
      f'refused {no_stop}; its folder made {os.path.exists(made)}')
    c('arm refused: qcontrols.run called as the registered run', refused(qc.run, P, FLOORS, os.path.join(out, 'registered_run'), dev=False),
      'it is for development runs')
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
