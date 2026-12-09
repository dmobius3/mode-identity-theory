"""Development: the plumbing pass (DRIVER_PLAN.md, the development runs in this step), driver.run_dev at four jobs on:
- the controls' contexts at development sizes, as entry 27's smoke ran them: the multi-level states at N = 12, and the
  rigid families' context at N = 16 at ||phi||^2 = 0.5, with control 5's continuum runs as jobs of their own and the
  kick at half its factor, on entry 27's development floors in M8.20's folder, held to the SHA-256 entry 27 logged;
- stand-ins for the members' 41 reads, since no member is continued or evolved before the freeze: each writes its read's
  files in their form, at the stored centres, every scored check passing and step 1 named a stand-in, and at the two
  unmutated reads the arms follow, a red arm. Control 7 at the members is held to the full dry run's ceilings, at the
  reviewed SHA-256 (guard.REVIEWED_FLOORS), since the stand-ins stand at the registered cutoffs;
- the rigid families in R1 and R3 at the split's points, ||phi||^2 = 0.5 and 2, at N = 16 and 24, through the driver's
  read, driver.read_state: development tasks beside the run (run_dev's extra).

Each rigid point is built as entry 5 built it: the exact branch on E0, c = kappa^(1/2) v and lambda = lambda_0 + kappa, v
C1's seed in R3 and a unit draw on E0 in R1; its record, the instrument's, held in R3 to M8.16.1's stored record of C1 at
the same amplitude and cutoff, its pin checked first; its targets Theorem 3.7's two frequencies on E0, 2 omega n times
(n = dim E0 - 1) and (4 omega^2 + 2 kappa)^(1/2) once, each with the record's group on E0 nearest it, b = 10^-3 of each
value, and the record's Krein sign; its directions on E0 alone, the read's circle 1.5 times the larger frequency, the
duration 30. At N = 16 a ladder, at N = 24 h0 alone, as (R1) places them. Two of them carry an arm: the broken pair in R3
at 2, the flipped form in R1 at 0.5, each at N = 16. Their readings are known outcomes for the terms.

Development seed 7301818, M8.20's plumbing pass's (its DEVLOG.md entry 60), so that these readings can be set beside
its: every draw numpy.random.default_rng on [seed, purpose, slot, N, e], e = round(4 kappa) as guard.E_IDS keys it.

The claims:
- no exception, and no stop recorded: a task's own exception is the run's recorded stop, its harness error;
- every output written and logged with its SHA-256, each held to it at the end;
- the gate record written;
- the verdict marked a development run's;
- every module file of this repository a job loads, checked before and after each task, and this process's at the end,
  held to the manifest, the instrument's table or run/seeds.py's row (driver.check_loaded).

Then each rigid point is scored by score.score_point against its Theorem 3.7 reference, each N = 24 point with its N = 16
point's score as its dependency, as the driver scores a member's, and the readings printed.

Usage: python3 -I -B -u dev_plumbing.py OUT_DIR [--jobs J]   the plumbing pass, into OUT_DIR/record/
       python3 -I -B -u dev_plumbing.py OUT_DIR --smoke      two rigid reads alone, at a duration of 5, no driver run"""
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV = os.path.dirname(os.path.abspath(__file__))
for _p in (DEV, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import driver as dr  # noqa: E402  (sets the single-thread environment before numpy loads)
import dry  # noqa: E402
import guard  # noqa: E402
import loader as ld  # noqa: E402
import member as mb  # noqa: E402
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402  (the prototype's, read only)
import readcore as rc  # noqa: E402
import score  # noqa: E402
import write_guard as wg  # noqa: E402
from instrument import branches as br  # noqa: E402

import numpy as np  # noqa: E402

SEED = 7301818
P = dict(qc.QREG, N1=(8, 12), NA=(12,), rigid_N=(16,), TA=5.0, T9=100.0, T6=30.0, time6=300, kappa=0.5)   # entries 25 and 27
FLOORS = ('../../m8-20/dev/runs/20261127T194535Z/out/floors.json',   # entry 27's, in M8.20's folder
          '075da4887920d101a8716d83e4d706a015652d4adb1a9e1b1d73c1561ecc56dc')
RIGID_T = 30.0                 # each rigid read's duration, entry 5's
RIGID_CIRCLE = 1.5             # the rigid read's circle, over the larger frequency, entry 5's
RIGID = [(s, kappa, N) for s in qc.QREG['rigid'] for kappa in qc.DEV_POINTS for N in qc.RIGID_CUTOFFS]
RIGID_ARMS = {('R3', 2.0, 16): 'broken', ('R1', 0.5, 16): 'krein'}
PURPOSES = {'state': 1, 'directions': 2}
STANDIN = 'a stand-in: no member is continued or evolved before the freeze'
SMOKE = '--smoke' in sys.argv


def rigid_rng(seed, purpose, slot, N, kappa):
    return np.random.default_rng([int(seed), PURPOSES[purpose], ct.SID[slot], int(N), guard.E_IDS[kappa]])


def stem_of(slot):
    return f'{slot}_rigid'


def held_to_c1(rec, lam, N, kappa):
    """R3's record against M8.16.1's stored record of C1 at (N, kappa), its pin checked before it is read, as entry 5 held
    it: lambda within member.HOLD_REL, and every representative group's centre within HOLD_REL of the stored one's (at
    least 1 absolute), with the same size and Krein count, the groups in order of their imaginary and real parts."""
    rel = 'run/out/C1.json'
    path = os.path.join(ld.M8161, rel)
    if guard.sha256(path) != ld.PINS[rel]:
        raise PermissionError("M8.16.1's stored record of C1 is not the pinned one")
    with open(path, encoding='utf-8') as f:
        pts = json.load(f)['cutoffs'][str(N)]['points']
    p = pts[next(k for k in pts if abs(float(k) - kappa) < 1e-12)]

    def rep(c, cls):
        return (c.imag > 0) if cls == 'imag' else ((c.real > 0) if cls == 'real' else (c.real > 0 and c.imag > 0))

    def key(x):
        return round(x[0].imag, 6), round(x[0].real, 6)
    mine = sorted(((complex(g['centre']), len(g['idx']), g['neg']) for g in rec['r']['groups'] if rep(complex(g['centre']), g['cls'])), key=key)
    theirs = sorted(((complex(*g['c']), g['size'], g['neg']) for g in p['groups']), key=key)
    lam_ok = abs(lam - p['lam']) <= mb.HOLD_REL * abs(p['lam'])
    groups_ok = len(mine) == len(theirs) and all(abs(a[0] - b[0]) <= mb.HOLD_REL * max(1.0, abs(b[0])) and a[1:] == b[1:]
                                                 for a, b in zip(mine, theirs))
    return dict(held=bool(lam_ok and groups_ok), lam=bool(lam_ok), groups=len(theirs), stored_lam=p['lam'])


def theorem_37(S, rec, lam, kappa, slot, N):
    """The targets and the reference at a rigid point: Theorem 3.7's two frequencies on E0, each with the record's
    imaginary group on E0 nearest it (its eigenvectors' zeta part on the lowest level), b = 10^-3 of each value, and the
    sign the record's Krein count gives. Also whether the record's groups have the theorem's sizes and lie within 10^-10
    of its values, relative."""
    m, w, n = S.B.m, np.sqrt(lam), int(S.low.sum()) - 1
    exact = [complex(0, 2 * w), complex(0, np.sqrt(4 * w ** 2 + 2 * kappa))]
    low = np.concatenate([S.low, S.low])
    V = rec['r']['V']
    e0 = [g for g in rec['r']['groups'] if g['cls'] == 'imag'
          and np.linalg.norm(V[:2 * m, g['idx']][low]) / np.linalg.norm(V[:2 * m, g['idx']]) > 1 - 1e-8]
    targets, groups, agree = [], [], True
    for i, (z, size) in enumerate(zip(exact, (n, 1))):
        g = min(e0, key=lambda g: abs(complex(g['centre']) - z))
        k = len(g['idx'])
        agree = agree and k == size and abs(complex(g['centre']) - z) / abs(z) < 1e-10
        targets.append(dict(c=z, cls='imag', size=size, b=rc.tolerance(z), idx=[int(j) for j in g['idx']]))
        groups.append(dict(index=i, cls='imag', size=size, sign=-1 if g['neg'] == k else 1 if g['neg'] == 0 else 0,
                           stored=[z.real, z.imag], lead=[z.real, z.imag], stored_dev=0.0, next_order=None, kappa_s=None))
    ref = dict(member=stem_of(slot), slot=slot, N=N, eps=kappa, eps_reached=kappa, groups=groups)
    return targets, ref, bool(agree)


def read_rigid(slot, kappa, N, seed, out, rel, arm=None, duration=RIGID_T):
    """A rigid family's read at a development point, through driver.read_state; refused at any point outside the split's
    development points, before anything is built."""
    if slot not in qc.QREG['rigid'] or kappa not in qc.DEV_POINTS or N not in qc.RIGID_CUTOFFS:
        raise PermissionError(f'the split: {slot} at ||phi||^2 = {kappa}, N = {N}, is not a development point')
    S = mb.Slot(slot, N)
    if slot == 'R3':
        v = br.seed_state('C1', S.B)                 # M8.16.1's C1, c = eps^(1/2) v (driver.run_c1)
    else:
        rng = rigid_rng(seed, 'state', slot, N, kappa)
        v = np.zeros(S.B.m, complex)
        v[S.low] = rng.normal(size=int(S.low.sum())) + 1j * rng.normal(size=int(S.low.sum()))
        v /= np.linalg.norm(v)
    c0, lam = np.sqrt(kappa) * v, S.lam0 + kappa
    resid = float(np.linalg.norm((S.e - lam) * c0 + S.X.cubic(c0)) / (lam * np.linalg.norm(c0)))
    rec = mb.linear_record(S, c0, lam, tangents_K=S.K)
    targets, ref, agree = theorem_37(S, rec, lam, kappa, slot, N)
    k = max(t['size'] for t in targets)
    dirs = mb.directions(S, rec, c0, lam, [j for t in targets for j in t['idx']], k, rigid_rng(seed, 'directions', slot, N, kappa),
                         lowest_only=True)
    point = dr.new_point(stem_of(slot), slot, N, kappa)
    state = dict(m=int(S.B.m), n=int(S.low.sum()) - 1, lam=float(lam), residual=resid, record_E0=agree,
                 held_to_C1=held_to_c1(rec, float(lam), N, kappa) if slot == 'R3' else None)
    reports = dict(point=score.label(point), state=state)
    files = [dr.write_once(out, f'{rel}/reference.json', ref)]
    files += dr.read_state(S, c0, lam, rec, targets, dirs, duration, out, rel, point, reports, ref,
                           radius=RIGID_CIRCLE * abs(targets[1]['c']), arm=arm)
    return files


def task_rigid(ctxt, F, slot, kappa, N, rel, arm=None):
    """A rigid read in its job: refused in the registered run and on the registered seed."""
    if ctxt['registered']:
        raise PermissionError('a development read is refused in the registered run')
    guard.require_seed(ctxt['seed'], False, F)
    return dict(files=read_rigid(slot, kappa, N, ctxt['seed'], ctxt['out'], rel, arm))


def standin_read(stem, N, eps, seed, F, out, rel, arm=None, instrument=None):
    """A member's read in its form, for the plumbing pass: at the stored centres, converging at second order along the
    ladder within each group's b_g, with the stored Krein signs; step 1 named a stand-in; its record of fits,
    spectra.json, each step's not made, with why, as test 4's stand-ins keep it; an arm red."""
    where = dr.label(stem, N, eps)
    ref = ld.reference(ld.load(stem, N, eps))
    ladder = score.LADDER if score.has_ladder(dict(member=stem, N=N, eps=eps)) else score.LADDER[:1]
    point = dict(member=stem, slot=ref['slot'], N=N, eps=eps, ladder=len(ladder) > 1, admission=dict(ok=True, why=''),
                 past_cbar=False, reads=[], h0=0.01)
    reports = dict(point=where, standin=True, step1=dict(ok=True, field=None, why=STANDIN, seed=None, solved=[]))
    files = [dr.write_once(out, f'{rel}/fixed.json', dict(point=where, h0=point['h0'], standin=True))]
    for f in ladder:
        cs, fl, kr = [], [], []
        for g in ref['groups']:
            b = rc.tolerance(complex(*g['lead']))
            cz = complex(*g['stored']) + (100 * b / f ** 2 if len(ladder) > 1 else 0.5 * b)
            cs.append([cz.real, cz.imag])
            fl.append(1e-9 * b)
            kr.append([g['sign'], True] if g['cls'] == 'imag' else None)
        point['reads'].append(dict(f=f, hw=0.1, centres=cs, floors=fl, krein=kr))
    reports.update(control1=dict(worst=1e-14), control7=dict(worst=1e-12))
    if N == 16:
        reports['verlet'] = dict(centres=point['reads'][0]['centres'])
    files += [dr.write_once(out, f'{rel}/point.json', point), dr.write_once(out, f'{rel}/reports.json', reports),
              dr.write_once(out, f'{rel}/spectra.json',
                            dict(point=where, fits=[x for f in ladder for x in dr.kept_fits('ladder', f, [], STANDIN)]))]
    if arm:
        files.append(dr.write_once(out, f'{rel}/arm.json', dict(arm=arm, red=True, why=STANDIN)))
    return files


def checked(task):
    """A task with its job's loaded modules held to the tree before and after it (driver.check_loaded)."""
    def run(**kw):
        dr.check_loaded(HERE)
        value = task(**kw)
        dr.check_loaded(HERE)
        return value
    return run


def standin_task(**kw):
    dr.READ = standin_read
    return dr.task_read(**kw)


TASKS = dict(context=checked(dr.task_context), continuum=checked(dr.task_continuum), kick=checked(dr.task_kick),
             read=checked(standin_task), rigid=checked(task_rigid))     # what a job takes from here


def extra(ctxt):
    """The rigid reads, development tasks: each its own folder under rigid/, its cost the order's proxy."""
    tasks = []
    for slot, kappa, N in RIGID:
        where = score.label(dict(member=stem_of(slot), N=N, eps=kappa))
        rel = f'rigid/{dr.safe(where)}'
        cost = (63 if N == 16 else 1) * dry.sizes(slot, N)[0] * (2 if slot == 'R3' else 1)
        tasks.append(dict(id=f'rigid/{where}', kind='rigid', part='dev', phase='dev', deps=[], memory=dr.CONTEXT_MEMORY, cost=cost,
                          outputs=[rel], kwargs=dict(ctxt=ctxt, slot=slot, kappa=kappa, N=N, rel=rel, arm=RIGID_ARMS.get((slot, kappa, N)))))
    return tasks


def load(out, rel, h=None):
    path = os.path.join(out, rel)
    if h is not None and guard.sha256(path) != h:
        raise PermissionError(f'{rel} differs from its logged SHA-256')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def readings(out, outputs, say, points=RIGID):
    """Each rigid point's readings and score, N = 16 first so that each N = 24 point has its dependency's score; each
    output held to its logged SHA-256 where outputs gives one."""
    rows = {}
    for slot, kappa, N in sorted(points, key=lambda x: (x[2], x[0], x[1])):
        where = score.label(dict(member=stem_of(slot), N=N, eps=kappa))
        rel = f'rigid/{dr.safe(where)}'
        if outputs is not None and f'{rel}/point.json' not in outputs:
            say(f'{where}: not read, its task did not finish')
            continue
        get = lambda name: load(out, f'{rel}/{name}', None if outputs is None else outputs[f'{rel}/{name}'])
        ref, fixed, point, reports = get('reference.json'), get('fixed.json'), get('point.json'), get('reports.json')
        dep = None if point['ladder'] else rows.get(score.label(dict(member=stem_of(slot), N=16, eps=kappa)), {}).get('score')
        res = score.score_point(point, ref, dep, h0=fixed['h0'])
        row = dict(point=where, h0=fixed['h0'], cbar=fixed['cbar'], wbar=fixed['wbar'], state=reports['state'], score=res,
                   excitation=reports['excitation']['share'], control1=reports['control1']['worst'], control7=reports['control7']['worst'],
                   energy=max(max(e) for v in reports['energy'].values() for e in v), verlet=reports.get('verlet'))
        exact = [complex(*g['stored']) for g in ref['groups']]
        row['errors'] = {str(r['f']): [abs(complex(*c) - z) / abs(z) for c, z in zip(r['centres'], exact)] for r in point['reads']}
        row['floor_over_b'] = max(fl / rc.tolerance(z) for r in point['reads'] for fl, z in zip(r['floors'], exact))
        row['krein'] = sorted({tuple(k) for r in point['reads'] for k in r['krein']})
        arm = f'{rel}/arm.json'
        if (arm in outputs) if outputs is not None else os.path.exists(os.path.join(out, arm)):
            row['arm'] = get('arm.json')
        rows[where] = row
        st = row['state']
        say(f"{where}: h0 {row['h0']:.4g}, m {st['m']}, n {st['n']}, residual {st['residual']:.1e}, record on E0 {st['record_E0']}"
            + (f", held to C1 {st['held_to_C1']['held']}" if st['held_to_C1'] else ''))
        for f, e in row['errors'].items():
            say(f"  h0/{f}: errors {', '.join(f'{x:.2e}' for x in e)}")
        say(f"  floor/b at most {row['floor_over_b']:.1e}; Krein {row['krein']}; control 1 {row['control1']:.1e}; control 7 "
            f"{row['control7']:.1e}; energy at most {row['energy']:.1e}; excitation {', '.join(f'{x:.3f}' for x in row['excitation'])}")
        if row['verlet'] is not None:
            vv = row['verlet']
            say('  Verlet at h0: ' + (f"errors {', '.join(f'{abs(complex(*c) - z) / abs(z):.2e}' for c, z in zip(vv['centres'], exact))}"
                                      if 'centres' in vv else vv['why']))
        g = res['groups']
        say(f"  score: {'passes' if res['passed'] else 'fails'}" + ''.join(f"; group {x['group']}: error {x['error']:.2e} against {x['bound']:.2e}"
                                                                          + (f", ratio {x['ratio']:.4f}" if 'ratio' in x else '') for x in g)
            + ''.join(f"; {o['kind']}: {o['why']}" for o in res['outcomes']))
        if 'arm' in row:
            say(f"  arm {row['arm']['arm']}: {'red' if row['arm']['red'] else 'green'}, {row['arm']['why']}")
    return rows


def smoke(out):
    """Two rigid reads alone, at a duration of 5: R3 at 0.5 and N = 16 with the broken pair, and R1 at 2 and N = 24."""
    lines = []

    def say(s):
        print(s, flush=True)
        lines.append(s)
    for slot, kappa, N in (('R3', 0.5, 16), ('R1', 2.0, 24)):
        where = score.label(dict(member=stem_of(slot), N=N, eps=kappa))
        t0 = time.perf_counter()
        read_rigid(slot, kappa, N, SEED, out, f'rigid/{dr.safe(where)}', arm='broken' if N == 16 else None, duration=5.0)
        say(f'{where}: read in {time.perf_counter() - t0:.0f} s')
    say('the N = 24 point has no N = 16 dependency in the smoke, so its score fails its admission for want of one')
    readings(out, None, say, points=(('R3', 0.5, 16), ('R1', 2.0, 24)))
    dr.write_once(out, 'smoke.out', '\n'.join(lines) + '\n')


def main():
    out = os.path.abspath(sys.argv[1])
    if SMOKE:
        return smoke(out)
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else dr.JOBS
    with open(os.path.join(HERE, FLOORS[0]), 'rb') as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != FLOORS[1]:
        raise PermissionError("the development floors are not entry 27's")
    _, table, _ = wg.floors_and_ceilings(os.path.join(HERE, guard.REVIEWED_FLOORS[0]))
    F = dict(members=wg.members(HERE), records=wg.records(HERE), floors=json.loads(data.decode('utf-8')), ceilings=table)
    dr.TASKS.update(TASKS)                      # for one job, inline
    lines = []

    def say(s):
        print(s, flush=True)
        lines.append(s)
    t0 = time.time()
    record = os.path.join(out, 'record')
    v = dr.run_dev(record, SEED, P, F, jobs=jobs, module='dev_plumbing' if jobs > 1 else None, extra=extra)
    wall = time.time() - t0
    with open(os.path.join(record, 'RUNLOG.json'), encoding='utf-8') as f:
        log = json.load(f)
    bad = [rel for rel, h in log['outputs'].items() if guard.sha256(os.path.join(record, rel)) != h]
    n = dr.check_loaded(HERE)
    gate = load(record, log['gate']['file'], log['gate']['sha256']) if log.get('gate') else None
    verdict = load(record, 'VERDICT.json', log['outputs'].get('VERDICT.json'))
    say(f'the plumbing pass: {jobs} jobs, {wall / 60:.1f} minutes of wall time')
    stops = '; '.join(x['stop'] for x in log['stops'])
    say(f"the claims: {'no stop recorded' if not stops else 'STOPPED: ' + stops}; {len(log['outputs'])} outputs logged, {len(bad)} differing from their SHA-256"
        f"{': ' + ', '.join(bad) if bad else ''}; the gate record {'written, passed ' + str(gate['passed']) if gate else 'NOT written'}; "
        f"the verdict marked a development run's: {verdict.get('registered') is False}; {n} module files held in this process")
    say(f"the verdict: {verdict['text']}")
    say(f"control 9's steps on the allowance alone: {verdict['on_allowance']}")
    ev = {e['event'].split(': ')[0]: e['t'] for e in log['events'] if e['event'].endswith(': started')}
    end = {e['event'].split(': ')[0]: e['t'] for e in log['events'] if e['event'].endswith(': done')}
    say('each task, started and done (UTC):')
    for tid in sorted(ev, key=lambda t: ev[t]):
        say(f'  {tid}: {ev[tid]} to {end.get(tid, "not done")}')
    rows = readings(record, log['outputs'], say)
    say(f"the rigid points: {sum(r['score']['passed'] for r in rows.values())} of {len(rows)} scores pass")
    dr.write_once(out, 'rigid_readings.json', rows)
    dr.write_once(out, 'dev_plumbing.out', '\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
