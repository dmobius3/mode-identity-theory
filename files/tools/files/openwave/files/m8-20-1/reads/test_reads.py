#!/usr/bin/env python3
"""The tests of reads.py, on synthetic stand-ins only: constructed records; fits with their eigenvalues chosen
(Fixture), which the lines' own admissions and floors read, for the branches those take; and the toy point
(reads.toy_point) with directions drawn from the tests' own seed, whose reads a machine's arithmetic decides, so that no
test assumes what its admissions give. Nothing here continues a member or evolves anything at C3:
member.member_state is replaced by a refusal before any test runs, the run path's step 1 is reached only through a
stand-in, and the test that reaches main's run path replaces the stored values' read by a tripwire and the DEVLOG by a
temporary file. The stored values are read, as the script reads them. Where a test plants a failure, it replaces one
routine (numpy's, M8.20's or the script's own) for that test alone and restores it.

Usage: python3 -I -B test_reads.py [the reads.py under test] [--stop]. The default is the file beside this one; a
mutated copy beside it may be given instead, to see that the tests catch the mutation. With --stop the tests stop at the
first that fails, as the check's planted defects run them; without it, once a test has failed, the two that start the
script in a process of its own (SPAWNS), where member.member_state is not replaced, are skipped. Exit 0 when every test
passes."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS',
           'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import ast  # noqa: E402
import contextlib  # noqa: E402
import importlib.util  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import traceback  # noqa: E402
from types import SimpleNamespace  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if a != '--stop']
TARGET = os.path.abspath(ARGS[0]) if ARGS else os.path.join(HERE, 'reads.py')
STOP = '--stop' in sys.argv[1:]
_spec = importlib.util.spec_from_file_location('reads_under_test', TARGET)
r = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r)


class Continued(Exception):
    """A member was about to be continued: no test may reach member.member_state."""


def _refuse(*args, **kwargs):
    raise Continued('member.member_state reached in a test')


r.mb.member_state = _refuse
SEED = 7306071                 # the tests' development seed, used by no other run or test
SV = r.stored_values()
SMALL = dict(SV, n0=40)        # the stored values with 40 observation intervals in place of 2,690, for speed
F = r.guard.frozen()
PT = r.toy_point(SV, F)
B = SV['b']
FL = 1e-4 * B / B              # the constructed records' floor, 1e-4 b_g, as floor_of reads it back
IDX = [j for t in PT.targets for j in t['idx']]
TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


@contextlib.contextmanager
def planted(obj, name, value):
    """obj.name replaced by value for the block alone."""
    keep = getattr(obj, name)
    setattr(obj, name, value)
    try:
        yield keep
    finally:
        setattr(obj, name, keep)


def raises(exc, fn, *a, **k):
    """Whether fn(*a, **k) raises exc."""
    try:
        fn(*a, **k)
    except exc:
        return True
    return False


def linalg(*a, **k):
    raise np.linalg.LinAlgError('planted')


def load(*parts):
    with open(os.path.join(*parts), encoding='utf-8') as f:
        return json.load(f)


def with_(d, k, v):
    """d with d[k] replaced by v, d unchanged."""
    x = dict(d)
    x[k] = v
    return x


def reference(out, sv=SMALL):
    """The rehearsal's reference job, in this process, into out, with main's two folders."""
    for d in ('tasks', 'arrays'):
        os.makedirs(os.path.join(out, d))
    refd = r.reference_job(dict(mode='rehearse', sv=sv, outdir=out))
    assert refd['ok'], refd
    return refd


def spec_of(refd, out, V, f, sv=SMALL, **kw):
    """A task's spec as main builds it, any field replaced by kw."""
    spec = dict(variant=V, f=f, mode='rehearse', sv=sv, outdir=out, state=refd['state'], P=refd['P'],
                directions=refd['variants'][V]['file'], directions_sha=refd['variants'][V]['sha'])
    spec.update(kw)
    return spec


def run_task(refd, out, V, f, **kw):
    """A task in this process, its record read back held to its SHA-256."""
    d = r.task(spec_of(refd, out, V, f, **kw))
    return r.read_held(os.path.join(out, d['file']), d['sha'])


_TOY = {}


def toy(draw):
    """The toy's runs at h0 over M8.20's 2,690 steps on three directions drawn from the tests' seed, the read made on
    them, its fit and the broken pair's runs."""
    if draw not in _TOY:
        rng = r.guard.member_rng(SEED, 'directions', 'R4', 16, 'C3', 2.0, draw)
        dirs = r.mb.directions(PT.S, PT.rec, PT.c0, PT.lam, IDX, 3, rng)
        runs, scale = r.mb.pair_runs(PT.S, PT.c0, PT.lam, dirs, SV['h0'], SV['n0'], 1, SV['cbar'])
        trajs, rot = r.mb.to_frame(runs, scale, PT.c0, PT.lam, SV['h0'], PT.P)
        broken = r.mb.to_frame(runs, scale, PT.c0, PT.lam, SV['h0'], PT.P, broken=True)[0]
        rd, fit = r.read_one(trajs, SV['h0'], PT.targets, PT.rec)
        _TOY[draw] = SimpleNamespace(dirs=dirs, runs=runs, scale=scale, trajs=trajs, rot=rot, broken=broken, read=rd,
                                     fit=fit)
    return _TOY[draw]


class Fixture:
    """A fit with its eigenvalues chosen, which the lines' own admissions and floors read whatever a machine's
    arithmetic gives the toy: readcore.Fit's attributes as the script and readcore read them, with readcore.Fit's own
    rule for the admitted eigenvalues, every mode carrying its whole trajectory."""
    admitted = r.rc.Fit.admitted

    def __init__(self, lams):
        self.lam = np.asarray(lams, complex)
        self.rank = len(self.lam)
        self.singular = np.linspace(1.0, 0.5, self.rank)
        self.mu = np.exp(self.lam * SV['h0'])
        self.fraction = np.ones(self.rank)


def triple(im, shift=0.0):
    """A Fixture's six, a real triple as readcore.pairs reads one: the stored +/-gamma moved shift b_g along the real
    axis, on each side a pair im b_g off it and one on it, mirrored across the imaginary axis. M8.20's line admits it
    where im is at most a tenth, the candidate's where it is at most one, and both refuse it beyond; its centre is the
    stored one moved (shift + 2i im/3) b_g."""
    g, d = SV['gamma'] + shift * B, im * B
    return Fixture([g + 1j * d, g - 1j * d, g, -g + 1j * d, -g - 1j * d, -g])


def obs(v, n=41):
    """Three trajectories of n observations, every entry v: the fixtures' observations, told apart by v."""
    return [np.full((4, n), float(v)) for _ in range(3)]


def table_of(o, full, cut):
    """A fitting table for the observations o: the fit full and the fit on their nine tenths cut, each a Fixture, an
    exception, or a list of them answered one call at a time."""
    return {r.arrays_sha(o): full if isinstance(full, list) else [full],
            r.arrays_sha(r.cut_of(o)): cut if isinstance(cut, list) else [cut]}


def fitting(table, calls):
    """readcore.Fit replaced for the fixtures: observations, by their SHA-256 (reads.arrays_sha), get table's answers
    one call at a time, the last repeated, an exception among them raised; each call's SHA-256 is appended to calls, and
    observations the table does not hold are a KeyError."""
    left = {k: list(v) for k, v in table.items()}

    def fit(trajs, dt, *a, **k):
        key = r.arrays_sha(trajs)
        calls.append(key)
        q = left[key]
        x = q.pop(0) if len(q) > 1 else q[0]
        if isinstance(x, Exception):
            raise x
        return x
    return fit


def same(a, b):
    """Records equal as their JSON gives them."""
    return r.jsonable(a) == r.jsonable(b)


def class_source(path, name):
    """The source of the class name in the file at path, as written."""
    with open(path, encoding='utf-8') as f:
        text = f.read()
    [node] = [n for n in ast.parse(text, path).body if isinstance(n, ast.ClassDef) and n.name == name]
    return ast.get_source_segment(text, node)


def fixture_read(o, full, cut, rec=None):
    """read_one on the observations o with readcore.Fit answering from the table (full, cut) and the candidate's Fit
    answering nothing: (record, fit, the SHA-256 of each fit asked)."""
    calls = []
    with planted(r.rc, 'Fit', fitting(table_of(o, full, cut), calls)), planted(r.ra, 'Fit', fitting({}, calls)):
        rd, fit = r.read_one(o, SV['h0'], PT.targets, rec)
    return rd, fit, calls


BOOM = np.linalg.LinAlgError('planted')


@contextlib.contextmanager
def inline_main(plants=(), n0=SMALL['n0']):
    """main(['--rehearse']) in this process, its jobs inline (reads.Inline), the stored values' n0 cut to n0, and each
    (object, name, value) of plants in place for the run alone: (exit code, console, the run's folder)."""
    real_sv, pool, tdir = r.stored_values, r.POOL, tempfile.tempdir
    keep = [(o, n, getattr(o, n)) for o, n, _ in plants]
    with tempfile.TemporaryDirectory() as tmp:
        tempfile.tempdir = tmp
        r.POOL, r.stored_values = r.Inline, (lambda: dict(real_sv(), n0=n0))
        for o, n, v in plants:
            setattr(o, n, v)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                code = r.main(['--rehearse'])
        finally:
            for o, n, v in keep:
                setattr(o, n, v)
            r.POOL, r.stored_values, tempfile.tempdir = pool, real_sv, tdir
        folders = [d for d in os.listdir(tmp) if d.startswith('m8201-reads-rehearsal-')]
        assert len(folders) == 1, folders
        yield code, buf.getvalue(), os.path.join(tmp, folders[0])


