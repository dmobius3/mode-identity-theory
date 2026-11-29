"""Development: the dry run at development sizes, a smoke of dry.py before its registered sizes (DRIVER_PLAN.md, test 1).
- **Its sizes:** N = 8 and 12 for the cubic's floors and the multi-level states at 12, at the prototype's development
  durations, TA = 5, T9 = 100 and T6 = 30.
- **Its rigid floors** are at N = 16 at the split's development points, ||phi||^2 = 0.5, and again at 2 in a context of
  its own; never at 1.
- **Its members' charges** are one run in each of R2, R4 and R5 at N = 12, 20,000 steps observed every 32, with no
  margin; these three runs are its schedule, as coverage's runs are the registered one's.

Development seed 7300505.

The checks:
- every floor is finite and below 1e-10, the rigid floors' cubic-off drift among them;
- the floors pass check_floors, each charges record its schedule's with its observations completed;
- the ceiling table passes check_ceilings.

The arms:
- a plan with one run's cubic on is refused before any context is made;
- check_ceilings refuses each of seven planted defects: a multi-level cutoff gone, a member's slot gone, a free mode's
  ceiling gone while another level of its slot keeps its own, a rigid key renamed, a reversibility ceiling of NaN, a
  member's charge ceiling of 1e30, and a step's rigid floor gone;
- check_floors refuses an energy ladder holding NaN, and a rigid floor's drift of NaN;
- check_floors refuses a charges record whose completed step count is zero, whose duration is 1e30, whose slot differs
  from its key's, or whose observations fall one short;
- qcontrols.ceiling refuses a floor that is not a number at least zero.

Usage: python3 -I -B -u dev_dry.py OUT_DIR"""
import copy
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dry  # noqa: E402
import qcontrols as qc  # noqa: E402

SEED = 7300505
P = dict(qc.QREG, seed=SEED, N1=(8, 12), NA=(12,), rigid_N=(16,), TA=5.0, T9=100.0, T6=30.0, time6=300, kappa=0.5)
P2 = dict(P, kappa=2.0)
H = dry.free_h0(12) / 32
CHARGES = [dict(slot=s, N=12, T=20000 * H, margin=0.0, h=H, steps=20000, every=32, reads=[]) for s in ('R2', 'R4', 'R5')]


def values(floors):
    for v in floors.get('A', {}).values():
        yield from (v['rev'], v['charge'], v['equiv'], v['energy'], *v['energy_ladder'])
    for B in floors['B'].values():
        for v in B.values():
            yield from (v['state_t5'], v['state_max'], v['energy'], v['energy_drift'])
    yield from floors.get('c3', {}).values()
    yield from (v['floor'] for v in floors.get('charges', {}).values())
    for v in floors.get('cubic', {}).values():
        yield from (v['phase'], v['right_su2'])


def refused(f, *a, **kw):
    try:
        f(*a, **kw)
        return False
    except (dry.Refused, ValueError):
        return True


