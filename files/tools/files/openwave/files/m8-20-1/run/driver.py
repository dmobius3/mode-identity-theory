#!/usr/bin/env python3
"""M8.20.1's driver: the registered run (the terms: THE FREEZE, THE GUARD AND THE RUN; THE VERDICT, STOPPING AND OUTCOMES;
MUTATION ARMS; DRIVER_PLAN.md, items 6 and 10), after M8.16.1's run/driver.py in its outputs, gate record, resume and
transcript. Development code until the freeze.

Usage: python3 -I -B -u driver.py --block SHA256 [--jobs J]
  the registered run, into record/, after the freeze. SHA256 is the published freeze block's, which the operator copies
  from the freeze block's pull request: the code cannot fetch it, so a local FREEZE_BLOCK.md establishes nothing alone.

THE FREEZE, checked before anything runs, in this order: the jobs, one to four (require_jobs); require_debug; the
interpreter's -I and -B (require_flags); guard.frozen, FROZEN.json against its pin, the tree against the pinned
manifest, the governing texts, the stored records and M8.16.1's two files; require_seeds_file; the freeze block, whose SHA-256 must
be the published block's, and whose pins and FROZEN.json in full must be the tree's; and every module file of this
repository loaded so far, held to the manifest, the instrument's table or run/seeds.py's row, a sourceless compiled
file, or a compiled cache beside a loaded source, refused.
No compiled cache beside a source is read at all: sys.pycache_prefix names an empty folder before this repository's first
import, so every module runs from its source. Every job holds the freeze to the block and the manifest the run started
on, and its loaded modules, at its start and again at its end, before its outputs are taken (held_freeze); where it no
longer holds, the job's outputs are not taken and the run is interrupted, so that a resume holds the whole freeze again.

THE SCHEDULE AND THE OBLIGATIONS, built at the start from FROZEN.json and the code the manifest pins, never from the run:
the contexts qcontrols.contexts gives over QREG with the registered seed, and the 41 reads FROZEN.json lists, each with
its member's slot. What the run owes, held by score.check_owed:
- common: each control of each common-gate context, and the three arms;
- R2, R4 and R5: each control of the slot's context; and at each of its reads step 1, the read, control 1 at the
  member's point and runs, and control 7 on its runs.
Control 1 at a member is owed in the member's slot, so that a slot stopped before a read leaves no common obligation
unmet; its failure is a common gate's (DRIVER_PLAN.md item 5), so a failed one is also a common item, which stops the
run with every slot NOT QUALIFIED.
Every reference is built by loader.reference at every read before any run. The schedule, the obligations and the
references are each written once.

THE ORDER, THE RUN's: the common gates first, their contexts, control 5's continuum runs among them as jobs of their own,
the two unmutated reads the registered arms follow, C3 at eps = 2 and the hexagon at eps = 1 at N = 16, and the arms.
The gate record, GATE.json, is written once: when every common-gate obligation is met, or at the first common failure,
which stops the run. A read in R2, R4 or R5 is refused before the gate record shows the gates passed (guard.require_slot),
the two unmutated reads aside; each job derives that flag from GATE.json itself, held to the SHA-256 the run logged.
Then each slot: its context, then its reads, cheapest first by step count times directions. A read without a ladder is
scored once its N = 16 dependency is, from that score's file, held to its logged SHA-256. The two unmutated reads are
scored with R4 once the gates pass.

THE READ at a point, THE READ's steps 1 to 8, composed from member.py:
- step 1, member.member_state; its failure is an item of its own, 'step 1', with its field, apart from the time arm's;
- the targets: each stored group with its tolerance b_g and the recomputed record's eigenspace, whole up to conjugation;
- the directions, drawn by guard.member_rng;
- control 1 at the point first: where it fails, nothing is evolved;
- h0 by the design's section 5, H(0) the largest energy of the runs' starting states, written before any evolution with
  every normalized direction, its position and velocity parts in the instrument's basis (THE READ, step 3);
- at each step of (R1)'s ladder, or at h0 alone: the coverage check against the dry run's charges run
  (dry.check_coverage, before the evolution); the pairs under the splitting, with their hooks; the window's bound; the
  read, its admission and floor; the Krein results;
- a run past C-bar stops the point and keeps its admission, which only step 1 or a read's own admission fails;
- reported, unscored: Verlet's cross-check at h0 at N = 16, its frequencies, its charges' drift and its energy errors;
  the excitation; and the members' energy errors at each run's middle and last observations;
- control 1 at the point and at each run's three snapshots, Verlet's runs among them (a reading of the terms, DRIVER_PLAN.md
  item 2), a common item; control 7 on the splitting's runs' charges, normalized as controls.run_A normalizes them, against
  the dry run's members' ceiling at the slot and cutoff, the slot's item. Each value is held finite and nonnegative before
  its largest is taken: one that is not fails its control, its place named. At a point past C-bar, both keep the values of
  every run that finished: a failure among them stands, and a control that did not fail is not asked, its runs not all
  finished.

THE ARMS (item 6), each after its unmutated read, at h0, an item that passes when its named check went red:
- the kick at half its factor: control 6 at R1, N = 16, qcontrols.c6 with factor 0.5, against b + 2|e(h0)| of Theorem
  3.7's values, b a thousandth of each, e the unmutated control 6 read's error at h0. A read that does not read every
  exact frequency does not reach that check: the arm is not red (a reading of the terms, DRIVER_PLAN.md item 6);
- the broken pair on C3 at eps = 2 and N = 16: the same h0 runs read with the -delta run left out. Red where its
  admission fails, or a group lies outside b_g + 2|e_g(h0)| of its stored value;
- the Krein form flipped on the hexagon at eps = 1 and N = 16, on the unmutated h0 fit: red where (R3) refuses it.
An arm left green, or one whose unmutated read did not complete, fails its item, a common gate, and stops the run.

THE ITEMS AND THE VERDICT. Each control, step 1, read and arm gives an item, {'check', 'where', 'passed', 'why'}, routed to
its own part; Verlet's cross-check is a report, 'scored' False. score.stops after each: a common failure stops the run, and
a slot's failure stops that slot's reads not yet started. Control 9's steps that pass on the allowance alone are kept in
its item with their slot, cutoff and step, and in the verdict's record. At the end, score.verdict on the items and what
the run owes, written once as VERDICT.json, and the transcript, driver.out. At a stop of the whole run on a harness error,
every slot is NOT QUALIFIED (the terms: at a stop of the whole run), the error its own outcome, with its task, apart from
the items' checks. A read done and never scored is listed in the verdict, with why.

THE RECORD, record/, every output written once by exclusive create and logged with its SHA-256 in RUNLOG.json, the one
file rewritten. A task's outputs, items and done-mark are committed in one save with the stops its items show, and so is
a score with its item. A registered start without a log is refused unless record/ holds only what a first start leaves
before its first save. A start with a log checks the freeze and the block again, the log's manifest and block against the
tree's and the one given, and holds the gate record and every logged output to its logged SHA-256 and loads them, never
recomputing one; the stops are read from the items as well as the log. Then, by the record's state:
- finished, its transcript written: its verdict is returned as recorded, and nothing is written;
- stopped, or its verdict written: finalized, no task run, the gate record, the verdict and the transcript written where
  missing;
- else resumed: no task starts past a recorded stop (guard.require_resume); the reads done and not scored are scored
  before any task starts; a task's partial outputs are moved to interrupted/, and it goes on from the first task not done.
The transcript is the log's events, every start's.

THE JOBS: J single-thread jobs, one to four (the terms' run format), four by default on the four performance cores, each
task in a fresh process. Control 5's continuum-started waves, six at each rigid slot and cutoff, run as jobs of their own
and are gathered before their context. That context then runs the prototype's c5 unchanged, each continuum run taken from
its job's output: the same function on the same inputs, its R held to the job's by a fingerprint. A task starts only while
it and the tasks already running fit the memory budget, each estimated, a read's from its fit's data; a task estimated
beyond the budget alone is refused before any task starts. These change the order and the wall time alone, and no
registered number. A job that dies, a task that runs out of memory or disk, or a freeze that no longer holds in a job
interrupts the run, which a resume takes up again; any other exception a task raises is the run's harness error, which
stops it.

The development entry, run_dev, takes the same path on a development seed, development floors and no freeze, with
development tasks beside it if it is given any: the plumbing pass (dev/dev_plumbing.py) reads the rigid families at the
split's points by read_state, the read steps 2 to 8 that a member's read runs after its step 1. Its seed is refused where
a freeze in this folder holds it as the registered one. It continues no member: a member's read in it takes a stand-in."""
import os
import sys

for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_k] = '1'                      # one BLAS thread in every job, set before numpy loads, as the dry run's
import atexit  # noqa: E402
import concurrent.futures as cf  # noqa: E402
from concurrent.futures.process import BrokenProcessPool  # noqa: E402  (named here: cf.process exists only once a pool has)
import datetime  # noqa: E402
import errno  # noqa: E402
import glob  # noqa: E402
import hashlib  # noqa: E402
import importlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing  # noqa: E402
import shutil  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