def hashes_logged(folder):
    """The SHA-256 the run's console logs for each output, from its lines '<file> <SHA-256>'."""
    with open(os.path.join(folder, 'run.out'), encoding='utf-8') as f:
        lines = f.read().splitlines()
    return dict(m.groups() for m in (re.fullmatch(r'(\S+) ([0-9a-f]{64})', x) for x in lines) if m)


def rec_of(split, floor=1e-4, spread=None, line='admitted', disposition='read'):
    """A task's record as readings and ladder_point read it, in b_g: the triple's measures (not measured where split is
    None) and both lines alike, line 'admitted' with the floor (unavailable where floor is None), 'refused' at the
    admission, or 'incomplete' where the floor's refit failed; or a step not read, with its disposition."""
    if disposition != 'read':
        return dict(disposition=disposition, why=f'{disposition}, planted')
    m = (dict(measured=True, split=split, spread=split if spread is None else spread, mirror=0.0) if split is not None
         else dict(measured=False, why='5 admitted slow eigenvalues'))
    L = {'admitted': dict(complete=True, admitted=True, centres=[[SV['gamma'], 0.0]],
                          floors=[(math.nan if floor is None else floor) * B], krein=[None]),
         'refused': dict(complete=True, admitted=False, stage='admission', why='planted refusal'),
         'incomplete': dict(complete=False, admitted=False, stage='floor', why="the floor's refit: planted")}[line]
    return dict(disposition='read', window=dict(max=0.01), read=dict(fit={}, measures=m,
                                                                     lines={'m8.20': dict(L), 'candidate': dict(L)}))


def world(over=(), arms=None, omega=None, check=None):
    """readings on a constructed record: every variant at every step a read, A's split 0.4/f^2 b_g and B's and C's a
    quarter of it, every floor 1e-4 b_g, both lines admitted, the candidate's arm red in every variant, no read at omega
    and every check held; over, ((variant, f, record), ...), replaces steps."""
    steps = {V: {f: rec_of((0.4 if V == 'A' else 0.1) / f ** 2) for f in r.STEPS} for V in r.VARIANTS}
    for V, f, x in over:
        steps[V][f] = x
    arms = arms or {V: dict(candidate=dict(judged=True, red=True)) for V in r.VARIANTS}
    rechk = {V: {1: dict(omega=(omega or {}).get(V))} for V in r.VARIANTS}
    return r.readings(steps, rechk, check or {V: True for V in r.VARIANTS}, arms, B)


def states(rd):
    return {k: rd['rows'][k]['state'] for k in range(3, 10)}


# ---- the records -----------------------------------------------------------------------------------------------------
@test
def stored_values_as_entry_20_states_them():
    assert SV['h0'] == 0.05814318277992533 and SV['cbar'] == 9.385107416749738 and SV['n0'] == 2690
    assert SV['duration'] == 156.35814444102786 and SV['k'] == 3 and B == 1.987615979995781e-05
    assert SV['im820'] == 2.64e-06 and f"{SV['split820']:.3f}" == '0.133'
    assert [SV['n0'] * f for f in r.score.LADDER] == [2690, 21520, 43040, 86080] and r.score.LADDER == (1, 8, 16, 32)
    assert r.STEPS == (1, 2, 4, 8, 16, 32) and set(r.score.LADDER) <= set(r.STEPS)
    assert (r.VARIANTS, r.HALVED, r.PRESCRIBED, r.DEV_SEED, r.JOBS) == (('A', 'B', 'C'), 'B', ('A', 'C'), 7302222, 4)
    assert (r.FALL_FINEST, r.FALL_FACTOR, r.SEED_FACTOR, r.FLOOR_TENTH, r.QUARTER) == (1e-3, 8.0, 2.0, 0.1, (3.5, 4.5))
    assert r.mb.DELTA == 1e-5 and r.mb.HOLD_REL == 1e-10 and SEED not in (r.DEV_SEED, r.REHEARSAL_SEED)


@test
def the_two_lines_and_tier1s_triple():
    assert [n for n, _ in r.LINES] == ['m8.20', 'candidate'] and r.LINES[0][1] is r.rc and r.LINES[1][1] is r.ra
    assert r.ra is not r.rc and r.ra.Admission is not r.rc.Admission and os.path.samefile(r.ra.__file__, r.RULE_A)
    assert r.RULE_A.endswith(os.path.join('m8-20-1', 'synthetic', 'rule_a', 'readcore_rule_a.py'))
    t = r.TRIPLE
    out = t(np.array([0.02 + 1e-6j, 0.02 - 1e-6j, 0.0201, -0.02, -0.02, -0.0199]), dict(b=2e-5, c=0.02 + 0j))
    assert out['count'] == 6 and abs(out['im_max_bg'] - 0.05) < 1e-12 and out['pairs'] == 1
    assert abs(out['dev_bg'] - 5.0) < 1e-9 and abs(out['spread_bg'] - 5.0) < 1e-9
    assert t.__code__.co_filename == r.TIER1


@test
def the_directions_as_fixed_json_holds_them_read_back_exactly_and_held():
    dirs = r.fixed_directions(SV['fixed'])
    fx = load(SV['fixed'])
    assert len(dirs) == 3 and all(dc.shape == (50,) and dv_.shape == (50,) for dc, dv_ in dirs)
    assert all(np.array_equal(dc, [complex(*z) for z in x[0]]) and np.array_equal(dv_, [complex(*z) for z in x[1]])
               for (dc, dv_), x in zip(dirs, fx['directions']))
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'directions_A.json')
        sha = r.write_directions(p, 'A', dirs, r.mb.DELTA, 'planted')
        got, why = r.read_directions(p, sha)
        assert why is None and all(np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]) for a, b in zip(got, dirs))
        got, why = r.read_directions(p, '0' * 64)
        assert got is None and why.endswith(f"not the {'0' * 64} written before the tasks"), why
        assert raises(FileExistsError, r.write_directions, p, 'A', dirs, r.mb.DELTA, 'planted')
        q = os.path.join(tmp, 'other.json')
        with open(q, 'x', encoding='utf-8') as f:
            json.dump(dict(directions=[], directions_form='another'), f)
        assert raises(r.ld.Refused, r.fixed_directions, q)


@test
def the_run_draws_C_from_the_development_seed_after_require_seed_and_takes_A_from_fixed_json():
    calls, seen, stand_in = [], [], toy(7).dirs
    real_rng, real_req = r.guard.member_rng, r.guard.require_seed

    def rng(*a, **k):
        calls.append(('member_rng',) + a)
        return real_rng(*a, **k)

    def req(seed, registered, F_=None):
        calls.append(('require_seed', seed, registered, F_ == F))
        return real_req(seed, registered, F_)

    def fixed(path):
        seen.append(path)
        return stand_in

    def step1(mode, sv):
        assert mode == 'run', mode
        return r.toy_point(sv, F), None
    with tempfile.TemporaryDirectory() as out:
        with planted(r.guard, 'member_rng', rng), planted(r.guard, 'require_seed', req), \
                planted(r, 'fixed_directions', fixed), planted(r, 'step1', step1):
            refd = r.reference_job(dict(mode='run', sv=SV, outdir=out))
        assert refd['ok'] and seen == [SV['fixed']], (refd.get('step1'), seen)
        assert calls == [('require_seed', 7302222, False, True),
                         ('member_rng', 7302222, 'directions', 'R4', 16, 'C3', 2.0, 0)], calls
        want_C = r.mb.directions(PT.S, PT.rec, PT.c0, PT.lam, IDX, 3,
                                 real_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0))
        for V, want, dl in (('A', stand_in, 1e-5), ('B', stand_in, 5e-6), ('C', want_C, 1e-5)):
            p = os.path.join(out, f'directions_{V}.json')
            got = r.fixed_directions(p)
            assert all(np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]) for a, b in zip(got, want)), V
            v = refd['variants'][V]
            assert len(got) == 3 and v['delta'] == dl == load(p)['delta'] and v['sha'] == r.sha_file(p), V
        assert refd['variants']['C']['source'] == ("member.directions, guard.member_rng(7302222, 'directions', 'R4', "
                                                   "16, 'C3', 2.0, 0)")
        assert refd['variants']['A']['source'] == f"M8.20's fixed.json at the point, {r.sha_file(SV['fixed'])}"


@test
def step1_holds_the_record_then_runs_member_state_and_the_rehearsal_continues_nothing():
    order = []

    def ms(stem, N, eps):
        order.append(('member_state', stem, N, eps))
        return dict(ok=False, field='lam', why='planted', seed='seed', solved=[0.25, 0.5])
    with planted(r.guard, 'require_record', lambda F_, stored: order.append('require_record')), \
            planted(r.mb, 'member_state', ms):
        pt, fail = r.step1('run', SV)
    assert pt is None and fail == dict(field='lam', why='planted', seed='seed', solved=[0.25, 0.5]), fail
    assert order == ['require_record', ('member_state', 'C3', 16, 2.0)], order
    pt, fail = r.step1('rehearse', SV)
    assert fail is None and pt.step1['toy']['kernel'] == 2 and np.array_equal(pt.c0, PT.c0) and pt.lam == PT.lam


@test
def the_toy_carries_the_stored_triple_on_its_axis_and_control_1_reads_zero():
    slow = r.dv.record_groups(PT.rec['r'])
    lam = np.asarray(PT.rec['r']['lam'])[slow[0]['idx']]
    assert len(slow) == 1 and slow[0]['cls'] == 'real' and slow[0]['size'] == 3, slow
    assert np.abs(np.abs(lam.real) - SV['gamma']).max() < 1e-12 and np.abs(lam.imag).max() < 1e-12, lam
    assert r.mb.control1(PT.S, PT.c0) == 0.0 and len(PT.targets) == 1 and PT.targets[0]['b'] == B


