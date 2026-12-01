#!/usr/bin/env python3
"""The driver's tests (DRIVER_PLAN.md: test 4's stops and resume through the driver, the driver's integration tests, the
obligations carried under item 10, and the guard's tests that need the driver), on stand-ins: no member is continued or
evolved, no rigid family read, no instrument call made, and no registered seed drawn.

The stand-ins take the tasks' places (driver.TASKS and driver.READ) and write what each task writes, in its form:
- a context, one output per control, all passing unless a test plants a failure, control 9's drift rows with the
  allowance-only steps a test plants;
- a continuum run, its output;
- the kick arm, a read far from Theorem 3.7's values unless a test plants it near, so that it goes red;
- a read, fixed.json, then point.json and reports.json: at the stored centres, converging at second order along the
  ladder within each group's b_g, with the stored Krein signs, unless a test plants a miss; at an unmutated read an arm
  follows, arm.json, red unless planted green.
Each stand-in records its calls, so a test can tell what ran and what was loaded.

Usage: python3 -I -B test_driver.py"""
import json
import os
import shutil
import sys
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import driver as dr  # noqa: E402
import guard  # noqa: E402
import loader as ld  # noqa: E402
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402
import readcore as rc  # noqa: E402
import score  # noqa: E402
import write_guard as wg  # noqa: E402
import pin_manifest as pm  # noqa: E402
import freeze_block as fb  # noqa: E402

SEED = 7301616                  # a development seed, used by no other run
FREEZE_SEED = 7301717           # the seed a test freeze is written with, standing for the registered one
QREL = 'files/tools/files/openwave/files/m8-20'
MREL = 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1'
FLOORS = os.path.join(HERE, 'dev', 'runs', '20261129T150829Z', 'floors.json')
TMP = tempfile.mkdtemp()
res = []
CALLS = []
PLANT = {}


def c(name, ok, det):
    res.append(bool(ok))
    print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)


def dev_F():
    """FROZEN.json's parts the driver reads, from the code that writes them: the 41 reads, the stored records' pins, and the
    full dry run's floors with their ceilings, held to the reviewed SHA-256."""
    floors, table, _ = wg.floors_and_ceilings(FLOORS)
    return dict(members=wg.members(HERE), records=wg.records(HERE), floors=floors, ceilings=table)


# ---- the stand-ins ------------------------------------------------------------------------------------------------------
def s_context(ctxt, F, name, P, floors, continuum):
    CALLS.append(('context', name))
    Pc, controls = next((Pc, cs) for n, Pc, cs in qc.contexts(P) if n == name)
    out, files, results, first = ctxt['out'], [], {}, None
    for cname, _ in controls:
        bad = PLANT.get(('context', name, cname))
        result = dict(passed=not bad, rows=[])
        if cname == 'c6' and Pc.get('NB') is not None:
            result['rows'] = [dict(slot=s, reads={'1': dict(expected=[2.0, 3.0], full=dict(frequencies=[2.0 + 1e-6, 3.0 - 1e-6], read=True))})
                              for s in Pc['rigid']]
        if cname == 'c9' and Pc.get('NB') is not None:
            allow = PLANT.get(('allowance', name), {})
            result['rows'] = [dict(part='energy drift', slot=s, drift=[dict(h=0.1 / 2 ** j) for j in range(6)], on_allowance=allow.get(s, []))
                              for s in Pc['rigid']]
        rel = f'contexts/{name}/{ct.CID[cname]:02d}_{cname}.json'
        files.append(dr.write_once(out, rel, dict(control=ct.CID[cname], context=name, result=result)))
        results[cname] = dict(passed=result['passed'], skipped=None, ceiling=None)
        if bad:
            first = cname
            break
    return dict(files=files, first=first, results=results)


def s_continuum(ctxt, F, P, slot, j, rel):
    CALLS.append(('continuum', P['NB'], slot, j))
    return dict(files=[dr.write_once(ctxt['out'], f'{rel}/continuum.json', dict(slot=slot, j=j, NB=P['NB'], fingerprint='0' * 64,
                                                                               result=dict(t5=0.0)))])


def s_kick(ctxt, F, P, floors, rel):
    CALLS.append(('kick',))
    near = PLANT.get('kick_green')
    f = [2.0 + 1e-6, 3.0 - 1e-6] if near else [2.5, 3.5]
    return dict(files=[dr.write_once(ctxt['out'], f'{rel}/kick.json', dict(rows=[dict(reads={'1': dict(expected=[2.0, 3.0],
                                                                                                          full=dict(frequencies=f, read=True))})]))])