# No compiled cache beside a source is read: Python looks for one under this empty folder instead, in this process and in
# every job, which sets it again on its own import, before this repository's first module loads; -B writes none there.
sys.pycache_prefix = tempfile.mkdtemp(prefix='m8-20-1-no-bytecode-')
atexit.register(shutil.rmtree, sys.pycache_prefix, True)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402  (the arm, in M8.20's folder, and through its pin M8.16.1's instrument, on the path)
import loader as ld  # noqa: E402
import readcore as rc  # noqa: E402
import score  # noqa: E402
import member as mb  # noqa: E402
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402  (the prototype's, read only)
import timearm as ta  # noqa: E402
import dry  # noqa: E402
import freeze_block as fb  # noqa: E402

import numpy as np  # noqa: E402

JOBS = 4                      # single-thread jobs, on the four performance cores
MEMORY_BUDGET = 18e9          # bytes the running tasks may take together, by their estimates, of the machine's 24 GB
FIT_FACTOR = 10.0             # a read's peak over its fit's data, 8 x 4m x observations x k bytes: 9.2 measured (entry 49)
CONTEXT_MEMORY = 1e9          # what a context or a continuum run is taken to need
ARMS = {'kick': ('arm: the kick at half its factor', 'R1 N=16'),
        'broken': ('arm: the broken pair', 'C3 eps=2 N=16'),
        'krein': ('arm: the Krein form flipped', 'T3_R4 eps=1 N=16')}
ARM_OF = dict(zip(guard.BOOTSTRAP, ('broken', 'krein')))   # the two unmutated reads the arms follow, as the guard holds them
DIRECTIONS_FORM = ("each direction [position part, velocity part], each part its coefficients in the instrument's basis, each "
                   "coefficient [real part, imaginary part], normalized as THE READ's step 3 normalizes it, before its scale")
FIRST_START = ('SCHEDULE.json', 'OWED.json', 'REFERENCES.json', 'RUNLOG.json.tmp', '.DS_Store')   # a first start's, before its first save
REPO = os.path.realpath(os.path.join(HERE, '..', '..', '..', '..', '..', '..'))
QUIET = False                 # the tests set it, so that a run's events are kept and not printed
out_lines = []


def say(s=''):
    if not QUIET:
        print(s, flush=True)
    out_lines.append(s)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def label(stem, N, eps):
    return score.label(dict(member=stem, N=N, eps=eps))


def slot_of(stem):
    return ld.FROZEN['cases'][ld.CASES[stem]]['slot']


def safe(name):
    return name.replace('/', '_').replace(' ', '_').replace('=', '')


def write_once(out, rel, obj):
    """An output, written once by exclusive create: JSON for an object, the text itself for a string."""
    path = os.path.join(out, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = obj if isinstance(obj, str) else json.dumps(ct.jsonable(obj), indent=1) + '\n'
    with open(path, 'x', encoding='utf-8') as f:
        f.write(text)
    return rel


def read_held(out, rel, h):
    """An output, held to the SHA-256 the run logged before it is read."""
    path = os.path.join(out, rel)
    if h is None or not os.path.exists(path) or guard.sha256(path) != h:
        raise PermissionError(f'{rel} differs from the SHA-256 the run logged')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def first_start_only(out):
    """Whether out holds nothing but what a first start leaves before its first save, FIRST_START's names, there or
    moved to interrupted/ by a later first start."""
    for dp, _, fs in os.walk(out):
        rel = os.path.relpath(dp, out).split(os.sep)
        for f in fs:
            if f not in FIRST_START or (rel != ['.'] and rel[0] != 'interrupted'):
                return False
    return True


# ---- the freeze, and the modules a process loads ----------------------------------------------------------------------
def check_block(root, block_sha):
    """The freeze block: its SHA-256 the published block's, given by the operator; its pins and FROZEN.json in full the
    tree's."""
    path = os.path.join(root, 'FREEZE_BLOCK.md')
    if not os.path.exists(path) or guard.sha256(path) != block_sha:
        raise PermissionError("FREEZE_BLOCK.md is not the published freeze block: its SHA-256 differs from the one given")
    with open(path, encoding='utf-8') as f:
        text = f.read()
    pins = {p: open(os.path.join(root, p), encoding='utf-8').read().strip() for p in ('FROZEN_PIN', 'MANIFEST_PIN')}
    frozen_text = open(os.path.join(root, 'FROZEN.json'), encoding='utf-8').read().rstrip('\n')
    if (f"its pin, `FROZEN_PIN`, holds `{pins['FROZEN_PIN']}`" not in text or f"`MANIFEST_PIN` holds `{pins['MANIFEST_PIN']}`" not in text
            or f'```json\n{frozen_text}\n```' not in text):
        raise PermissionError("the freeze block's pins or FROZEN.json differ from the tree's")


def stale_caches(p, m):
    """The compiled caches that stand beside the source p of the loaded module m: in its folder's __pycache__, where
    Python reads one without sys.pycache_prefix, whatever -B says, and at the module's own __cached__."""
    stem = glob.escape(os.path.splitext(os.path.basename(p))[0])
    found = glob.glob(os.path.join(glob.escape(os.path.dirname(p)), '__pycache__', f'{stem}.*.pyc'))
    c = getattr(m, '__cached__', None)
    return found + ([c] if c and os.path.exists(c) else [])


def check_loaded(root):
    """Every module file of this repository the process has loaded, held to the manifest of the tree at root, the
    instrument's table or run/seeds.py's row, by its SHA-256. Refused: a sourceless compiled file, which the manifest sets
    aside and Python can still import; and a compiled cache beside a loaded source, which the source's hash would not
    see. Returns how many were held."""
    man = {name: h for h, name in (line.split('  ', 1) for line in guard.manifest(root)[0].splitlines())}
    man.update(dict(fb.instrument(root)))
    inst = os.path.realpath(os.path.join(ld.M8161, 'instrument'))
    held = 0
    for m in list(sys.modules.values()):
        f = getattr(m, '__file__', None)
        if not f:
            continue
        p = os.path.realpath(f)
        if not p.startswith(REPO + os.sep):
            continue
        if p.endswith('.pyc') and os.path.basename(os.path.dirname(p)) != '__pycache__':
            raise PermissionError(f'a sourceless compiled module is loaded: {os.path.relpath(p, REPO)}')
        cached = stale_caches(p, m)
        if cached:
            raise PermissionError(f'a compiled cache lies beside a loaded module: {os.path.relpath(os.path.realpath(cached[0]), REPO)}')
        if p.startswith(os.path.realpath(HERE) + os.sep):
            name = os.path.relpath(p, os.path.realpath(HERE)).replace(os.sep, '/')
        elif p.startswith(os.path.realpath(guard.arm(HERE)) + os.sep):
            name = f"{guard.ARM_LABEL}/{os.path.relpath(p, os.path.realpath(guard.arm(HERE))).replace(os.sep, '/')}"
        elif os.path.dirname(p) == inst:
            name = f'm8-16-1/instrument/{os.path.basename(p)}'
        elif p == os.path.realpath(os.path.join(ld.M8161, guard.SEEDS[1])):
            name = guard.SEEDS[0]
        else:
            raise PermissionError(f'a module loaded from outside the freeze: {os.path.relpath(p, REPO)}')
        if man.get(name) != guard.sha256(p):
            raise PermissionError(f'a loaded module differs from the freeze: {name}')
        held += 1
    return held


def held_freeze(ctxt):
    """The registered run's freeze, as the run started on it: guard.frozen, FROZEN.json against its pin and the tree
    against the pinned manifest; the seeds file; the published block, by the SHA-256 the run was given, which fixes
    FROZEN.json in full and both pins; the manifest, the one the run's log records; and every module the process has
    loaded. Returns FROZEN.json."""
    F = guard.frozen(ctxt['root'])
    guard.require_seeds_file(ctxt['root'])
    check_block(ctxt['root'], ctxt['block_sha'])
    if F.get('manifest_sha256') != ctxt['manifest_sha']:
        raise PermissionError("the tree's freeze differs from the one the run started on: another manifest")
    check_loaded(ctxt['root'])
    return F


def job_start(ctxt):
    """What every job checks before its task: -O refused; in the registered run, the freeze the run started on
    (held_freeze). Returns FROZEN.json in the registered run."""
    guard.require_debug()
    return held_freeze(ctxt) if ctxt['registered'] else None


def job_end(ctxt):
    """What every job checks after its task, before its outputs are taken: in the registered run, the freeze the run
    started on again, and the modules loaded since (held_freeze)."""
    if ctxt['registered']:
        held_freeze(ctxt)


def require_flags(flags=None):
    """The registered run takes python3 -I -B, as its usage gives: -I keeps the environment and the user's site off the
    import path, which check_loaded does not see outside this repository, and -B writes no compiled cache, not even into
    the empty prefix folder. The jobs inherit both. flags: sys.flags unless a test gives others."""
    flags = sys.flags if flags is None else flags
    if not (flags.isolated and flags.dont_write_bytecode):
        raise PermissionError('the registered run takes python3 -I -B, as its usage gives: -I keeps the environment off the '
                              'import path, -B writes no compiled cache')


def require_jobs(jobs):
    """The terms' run format: at most four jobs at once, each on one thread. An int from one to JOBS, as given."""
    if type(jobs) is not int or not 1 <= jobs <= JOBS:
        raise PermissionError(f'the registered run takes one to {JOBS} single-thread jobs, not {jobs!r}')


def dev_seed(seed, root=HERE):
    """A development run's seed: refused where the folder at root holds a freeze whose registered seed it is, checked
    against that freeze (guard.frozen); with no FROZEN.json there, no registered seed has been drawn."""
    F = guard.frozen(root) if os.path.exists(os.path.join(root, 'FROZEN.json')) else None
    guard.require_seed(seed, False, F)


# ---- the schedule --------------------------------------------------------------------------------------------------
def schedule(P, members):
    """The schedule from the pinned code and FROZEN.json's reads: the contexts (name, controls), and the reads, each
    (stem, N, eps, slot), in FROZEN.json's order."""
    ctxs = [(name, [c for c, _ in cs]) for name, _, cs in qc.contexts(P)]
    reads = [(r['member'], r['N'], r['eps'], r['slot']) for r in members]
    return dict(contexts=ctxs, reads=reads)


def obligations(sched):
    """What the frozen run owes, from its schedule alone (score.py's contract), each (check, where)."""
    owed = {k: [] for k in score.OWED_KEYS}
    for name, cnames in sched['contexts']:
        part = 'common' if name.startswith('gates_') else name
        owed[part] += [[f'control {ct.CID[c]}', name] for c in cnames]
    owed['common'] += [list(ARMS[a]) for a in ('kick', 'broken', 'krein')]
    for stem, N, eps, slot in sched['reads']:
        where = label(stem, N, eps)
        owed[slot] += [['step 1', where], ['read', where], ['control 1 at the member', where], ['control 7 at the member', where]]
    score.check_owed(owed)
    return owed


def gate_owed(owed):
    """The common gates' obligations, all of them met before any slot's read."""
    return list(owed['common'])


def references(sched):
    """loader.reference at every read, before any run."""
    return {label(s, N, e): ld.reference(ld.load(s, N, e)) for s, N, e, _ in sched['reads']}


def read_cost(F_member, P):
    """A read's step count times its directions, the order's proxy for its cost, and its memory estimate, from its frozen
    duration, the dry run's lower bound on its step, its ladder and its basis's size."""
    stem, N, eps = F_member['member'], F_member['N'], F_member['eps']
    p = ld.load(stem, N, eps)
    h = dry.step_bound(P, F_member['slot'], N, p.lam, p.eps_reached)
    obs = int(math.ceil(F_member['duration'] / h)) + 1
    ladder = score.LADDER if score.has_ladder(dict(member=stem, N=N, eps=eps)) else score.LADDER[:1]
    m = dry.sizes(F_member['slot'], N)[0]
    return dict(steps=obs * sum(ladder) * F_member['k'], memory=FIT_FACTOR * 8 * 4 * m * obs * F_member['k'])


# ---- the read at a member's point --------------------------------------------------------------------------------------
def record_groups(r):
    """The recomputed record's slow groups as member.slow_groups reads them, with their eigenvalues' indices."""
    out = []
    for g in r['groups']:
        c = complex(g['centre'])
        rep = (c.imag > 0) if g['cls'] == 'imag' else ((c.real > 0) if g['cls'] == 'real' else (c.real > 0 and c.imag > 0))
        if rep and abs(c) < rc.SLOW_RADIUS:
            out.append(dict(c=c, cls=g['cls'], size=len(g['idx']), idx=[int(j) for j in g['idx']]))
    return out


def targets_of(ref, r):
    """Each stored group, in the stored record's order, with its tolerance b_g and the recomputed record's eigenspace
    nearest it, matched one to one as member.hold matched them, its indices whole up to conjugation."""
    mine, out = record_groups(r), []
    free = list(range(len(mine)))
    for g in ref['groups']:
        c = complex(*g['stored'])
        j = min(free, key=lambda k: abs(mine[k]['c'] - c))
        free.remove(j)
        out.append(dict(c=c, cls=g['cls'], size=g['size'], b=rc.tolerance(complex(*g['lead'])), idx=mine[j]['idx']))
    return out


def worst_of(values):
    """The largest of values, each (place, number), and the places of those that are not a finite nonnegative number:
    (largest, []) or, where any is not, (None, those places), so that a value that cannot be measured is never lost in a
    maximum. No values, (None, [])."""
    bad = [w for w, x in values if not score.finite(x, nonneg=True)]
    return (None, bad) if bad or not values else (max(x for _, x in values), [])


def charge_changes(S, hooks, starts, tag):
    """Control 7 on runs: each charge's change from its run's start over its norm, ||c(0)|| and ||v(0)||, as
    controls.run_A normalizes it. The hooks and the runs' starting states come in the runs' order, and a run that did not
    finish left no hook. Reduced as it goes, so that no list of every observation is held: (the largest change, []), or
    (None, the places, its tag, run, observation and charge, of the changes that are not a finite nonnegative number), as
    worst_of gives them; a norm not finite and positive gives such a change. No change, (None, [])."""
    worst, bad = None, []
    for r, (hk, (c, v)) in enumerate(zip(hooks, starts)):
        Q0, scale = hk['charges'][0], float(np.linalg.norm(c) * np.linalg.norm(v))
        for i, Q in enumerate(hk['charges'][1:], 1):
            for k in Q0:
                d = float(S.D.norms[k] * scale)
                x = float(abs(Q[k] - Q0[k]) / d) if math.isfinite(d) and d > 0 else math.nan
                if score.finite(x, nonneg=True):
                    worst = x if worst is None else max(worst, x)
                else:
                    bad.append(f'{tag}, run {r}, observation {i}, charge {k}')
    return (None, bad) if bad else (worst, [])


def merged(parts):
    """Parts, each (largest, places) as worst_of and charge_changes give them, as one: (the largest, []) or (None, every
    place named)."""
    bad = [w for _, b in parts for w in b]
    worsts = [x for x, _ in parts if x is not None]
    return (None, bad) if bad or not worsts else (max(worsts), [])


def held_values(values):
    """Each (place, number) as the record holds it: the number where it is finite, else its text."""
    return [[w, x if score.finite(x) else str(x)] for w, x in values]


def runs_energy(S, runs):
    """Each run's relative energy error at its middle and last observations, reported."""
    out = []
    for pair in runs:
        for cs, vs in pair:
            n = cs.shape[1]
            E0 = S.D.energy(cs[:, 0], vs[:, 0])
            out.append([float(abs(S.D.energy(cs[:, i], vs[:, i]) - E0) / abs(E0)) for i in (n // 2, n - 1)])
    return out


def new_point(stem, slot, N, eps):
    """A point's record before its read: its ladder where (R1) places one, its admission held, no stop, no read."""
    return dict(member=stem, slot=slot, N=N, eps=eps, ladder=score.has_ladder(dict(member=stem, N=N, eps=eps)),
                admission=dict(ok=True, why=''), past_cbar=False, reads=[])


NO_REFIT = 'the full fit failed its admission, so the floor was not refitted'


def kept_fits(read, f, fits, why):
    """One read's two fits at h0/f, the full fit and the floor's refit, as the record keeps them (M8.20.1's terms,
    DEFINITION OF DONE: WHAT IS ADDED): each one made, as mb.read kept it in fits, its spectrum with its admission or
    failure; each one not made, fitted False, with why. read names the read: 'ladder', 'verlet' or 'arm'."""
    made = {x['fit']: x for x in fits}
    return [dict(read=read, f=f, **made[name]) if name in made
            else dict(read=read, f=f, fit=name, fitted=False, why=why) for name in ('full', 'floor')]


def read_member(stem, N, eps, seed, F, out, rel, arm=None, instrument=None):
    """THE READ at one member's point: step 1, member.member_state, then read_state on its state, against each stored
    group with its tolerance b_g and the recomputed record's eigenspace, along directions drawn by guard.member_rng, each
    ladder step's coverage held to the dry run's members' charges. A failed step 1 writes rel/point.json,
    rel/reports.json, rel/spectra.json with no fit, and, at an unmutated read an arm follows, rel/arm.json, and reads
    nothing. Returns the files. The stored record is held to FROZEN.json's SHA-256 before anything is solved
    (guard.require_record)."""
    member = next(m for m in F['members'] if (m['member'], m['N'], m['eps']) == (stem, N, eps))
    slot, where = member['slot'], label(stem, N, eps)
    guard.require_record(F, ld.load(stem, N, eps))
    point = new_point(stem, slot, N, eps)
    reports, files = dict(point=where), []
    st = mb.member_state(stem, N, eps, instrument)
    reports['step1'] = dict(ok=bool(st['ok']), field=st.get('field'), why=st.get('why') or '', seed=st.get('seed'), solved=st.get('solved'))
    if not st['ok']:
        point['admission'] = dict(ok=False, why=f"step 1: {st['why']}")
        files.append(write_once(out, f'{rel}/point.json', point))
        files.append(write_once(out, f'{rel}/reports.json', reports))
        files.append(write_once(out, f'{rel}/spectra.json', dict(point=where, fits=[], why='step 1 failed, so nothing was fitted')))
        if arm is not None:
            files.append(write_once(out, f'{rel}/arm.json', dict(arm=arm, red=False, why='the unmutated read did not complete: step 1')))
        return files
    S, c0, lam, rec = st['S'], st['c'], st['lam'], st['rec']
    ref = ld.reference(st['stored'])
    targets = targets_of(ref, rec['r'])
    k = max(t['size'] for t in targets)
    dirs = mb.directions(S, rec, c0, lam, [j for t in targets for j in t['idx']], k,
                         guard.member_rng(seed, 'directions', slot, N, stem, eps, 0))
    return read_state(S, c0, lam, rec, targets, dirs, member['duration'], out, rel, point, reports, ref,
                      charges=F['floors']['charges'], arm=arm)


def read_state(S, c0, lam, rec, targets, dirs, duration, out, rel, point, reports, ref, charges=None, radius=rc.SLOW_RADIUS,
               arm=None):
    """THE READ's steps 2 to 8 at the state c0 at lam, with its linear record, against targets (each with its
    eigenvalue, class, size, tolerance b_g and the record's indices), along dirs, over duration: control 1 at the point
    first, and where it fails nothing is evolved; rel/fixed.json before any evolution, h0 and every normalized direction
    among it; then rel/point.json, the record score.score_point reads, rel/reports.json, rel/spectra.json, every fit the
    read made at every step and Verlet's cross-check made, each with its admission or failure, and each step's fits not
    made with why (kept_fits), and with arm, rel/arm.json, the arm's result against ref, the broken pair's with its
    read's fits. Each step's fits are also written where they are made, rel/fits_<f>.json and Verlet's
    rel/fits_verlet.json, whatever follows them, so that no later failure loses one. With charges, the dry run's
    members' charges run, each ladder step's coverage is checked first (dry.check_coverage); the read admits inside
    radius, the slow circle unless another is given. Returns the files.
    The members' reads come here from read_member; the rigid families' development reads at the split's points pass no
    charges, their own targets and a wider circle."""
    where, slot, N, files = reports['point'], point['slot'], point['N'], []
    c1 = [('the point', mb.control1(S, c0))]
    w1, bad1 = worst_of(c1)
    if bad1 or w1 > qc.QREG['cubic_tol']:               # a common gate's failure, known before any evolution
        reports.update(control1=dict(worst=w1, invalid=bad1, values=held_values(c1), complete=False),
                       control7=dict(worst=None, invalid=[], complete=False))
        point['not_read'] = 'control 1 at the point failed, so nothing was evolved'
        files.append(write_once(out, f'{rel}/point.json', point))
        files.append(write_once(out, f'{rel}/reports.json', reports))
        files.append(write_once(out, f'{rel}/spectra.json', dict(point=where, fits=[], why=point['not_read'] + ' or fitted')))
        if arm is not None:
            files.append(write_once(out, f'{rel}/arm.json', dict(arm=arm, red=False, why='the unmutated read did not complete: control 1 at the point')))
        return files
    P = mb.omega_complement(rec)
    share, values = mb.excitation(rec, dirs, lam, targets)
    reports['excitation'] = dict(share=share, values=values)
    w = np.sqrt(lam)
    scale = mb.DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)
    starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dv) for dc, dv in dirs for s in (1.0, -1.0)]   # the runs', as pair_runs builds them
    H0 = max(float(S.D.energy(c, v)) for c, v in starts)
    h0, cbar, wbar = mb.step5(S, H0)
    n0 = int(math.ceil(duration / h0))
    ladder = score.LADDER if point['ladder'] else score.LADDER[:1]
    files.append(write_once(out, f'{rel}/fixed.json', dict(point=where, h0=h0, cbar=cbar, wbar=wbar, H0=H0, duration=duration,
                                                           steps=[n0 * f for f in ladder], every=list(ladder), k=len(dirs),
                                                           directions=[[dc, dv] for dc, dv in dirs], directions_form=DIRECTIONS_FORM)))
    point['h0'] = h0
    c7, energy, rotation, kept = [], {}, {}, {}
    spectra, stop = dict(point=where, fits=[]), None
    for f in ladder:
        h, nsteps = h0 / f, n0 * f
        if charges is not None:
            dry.check_coverage(charges, slot, N, nsteps, h)
        hooks, runs = [], None
        try:
            runs, sc = mb.pair_runs(S, c0, lam, dirs, h, nsteps, f, cbar, record=hooks)
        except ta.Ceiling as e:
            point['past_cbar'] = True
            reports['past_cbar'] = dict(f=f, why=str(e), runs_finished=len(hooks))
        c1 += [(f'h0/{f}, run {r}, observation {i}', v) for r, hk in enumerate(hooks) for i, v in hk['c1']]   # every run that finished
        c7.append(charge_changes(S, hooks, starts, f'h0/{f}'))
        if runs is None:
            stop = f'its runs at h0/{f} passed C-bar, so the read stopped there'
            break
        hw = max(mb.window_bound(S, h, hk['cmax']) for hk in hooks)
        energy[str(f)] = runs_energy(S, runs)
        trajs, rotation[str(f)] = mb.to_frame(runs, sc, c0, lam, h0, P)
        if f == 1 and arm == 'broken':
            kept['broken'] = mb.to_frame(runs, sc, c0, lam, h0, P, broken=True)[0]
        del runs
        fits = []
        try:
            fit, centres, members, fl = mb.read(trajs, h0, targets, radius, fits=fits)
        except rc.Admission as e:
            point['admission'] = dict(ok=False, why=f'the read at h0/{f}: {e}')
            spectra['fits'] += kept_fits('ladder', f, fits, NO_REFIT)
            stop = f'the read stopped at h0/{f}, where its admission failed'
            break
        finally:
            files.append(write_once(out, f'{rel}/fits_{f}.json', dict(point=where, f=f, fits=fits)))
        spectra['fits'] += kept_fits('ladder', f, fits, NO_REFIT)
        krein = mb.krein_signs(rec, fit, members, targets)
        point['reads'].append(dict(f=f, hw=hw, centres=[[c.real, c.imag] for c in centres], floors=[float(x) for x in fl],
                                   krein=[None if x is None else [int(x[0]), bool(x[1])] for x in krein]))
        if f == 1:
            kept.update(fit=fit, members=members)
    done = {x['f'] for x in spectra['fits']}
    spectra['fits'] += [x for f in ladder if f not in done for x in kept_fits('ladder', f, [], stop)]
    w7, bad7 = merged(c7)
    reports.update(energy=energy, rotation=rotation, control7=dict(worst=w7, invalid=bad7, complete=not point['past_cbar']))
    if N == 16 and point['admission']['ok'] and not point['past_cbar']:
        vh, ver, runs = [], {}, None
        try:
            runs, sc = mb.pair_runs(S, c0, lam, dirs, h0, n0, 1, cbar, stepper='verlet', record=vh)
        except ta.Ceiling as e:
            ver['why'] = str(e)
        c1 += [(f'Verlet, run {r}, observation {i}', v) for r, hk in enumerate(vh) for i, v in hk['c1']]
        w, bad = charge_changes(S, vh, starts, 'Verlet')
        ver['control7'] = dict(worst=w, invalid=bad, complete=runs is not None)
        vfits = []
        if runs is not None:
            ver['energy'] = runs_energy(S, runs)
            try:
                trajs, _ = mb.to_frame(runs, sc, c0, lam, h0, P)
                del runs
                _, centres, _, fl = mb.read(trajs, h0, targets, radius, fits=vfits)
                ver.update(centres=[[c.real, c.imag] for c in centres], floors=[float(x) for x in fl])
            except (rc.Admission, ta.Ceiling) as e:
                ver['why'] = str(e)
            finally:
                files.append(write_once(out, f'{rel}/fits_verlet.json', dict(point=where, f=1, stepper='verlet', fits=vfits)))
        reports['verlet'] = ver
        vwhy = NO_REFIT if vfits else f"its runs were not read: {ver.get('why')}"
        spectra['fits'] += kept_fits('verlet', 1, vfits, vwhy)
    w1, bad1 = worst_of(c1)
    reports['control1'] = dict(worst=w1, invalid=bad1, values=held_values(c1), complete=not point['past_cbar'])
    files.append(write_once(out, f'{rel}/point.json', point))
    files.append(write_once(out, f'{rel}/reports.json', reports))
    files.append(write_once(out, f'{rel}/spectra.json', spectra))
    if arm is not None:
        files.append(write_once(out, f'{rel}/arm.json', arm_judgment(arm, kept, rec, ref, targets, point, radius)))
    return files


def arm_judgment(arm, kept, rec, ref, targets, point, radius=rc.SLOW_RADIUS):
    """The broken pair's or the flipped form's result at h0, on the unmutated read's runs and fit: red where its named
    check fails. An unmutated read that did not complete at h0 leaves the arm undiscriminating. The broken pair's arm
    keeps its own read's fits (kept_fits); the flipped form's fits nothing of its own."""
    if 'fit' not in kept or not point['reads'] or point['reads'][0]['f'] != 1:
        return dict(arm=arm, red=False, why='the unmutated read did not complete at h0')
    e = [abs(complex(*point['reads'][0]['centres'][i]) - complex(*g['stored'])) for i, g in enumerate(ref['groups'])]
    if arm == 'krein':
        flipped = mb.krein_signs(rec, kept['fit'], kept['members'], targets, flip=True)
        bad = [i for i, (x, g) in enumerate(zip(flipped, ref['groups'])) if g['cls'] == 'imag' and not (x[1] is True and x[0] == g['sign'])]
        return dict(arm=arm, red=bool(bad), flipped=[None if x is None else [int(x[0]), bool(x[1])] for x in flipped],
                    why=f'(R3) refuses the flipped form at groups {bad}' if bad else '(R3) accepts the flipped form')
    fits = []
    try:
        _, cb, _, _ = mb.read(kept['broken'], point['h0'], targets, radius, fits=fits)
    except rc.Admission as x:
        return dict(arm=arm, red=True, why=f'its admission fails: {x}', fits=kept_fits('arm', 1, fits, NO_REFIT))
    far = [i for i, (c, g, t) in enumerate(zip(cb, ref['groups'], targets)) if abs(c - complex(*g['stored'])) > t['b'] + 2 * e[i]]
    return dict(arm=arm, red=bool(far), centres=[[c.real, c.imag] for c in cb],
                why=f'groups {far} lie outside b_g + 2|e_g(h0)|' if far else 'every group lies within b_g + 2|e_g(h0)|',
                fits=kept_fits('arm', 1, fits, NO_REFIT))


def kick_judgment(unmutated, arm):
    """The kick at half its factor, against b + 2|e(h0)| of Theorem 3.7's values, b a thousandth of each and e the
    unmutated control 6 read's error at h0: red where a frequency lies outside. An arm whose read does not read every
    exact frequency does not reach that check, the terms' only one for the kick, and is not red (a reading of the terms,
    DRIVER_PLAN.md item 6)."""
    exp = [float(x) for x in unmutated['expected']]
    if not arm['full']['read'] or len(arm['full']['frequencies']) != len(exp):
        return dict(red=False, why="the arm's read does not read every exact frequency, so its named check is not reached")
    e = [abs(float(f) - x) for f, x in zip(unmutated['full']['frequencies'], exp)]
    far = [i for i, (f, x) in enumerate(zip(arm['full']['frequencies'], exp)) if abs(float(f) - x) > qc.CONTROL6_REL * x + 2 * e[i]]
    return dict(red=bool(far), why=f'frequencies {far} lie outside b + 2|e(h0)|' if far else 'every frequency lies within b + 2|e(h0)|')


# ---- the tasks: each in a job of its own, or inline -------------------------------------------------------------------
def fingerprint(R, j):
    """A continuum run's inputs by SHA-256: its rigid member's state, frequency and schedule at step j."""
    parts = [np.ascontiguousarray(R['phi']).tobytes()] + [repr(float(R[k])).encode() for k in ('Om', 'kappa', 'h0', 'cbar', 'wbar')]
    parts += [repr(float(R['hs'][j])).encode()] + [repr(int(R[k])).encode() for k in ('every0', 'K0', 'i5')]
    return hashlib.sha256(b'|'.join(parts)).hexdigest()


def task_continuum(ctxt, F, P, slot, j, rel):
    """Control 5's continuum-started wave at one rigid slot and ladder step: controls.continuum_run on the R its
    setup_B builds, written once with R's fingerprint."""
    guard.require_seed(P['seed'], ctxt['registered'], F)
    ctx = qc.QCtx(P, os.path.join(ctxt['out'], rel), ctxt['dev'])
    R = ct.setup_B(ctx, slot)
    res = ct.continuum_run(R, 'strang', j, cubic_on=True)
    f = write_once(ctxt['out'], f'{rel}/continuum.json', dict(slot=slot, j=j, NB=P['NB'], fingerprint=fingerprint(R, j), result=res))
    return dict(files=[f])


def task_context(ctxt, F, name, P, floors, continuum):
    """One context's controls by qcontrols.run_context, ending at its first control that does not pass. At a rigid
    cutoff, the prototype's c5 takes each continuum run from its job's output, held to the SHA-256 the run logged and to
    its R's fingerprint, by putting that output in controls.continuum_run's place for the call alone."""
    guard.require_seed(P['seed'], ctxt['registered'], F)
    Pc, controls = next((Pc, cs) for n, Pc, cs in qc.contexts(P) if n == name)
    real = ct.continuum_run
    if continuum:
        runs = {}
        for rel, h in continuum.items():
            x = read_held(ctxt['out'], rel, h)
            runs[(x['slot'], x['j'])] = x

        def taken(R, kind, j, cubic_on):
            x = runs.get((R['slot'], j))
            if x is None or kind != 'strang' or cubic_on is not True or x['fingerprint'] != fingerprint(R, j):
                raise PermissionError(f"the continuum run at {R['slot']}, step {j}, is not the one its job ran")
            return x['result']
        ct.continuum_run = taken
    try:                                     # the floors whole: run_context takes a rigid cutoff's table itself
        res, first = qc.run_context(name, Pc, controls, floors, os.path.join(ctxt['out'], 'contexts'), ctxt['dev'],
                                    stop_on_failure=True)
    finally:
        ct.continuum_run = real
    folder = os.path.join(ctxt['out'], 'contexts', name)
    files = sorted(os.path.relpath(os.path.join(dp, f), ctxt['out']).replace(os.sep, '/') for dp, _, fs in os.walk(folder) for f in fs)
    return dict(files=files, first=first, results={k: dict(passed=v.get('passed'), skipped=v.get('skipped'), ceiling=v.get('ceiling'))
                                                   for k, v in res.items()})


def task_read(ctxt, F, stem, N, eps, rel, gate_sha, arm):
    """One read, after the guard: the member, amplitude and cutoff the terms' own; the gate record's flag, derived here
    from GATE.json held to its logged SHA-256; the seed apart from the other kind."""
    guard.require_member(stem, N, eps)
    flag = read_held(ctxt['out'], 'GATE.json', gate_sha)['passed'] if gate_sha else None
    guard.require_slot(flag, stem, N, eps)
    guard.require_seed(ctxt['seed'], ctxt['registered'], F)
    read = getattr(sys.modules[__name__], 'READ')
    if not ctxt['registered'] and read is read_member:
        raise PermissionError("a development run continues no member: a member's read in it takes a stand-in")
    files = read(stem, N, eps, ctxt['seed'], F or ctxt['F'], ctxt['out'], rel, arm=arm)
    return dict(files=files)


def task_kick(ctxt, F, P, floors, rel):
    """The kick at half its factor: control 6 at R1 and N = 16, at h0 alone, unjudged (qcontrols.c6). Its read's fits,
    which c6 writes in the kick's folder where they are made, are logged before kick.json."""
    guard.require_seed(P['seed'], ctxt['registered'], F)
    Pc = dict(P, NB=16)
    ctx = qc.QCtx(Pc, os.path.join(ctxt['out'], rel), ctxt['dev'])
    r = qc.c6(ctx, qc.floors_for(floors, Pc), factor=0.5, slots=('R1',), steps=(1,))
    fits = sorted(f'{rel}/{x}' for x in os.listdir(ctx.out) if x.startswith(qc.C6_FILES))
    f = write_once(ctxt['out'], f'{rel}/kick.json', r)
    return dict(files=fits + [f])


READ = read_member                      # the read a task makes; the tests put stand-ins here
TASKS = dict(continuum=task_continuum, context=task_context, read=task_read, kick=task_kick)


def call(kind, kwargs, module=None):
    """A task in its job, every task through here: the freeze held before it (job_start), its function looked up by name
    in this module or the one named and given FROZEN.json, then the freeze held again (job_end). Where job_start or
    job_end refuses, the freeze is no longer the one the run started on: the job returns {'freeze_changed': why}, its
    outputs are not taken, and the run is interrupted, not stopped (decided on 2026-12-01, DRIVER_PLAN.md item 10). A
    marker, not an exception of this module's own: one raised in a spawned job of the registered run would come back as
    __mp_main__'s, which the run could not unpickle."""
    try:
        F = job_start(kwargs['ctxt'])
    except PermissionError as e:
        return dict(freeze_changed=str(e))
    mod = sys.modules[__name__] if module is None else importlib.import_module(module)
    value = getattr(mod, 'TASKS')[kind](F=F, **kwargs)
    try:
        job_end(kwargs['ctxt'])
    except PermissionError as e:
        return dict(freeze_changed=str(e))
    return value


class Inline:
    """Each task run at once in this process, for one job and for the tests' stand-ins."""

    def submit(self, kind, kwargs):
        try:
            return dict(ready=True, value=call(kind, kwargs), error=None)
        except Exception as e:           # a task's failure is the run's to record, as a harness error
            if exhausted(e):
                raise Interrupted(f'the task ran out of memory or disk: {e!r}')
            return dict(ready=True, value=None, error=e)

    def poll(self, handle):
        return handle

    def close(self, kill=False):
        pass


class Jobs:
    """J single-thread jobs, each task in a fresh spawned process. A job that dies, its process lost, is an interruption,
    which a resume takes up again; an exception a task raises is the run's harness error."""

    def __init__(self, n, module=None):
        self.ex = cf.ProcessPoolExecutor(max_workers=n, mp_context=multiprocessing.get_context('spawn'), max_tasks_per_child=1)
        self.module = module

    def submit(self, kind, kwargs):
        return self.ex.submit(call, kind, kwargs, self.module)

    def poll(self, handle):
        if not handle.done():
            return dict(ready=False)
        e = handle.exception()
        if isinstance(e, BrokenProcessPool) or exhausted(e):
            raise Interrupted(f'a job died, or ran out of memory or disk, before its task finished: {e!r}')
        return dict(ready=True, value=None if e else handle.result(), error=e)

    def close(self, kill=False):
        if kill:
            for p in list(getattr(self.ex, '_processes', {}).values()):   # a stopped run's tasks are not waited for
                p.terminate()
        self.ex.shutdown(wait=True, cancel_futures=True)


class Interrupted(Exception):
    """The run was interrupted, not stopped: a resume takes it up again."""


def exhausted(e):
    """The machine out of memory or disk, which the job layout can cause: an interruption, not a harness error, so that
    the layout changes no registered outcome. A guard's refusal is a PermissionError with no errno, and stays a harness
    error."""
    return isinstance(e, MemoryError) or (isinstance(e, OSError) and e.errno == errno.ENOSPC)


# ---- the run ------------------------------------------------------------------------------------------------------------
class Run:
    """The run's state, its record and its log. Every output a task or the run writes is staged with its SHA-256 and
    committed to the log in one save with what it completes, so that an interruption leaves nothing half recorded: an
    output not committed is a partial one, moved aside before it is written again."""

    def __init__(self, root, out, registered, F, P, seed, block_sha=None, jobs=JOBS, module=None):
        self.root, self.out, self.registered, self.F, self.P, self.seed = root, out, registered, F, P, seed
        self.block_sha, self.jobs, self.module = block_sha, jobs, module
        self.logpath = os.path.join(out, 'RUNLOG.json')
        self.items = {k: [] for k in score.OWED_KEYS}
        self.stopped, self.stopped_slots, self.staged, self.mode = None, set(), {}, None

    def save(self):
        tmp = self.logpath + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(ct.jsonable(self.log), f, indent=1)
        os.replace(tmp, self.logpath)

    def event(self, text):
        self.log['events'].append(dict(t=now(), event=text))
        self.save()
        say(text)

    def aside(self, rel):
        """A file or folder at rel that the log does not hold, from an interrupted start, moved to interrupted/."""
        path = os.path.join(self.out, rel)
        if os.path.exists(path):
            dest = os.path.join(self.out, 'interrupted', now().replace(':', ''), rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.move(path, dest)
            self.log['events'].append(dict(t=now(), event=f'{rel}: partial, moved to {os.path.relpath(dest, self.out)}'))

    def stage(self, rel, obj):
        if rel in self.log['outputs']:
            raise PermissionError(f'{rel} is written once')
        self.aside(rel)
        write_once(self.out, rel, obj)
        self.staged[rel] = guard.sha256(os.path.join(self.out, rel))
        return rel

    def stage_files(self, files):
        for rel in files:
            self.staged[rel] = guard.sha256(os.path.join(self.out, rel))

    def commit(self, **changes):
        self.log['outputs'].update(self.staged)
        self.staged = {}
        for k, v in changes.items():
            self.log[k] = v
        self.save()

    def held(self, rel):
        return read_held(self.out, rel, self.log['outputs'].get(rel, self.staged.get(rel)))

    def ctxt(self):
        """A task's job context: in the registered run, with the block and the manifest the run started on, which every
        job holds the freeze to (held_freeze)."""
        return dict(out=self.out, root=self.root, registered=self.registered, dev=not self.registered, seed=self.seed,
                    F=None if self.registered else self.F, block_sha=self.block_sha, manifest_sha=self.log['manifest_sha256'])

    def open(self):
        """A fresh start, or a start on the run's log, which sets self.mode by the record's state (THE RECORD): 'complete',
        'finalize' or 'resume'; a fresh start's is 'run'."""
        os.makedirs(self.out, exist_ok=True)
        mhash = guard.manifest(self.root)[1] if self.registered else None
        if not os.path.exists(self.logpath):
            if self.registered and not first_start_only(self.out):
                raise PermissionError('record/ holds outputs without their log: the registered run starts once, into an empty record/')
            self.mode = 'run'
            self.log = dict(started=now(), registered=self.registered, manifest_sha256=mhash, block_sha256=self.block_sha,
                            outputs={}, tasks={}, items=[], gate=None, stops=[], events=[], scored={}, deferred={},
                            deferred_done=False)
            self.sched = schedule(self.P, self.F['members'])
            self.owed = obligations(self.sched)
            self.refs = references(self.sched)
            for rel, obj in (('SCHEDULE.json', self.sched), ('OWED.json', self.owed), ('REFERENCES.json', self.refs)):
                self.stage(rel, obj)
            self.commit()
            self.event(f"{'registered' if self.registered else 'development'} run started: {len(self.sched['contexts'])} contexts, "
                       f"{len(self.sched['reads'])} reads, {self.jobs} jobs")
            return
        with open(self.logpath, encoding='utf-8') as f:
            self.log = json.load(f)
        if self.log.get('manifest_sha256') != mhash or self.log.get('block_sha256') != self.block_sha:
            raise PermissionError("the run does not resume: its log records another tree's manifest or another freeze block")
        for rel, h in self.log['outputs'].items():
            if guard.sha256(os.path.join(self.out, rel)) != h:
                raise PermissionError(f'the run does not resume: {rel} differs from the SHA-256 it logged')
        self.sched, self.owed, self.refs = self.held('SCHEDULE.json'), self.held('OWED.json'), self.held('REFERENCES.json')
        score.check_owed(self.owed)
        for part, rel in self.log['items']:
            self.items[part] += self.held(rel)
        whole, self.stopped_slots = score.stops(self.items)
        if self.log['stops']:
            self.stopped = self.log['stops'][0]['stop']
        elif whole:                                   # a common failure committed without its stop: the stop its items show
            c = score.failed(self.items['common'])
            self.stopped = f"{c['check']} at {c['where']}: {c['why']}"
            self.log['stops'].append(dict(t=now(), stop=self.stopped, read='from the items'))
        if self.log.get('transcript'):
            self.mode = 'complete'                    # finished: nothing is written
            return
        self.mode = 'finalize' if self.stopped or self.log.get('verdict') else 'resume'
        self.event(f"{'finalizing, no task run' if self.mode == 'finalize' else 'resumed'}: {len(self.log['outputs'])} outputs "
                   f"held to their SHA-256, {len(self.log['tasks'])} tasks done, {sum(len(v) for v in self.items.values())} "
                   f"items reloaded, not recomputed")

    def stage_items(self, tag, by_part):
        """A task's items, staged once per part and routed to it; committed with the task."""
        rows = []
        for part, items in by_part.items():
            if items:
                rel = self.stage(f'items/{safe(tag)}_{part}.json', items)
                rows.append((part, rel, items))
        return rows

    def apply_items(self, rows):
        for part, rel, items in rows:
            self.log['items'].append([part, rel])
            self.items[part] += items

    def read_stops(self):
        """The stops the items now show, put into the log and the run's state but not saved: the caller's commit saves
        them with the items that show them, so that no interruption leaves a failure without its stop. Returns the events
        to record after that commit."""
        whole, slots = score.stops(self.items)
        if whole:
            if self.stopped:
                return []
            c = score.failed(self.items['common'])
            self.stopped = f"{c['check']} at {c['where']}: {c['why']}"
            self.log['stops'].append(dict(t=now(), stop=self.stopped))
            self.stopped_slots |= slots
            return [f'STOP: a common gate failed, {self.stopped}']
        new = [(s, score.failed(self.items[s])) for s in sorted(slots - self.stopped_slots)]
        self.stopped_slots |= slots
        return [f"{s} stopped: {f['check']} at {f['where']}; its reads not yet started do not run" for s, f in new]

    def gate(self):
        """The gate record, held to its logged SHA-256, or None before it is written."""
        g = self.log.get('gate')
        return None if g is None else read_held(self.out, g['file'], g['sha256'])

    def write_gate(self, stop=None):
        owed = gate_owed(self.owed)
        common = self.items['common']
        g = dict(written=now(), stop=stop, passed=stop is None and score.failed(common) is None and score.complete(common, owed),
                 items=common, owed=owed, on_allowance=allowance(common))
        rel = self.stage('GATE.json', g)
        self.commit(gate=dict(file=rel, sha256=self.staged.get(rel) or guard.sha256(os.path.join(self.out, rel))))
        self.event(f"gate record written: the common gates {'passed' if g['passed'] else 'did not pass'}")


def allowance(items):
    """Control 9's steps that passed on the allowance alone, each with its slot, cutoff and step, from its items."""
    return [x for i in items for x in i.get('on_allowance', [])]


def context_items(run, name, value):
    """A context's items, one per control it ran, passed as qcontrols judged it; control 9's allowance-only steps kept,
    read from its own output, held to the SHA-256 staged for it, with their slot, cutoff and step."""
    Pc = next(Pc for n, Pc, _ in qc.contexts(run.P) if n == name)
    items = []
    for cname, r in value['results'].items():
        it = dict(check=f'control {ct.CID[cname]}', where=name, passed=r['passed'] is True,
                  why=r['skipped'] or r['ceiling'] or ('passed' if r['passed'] is True else 'failed: see its output'))
        if cname == 'c9':
            rows = run.held(f'contexts/{name}/{ct.CID[cname]:02d}_{cname}.json')['result'].get('rows', [])
            it['on_allowance'] = [dict(slot=row['slot'], N=Pc.get('NB'), step=j, h=row['drift'][j]['h'])
                                  for row in rows if row.get('part') == 'energy drift' for j in row.get('on_allowance', [])]
        items.append(it)
    return {'common' if name.startswith('gates_') else name: items}


def control_item(rec, check, where, line, what):
    """A control's item at a member from its record in reports.json, {'worst', 'invalid', 'complete'}: failed where a
    value is not a finite nonnegative number, its place named, or the largest is past line; else passed where the record
    is complete and measured; else None, not asked. A record without 'complete' is complete."""
    worst, bad, complete = rec['worst'], rec.get('invalid') or [], rec.get('complete', True)
    failed = bool(bad) or (worst is not None and worst > line)
    if not failed and not (complete and worst is not None):
        return None
    tail = '' if complete else ', on the runs that finished before C-bar'
    why = f'not a finite nonnegative number at {bad[0]}{tail}' if bad else f'{what} {worst:.3g} against {line:.3g}{tail}'
    return dict(check=check, where=where, passed=not failed, why=why)


def read_items(run, stem, N, eps, rel, arm):
    """A read's items before its score, routed to their parts: step 1, control 1 at the member, control 7 on its runs and
    Verlet's report to its slot, a failed control 1 to the common gates as well, and an arm to the common gates.
    A control whose record names a value that is not a finite nonnegative number fails, that value's place named, and so
    does one whose largest value is past its line, whether or not the point stopped past C-bar: a failure measured on the
    runs that finished stands. A control that did not fail, at a point past C-bar, is not asked: its runs did not all
    finish, so it is not a pass."""
    where, slot = label(stem, N, eps), slot_of(stem)
    reports = run.held(f'{rel}/reports.json')
    s1 = reports['step1']
    items = {'common': [], slot: [dict(check='step 1', where=where, passed=bool(s1['ok']), why=s1['why'] or 'held to the stored record')]}
    if s1['ok']:
        it = control_item(reports['control1'], 'control 1 at the member', where, qc.QREG['cubic_tol'], 'worst normalized discrepancy')
        if it is not None:
            items[slot].append(it)
            if not it['passed']:
                items['common'].append(dict(it))     # a common gate's failure, read during the slots: it stops the run
        ceil = run.F['ceilings']['members_c7'][f'{slot}/{N}']
        it = control_item(reports['control7'], 'control 7 at the member', where, ceil, 'worst drift')
        if it is not None:
            items[slot].append(it)
        if 'verlet' in reports:
            items[slot].append(dict(check="Verlet's cross-check", where=where, passed=True, scored=False, why='reported, unscored'))
    if arm is not None:
        a = run.held(f'{rel}/arm.json')
        items['common'].append(dict(check=ARMS[arm][0], where=ARMS[arm][1], passed=bool(a['red']), why=a['why']))
    return items


def score_read(run, stem, N, eps, rel):
    """The read's score, against its reference and, without a ladder, its N = 16 dependency's recorded score, held to its
    logged SHA-256; staged once. None while the dependency is not yet scored."""
    where = label(stem, N, eps)
    point, ref, dep = run.held(f'{rel}/point.json'), run.refs[where], None
    if not point['ladder']:
        key = label(stem, 16, eps)
        if key not in run.log['scored']:
            return None
        dep = run.held(run.log['scored'][key])
    fixed = f'{rel}/fixed.json'
    h0 = run.held(fixed)['h0'] if fixed in run.log['outputs'] else None
    res = score.score_point(point, ref, dep, h0=h0)
    srel = run.stage(f'scores/{safe(where)}.json', res)
    why = '; '.join(f"{o['kind']}: {o['why']}" for o in res['outcomes']) or 'every group passes'
    return srel, {slot_of(stem): [dict(check='read', where=where, passed=bool(res['passed']), why=why)]}


def plan_tasks(run):
    """Every task of the run, from its schedule: id, kind, part, phase, dependencies, memory, cost and arguments."""
    P, ctxt, F = run.P, run.ctxt(), run.F
    tasks = []
    for name, _ in run.sched['contexts']:
        Pc = next(Pc for n, Pc, _ in qc.contexts(P) if n == name)
        gate, deps = name.startswith('gates_'), []
        if gate and Pc.get('NB') is not None:
            for slot in Pc['rigid']:
                for j in range(Pc['ladder']):
                    tid, rel = f'continuum/{Pc["NB"]}/{slot}/{j}', f'continuum/{Pc["NB"]}/{slot}_{j}'
                    tasks.append(dict(id=tid, kind='continuum', part='common', phase='gate', deps=[], memory=CONTEXT_MEMORY,
                                      cost=2 ** j, outputs=[rel], kwargs=dict(ctxt=ctxt, P=Pc, slot=slot, j=j, rel=rel)))
                    deps.append(tid)
        tasks.append(dict(id=f'context/{name}', kind='context', part='common' if gate else name, phase='gate' if gate else 'slot',
                          deps=deps, memory=CONTEXT_MEMORY, cost=0, outputs=[f'contexts/{name}'],
                          kwargs=dict(ctxt=ctxt, name=name, P=P, floors=F['floors'])))
    tasks.append(dict(id='arm/kick', kind='kick', part='common', phase='gate', deps=['context/gates_rigid_16'], memory=CONTEXT_MEMORY,
                      cost=0, outputs=['arms/kick'], kwargs=dict(ctxt=ctxt, P=P, floors=F['floors'], rel='arms/kick')))
    for m in F['members']:
        stem, N, eps, slot = m['member'], m['N'], m['eps'], m['slot']
        key = (stem, N, eps)
        boot = key in [tuple(b) for b in guard.BOOTSTRAP]
        c = read_cost(m, P)
        rel = f'reads/{safe(label(stem, N, eps))}'
        tasks.append(dict(id=f'read/{label(stem, N, eps)}', kind='read', part=slot, phase='gate' if boot else 'slot',
                          deps=[] if boot else [f'context/{slot}'], memory=c['memory'], cost=c['steps'], read=key, outputs=[rel],
                          kwargs=dict(ctxt=ctxt, stem=stem, N=N, eps=eps, rel=rel, arm=ARM_OF.get(key))))
    return tasks


def kick_item(run):
    """The kick arm's item, from its read and the unmutated control 6 read at R1 and N = 16, both in."""
    c6 = 'contexts/gates_rigid_16/06_c6.json'
    if c6 not in run.log['outputs']:
        return dict(check=ARMS['kick'][0], where=ARMS['kick'][1], passed=False, why='the unmutated control 6 read did not run')
    row = next(r for r in run.held(c6)['result']['rows'] if r['slot'] == 'R1')
    j = kick_judgment(row['reads']['1'], run.held('arms/kick/kick.json')['rows'][0]['reads']['1'])
    return dict(check=ARMS['kick'][0], where=ARMS['kick'][1], passed=bool(j['red']), why=j['why'])


def complete_task(run, t, value):
    """A finished task's outputs, items and done-mark, committed in one save with the stops its items show; then its
    events."""
    run.stage_files(value['files'])
    rows, extra = [], {}
    if t['kind'] == 'context':
        rows = run.stage_items(t['id'], context_items(run, t['kwargs']['name'], value))
    elif t['kind'] == 'kick':
        rows = run.stage_items(t['id'], {'common': [kick_item(run)]})
    elif t['kind'] == 'read':
        items = read_items(run, *t['read'], t['kwargs']['rel'], t['kwargs']['arm'])
        common = {'common': items.pop('common')}
        if t['phase'] == 'gate':
            rows = run.stage_items(t['id'], common)
            extra['deferred'] = dict(run.log['deferred'], **{t['id']: items})
        else:
            rows = run.stage_items(t['id'], dict(common, **items))
    run.apply_items(rows)
    stops = run.read_stops()
    run.commit(tasks=dict(run.log['tasks'], **{t['id']: dict(t=now(), files=value['files'])}), **extra)
    for e in [f"{t['id']}: done"] + stops:
        run.event(e)


def score_task(run, t):
    """A read's score and its item, committed in one save with the stops they show, where the gate allows it and its
    dependency is scored; else False."""
    if t['phase'] == 'gate' and (run.gate() is None or run.gate()['passed'] is not True):
        return False
    got = score_read(run, *t['read'], t['kwargs']['rel'])
    if got is None:
        return False
    srel, items = got
    run.apply_items(run.stage_items(f'score/{t["id"]}', items))
    stops = run.read_stops()
    run.commit(scored=dict(run.log['scored'], **{label(*t['read']): srel}))
    for e in stops:
        run.event(e)
    return True


def score_ready(run, unscored):
    """Every read done and not scored whose score can be made now, until none can: one score can free another, a read
    without a ladder waiting on its N = 16 dependency's."""
    progress = True
    while progress and not run.stopped:
        progress = False
        for t in list(unscored):
            if run.stopped:
                break
            if score_task(run, t):
                unscored.remove(t)
                progress = True


def gate_step(run, tasks, done):
    """The gate record, once every gate task is done; then the two unmutated reads' slot items, held back till it passed,
    committed with their done-mark and the stops they show, so that a resume neither drops nor repeats them."""
    if run.stopped:
        return
    if not run.log.get('gate') and all(t['id'] in done for t in tasks if t['phase'] == 'gate'):
        run.write_gate()
    g = run.gate()
    if g is not None and g['passed'] is True and not run.log['deferred_done']:
        rows = []
        for tid, items in sorted(run.log['deferred'].items()):
            rows += run.stage_items(f'{tid}/slot', items)
        run.apply_items(rows)
        stops = run.read_stops()
        run.commit(deferred_done=True)
        for e in stops:
            run.event(e)


def execute(run, tasks, executor):
    """The scheduler. No task starts past a recorded stop (guard.require_resume), and none estimated beyond the memory
    budget alone. Each round writes what the gate record allows and scores every read done whose score can be made, a
    resume's among them, before it starts a task; then it starts each task as its dependencies, the gate record, its
    slot's stops and the memory budget allow, in THE RUN's order; then commits each result as it comes. A common stop ends
    the run, a slot's stop its reads not yet started. A task's own exception is a harness error, which stops the run; a
    job that dies, or a task that runs out of memory or disk, interrupts it."""
    guard.require_resume(run.log['stops'])
    big = [t['id'] for t in tasks if t['memory'] > MEMORY_BUDGET]
    if big:
        raise PermissionError(f'{big[0]} is estimated beyond the memory budget alone, so it could never start')
    done = set(run.log['tasks'])
    pending = {t['id']: t for t in tasks if t['id'] not in done}
    unscored = [t for t in tasks if t['kind'] == 'read' and t['id'] in done and label(*t['read']) not in run.log['scored']]
    running = {}

    def ready(t):
        if any(d not in done for d in t['deps']):
            return False
        if t['phase'] == 'slot':
            g = run.gate()
            return g is not None and g['passed'] is True and t['part'] not in run.stopped_slots
        return True

    def order(t):
        return ({'gate': 0, 'slot': 1, 'dev': 2}[t['phase']], {'continuum': 0, 'context': 1, 'kick': 2}.get(t['kind'], 3),
                -t['cost'] if t['kind'] == 'continuum' else t['cost'], t['id'])

    try:
        while not run.stopped:
            gate_step(run, tasks, done)
            score_ready(run, unscored)                 # before any task starts: a resume's reads done and not scored first
            if run.stopped:
                break
            for tid in sorted(tid for tid, t in pending.items() if t['phase'] == 'slot' and t['part'] in run.stopped_slots):
                del pending[tid]
                run.event(f'{tid}: not run, its slot stopped')
            for t in sorted((t for t in pending.values() if ready(t)), key=order):
                if len(running) >= run.jobs:
                    break
                if running and t['memory'] + sum(r['memory'] for r in running.values()) > MEMORY_BUDGET:
                    continue
                kw = dict(t['kwargs'])
                if t['kind'] == 'read':
                    kw['gate_sha'] = run.log['gate']['sha256'] if run.log.get('gate') else None
                if t['kind'] == 'context':
                    kw['continuum'] = {f"{x['outputs'][0]}/continuum.json": run.log['outputs'][f"{x['outputs'][0]}/continuum.json"]
                                       for x in tasks if x['id'] in t['deps']} or None
                for rel in t['outputs']:
                    run.aside(rel)
                running[t['id']] = dict(t, handle=executor.submit(t['kind'], kw))
                del pending[t['id']]
                run.event(f"{t['id']}: started")
            if not running:
                break
            finished = []
            while not finished:
                finished = [(tid, p) for tid, p in ((tid, executor.poll(r['handle'])) for tid, r in running.items()) if p['ready']]
                if not finished:
                    time.sleep(1)
            for tid, p in finished:
                t = running.pop(tid)
                if p['error'] is not None:
                    run.stopped = f'{tid}: a harness error, {type(p["error"]).__name__}: {ct.scrub(str(p["error"]))[:400]}'
                    run.log['stops'].append(dict(t=now(), stop=run.stopped, harness=tid))
                    run.event(f'STOP: {run.stopped}')
                    break
                if 'freeze_changed' in p['value']:
                    run.event(f"{tid}: the freeze changed, its outputs not taken: {ct.scrub(p['value']['freeze_changed'])[:400]}")
                    raise Interrupted(f'the freeze changed at {tid}: restore the tree the run started on, then start it again')
                complete_task(run, t, p['value'])
                done.add(tid)
                if t['kind'] == 'read':
                    unscored.append(t)
                if run.stopped:
                    break
    finally:
        executor.close(kill=bool(running))


def unscored_reads(run):
    """Each read done and never scored, with why: the run stopped, the common gates did not pass, its slot stopped, or
    its N = 16 dependency was not scored."""
    slots = {label(s, N, e): sl for s, N, e, sl in run.sched['reads']}
    g, out = run.gate(), []
    for tid in sorted(run.log['tasks']):
        where = tid.split('/', 1)[-1]
        if not tid.startswith('read/') or where not in slots or where in run.log['scored']:
            continue
        why = ('the run stopped' if run.stopped else 'the common gates did not pass' if g is None or g['passed'] is not True
               else 'its slot stopped' if slots[where] in run.stopped_slots else 'its N = 16 dependency was not scored')
        out.append(dict(where=where, why=why))
    return out


def conclude(run):
    """What a run leaves when it ends, each part written once and only where missing: the gate record at a stop; the
    verdict, its line among the log's events in the same save; and the transcript, the log's events, every start's. A
    development run's verdict is marked so, in both: its inputs are development ones, and its reads may be stand-ins. At a
    stop of the whole run on a harness error, every slot is NOT QUALIFIED (the terms: at a stop of the whole run), the
    error its own outcome with its task, apart from the items' checks. Returns the verdict as VERDICT.json holds it."""
    if run.stopped and not run.log.get('gate'):
        run.write_gate(stop=run.stopped)
    if not run.log.get('verdict'):
        v = score.verdict(run.items, run.owed)
        harness = next((s['harness'] for s in run.log['stops'] if s.get('harness')), None)
        if harness is not None:
            v['slots'] = {s: dict(verdict='NOT QUALIFIED', check='a harness error', where=harness) for s in score.SLOTS}
            v['stopped'] = 'harness'
            v['text'] = f'The run stopped on a harness error at {harness}. ' + score.text(v)
        v.update(registered=run.registered, stopped_by=run.stopped, slots_stopped=sorted(run.stopped_slots),
                 on_allowance=allowance(run.items['common']), unscored=unscored_reads(run),
                 reports=[i for part in run.items.values() for i in part if i.get('scored') is False])
        run.stage('VERDICT.json', v)
        line = f"verdict: {v['text']}" if run.registered else f"verdict of a development run, on development inputs: {v['text']}"
        run.log['events'].append(dict(t=now(), event=line))
        run.commit(verdict='VERDICT.json')
        say(line)
    if not run.log.get('transcript'):
        run.stage('driver.out', ''.join(f"{e['event']}\n" for e in run.log['events']))
        run.commit(transcript='driver.out')
    return run.held('VERDICT.json')


def drive(run, tasks, executor):
    """The run from its record's state (THE RECORD): finished, its verdict as recorded and nothing written; stopped, or
    its verdict written, finalized with no task run; else its tasks, tasks(), run on executor(), then concluded."""
    run.open()
    if run.mode == 'complete':
        say('the run is complete: its verdict is VERDICT.json, held to its logged SHA-256; nothing is run or written')
        return run.held('VERDICT.json')
    if run.mode != 'finalize':
        execute(run, tasks(), executor())
    return conclude(run)


def run_registered(block_sha, jobs=JOBS, root=HERE):
    """The registered run, into root/record/, after the freeze's checks, the jobs' count first."""
    require_jobs(jobs)
    guard.require_debug()
    require_flags()
    F = guard.frozen(root)
    guard.require_seeds_file(root)
    check_block(root, block_sha)
    check_loaded(root)
    guard.require_seed(F['seed'], True, F)
    run = Run(root, os.path.join(root, 'record'), True, F, dict(qc.QREG, seed=F['seed']), F['seed'], block_sha, jobs)
    return drive(run, lambda: plan_tasks(run), lambda: Inline() if jobs == 1 else Jobs(jobs))


def run_dev(out, seed, P, F, jobs=1, module=None, extra=None, root=HERE):
    """A development run on a development seed and floors and no freeze, into out: the plumbing pass, and the tests'.
    extra, a function of the run's job context, gives development tasks of a phase of their own, 'dev': each starts once
    its dependencies are done and a job is free, after the run's own ready tasks; the gate record does not wait for them,
    and they give no item, so the verdict does not read them. Their outputs are logged as every task's are. The seed is
    refused where the folder at root holds a freeze whose registered seed it is (dev_seed)."""
    guard.require_debug()
    dev_seed(seed, root)
    run = Run(None, out, False, F, dict(P, seed=seed), seed, None, jobs, module)

    def tasks():
        own = plan_tasks(run)
        more = extra(run.ctxt()) if extra else []
        if any(t['phase'] != 'dev' for t in more) or {t['id'] for t in more} & {t['id'] for t in own}:
            raise ValueError("a development task is of the 'dev' phase, with an id of its own")
        return own + more
    return drive(run, tasks, lambda: Inline() if jobs == 1 else Jobs(jobs, module))


def main():
    args = sys.argv[1:]
    if '--block' not in args:
        raise SystemExit(__doc__)
    jobs = int(args[args.index('--jobs') + 1]) if '--jobs' in args else JOBS
    try:
        v = run_registered(args[args.index('--block') + 1], jobs)
    except Interrupted as e:
        raise SystemExit(f'interrupted: {e}; the run resumes when started again')
    print(v['text'])


if __name__ == '__main__':
    main()