@test
def the_hashes_see_every_bit_the_dtype_the_shape_and_the_order():
    c = PT.c0.copy()
    base = r.state_sha(c, PT.lam)
    c2 = c.copy()
    c2[0] = complex(np.nextafter(c[0].real, 2.0), c[0].imag)
    assert r.state_sha(c2, PT.lam) != base and r.state_sha(c, np.nextafter(PT.lam, 5.0)) != base
    assert r.state_sha(c.copy(), float(PT.lam)) == base
    a = np.arange(6.0)
    assert len({r.array_sha(a), r.array_sha(a.reshape(2, 3)), r.array_sha(a.astype(np.float32))}) == 3
    assert r.array_sha(a) == r.array_sha(a.copy()) and r.arrays_sha([a, a + 1]) != r.arrays_sha([a + 1, a])
    s = np.float64(PT.lam)
    assert r.array_sha(np.asarray(s)) != r.array_sha(np.asarray([s]))        # a scalar's shape is (), not (1,)
    m = a.reshape(2, 3)
    assert r.array_sha(np.asfortranarray(m)) == r.array_sha(m) and r.array_sha(m.T) == r.array_sha(m.T.copy())


# ---- a task ----------------------------------------------------------------------------------------------------------
@test
def a_task_runs_nothing_where_a_hold_or_a_gate_misses_and_checks_its_coverage():
    with tempfile.TemporaryDirectory() as out:
        refd = reference(out)
        s = run_task(refd, out, 'A', 1, state='0' * 64)
        assert (s['disposition'], s['stage']) == ('incomplete', 'hold') and "the state's SHA-256" in s['why'], s
        s = run_task(refd, out, 'A', 2, P='0' * 64)
        assert s['stage'] == 'hold' and s['why'].startswith("P's SHA-256"), s
        s = run_task(refd, out, 'A', 4, state='0' * 64, P='0' * 64)
        assert "the state's SHA-256" in s['why'], s
        s = run_task(refd, out, 'A', 8, directions_sha='0' * 64)
        assert s['stage'] == 'directions', s
        with planted(r.mb, 'control1', lambda S, c: math.nan):
            s = run_task(refd, out, 'A', 16)
        assert s['stage'] == 'control 1' and s['why'].endswith('nothing evolved'), s
        with planted(r.mb, 'control1', lambda S, c: 2 * r.qc.QREG['cubic_tol']):
            s = run_task(refd, out, 'B', 16)
        assert s['stage'] == 'control 1', s

        def refused(*a):
            raise r.dry.Refused('planted')
        with planted(r.dry, 'check_coverage', refused):
            s = run_task(refd, out, 'A', 32)
        assert s['stage'] == 'coverage' and s['why'] == 'the coverage: planted', s
        assert os.listdir(os.path.join(out, 'arrays')) == [] and all('arrays' not in load(out, 'tasks', x)
                                                                     for x in os.listdir(os.path.join(out, 'tasks')))
        got, real = [], r.dry.check_coverage

        def cov(*a):
            got.append(a)
            return real(*a)
        with planted(r.dry, 'check_coverage', cov):
            s = run_task(refd, out, 'C', 2)
        assert s['disposition'] == 'read' and got == [(F['floors']['charges'], 'R4', 16, 80, SV['h0'] / 2)], got


@test
def a_run_past_cbar_stops_its_step_and_keeps_only_the_pairs_that_finished():
    real, calls = r.mb.pair_runs, []

    def pr(S, c0, lam, dirs, h, n, every, cbar, record=None):
        calls.append(len(dirs))
        return real(S, c0, lam, dirs, h, n, every, cbar if len(calls) == 1 else 0.5, record=record)
    with tempfile.TemporaryDirectory() as out:
        refd = reference(out)
        with planted(r.mb, 'pair_runs', pr):
            s = run_task(refd, out, 'A', 1)
        assert calls == [1, 1] and s['disposition'] == 'past C-bar' and 'read' not in s and 'arm' not in s, s
        ev = s['evolution']
        assert not ev['completed'] and ev['pairs'] == 1 and ev['runs_finished'] == 2 and ev['stop']['direction'] == 1
        assert s['why'].startswith('a run past C-bar: ') and len(s['window']['runs']) == 2
        p = os.path.join(out, s['arrays']['file'])
        assert r.sha_file(p) == s['arrays']['sha']
        with np.load(p) as z:
            assert int(z['pairs']) == 1 and z['half_c'].shape == (1, len(PT.c0), SMALL['n0'] + 1)
            assert z['pos_c'].shape == (1, len(PT.c0), SMALL['n0'] + 1)


@test
def evolve_refuses_a_scale_other_than_its_own():
    real = r.mb.pair_runs

    def other(*a, **k):
        runs, sc = real(*a, **k)
        return runs, sc * (1 + 2 ** -52)
    with planted(r.mb, 'pair_runs', other):
        try:
            r.evolve(PT.S, PT.c0, PT.lam, toy(7).dirs[:1], SV['h0'], 4, 1, SV['cbar'])
        except RuntimeError as e:
            assert "pair_runs's scale" in str(e), e
        else:
            raise AssertionError('evolve kept a scale other than its own')


@test
def the_arrays_are_to_frames_inputs_saved_before_any_fit():
    with tempfile.TemporaryDirectory() as out:
        refd = reference(out)
        fit = r.rc.Fit

        def after(*a, **k):
            assert os.listdir(os.path.join(out, 'arrays')) == ['C_f1.npz'], 'a fit before the arrays'
            return fit(*a, **k)
        with planted(r.rc, 'Fit', after):
            s = run_task(refd, out, 'C', 1)
        assert s['disposition'] == 'read', s
        dirs = r.fixed_directions(os.path.join(out, refd['variants']['C']['file']))
        runs, scale = r.mb.pair_runs(PT.S, PT.c0, PT.lam, dirs, SV['h0'], SMALL['n0'], 1, SV['cbar'])
        with np.load(os.path.join(out, s['arrays']['file'])) as z:
            for k, ((cp, vp), (cm, vm)) in enumerate(runs):
                assert np.array_equal(z['half_c'][k], 0.5 * (cp - cm))
                assert np.array_equal(z['half_v'][k], 0.5 * (vp - vm))
                assert np.array_equal(z['mean_c'][k], 0.5 * (cp + cm))
                assert np.array_equal(z['mean_v'][k], 0.5 * (vp + vm))
                assert np.array_equal(z['pos_c'][k], cp) and np.array_equal(z['pos_v'][k], vp)
            assert float(z['scale']) == scale == r.pair_scale(PT.c0, PT.lam) and int(z['pairs']) == 3
        trajs, rot = r.mb.to_frame(runs, scale, PT.c0, PT.lam, SV['h0'], PT.P)
        broken = r.mb.to_frame(runs, scale, PT.c0, PT.lam, SV['h0'], PT.P, broken=True)[0]
        assert s['observed'] == r.arrays_sha(trajs) and s['rotation'] == rot
        assert s['arm']['observed'] == r.arrays_sha(broken)


@test
def reframe_is_to_frames_arithmetic_bit_for_bit_in_both_modes():
    rng = np.random.default_rng([SEED, 11])
    m, n = len(PT.c0), 33
    t = SV['h0'] * np.arange(n)

    def noisy(x):                         # in the runs' order, Fortran's, as member.pair_runs gives them
        return np.asfortranarray(x + 1e-5 * (rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n))))
    car = PT.c0[:, None] * np.exp(1j * 2.0002 * t)
    runs = [((noisy(car), noisy(2.0002j * car)), (noisy(car), noisy(2.0002j * car))) for _ in range(3)]
    scale, rots = r.pair_scale(PT.c0, PT.lam), {}
    for mode in ('measured', 'continuum'):
        want, rots[mode] = r.mb.to_frame(runs, scale, PT.c0, PT.lam, SV['h0'], PT.P, mode=mode)
        for k, ((cp, vp), (cm, vm)) in enumerate(runs):
            x, w = r.reframe(0.5 * (cp - cm), 0.5 * (vp - vm), 0.5 * (cp + cm), np.asarray(scale), PT.c0,
                             np.asarray(PT.lam), SV['h0'], PT.P, mode)
            assert np.array_equal(x, want[k]) and float(w) == float(rots[mode][k]), (mode, k)
    assert all(float(w) == math.sqrt(PT.lam) for w in rots['continuum'])
    assert all(abs(w - 2.0002) < 2e-5 for w in rots['measured']), rots['measured']      # measured, not sqrt(lam) = 2


