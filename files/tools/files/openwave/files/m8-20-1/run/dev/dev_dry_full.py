"""Development: the full dry run, test 1, at the registered sizes on a fresh development seed, split over four
single-thread jobs (DRIVER_PLAN.md, test 1).

dry.dry runs every part in one process. Here the same parts run in four jobs, each in contexts of its own, and are
merged in dry.dry's order:
- **plan:** dry.plan's specs at the point's sizes, held to dry.check_plan before any context is made, with the cubic's
  algebraic floors beside them, as dry.dry runs them apart. Each part goes to one of four jobs, longest first, by the
  INFERRED core-hours of DEVLOG entry 30's cost run. The parts, the jobs, the code's SHA-256 and the environment go
  into plan.json, written once;
- **job K:** its parts, cheapest first, each by the call dry.dry makes for it, in a context of the job's own, the rigid
  floors' in one for each cutoff, its cache cleared after each part. Each part's floors are written once into parts/,
  with its wall time beside them. A part already written is not run again, so a stopped job resumes at its next part;
- **merge:** the parts assembled as dry.dry assembles them, written once into floors.json, read back, and held to
  dry.check_floors and dry.check_ceilings; then the ceiling table, written once into ceilings.json. Given a reference
  floors.json, it compares the merged file with it byte for byte.

A job or a merge refuses a plan whose parts, jobs or code differ from its own.

The points:
- **registered:** qcontrols.QREG's sizes, the members' charges by dry.coverage at the terms' reads, and development seed
  7300808, which no earlier run used. Its rigid floors are dry.py's: free waves with the cubic off, at the steps the
  rigid point's energy sets, so no rigid family is evolved or read;
- **smoke:** dev_dry.py's sizes, schedule and seed. Entry 28's single-process run of them wrote a floors.json, which
  the merged file must reproduce byte for byte.

Every state is drawn by controls.Ctx.rng, [seed, control, slot, N, draw], from the seed and the part's own slot and
cutoff, so the split should change no floor; the smoke checks it. Each job runs on one BLAS thread, set before numpy
loads, as the prototype's controls.py sets it.

Usage: python3 -I -B -u dev_dry_full.py plan registered|smoke OUT
       python3 -I -B -u dev_dry_full.py job K OUT                K from 1 to 4
       python3 -I -B -u dev_dry_full.py merge OUT [REFERENCE]"""
import os
import sys

for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_k] = '1'                      # one BLAS thread, set before numpy loads
import datetime  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402