def s_read(stem, N, eps, seed, F, out, rel, arm=None, instrument=None):
    """A read in its form, at the stored centres, every scored check passing unless a test plants a miss."""
    where = dr.label(stem, N, eps)
    CALLS.append(('read', where))
    plant = PLANT.get(('read', where), {})
    if plant.get('raise_'):
        raise RuntimeError('a planted harness error')
    if plant.pop('interrupt', False):
        raise KeyboardInterrupt('a planted interruption')
    ref = ld.reference(ld.load(stem, N, eps))
    files, ladder = [], score.LADDER if score.has_ladder(dict(member=stem, N=N, eps=eps)) else score.LADDER[:1]
    point = dict(member=stem, slot=ref['slot'], N=N, eps=eps, ladder=len(ladder) > 1, admission=dict(ok=True, why=''),
                 past_cbar=False, reads=[])
    reports = dict(point=where, step1=dict(ok=True, field=None, why='', seed=None, solved=[]))
    if plant.get('step1'):
        reports['step1'] = dict(ok=False, field='seed', why='seed: planted', seed=None, solved=[])
        point['admission'] = dict(ok=False, why='step 1: seed: planted')
        files += [dr.write_once(out, f'{rel}/point.json', point), dr.write_once(out, f'{rel}/reports.json', reports)]
        if arm:
            files.append(dr.write_once(out, f'{rel}/arm.json', dict(arm=arm, red=False, why='the unmutated read did not complete: step 1')))
        return files
    h0 = 0.01
    files.append(dr.write_once(out, f'{rel}/fixed.json', dict(point=where, h0=h0)))
    point['h0'] = h0 * (1 + plant.get('dh0', 0.0))
    for f in ladder:
        cs, fl, kr = [], [], []
        for g in ref['groups']:
            b = rc.tolerance(complex(*g['lead']))
            cz = complex(*g['stored']) + (100 * b / f ** 2 if len(ladder) > 1 else 0.5 * b) * (1 + plant.get('miss', 0.0) * 1e3)
            cs.append([cz.real, cz.imag])
            fl.append(1e-9 * b)
            kr.append([g['sign'], True] if g['cls'] == 'imag' else None)
        point['reads'].append(dict(f=f, hw=0.1, centres=cs, floors=fl, krein=kr))
    reports.update(control1=dict(worst=plant.get('c1', 1e-14)), control7=dict(worst=1e-12))
    if N == 16:
        reports['verlet'] = dict(centres=point['reads'][0]['centres'])
    files += [dr.write_once(out, f'{rel}/point.json', point), dr.write_once(out, f'{rel}/reports.json', reports)]
    if arm:
        files.append(dr.write_once(out, f'{rel}/arm.json', dict(arm=arm, red=not plant.get('green'), why='planted')))
    return files


def w_read(**kw):
    """The read task in a spawned job, its read the stand-in."""
    dr.READ = s_read
    return dr.task_read(**kw)


TASKS = dict(context=s_context, continuum=s_continuum, kick=s_kick, read=w_read)     # what a spawned job takes from here


def install():
    dr.TASKS.update(context=s_context, continuum=s_continuum, kick=s_kick)
    dr.READ = s_read


def dev_run(tag, jobs=1, out=None, keep=False, plant=None):
    """A development run on the stand-ins, in a fresh folder unless one is given, with the plants given: (the verdict or
    the exception raised, the folder)."""
    if not keep:
        CALLS.clear()
    PLANT.clear()
    PLANT.update(plant or {})
    out = out or os.path.join(TMP, tag)
    try:
        return dr.run_dev(out, SEED, qc.QREG, F, jobs=jobs, module='test_driver' if jobs > 1 else None), out
    except BaseException as e:
        return e, out


def log_of(out):
    with open(os.path.join(out, 'RUNLOG.json'), encoding='utf-8') as f:
        return json.load(f)


def load(out, rel):
    with open(os.path.join(out, rel), encoding='utf-8') as f:
        return json.load(f)


def events(out):
    return [e['event'] for e in log_of(out)['events']]


def items_of(out):
    got = {k: [] for k in score.OWED_KEYS}
    for part, rel in log_of(out)['items']:
        got[part] += load(out, rel)
    return got


def slot_reads(slot):
    return [dr.label(m['member'], m['N'], m['eps']) for m in F['members'] if m['slot'] == slot]


def first_started(out, prefix):
    ev = events(out)
    return min((i for i, e in enumerate(ev) if e.startswith(prefix) and e.endswith(': started')), default=None)


def index_of(out, text):
    ev = events(out)
    return next((i for i, e in enumerate(ev) if text in e), None)