@test
def the_saved_arrays_are_put_back_in_the_runs_order_before_to_frames_arithmetic_is_repeated():
    t = toy(7)
    (cp, vp), (cm, vm) = t.runs[0]
    assert all(x.flags.f_contiguous and not x.flags.c_contiguous for x in (cp, vp, cm, vm))     # np.array(cs).T
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'A_f1.npz')
        r.save_arrays(p, t.runs, t.scale, len(PT.c0), True)
        with np.load(p) as z:
            a = {k: z[k] for k in z.files}
    for k in ('half_c', 'half_v', 'mean_c', 'pos_c', 'pos_v'):
        x = a[k][0]
        assert x.flags.c_contiguous and not x.flags.f_contiguous, k             # stacked, so in C's order
        y = r.as_run(x)
        assert y.flags.f_contiguous and y.strides == cp.strides and y.dtype == cp.dtype and np.array_equal(y, x), k
    args = (a['half_c'][0], a['half_v'][0], a['mean_c'][0], a['scale'], PT.c0, PT.lam, SV['h0'], PT.P)
    real, rot, seen, means = r.as_run, r.mb.carrier_rotation, [], []

    def doubled(x):                       # the half differences doubled, the mean as it is, each in the runs' order
        seen.append(x)
        return real(x) if x is args[2] else 2 * real(x)

    def rotation(c0, mean_c, t_):
        means.append(mean_c.flags.f_contiguous)
        return rot(c0, mean_c, t_)
    x1, w1 = r.reframe(*args)
    with planted(r, 'as_run', doubled), planted(r.mb, 'carrier_rotation', rotation):
        x2, w2 = r.reframe(*args)
    assert len(seen) == 3 and all(s is g for s, g in zip(seen, args)) and means == [True], (len(seen), means)
    assert float(w2) == float(w1) and np.array_equal(x2, 2 * x1)       # its arithmetic is on what as_run gives it
    want, rots = r.mb.to_frame(t.runs, t.scale, PT.c0, PT.lam, SV['h0'], PT.P)
    assert np.array_equal(x1, want[0]) and float(w1) == float(rots[0])


# ---- the read --------------------------------------------------------------------------------------------------------
@test
def the_triple_is_measured_only_at_three_and_three():
    g, gam = dict(b=B, c=SV['centre']), SV['gamma']
    six = np.array([gam + 0.5j * B, gam - 0.5j * B, gam + 2 * B, -gam, -gam - 1e-3 * B, -gam + 1e-3 * B])
    m = r.measures(SimpleNamespace(lam=np.append(six, 0.3), admitted=lambda: list(range(6))), g)
    assert m['measured'] and abs(m['split'] - 0.5) < 1e-9 and abs(m['spread'] - 2.0) < 1e-9 and m['right'] == 3
    assert m['triple'] == r.TRIPLE(six, g) and m['mirror'] == m['triple']['mirror_bg']
    m = r.measures(SimpleNamespace(lam=six, admitted=lambda: list(range(5))), g)
    assert not m['measured'] and m['why'].startswith('5 admitted slow eigenvalues') and len(m['admitted']) == 5
    lop = np.array([gam] * 4 + [-gam] * 2, complex)
    m = r.measures(SimpleNamespace(lam=lop, admitted=lambda: list(range(6))), g)
    assert not m['measured'] and '4 right of the imaginary axis and 2 left' in m['why'] and 'split' not in m


@test
def a_refusal_is_a_result_a_failed_fit_leaves_the_read_incomplete_and_nothing_else_is_caught():
    class Adm(Exception):
        pass

    def mod(admit, floor=None):
        return SimpleNamespace(Admission=Adm, admit=admit, floor=floor)

    def refuse(*a, **k):
        raise Adm('planted refusal')

    def other(*a, **k):
        raise ValueError('planted')

    def admit(fit, targets):
        return [0.019 + 0j], {0: [1, 2]}
    x = r.line_read(mod(refuse), None, [], 1.0, [])
    assert x == dict(complete=True, admitted=False, stage='admission', why='planted refusal'), x
    x = r.line_read(mod(admit, refuse), None, [], 1.0, [])
    assert (x['complete'], x['admitted'], x['stage'], x['members']) == (True, False, 'floor', {'0': [1, 2]}), x
    x = r.line_read(mod(admit, linalg), None, [], 1.0, [])
    assert (x['complete'], x['admitted'], x['stage']) == (False, False, 'floor'), x
    x = r.line_read(mod(admit, lambda *a: [2e-6]), None, [], 1.0, [])
    assert x['complete'] and x['admitted'] and x['floors'] == [2e-6] and 'krein' not in x, x
    assert raises(ValueError, r.line_read, mod(other), None, [], 1.0, [])
    assert raises(ValueError, r.line_read, mod(admit, other), None, [], 1.0, [])
    with planted(r.rc, 'Fit', linalg):
        rec, fit = r.read_one([np.zeros((4, 10))], 1.0, PT.targets)
    assert fit is None and rec == dict(complete=False, stage='fit', why='the fit: planted'), rec
    with planted(r.rc, 'Fit', other):
        assert raises(ValueError, r.read_one, [np.zeros((4, 10))], 1.0, PT.targets)


@test
def every_eigenvalue_is_kept_and_each_line_reads_the_two_fits_by_its_own_admission_and_floor():
    t, shapes, fit = toy(7), [], r.rc.Fit
    assert class_source(r.RULE_A, 'Fit') == class_source(r.rc.__file__, 'Fit')    # one class: one fit serves both lines
    assert all(getattr(r.ra, k) == getattr(r.rc, k)
               for k in ('RANK_REL', 'MODE_FRACTION', 'SLOW_RADIUS', 'FLOOR_SHARE'))

    def rec_fit(trajs, dt, *a, **k):
        shapes.append([x.shape for x in trajs])
        return fit(trajs, dt, *a, **k)
    with planted(r.rc, 'Fit', rec_fit), planted(r.ra, 'Fit', rec_fit):
        rd, _ = r.read_one(t.trajs, SV['h0'], PT.targets, PT.rec)
    full = [x.shape for x in t.trajs]
    n = max(3, int(r.rc.FLOOR_SHARE * full[0][1]))
    assert shapes == [full, [(s[0], n) for s in full]], shapes      # the fit and the fit on nine tenths, once each
    assert np.array_equal(rd['fit']['nu'], t.fit.lam) and len(rd['fit']['nu']) == rd['fit']['rank'] == t.fit.rank
    want = fit([x[:, :n] for x in t.trajs], SV['h0'])
    assert np.array_equal(rd['floor_fit']['nu'], want.lam) and rd['floor_fit']['admitted'] == want.admitted()
    assert same(rd['measures'], r.measures(t.fit, PT.targets[0]))
    for name, mod in r.LINES:               # each line's disposition its own, whatever this machine gives the toy
        L = rd['lines'][name]
        try:
            c, _ = mod.admit(t.fit, PT.targets)
        except mod.Admission as e:
            assert L == dict(complete=True, admitted=False, stage='admission', why=str(e)), (name, L)
            continue
        try:
            fl = mod.floor(t.trajs, SV['h0'], PT.targets, c)
        except mod.Admission as e:
            assert (L['complete'], L['admitted'], L['stage'], L['why']) == (True, False, 'floor', str(e)), (name, L)
            continue
        assert L['admitted'] and L['centres'] == c and L['floors'] == [float(x) for x in fl] and 'krein' in L, L


@test
def the_lines_read_the_fits_kept_and_a_failed_fit_is_not_made_again():
    o, h0, tg = obs(1.0), SV['h0'], PT.targets
    full, cut = triple(0.0, 0.3), triple(0.0, 0.31)
    keys = [r.arrays_sha(o), r.arrays_sha(r.cut_of(o))]
    rd, fit, calls = fixture_read(o, full, cut)           # both admit: each floor readcore.floor's on the fit kept
    assert fit is full and calls == keys and rd['complete'], (calls, rd)
    assert same(rd['fit'], r.describe(full)) and same(rd['floor_fit'], r.describe(cut))
    for name, mod in r.LINES:
        c, _ = mod.admit(full, tg)
        c2, _ = mod.admit(cut, tg)
        L = rd['lines'][name]
        assert L['admitted'] and L['centres'] == c and L['floors'] == [abs(c[0] - c2[0])], (name, L)
        with planted(mod, 'Fit', lambda trajs, dt: cut):
            assert L['floors'] == [float(x) for x in mod.floor(o, h0, tg, c)], name
        assert abs(L['floors'][0] - 0.01 * B) < 1e-9 * B, L['floors']
    rd, _, calls = fixture_read(o, triple(0.5), triple(0.5, 0.01))       # M8.20's refuses, the candidate's admits
    m8, ca = rd['lines']['m8.20'], rd['lines']['candidate']
    assert (m8['complete'], m8['admitted'], m8['stage']) == (True, False, 'admission'), m8
    assert m8['why'].endswith('beyond a tenth of b_g') and ca['admitted'] and calls == keys, (m8, ca)
    rd, _, _ = fixture_read(o, triple(2.0), triple(2.0))                  # both refuse
    assert all(L['complete'] and not L['admitted'] and L['stage'] == 'admission' for L in rd['lines'].values())
    # the fit on nine tenths fails at its first call and would succeed at its next: it is not made again
    rd, _, calls = fixture_read(o, triple(0.5), [BOOM, triple(0.5, 0.01)])
    assert calls == keys and not rd['complete'] and rd['floor_fit'] == dict(failed="the floor's refit: planted"), calls
    assert rd['lines']['m8.20'] == m8, rd['lines']['m8.20']               # the refusal, a result, kept
    assert rd['lines']['candidate'] == dict(centres=ca['centres'], members=ca['members'], complete=False,
                                            admitted=False, stage='floor', why="the floor's refit: planted")
    assert r.floor_of(rd, B) is None
    rows = world([('A', 8, dict(disposition='read', window=dict(max=0.01), read=rd))])
    assert rows['rows'][7]['state'] == 'holds' and 7 in rows['returns']
    assert rows['rows'][7]['prescribed']['A']['incomplete'] == ["h0/8: the floor's refit: planted"]
    rd, _, calls = fixture_read(o, full, [BOOM, cut])
    assert calls == keys and all(not L['complete'] and L['stage'] == 'floor' for L in rd['lines'].values()), rd
    rd, fit, calls = fixture_read(o, [BOOM, full], cut)                    # the fit fails: nothing else is made
    assert fit is None and calls == keys[:1] and rd == dict(complete=False, stage='fit', why='the fit: planted'), rd
    calls = []
    with planted(r.rc, 'Fit', fitting(table_of(o, full, cut), calls)):
        fits = r.Fits(o, h0)
    keep = r.rc.Fit, r.ra.Fit
    with fits.served():
        assert r.rc.Fit(o, h0) is full and r.ra.Fit(r.cut_of(o), h0) is cut and r.rc.Fit(r.cut_of(o), h0) is cut
        assert raises(RuntimeError, r.rc.Fit, obs(3.0), h0) and raises(RuntimeError, r.ra.Fit, o, h0 / 2)
        assert raises(RuntimeError, r.rc.Fit, o, h0, 1e-9)
    assert (r.rc.Fit, r.ra.Fit) == keep and calls == keys


