#!/usr/bin/env python3
"""The driver's tests (DRIVER_PLAN.md: test 4's stops and resume through the driver, the driver's integration tests, the
obligations carried under item 10, and the guard's tests that need the driver), on stand-ins: no member is continued or
evolved, no rigid family read, no instrument call made, and no registered seed drawn.

The stand-ins take the tasks' places (driver.TASKS and driver.READ) and write what each task writes, in its form:
- a context, one output per control, all passing unless a test plants a failure, control 9's drift rows with the
  allowance-only steps a test plants;
- a continuum run, its output;
- the kick arm, a read far from Theorem 3.7's values unless a test plants it near, so that it goes red;
- a read, fixed.json, then point.json, reports.json and spectra.json: at the stored centres, converging at second order
  along the ladder within each group's b_g, with the stored Krein signs, unless a test plants a miss, a value that
  cannot be measured, a read refused at h0 by its admission, an exhausted machine or a changed tree; at an unmutated
  read an arm follows, arm.json, red unless planted green, and at a refused read the driver's own arm_judgment's.
Each stand-in records its calls, so a test can tell what ran and what was loaded. The read's own steps 2 to 8,
driver.read_state, are tested on fakes of member.py's calls, shaped as theirs, with no instrument call, its record of
every fit, spectra.json, and each step's fits as they are made among them; the arms' results, driver.arm_judgment, on a
fake of member.read; and control 6's record, qcontrols.c6 on planted snapshots: at h0 the reference's fit beside the
copy's, each fit written where it is made; a run past C-bar at h0/8, which leaves h0's fits on disk; and the kick's
fits logged before kick.json.

Usage: python3 -I -B test_driver.py"""
import contextlib
import errno
import io
import json
import os
import py_compile
import shutil
import subprocess
import sys
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import driver as dr  # noqa: E402
import guard  # noqa: E402
import loader as ld  # noqa: E402
import member as mb  # noqa: E402
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402
import readcore as rc  # noqa: E402
import score  # noqa: E402
import write_guard as wg  # noqa: E402
import pin_manifest as pm  # noqa: E402
import freeze_block as fb  # noqa: E402

import numpy as np  # noqa: E402

SEED = 7301616                  # a development seed, used by no other run
FREEZE_SEED = 7301717           # the seed a test freeze is written with, standing for the registered one
QREL = 'files/tools/files/openwave/files/m8-20-1/run'
MREL = 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1'
FLOORS = os.path.join(HERE, *guard.REVIEWED_FLOORS[0].split('/'))   # the reviewed dry run's floors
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
    near, unread = PLANT.get('kick_green'), PLANT.get('kick_unread')
    f = [2.0 + 1e-6, 3.0 - 1e-6] if near else [2.5] if unread else [2.5, 3.5]
    return dict(files=[dr.write_once(ctxt['out'], f'{rel}/kick.json', dict(rows=[dict(reads={'1': dict(expected=[2.0, 3.0],
                                                                                                          full=dict(frequencies=f, read=not unread))})]))])


def s_read(stem, N, eps, seed, F, out, rel, arm=None, instrument=None):
    """A read in its form, at the stored centres, every scored check passing unless a test plants a miss."""
    where = dr.label(stem, N, eps)
    CALLS.append(('read', where))
    plant = PLANT.get(('read', where), {})
    if plant.get('raise_'):
        raise RuntimeError('a planted harness error')
    if plant.get('memory'):
        raise MemoryError('a planted exhaustion of memory')
    if plant.get('disk'):
        raise OSError(errno.ENOSPC, 'No space left on device, planted')
    if plant.pop('interrupt', False):
        raise KeyboardInterrupt('a planted interruption')
    if plant.get('touch'):                                   # the tree changed while the task runs
        with open(os.path.join(os.path.dirname(out), 'score.py'), 'a', encoding='utf-8') as f:
            f.write('\n')
    ref = ld.reference(ld.load(stem, N, eps))
    files, ladder = [], score.LADDER if score.has_ladder(dict(member=stem, N=N, eps=eps)) else score.LADDER[:1]
    point = dict(member=stem, slot=ref['slot'], N=N, eps=eps, ladder=len(ladder) > 1, admission=dict(ok=True, why=''),
                 past_cbar=False, reads=[])
    reports = dict(point=where, step1=dict(ok=True, field=None, why='', seed=None, solved=[]))
    if plant.get('step1'):
        reports['step1'] = dict(ok=False, field='seed', why='seed: planted', seed=None, solved=[])
        point['admission'] = dict(ok=False, why='step 1: seed: planted')
        files += [dr.write_once(out, f'{rel}/point.json', point), dr.write_once(out, f'{rel}/reports.json', reports),
                  dr.write_once(out, f'{rel}/spectra.json', dict(point=where, fits=[], why='step 1 failed, so nothing was fitted'))]
        if arm:
            files.append(dr.write_once(out, f'{rel}/arm.json', dict(arm=arm, red=False, why='the unmutated read did not complete: step 1')))
        return files
    h0 = 0.01
    files.append(dr.write_once(out, f'{rel}/fixed.json', dict(point=where, h0=h0)))
    point['h0'] = h0 * (1 + plant.get('dh0', 0.0))
    if plant.get('refused'):                                 # its admission fails at h0, controls 1 and 7 passing
        point['admission'] = dict(ok=False, why='the read at h0/1: match: planted')
        reports.update(control1=dict(worst=1e-14, invalid=[]), control7=dict(worst=1e-12, invalid=[]))
        failed = dict(fit='full', fitted=True, admission=dict(ok=False, why='match: planted'), rank=0, eigenvalues=[],
                      fractions=[], admitted=[], groups=[])
        stop = 'the read stopped at h0/1, where its admission failed'
        fits = dr.kept_fits('ladder', 1, [failed], dr.NO_REFIT) + [x for f in ladder[1:] for x in dr.kept_fits('ladder', f, [], stop)]
        files += [dr.write_once(out, f'{rel}/point.json', point), dr.write_once(out, f'{rel}/reports.json', reports),
                  dr.write_once(out, f'{rel}/spectra.json', dict(point=where, fits=fits))]
        if arm:
            files.append(dr.write_once(out, f'{rel}/arm.json', dr.arm_judgment(arm, {}, None, ref, [], point)))
        return files
    for f in ladder:
        cs, fl, kr = [], [], []
        for g in ref['groups']:
            b = rc.tolerance(complex(*g['lead']))
            cz = complex(*g['stored']) + (100 * b / f ** 2 if len(ladder) > 1 else 0.5 * b) * (1 + plant.get('miss', 0.0) * 1e3)
            cs.append([cz.real, cz.imag])
            fl.append(1e-9 * b)
            kr.append([g['sign'], True] if g['cls'] == 'imag' else None)
        point['reads'].append(dict(f=f, hw=0.1, centres=cs, floors=fl, krein=kr))
    reports.update(control1=dict(worst=plant.get('c1', 1e-14), invalid=[]), control7=dict(worst=1e-12, invalid=[]))
    if plant.get('c1_invalid'):
        reports['control1'] = dict(worst=None, invalid=['Verlet, run 1, observation 2'])
    if plant.get('c7_invalid'):
        reports['control7'] = dict(worst=None, invalid=['h0/1, run 0, observation 3, charge 0'])
    if N == 16:
        reports['verlet'] = dict(centres=point['reads'][0]['centres'])
    files += [dr.write_once(out, f'{rel}/point.json', point), dr.write_once(out, f'{rel}/reports.json', reports),
              dr.write_once(out, f'{rel}/spectra.json',
                            dict(point=where, fits=[x for f in ladder for x in dr.kept_fits('ladder', f, [], 'a stand-in, which fits nothing')]))]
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
    v, out = dev_run('arm_kick_unread', plant={'kick_unread': True})
    it = next((i for i in items_of(out)['common'] if i['check'] == 'arm: the kick at half its factor'), {})
    c("the arms: a kick read that does not read every exact frequency is not red, its named check not reached: its item "
      "fails and the run stops", isinstance(v, dict) and v['stopped'] == 'run' and it.get('passed') is False and 'not reached' in it.get('why', '')
      and v['slots']['R1'] == dict(verdict='NOT QUALIFIED', check='arm: the kick at half its factor', where='R1 N=16'), it.get('why', repr(v))[:110])
    v, out = dev_run('arm_refused', plant={('read', 'C3 eps=2 N=16'): dict(refused=True)})
    it = next((i for i in items_of(out)['common'] if i['check'] == 'arm: the broken pair'), {})
    c("the arms: an unmutated read refused at h0 by its admission leaves its arm not red: its item fails and the run stops as "
      "at a common gate (M8.20.1's terms, MUTATION ARMS: WHAT IS ADDED)", isinstance(v, dict) and v['stopped'] == 'run'
      and v['slots']['R4']['check'] == 'arm: the broken pair' and it.get('passed') is False
      and 'did not complete at h0' in it.get('why', ''), it.get('why', repr(v))[:110])