# ---- the tests -----------------------------------------------------------------------------------------------------------
def test_green():
    v, out = dev_run('green')
    ok = isinstance(v, dict) and all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS)
    c('the green parent: every slot QUALIFIED on stand-ins that pass', ok, v['text'] if ok else repr(v))
    tr = open(os.path.join(out, 'driver.out'), encoding='utf-8').read()
    c("a development run's verdict marked so, in VERDICT.json and the transcript", load(out, 'VERDICT.json')['registered'] is False
      and 'verdict of a development run, on development inputs: ' in tr and '\nverdict: ' not in tr, tr.strip().splitlines()[-1][:90])
    g, ev = index_of(out, 'gate record written'), events(out)
    boots = [f'read/{dr.label(*b)}' for b in guard.BOOTSTRAP]
    slot_first = min(i for i, e in enumerate(ev) if e.endswith(': started') and (e.startswith('context/R') or
                     (e.startswith('read/') and e[:-len(': started')] not in boots)))
    boot = [first_started(out, b) for b in boots]
    c("THE RUN's order: the gate tasks, the two unmutated reads among them, before the gate record; every slot's task after it",
      all(x is not None and x < g for x in boot) and slot_first > g, f'the gate record at event {g}, the first slot task at {slot_first}')
    return out


def test_obligations(out):
    owed = load(out, 'OWED.json')
    mine = dr.obligations(dr.schedule(qc.QREG, F['members']))
    counts = {k: len(v) for k, v in owed.items()}
    gates = sum(len(cs) for n, cs in dr.schedule(qc.QREG, F['members'])['contexts'] if n.startswith('gates_'))
    c('integration 1: the obligations, from the frozen schedule and never from the run',
      owed == mine and counts['common'] == gates + 3 and sum(counts[s] for s in score.APART) == 4 * 41 + 3 * 5, f'{counts}')
    real = dr.plan_tasks
    dr.plan_tasks = lambda run: [t for t in real(run) if t['id'] != 'read/C2b eps=1 N=24']
    try:
        v, _ = dev_run('owed_skip')
    finally:
        dr.plan_tasks = real
    c('integration 1: a read the run left out is still owed, and its slot is not complete', isinstance(v, dict)
      and v['slots']['R2'] == dict(verdict='NOT QUALIFIED', check='its reads', where='not complete'), v['slots']['R2'] if isinstance(v, dict) else repr(v))


def test_references(out):
    refs, ev = load(out, 'REFERENCES.json'), events(out)
    want = {dr.label(m['member'], m['N'], m['eps']): ld.reference(ld.load(m['member'], m['N'], m['eps'])) for m in F['members']}
    started = min(i for i, e in enumerate(ev) if e.endswith(': started'))
    first = log_of(out)['outputs']
    c('integration 2: every reference, by loader.reference at every read, written before any task started',
      json.loads(json.dumps(ct.jsonable(want))) == refs and 'REFERENCES.json' in first and index_of(out, 'run started') < started,
      f'{len(refs)} references, the run started at event {index_of(out, "run started")}, the first task at {started}')


def test_h0():
    where = 'C2b eps=2 N=16'
    v, out = dev_run('h0', plant={('read', where): dict(dh0=1e-3)})
    sc = load(out, log_of(out)['scored'][where])
    c("integration 3: each point's h0, fixed before its evolution and passed apart: a record whose h0 differs fails its read",
      isinstance(v, dict) and v['slots']['R2']['where'] == where and 'fixed before its evolution' in sc['outcomes'][0]['why'],
      sc['outcomes'][0]['why'][:110])
    src = open(dr.__file__, encoding='utf-8').read()
    member = src[src.index('def read_member('):src.index('def read_state(')]
    body = src[src.index('def read_state('):src.index('def arm_judgment(')]
    c("integration 3: read_state writes fixed.json, h0 among it, before its first evolution; read_member evolves nothing "
      "before it hands its state to read_state", body.index("f'{rel}/fixed.json'") < body.index('mb.pair_runs(')
      and 'pair_runs' not in member and 'return read_state(' in member, 'by their source, line order')


def test_dependency(out):
    run = dr.Run(None, out, False, F, dict(qc.QREG, seed=SEED), SEED)
    run.open()
    t = next(t for t in dr.plan_tasks(run) if t['id'] == 'read/C3 eps=1 N=24')
    seen = {}
    real = score.score_point

    def spy(point, ref, dep, *, h0):
        seen['dep'] = dep
        raise KeyboardInterrupt
    score.score_point = spy
    try:
        try:
            dr.score_read(run, *t['read'], t['kwargs']['rel'])
        except KeyboardInterrupt:
            pass
    finally:
        score.score_point = real
    want = load(out, run.log['scored']['C3 eps=1 N=16'])
    c('integration 4: the N = 16 dependency is its recorded score, read from its file', seen.get('dep') == want,
      f"the score at {run.log['scored']['C3 eps=1 N=16']}")
    path = os.path.join(out, run.log['scored']['C3 eps=1 N=16'])
    with open(path, 'a', encoding='utf-8') as f:
        f.write(' ')
    try:
        dr.score_read(run, *t['read'], t['kwargs']['rel'])
        got = 'proceeded'
    except PermissionError as e:
        got = str(e)
    c('integration 4: a dependency score that differs from its logged SHA-256 is refused', 'differs from the SHA-256' in got, got[:100])
    try:
        dr.Run(None, out, False, F, dict(qc.QREG, seed=SEED), SEED).open()
        got = 'resumed'
    except PermissionError as e:
        got = str(e)
    c('integration 4: and a resume over it is refused, never rebuilt', 'differs from the SHA-256 it logged' in got, got[:100])