@test
def the_floor_is_the_candidates_available_only_finite_and_nonnegative():
    assert r.floor_of(rec_of(0.1, 0.25)['read'], B) == 0.25 and r.floor_of(rec_of(0.1, 0.0)['read'], B) == 0.0
    assert r.floor_of(rec_of(0.1, None)['read'], B) is None and r.floor_of(rec_of(0.1, -1e-9)['read'], B) is None
    assert r.floor_of(rec_of(0.1, math.inf)['read'], B) is None
    assert r.floor_of(rec_of(0.1, line='refused')['read'], B) is None
    assert r.floor_of(rec_of(0.1, line='incomplete')['read'], B) is None
    assert r.floor_of(dict(complete=False, stage='fit', why='planted'), B) is None and r.floor_of(None, B) is None
    x = rec_of(0.1, 0.25)['read']
    x['lines']['candidate'] = dict(complete=True, admitted=False, stage='admission', why='planted')
    assert r.floor_of(x, B) is None and r.m820_floor(x, B) == 0.25 and r.m820_floor(None, B) is None
    for text in ('inf', 'nan'):              # a floor that is not finite, as the record's JSON writes it
        x = rec_of(0.1, 0.25)['read']
        for L in x['lines'].values():
            L['floors'] = [text]
        assert r.floor_of(x, B) is None and math.isnan(r.m820_floor(x, B)) == (text == 'nan'), text


ARM = obs(2.0)                                       # the fixtures' broken pair, its observations apart from the read's
NEAR = (triple(0.0, 0.8), triple(0.0, 0.81))         # an arm 0.8 b_g from the stored centre, within b_g + 2|e| = 1.6
FAR = (triple(0.0, 1.7), triple(0.0, 1.71))          # 1.7 b_g from it, beyond


def fixture_arm(rd, fit, full, cut):
    """arm_lines on ARM after the read rd, readcore.Fit answering from the table (full, cut) and the candidate's Fit
    answering nothing: (arms, the SHA-256 of each fit asked)."""
    calls = []
    with planted(r.rc, 'Fit', fitting(table_of(ARM, full, cut), calls)), planted(r.ra, 'Fit', fitting({}, calls)):
        keep = r.rc.Fit, r.ra.Fit
        a = r.arm_lines(rd, fit, ARM, SV['h0'], PT.ref, PT.targets, PT.rec)
        assert (r.rc.Fit, r.ra.Fit) == keep, 'the fits still served after the arm'      # restored, a failure or not
    return a, calls


def kept_point(rd, fit, name):
    """The unmutated read under a line, as driver.arm_judgment is given it: (kept, point)."""
    u = rd['lines'][name]
    kept = dict(fit=fit, members={int(i): v for i, v in u['members'].items()}, broken=ARM)
    return kept, dict(h0=SV['h0'], reads=[dict(f=1, centres=[[c.real, c.imag] for c in u['centres']])])


@test
def the_arm_under_each_line_is_driver_arm_judgment_with_that_lines_admission_and_floor():
    rd, fit, _ = fixture_read(obs(1.0), triple(0.0, 0.3), triple(0.0, 0.31), PT.rec)     # e_g(h0) = 0.3 b_g
    assert all(L['admitted'] for L in rd['lines'].values()), rd['lines']
    a, calls = fixture_arm(rd, fit, *NEAR)
    assert calls == [r.arrays_sha(ARM), r.arrays_sha(r.cut_of(ARM))], calls        # each of the arm's fits once
    assert same(a['fit'], r.describe(NEAR[0])) and same(a['floor_fit'], r.describe(NEAR[1]))
    kept, point = kept_point(rd, fit, 'm8.20')
    with planted(r.rc, 'Fit', fitting(table_of(ARM, *NEAR), [])):
        want = r.dv.arm_judgment('broken', kept, PT.rec, PT.ref, PT.targets, point)
        with planted(r, 'ra', r.rc):
            assert r.arm_candidate(kept, PT.ref, PT.targets, point) == want
    assert want['red'] is False and a['m8.20'] == dict(want, judged=True), (a['m8.20'], want)
    kc, pc = kept_point(rd, fit, 'candidate')
    with planted(r.ra, 'Fit', fitting(table_of(ARM, *NEAR), [])):
        assert a['candidate'] == dict(r.arm_candidate(kc, PT.ref, PT.targets, pc), judged=True), a['candidate']
    a, _ = fixture_arm(rd, fit, *FAR)
    assert all(a[n]['red'] is True and a[n]['why'] == 'groups [0] lie outside b_g + 2|e_g(h0)|'
               for n in ('m8.20', 'candidate')), a
    stored = complex(*PT.ref['groups'][0]['stored'])
    e0 = abs(complex(*pc['reads'][0]['centres'][0]) - stored)
    assert abs(e0 - 0.3 * B) < 1e-9 * B, e0
    for k, red in ((1.5, False), (2.5, True)):        # between b_g + |e| and b_g + 2|e|, then beyond
        at = [stored + PT.targets[0]['b'] + k * e0] + [complex(*g['stored']) for g in PT.ref['groups'][1:]]
        with planted(r, 'read_line', lambda *x, **y: (None, at, None, None)):
            assert r.arm_candidate(kc, PT.ref, PT.targets, pc)['red'] is red, (k, e0)
    radii = []

    class Adm(Exception):
        pass

    def admit(fit_, targets, radius=None):
        radii.append(radius)
        raise Adm('planted')
    fake = SimpleNamespace(Fit=lambda trajs, dt: SimpleNamespace(), admit=admit, floor=None, Admission=Adm)
    with planted(r, 'ra', fake):            # the candidate's arm reads with the candidate's module, and its refusal
        assert r.arm_candidate(kc, PT.ref, PT.targets, pc) == dict(arm='broken', red=True,
                                                                   why='its admission fails: planted')
    assert radii == [r.rc.SLOW_RADIUS], radii
    r5, f5, _ = fixture_read(obs(1.0), triple(0.5, 0.3), triple(0.5, 0.31), PT.rec)   # M8.20's refuses, not the other
    a5, _ = fixture_arm(r5, f5, *NEAR)
    assert a5['m8.20'] == dict(judged=False, red=False,
                               why='the unmutated read did not admit at h0, so the arm is not judged'), a5['m8.20']
    assert a5['candidate']['judged'] and a5['candidate']['red'] is False, a5['candidate']
    assert [r.arm_state(x) for x in (a5['candidate'], a5['m8.20'], None)] == ['not red', 'not judged', 'not made']


@test
def the_arm_reads_the_fits_kept_and_a_failed_fit_is_not_made_again():
    rd, fit, _ = fixture_read(obs(1.0), triple(0.0, 0.3), triple(0.0, 0.31), PT.rec)
    keys = [r.arrays_sha(ARM), r.arrays_sha(r.cut_of(ARM))]
    a, calls = fixture_arm(rd, fit, NEAR[0], [BOOM, NEAR[1]])       # its fit on nine tenths fails, then would not
    assert calls == keys and a['floor_fit'] == dict(failed="the arm's floor's refit: planted"), (calls, a)
    assert all(a[n] == dict(judged=True, red=None, incomplete=True, why="the arm's floor's refit: planted")
               for n in ('m8.20', 'candidate')), a
    arms = {V: dict(candidate=dict(judged=True, red=True)) for V in r.VARIANTS}
    rows = world(arms=dict(arms, C=a))
    assert states(rows)[9] == 'not read' and rows['rows'][9]['missing'] == ["the candidate's arm at C: incomplete"]
    assert states(world(arms=arms))[9] == 'holds'
    a, calls = fixture_arm(rd, fit, triple(2.0, 0.8), [BOOM, NEAR[1]])  # its admission refuses: a result, red
    assert calls == keys and all(a[n]['red'] is True and a[n]['why'].startswith('its admission fails: ')
                                 for n in ('m8.20', 'candidate')), a
    a, calls = fixture_arm(rd, fit, [BOOM, NEAR[0]], NEAR[1])       # its fit fails: nothing else is made
    assert calls == keys[:1] and a['fit'] == dict(failed="the arm's fit: planted"), (calls, a)
    assert a['floor_fit'] == dict(not_made="the arm's floor's refit: not made, the arm's fit: planted"), a
    assert all(a[n] == dict(judged=True, red=None, incomplete=True, why="the arm's fit: planted")
               for n in ('m8.20', 'candidate')), a
    assert r.arm_state(a['candidate']) == 'incomplete'