def main():
    out = sys.argv[1]
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    floors = dry.dry(P, CHARGES, os.path.join(out, 'dry'), dev=True)
    with open(os.path.join(out, 'floors.json'), 'x', encoding='utf-8') as f:
        json.dump(floors, f, indent=1)
    cb = qc.QCtx(dict(P2, NB=16), os.path.join(out, 'dry_kappa2', 'rigid_16'), dev=True)
    B2 = {}
    for s in P2['rigid']:
        B2.update(dry.floor_B(cb, s))
    cb.clear()
    floors2 = dict(B={'16': B2})
    with open(os.path.join(out, 'floors_kappa2.json'), 'x', encoding='utf-8') as f:
        json.dump(floors2, f, indent=1)
    vs = list(values(floors)) + list(values(floors2))
    c('every floor finite and below 1e-10', all(math.isfinite(x) and 0 <= x < 1e-10 for x in vs), f'{len(vs)} floors, largest {max(vs):.2e}')
    try:
        dry.check_floors(floors, P, CHARGES)
        dry.check_floors(dict(floors, B=floors2['B']), P2, CHARGES)
        c('the floors whole, at both development points', True, f"{len(floors['A'])} multi-level, {sum(len(v) for v in floors['B'].values())} and "
          f"{len(B2)} rigid, {len(floors['c3'])} free modes, {len(floors['charges'])} members' slots, {len(floors['cubic'])} cubic")
    except dry.Refused as e:
        c('the floors whole, at both development points', False, str(e))
    table = dry.ceilings(floors)
    try:
        dry.check_ceilings(table, floors, P, CHARGES)
        c('the ceiling table whole, and its floors own', True, f"largest ceiling {max(v for k in ('c3', 'c4', 'c7', 'c8', 'members_c7') for v in table[k].values()):.1e}")
    except dry.Refused as e:
        c('the ceiling table whole, and its floors own', False, str(e))
    # the arms
    orig = dry.plan
    dry.plan = lambda P_, ch: [dict(s, cubic_on=True) if i == 0 else s for i, s in enumerate(orig(P_, ch))]
    arm_out = os.path.join(out, 'arm_cubic_on')
    try:
        dry.dry(P, CHARGES, arm_out, dev=True)
        r = False
    except dry.Refused:
        r = True
    finally:
        dry.plan = orig
    c('arm refused: a floor run with the cubic on, before any context', r and not os.path.exists(arm_out),
      f'refused {r}; its folder made {os.path.exists(arm_out)}')

    def planted(edit):
        t = copy.deepcopy(table)
        edit(t)
        return refused(dry.check_ceilings, t, floors, P, CHARGES)

    for what, edit in (('a multi-level cutoff gone', lambda t: t.update(c4={k: v for k, v in t['c4'].items() if '/12/' not in k})),
                       ("a member's slot gone", lambda t: t['members_c7'].pop('R5/12')),
                       ("a free mode's ceiling gone, R1's level 1, its level 11 kept", lambda t: t['c3'].pop('R1/12/1')),
                       ('a rigid key renamed, R1/strang/0 to R1/fake/99', lambda t: t['c5']['16'].update({'R1/fake/99': t['c5']['16'].pop('R1/strang/0')})),
                       ('a reversibility ceiling of NaN', lambda t: t['c4'].update({'R1/12/strang': float('nan')})),
                       ("a member's charge ceiling of 1e30", lambda t: t['members_c7'].update({'R4/12': 1e30}))):
        c(f'arm refused: {what}', planted(edit), 'by check_ceilings')
    f2 = copy.deepcopy(floors)
    f2['B']['16'].pop('R3/strang/4')
    c("arm refused: a step's rigid floor gone", refused(dry.check_ceilings, table, f2, P, CHARGES), 'by check_floors, inside check_ceilings')
    f3 = copy.deepcopy(floors)
    f3['A']['R2/12/strang']['energy_ladder'][3] = float('nan')
    c('arm refused: an energy ladder holding NaN', refused(dry.check_floors, f3, P, CHARGES), 'by check_floors')
    f5 = copy.deepcopy(floors)
    f5['B']['16']['R1/strang/2']['energy_drift'] = float('nan')
    c("arm refused: a rigid floor's drift of NaN", refused(dry.check_floors, f5, P, CHARGES), 'by check_floors')
    for what, edit in (('a completed step count of zero', lambda r: r.update(steps=0)),
                       ('a duration of 1e30', lambda r: r.update(T=1e30)),
                       ("a slot that differs from its key's, R2 under R4/12", lambda r: r.update(slot='R2')),
                       ('one observation short', lambda r: r.update(observations=r['observations'] - 1))):
        f6 = copy.deepcopy(floors)
        edit(f6['charges']['R4/12'])
        c(f'arm refused: a charges record with {what}', refused(dry.check_floors, f6, P, CHARGES), 'by check_floors')
    c('arm refused: a floor not a number at least zero', all(refused(qc.ceiling, x) for x in (float('nan'), -1e-15, True, float('inf'))),
      'NaN, below zero, a bool and infinity, each by qcontrols.ceiling')
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