def test_routing():
    where = 'C2b eps=0.25 N=16'
    v, out = dev_run('routing', plant={('read', where): dict(miss=1.0)})
    it = items_of(out)
    c('integration 5: each result routed to its own slot: a read failed in R2, which R4 and R5 do not inherit',
      isinstance(v, dict) and v['slots']['R2'] == dict(verdict='NOT QUALIFIED', check='read', where=where)
      and v['slots']['R4']['verdict'] == v['slots']['R5']['verdict'] == 'QUALIFIED'
      and not any(i['where'] == where for k in ('R4', 'R5', 'common') for i in it[k] if not i['passed']),
      v['text'] if isinstance(v, dict) else repr(v))


def test_resume():
    where = 'P5 eps=1 N=16'
    v1, out = dev_run('resume', plant={('read', where): dict(interrupt=True)})
    before = items_of(out)
    done = set(log_of(out)['tasks'])
    v2, _ = dev_run('resume', out=out)
    after = items_of(out)
    ran = {x[1] for x in CALLS if x[0] in ('context', 'read')}
    same = all(after[k][:len(before[k])] == before[k] for k in before)
    rerun = [t for t in done if t.split('/', 1)[1] in ran]
    c('integration 6: the recorded outcomes, unchanged on a resume: the items reloaded, no finished task run again',
      isinstance(v1, KeyboardInterrupt) and isinstance(v2, dict) and same and not rerun
      and all(v2['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS),
      f'{len(done)} tasks done before the interruption, {sum(len(x) for x in before.values())} items kept; '
      f'rerun {rerun[:3]}; {v2["text"] if isinstance(v2, dict) else repr(v2)}')


def test_allowance():
    plant = {('allowance', 'gates_rigid_16'): {'R1': [5], 'R3': [4, 5]}}
    v, out = dev_run('allowance', plant=plant)
    it = next(i for i in items_of(out)['common'] if i['check'] == 'control 9' and i['where'] == 'gates_rigid_16')
    want = [dict(slot='R1', N=16, step=5, h=0.1 / 32), dict(slot='R3', N=16, step=4, h=0.1 / 16), dict(slot='R3', N=16, step=5, h=0.1 / 32)]
    gate = load(out, 'GATE.json')
    c("integration 7: control 9's allowance-only steps reach its item, the gate record and the verdict, with slot, cutoff and step",
      it['on_allowance'] == want and gate['on_allowance'] == want and isinstance(v, dict) and v['on_allowance'] == want
      and v['slots']['R1']['verdict'] == 'QUALIFIED', f'{len(want)} steps')
    plant[('read', 'P5 eps=2 N=16')] = dict(interrupt=True)
    v1, out = dev_run('allowance_resume', plant=plant)
    v2, _ = dev_run('allowance_resume', out=out)
    c('integration 7: and through a resume', isinstance(v1, KeyboardInterrupt) and isinstance(v2, dict) and v2['on_allowance'] == want,
      f"{len(v2['on_allowance']) if isinstance(v2, dict) else repr(v2)} steps after the resume")
    plant = {('allowance', 'gates_rigid_24'): {'R3': [5]}, ('context', 'gates_rigid_24', 'c9'): True}
    v, out = dev_run('allowance_beyond', plant=plant)
    it = next(i for i in items_of(out)['common'] if i['check'] == 'control 9' and i['where'] == 'gates_rigid_24')
    c('integration 7: a row beyond both lines takes the same path: its item fails, its steps kept, and the run stops',
      it['passed'] is False and it['on_allowance'] == [dict(slot='R3', N=24, step=5, h=0.1 / 32)] and isinstance(v, dict)
      and v['stopped'] == 'run' and v['on_allowance'] == it['on_allowance'], v['text'] if isinstance(v, dict) else repr(v))


def test_stops():
    v, out = dev_run('stop_common', plant={('context', 'gates_R1_R3', 'c4'): True})
    ran = [x for x in CALLS if x[0] == 'context' and x[1] in score.APART]
    gate = load(out, 'GATE.json')
    c('the stops: a common gate fails, the run stops, every slot NOT QUALIFIED with it named, and no slot runs',
      isinstance(v, dict) and v['stopped'] == 'run' and all(v['slots'][s] == dict(verdict='NOT QUALIFIED', check='control 4', where='gates_R1_R3')
                                                            for s in score.SLOTS) and not ran and gate['passed'] is False and gate['stop'],
      v['text'] if isinstance(v, dict) else repr(v))
    v, out = dev_run('stop_slot', plant={('context', 'R2', 'c3'): True})
    r2 = [x for x in CALLS if x[0] == 'read' and x[1] in slot_reads('R2')]
    c("the stops: a slot's control fails: that slot NOT QUALIFIED, its reads never run; the other slots qualify",
      isinstance(v, dict) and v['slots']['R2'] == dict(verdict='NOT QUALIFIED', check='control 3', where='R2') and not r2
      and v['slots']['R4']['verdict'] == v['slots']['R5']['verdict'] == 'QUALIFIED', v['text'] if isinstance(v, dict) else repr(v))
    r5 = [m for m in F['members'] if m['slot'] == 'R5' and m['N'] == 16]
    first = dr.label(*min(((m['member'], m['N'], m['eps']) for m in r5), key=lambda x: dr.read_cost(next(m for m in r5 if (m['member'], m['N'], m['eps']) == x), qc.QREG)['steps']))
    v, out = dev_run('stop_read', plant={('read', first): dict(miss=1.0)})
    after = [x[1] for x in CALLS if x[0] == 'read' and x[1] in slot_reads('R5')]
    skipped = [e for e in events(out) if e.endswith('not run, its slot stopped') and 'C2a_R5' in e]
    c("the stops: a slot's read fails: that slot's reads not yet started do not run, and the others go on",
      isinstance(v, dict) and v['slots']['R5'] == dict(verdict='NOT QUALIFIED', check='read', where=first)
      and len(after) + len(skipped) == len(slot_reads('R5')) and skipped and v['slots']['R4']['verdict'] == 'QUALIFIED',
      f'{first} failed: {len(after)} of {len(slot_reads("R5"))} R5 reads ran, {len(skipped)} not run')
    where = 'C2a eps=1 N=24'
    v, out = dev_run('stop_c1', plant={('read', where): dict(c1=1e-9)})
    c('the stops: control 1 at a member fails during the slots: the run stops, every slot NOT QUALIFIED, those read included',
      isinstance(v, dict) and v['stopped'] == 'run' and all(v['slots'][s] == dict(verdict='NOT QUALIFIED', check='control 1 at the member', where=where)
                                                            for s in score.SLOTS), v['text'] if isinstance(v, dict) else repr(v))
    where = 'C2b eps=1 N=16'
    v, out = dev_run('step1', plant={('read', where): dict(step1=True)})
    c("step 1's failure, an item of its own named in the verdict, apart from the time arm's checks",
      isinstance(v, dict) and v['slots']['R2'] == dict(verdict='NOT QUALIFIED', check='step 1', where=where), v['slots']['R2'] if isinstance(v, dict) else repr(v))


def test_arms():
    v, _ = dev_run('arm_broken', plant={('read', 'C3 eps=2 N=16'): dict(green=True)})
    c('the arms: the broken pair left green stops the run as at a common gate', isinstance(v, dict) and v['stopped'] == 'run'
      and v['slots']['R4']['check'] == 'arm: the broken pair', v['text'] if isinstance(v, dict) else repr(v))
    v, _ = dev_run('arm_kick', plant={'kick_green': True})
    c('the arms: the kick left green stops the run', isinstance(v, dict) and v['stopped'] == 'run'
      and v['slots']['R1']['check'] == 'arm: the kick at half its factor', v['text'] if isinstance(v, dict) else repr(v))
    v, _ = dev_run('arm_boot', plant={('read', 'T3_R4 eps=1 N=16'): dict(step1=True)})
    c("the arms: an unmutated read that does not complete leaves its arm failed, and the run stops", isinstance(v, dict) and v['stopped'] == 'run'
      and v['slots']['R4']['check'] == 'arm: the Krein form flipped', v['text'] if isinstance(v, dict) else repr(v))


def test_harness():
    v, out = dev_run('harness', plant={('read', 'C3 eps=1 N=16'): dict(raise_=True)})
    stops = log_of(out)['stops']
    v2, _ = dev_run('harness', out=out)
    c("a task's own exception is a harness error: the run stops with it recorded, every slot NOT QUALIFIED, and a resume is refused",
      isinstance(v, dict) and stops and 'harness error' in stops[0]['stop'] and 'harness error' in (v['stopped_by'] or '')
      and not any(v['slots'][s]['verdict'] == 'QUALIFIED' for s in score.APART)
      and isinstance(v2, PermissionError) and 'recorded stop' in str(v2), f"{stops[0]['stop'][:90] if stops else None}; resume: {v2!r}"[:220])


def test_bootstrap():
    where = [dr.label(*b) for b in guard.BOOTSTRAP]
    v1, out = dev_run('boot', plant={('read', 'C2b eps=0.25 N=16'): dict(interrupt=True)})
    lg = log_of(out)
    g = index_of(out, 'gate record written')
    kept = [x for x in lg['items'] if any(dr.safe(w) in x[1] for w in where)]
    c('the two unmutated reads: run with the gates, before the gate record, kept, and scored with R4 once the gates pass',
      all(first_started(out, f'read/{w}') < g for w in where) and all(w in lg['scored'] for w in where)
      and any(p == 'R4' for p, _ in kept), f'their items in {sorted({p for p, _ in kept})}')
    CALLS.clear()
    v2, _ = dev_run('boot', out=out, keep=True)
    again = [x for x in CALLS if x[0] == 'read' and x[1] in where]
    c('the two unmutated reads: not repeated on a resume once recorded', isinstance(v2, dict) and not again,
      f'{len(CALLS)} calls on the resume, none of them the two reads')


def test_gate_file():
    v, out = dev_run('gatefile')
    lg = log_of(out)
    run = dr.Run(None, out, False, F, dict(qc.QREG, seed=SEED), SEED)
    run.open()
    ctxt = run.ctxt()
    slot_read = 'C2b eps=2 N=24'
    refused = []
    for gate_sha, stem_N_eps in ((None, ('C2b', 24, 2.0)), (None, ('C3', 16, 2.0))):
        try:
            dr.call('read', dict(ctxt=ctxt, stem=stem_N_eps[0], N=stem_N_eps[1], eps=stem_N_eps[2], rel='reads/probe_' + str(len(refused)), gate_sha=gate_sha, arm=None))
            refused.append(False)
        except PermissionError:
            refused.append(True)
        except Exception:
            refused.append('other')
    c("the gate record's flag: a slot's read before the gate record is refused; an unmutated read the arms follow proceeds",
      refused == [True, False], f'{slot_read}: refused {refused[0]}; C3 eps=2 N=16: refused {refused[1]}')
    with open(os.path.join(out, 'GATE.json'), 'a', encoding='utf-8') as f:
        f.write(' ')
    try:
        dr.call('read', dict(ctxt=ctxt, stem='C2b', N=24, eps=2.0, rel='reads/probe_tampered', gate_sha=lg['gate']['sha256'], arm=None))
        got = 'proceeded'
    except PermissionError as e:
        got = str(e)
    c("the gate record's file: a GATE.json that differs from its logged SHA-256 refuses every slot's read",
      'differs from the SHA-256' in got, got[:100])


def test_jobs():
    real = dr.MEMORY_BUDGET
    dr.MEMORY_BUDGET = 1.0
    try:
        v, out = dev_run('jobs', jobs=2)
    finally:
        dr.MEMORY_BUDGET = real
    ev = events(out)
    running, overlap_reads, overlap_any = set(), 0, 0
    for e in ev:
        if e.endswith(': started'):
            tid = e[:-len(': started')]
            if tid.startswith('read/') and any(r.startswith('read/') for r in running):
                overlap_reads += 1
            overlap_any += bool(running)
            running.add(tid)
        elif e.endswith(': done'):
            running.discard(e[:-len(': done')])
    c('the jobs: two spawned jobs run the schedule to the same verdict, each task in a fresh process',
      isinstance(v, dict) and all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS) and overlap_any > 0,
      f'{overlap_any} tasks started beside another; {v["text"] if isinstance(v, dict) else repr(v)}'[:200])
    c('the jobs: no read starts beside another beyond the memory budget', overlap_reads == 0, f'{overlap_reads} reads overlapped')


def frozen_tree():
    """A frozen temporary tree in the repository's layout, as test_guard.py builds one: this folder but its asides, the
    terms beside the driver, and M8.16.1's files the freeze holds with its instrument and the members' records; the
    manifest pinned, FROZEN.json written with the test's own seed, and the freeze block built. (folder, block SHA-256)."""
    root = tempfile.mkdtemp(dir=TMP)
    q, m = os.path.join(root, QREL), os.path.join(root, MREL)
    skip = lambda d, names: [n for n in names if n in ('__pycache__', '.DS_Store')  # noqa: E731
                             or os.path.relpath(os.path.join(d, n), HERE).replace(os.sep, '/') in guard.ASIDE_DIRS + guard.ASIDE_FILES]
    shutil.copytree(HERE, q, ignore=skip)
    os.makedirs(os.path.join(m, 'run', 'out'))
    for rel in ['run/seeds.py', 'run/FROZEN.json'] + [f'run/out/{s}.json' for s in ld.MEMBERS]:
        shutil.copy2(os.path.join(ld.M8161, rel), os.path.join(m, rel))
    shutil.copytree(os.path.join(ld.M8161, 'instrument'), os.path.join(m, 'instrument'), ignore=shutil.ignore_patterns(*fb.INSTRUMENT_ASIDE))
    shutil.copy2(os.path.join(HERE, 'terms', 'm8_20_task_details.md'), os.path.join(q, guard.TERMS))
    pm.pin(q, git=False)
    wg.write(q, FLOORS, 'test', seed=FREEZE_SEED)
    fb.write(q)
    return q, guard.sha256(os.path.join(q, 'FREEZE_BLOCK.md'))


def refused(fn, *a, **k):
    try:
        fn(*a, **k)
        return False, 'proceeded'
    except PermissionError as e:
        return True, str(e)


def test_registered():
    CALLS.clear()
    PLANT.clear()
    q, block = frozen_tree()
    count, real = [0], guard.frozen

    def spy(root=None):
        count[0] += 1
        return real(root)
    guard.frozen = spy
    try:
        v = dr.run_registered(block, jobs=1, root=q)
    finally:
        guard.frozen = real
    tasks = len(log_of(os.path.join(q, 'record'))['tasks'])
    tr = open(os.path.join(q, 'record', 'driver.out'), encoding='utf-8').read()
    c('the registered path, on a frozen tree and the stand-ins: every slot QUALIFIED, the freeze checked again in every job, '
      'its verdict the registered run\'s', isinstance(v, dict) and all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS)
      and count[0] >= tasks + 1 and v['registered'] is True and f"\nverdict: {v['text']}\n" in tr,
      f'guard.frozen called {count[0]} times for {tasks} tasks')
    q2, b2 = frozen_tree()
    ok1, d1 = refused(dr.run_registered, '0' * 64, 1, q2)
    path = os.path.join(q2, 'FREEZE_BLOCK.md')
    text = open(path, encoding='utf-8').read()
    pin = open(os.path.join(q2, 'FROZEN_PIN'), encoding='utf-8').read().strip()
    open(path, 'w', encoding='utf-8').write(text.replace(f'`FROZEN_PIN`, holds `{pin}`', f'`FROZEN_PIN`, holds `{"0" * 64}`', 1))
    ok2, d2 = refused(dr.run_registered, guard.sha256(path), 1, q2)
    c('the published block: a block whose SHA-256 is not the one given, and one whose pins are not the tree\'s, refused before '
      'anything runs', ok1 and ok2 and not os.path.exists(os.path.join(q2, 'record')), f'{d1}; {d2}')
    run = dr.Run(q, os.path.join(q, 'record'), True, guard.frozen(q), dict(qc.QREG, seed=FREEZE_SEED), FREEZE_SEED)
    ctxt = dict(run.ctxt(), seed=SEED)
    ok3, d3 = refused(dr.call, 'read', dict(ctxt=ctxt, stem='C3', N=16, eps=2.0, rel='reads/probe_seed', gate_sha=None, arm=None))
    dr.TASKS['kick'] = dr.task_kick                       # the real task, which refuses before it computes anything
    try:
        ok4, d4 = refused(dr.call, 'kick', dict(ctxt=ctxt, P=dict(qc.QREG, seed=SEED), floors=None, rel='arms/probe_seed'))
    finally:
        dr.TASKS['kick'] = s_kick
    c('the seeds apart at every draw: a development seed refused in the registered run, by a read and by a control',
      ok3 and ok4 and 'registered run takes the registered seed alone' in d3 + d4, f'{d3}; {d4}')
    with open(os.path.join(q, 'score.py'), 'a', encoding='utf-8') as f:
        f.write('\n')
    ok5, d5 = refused(dr.run_registered, block, 1, q)
    c('a resume on a changed tree is refused, by the freeze before the log is read', ok5, d5)