# ---- (R1) to (R3) ----------------------------------------------------------------------------------------------------
@test
def the_ladders_point_record_ends_as_the_registered_read_and_only_a_whole_one_is_scored():
    h0 = SV['h0']
    steps = {f: rec_of(0.4 / f ** 2) for f in r.STEPS}
    steps[2] = dict(disposition='incomplete', why='off the ladder')        # h0/2 is not on (R1)'s ladder
    point, why = r.ladder_point(steps, 'candidate', h0)
    assert why is None and [x['f'] for x in point['reads']] == [1, 8, 16, 32] and point['h0'] == h0, why
    assert point['admission'] == dict(ok=True, why='') and not point['past_cbar'] and point['member'] == 'C3'
    L = steps[1]['read']['lines']['candidate']
    assert point['reads'][0] == dict(f=1, hw=0.01, centres=L['centres'], floors=L['floors'], krein=L['krein'])
    point, why = r.ladder_point(with_(steps, 16, dict(disposition='past C-bar', why='planted')), 'candidate', h0)
    assert why is None and point['past_cbar'] and [x['f'] for x in point['reads']] == [1, 8]
    point, why = r.ladder_point(with_(steps, 8, rec_of(0.4 / 64, line='refused')), 'candidate', h0)
    assert point['admission'] == dict(ok=False, why='the read at h0/8: planted refusal') and len(point['reads']) == 1
    for f, bad, msg in ((16, dict(disposition='incomplete', why='the coverage: planted'),
                         'h0/16: the coverage: planted'),
                        (32, dict(disposition='read', window=dict(max=0.01), read=dict(complete=False, stage='fit',
                                                                                         why='the fit: planted')),
                         'h0/32: the fit: planted'),
                        (1, rec_of(0.4, line='incomplete'), "h0/1: the floor's refit: planted")):
        point, why = r.ladder_point(with_(steps, f, bad), 'candidate', h0)
        assert point is None and why == msg, why
    calls = []

    def sp(point, ref, dep16=None, *, h0):
        calls.append((point, ref, dep16, h0))
        return dict(groups=[], outcomes=[dict(kind='Unresolved', why='planted')])
    with planted(r.score, 'score_point', sp):
        x = r.score_ladder(steps, 'candidate', PT.ref, h0)
        y = r.score_ladder(with_(steps, 16, dict(disposition='incomplete', why='planted')), 'm8.20', PT.ref, h0)
    assert x['scored'] and len(calls) == 1 and calls[0][1] is PT.ref and calls[0][2] is None and calls[0][3] == h0
    assert calls[0][0] is x['point'] and x['not_made'].startswith('Unresolved: ') and x['not_made'].endswith('not made')
    assert not y['scored'] and y['why'] == 'the ladder is incomplete: h0/16: planted', y


# ---- what is read ----------------------------------------------------------------------------------------------------
@test
def the_fall():
    def st(sp, fl):
        return r.fall(sp, fl)['state']
    assert st({32: 5e-4, 8: 1e-3}, {32: 1e-4}) == 'holds'                       # the finest displacement below 1e-3
    d = 2e-3
    assert st({32: d, 8: r.FALL_FACTOR * d}, {32: 1e-4}) == 'holds'            # the split at h0/8 eight times it
    assert st({32: d, 8: np.nextafter(r.FALL_FACTOR * d, 0)}, {32: 1e-4}) == 'fails'
    assert st({32: 1e-5, 8: 0.1}, {32: 2e-3}) == 'holds' and st({32: 1e-5, 8: 0.01}, {32: 2e-3}) == 'fails'
    x = r.fall({32: 1e-3}, {32: 1e-4})                                         # not below 1e-3, no split at h0/8
    assert x['state'] == 'not judged' and x['lacks'] == ['the split at h0/8 measured'], x
    assert r.fall({32: None, 8: 1.0}, {32: 1e-4})['lacks'] == ['the split at h0/32 measured']
    assert r.fall({32: 1e-5, 8: 1.0}, {32: None})['lacks'] == ["the candidate's floor at h0/32 available"]
    assert st({32: 1e-5, 8: 1.0}, {32: 0.1}) == 'holds'
    x = r.fall({32: 1e-5, 8: 1.0}, {32: np.nextafter(0.1, 1)})
    assert x['state'] == 'not judged' and 'at most a tenth of b_g' in x['lacks'][0], x


@test
def the_direction_rule():
    def st(*a):
        return r.varies(*a)['state']
    assert r.varies(0.4, 1e-4, 0.1, 1e-4) == dict(state='holds', larger='A', A=0.4, C=0.1)
    assert r.varies(0.1, 1e-4, 0.4, 1e-4)['larger'] == 'C' and st(0.1, 1e-4, 0.4, 1e-4) == 'holds'
    assert st(0.4, 1e-4, 0.2, 1e-4) == 'holds' and st(0.4, 1e-4, np.nextafter(0.2, 1), 1e-4) == 'fails'
    assert st(0.01, 0.5, 0.1, 1e-4) == 'fails'          # the larger is a floor: its split is not above it
    assert st(0.4, 1e-4, 0.01, 0.3) == 'fails'          # the smaller's split below its floor counts as the floor
    assert r.varies(None, 1e-4, 0.1, None) == dict(state='not judged', lacks=["A's split", "C's floor"])


@test
def the_spread_and_the_quarter():
    sp, sd, fl = dict(A=0.4, C=0.1), dict(A=0.4, C=0.2), dict(A=1e-4, C=1e-4)
    assert r.spreads(sp, sd, fl)['state'] == 'holds' and r.spreads(sp, with_(sd, 'A', 0.39), fl)['state'] == 'fails'
    assert r.spreads(dict(A=0.4, C=1e-5), with_(sd, 'C', 1e-4), fl)['state'] == 'fails'    # not above the floor
    assert r.spreads(sp, with_(sd, 'C', None), fl) == dict(state='not judged', lacks=["C's spread"])
    q = r.quarters
    assert q(0.4, 1e-4, 0.1, 1e-4)['ratio'] == 4.0 and q(0.4, 1e-4, 0.1, 1e-4)['state'] == 'holds'
    assert q(0.4375, 1e-4, 0.125, 1e-4)['state'] == 'holds' and q(0.5625, 1e-4, 0.125, 1e-4)['state'] == 'holds'
    assert q(np.nextafter(0.4375, 0), 1e-4, 0.125, 1e-4)['state'] == 'fails'
    assert q(np.nextafter(0.5625, 1), 1e-4, 0.125, 1e-4)['state'] == 'fails'
    assert q(4e-5, 1e-4, 1e-5, 1e-6)['state'] == 'fails' and q(0.4, 1e-4, 0.0, 0.0)['ratio'] == math.inf
    assert q(0.4, None, 0.1, 1e-4) == dict(state='not judged', lacks=["A's floor"])


@test
def the_fifth_row():
    c = r.changes
    assert c(dict(A=(0.4, 0.41, 1e-4, 1e-4), B=None, C=(0.1, 0.1, 1e-4, 1e-4)))['met'] == ['A']
    x = c(dict(A=(0.4, 0.4 + 5e-5, 1e-4, 1e-4), B=None, C=(0.1, 0.1, 1e-4, 1e-4)))
    assert x['state'] == 'not judged' and x['lacks'] == ["B's comparison"], x
    assert c(dict(A=(0.4, 0.40015, 1e-4, 2e-4), B=(0.1, 0.1, 1e-4, 1e-4), C=(0.1, 0.1, 1e-4, 1e-4)))['state'] == 'fails'
    assert c(dict(A=(0.4, 0.4003, 1e-4, 2e-4), B=None, C=None))['state'] == 'holds'
    omega = {V: rec_of(0.41 if V == 'A' else 0.1)['read'] for V in r.VARIANTS}
    rd = world(omega=omega)
    assert rd['rows'][5]['state'] == 'holds' and rd['rows'][5]['met'] == ['A'] and rd['comparisons']['A'] == (
        0.4, 0.41, FL, FL), rd['rows'][5]
    rd = world(omega=omega, check=dict(A=False, B=True, C=True))
    assert rd['rows'][5]['state'] == 'not judged' and rd['rows'][5]['lacks'] == ["A's comparison"], rd['rows'][5]
    assert rd['comparisons']['A'] is None
    assert world(omega={V: rec_of(0.4 if V == 'A' else 0.1)['read'] for V in r.VARIANTS})['rows'][5]['state'] == 'fails'
    rd = world(omega=with_(omega, 'C', rec_of(0.1, line='refused')['read']), check=dict(A=False, B=True, C=True))
    assert rd['rows'][5]['state'] == 'not judged' and rd['rows'][5]['lacks'] == ["A's comparison", "C's comparison"]