def test_harness():
    where = 'C3 eps=1 N=16'
    tid = f'read/{where}'
    v, out = dev_run('harness', plant={('read', where): dict(raise_=True)})
    stops = log_of(out)['stops']
    c("a task's own exception is a harness error, late in the run: the run stops with it recorded, every slot NOT QUALIFIED, "
      "R1 and R3 among them, the error named as its own outcome with its task",
      isinstance(v, dict) and stops and stops[0].get('harness') == tid and 'harness error' in (v['stopped_by'] or '')
      and all(v['slots'][s] == dict(verdict='NOT QUALIFIED', check='a harness error', where=tid) for s in score.SLOTS)
      and v['text'].startswith(f'The run stopped on a harness error at {tid}.'), v['text'][:200] if isinstance(v, dict) else repr(v))
    files = ('RUNLOG.json', 'VERDICT.json', 'driver.out', 'GATE.json')
    before = {f: guard.sha256(os.path.join(out, f)) for f in files}
    v2, _ = dev_run('harness', out=out)
    after = {f: guard.sha256(os.path.join(out, f)) for f in files}
    c('a start on the stopped run, its verdict written: no task run and nothing written, the verdict returned as recorded',
      isinstance(v2, dict) and v2 == v and not CALLS and before == after, f'{len(CALLS)} calls; files unchanged: {before == after}')
    run = dr.Run(None, out, False, F, dict(qc.QREG, seed=SEED), SEED)
    run.log = log_of(out)
    ok, d = refused(dr.execute, run, [], dr.Inline())
    c('no task starts past a recorded stop: the scheduler refuses first (guard.require_resume)', ok and 'recorded stop' in d, d[:100])


def test_stop_commit():
    """Interrupted right after the save that holds a failed common item: its stop is in that save, and a second start
    runs no task. A record whose common failure has no stop, as the first version could leave one, has the stop read
    from its items."""
    real, armed = dr.Run.commit, [True]

    def commit(self, **changes):
        real(self, **changes)
        if armed[0] and score.failed(self.items['common']) is not None:
            armed[0] = False
            raise KeyboardInterrupt("planted, right after the failed item's save")
    dr.Run.commit = commit
    try:
        v1, out = dev_run('stop_commit', plant={('context', 'gates_R1_R3', 'c4'): True})
    finally:
        dr.Run.commit = real
    lg = log_of(out)
    c('a failed common item and its stop committed in one save: interrupted right after it, the log holds both',
      isinstance(v1, KeyboardInterrupt) and lg['stops'] and lg['stops'][0]['stop'].startswith('control 4 at gates_R1_R3')
      and any('gates_R1_R3' in rel for _, rel in lg['items']), f"{lg['stops'][0]['stop'][:80] if lg['stops'] else 'no stop'}")
    copy = out + '_nostop'
    shutil.copytree(out, copy)
    v2, _ = dev_run('stop_commit', out=out)
    want = dict(verdict='NOT QUALIFIED', check='control 4', where='gates_R1_R3')
    c("a start after that stop runs no task: it writes the gate record, the stop's verdict and the transcript",
      isinstance(v2, dict) and not CALLS and v2['stopped'] == 'run' and all(v2['slots'][s] == want for s in score.SLOTS)
      and load(out, 'GATE.json')['passed'] is False, f"{len(CALLS)} calls; {v2['text'] if isinstance(v2, dict) else repr(v2)}"[:200])
    lg = log_of(copy)
    lg['stops'] = []
    with open(os.path.join(copy, 'RUNLOG.json'), 'w', encoding='utf-8') as f:
        json.dump(lg, f, indent=1)
    v3, _ = dev_run('stop_commit_nostop', out=copy)
    stops = log_of(copy)['stops']
    c('a common failure committed without its stop: a start reads the stop from the items, runs no task, and gives the same verdict',
      isinstance(v3, dict) and not CALLS and v3['slots'] == v2['slots'] and stops and stops[0].get('read') == 'from the items',
      f"{len(CALLS)} calls; {stops[0] if stops else 'no stop'}"[:160])