def test_context_floors():
    """The real context task hands qcontrols.run_context the floors whole, as qcontrols.run does, so that a rigid cutoff's
    table is taken from them once; taken twice, the lookup fails (entry 60's first plumbing pass)."""
    seen, real = [], qc.run_context

    def spy(name, Pc, controls, floors, out, dev, stop_on_failure):
        seen.append((name, floors, stop_on_failure))
        return {}, None
    qc.run_context = spy
    try:
        out = os.path.join(TMP, 'context_floors')
        os.makedirs(out)
        ctxt = dict(out=out, root=None, registered=False, dev=True, seed=SEED, F=F)
        got = dr.task_context(ctxt, None, 'gates_rigid_16', dict(qc.QREG, seed=SEED), F['floors'], None)
    finally:
        qc.run_context = real
    Pc = next(Pc for n, Pc, _ in qc.contexts(dict(qc.QREG, seed=SEED)) if n == 'gates_rigid_16')
    once = qc.floors_for(F['floors'], Pc)
    try:
        qc.floors_for(once, Pc)
        twice = 'proceeded'
    except KeyError as e:
        twice = f'KeyError {e}'
    c("the context task: qcontrols.run_context given the floors whole and told to stop on failure; it takes the rigid "
      "cutoff's table from them once, and twice is refused", seen == [('gates_rigid_16', F['floors'], True)] and got['files'] == []
      and once['B'] is F['floors']['B']['16'] and twice.startswith('KeyError'), f'{len(seen)} call; taken twice: {twice}')