@test
def rows_three_to_nine_and_what_returns():
    rd = world()
    assert states(rd) == {3: 'holds', 4: 'holds', 5: 'not judged', 6: 'does not hold', 7: 'does not hold',
                          8: 'does not hold', 9: 'holds'}, states(rd)
    assert rd['outcome'] == 'the ninth row holds: the complete record and a proposed registration return to #512'
    assert rd['returns'] == [] and rd['rows'][4]['ratio'] == 4.0
    assert rd['floors_m820']['A'][1] == FL == rd['floors']['A'][1]
    rd = world([('A', 4, rec_of(1.2))])
    assert states(rd)[6] == 'holds' and rd['rows'][6]['variants']['A'] == ['a split above b_g at h0/4'], rd['rows'][6]
    assert 'A at h0/4: a split of 1.2 b_g' in rd['rows'][9]['missing'] and rd['returns'] == [6]
    assert rd['outcome'] == 'rows 6 hold: the diagnostic returns to #512'
    assert states(world([('B', 16, rec_of(0.1 / 256, line='refused'))]))[7] == 'does not hold'
    assert states(world([('C', 2, rec_of(0.1 / 4, line='refused'))])) == states(world())
    rd = world([('C', 16, rec_of(0.1 / 256, line='refused'))])
    assert states(rd)[7] == 'holds' and rd['returns'] == [7]
    assert rd['rows'][7]['prescribed']['C']['refused'] == ['h0/16: admission: planted refusal']
    assert 'the prescribed read C: refused under the candidate' in rd['rows'][9]['missing']
    rd = world([('A', 8, rec_of(0.4 / 64, line='incomplete'))])
    assert rd['rows'][7]['prescribed']['A']['incomplete'] == ["h0/8: the floor's refit: planted"]
    assert rd['returns'] == [7]
    arms = {V: dict(candidate=dict(judged=True, red=V != 'A')) for V in r.VARIANTS}
    rd = world(arms=arms)
    assert rd['returns'] == [8] and rd['rows'][8]['reads']['A']['not_red']
    assert not rd['rows'][8]['reads']['C']['not_red']
    rd = world([('A', 1, rec_of(0.4, line='refused'))], arms=arms)
    assert states(rd)[8] == 'does not hold' and rd['returns'] == [7] and states(rd)[3] == 'not judged'
    rd = world(arms=with_({V: dict(candidate=dict(judged=True, red=True)) for V in r.VARIANTS}, 'C',
                          dict(candidate=dict(judged=False, red=False))))
    assert states(rd)[9] == 'not read' and rd['rows'][9]['missing'] == ["the candidate's arm at C: not judged"]
    assert rd['outcome'] == ('none of rows 6 to 8 holds and the ninth is not read: what is missing is reported and '
                             'returns to #512') and rd['returns'] == []
    rd = world([('B', 32, rec_of(0.002)), ('B', 8, rec_of(0.004))])
    assert rd['rows'][6]['variants']['B'] == ['its fall fails'] and rd['rows'][6]['falls']['B']['state'] == 'fails'
    rd = world([('A', 32, rec_of(None))])
    assert rd['rows'][6]['variants']['A'] == ['its fall not judged'] and states(rd)[3] == 'not judged'
    assert rd['rows'][3]['lacks'] == ['the fall of A: the split at h0/32 measured']
    assert 'A at h0/32: not measured' in rd['rows'][9]['missing']
    rd = world([('B', 1, rec_of(0.1, floor=0.2))])
    assert rd['rows'][4]['state'] == 'fails' and rd['rows'][4]['ratio'] == 4.0
    rd = world([('C', 1, rec_of(0.1, spread=0.05))])
    assert states(rd)[3] == 'fails' and rd['rows'][3]['spreads']['state'] == 'fails'
    rd = world([('A', 1, rec_of(None, disposition='incomplete'))])
    assert states(rd)[4] == 'not judged'
    assert rd['rows'][7]['prescribed']['A']['incomplete'] == ['h0/1: incomplete, planted']


# ---- B, the scale and the energy -------------------------------------------------------------------------------------
@test
def B_halves_delta_in_its_own_task_alone_and_restores_it_whatever_happens():
    seen, keep = [], r.mb.DELTA

    def fake(spec, res):
        seen.append((spec['variant'], r.mb.DELTA))
        if spec.get('boom'):
            raise ValueError('planted')
        return dict(disposition='incomplete', stage='planted', why='planted')
    with tempfile.TemporaryDirectory() as out, planted(r, '_task', fake):
        os.makedirs(os.path.join(out, 'tasks'))
        for V in ('B', 'A', 'C'):
            d = r.task(dict(variant=V, f=1, sv=SMALL, outdir=out))
            s = r.read_held(os.path.join(out, d['file']), d['sha'])
            assert r.mb.DELTA == keep and s['delta'] == (keep / 2 if V == 'B' else keep), (V, s)
        assert raises(ValueError, r.task, dict(variant='B', f=2, sv=SMALL, outdir=out, boom=True))
    assert r.mb.DELTA == keep and seen == [('B', keep / 2), ('A', keep), ('C', keep), ('B', keep / 2)], seen


@test
def each_variants_scale_is_pair_runs_and_its_energy_the_largest_start():
    dirs = toy(7).dirs
    for d in (r.mb.DELTA, r.mb.DELTA / 2):
        with planted(r.mb, 'DELTA', d):
            _, sc = r.mb.pair_runs(PT.S, PT.c0, PT.lam, dirs[:1], SV['h0'], 2, 1, SV['cbar'])
            assert r.pair_scale(PT.c0, PT.lam) == sc
        e = r.variant_energy(PT.S, PT.c0, PT.lam, dirs, sc)
        w = np.sqrt(PT.lam)
        H = max(float(PT.S.D.energy(PT.c0 + s * sc * dc, 1j * w * PT.c0 + s * sc * dv_)) for dc, dv_ in dirs
                for s in (1.0, -1.0))
        assert e['H0'] == H and (e['h0'], e['cbar'], e['wbar']) == tuple(r.mb.step5(PT.S, H)), e


# ---- the whole path --------------------------------------------------------------------------------------------------
@test
def the_whole_path_inline_on_the_toy():
    with inline_main() as (code, text, folder):
        assert code == 0, text[-2000:]
        logged = hashes_logged(folder)
        names = sorted(os.path.relpath(os.path.join(d, x), folder) for d, _, xs in os.walk(folder) for x in xs)
        want = sorted(['directions_A.json', 'directions_B.json', 'directions_C.json', 'reference.npz', 'reference.json',
                       'redemod.json', 'scores.json', 'result.json', 'run.out']
                      + [f'{k}/{V}_f{f}.{e}' for k, e in (('tasks', 'json'), ('arrays', 'npz')) for V in r.VARIANTS
                         for f in r.STEPS])
        assert names == want, set(names) ^ set(want)
        assert sorted(logged) == sorted(set(want) - {'run.out'}), set(logged) ^ (set(want) - {'run.out'})
        assert all(r.sha_file(os.path.join(folder, k)) == v for k, v in logged.items())
        assert 'a rehearsal on the toy point' in text and 'the run at C3' not in text
        res, ref, red = load(folder, 'result.json'), load(folder, 'reference.json'), load(folder, 'redemod.json')
        assert res['check'] == dict(A=True, B=True, C=True) and red['check'] == res['check']
        assert ref['m820'] == dict(H0=SV['H0'], h0=SV['h0'], cbar=SV['cbar'], wbar=SV['wbar'])
        v = ref['variants']
        assert v['B']['scale'] == v['A']['scale'] / 2 and v['B']['delta'] == 5e-6 and v['A']['delta'] == v['C']['delta']
        with np.load(os.path.join(folder, 'reference.npz')) as z:
            lam = float(z['lam'])
            assert np.array_equal(z['c0'], PT.c0) and np.array_equal(z['P'], PT.P) and float(z['spacing']) == SV['h0']
        assert ref['state_sha'] == r.state_sha(PT.c0, PT.lam) and ref['P_sha'] == r.array_sha(PT.P)
        m = len(PT.c0)
        for V in r.VARIANTS:
            for f in r.STEPS:
                s = load(folder, f'tasks/{V}_f{f}.json')
                assert (s['steps'], s['every'], s['h'], s['disposition']) == (40 * f, f, SV['h0'] / f, 'read'), s
                assert s['scale'] == v[V]['scale'] and s['delta'] == v[V]['delta'] and ('arm' in s) == (f == 1)
                with np.load(os.path.join(folder, s['arrays']['file'])) as z:
                    assert z['half_c'].shape == (3, m, 41) and int(z['pairs']) == 3 and float(z['scale']) == s['scale']
                    assert ('pos_c' in z.files) == (f == 1)
                assert len(s['read']['fit']['nu']) == s['read']['fit']['rank'] and 'nu' in s['read']['floor_fit']
                e = red['steps'][V][str(f)]
                assert e['held'] and e['exact'] and ('arm_exact' in e) == (f == 1), e
                assert e['omega']['rotation'] == math.sqrt(lam) and 'fit' in e['omega']
                assert all('krein' not in L for L in e['omega']['lines'].values())
            assert red['steps'][V]['1']['arm_exact']
        assert set(load(folder, 'scores.json')) == set(r.VARIANTS) and res['readings']['outcome'] in text


@test
def the_reference_first_then_the_tasks_longest_first_each_saving_its_arrays_before_any_fit():
    ev = []
    real = dict(ref=r.reference_job, task=r._task, save=r.save_arrays, fit=r.rc.Fit)

    def ref_(spec):
        ev.append(('reference',))
        return real['ref'](spec)

    def task_(spec, res):
        out = spec['outdir']
        assert all(os.path.exists(os.path.join(out, k)) for k in ('directions_A.json', 'directions_B.json',
                                                                  'directions_C.json', 'reference.npz')), 'too soon'
        ev.append(('task', spec['variant'], spec['f']))
        return real['task'](spec, res)

    def save_(path, *a, **k):
        ev.append(('save', os.path.basename(path)))
        return real['save'](path, *a, **k)

    def fit_(*a, **k):
        ev.append(('fit',))
        return real['fit'](*a, **k)
    with inline_main([(r, 'reference_job', ref_), (r, '_task', task_), (r, 'save_arrays', save_),
                      (r.rc, 'Fit', fit_)]) as (code, text, folder):
        assert code == 0, text[-2000:]
    assert ev[0] == ('reference',) and ev.count(('reference',)) == 1
    order = [x[1:] for x in ev if x[0] == 'task']
    assert order == [(V, f) for f in (32, 16, 8, 4, 2, 1) for V in r.VARIANTS], order
    cur, saved = None, set()
    for x in ev[1:]:
        if x[0] == 'task':
            cur = f'{x[1]}_f{x[2]}.npz'
        elif x[0] == 'save':
            assert x[1] == cur and cur not in saved, (x, cur)
            saved.add(cur)
        else:
            assert cur in saved, f'a fit before the arrays of {cur}'
    assert len(saved) == 18 and ev.count(('fit',)) > 18