DEV = os.path.dirname(os.path.abspath(__file__))
QUAL = os.path.dirname(DEV)
ARM = os.path.normpath(os.path.join(QUAL, '..', '..', 'm8-20', 'prototype'))   # the arm, in M8.20's folder
sys.path.insert(0, QUAL)
sys.path.insert(0, DEV)
import dry  # noqa: E402
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402  (the prototype's, read only)
import dev_dry  # noqa: E402  (the smoke's sizes, schedule and seed)

SEED = 7300808                # a fresh development seed
JOBS = 4
HEARTBEAT = 600.0             # seconds between a job's lines while one part runs
# each part's INFERRED core-hours on mains power, DEVLOG entry 30's dev_cost.out; a part it does not price weighs UNPRICED
WEIGHT = {'charges/R2/16': 0.02, 'charges/R2/24': 0.46, 'charges/R2/32': 0.10, 'charges/R4/16': 0.12,
          'charges/R4/24': 2.16, 'charges/R4/32': 1.95, 'charges/R5/16': 0.14, 'charges/R5/24': 1.94,
          'charges/R5/32': 2.15, 'B/R1/16': 0.07, 'B/R1/24': 0.73, 'B/R3/16': 0.10, 'B/R3/24': 1.03,
          'A/R1/16': 0.00, 'A/R1/24': 0.01, 'A/R2/16': 0.00, 'A/R2/24': 0.01, 'A/R3/16': 0.00, 'A/R3/24': 0.01,
          'A/R4/16': 0.00, 'A/R4/24': 0.01, 'A/R5/16': 0.00, 'A/R5/24': 0.02}
UNPRICED = 0.01
CODE = ('dry.py', 'qcontrols.py', 'loader.py', 'score.py', 'readcore.py', 'dev/dev_dry.py', 'dev/dev_dry_full.py')
PROTOTYPE = ('controls.py', 'timearm.py', 'fftcubic.py')


class Refused(Exception):
    """The launcher refused a point, a plan, a job or a merge."""


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def code_hashes():
    out = {f: sha(os.path.join(QUAL, f)) for f in CODE}
    out.update({f'prototype/{f}': sha(os.path.join(ARM, f)) for f in PROTOTYPE})
    return out


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def took(s):
    return f'{s:.1f} s' if s < 120 else f'{s / 60:.1f} min' if s < 7200 else f'{s / 3600:.2f} h'


def point(name):
    """A point's sizes, its charges runs, and the schedule check_floors holds their records to (None: coverage's)."""
    if name == 'registered':
        P = dict(qc.QREG, seed=SEED)
        return P, dry.coverage(P), None
    if name == 'smoke':
        return dict(dev_dry.P), list(dev_dry.CHARGES), list(dev_dry.CHARGES)
    raise Refused(f'no point {name!r}: registered or smoke')


def parts(P, charges):
    """Every part in dry.dry's order, its plan held to dry.check_plan first, then the cubic's floors, as dry.dry runs
    them apart."""
    specs = dry.plan(P, charges)
    dry.check_plan(specs)
    out = [('c3' if s['part'] == 'c3' else f"{s['part']}/{s['slot']}/{s['N']}", s) for s in specs]
    out += [(f'cubic/{slot}/{N}', dict(part='cubic', slot=slot, N=N)) for slot in P['slots'] for N in P['N1']]
    return out


def assign(ids):
    """The parts over the jobs, longest first, each to the job with the least INFERRED load so far; each job's parts
    then run cheapest first."""
    w = lambda p: WEIGHT.get(p, UNPRICED)
    loads, jobs = [0.0] * JOBS, [[] for _ in range(JOBS)]
    for p in sorted(ids, key=lambda p: -w(p)):
        k = loads.index(min(loads))
        loads[k] += w(p)
        jobs[k].append(p)
    return {str(k + 1): sorted(j, key=lambda p: (w(p), ids.index(p))) for k, j in enumerate(jobs)}, loads


def canon(x):
    return json.dumps(ct.jsonable(x), sort_keys=True)


def part_path(out, pid):
    return os.path.join(out, 'parts', pid.replace('/', '_') + '.json')


def read_plan(out):
    """plan.json, held to this code: the same point and seed, parts, jobs and SHA-256."""
    with open(os.path.join(out, 'plan.json'), encoding='utf-8') as f:
        plan = json.load(f)
    P, charges, cover = point(plan['point'])
    ps = parts(P, charges)
    if plan['seed'] != P['seed'] or canon(P) != canon(plan['P']):
        raise Refused("the plan's sizes or seed are not this code's")
    if canon(dict(ps)) != canon(plan['parts']) or canon(assign([p for p, _ in ps])[0]) != canon(plan['jobs']):
        raise Refused("the plan's parts or jobs are not this code's")
    have = code_hashes()
    if plan['code'] != have:
        raise Refused(f"the code changed after the plan: {sorted(k for k in have if plan['code'].get(k) != have[k])}")
    return plan, P, ps, cover


def do_plan(name, out):
    P, charges, cover = point(name)
    ps = parts(P, charges)
    jobs, loads = assign([p for p, _ in ps])
    if os.path.exists(out):
        raise Refused('its folder exists, and a plan is written once')
    os.makedirs(os.path.join(out, 'parts'))
    rec = dict(point=name, seed=P['seed'], written=now(), P=ct.jsonable(P), parts=ct.jsonable(dict(ps)), jobs=jobs,
               inferred_core_hours={str(k + 1): round(x, 2) for k, x in enumerate(loads)}, code=code_hashes(),
               environment=ct.jsonable(qc.environment()))
    with open(os.path.join(out, 'plan.json'), 'x', encoding='utf-8') as f:
        json.dump(rec, f, indent=1)
    print(f"the plan: {len(ps)} parts at the {name} point, seed {P['seed']}, over {JOBS} jobs", flush=True)
    for k, j in jobs.items():
        print(f"  job {k}: {len(j)} parts, {rec['inferred_core_hours'][k]:.2f} core-hours INFERRED: {', '.join(j)}", flush=True)
    return True


def run_part(ctx, s):
    """One part, by the call dry.dry makes for it, the context's cache cleared after it."""
    try:
        if s['part'] == 'A':
            return dry.floor_A(ctx, s['slot'], s['N'])
        if s['part'] == 'B':
            return dry.floor_B(ctx, s['slot'])
        if s['part'] == 'c3':
            return {f"{r['slot']}/{r['N']}/{r['level']}": r['rel'] for r in ct.c3(ctx, None)['rows']}
        if s['part'] == 'charges':
            return dry.floor_charges(ctx, s)
        if s['part'] == 'cubic':
            return dry.floor_cubic(ctx, s['slot'], s['N'])
        raise Refused(f"no part {s['part']!r}")
    finally:
        ctx.clear()


def brief(pid, v):
    if pid.startswith('A/'):
        return (f"rev {v['rev']:.1e}, charge {v['charge']:.1e}, equiv {v['equiv']:.1e}, energy {v['energy']:.1e}, "
                f"energy ladder to {max(v['energy_ladder']):.1e}")
    if pid.startswith('B/'):
        rows = list(v.values())
        return (f"{len(rows)} steps: the matched wave to {max(r['state_max'] for r in rows):.1e}, the continuum-started "
                f"wave's energy to {max(r['energy'] for r in rows):.1e}, its drift to {max(r['energy_drift'] for r in rows):.1e}")
    if pid == 'c3':
        return f'{len(v)} free modes, the largest {max(v.values()):.1e}'
    if pid.startswith('charges/'):
        return f"{v['observations']} observations over {v['steps']} steps of {v['h']:.4g}: {v['floor']:.1e}"
    return f"phase {v['phase']:.1e}, right SU(2) {v['right_su2']:.1e}"


def do_job(k, out):
    plan, P, ps, cover = read_plan(out)
    k = str(k)
    if k not in plan['jobs']:
        raise Refused(f'no job {k}')
    specs = dict(ps)
    lock = threading.Lock()
    log = open(os.path.join(out, f'job{k}.log'), 'a', encoding='utf-8')

    def say(msg):
        with lock:
            line = f'{now()} job {k}: {msg}'
            print(line, flush=True)
            log.write(line + '\n')
            log.flush()

    n = 1
    while os.path.exists(os.path.join(out, f'job{k}', f'attempt{n}')):
        n += 1
    base = os.path.join(out, f'job{k}', f'attempt{n}')
    ctxs = {}

    def context(s):
        key = f"rigid_{s['N']}" if s['part'] == 'B' else 'multi'
        if key not in ctxs:
            ctxs[key] = qc.QCtx(dict(P, NB=s['N']) if s['part'] == 'B' else dict(P), os.path.join(base, key), True)
        return ctxs[key]

    current = [None]

    def beat():
        while True:
            time.sleep(HEARTBEAT)
            c = current[0]
            if c is not None:
                say(f'{c[0]}: running, {took(time.time() - c[1])} in')

    threading.Thread(target=beat, daemon=True).start()
    todo = plan['jobs'][k]
    say(f"attempt {n}: {len(todo)} parts at the {plan['point']} point, seed {plan['seed']}, "
        f"{plan['inferred_core_hours'][k]:.2f} core-hours INFERRED")
    for pid in todo:
        path = part_path(out, pid)
        if os.path.exists(path):
            say(f'{pid}: written already, not run again')
            continue
        s, started = specs[pid], now()
        current[0] = (pid, time.time())
        say(f'{pid}: start')
        t0 = time.perf_counter()
        try:
            value = run_part(context(s), s)
        except Exception:
            current[0] = None
            say(f'{pid}: stopped by an exception\n{ct.scrubbed_traceback()}')
            return False
        dt = time.perf_counter() - t0
        current[0] = None
        rec = dict(part=pid, job=int(k), attempt=n, started=started, ended=now(), seconds=dt, value=ct.jsonable(value))
        with open(path, 'x', encoding='utf-8') as f:
            json.dump(rec, f, indent=1)
        say(f'{pid}: done in {took(dt)}: {brief(pid, value)}')
    say('every part written')
    return True


def do_merge(out, ref=None):
    plan, P, ps, cover = read_plan(out)
    vals, secs, missing = {}, {}, []
    for pid, _ in ps:
        path = part_path(out, pid)
        if not os.path.exists(path):
            missing.append(pid)
            continue
        with open(path, encoding='utf-8') as f:
            rec = json.load(f)
        if rec.get('part') != pid:
            raise Refused(f"the file for {pid} holds {rec.get('part')!r}")
        vals[pid], secs[pid] = rec['value'], (str(rec['job']), rec['seconds'])
    if missing:
        raise Refused(f'{len(missing)} parts not written: {missing[:6]}')
    floors = dict(A={}, B={str(N): {} for N in P['rigid_N']}, c3={}, charges={}, cubic={})
    for pid, s in ps:
        if s['part'] == 'A':
            floors['A'][f"{s['slot']}/{s['N']}/strang"] = vals[pid]
    for N in P['rigid_N']:
        for pid, s in ps:
            if s['part'] == 'B' and s['N'] == N:
                floors['B'][str(N)].update(vals[pid])
    floors['c3'] = vals['c3']
    for pid, s in ps:
        if s['part'] == 'charges':
            floors['charges'][f"{s['slot']}/{s['N']}"] = vals[pid]
    for slot in P['slots']:
        for N in P['N1']:
            floors['cubic'][f'{slot}/{N}'] = vals[f'cubic/{slot}/{N}']
    fp = os.path.join(out, 'floors.json')
    with open(fp, 'x', encoding='utf-8') as f:
        json.dump(floors, f, indent=1)
    with open(fp, encoding='utf-8') as f:
        back = json.load(f)
    dry.check_floors(back, P, cover)
    table = dry.ceilings(back)
    dry.check_ceilings(table, back, P, cover)
    with open(os.path.join(out, 'ceilings.json'), 'x', encoding='utf-8') as f:
        json.dump(table, f, indent=1)
    ok = True
    print(f"floors.json {sha(fp)}: {len(back['A'])} multi-level, {sum(len(t) for t in back['B'].values())} rigid, "
          f"{len(back['c3'])} free modes, {len(back['charges'])} members' slots, {len(back['cubic'])} cubic; whole, "
          f"read back, by check_floors and check_ceilings", flush=True)
    print(f"ceilings.json {sha(os.path.join(out, 'ceilings.json'))}", flush=True)
    if ref is not None:
        with open(fp, 'rb') as f, open(ref, 'rb') as g:
            same = f.read() == g.read()
        ok = ok and same
        print('the merged floors.json: byte for byte the reference\'s' if same else 'the merged floors.json differs from the reference', flush=True)
    A = [x for v in back['A'].values() for x in (v['rev'], v['charge'], v['equiv'], v['energy'], *v['energy_ladder'])]
    print(f"the multi-level floors: largest {max(A):.2e}", flush=True)
    print('the rigid floors, by cutoff, slot and step: the matched wave, the continuum-started wave\'s energy F, its '
          'drift D0, and D0/F', flush=True)
    for N, t in back['B'].items():
        for key, r in t.items():
            print(f"  N={N} {key}: {r['state_max']:.2e}, F {r['energy']:.2e}, D0 {r['energy_drift']:.2e}, "
                  f"D0/F {r['energy_drift'] / r['energy'] if r['energy'] > 0 else float('nan'):.2f}; h {r['h']:.4g}, {r['steps']} steps", flush=True)
    print(f"the free modes: largest {max(back['c3'].values()):.2e}", flush=True)
    for key, r in back['charges'].items():
        print(f"  charges {key}: {r['floor']:.2e}, {r['observations']} observations over {r['steps']} steps of {r['h']:.4g}", flush=True)
    print(f"the cubic's floors: largest {max(x for v in back['cubic'].values() for x in (v['phase'], v['right_su2'])):.2e}", flush=True)
    cs = [v for p in ('c3', 'c4', 'c7', 'c8', 'members_c7') for v in table[p].values()] + [v for t in table['c5'].values() for v in t.values()]
    print(f'the ceilings: {len(cs)}, from {min(cs):.1e} to {max(cs):.1e}', flush=True)
    print('the wall time, by job, against its INFERRED core-hours:', flush=True)
    for k in sorted(plan['jobs']):
        s = sum(t for j, t in secs.values() if j == k)
        print(f"  job {k}: {took(s)} over {len(plan['jobs'][k])} parts, against {plan['inferred_core_hours'][k]:.2f} h", flush=True)
    for pid in sorted((p for p in secs if p in WEIGHT and WEIGHT[p] >= 0.05), key=lambda p: -WEIGHT[p]):
        print(f"  {pid}: {took(secs[pid][1])} against {WEIGHT[pid]:.2f} h INFERRED", flush=True)
    return ok


def main():
    a = sys.argv[1:]
    try:
        if len(a) == 3 and a[0] == 'plan':
            return do_plan(a[1], a[2])
        if len(a) == 3 and a[0] == 'job' and a[1] in [str(k) for k in range(1, JOBS + 1)]:
            return do_job(int(a[1]), a[2])
        if len(a) in (2, 3) and a[0] == 'merge':
            return do_merge(a[1], a[2] if len(a) == 3 else None)
    except (Refused, dry.Refused) as e:
        print(f'refused: {e}', flush=True)
        return False
    print('Usage: ' + __doc__.split('Usage: ')[1], flush=True)
    return False


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