def s_note(ctxt, F, rel):
    CALLS.append(('note', rel))
    return dict(files=[dr.write_once(ctxt['out'], f'{rel}/note.json', dict(note=rel))])


def test_dev_tasks():
    """run_dev's development tasks: run and logged, never waited for by the gate record, giving no item; one of another
    phase, or with a task's id, refused before anything runs."""
    def extra(ctxt):
        return [dict(id=f'note/{i}', kind='note', part='dev', phase='dev', deps=[], memory=0, cost=0, outputs=[f'notes/{i}'],
                     kwargs=dict(ctxt=ctxt, rel=f'notes/{i}')) for i in (1, 2)]
    dr.TASKS['note'] = s_note
    try:
        out = os.path.join(TMP, 'dev_tasks')
        CALLS.clear()
        PLANT.clear()
        v = dr.run_dev(out, SEED, qc.QREG, F, extra=extra)
        log = log_of(out)
        green = dev_run('dev_tasks_parent')[0]
        logged = all(f'notes/{i}/note.json' in log['outputs'] and f'note/{i}' in log['tasks'] for i in (1, 2))
        g = index_of(out, 'gate record written')
        notes = [first_started(out, f'note/{i}') for i in (1, 2)]
        items = [rel for _, rel in log['items'] if 'note' in rel]
        c("run_dev's development tasks: each run and its output logged with its SHA-256; the gate record written before they "
          'start, so it waits for none; no item from them, the verdict the parent\'s', logged and all(n is not None and n > g for n in notes)
          and not items and isinstance(v, dict) and v['slots'] == green['slots'], f'gate record at event {g}, the notes at {notes}')
        bad = [lambda ctxt: [dict(extra(ctxt)[0], phase='gate')], lambda ctxt: [dict(extra(ctxt)[0], id='context/gates_c1_c2')]]
        got = []
        for i, e in enumerate(bad):
            try:
                dr.run_dev(os.path.join(TMP, f'dev_bad_{i}'), SEED, qc.QREG, F, extra=e)
                got.append((False, 'proceeded'))
            except ValueError as x:
                got.append((True, str(x)))
        ran = [os.path.exists(os.path.join(TMP, f'dev_bad_{i}', 'contexts')) for i in range(2)]
        c("a development task of the gates' phase, and one with a task's id, refused before anything runs",
          all(x[0] for x in got) and not any(ran), '; '.join(x[1][:70] for x in got))
    finally:
        del dr.TASKS['note']


