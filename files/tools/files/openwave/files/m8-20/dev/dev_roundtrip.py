"""Development: the floors' JSON round trip, with no evolution (DRIVER_PLAN.md, test 1). write_guard.py will read the
dry run's floors back from floors.json and hold them to check_floors and check_ceilings, whose schedule test compares
each field's type as well as its value. The checks:
- every field of the registered coverage schedule, dry.coverage at the terms' reads, is a plain Python value: a str, an
  int that is not a bool, a float, or a list or dict of these;
- that schedule survives a JSON round trip unchanged, field for field and type for type;
- entry 28's development dry run's floors, read back from its floors.json and floors_kappa2.json, pass check_floors at
  both development points, and their ceilings pass check_ceilings.

The arm: the development schedule with one step count a numpy integer, as a numpy scalar in coverage would make it,
which check_floors refuses against the read-back record.

Usage: python3 -I -B dev_roundtrip.py FLOORS_JSON FLOORS_KAPPA2_JSON"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))         # dev_dry, beside this script
import numpy as np  # noqa: E402
import dry  # noqa: E402
import qcontrols as qc  # noqa: E402
import dev_dry  # noqa: E402  (its schedule and parameters, as its run used them)


def plain(x):
    if type(x) in (str, int, float):
        return True
    if type(x) is list:
        return all(plain(y) for y in x)
    if type(x) is dict:
        return all(type(k) is str and plain(v) for k, v in x.items())
    return False


def same(a, b):
    if type(a) is not type(b):
        return False
    if type(a) is list:
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if type(a) is dict:
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def refused(f, *a):
    try:
        f(*a)
        return False
    except dry.Refused:
        return True


def main():
    floors_path, floors2_path = sys.argv[1:3]
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    cover = dry.coverage(qc.QREG)
    fields = sorted({k for x in cover for k in x} | {k for x in cover for r in x['reads'] for k in r})
    c('every field of the registered schedule a plain Python value', plain(cover),
      f"{len(cover)} runs, {sum(len(x['reads']) for x in cover)} reads; fields {', '.join(fields)}")
    back = json.loads(json.dumps(cover))
    c('the registered schedule through JSON unchanged, field for field and type for type', same(cover, back), 'json.dumps, then json.loads')
    with open(floors_path, encoding='utf-8') as f:
        floors = json.load(f)
    with open(floors2_path, encoding='utf-8') as f:
        floors2 = json.load(f)
    try:
        dry.check_floors(floors, dev_dry.P, dev_dry.CHARGES)
        dry.check_floors(dict(floors, B=floors2['B']), dev_dry.P2, dev_dry.CHARGES)
        dry.check_ceilings(dry.ceilings(floors), floors, dev_dry.P, dev_dry.CHARGES)
        c("entry 28's development floors, read back, whole at both points, with their ceilings", True,
          f"{len(floors['charges'])} charges records, {sum(len(v) for v in floors['B'].values())} and "
          f"{sum(len(v) for v in floors2['B'].values())} rigid floors")
    except dry.Refused as e:
        c("entry 28's development floors, read back, whole at both points, with their ceilings", False, str(e)[:300])
    sched = [dict(x, steps=np.int64(x['steps'])) if x['slot'] == 'R4' else x for x in dev_dry.CHARGES]
    c('arm refused: a numpy step count in the schedule, against the read-back record', refused(dry.check_floors, floors, dev_dry.P, sched),
      'R4/12, by check_floors')
    print(f'{sum(res)} of {len(res)} checks pass', flush=True)
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