@test
def the_saved_arrays_are_held_and_a_changed_one_fails_its_variants_check():
    with inline_main() as (code, text, folder):
        assert code == 0, text[-2000:]
        logged, rj = hashes_logged(folder), load(folder, 'reference.json')
        refd = dict(files={'reference.npz': logged['reference.npz']}, state=rj['state_sha'], P=rj['P_sha'])
        steps = {V: {f: r.read_held(os.path.join(folder, f'tasks/{V}_f{f}.json'), logged[f'tasks/{V}_f{f}.json'])
                     for f in r.STEPS} for V in r.VARIANTS}
        real_tf, orders = r.mb.to_frame, []

        def tf(runs, *a, **k):
            orders.append(all(x.flags.f_contiguous for (cp, vp), _ in runs for x in (cp, vp)))
            return real_tf(runs, *a, **k)
        with planted(r.mb, 'to_frame', tf):
            assert r.recheck(folder, steps, refd, SV, PT.targets)[1] == dict(A=True, B=True, C=True)
        assert orders == [True] * 3, orders           # the arm's replay at h0, on positive runs in pair_runs' order
        p = os.path.join(folder, 'arrays', 'A_f4.npz')
        with np.load(p) as z:
            a = {k: z[k].copy() for k in z.files}
        a['half_c'][0, 0, 1] += 1.0
        os.remove(p)
        with open(p, 'xb') as f:
            np.savez(f, **a)
        steps['C'][2]['observed'] = '0' * 64
        steps['B'][1]['arm']['observed'] = '0' * 64
        rechk, check = r.recheck(folder, steps, refd, SV, PT.targets)
        assert check == dict(A=False, B=False, C=False), check
        assert rechk['A'][4] == dict(disposition='read', held=False, why='the arrays differ from their SHA-256')
        assert rechk['C'][2]['exact'] is False and rechk['B'][1]['arm_exact'] is False and rechk['B'][1]['exact']
        with open(os.path.join(folder, 'reference.npz'), 'ab') as f:
            f.write(b'\0')
        assert raises(RuntimeError, r.recheck, folder, steps, refd, SV, PT.targets)


@test
def a_script_failure_stops_the_run_and_a_failed_fit_does_not():
    def boom(*a, **k):
        raise ValueError('planted failure')
    with inline_main([(r.mb, 'window_bound', boom)]) as (code, text, folder):
        assert code == 3 and 'the script failed, at ' in text, text[-1500:]
        fj = load(folder, 'failure.json')
        assert fj['at'] == dict(variant='A', f=32) and 'planted failure' in fj['error'], fj
        assert 'window_bound' in fj['traceback'], fj['traceback']
        assert not any(os.path.exists(os.path.join(folder, k)) for k in ('result.json', 'redemod.json', 'scores.json'))
    with inline_main([(r.rc, 'Fit', linalg)]) as (code, text, folder):
        assert code == 0, text[-1500:]
        for V in r.VARIANTS:
            for f in r.STEPS:
                s = load(folder, f'tasks/{V}_f{f}.json')
                assert s['disposition'] == 'read' and s['read'] == dict(complete=False, stage='fit',
                                                                        why='the fit: planted'), s
            assert load(folder, f'tasks/{V}_f1.json')['arm']['none'] == 'the unmutated fit failed'
        rd = load(folder, 'result.json')['readings']
        assert rd['returns'] == [6, 7]
        assert rd['rows']['7']['prescribed']['A']['incomplete'][0] == 'h0/1: the fit: planted'
    for name in ('stored_values', 'POOL'):           # the setup's failure, recorded as the script's
        with inline_main([(r, name, boom)]) as (code, text, folder):
            assert code == 3 and load(folder, 'failure.json')['at'] == 'the main process', (name, text[-800:])
            assert sorted(os.listdir(folder)) == ['arrays', 'failure.json', 'run.out', 'tasks'], os.listdir(folder)


@test
def the_run_is_refused_until_its_sha256_stands_in_the_devlog():
    me = r.sha_file(TARGET)

    class Reached(Exception):
        pass

    def reached():
        raise Reached()
    keep = r.stored_values, r.OUT, r.DEVLOG
    with tempfile.TemporaryDirectory() as tmp:
        log, out = os.path.join(tmp, 'DEVLOG.md'), os.path.join(tmp, 'out')
        with open(log, 'x', encoding='utf-8') as f:
            f.write('no hash here\n')
        assert not r.logged(me, log)
        r.stored_values, r.OUT, r.DEVLOG = reached, out, log
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = r.main(['--run'])
            assert code == 2 and "refused: this file's SHA-256" in buf.getvalue() and not os.path.exists(out)
            with open(log, 'a', encoding='utf-8') as f:
                f.write(f'the script {me}\n')
            assert r.logged(me, log)
            with contextlib.redirect_stdout(io.StringIO()):
                assert r.main(['--run']) == 3, 'a logged run did not reach the stored values'
                assert r.main(['--run', '--rehearse']) == 2 and r.main([]) == 2
            [run] = os.listdir(out)
            fj = load(out, run, 'failure.json')       # the tripwire, reached and recorded as the script's failure
            assert run.startswith('run_') and fj['at'] == 'the main process' and 'Reached' in fj['error'], (run, fj)
        finally:
            r.stored_values, r.OUT, r.DEVLOG = keep
    p = subprocess.run([sys.executable, '-B', TARGET, '--rehearse'], capture_output=True, text=True, timeout=300)
    assert p.returncode == 2 and 'refused' in p.stdout, p.stdout[-300:]


@test
def the_rehearsal_runs_on_the_toy_in_spawned_jobs():
    with tempfile.TemporaryDirectory() as tmp:
        p = subprocess.run([sys.executable, '-I', '-B', TARGET, '--rehearse'], capture_output=True, text=True,
                           timeout=900, env=dict(os.environ, TMPDIR=tmp))
        out = p.stdout
        assert p.returncode == 0, out[-1500:] + p.stderr[-1500:]
        assert 'a rehearsal on the toy point' in out and 'the run at C3' not in out
        assert out.splitlines()[0].endswith(f'; synthetic/tier1.py {r.sha_file(r.TIER1)}; '
                                            f'synthetic/rule_a/readcore_rule_a.py {r.sha_file(r.RULE_A)}'), out[:400]
        assert out.count('the saved arrays re-demodulated at the measured rotation reproduce every read exactly') == 3
        assert out.count(': read (') == 18 and '\nthe outcome: ' in out
        folder = re.search(r'^folder (.+)$', out, re.M).group(1)
        assert os.path.realpath(folder).startswith(os.path.realpath(tmp) + os.sep), folder
        logged = re.search(r'^run\.out ([0-9a-f]{64})$', out, re.M).group(1)
        assert r.sha_file(os.path.join(folder, 'run.out')) == logged


@test
def json_for_the_outputs_each_written_once_and_read_back_held():
    x = dict(a=np.float64(1.5), b=np.complex128(1 + 2j), c=np.array([[1, 2]]), d=math.inf, e=np.bool_(True),
             f=(np.int64(3),), g=1j, h=math.nan)
    assert r.jsonable(x) == dict(a=1.5, b=[1.0, 2.0], c=[[1, 2]], d='inf', e=True, f=[3], g=[0.0, 1.0], h='nan')
    json.dumps(r.jsonable(x), allow_nan=False)
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'x.json')
        sha = r.write_json(p, x)
        assert r.read_held(p, sha) == r.jsonable(x) and raises(FileExistsError, r.write_json, p, x)
        with open(p, 'a', encoding='utf-8') as f:
            f.write(' ')
        assert raises(RuntimeError, r.read_held, p, sha)


@test
def the_console_names_each_state():
    assert [r.arm_state(a) for a in (None, {}, dict(judged=False, red=False), dict(judged=True, red=None),
                                     dict(judged=True, red=True), dict(judged=True, red=False))] == [
        'not made', 'not made', 'not judged', 'incomplete', 'red', 'not red']
    s = dict(disposition='past C-bar', why='a run past C-bar: planted', evolution=dict(runs_finished=3))
    assert r.step_line('A', 4, s, B) == 'A h0/4: past C-bar, a run past C-bar: planted (3 runs finished)'
    s = dict(disposition='read', seconds=2.0, read=dict(complete=False, stage='fit', why='the fit: planted'))
    assert r.step_line('C', 1, s, B) == 'C h0/1: read incomplete: the fit: planted'
    s = dict(rec_of(0.5, 0.25), seconds=3.0)
    s['read']['lines']['m8.20'] = dict(complete=True, admitted=False, stage='admission', why='planted')
    line = r.step_line('B', 2, s, B)
    assert line == ("B h0/2: split 5.000e-01 b_g, spread 5.000e-01, mirror 0.000e+00, floor 0.25 (M8.20's "
                    "unavailable), m8.20: refused at its admission, candidate: admitted (3 s)"), line


SPAWNS = ('the_run_is_refused_until_its_sha256_stands_in_the_devlog', 'the_rehearsal_runs_on_the_toy_in_spawned_jobs')


def main():
    failed = []
    for t in TESTS:
        if failed and t.__name__ in SPAWNS:
            failed.append(t.__name__)
            print(f'SKIP  {t.__name__}: it starts the script in a process of its own, where member.member_state is '
                  'not replaced, and an earlier test failed', flush=True)
            continue
        try:
            t()
            print(f'PASS  {t.__name__}', flush=True)
        except Exception:
            failed.append(t.__name__)
            print(f'FAIL  {t.__name__}\n' + traceback.format_exc(limit=4), flush=True)
            if STOP:
                print(f'stopped at the first failure, {t.__name__}')
                return 1
    print(f'{len(TESTS) - len(failed)} of {len(TESTS)} passed' + (': FAILED ' + ', '.join(failed) if failed else ''))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