def test_loaded():
    n = dr.check_loaded(HERE)
    probes = []
    for name, path in (('outside', os.path.join(ld.M8161, 'run', 'driver.py')), ('sourceless', os.path.join(HERE, 'stray.pyc'))):
        mod = types.ModuleType(f'probe_{name}')
        mod.__file__ = path
        sys.modules[mod.__name__] = mod
        try:
            probes.append(refused(dr.check_loaded, HERE))
        finally:
            del sys.modules[mod.__name__]
    q, _ = frozen_tree()
    with open(os.path.join(q, 'member.py'), 'a', encoding='utf-8') as f:
        f.write('\n')
    changed = refused(dr.check_loaded, q)
    c('the loaded modules: each held to the manifest, the instrument or the seeds; one from outside the freeze, a sourceless '
      'compiled file, and one the tree holds changed, each refused', n > 20 and all(p[0] for p in probes) and changed[0],
      f'{n} held; {probes[0][1][:60]}; {probes[1][1][:60]}; {changed[1][:60]}')


def main():
    global F
    install()
    dr.QUIET = True
    F = dev_F()
    try:
        out = test_green()
        test_obligations(out)
        test_references(out)
        test_h0()
        test_dependency(out)
        test_routing()
        test_resume()
        test_allowance()
        test_stops()
        test_arms()
        test_harness()
        test_bootstrap()
        test_gate_file()
        test_jobs()
        test_registered()
        test_dev_tasks()
        test_context_floors()
        test_loaded()
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