def test_score_resume():
    """Reads done before an interruption and not scored, scored by the resume before it starts anything: after the last
    read's save; with a read that waits on its N = 16 dependency; and with a score that fails, which stops its slot before
    another of its reads starts."""
    real, n = dr.complete_task, len(F['members'])

    def last(run, t, value):
        real(run, t, value)
        if sum(x.startswith('read/') for x in run.log['tasks']) == n:
            raise KeyboardInterrupt("planted, right after the last read's save")
    dr.complete_task = last
    try:
        v1, out = dev_run('score_last')
    finally:
        dr.complete_task = real
    before = len(log_of(out)['scored'])
    v2, _ = dev_run('score_last', out=out)
    after = len(log_of(out)['scored'])
    c("interrupted after the last read's save, before its score: the resume scores every read done, runs none again, and "
      "every slot qualifies", isinstance(v1, KeyboardInterrupt) and before < n and after == n and not [x for x in CALLS if x[0] == 'read']
      and isinstance(v2, dict) and all(v2['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS) and v2['unscored'] == [],
      f'{before} of {n} scored before the resume, {after} after')
    waiting = []

    def early(run, t, value):
        real(run, t, value)
        if not waiting and t['kind'] == 'read' and t['read'][1] == 24 and f"read/{dr.label(t['read'][0], 16, t['read'][2])}" not in run.log['tasks']:
            waiting.append((dr.label(*t['read']), dr.label(t['read'][0], 16, t['read'][2])))
            raise KeyboardInterrupt('planted, right after a read whose N = 16 dependency has not run')
    dr.complete_task = early
    try:
        v1, out = dev_run('score_wait')
    finally:
        dr.complete_task = real
    v2, _ = dev_run('score_wait', out=out)
    order = list(log_of(out)['scored'])
    ok = bool(waiting) and isinstance(v1, KeyboardInterrupt) and isinstance(v2, dict) and all(v2['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS)
    c('a read done before its N = 16 dependency, then an interruption: the resume scores it once the dependency is scored',
      ok and order.index(waiting[0][0]) > order.index(waiting[0][1]), f'{waiting[0][0] if waiting else None} after {waiting[0][1] if waiting else None}')
    r5 = [m for m in F['members'] if m['slot'] == 'R5' and m['N'] == 16]
    first = dr.label(*min(((m['member'], m['N'], m['eps']) for m in r5), key=lambda x: dr.read_cost(next(m for m in r5 if (m['member'], m['N'], m['eps']) == x), qc.QREG)['steps']))

    def failing(run, t, value):
        real(run, t, value)
        if t['id'] == f'read/{first}':
            raise KeyboardInterrupt('planted, right after a read whose score fails')
    dr.complete_task = failing
    try:
        v1, out = dev_run('score_fail', plant={('read', first): dict(miss=1.0)})
    finally:
        dr.complete_task = real
    v2, _ = dev_run('score_fail', out=out)
    ran = [x[1] for x in CALLS if x[0] == 'read' and x[1] in slot_reads('R5')]
    c('a read whose score fails, interrupted before its score: the resume scores it first, and its slot stops before another '
      'of its reads starts', isinstance(v1, KeyboardInterrupt) and isinstance(v2, dict) and not ran
      and v2['slots']['R5'] == dict(verdict='NOT QUALIFIED', check='read', where=first), f'{first}; {len(ran)} R5 reads started on the resume')


def test_finalize():
    """Interrupted between the verdict's save and the transcript's: a second start writes the transcript alone, every
    start's events in it, no task run and the verdict unchanged; a start on the finished run writes nothing."""
    real = dr.Run.commit

    def commit(self, **changes):
        real(self, **changes)
        if 'verdict' in changes:
            raise KeyboardInterrupt('planted, between the verdict and the transcript')
    dr.Run.commit = commit
    try:
        v1, out = dev_run('finalize')
    finally:
        dr.Run.commit = real
    vsha = guard.sha256(os.path.join(out, 'VERDICT.json'))
    v2, _ = dev_run('finalize', out=out)
    tr = open(os.path.join(out, 'driver.out'), encoding='utf-8').read()
    c('interrupted between the verdict and the transcript: the next start runs no task, keeps the verdict, and writes the '
      "transcript from the log's events, the first start's among them", isinstance(v1, KeyboardInterrupt) and isinstance(v2, dict)
      and not CALLS and guard.sha256(os.path.join(out, 'VERDICT.json')) == vsha and 'development run started' in tr
      and 'C2b eps=1 N=16: done' in tr and 'finalizing, no task run' in tr and tr.count('verdict of a development run') == 1,
      f'{len(tr.splitlines())} lines; {len(CALLS)} calls')
    files = ('RUNLOG.json', 'VERDICT.json', 'driver.out')
    before = {f: guard.sha256(os.path.join(out, f)) for f in files}
    v3, _ = dev_run('finalize', out=out)
    c('a start on a finished run: its verdict returned as recorded, nothing run or written', isinstance(v3, dict) and v3 == v2
      and not CALLS and before == {f: guard.sha256(os.path.join(out, f)) for f in files}, f'{len(CALLS)} calls')


class FakeD:
    """The instrument's diagnostics as read_state calls them: an energy, and the charges' norms."""

    def __init__(self, norms):
        self.norms = norms

    def energy(self, c, v):
        return float(1.0 + np.vdot(c, c).real + np.vdot(v, v).real)


def fake_member(plant, calls):
    """member.py's calls in read_state, faked in their shapes: every observation the same state, so each charge holds
    still, and control 1's three values at each run planted. Each call records its stepper, its step and whether
    fixed.json was then on disk. A plant keyed (stepper, every, run), run the call's run index: 'ceiling', that run past
    C-bar, after the runs before it have left their hooks, as member.pair_runs leaves them; 'c1_bad', that run's middle
    value of control 1 at 1e-8; 'charge_nan', its first change of the phase charge not a number. And 'refuse', a
    number: the read call of that index, from 0, refused by its admission; 'fail', a number or 'verlet': the read call of
    that index after its full fit, or Verlet's read after both its fits, raising an error, as a failure after a fit
    would."""
    n = 5

    def pair_runs(S, c0, lam, dirs, h, nsteps, every, cbar, kick=None, stepper='strang', record=None):
        calls.append((stepper, h, os.path.exists(plant['fixed'])))
        runs = []
        for dc, dv in dirs:
            pair = []
            for sgn in (1.0, -1.0):
                key = (stepper, every, len(record))
                if plant.get('ceiling') == key:
                    raise dr.ta.Ceiling('planted: past C-bar')
                c1 = [(0, 1e-15), (n // 2, 2e-15), (n - 1, 3e-15)]
                if stepper == 'verlet' and sgn < 0 and plant.get('verlet_nan'):
                    c1[1] = (n // 2, float('nan'))
                if plant.get('c1_bad') == key:
                    c1[1] = (n // 2, 1e-8)
                charges = [dict(phase=0.5, su2=0.25) for _ in range(n)]
                if plant.get('charge_nan') == key:
                    charges[1] = dict(phase=float('nan'), su2=0.25)
                record.append(dict(stepper=stepper, cmax=1.0, observations=n, c1=c1, charges=charges))
                pair.append((np.tile((c0 + sgn * 1e-5 * dc)[:, None], (1, n)), np.tile((1j * c0 + sgn * 1e-5 * dv)[:, None], (1, n))))
            runs.append(pair)
        return runs, 1e-5
    made = []

    def read(trajs, h0, targets, radius, fits=None):
        """member.read in its shape, its fits kept as readcore.admit_kept keeps them: both admitted, or at the call
        plant['refuse'] counts, the full fit's kept with its failure and the Admission raised before the floor is
        refitted."""
        made.append(len(made))
        spec = dict(rank=1, eigenvalues=[[0.0, 2.0]], fractions=[1.0], admitted=[0], groups=[])
        if plant.get('refuse') == len(made) - 1:
            if fits is not None:
                fits.append(dict(fit='full', fitted=True, admission=dict(ok=False, why='match: planted'), **spec))
            raise rc.Admission('match: planted')
        if plant.get('fail') == len(made) - 1:
            if fits is not None:
                fits.append(dict(fit='full', fitted=True, admission=dict(ok=True, why=None), **spec))
            raise RuntimeError('planted: a failure after the full fit')
        if fits is not None:
            fits += [dict(fit=n, fitted=True, admission=dict(ok=True, why=None), **spec) for n in ('full', 'floor')]
        if plant.get('fail') == 'verlet' and calls[-1][0] == 'verlet':
            raise RuntimeError("planted: a failure after Verlet's fits")
        return None, [2j], None, [1e-9]
    return dict(control1=lambda S, c: plant.get('c1_point', 1e-15), omega_complement=lambda rec: None,
                excitation=lambda rec, dirs, lam, targets: (0.9, [[1.0]]), step5=lambda S, H0: (0.01, 10.0, 5.0),
                pair_runs=pair_runs, window_bound=lambda S, h, cmax: 0.1, to_frame=lambda runs, sc, c0, lam, h0, P, broken=False: ([], 0.0),
                read=read, krein_signs=lambda rec, fit, members, targets, flip=False: [[1, True]])


def read_state_run(tag, plant):
    """driver.read_state at a point at N = 16 with its ladder, on the fakes: (files, reports, fixed, point, calls, dirs),
    each file None where it was not written."""
    out = os.path.join(TMP, 'read_state')
    os.makedirs(out, exist_ok=True)
    plant = dict(plant, fixed=os.path.join(out, tag, 'fixed.json'))
    calls, saved = [], {}
    for k, f in fake_member(plant, calls).items():
        saved[k] = getattr(mb, k)
        setattr(mb, k, f)
    S = types.SimpleNamespace(D=FakeD(plant.get('norms', dict(phase=1.0, su2=2.0))))
    c0 = np.array([1.0 + 0.5j, -0.25j, 0.75])
    dirs = [(np.array([0.1 + 0.2j, 0.3j, -0.4]), np.array([0.5j, -0.6, 0.7 + 0.1j]))]
    point = dr.new_point('C3', 'R4', 16, 1.0)
    try:
        files = dr.read_state(S, c0, 8.0, None, [dict(c=2j, cls='imag', size=1, b=1e-3, idx=[0])], dirs, 0.05, out, tag, point,
                              dict(point='C3 eps=1 N=16', step1=dict(ok=True, field=None, why='', seed=None, solved=[])), None)
    finally:
        for k, f in saved.items():
            setattr(mb, k, f)
    get = lambda name: load(out, f'{tag}/{name}') if f'{tag}/{name}' in files else None  # noqa: E731
    return files, get('reports.json'), get('fixed.json'), get('point.json'), calls, dirs


def read_state_fails(tag, plant):
    """read_state_run where the read fails after a fit: (the error, the files in the point's folder, sorted)."""
    try:
        read_state_run(tag, plant)
        err = None
    except RuntimeError as e:
        err = str(e)
    return err, sorted(os.listdir(os.path.join(TMP, 'read_state', tag)))


def state_items(tag):
    """The items driver.read_items gives a read_state_run's record, C3 at eps = 1 and N = 16 in R4, control 7's ceiling
    10^-10, through a run that holds only that record."""
    out = os.path.join(TMP, 'read_state')
    run = types.SimpleNamespace(held=lambda rel: load(out, rel), F=dict(ceilings=dict(members_c7={'R4/16': 1e-10})))
    return dr.read_items(run, 'C3', 16, 1.0, tag, None)


def item(items, part, check):
    return next((i for i in items.get(part, []) if i['check'] == check), None)


def spectra_of(tag):
    """A read_state_run's record of its fits, spectra.json."""
    return load(os.path.join(TMP, 'read_state'), f'{tag}/spectra.json')


def fits_of(sp):
    """(read, f, fit, fitted) for each entry of a spectra.json, in its order."""
    return [(x['read'], x['f'], x['fit'], x['fitted']) for x in sp['fits']]


def test_read_state():
    files, rep, fixed, point, calls, dirs = read_state_run('green', {})
    want = json.loads(json.dumps(ct.jsonable([[dc, dv] for dc, dv in dirs])))
    labels = [w for w, _ in rep['control1']['values']]
    c("read_state saves every normalized direction in fixed.json, [real, imaginary] for each coefficient, before its first "
      "evolution", fixed['directions'] == want and 'directions_form' in fixed and calls and all(x[2] for x in calls),
      f"{len(fixed['directions'])} direction; fixed.json on disk at each of {len(calls)} runs' calls")
    c("control 1's values with their places, the point, the splitting's runs at each step and Verlet's, its largest over all; "
      "Verlet's charges' drift and energy errors reported with its frequencies", [x[0] for x in calls] == ['strang'] * 4 + ['verlet']
      and labels[0] == 'the point' and 'h0/32, run 1, observation 4' in labels and 'Verlet, run 1, observation 2' in labels
      and rep['control1']['worst'] == 3e-15 and rep['control1']['invalid'] == [] and rep['control7'] == dict(worst=0.0, invalid=[], complete=True)
      and rep['verlet']['control7'] == dict(worst=0.0, invalid=[], complete=True) and 'energy' in rep['verlet'] and rep['verlet']['centres'] == [[0.0, 2.0]],
      f'{len(labels)} values of control 1; Verlet reports {sorted(rep["verlet"])}')
    sp = spectra_of('green')
    want = [('ladder', f, n, True) for f in score.LADDER for n in ('full', 'floor')] + [('verlet', 1, n, True) for n in ('full', 'floor')]
    c("the record (M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED): every fit the read made, the full fit's and the "
      "floor's refit's at each step and Verlet's, each kept where it is fitted with its spectrum and its admission",
      fits_of(sp) == want and 'green/spectra.json' in files
      and all(x['admission'] == dict(ok=True, why=None) and x['eigenvalues'] == [[0.0, 2.0]] for x in sp['fits']),
      f"{len(sp['fits'])} fits kept, in order")
    per = [load(os.path.join(TMP, 'read_state'), f'green/fits_{f}.json') for f in score.LADDER]
    vf = load(os.path.join(TMP, 'read_state'), 'green/fits_verlet.json')
    bare = [{k: v for k, v in x.items() if k not in ('read', 'f')} for x in sp['fits']]
    c("each step's fits also written where they are made, fits_<f>.json at each step and Verlet's fits_verlet.json, "
      "each as spectra.json keeps them", [x['f'] for x in per] == list(score.LADDER) and vf['stepper'] == 'verlet'
      and [y for x in per for y in x['fits']] + vf['fits'] == bare
      and all(f'green/fits_{f}.json' in files for f in score.LADDER) and 'green/fits_verlet.json' in files,
      f"{len(per)} steps' files and Verlet's, {len(bare)} fits")
    _, rep, _, point, calls, _ = read_state_run('refuse', dict(refuse=1))
    sp = spectra_of('refuse')
    stop = 'the read stopped at h0/8, where its admission failed'
    c("a read refused at h0/8: the refused fit kept with its spectrum and its failure, its floor not refitted, the steps "
      "after it not fitted, each with why, and no Verlet run", fits_of(sp) == want[:3] + [('ladder', 8, 'floor', False)]
      + [('ladder', f, n, False) for f in (16, 32) for n in ('full', 'floor')]
      and sp['fits'][2]['admission'] == dict(ok=False, why='match: planted') and sp['fits'][2]['eigenvalues'] == [[0.0, 2.0]]
      and sp['fits'][3]['why'] == dr.NO_REFIT and all(x['why'] == stop for x in sp['fits'][4:])
      and point['admission'] == dict(ok=False, why='the read at h0/8: match: planted') and [x[0] for x in calls] == ['strang'] * 2,
      f"{len(sp['fits'])} entries; {point['admission']['why']}")
    have = sorted(x for x in os.listdir(os.path.join(TMP, 'read_state', 'refuse')) if x.startswith('fits_'))
    f8 = load(os.path.join(TMP, 'read_state'), 'refuse/fits_8.json')
    c("a read refused at h0/8: each step's file up to it, the refused fit in fits_8.json with its failure, and none after",
      have == ['fits_1.json', 'fits_8.json'] and [x['fit'] for x in f8['fits']] == ['full']
      and f8['fits'][0]['admission'] == dict(ok=False, why='match: planted'), f'{have}')
    err, have = read_state_fails('fail', dict(fail=1))
    f8 = load(os.path.join(TMP, 'read_state'), 'fail/fits_8.json')
    c("a read that fails after its full fit at h0/8, as a failure after a fit would: the error raised, the fits made up to "
      "it on disk, fits_8.json with the full fit alone, and no spectra.json, which comes at the end",
      err == 'planted: a failure after the full fit' and have == ['fits_1.json', 'fits_8.json', 'fixed.json']
      and [x['fit'] for x in f8['fits']] == ['full'], f'{err}; {have}')
    err, have = read_state_fails('fail_verlet', dict(fail='verlet'))
    vf = load(os.path.join(TMP, 'read_state'), 'fail_verlet/fits_verlet.json')
    c("Verlet's read failing after its fits: the error raised, every step's fits and Verlet's on disk, and no spectra.json",
      err == "planted: a failure after Verlet's fits" and len(vf['fits']) == 2
      and have == sorted(['fixed.json', 'fits_verlet.json'] + [f'fits_{f}.json' for f in score.LADDER]), f'{err}; {have}')
    _, rep, _, _, _, _ = read_state_run('nan', dict(verlet_nan=True))
    raw = [x for _, x in rep['control1']['values'] if not isinstance(x, str)]
    c("a value of control 1 that is not a number is named, never lost in the largest, which a plain maximum would give "
      "as a pass", rep['control1']['worst'] is None and rep['control1']['invalid'] == ['Verlet, run 1, observation 2']
      and ['Verlet, run 1, observation 2', 'nan'] in rep['control1']['values'] and max(raw) == 3e-15,
      f"invalid {rep['control1']['invalid']}; the largest of the rest {max(raw):.1g}")
    _, rep, _, _, _, _ = read_state_run('norm', dict(norms=dict(phase=0.0, su2=2.0)))
    c("a charge whose norm is not a finite positive number: its changes are named, control 7 not measured, Verlet's too",
      rep['control7']['worst'] is None and rep['control7']['invalid'][0] == 'h0/1, run 0, observation 1, charge phase'
      and rep['verlet']['control7']['worst'] is None, f"{len(rep['control7']['invalid'])} places, the first {rep['control7']['invalid'][0]}")
    files, rep, fixed, point, calls, _ = read_state_run('point', dict(c1_point=1e-9))
    c('control 1 failing at the point: nothing evolved, no fixed.json, the point marked not read', not calls and fixed is None
      and point.get('not_read') and rep['control1']['worst'] == 1e-9, f'{len(calls)} runs; {point.get("not_read")}')
    sp = spectra_of('point')
    c('control 1 failing at the point: its record keeps no fit, with why', sp['fits'] == []
      and sp['why'] == 'control 1 at the point failed, so nothing was evolved or fitted', sp['why'])
    _, rep, _, point, _, _ = read_state_run('cbar_c1', dict(c1_bad=('strang', 1, 0), ceiling=('strang', 1, 1)))
    it = state_items('cbar_c1')
    one = item(it, 'common', 'control 1 at the member')
    c('past C-bar: a run that finished before a later one crossed keeps its values of control 1, and a failure among them '
      'stays a common gate\'s', point['past_cbar'] and rep['past_cbar']['runs_finished'] == 1 and rep['control1']['worst'] == 1e-8
      and rep['control1']['complete'] is False and one is not None and one['passed'] is False and 'before C-bar' in one['why'],
      one['why'] if one else f"no common item; {rep['control1']}"[:120])
    _, rep, _, point, _, _ = read_state_run('cbar_c7', dict(charge_nan=('strang', 1, 0), ceiling=('strang', 8, 0)))
    it = state_items('cbar_c7')
    seven = item(it, 'R4', 'control 7 at the member')
    c('past C-bar at a later step: the earlier step\'s charge that is not a number stays named, beside the C-bar outcome, and '
      'control 7 fails', point['past_cbar'] and rep['past_cbar']['f'] == 8 and rep['control7']['invalid'] == ['h0/1, run 0, observation 1, charge phase']
      and rep['control7']['complete'] is False and seven is not None and seven['passed'] is False,
      seven['why'] if seven else f"no item; {rep['control7']}"[:120])
    _, rep, _, point, _, _ = read_state_run('cbar_green', dict(ceiling=('strang', 8, 1)))
    it = state_items('cbar_green')
    c('past C-bar with every value finished passing: controls 1 and 7 keep their values, and neither is asked, so neither '
      'passes on runs that did not all finish', point['past_cbar'] and rep['control1']['worst'] == 3e-15 and rep['control7']['worst'] == 0.0
      and item(it, 'R4', 'control 1 at the member') is None and item(it, 'R4', 'control 7 at the member') is None and not it['common'],
      f"{[i['check'] for i in it['R4']]}")
    sp = spectra_of('cbar_green')
    why = 'its runs at h0/8 passed C-bar, so the read stopped there'
    c("past C-bar at h0/8: h0's fits kept, the steps from h0/8 on not fitted, each with why, and no Verlet run",
      fits_of(sp) == want[:2] + [('ladder', f, n, False) for f in (8, 16, 32) for n in ('full', 'floor')]
      and all(x['why'] == why for x in sp['fits'][2:]), f"{len(sp['fits'])} entries; {why}")
    _, rep, _, point, _, _ = read_state_run('verlet_cbar', dict(ceiling=('verlet', 1, 1)))
    it = state_items('verlet_cbar')
    one = item(it, 'R4', 'control 1 at the member')
    c("Verlet past C-bar stops nothing: its finished run's snapshots in control 1, which passes on the splitting's runs all "
      "finished, and its cross-check reported", not point['past_cbar'] and 'past C-bar' in rep['verlet'].get('why', '')
      and rep['verlet']['control7']['complete'] is False and 'Verlet, run 0, observation 4' in [w for w, _ in rep['control1']['values']]
      and one is not None and one['passed'] is True and item(it, 'R4', "Verlet's cross-check") is not None,
      one['why'] if one else 'no item')
    sp = spectra_of('verlet_cbar')
    c("Verlet past C-bar: the ladder's fits kept, Verlet's not made, each with why", fits_of(sp) == want[:8]
      + [('verlet', 1, n, False) for n in ('full', 'floor')]
      and all(x['why'] == 'its runs were not read: planted: past C-bar' for x in sp['fits'][8:]), sp['fits'][-1]['why'])


def test_control6_record():
    """Control 6's record (M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED), qcontrols.c6 on planted snapshots:
    controls.setup_B, controls.evolve and timearm.matched replaced, so nothing is evolved, and the perturbation in E0
    turns at Theorem 3.7's two frequencies. At h0 alone, the copy's fits and the reference's, which
    controls.perturbed_run makes, are each kept, the reference's in the row apart from the reads, and each is written
    where it is made, in the context's folder; the prototype's dmd is restored after it; and the record goes through
    JSON as the driver writes it. A run past C-bar planted at h0/8, after h0's fits, fails the control through
    qcontrols.run_context and leaves h0's fits and the reference's on disk, the same fits, and none at h0/8. The kick,
    driver.task_kick, writes its read's fits where they are made and logs them before kick.json."""
    Om, ka = 1.8, 0.5
    ex = [2 * Om, float(np.sqrt(4 * Om ** 2 + 2 * ka))]
    S = types.SimpleNamespace(lam0=3.0, low=np.array([True, True, False]), N=16, X=types.SimpleNamespace(cubic=lambda c: c))
    phi = np.array([1.0, 0.0, 0.0], complex)
    R = dict(S=S, phi=phi, kappa=ka, Om=Om, cbar=9.0, h0=0.05, K6=400, wbar=1.0,
             dpert=(np.array([0.3, 0.2j, 0.0]), np.array([0.1j, 0.4, 0.0])))
    turn = np.array([np.exp(1j * ex[0] * R['h0']), np.exp(1j * ex[1] * R['h0']), 1.0])
    past, step = [], score.LADDER[1]    # the steps at which a run passes C-bar, as planted: the ladder's second, h0/8

    def evolve(kind, c, v, h, K, S_, cubic, cbar, every, obs):
        if h in past:
            raise qc.ta.Ceiling('planted: past C-bar')
        dc, dv = c - phi, v - 1j * Om * phi
        for k in range(1, K + 1):
            obs(k, phi + dc * turn ** k, 1j * Om * phi + dv * turn ** k)
    P = dict(qc.QREG, seed=SEED, NB=16, kappa=ka, rigid=('R1',))
    fl, base = dict(B={'16': {}}), os.path.join(TMP, 'control6')
    saved = (ct.setup_B, ct.evolve, qc.ta.matched, ct.dmd)
    try:
        ct.setup_B, ct.evolve = (lambda ctx, slot: R), evolve
        qc.ta.matched = lambda kind, h, lam0, kappa: (1.0, 1j * Om, 0.0)
        with contextlib.redirect_stdout(io.StringIO()):
            ctx = qc.QCtx(P, os.path.join(base, 'h0'), True)
            out = qc.c6(ctx, None, steps=(1,))
            restored = ct.dmd is saved[3]
            past.append(R['h0'] / step)
            res, first = qc.run_context('past', P, [('c6', qc.c6)], fl, base, True, stop_on_failure=True)
            past.clear()
            kick = dr.task_kick(dict(out=base, registered=False, dev=True), F, P, fl, 'kick')
    finally:
        ct.setup_B, ct.evolve, qc.ta.matched, ct.dmd = saved
    row = json.loads(json.dumps(ct.jsonable(out)))['rows'][0]
    ref, full = row.get('reference', {}), row['reads']['1']['full']
    both = {k: row['reads']['1'][k] for k in ('full', 'nine_tenths')}
    h0 = {x: load(ctx.out, x) for x in sorted(os.listdir(ctx.out)) if x.startswith(qc.C6_FILES)}
    fits1, ref1 = h0.get('06_c6_R1_fits_1.json', {}), h0.get('06_c6_R1_reference.json', {})
    c("control 6's record: at h0 the copy's fits and the reference's, controls.perturbed_run's, each kept, the "
      "reference's in the row apart from the reads, its eigenvalues those of the same fit, its read and frequencies the "
      "copy's; each written where it is made, the same as the row's; the prototype's dmd restored",
      out['passed'] is None and restored and ct.ta is qc.ta and ref.get('source') == 'controls.perturbed_run'
      and ref.get('read') is True
      and full['read'] is True and ref.get('eigenvalues') == full['eigenvalues']
      and len(full['eigenvalues']) == full['rank'] == ref.get('rank') and ref.get('frequencies') == full['frequencies']
      and sorted(row['reads']) == ['1'] and sorted(h0) == ['06_c6_R1_fits_1.json', '06_c6_R1_reference.json']
      and fits1.get('fits') == both and fits1.get('f') == 1 and ref1.get('reference') == ref,
      f"rank {ref.get('rank')}, {len(ref.get('eigenvalues', []))} eigenvalues; frequencies "
      f"{[round(x, 6) for x in ref.get('frequencies', [])]}, Theorem 3.7's {[round(x, 6) for x in ex]}; "
      f"files {sorted(h0)}")
    folder = os.path.join(base, 'past')
    names = sorted(os.listdir(folder))
    six = load(folder, '06_c6.json')['result'] if '06_c6.json' in names else {}
    kept = {x: load(folder, x) for x in names if x.startswith(qc.C6_FILES)}
    c(f"control 6's record: a run past C-bar planted at h0/{step}, after h0's fits, fails the control through "
      "qcontrols.run_context and leaves h0's fits and the reference's on disk, the same fits as at h0 alone, and "
      f"none at h0/{step}", first == 'c6' and res['c6'] == six and six.get('passed') is False
      and 'planted: past C-bar' in str(six.get('ceiling')) and 'rows' not in six
      and names == ['06_c6.json', '06_c6_R1_fits_1.json', '06_c6_R1_reference.json', 'run.log']
      and kept['06_c6_R1_fits_1.json'].get('fits') == both
      and kept['06_c6_R1_reference.json'].get('reference') == ref, f'{names}; the control: {six}')
    kfolder = os.path.join(base, 'kick')
    kj = load(kfolder, 'kick.json') if os.path.exists(os.path.join(kfolder, 'kick.json')) else {}
    kf = load(kfolder, '06_c6_R1_fits_1.json') if os.path.exists(os.path.join(kfolder, '06_c6_R1_fits_1.json')) else {}
    krow = (kj.get('rows') or [{}])[0]
    c("control 6's record: the kick, driver.task_kick at half the instrument's kick, writes its read's fits where they "
      "are made and logs them before kick.json, the same as kick.json's, with no reference",
      kick['files'] == ['kick/06_c6_R1_fits_1.json', 'kick/kick.json'] and kf.get('factor') == 0.5
      and kf.get('fits') == {k: krow.get('reads', {}).get('1', {}).get(k) for k in ('full', 'nine_tenths')}
      and 'reference' not in krow and sorted(os.listdir(kfolder)) == ['06_c6_R1_fits_1.json', 'kick.json', 'run.log'],
      f"{kick['files']}")


def test_arm_record():
    """driver.arm_judgment on a fake of member.read: the broken pair's arm keeps its own read's fits (M8.20.1's terms,
    the record), admitted or refused; the flipped form's fits nothing of its own; and an unmutated read that did not
    complete at h0 leaves either arm not red, with nothing fitted."""
    ref = dict(groups=[dict(stored=[0.0, 2.0], cls='imag', sign=1)])
    targets = [dict(c=2j, cls='imag', size=1, b=1e-3, idx=[0])]
    point = dict(h0=0.01, reads=[dict(f=1, centres=[[0.0, 2.0]])])
    kept = dict(fit=None, members=None, broken=[])
    saved, out = (mb.read, mb.krein_signs), {}
    try:
        for tag, refuse in (('green', None), ('refused', 0)):
            mb.read = fake_member(dict(refuse=refuse), [])['read']
            out[tag] = dr.arm_judgment('broken', kept, None, ref, targets, point)
        mb.krein_signs = lambda rec, fit, members, targets, flip=False: [[-1 if flip else 1, True]]
        out['krein'] = dr.arm_judgment('krein', kept, None, ref, targets, point)
    finally:
        mb.read, mb.krein_signs = saved
    none = [dr.arm_judgment(a, {}, None, ref, targets, point) for a in ('broken', 'krein')]
    g, r, k = out['green'], out['refused'], out['krein']
    c("the arms' record: the broken pair's arm keeps its own read's fits, both kept where it admits, and where it is "
      "refused, red, its full fit kept with its failure and its floor not refitted; the flipped form's fits nothing of its "
      "own; and an unmutated read that did not complete at h0 leaves each arm not red, nothing fitted",
      not g['red'] and [(x['read'], x['f'], x['fit'], x['fitted']) for x in g['fits']] == [('arm', 1, 'full', True), ('arm', 1, 'floor', True)]
      and r['red'] and r['why'] == 'its admission fails: match: planted'
      and [(x['fit'], x['fitted']) for x in r['fits']] == [('full', True), ('floor', False)]
      and r['fits'][0]['admission'] == dict(ok=False, why='match: planted') and r['fits'][1]['why'] == dr.NO_REFIT
      and k['red'] and 'fits' not in k and all(not x['red'] and 'did not complete at h0' in x['why'] and 'fits' not in x for x in none),
      f"{g['why']}; {r['why']}; {k['why']}; {none[0]['why']}")


def test_invalid():
    where = 'C2b eps=1 N=16'
    v, out = dev_run('invalid_c1', plant={('read', where): dict(c1_invalid=True)})
    it = next((i for i in items_of(out)['common'] if i['check'] == 'control 1 at the member'), {})
    c('control 1 at a member with a value that is not a finite number: its item fails with the place named, and the run stops',
      isinstance(v, dict) and v['stopped'] == 'run' and 'Verlet, run 1, observation 2' in it.get('why', '')
      and all(v['slots'][s] == dict(verdict='NOT QUALIFIED', check='control 1 at the member', where=where) for s in score.SLOTS),
      it.get('why', repr(v))[:100])
    v, out = dev_run('invalid_c7', plant={('read', where): dict(c7_invalid=True)})
    it = next((i for i in items_of(out)['R2'] if i['check'] == 'control 7 at the member' and i['where'] == where), {})
    c('control 7 likewise: its item fails in its slot with the place named, and the other slots qualify', isinstance(v, dict)
      and v['slots']['R2'] == dict(verdict='NOT QUALIFIED', check='control 7 at the member', where=where)
      and v['slots']['R4']['verdict'] == 'QUALIFIED' and 'charge 0' in it.get('why', ''), it.get('why', repr(v))[:100])


def test_dev_dispatch():
    """A development read given no stand-in is refused before member.member_state, which a sentinel stands in for; and
    a development seed is held against a freeze where one exists."""
    real_read, real_state = dr.READ, mb.member_state

    def sentinel(*a, **k):
        raise RuntimeError('REAL MEMBER STATE REACHED')
    dr.READ, mb.member_state = dr.read_member, sentinel
    out = os.path.join(TMP, 'dev_dispatch')
    os.makedirs(out)
    ctxt = dict(out=out, root=None, registered=False, dev=True, seed=SEED, F=F, block_sha=None, manifest_sha=None)
    try:
        dr.call('read', dict(ctxt=ctxt, stem='C3', N=16, eps=2.0, rel='reads/probe', gate_sha=None, arm=None))
        got = 'proceeded'
    except PermissionError as e:
        got = f'refused: {e}'
    except RuntimeError as e:
        got = str(e)
    finally:
        dr.READ, mb.member_state = real_read, real_state
    c("a development run's member read with no stand-in given: refused before member.member_state is reached",
      got.startswith('refused') and 'stand-in' in got, got[:100])
    q, _ = frozen_tree()
    probes = [refused(dr.dev_seed, FREEZE_SEED, q), refused(dr.dev_seed, SEED, q), refused(dr.dev_seed, FREEZE_SEED, HERE)]
    c("a development seed against a freeze where one exists: the registered one refused, another taken; with no freeze in "
      "the folder, none is registered yet", [p[0] for p in probes] == [True, False, False] and 'outside the registered run' in probes[0][1],
      probes[0][1][:90])


def test_caches():
    """A stale compiled cache, its source rewritten at the same size and time, as a review reproduced it: Python under
    -I -B runs the cache; once the driver is imported, every module runs from its source; and a cache beside a loaded
    source, or at its __cached__, is refused by check_loaded."""
    d = os.path.join(TMP, 'cacheprobe')
    os.makedirs(d)
    src = os.path.join(d, 'probe.py')
    with open(src, 'w', encoding='utf-8') as f:
        f.write('VALUE = 1\n')
    py_compile.compile(src, cfile=os.path.join(d, '__pycache__', f'probe.{sys.implementation.cache_tag}.pyc'), doraise=True)
    st = os.stat(src)
    with open(src, 'w', encoding='utf-8') as f:
        f.write('VALUE = 2\n')
    os.utime(src, ns=(st.st_atime_ns, st.st_mtime_ns))
    run = lambda code: subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, text=True).stdout.strip()  # noqa: E731
    plain = run(f'import sys; sys.path.insert(0, {d!r}); import probe; print(probe.VALUE)')
    driven = run(f'import sys; sys.path.insert(0, {HERE!r}); import driver; sys.path.insert(0, {d!r}); import probe; print(probe.VALUE)')
    c("a stale compiled cache: without the driver, python3 -I -B runs it; after the driver's import, the module runs from "
      "its source", plain == '1' and driven == '2', f'without the driver VALUE {plain}, with it {driven}')
    other = os.path.join(d, 'other.py')
    with open(other, 'w', encoding='utf-8') as f:
        f.write('VALUE = 3\n')
    real, got = dr.REPO, []
    dr.REPO = os.path.realpath(TMP)                      # the probes' folder taken as the repository's, for the check alone
    try:
        for name, path, cached in (('beside', src, None), ('cached', other, os.path.join(d, '__pycache__', f'probe.{sys.implementation.cache_tag}.pyc'))):
            mod = types.ModuleType(f'probe_{name}')
            mod.__file__, mod.__cached__ = path, cached
            sys.modules[mod.__name__] = mod
            try:
                got.append(refused(dr.check_loaded, HERE))
            finally:
                del sys.modules[mod.__name__]
    finally:
        dr.REPO = real
    c('the loaded modules: a compiled cache beside a loaded source, and one at its __cached__, each refused',
      all(g[0] and 'compiled cache' in g[1] for g in got), '; '.join(g[1][:60] for g in got))


def test_exhausted():
    """Memory or disk run out in a task: an interruption, recording no stop, which a resume completes; in a spawned job's
    result too. A guard's refusal stays a harness error."""
    where = 'C2b eps=1 N=16'
    got = []
    for tag, plant in (('memory', dict(memory=True)), ('disk', dict(disk=True))):
        v1, out = dev_run(f'exhausted_{tag}', plant={('read', where): plant})
        stops = log_of(out)['stops']
        v2, _ = dev_run(f'exhausted_{tag}', out=out)
        got.append(isinstance(v1, dr.Interrupted) and not stops and isinstance(v2, dict) and all(v2['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS))
    c('a task out of memory, and one out of disk: each interrupts the run with no stop recorded, and a resume completes it',
      all(got), f'{got}')

    class Done:
        def __init__(self, e):
            self.e = e

        def done(self):
            return True

        def exception(self):
            return self.e
    jobs = object.__new__(dr.Jobs)
    kinds = []
    for e in (MemoryError(), OSError(errno.ENOSPC, 'No space left on device'), PermissionError('a refusal')):
        try:
            p = dr.Jobs.poll(jobs, Done(e))
            kinds.append('error' if p['error'] is e else 'other')
        except dr.Interrupted:
            kinds.append('interrupted')
    c("a spawned job's result: out of memory or disk, an interruption; a guard's refusal, the run's harness error",
      kinds == ['interrupted', 'interrupted', 'error'], f'{kinds}')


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
    """Two spawned jobs, the budget the largest task's estimate: every task, of any kind, starts only while it and those
    running fit; and with the budget below the largest task, the run is refused before any task starts."""
    plan = dr.Run(None, os.path.join(TMP, 'jobs_plan'), False, F, dict(qc.QREG, seed=SEED), SEED)
    plan.open()
    memory = {t['id']: t['memory'] for t in dr.plan_tasks(plan)}
    real, budget = dr.MEMORY_BUDGET, max(memory.values())
    dr.MEMORY_BUDGET = budget
    try:
        v, out = dev_run('jobs', jobs=2)
    finally:
        dr.MEMORY_BUDGET = real
    running, over, overlap_any, worst = set(), 0, 0, 0.0
    for e in events(out):
        if e.endswith(': started'):
            tid = e[:-len(': started')]
            total = memory[tid] + sum(memory[r] for r in running)
            over += total > budget
            worst = max(worst, total)
            overlap_any += bool(running)
            running.add(tid)
        elif e.endswith(': done'):
            running.discard(e[:-len(': done')])
    c('the jobs: two spawned jobs run the schedule to the same verdict, each task in a fresh process',
      isinstance(v, dict) and all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS) and overlap_any > 0,
      f'{overlap_any} tasks started beside another; {v["text"] if isinstance(v, dict) else repr(v)}'[:200])
    c('the jobs: no task of any kind starts beside others beyond the memory budget', over == 0 and worst <= budget,
      f'{over} starts over it; the most at once {worst / 1e9:.2f} GB of {budget / 1e9:.2f}')
    dr.MEMORY_BUDGET = budget / 2
    try:
        v, out = dev_run('jobs_alone')
    finally:
        dr.MEMORY_BUDGET = real
    c('the jobs: a task estimated beyond the budget alone, refused before any task starts', isinstance(v, PermissionError)
      and 'beyond the memory budget alone' in str(v) and not [e for e in events(out) if e.endswith(': started')], repr(v)[:110])


def frozen_tree():
    """A frozen temporary tree in the repository's layout, as test_guard.py builds one: this folder but its asides, both
    governing texts beside the driver, the arm in M8.20's folder, and M8.16.1's files the freeze holds with its
    instrument and the members' records; the manifest pinned, FROZEN.json written with the test's own seed, and the
    freeze block built. (folder, block SHA-256)."""
    root = tempfile.mkdtemp(dir=TMP)
    q, m = os.path.join(root, QREL), os.path.join(root, MREL)
    skip = lambda d, names: [n for n in names if n in ('__pycache__', '.DS_Store')  # noqa: E731
                             or os.path.relpath(os.path.join(d, n), HERE).replace(os.sep, '/') in guard.ASIDE_DIRS + guard.ASIDE_FILES]
    shutil.copytree(HERE, q, ignore=skip)
    shutil.copytree(guard.arm(HERE), guard.arm(q), ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
    os.makedirs(os.path.join(m, 'run', 'out'))
    for rel in ['run/seeds.py', 'run/FROZEN.json'] + [f'run/out/{s}.json' for s in ld.MEMBERS]:
        shutil.copy2(os.path.join(ld.M8161, rel), os.path.join(m, rel))
    shutil.copytree(os.path.join(ld.M8161, 'instrument'), os.path.join(m, 'instrument'), ignore=shutil.ignore_patterns(*fb.INSTRUMENT_ASIDE))
    for name in guard.TERMS:
        shutil.copy2(os.path.join(HERE, 'terms', name), os.path.join(q, name))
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
    run = dr.Run(q, os.path.join(q, 'record'), True, guard.frozen(q), dict(qc.QREG, seed=FREEZE_SEED), FREEZE_SEED, block)
    run.log = dict(manifest_sha256=guard.manifest(q)[1])
    ctxt = dict(run.ctxt(), seed=SEED)
    ok3, d3 = refused(dr.call, 'read', dict(ctxt=ctxt, stem='C3', N=16, eps=2.0, rel='reads/probe_seed', gate_sha=None, arm=None))
    dr.TASKS['kick'] = dr.task_kick                       # the real task, which refuses before it computes anything
    try:
        ok4, d4 = refused(dr.call, 'kick', dict(ctxt=ctxt, P=dict(qc.QREG, seed=SEED), floors=None, rel='arms/probe_seed'))
    finally:
        dr.TASKS['kick'] = s_kick
    c('the seeds apart at every draw: a development seed refused in the registered run, by a read and by a control',
      ok3 and ok4 and 'registered run takes the registered seed alone' in d3 + d4, f'{d3}; {d4}')
    jobs = [refused(dr.require_jobs, j)[0] for j in (0, 5, 2.0, True, '4', 1, 4)]
    ok6, d6 = refused(dr.run_registered, b2, 5, q2)
    c('the jobs: one to four, an int as given; zero, five, a float, a bool and a string refused, and the registered run '
      'refused at five before anything runs', jobs == [True] * 5 + [False] * 2 and ok6 and 'single-thread jobs' in d6
      and not os.path.exists(os.path.join(q2, 'record')), f'{jobs}; {d6}')
    flags = [refused(dr.require_flags, types.SimpleNamespace(isolated=i, dont_write_bytecode=b))[0] for i, b in ((0, 1), (1, 0), (1, 1))]
    c('the interpreter: an interpreter without -I, or without -B, refused; this one, under -I -B, taken',
      flags == [True, True, False] and not refused(dr.require_flags)[0], f'{flags}')
    logged = {f: guard.sha256(os.path.join(q, 'record', f)) for f in ('RUNLOG.json', 'VERDICT.json', 'driver.out')}
    again = dr.run_registered(block, 1, q)
    c('a start on the finished registered run: its verdict returned as recorded, nothing written', again == v
      and logged == {f: guard.sha256(os.path.join(q, 'record', f)) for f in logged}, again['text'][:80])
    os.remove(os.path.join(q, 'record', 'RUNLOG.json'))
    ok7, d7 = refused(dr.run_registered, block, 1, q)
    left = os.path.join(TMP, 'first_start')
    os.makedirs(os.path.join(left, 'interrupted', 'stamp'))
    for p in ('SCHEDULE.json', 'OWED.json', os.path.join('interrupted', 'stamp', 'SCHEDULE.json')):
        open(os.path.join(left, p), 'w').close()
    first = dr.first_start_only(left)
    open(os.path.join(left, 'GATE.json'), 'w').close()
    c("a record without its log: the registered start refused; what a first start leaves before its first save, taken",
      ok7 and 'without their log' in d7 and first and not dr.first_start_only(left), d7[:100])
    with open(os.path.join(q, 'score.py'), 'a', encoding='utf-8') as f:
        f.write('\n')
    ok5, d5 = refused(dr.run_registered, block, 1, q)
    c('a resume on a changed tree is refused, by the freeze before the log is read', ok5, d5)


def test_held_freeze():
    """Every job holds the freeze to the block and manifest the run started on, and where it no longer holds the run is
    interrupted, its outputs not taken (decided on 2026-12-01): a source changed during a task, and on the restored tree a
    resume that runs the task again; a freeze rewritten whole and consistent between tasks, refused by the next job, its
    call returning the marker; and a resume given that freeze's block, refused by the log."""
    CALLS.clear()
    PLANT.clear()
    q, block = frozen_tree()
    where = 'C2b eps=1 N=16'
    tid, src = f'read/{where}', os.path.join(q, 'score.py')
    original = open(src, 'rb').read()
    PLANT[('read', where)] = dict(touch=True)
    try:
        dr.run_registered(block, 1, q)
        got = 'finished'
    except dr.Interrupted as e:
        got = f'interrupted: {e}'
    lg = log_of(os.path.join(q, 'record'))
    c("a source changed during a task: at its job's end the freeze no longer holds, so the run is interrupted, its outputs "
      'not taken and no stop recorded, the event in the log', got.startswith('interrupted') and tid not in lg['tasks'] and not lg['stops']
      and not any(o.startswith(f'reads/{dr.safe(where)}') for o in lg['outputs'])
      and any(e['event'].startswith(f'{tid}: the freeze changed, its outputs not taken') for e in lg['events']), got[:120])
    with open(src, 'wb') as f:
        f.write(original)
    PLANT.clear()
    CALLS.clear()
    v = dr.run_registered(block, 1, q)
    aside = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(q, 'record', 'interrupted')) for f in fs if dr.safe(where) in dp]
    c('the tree restored: a resume holds the whole freeze again, runs the task again, the outputs of its first attempt moved '
      'aside, and qualifies', isinstance(v, dict) and all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in score.SLOTS)
      and ('read', where) in CALLS and aside and tid in log_of(os.path.join(q, 'record'))['tasks'], f'{len(aside)} files aside; {v["text"]}'[:150])
    PLANT.clear()
    q, block = frozen_tree()
    PLANT[('read', where)] = dict(interrupt=True)
    try:
        dr.run_registered(block, 1, q)
        got = 'finished'
    except KeyboardInterrupt:
        got = 'interrupted'
    run = dr.Run(q, os.path.join(q, 'record'), True, guard.frozen(q), dict(qc.QREG, seed=FREEZE_SEED), FREEZE_SEED, block)
    run.log = log_of(os.path.join(q, 'record'))
    ctxt = run.ctxt()
    for p in ('FROZEN.json', 'FROZEN_PIN', 'FREEZE_BLOCK.md'):
        os.remove(os.path.join(q, p))
    wg.write(q, FLOORS, 'test, the freeze substituted', seed=FREEZE_SEED)
    fb.write(q)
    b2 = guard.sha256(os.path.join(q, 'FREEZE_BLOCK.md'))
    ok1, d1 = refused(dr.job_start, ctxt)
    marker = dr.call('read', dict(ctxt=ctxt, stem='C3', N=24, eps=1.0, rel='reads/probe_freeze', gate_sha=None, arm=None))
    guard.frozen(q)
    ok2, d2 = refused(dr.run_registered, b2, 1, q)
    ok3, d3 = refused(dr.run_registered, block, 1, q)
    c("a freeze rewritten whole and consistent between tasks: the next job refused, its call returning the marker; a resume "
      "given the new block's SHA-256 refused by the log; and given the old one, by the block", got == 'interrupted' and b2 != block
      and ok1 and ok2 and ok3 and 'not the published freeze block' in d1 and 'not the published freeze block' in marker.get('freeze_changed', '')
      and 'another freeze block' in d2 and 'not the published freeze block' in d3, f'{d1[:50]}; {d2[:60]}')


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
        test_stop_commit()
        test_score_resume()
        test_finalize()
        test_read_state()
        test_arm_record()
        test_control6_record()
        test_invalid()
        test_exhausted()
        test_bootstrap()
        test_gate_file()
        test_jobs()
        test_registered()
        test_held_freeze()
        test_dev_tasks()
        test_dev_dispatch()
        test_context_floors()
        test_loaded()
        test_caches()
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
