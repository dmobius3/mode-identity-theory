"""Development: the dry run at development sizes, a smoke of dry.py before its registered sizes (DRIVER_PLAN.md, test 1).
N = 8 and 12 for the cubic's floors, the multi-level states at 12 and the rigid families at 12, at the prototype's
development durations: TA = 5, T9 = 100 and T6 = 30. Its charges run is 20,000 steps in R4 at N = 12, observed every 32.
Development seed 7300505. The checks: every floor is finite and below 1e-10; the ceiling table passes check_ceilings.
The arms: a plan with one run's cubic on is refused before any context is made; and ceiling tables missing a
multi-level cutoff or a member's cutoff are each refused.

Usage: python3 -I -B -u dev_dry.py OUT_DIR"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dry  # noqa: E402
import qcontrols as qc  # noqa: E402

SEED = 7300505
P = dict(qc.QREG, seed=SEED, N1=(8, 12), NA=(12,), rigid_N=(12,), TA=5.0, T9=100.0, T6=30.0, time6=300)
CHARGES = [dict(slot='R4', N=12, steps=20000, every=32, h=dry.free_h0(12) / 32, member='development', eps=0.0, T=20000 * dry.free_h0(12) / 32)]


def values(floors):
    for part in ('A',):
        for v in floors[part].values():
            yield from (v['rev'], v['charge'], v['equiv'], v['energy'], *v['energy_ladder'])
    for B in floors['B'].values():
        for v in B.values():
            yield from (v['state_t5'], v['state_max'], v['energy'])
    yield from floors['c3'].values()
    yield from (v['floor'] for v in floors['charges'].values())
    for v in floors['cubic'].values():
        yield from (v['phase'], v['right_su2'])


def main():
    out = sys.argv[1]
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    floors = dry.dry(P, CHARGES, os.path.join(out, 'dry'), dev=True)
    with open(os.path.join(out, 'floors.json'), 'x', encoding='utf-8') as f:
        json.dump(floors, f, indent=1)
    vs = list(values(floors))
    c('every floor finite and below 1e-10', all(math.isfinite(x) and 0 <= x < 1e-10 for x in vs), f'{len(vs)} floors, largest {max(vs):.2e}')
    table = dry.ceilings(floors)
    try:
        dry.check_ceilings(table, P, member_cutoffs=(12,))
        c('the ceiling table holds every slot and cutoff', True, f"{sum(len(v) for k, v in table.items() if k in ('c3', 'c4', 'c7', 'c8'))} multi-level ceilings, "
          f"largest {max(v for k in ('c3', 'c4', 'c7', 'c8') for v in table[k].values()):.1e}")
    except dry.Refused as e:
        c('the ceiling table holds every slot and cutoff', False, str(e))
    # the arms
    orig = dry.plan
    dry.plan = lambda P_, ch: [dict(s, cubic_on=True) if i == 0 else s for i, s in enumerate(orig(P_, ch))]
    arm_out = os.path.join(out, 'arm_cubic_on')
    try:
        dry.dry(P, CHARGES, arm_out, dev=True)
        refused = False
    except dry.Refused:
        refused = True
    finally:
        dry.plan = orig
    c('arm refused: a floor run with the cubic on, before any context', refused and not os.path.exists(arm_out),
      f'refused {refused}; its folder made {os.path.exists(arm_out)}')
    for what, cut in (('a multi-level cutoff', lambda t: dict(t, c4={k: v for k, v in t['c4'].items() if '/12/' not in k})),
                      ("a member's cutoff", lambda t: dict(t, members_c7={}))):
        try:
            dry.check_ceilings(cut(table), P, member_cutoffs=(12,))
            ok = False
        except dry.Refused:
            ok = True
        c(f'arm refused: a ceiling table missing {what}', ok, 'by check_ceilings')
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
