#!/usr/bin/env python3
"""M8.20.1: question 2's diagnostic reads at C3, eps = 2, N = 16, by the choices DEVLOG entry 20 logged before any run
(2026-12-06T19:09:43Z). A diagnostic: no credit, it classifies nothing, and it is no finding on M8.20. C3 is continued
only as the read's step 1 does, to 2 through its frozen points at eps = 0.25, 0.5 and 1, solving each and reading none.

Entry 20, paragraph by paragraph, and where each choice is made here:
- The state and the runs. step1: member.member_state, after guard.require_record, as driver.read_member runs it, its
  record held within member.HOLD_REL by member_state itself. reference_job: one step 1 alone, in a job of its own,
  before any task, its state's SHA-256 over c and lam (state_sha) and P's (array_sha), and c0, lam, P, the spacing and
  the arrays' layout saved once (reference.npz, reference.json). task: its own step 1, its state and then its P held to
  the reference's by their SHA-256 before anything else, or nothing else runs and what missed is reported. Before its
  evolution, as driver.read_state checks them: control 1 at the point within qcontrols.QREG's cubic_tol, and
  dry.check_coverage on the frozen block's charges run. evolve: member.pair_runs one direction at a time, from
  z0 = (c0, i omega c0), under timearm.strang with the FFT cubic, guarded at M8.20's C-bar, at h0/f for f in STEPS, n0 f
  steps observed every f, n0 = 2690 = ceil(duration / h0) (stored_values); each finished pair kept as it comes, and at a
  run past C-bar (timearm.Ceiling) the step stops, the runs that finished reported and no pair claimed that did not
  finish. Each step is a task of its own, from z0.
- The variants. directions_A: M8.20's three saved directions, from its fixed.json (fixed_directions). B: the same at
  delta/2, member.DELTA halved in B's tasks alone (task). directions_C: member.directions on the triple's indices,
  k = 3, the largest group's size, with guard.member_rng(DEV_SEED, 'directions', 'R4', 16, 'C3', 2.0, 0), after
  guard.require_seed accepts DEV_SEED outside the registered run, drawn once in reference_job from its state.
  write_directions: each variant's written once, in fixed.json's form, with its SHA-256, before any task;
  read_directions holds a task's to it. variant_energy: each variant's H(0), with the h0, C-bar and w-bar member.step5
  gives it, reported beside M8.20's, which every variant runs at.
- The read. read_one: member.to_frame at the measured rotation, projected by P (in task); readcore.Fit at the spacing
  h0, its rank, singular values, mode fractions and every eigenvalue nu = log(mu)/h0 (describe); the fit on the first
  nine tenths of the observations that the floor's refit makes, cut as readcore.floor cuts them (cut_of), at every
  read; each made once and kept (Fits); then under each line (LINES) the admission and, where it admits, the floor's
  refit (line_read), readcore.floor itself on the fit kept (Fits.served): M8.20's readcore, and the candidate's
  synthetic/rule_a/readcore_rule_a.py. A refusal is a result, with its stage and message; a fit that fails
  (numpy.linalg.LinAlgError) leaves the read incomplete, named at its stage, and is not made again; a step not evolved
  leaves it incomplete too; neither stops another step or line. No other exception is caught: main records it as the
  script's failure, never as a refusal or a result. Kept beside (task): the rotations measured, the window's bound
  (member.window_bound) and controls 1 and 7 on the runs (driver.worst_of, driver.charge_changes), as
  driver.read_state computes them. No Verlet cross-check and no excitation.
- The triple's measures. measures: of readcore.Fit.admitted's eigenvalues, the triple measured only where they are
  exactly six, three on each side of the imaginary axis, by synthetic/tier1.py's triple() (tier1_triple): its split
  (the largest |Im nu|), spread and mirror in b_g, with the rest it reports; otherwise every one reported. floor_of: the
  candidate's floor's refit in b_g, available only where finite and nonnegative, unavailable, never zero, where the
  candidate's admission or that refit refuses or is incomplete; M8.20's beside it where its refit admits (m820_floor).
- The broken pair's arm. arm_lines: at h0, the positive runs alone by member.to_frame with broken=True, its two fits
  made once and kept (Fits); under each line, M8.20's is driver.arm_judgment itself, the candidate's the same with its
  admission and floor (arm_candidate), each on the fits kept (Fits.served); not judged and not red where the unmutated
  read does not admit at h0 under that line; incomplete, neither red nor not red, where a fit it needs failed. Every
  eigenvalue its fits find is kept.
- (R1) to (R3). ladder_point: a point record as driver.read_state builds one, score.LADDER's steps in order under one
  line, ending at a run past C-bar or a refusal; score_ladder passes it to score.score_point with loader.reference and
  h0 apart only where it is complete or so ended, and otherwise names why it is not scored. Reported, unscored.
- The half differences, saved. save_arrays: each finished pair's lab-frame (c+ - c-)/2, (v+ - v-)/2, (c+ + c-)/2 and
  (v+ + v-)/2, as to_frame forms them, with the pairs' scale, and at h0 c+ and v+, written by each task before any fit,
  with its SHA-256 in the task's record. recheck: after every task, each read back and held to its SHA-256, and put
  back in the memory order of the runs member.pair_runs returns (as_run); reframe, to_frame's own arithmetic on the
  saved arrays with the reference's c0, lam and P, at the measured rotation must reproduce each read's projected
  observations exactly, by their SHA-256, and to_frame with broken=True at h0 the arm's; then reframe at the
  continuum's omega (to_frame's other mode), read by read_one, at every step a read was made.
- What is read. fall, varies, spreads, quarters, changes and readings: rows three to nine of entry 15's table on these
  measures, by entry 20's thresholds, each of rows three to five holding, failing or not judged with what it lacks; the
  sixth to the eighth each return the diagnostic to #512; the ninth read only where its four conditions are established,
  and otherwise, none of the sixth to the eighth holding, what is missing reported and returned to #512. The split
  against M8.20's 0.133 b_g, M8.20's line throughout and (R1) to (R3) reported, not read.
- What runs. main: the stored values; the reference job alone; then the 18 tasks on JOBS single-thread jobs, each in
  a fresh process, the longest first; then recheck, the scores and the readings; this file's SHA-256 and every
  output's logged. Any failure after the run's folder is made, the stored values' and the jobs' among them, is
  recorded as the script's (failure.json).

Usage:
  python3 -I -B -u reads.py --run        at C3; refused unless this file's SHA-256 stands in M8.20.1's DEVLOG.md
  python3 -I -B -u reads.py --rehearse   the same path on toy_point, a stand-in that continues no member, with
                                         stand-in directions drawn from REHEARSAL_SEED; it writes a temporary folder
A run writes out/run_<its UTC start>/ beside this file, each output created once."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS',
           'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import ast  # noqa: E402
import concurrent.futures as cf  # noqa: E402
import contextlib  # noqa: E402
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from types import SimpleNamespace  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)                                   # M8.20.1's folder
M820 = os.path.normpath(os.path.join(TASK, '..', 'm8-20'))     # M8.20's, read only
DEVLOG = os.path.join(TASK, 'DEVLOG.md')
TIER1 = os.path.join(TASK, 'synthetic', 'tier1.py')
RULE_A = os.path.join(TASK, 'synthetic', 'rule_a', 'readcore_rule_a.py')
OUT = os.path.join(HERE, 'out')
if M820 not in sys.path:
    sys.path.insert(0, M820)
import member as mb  # noqa: E402  (the read's member path; it puts the prototype and the pinned instrument on the path)
import readcore as rc  # noqa: E402
import loader as ld  # noqa: E402
import timearm as ta  # noqa: E402
import driver as dv  # noqa: E402
import score  # noqa: E402
import guard  # noqa: E402
import dry  # noqa: E402
import qcontrols as qc  # noqa: E402
from instrument import functional as fn, linear as ln  # noqa: E402

STEM, SLOT, N, EPS = 'C3', 'R4', 16, 2.0
READ = 'C3_eps2_N16'               # M8.20's record of its read at the point
STEPS = (1, 2, 4, 8, 16, 32)       # h0/f
VARIANTS = ('A', 'B', 'C')         # question 2's order
HALVED = 'B'                       # the variant at delta/2
PRESCRIBED = ('A', 'C')            # the prescribed reads, at score.LADDER's steps
DEV_SEED = 7302222                 # variant C's development seed, used by no other run or test
REHEARSAL_SEED = 7306061           # the rehearsal's stand-in directions, used by no other run or test
JOBS = 4                           # single-thread jobs, on the four performance cores
SIX = 6                            # the triple's eigenvalues, three on each side of the imaginary axis
FALL_FINEST = 1e-3                 # b_g: a finest displacement below it holds the fall
FALL_FACTOR = 8.0                  # or the split at h0/8 at least this many times it
SEED_FACTOR = 2.0                  # the direction rule: the larger at least twice the smaller
FLOOR_TENTH = score.FLOOR_TENTH    # the fall is judged where the floor at h0/32 is at most a tenth of b_g
QUARTER = score.RATIO              # A's split over B's at h0, the band (R1) reads as a fourfold change
LAYOUT = {
    'reference.npz': {'c0': "the carrier c0, complex128 [m]", 'lam': 'lambda, a float64 scalar',
                      'P': "the projection P (member.omega_complement), float64 [4m, 4m]",
                      'spacing': "the observations' spacing, h0, a float64 scalar"},
    'arrays/<variant>_f<f>.npz': {
        'half_c': '(c+ - c-)/2, complex128 [pair, coefficient, observation]', 'half_v': '(v+ - v-)/2, the same',
        'mean_c': '(c+ + c-)/2, the same', 'mean_v': '(v+ + v-)/2, the same',
        'scale': "the pairs' scale, member.DELTA (||c0||^2 + omega^2 ||c0||^2)^(1/2), a float64 scalar",
        'pairs': 'the number of finished pairs kept, an int64 scalar', 'pos_c': 'at h0 only: c+, the same',
        'pos_v': 'at h0 only: v+, the same'},
    'pairs': "each finished pair in its direction's order; the observations h0 apart, the start the first"}


def load_rule_a():
    """The candidate's line: synthetic/rule_a/readcore_rule_a.py, a module of its own beside readcore."""
    spec = importlib.util.spec_from_file_location('readcore_rule_a', RULE_A)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ra = load_rule_a()
LINES = (('m8.20', rc), ('candidate', ra))


def tier1_triple():
    """synthetic/tier1.py's triple(), the measures entry 20 reads: the function's own source, taken from the file and
    run with the three names it reads (numpy, itertools and readcore), so that tier1's module code, its path and its
    imports, does not run here."""
    with open(TIER1, encoding='utf-8') as f:
        tree = ast.parse(f.read(), TIER1)
    node = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'triple']
    if len(node) != 1:
        raise RuntimeError(f'{TIER1}: {len(node)} functions named triple')
    ns = dict(np=np, itertools=itertools, rc=rc)
    exec(compile(ast.Module(body=node, type_ignores=[]), TIER1, 'exec'), ns)
    return ns['triple']


TRIPLE = tier1_triple()


# ---- what the records give ------------------------------------------------------------------------------------------
def stored_values():
    """Every value taken from a record, none computed but the step counts: M8.20's h0, C-bar, w-bar, H(0), duration,
    steps and directions' count at the point (fixed.json), held to the frozen block's member; the rotations its read
    measured at h0 (reports.json); the |Im| its admission refused (point.json, to the three figures its reason states);
    the stored triple (loader.reference), its centre, class and size, with b_g = readcore.tolerance of its leading
    order, as driver.targets_of forms it. n0 = ceil(duration / h0), which must give fixed.json's steps on
    score.LADDER."""
    base = os.path.join(M820, 'record', 'reads', READ)
    with open(os.path.join(base, 'fixed.json'), encoding='utf-8') as f:
        fx = json.load(f)
    with open(os.path.join(base, 'reports.json'), encoding='utf-8') as f:
        rp = json.load(f)
    with open(os.path.join(base, 'point.json'), encoding='utf-8') as f:
        refused = re.search(r'an eigenvalue ([0-9.]+e[-+][0-9]+) off the real axis', f.read())
    if refused is None:
        raise ld.Refused("point.json: no eigenvalue refused off the real axis")
    F = guard.frozen()
    member = [m for m in F['members'] if (m['member'], m['N'], m['eps']) == (STEM, N, EPS)]
    if (len(member) != 1 or member[0]['slot'] != SLOT or member[0]['duration'] != fx['duration']
            or member[0]['k'] != fx['k']):
        raise ld.Refused("fixed.json's duration or directions are not the frozen block's member")
    stored = ld.load(STEM, N, EPS)
    ld.check(stored, STEM, N, EPS)
    guard.require_record(F, stored)
    ref = ld.reference(stored)
    g = ref['groups']
    if len(g) != 1 or g[0]['cls'] != 'real' or g[0]['size'] != 3:
        raise ld.Refused('the point: one stored slow group, a real triple, expected')
    h0, duration = float(fx['h0']), float(fx['duration'])
    n0 = int(math.ceil(duration / h0))
    if ([n0 * f for f in score.LADDER] != fx['steps'] or fx['every'] != list(score.LADDER)
            or len(fx['directions']) != fx['k']):
        raise ld.Refused("fixed.json's steps are not n0 f on (R1)'s ladder")
    b = rc.tolerance(complex(*g[0]['lead']))
    im = float(refused.group(1))
    return dict(h0=h0, cbar=float(fx['cbar']), wbar=float(fx['wbar']), H0=float(fx['H0']), duration=duration, n0=n0,
                k=int(fx['k']), rot820=[float(x) for x in rp['rotation']['1']], im820=im, split820=im / b, b=b,
                centre=complex(*g[0]['stored']), gamma=float(g[0]['stored'][0]), lam_stored=float(stored.lam),
                fixed=os.path.join(base, 'fixed.json'))


def fixed_directions(path):
    """The directions a fixed.json holds, as driver.read_state wrote them: each [position part, velocity part], each
    part the coefficients in the instrument's basis as [real part, imaginary part], normalized as the read's step 3
    normalizes them, before their scale (driver.DIRECTIONS_FORM). Python's floats read back exactly."""
    with open(path, encoding='utf-8') as f:
        fx = json.load(f)
    if fx.get('directions_form') != dv.DIRECTIONS_FORM:
        raise ld.Refused(f"{path}: its directions are not in the read's form")
    return [(np.array([complex(*z) for z in dc]), np.array([complex(*z) for z in dvv])) for dc, dvv in fx['directions']]


def write_directions(path, variant, dirs, delta, source):
    """A variant's directions, written once in fixed.json's form, with its delta and where they came from: the file's
    SHA-256."""
    return write_json(path, dict(variant=variant, delta=delta, source=source, k=len(dirs),
                                 directions=[[dc, dvv] for dc, dvv in dirs], directions_form=dv.DIRECTIONS_FORM))


def read_directions(path, sha):
    """A task's variant's directions, held to the SHA-256 written before any task: (directions, None) or (None, why)."""
    got = sha_file(path)
    if got != sha:
        return None, f'the directions {os.path.basename(path)}: SHA-256 {got}, not the {sha} written before the tasks'
    return fixed_directions(path), None


# ---- step 1 and the point -------------------------------------------------------------------------------------------
def step1(mode, sv):
    """Step 1 as driver.read_member runs it: the stored record held to the frozen block's SHA-256
    (guard.require_record), then member.member_state, which continues C3 from M8.16.1's seed through its frozen points
    and holds its record within HOLD_REL. Returns (point, None) or (None, the failed field and why). The rehearsal's is
    toy_point, and continues nothing."""
    F = guard.frozen()
    if mode == 'rehearse':
        return toy_point(sv, F), None
    stored = ld.load(STEM, N, EPS)
    guard.require_record(F, stored)
    st = mb.member_state(STEM, N, EPS)
    if not st['ok']:
        return None, dict(field=st['field'], why=st['why'], seed=st.get('seed'), solved=st.get('solved'))
    return point_of(st['S'], st['c'], st['lam'], st['rec'], ld.reference(st['stored']), F,
                    dict(seed=st['seed'], solved=st['solved'])), None


def point_of(S, c0, lam, rec, ref, F, info):
    """What a task reads at the point: the slot S, the state c0 at lam, its record and the read's P, the stored
    reference and the read's targets (driver.targets_of), the frozen block F, and step 1's report."""
    return SimpleNamespace(S=S, c0=np.asarray(c0, np.complex128), lam=float(lam), rec=rec, P=mb.omega_complement(rec),
                           ref=ref, targets=dv.targets_of(ref, rec['r']), F=F, step1=info)


def dcubic(F, c, sigma):
    """The cubic's derivative at c as a real 2m x 2m matrix on (Re, Im), for the toy's record: column j is
    DF(c)[sigma e_j]/sigma, with DF(c)[d] = (F(c + d) - F(c - d))/2 - F(d), exact for F homogeneous of degree three."""
    m = len(c)
    D = np.empty((2 * m, 2 * m))
    for j in range(2 * m):
        d = np.zeros(m, complex)
        d[j % m] = sigma if j < m else 1j * sigma
        D[:, j] = fn.to_real((F(c + d) - F(c - d)) / 2 - F(d)) / sigma
    return D


class ToyDiagnostics:
    """timearm.Diagnostics's calls on the toy: its energy, and its one charge, the phase, with its generator's norm."""

    def __init__(self, e, quartic):
        self.e, self.quartic = e, quartic
        self.D = {'phase': fn.real_of_linear(1j * np.eye(len(e)))}
        self.norms = {k: float(np.linalg.norm(Dk, 2)) for k, Dk in self.D.items()}

    def energy(self, c, v):
        return 0.5 * np.vdot(v, v).real + 0.5 * np.sum(self.e * np.abs(c) ** 2) + self.quartic(c)

    def charges(self, c, v):
        q, p = fn.to_real(c), fn.to_real(v)
        return {k: float(p @ D @ q) for k, D in self.D.items()}


def toy_point(sv, F, a=1.0, kappa=1.0, fast=(3, 3)):
    """A stand-in for the rehearsal and the tests, with no member in it (jacobian.py's toy). A carrier mode s and three
    spectator modes k at the level 3, and modes at the levels n(n+2), n in `fast`, which the cubic leaves alone; the
    cubic F = dV/d(conj c) of the quartic V = kappa/2 |c_s|^4 + alpha |c_s|^2 sum |c_k|^2 + beta/2 (conj(c_s)^2 sum
    c_k^2 + c.c.), and the standing wave c0 = a on the carrier, at lam = 3 + kappa a^2. With alpha = kappa each
    spectator is resonant, and beta a^2 = gamma (gamma^2 + 4 lam)^(1/2) puts its parametric pair at +/- gamma, the
    stored triple's real part: the quartic's rotations of the spectators carry the three into each other, and so does
    the splitting, so the triple is exact. The carrier's phase makes the kernel, one chain of length two. Its record is
    the instrument's, as member.linear_record builds one; its slot carries what the read's calls take, its FFT cubic and
    its exact cubic both F, so control 1 reads zero, and the phase its one charge. The stored values, M8.20's h0, C-bar
    and duration and the triple's b_g, stay the stored ones."""
    gamma = sv['gamma']
    e = np.array([3.0, 3.0, 3.0, 3.0] + [float(n * (n + 2)) for n in fast])
    m = len(e)
    lam = 3.0 + kappa * a * a
    alpha, beta = kappa, gamma * math.sqrt(gamma ** 2 + 4 * lam) / (a * a)

    def F_(c):
        s, k = c[0], c[1:4]
        out = np.zeros_like(c)
        out[0] = kappa * abs(s) ** 2 * s + alpha * np.sum(np.abs(k) ** 2) * s + beta * np.sum(k ** 2) * np.conj(s)
        out[1:4] = alpha * abs(s) ** 2 * k + beta * s ** 2 * np.conj(k)
        return out

    def quartic(c):
        s, k = c[0], c[1:4]
        V = (0.5 * kappa * abs(s) ** 4 + alpha * abs(s) ** 2 * np.sum(np.abs(k) ** 2)
             + beta * (np.conj(s) ** 2 * np.sum(k ** 2)).real)
        return 0.5 * V
    c0 = np.zeros(m, complex)
    c0[0] = a
    L = np.diag(np.concatenate([e - lam, e - lam])) + dcubic(F_, c0, a)
    A, Bm, W = ln.first_order(L, math.sqrt(lam))
    margin = ln.margin(np.linalg.norm(A, 2), float(np.vdot(c0, c0).real))
    sym = [np.concatenate([fn.to_real(1j * c0), np.zeros(2 * m)])]
    r = ln.record(A, Bm, W, L, margin, symmetry=sym)
    S = SimpleNamespace(name=SLOT, N=N, e=e, B=SimpleNamespace(m=m, r=4), X=SimpleNamespace(cubic=F_, quartic=quartic),
                        Fn=SimpleNamespace(cubic=F_), D=ToyDiagnostics(e, quartic), lam0=3.0, low=e == 3.0)
    ref = ld.reference(ld.load(STEM, N, EPS))
    pt = point_of(S, c0, lam, dict(r=r, L=L, A=A, B=Bm, W=W, margin=margin), ref, F, None)
    slow = dv.record_groups(r)
    if len(slow) != 1 or slow[0]['cls'] != 'real' or slow[0]['size'] != 3 or r['V0'].shape[1] != 2:
        raise RuntimeError(f'the toy: {len(slow)} slow groups and a kernel of dimension {r["V0"].shape[1]}')
    pt.step1 = dict(toy=dict(levels=e.tolist(), a=a, kappa=kappa, alpha=alpha, beta=beta, lam=lam,
                             kernel=int(r['V0'].shape[1]), triple=r['lam'][slow[0]['idx']]))
    return pt


def array_sha(a):
    """A SHA-256 over an array's dtype, shape and bytes in C order, as given: a scalar's shape is (), and an array's
    memory order does not change it."""
    a = np.asarray(a)
    h = hashlib.sha256(f'{a.dtype.str}{a.shape}'.encode())
    h.update(a.tobytes(order='C'))
    return h.hexdigest()


def arrays_sha(arrs):
    """A SHA-256 over a list of arrays, each as array_sha takes it, in order."""
    return hashlib.sha256(''.join(array_sha(a) for a in arrs).encode()).hexdigest()


def state_sha(c0, lam):
    """The state's SHA-256, over c and lam, as member.member_state returns them and member.pair_runs takes them."""
    return arrays_sha([np.asarray(c0, np.complex128), np.asarray(float(lam), np.float64)])


def pair_scale(c0, lam):
    """The pairs' scale, as member.pair_runs and driver.read_state compute it, at the member.DELTA in force."""
    w = np.sqrt(lam)
    return mb.DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)


def variant_energy(S, c0, lam, dirs, scale):
    """A variant's H(0), the largest energy of its runs' starts as driver.read_state builds them, with the h0, C-bar and
    w-bar member.step5, the design's section 5, gives it: reported, not used."""
    w = np.sqrt(lam)
    starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dvv) for dc, dvv in dirs for s in (1.0, -1.0)]
    H0 = max(float(S.D.energy(c, v)) for c, v in starts)
    h0, cbar, wbar = mb.step5(S, H0)
    return dict(H0=H0, h0=h0, cbar=cbar, wbar=wbar)


# ---- the reference: one step 1 alone, and the directions -------------------------------------------------------------
def drawn(seed, draw):
    """The generator member.directions draws from, guard.member_rng at the point for a seed and a draw, and its name."""
    return (guard.member_rng(seed, 'directions', SLOT, N, STEM, EPS, draw),
            f"member.directions, guard.member_rng({seed}, 'directions', '{SLOT}', {N}, '{STEM}', {EPS}, {draw})")


def reference_job(spec):
    """One step 1 alone, in a job of its own before any task: its state's and P's SHA-256; c0, lam, P and the spacing
    saved once, and the arrays' layout; control 1 at the point, reported; the three variants' directions written, each
    once with its SHA-256, C's drawn here from this state; each variant's H(0) with step 5's values, reported."""
    t0 = time.time()
    mode, sv, out = spec['mode'], spec['sv'], spec['outdir']
    pt, fail = step1(mode, sv)
    if fail is not None:
        return dict(ok=False, step1=fail, seconds=time.time() - t0)
    tg = pt.targets
    if len(tg) != 1 or tg[0]['cls'] != 'real' or tg[0]['size'] != 3 or tg[0]['b'] != sv['b']:
        return dict(ok=False, step1=dict(field='targets', why=f"the read's targets {tg!r} are not the stored triple"),
                    seconds=time.time() - t0)
    S, c0, lam, rec = pt.S, pt.c0, pt.lam, pt.rec
    k = max(t['size'] for t in tg)
    idx = [j for t in tg for j in t['idx']]
    if mode == 'run':
        dirsA, srcA = fixed_directions(sv['fixed']), f"M8.20's fixed.json at the point, {sha_file(sv['fixed'])}"
        guard.require_seed(DEV_SEED, False, pt.F)
        rngC, srcC = drawn(DEV_SEED, 0)
    else:
        rngA, srcA = drawn(REHEARSAL_SEED, 0)
        dirsA, srcA = mb.directions(S, rec, c0, lam, idx, k, rngA), 'a stand-in: ' + srcA
        rngC, srcC = drawn(REHEARSAL_SEED, 1)
        srcC = 'a stand-in: ' + srcC
    dirsC = mb.directions(S, rec, c0, lam, idx, k, rngC)
    if len(dirsA) != k or len(dirsC) != k:
        return dict(ok=False, step1=dict(field='directions', why=f'{len(dirsA)} and {len(dirsC)} directions, not {k}'),
                    seconds=time.time() - t0)
    delta = mb.DELTA
    plan = dict(A=(dirsA, delta, srcA), B=(dirsA, delta / 2, f"variant A's, at delta/2"), C=(dirsC, delta, srcC))
    files, variants = {}, {}
    for V in VARIANTS:
        dirs, dl, src = plan[V]
        rel = f'directions_{V}.json'
        files[rel] = write_directions(os.path.join(out, rel), V, dirs, dl, src)
        w = np.sqrt(lam)
        scale = dl * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)    # as member.pair_runs has it
        variants[V] = dict(delta=dl, source=src, file=rel, sha=files[rel], scale=float(scale),
                           **variant_energy(S, c0, lam, dirs, scale))
    with open(os.path.join(out, 'reference.npz'), 'xb') as f:
        np.savez(f, c0=c0, lam=np.float64(lam), P=pt.P, spacing=np.float64(sv['h0']))
    files['reference.npz'] = sha_file(os.path.join(out, 'reference.npz'))
    c1 = mb.control1(S, c0)
    rep = dict(mode=mode, step1=pt.step1, lam=lam, state_sha=state_sha(c0, lam), P_sha=array_sha(pt.P),
               P_shape=list(pt.P.shape), m=int(len(c0)), targets=tg, control1_point=c1,
               control1_tol=qc.QREG['cubic_tol'], variants=variants, k=k,
               m820=dict(H0=sv['H0'], h0=sv['h0'], cbar=sv['cbar'], wbar=sv['wbar']), layout=LAYOUT,
               seconds=time.time() - t0)
    files['reference.json'] = write_json(os.path.join(out, 'reference.json'), rep)
    return dict(ok=True, state=rep['state_sha'], P=rep['P_sha'], targets=tg, ref=pt.ref, files=files, variants=variants,
                control1_point=c1, lam=lam, m=rep['m'], step1=pt.step1, seconds=rep['seconds'])


# ---- a task: one variant at one step ---------------------------------------------------------------------------------
def evolve(S, c0, lam, dirs, h, nsteps, every, cbar):
    """member.pair_runs one direction at a time, with its hooks, so that each finished pair is kept as it comes: a run
    past C-bar (timearm.Ceiling) stops the step, the runs that finished counted by their hooks, and no pair is claimed
    that did not finish. Returns (pairs, scale, hooks, stop): the scale pair_runs returns, or where no pair finished the
    one it computes (pair_scale); stop None where all finished, else the direction, why, and the runs finished."""
    hooks, pairs, stop, scale = [], [], None, pair_scale(c0, lam)
    for j, d in enumerate(dirs):
        try:
            runs, sc = mb.pair_runs(S, c0, lam, [d], h, nsteps, every, cbar, record=hooks)
        except ta.Ceiling as e:
            stop = dict(direction=j, why=str(e), runs_finished=len(hooks))
            break
        if sc != scale:
            raise RuntimeError(f"pair_runs's scale {sc!r} is not {scale!r}")
        pairs.append(runs[0])
    return pairs, scale, hooks, stop


def save_arrays(path, pairs, scale, m, positive):
    """The finished pairs' lab-frame half differences and means, as member.to_frame forms them, with their scale, and at
    h0 the positive runs: written once, before any fit. Returns the file's SHA-256."""
    if pairs:
        cp, vp = np.stack([p[0][0] for p in pairs]), np.stack([p[0][1] for p in pairs])
        cm, vm = np.stack([p[1][0] for p in pairs]), np.stack([p[1][1] for p in pairs])
    else:
        cp = vp = cm = vm = np.zeros((0, m, 0), np.complex128)
    arrays = dict(half_c=0.5 * (cp - cm), half_v=0.5 * (vp - vm), mean_c=0.5 * (cp + cm), mean_v=0.5 * (vp + vm),
                  scale=np.float64(scale), pairs=np.int64(len(pairs)))
    if positive:
        arrays.update(pos_c=cp, pos_v=vp)
    with open(path, 'xb') as f:
        np.savez(f, **arrays)
    return sha_file(path)


def describe(fit):
    """A fit as the record keeps it: its rank, singular values, every eigenvalue nu = log(mu)/h0, each mode's fraction,
    and the indices readcore.Fit.admitted admits."""
    return dict(rank=int(fit.rank), singular=[float(s) for s in fit.singular], nu=np.asarray(fit.lam),
                fraction=[float(x) for x in fit.fraction], admitted=[int(j) for j in fit.admitted()])


READ_FITS = ('the fit', "the floor's refit")               # a read's two fits, as its record names them
ARM_FITS = ("the arm's fit", "the arm's floor's refit")    # the arm's


def cut_of(trajs):
    """The first nine tenths of each trajectory's observations, cut as readcore.floor cuts them."""
    return [t[:, :max(3, int(rc.FLOOR_SHARE * t.shape[1]))] for t in trajs]


class Unfit(np.linalg.LinAlgError):
    """A fit that failed (numpy.linalg.LinAlgError), its message naming the fit and why."""


def fit_failure(e, name):
    """A failed fit's message: an Unfit names its own fit, any other LinAlgError is named name."""
    return str(e) if isinstance(e, Unfit) else f'{name}: {e}'


class Fits:
    """A read's two fits, each made once by readcore.Fit at the spacing dt: on the observations and, where that fit is
    made, on their first nine tenths (cut_of), the fit readcore.floor's refit makes; each kept with every eigenvalue it
    finds, or with the failure it met (numpy.linalg.LinAlgError, kept as an Unfit). While served, readcore.Fit and the
    candidate's Fit, the same class line for line, answer each call from these two by its observations' SHA-256: the
    same fit, or the same failure raised again. So the lines' admissions and floors and the arm's judgments read the
    fits the record keeps, none is made twice, and no failure is replaced by a later success. A fit asked of other
    observations, at another spacing or with other arguments, is the script's failure."""

    def __init__(self, trajs, dt, names=READ_FITS):
        self.dt, self.names, self.made = dt, names, []
        for name, obs in zip(names, (trajs, cut_of(trajs))):
            if self.made and isinstance(self.made[0][2], Unfit):
                break                                       # no fit on nine tenths where the fit failed
            try:
                got = rc.Fit(obs, dt)
            except np.linalg.LinAlgError as e:
                got = Unfit(f'{name}: {e}')
            self.made.append((name, arrays_sha(obs), got))

    def fit(self, i):
        """The i-th fit, 0 the fit and 1 the fit on nine tenths, or None where it failed or was not made."""
        got = self.made[i][2] if i < len(self.made) else None
        return None if isinstance(got, Unfit) else got

    def record(self, i):
        """The i-th fit as the record keeps it (describe), or its failure, or that it was not made."""
        if i >= len(self.made):
            return dict(not_made=f'{self.names[i]}: not made, {self.made[0][2]}')
        got = self.made[i][2]
        return dict(failed=str(got)) if isinstance(got, Unfit) else describe(got)

    def serve(self, trajectories, dt, *args, **kwargs):
        """readcore.Fit's call, answered from the fits made by its observations' SHA-256."""
        if args or kwargs or dt != self.dt:
            raise RuntimeError(f'a fit asked at the spacing {dt!r} with {args!r} {kwargs!r}: not one the read made')
        key = arrays_sha(trajectories)
        for _, sha, got in self.made:
            if sha == key:
                if isinstance(got, Unfit):
                    raise Unfit(str(got))
                return got
        raise RuntimeError('a fit asked of observations the read did not fit')

    @contextlib.contextmanager
    def served(self):
        """readcore.Fit and the candidate's Fit answered by serve within the block, and restored after it."""
        mods = list({id(m): m for m in (rc, ra)}.values())
        keep = [(m, m.Fit) for m in mods]
        for m in mods:
            m.Fit = self.serve
        try:
            yield self
        finally:
            for m, f in reversed(keep):
                m.Fit = f


def measures(fit, g):
    """The triple's measures at a fit: measured only where readcore.Fit.admitted's eigenvalues are exactly six, three on
    each side of the imaginary axis, by tier1's triple() against the stored group g (its centre 'c' and b_g 'b'); its
    split, the largest |Im nu|, its spread and its mirror in b_g. Otherwise every admitted eigenvalue is reported and
    the triple is not measured."""
    lams = np.asarray(fit.lam[fit.admitted()], complex)
    right, left = int((lams.real > 0).sum()), int((lams.real < 0).sum())
    out = dict(admitted=lams, right=right, left=left)
    if len(lams) == SIX and right == SIX // 2 and left == SIX // 2:
        t = TRIPLE(lams, dict(b=g['b'], c=g['c']))
        out.update(measured=True, split=t['im_max_bg'], spread=t['spread_bg'], mirror=t['mirror_bg'], triple=t)
    else:
        out.update(measured=False, why=f'{len(lams)} admitted slow eigenvalues, {right} right of the imaginary axis '
                                       f'and {left} left, not three and three')
    return out


def line_read(mod, fit, trajs, dt, targets, rec=None):
    """One line's admission and, where it admits, its floor's refit, at a fit already made: mod is readcore, M8.20's
    line, or the candidate's copy; read_one serves the refit the fit on nine tenths it keeps (Fits.served). A refusal
    (mod.Admission) is a result, recorded with its stage and message; a refit whose fit failed (LinAlgError) leaves the
    read incomplete under this line. With rec, the Krein results as driver.read_state records them
    (member.krein_signs), None at a real group."""
    try:
        centres, members = mod.admit(fit, targets)
    except mod.Admission as e:
        return dict(complete=True, admitted=False, stage='admission', why=str(e))
    out = dict(centres=centres, members={str(i): [int(j) for j in v] for i, v in members.items()})
    try:
        fl = mod.floor(trajs, dt, targets, centres)
    except mod.Admission as e:
        return dict(out, complete=True, admitted=False, stage='floor', why=str(e))
    except np.linalg.LinAlgError as e:
        return dict(out, complete=False, admitted=False, stage='floor', why=fit_failure(e, "the floor's refit"))
    out.update(complete=True, admitted=True, floors=[float(x) for x in fl])
    if rec is not None:
        out['krein'] = mb.krein_signs(rec, fit, members, targets)
    return out


def read_one(trajs, dt, targets, rec=None):
    """The read at one step: its two fits made once (Fits), the fit at the spacing dt and the fit on the first nine
    tenths of the observations that the floor's refit makes, cut as readcore.floor cuts them, made whatever the lines'
    admissions, every eigenvalue of both kept; the triple's measures; then each line's admission and floor's refit
    (line_read), on the fits kept (Fits.served). A fit that fails leaves the read incomplete at the fit; the fit on nine
    tenths, each line that admits, at its floor. Returns (record, fit), fit None where it failed."""
    fits = Fits(trajs, dt)
    fit = fits.fit(0)
    if fit is None:
        return dict(complete=False, stage='fit', why=fits.record(0)['failed']), None
    out = dict(fit=fits.record(0), measures=measures(fit, targets[0]), floor_fit=fits.record(1))
    with fits.served():
        out['lines'] = {name: line_read(mod, fit, trajs, dt, targets, rec) for name, mod in LINES}
    out['complete'] = all(x['complete'] for x in out['lines'].values())
    return out, fit


def floor_of(read, b):
    """The triple's floor at a read, in b_g: the candidate's floor's refit, available only where it is finite and
    nonnegative; None, unavailable and never zero, where the candidate's admission or that refit refuses, where the read
    is incomplete, or where no read was made."""
    c = (read or {}).get('lines', {}).get('candidate', {})
    if not c.get('admitted'):
        return None
    x = float(c['floors'][0]) / b
    return x if score.finite(x, nonneg=True) else None


def m820_floor(read, b):
    """M8.20's floor beside it, in b_g, where its refit admits."""
    c = (read or {}).get('lines', {}).get('m8.20', {})
    return float(c['floors'][0]) / b if c.get('admitted') else None


def read_line(mod, trajs, dt, targets, radius=rc.SLOW_RADIUS):
    """member.read under a line: the fit, the line's admission and its floor."""
    fit = mod.Fit(trajs, dt)
    centres, members = mod.admit(fit, targets, radius=radius)
    fl = mod.floor(trajs, dt, targets, centres, radius=radius)
    return fit, centres, members, fl


def arm_candidate(kept, ref, targets, point, radius=rc.SLOW_RADIUS):
    """driver.arm_judgment's broken pair, with the candidate's admission and floor in M8.20's: red where they refuse or
    a group lies outside b_g + 2|e_g(h0)|, e_g(h0) the unmutated read's error at h0 under the candidate; not red where
    the unmutated read did not complete at h0."""
    if 'fit' not in kept or not point['reads'] or point['reads'][0]['f'] != 1:
        return dict(arm='broken', red=False, why='the unmutated read did not complete at h0')
    e = [abs(complex(*point['reads'][0]['centres'][i]) - complex(*g['stored'])) for i, g in enumerate(ref['groups'])]
    try:
        _, cb, _, _ = read_line(ra, kept['broken'], point['h0'], targets, radius)
    except ra.Admission as x:
        return dict(arm='broken', red=True, why=f'its admission fails: {x}')
    far = [i for i, (c, g, t) in enumerate(zip(cb, ref['groups'], targets))
           if abs(c - complex(*g['stored'])) > t['b'] + 2 * e[i]]
    return dict(arm='broken', red=bool(far), centres=[[c.real, c.imag] for c in cb],
                why=f'groups {far} lie outside b_g + 2|e_g(h0)|' if far else 'every group lies within b_g + 2|e_g(h0)|')


def arm_lines(read, fit, broken, dt, ref, targets, rec):
    """The broken pair's arm at h0 under each line, on the same runs: the arm's two fits made once (Fits), every
    eigenvalue kept; then M8.20's, driver.arm_judgment itself, and the candidate's, arm_candidate, each given the
    unmutated read under its line as the driver keeps it, and each on the arm's fits kept (Fits.served). Not judged
    where that read did not admit; incomplete, red None, where a fit the judgment needs failed."""
    fits = Fits(broken, dt, ARM_FITS)
    out = dict(fit=fits.record(0), floor_fit=fits.record(1))
    for name, _ in LINES:
        un = read['lines'][name]
        if not un.get('admitted'):
            out[name] = dict(judged=False, red=False,
                             why='the unmutated read did not admit at h0, so the arm is not judged')
            continue
        kept = dict(fit=fit, members={int(i): v for i, v in un['members'].items()}, broken=broken)
        point = dict(h0=dt, reads=[dict(f=1, centres=[[c.real, c.imag] for c in un['centres']])])
        try:
            with fits.served():
                j = (dv.arm_judgment('broken', kept, rec, ref, targets, point) if name == 'm8.20' else
                     arm_candidate(kept, ref, targets, point))
        except np.linalg.LinAlgError as e:
            out[name] = dict(judged=True, red=None, incomplete=True, why=fit_failure(e, "the arm's fit"))
            continue
        out[name] = dict(j, judged=True)
    return out


def task(spec):
    """One variant at one step, in a job of its own: B's member.DELTA halved for the task alone; then _task; its record
    written once as tasks/<variant>_f<f>.json. Returns the record's file, SHA-256 and disposition."""
    t0 = time.time()
    V, f = spec['variant'], spec['f']
    res = dict(variant=V, f=f, h=spec['sv']['h0'] / f, steps=spec['sv']['n0'] * f, every=f,
               flags=dict(isolated=bool(sys.flags.isolated), dont_write_bytecode=bool(sys.flags.dont_write_bytecode)))
    keep = mb.DELTA
    try:
        if V == HALVED:
            mb.DELTA = keep / 2
        res['delta'] = mb.DELTA
        res.update(_task(spec, res))
    finally:
        mb.DELTA = keep
    res['seconds'] = time.time() - t0
    rel = os.path.join('tasks', f'{V}_f{f}.json')
    sha = write_json(os.path.join(spec['outdir'], rel), res)
    return dict(variant=V, f=f, file=rel, sha=sha, disposition=res['disposition'], seconds=res['seconds'])


def _task(spec, res):
    """Step 1, held; the directions, held; control 1 at the point and the coverage, before the evolution; the evolution,
    pair by pair; the arrays, before any fit; the controls and the window's bound kept beside; the read, and at h0 the
    arm. Each way the step stops short is its own disposition: 'incomplete' (not evolved, at its stage), 'past
    C-bar'."""
    V, f, sv, mode, out = spec['variant'], spec['f'], spec['sv'], spec['mode'], spec['outdir']
    h, nsteps = sv['h0'] / f, sv['n0'] * f

    def incomplete(stage, why, **kw):
        return dict(disposition='incomplete', stage=stage, why=why, **kw)
    pt, fail = step1(mode, sv)
    if fail is not None:
        return incomplete('step 1', f"step 1: {fail['why']}", step1=fail)
    got = state_sha(pt.c0, pt.lam)
    if got != spec['state']:
        return incomplete('hold', f"the state's SHA-256, {got}, is not the reference's {spec['state']}", step1=pt.step1)
    got = array_sha(pt.P)
    if got != spec['P']:
        return incomplete('hold', f"P's SHA-256, {got}, is not the reference's {spec['P']}", step1=pt.step1)
    dirs, why = read_directions(os.path.join(out, spec['directions']), spec['directions_sha'])
    if dirs is None:
        return incomplete('directions', why, step1=pt.step1)
    S, c0, lam, P = pt.S, pt.c0, pt.lam, pt.P
    c1p, tol = mb.control1(S, c0), qc.QREG['cubic_tol']
    if not (score.finite(c1p, nonneg=True) and c1p <= tol):
        return incomplete('control 1', f'control 1 at the point, {c1p!r}, not within {tol!r}: nothing evolved',
                          step1=pt.step1)
    try:
        dry.check_coverage(pt.F['floors']['charges'], SLOT, N, nsteps, h)
    except dry.Refused as e:
        return incomplete('coverage', f'the coverage: {e}', step1=pt.step1)
    t1 = time.time()
    pairs, scale, hooks, stop = evolve(S, c0, lam, dirs, h, nsteps, f, sv['cbar'])
    rel = os.path.join('arrays', f'{V}_f{f}.npz')
    arr = dict(file=rel, sha=save_arrays(os.path.join(out, rel), pairs, scale, len(c0), f == 1))
    w = np.sqrt(lam)
    starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dvv) for dc, dvv in dirs for s in (1.0, -1.0)]
    c1 = [('the point', c1p)] + [(f'h0/{f}, run {r}, observation {i}', v)
                                 for r, hk in enumerate(hooks) for i, v in hk['c1']]
    w1, bad1 = dv.worst_of(c1)
    w7, bad7 = dv.charge_changes(S, hooks, starts, f'h0/{f}')
    hw = [mb.window_bound(S, h, hk['cmax']) for hk in hooks]
    rec = dict(step1=pt.step1, scale=float(scale), arrays=arr, evolution=dict(
        completed=stop is None, pairs=len(pairs), runs_finished=len(hooks), stop=stop, seconds=time.time() - t1),
        window=dict(runs=hw, max=max(hw) if hw else None), cmax=[hk['cmax'] for hk in hooks],
        control1=dict(worst=w1, invalid=bad1, values=dv.held_values(c1)), control7=dict(worst=w7, invalid=bad7))
    if stop is not None:
        return dict(rec, disposition='past C-bar', stage='evolution', why=f"a run past C-bar: {stop['why']}")
    trajs, rot = mb.to_frame(pairs, scale, c0, lam, sv['h0'], P)
    broken = mb.to_frame(pairs, scale, c0, lam, sv['h0'], P, broken=True)[0] if f == 1 else None
    del pairs[:]
    rec.update(disposition='read', rotation=rot, observed=arrays_sha(trajs))
    rec['read'], fit = read_one(trajs, sv['h0'], pt.targets, pt.rec)
    if f == 1:
        rec['arm'] = dict(observed=arrays_sha(broken), **(arm_lines(rec['read'], fit, broken, sv['h0'], pt.ref,
                                                                     pt.targets, pt.rec) if fit is not None else
                                                           dict(none='the unmutated fit failed')))
    return rec


# ---- after the tasks: the saved arrays, read back --------------------------------------------------------------------
def as_run(x):
    """A saved pair's array put back in the memory order of the runs member.pair_runs returns, Fortran's
    (np.array(cs).T), its values unchanged: to_frame's arithmetic follows its inputs' order, and on some machines its
    rounding does too, so the saved arrays, stacked in C's order, are put back before that arithmetic is repeated."""
    return np.asfortranarray(x)


def reframe(half_c, half_v, mean_c, scale, c0, lam, dt, P, mode='measured'):
    """member.to_frame's arithmetic for one pair, line by line, on its saved half differences and mean, each first put
    back in the runs' memory order (as_run): the projected observations and the rotation. At mode 'measured' the
    rotation is the carrier's, measured on the pair's mean; at any other, the continuum's omega, to_frame's other mode
    and the stored record's frame."""
    half_c, half_v, mean_c = as_run(half_c), as_run(half_v), as_run(mean_c)
    t = dt * np.arange(half_c.shape[1])
    w_cont = np.sqrt(lam)
    w = mb.carrier_rotation(c0, mean_c, t) if mode == 'measured' else w_cont
    dcz, dvz = half_c / scale, half_v / scale
    ph = np.exp(-1j * w * t)
    zeta = ph * dcz
    zdot = ph * (dvz - 1j * w * dcz)
    x = np.vstack([zeta.real, zeta.imag, zdot.real, zdot.imag])
    return P @ x, w


def recheck(outdir, steps, refd, sv, targets):
    """After every task: the reference's c0, lam and P held to their SHA-256; each step's arrays read back and held to
    the SHA-256 its task wrote; reframe at the measured rotation, which must reproduce the read's projected observations
    and rotations exactly, and at h0 member.to_frame with broken=True on the positive runs, put back in the runs' memory
    order (as_run), the arm's; then reframe at the continuum's omega, read by read_one, wherever a read was made.
    Returns {variant: {f: entry}} and each variant's check: every one of its re-demodulations at the measured rotation
    exact."""
    p = os.path.join(outdir, 'reference.npz')
    if sha_file(p) != refd['files']['reference.npz']:
        raise RuntimeError('reference.npz differs from its SHA-256')
    with np.load(p) as z:
        c0, lam, P, dt = z['c0'], z['lam'], z['P'], float(z['spacing'])
    if state_sha(c0, lam) != refd['state'] or array_sha(P) != refd['P'] or dt != sv['h0']:
        raise RuntimeError("reference.npz does not hold the reference's state, P and spacing")
    out, check = {}, {}
    for V in VARIANTS:
        out[V], ok = {}, []
        for f in STEPS:
            s = steps[V][f]
            e = out[V][f] = dict(disposition=s['disposition'])
            if 'arrays' not in s:
                e['why'] = 'no arrays: the step was not evolved'
                continue
            path = os.path.join(outdir, s['arrays']['file'])
            e['held'] = sha_file(path) == s['arrays']['sha']
            if not e['held']:
                e['why'] = 'the arrays differ from their SHA-256'
                ok.append(False)
                continue
            with np.load(path) as z:
                a = {k: z[k] for k in z.files}
            n = int(a['pairs'])
            e['pairs'] = n
            if s['disposition'] != 'read':
                e['why'] = f"no read was made: {s['why']}"
                continue
            meas = [reframe(a['half_c'][j], a['half_v'][j], a['mean_c'][j], a['scale'], c0, lam, dt, P)
                    for j in range(n)]
            e['exact'] = (arrays_sha([x for x, _ in meas]) == s['observed']
                          and [float(w) for _, w in meas] == [float(w) for w in s['rotation']])
            ok.append(e['exact'])
            if f == 1:
                runs = [((as_run(a['pos_c'][j]), as_run(a['pos_v'][j])), (None, None)) for j in range(n)]
                arm = mb.to_frame(runs, a['scale'], c0, lam, dt, P, broken=True)[0]
                e['arm_exact'] = arrays_sha(arm) == s['arm']['observed']
                ok.append(e['arm_exact'])
            om = [reframe(a['half_c'][j], a['half_v'][j], a['mean_c'][j], a['scale'], c0, lam, dt, P, 'continuum')
                  for j in range(n)]
            e['omega'], _ = read_one([x for x, _ in om], dt, targets)
            e['omega']['rotation'] = float(om[0][1]) if om else None
        check[V] = bool(ok) and all(ok)
    return out, check


# ---- (R1) to (R3), reported ------------------------------------------------------------------------------------------
def ladder_point(steps, line, h0):
    """The point record driver.read_state builds, on score.LADDER's steps in order under one line, ending where the
    registered read would end, at a run past C-bar or a refusal: (point, None); or (None, why) where a step the ladder
    reaches was not evolved for another reason, or its fit or its floor's refit failed, so that the ladder is incomplete
    and no part of it is passed to score.score_point as the whole."""
    point = dv.new_point(STEM, SLOT, N, EPS)
    point['h0'] = h0
    for f in score.LADDER:
        s = steps[f]
        if s['disposition'] == 'past C-bar':
            point['past_cbar'] = True
            return point, None
        if s['disposition'] != 'read':
            return None, f"h0/{f}: {s['why']}"
        r = s['read']
        if 'fit' not in r:
            return None, f"h0/{f}: {r['why']}"
        L = r['lines'][line]
        if not L['complete']:
            return None, f"h0/{f}: {L['why']}"
        if not L['admitted']:
            point['admission'] = dict(ok=False, why=f"the read at h0/{f}: {L['why']}")
            return point, None
        point['reads'].append(dict(f=f, hw=s['window']['max'], centres=L['centres'], floors=L['floors'],
                                   krein=L['krein']))
    return point, None


NOT_MADE = ("(R1)'s value, floor and resolution at h0/32, its ratio, window and eligibility at h0/8, h0/16 and h0/32, "
            "and (R2) at h0/32")


def score_ladder(steps, line, ref, h0):
    """score.score_point on the ladder's point record, with the stored reference and h0 given apart, only where the
    record is complete or ended as the registered read would end it; otherwise not scored, with why."""
    point, why = ladder_point(steps, line, h0)
    if point is None:
        return dict(scored=False, why=f'the ladder is incomplete: {why}')
    res = score.score_point(point, ref, h0=h0)
    out = dict(scored=True, point=point, result=res)
    if not res['groups']:
        out['not_made'] = f"{'; '.join(o['kind'] for o in res['outcomes'])}: {NOT_MADE} not made"
    return out


# ---- what is read ----------------------------------------------------------------------------------------------------
def split_of(s):
    """A step's measured split in b_g at the read's frame, or None."""
    r = s.get('read') if s.get('disposition') == 'read' else None
    m = (r or {}).get('measures', {})
    return m['split'] if m.get('measured') else None


def spread_of(s):
    r = s.get('read') if s.get('disposition') == 'read' else None
    m = (r or {}).get('measures', {})
    return m['spread'] if m.get('measured') else None


def fall(sp, fl):
    """A split's fall in a variant, from its splits sp and the candidate's floors fl, {f: value in b_g or None}: judged
    where the split at h0/32 is measured and its floor is available and at most a tenth of b_g; the finest displacement
    the larger of the two. It holds where that is below FALL_FINEST, or the split at h0/8 is measured and at least
    FALL_FACTOR times it; it fails where neither holds and the split at h0/8 is measured; otherwise it is not judged."""
    s32, f32, s8 = sp.get(32), fl.get(32), sp.get(8)
    lacks = [w for w, ok in (('the split at h0/32 measured', s32 is not None),
                             ("the candidate's floor at h0/32 available", f32 is not None)) if not ok]
    if lacks:
        return dict(state='not judged', lacks=lacks)
    if f32 > FLOOR_TENTH:
        return dict(state='not judged', lacks=[f"the candidate's floor at h0/32 at most a tenth of b_g ({f32!r})"])
    d = max(s32, f32)
    fig = dict(split32=s32, floor32=f32, displacement=d, split8=s8)
    if d < FALL_FINEST:
        return dict(fig, state='holds', how=f'the finest displacement below {FALL_FINEST:g} b_g')
    if s8 is not None and s8 >= FALL_FACTOR * d:
        return dict(fig, state='holds', how=f'the split at h0/8 at least {FALL_FACTOR:g} times the finest displacement')
    if s8 is not None:
        return dict(fig, state='fails')
    return dict(fig, state='not judged', lacks=['the split at h0/8 measured'])


def varies(sA, fA, sC, fC):
    """The direction rule at h0: the larger of A's and C's splits above its own floor and at least SEED_FACTOR times the
    smaller, a split below its floor counting as that floor."""
    lacks = [w for w, x in (("A's split", sA), ("A's floor", fA), ("C's split", sC), ("C's floor", fC)) if x is None]
    if lacks:
        return dict(state='not judged', lacks=lacks)
    eA, eC = max(sA, fA), max(sC, fC)
    hi, lo = (('A', sA, fA, eA), ('C', sC, fC, eC)) if eA >= eC else (('C', sC, fC, eC), ('A', sA, fA, eA))
    ok = hi[1] > hi[2] and hi[3] >= SEED_FACTOR * lo[3]
    return dict(state='holds' if ok else 'fails', larger=hi[0], A=eA, C=eC)


def spreads(sp, sd, fl):
    """At h0 in A and in C: the spread at least the split and above the floor."""
    lacks = [f"{V}'s {w}" for V in PRESCRIBED
             for w, x in (('split', sp[V]), ('spread', sd[V]), ('floor', fl[V])) if x is None]
    if lacks:
        return dict(state='not judged', lacks=lacks)
    ok = all(sd[V] >= sp[V] and sd[V] > fl[V] for V in PRESCRIBED)
    return dict(state='holds' if ok else 'fails',
                **{V: dict(split=sp[V], spread=sd[V], floor=fl[V]) for V in PRESCRIBED})


def quarters(sA, fA, sB, fB):
    """At h0: A's split over B's within QUARTER, both above their floors."""
    lacks = [w for w, x in (("A's split", sA), ("A's floor", fA), ("B's split", sB), ("B's floor", fB)) if x is None]
    if lacks:
        return dict(state='not judged', lacks=lacks)
    ratio = sA / sB if sB > 0 else math.inf
    ok = QUARTER[0] <= ratio <= QUARTER[1] and sA > fA and sB > fB
    return dict(state='holds' if ok else 'fails', ratio=ratio, A=dict(split=sA, floor=fA), B=dict(split=sB, floor=fB))


def changes(cmp):
    """The fifth row, from each variant's comparison at h0: {variant: None where unavailable, else (split, split at
    omega, floor, floor at omega)}. It holds where any available comparison differs by more than the larger floor; where
    none does and one is unavailable, it is not judged; otherwise it fails."""
    met = {V: abs(c[1] - c[0]) > max(c[2], c[3]) for V, c in cmp.items() if c is not None}
    if any(met.values()):
        return dict(state='holds', met=[V for V, x in met.items() if x], comparisons=cmp)
    missing = [V for V, c in cmp.items() if c is None]
    if missing:
        return dict(state='not judged', lacks=[f"{V}'s comparison" for V in missing], comparisons=cmp)
    return dict(state='fails', comparisons=cmp)


def arm_state(a):
    """An arm under a line, as the readings name it: 'red', 'not red', 'incomplete' (its fit failed), 'not judged' (the
    unmutated read did not admit at h0) or 'not made' (no read at h0)."""
    if not a:
        return 'not made'
    if not a.get('judged'):
        return 'not judged'
    return 'incomplete' if a.get('red') is None else 'red' if a['red'] is True else 'not red'


def readings(steps, rechk, check, arms, b):
    """Rows three to nine of the question's table on the reads, as entry 20 fixes them, and what returns to #512."""
    sp = {V: {f: split_of(steps[V][f]) for f in STEPS} for V in VARIANTS}
    fl = {V: {f: floor_of(steps[V][f].get('read') if steps[V][f]['disposition'] == 'read' else None, b) for f in STEPS}
          for V in VARIANTS}
    fl820 = {V: {f: m820_floor(steps[V][f].get('read') if steps[V][f]['disposition'] == 'read' else None, b)
                 for f in STEPS} for V in VARIANTS}
    falls = {V: fall(sp[V], fl[V]) for V in VARIANTS}
    rows = {}
    parts = dict(falls={V: falls[V] for V in PRESCRIBED}, varies=varies(sp['A'][1], fl['A'][1], sp['C'][1], fl['C'][1]),
                 spreads=spreads({V: sp[V][1] for V in PRESCRIBED}, {V: spread_of(steps[V][1]) for V in PRESCRIBED},
                                 {V: fl[V][1] for V in PRESCRIBED}))
    states = [falls['A']['state'], falls['C']['state'], parts['varies']['state'], parts['spreads']['state']]
    lacks = [f"the fall of {V}: {', '.join(falls[V]['lacks'])}" for V in PRESCRIBED
             if falls[V]['state'] == 'not judged']
    lacks += [f"{k}: {', '.join(parts[k]['lacks'])}" for k in ('varies', 'spreads')
              if parts[k]['state'] == 'not judged']
    rows[3] = dict(parts, state='not judged' if lacks else ('holds' if all(x == 'holds' for x in states) else 'fails'),
                   **(dict(lacks=lacks) if lacks else {}))
    rows[4] = quarters(sp['A'][1], fl['A'][1], sp['B'][1], fl['B'][1])
    cmp = {}
    for V in VARIANTS:
        om = rechk[V][1].get('omega')
        so = om['measures']['split'] if om and om.get('measures', {}).get('measured') else None
        fo = floor_of(om, b) if om else None
        vals = (sp[V][1], so, fl[V][1], fo)
        cmp[V] = vals if check[V] and None not in vals else None
    rows[5] = changes(cmp)
    over = {V: [f for f in STEPS if sp[V][f] is not None and sp[V][f] > 1.0] for V in VARIANTS}
    why6 = {V: ([f"its fall {falls[V]['state']}"] if falls[V]['state'] != 'holds' else []) +
            ([f'a split above b_g at h0/{", h0/".join(str(f) for f in over[V])}'] if over[V] else []) for V in VARIANTS}
    rows[6] = dict(state='holds' if any(why6.values()) else 'does not hold', variants=why6, falls=falls)
    pres = {}
    for V in PRESCRIBED:
        inc, ref_ = [], []
        for f in score.LADDER:
            s = steps[V][f]
            c = (s.get('read') or {}).get('lines', {}).get('candidate') if s['disposition'] == 'read' else None
            if c is None or not c['complete']:
                inc.append(f"h0/{f}: {(c or {}).get('why') or (s.get('read') or {}).get('why') or s.get('why')}")
            elif not c['admitted']:
                ref_.append(f"h0/{f}: {c['stage']}: {c['why']}")
        pres[V] = dict(complete=not inc, incomplete=inc, refused=ref_)
    rows[7] = dict(state='holds' if any(not p['complete'] or p['refused'] for p in pres.values()) else 'does not hold',
                   prescribed=pres)
    adm8 = {}
    for V in PRESCRIBED:
        s = steps[V][1]
        c = (s.get('read') or {}).get('lines', {}).get('candidate', {}) if s['disposition'] == 'read' else {}
        a = (arms.get(V) or {}).get('candidate') or {}
        adm8[V] = dict(admits=bool(c.get('admitted')), arm=a, not_red=a.get('judged') is True and a.get('red') is False)
    rows[8] = dict(state='holds' if any(x['admits'] and x['not_red'] for x in adm8.values()) else 'does not hold',
                   reads=adm8)
    miss = [f'the fall in {V}: {falls[V]["state"]}' for V in VARIANTS if falls[V]['state'] != 'holds']
    miss += [f'{V} at h0/{f}: ' + ('not measured' if sp[V][f] is None else f'a split of {sp[V][f]:.3g} b_g')
             for V in VARIANTS for f in STEPS if sp[V][f] is None or sp[V][f] > 1.0]
    miss += [f'the prescribed read {V}: ' + ('incomplete' if not pres[V]['complete'] else 'refused under the candidate')
             for V in PRESCRIBED if not pres[V]['complete'] or pres[V]['refused']]
    miss += [f"the candidate's arm at {V}: {arm_state(adm8[V]['arm'])}" for V in PRESCRIBED
             if arm_state(adm8[V]['arm']) != 'red']
    rows[9] = dict(state='holds' if not miss else 'not read', missing=miss)
    returns = [k for k in (6, 7, 8) if rows[k]['state'] == 'holds']
    if returns:
        outcome = f"rows {', '.join(str(k) for k in returns)} hold: the diagnostic returns to #512"
    elif rows[9]['state'] == 'holds':
        outcome = 'the ninth row holds: the complete record and a proposed registration return to #512'
    else:
        outcome = 'none of rows 6 to 8 holds and the ninth is not read: what is missing is reported and returns to #512'
    return dict(rows=rows, outcome=outcome, returns=returns, splits=sp, floors=fl, floors_m820=fl820, comparisons=cmp)


# ---- the jobs --------------------------------------------------------------------------------------------------------
class Failure(Exception):
    """A failure of the script: an exception a job raised that no stage of the read catches, or a job that died."""

    def __init__(self, spec, error):
        super().__init__(f'{spec}: {error!r}')
        self.spec, self.error = spec, error
        self.text = ''.join(traceback.format_exception(error))


class Jobs:
    """JOBS single-thread jobs, each call in a fresh spawned process, as driver.Jobs lays them out."""

    def __init__(self, n):
        self.ex = cf.ProcessPoolExecutor(max_workers=n, mp_context=multiprocessing.get_context('spawn'),
                                         max_tasks_per_child=1)

    def run(self, fn_, specs, done=None):
        futs = {self.ex.submit(fn_, s): i for i, s in enumerate(specs)}
        out = [None] * len(specs)
        for fu in cf.as_completed(futs):
            i = futs[fu]
            if fu.exception() is not None:
                at = {k: specs[i][k] for k in ('variant', 'f') if k in specs[i]} or 'the reference'
                raise Failure(at, fu.exception())
            out[i] = fu.result()
            if done is not None:
                done(out[i])
        return out

    def close(self, kill=False):
        if kill:
            for p in list((getattr(self.ex, '_processes', None) or {}).values()):
                p.terminate()
        self.ex.shutdown(wait=True, cancel_futures=True)


class Inline:
    """Each call at once in this process, for the tests."""

    def __init__(self, n=1):
        pass

    def run(self, fn_, specs, done=None):
        out = []
        for s in specs:
            try:
                out.append(fn_(s))
            except Exception as e:
                raise Failure({k: s[k] for k in ('variant', 'f') if k in s} or 'the reference', e)
            if done is not None:
                done(out[-1])
        return out

    def close(self, kill=False):
        pass


POOL = Jobs                        # the tests put Inline here


# ---- the run -------------------------------------------------------------------------------------------------------
def sha_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def logged(me, devlog=DEVLOG):
    """Whether this file's SHA-256 stands in M8.20.1's DEVLOG, logged before it runs."""
    with open(devlog, encoding='utf-8') as f:
        return me in f.read()


def jsonable(x):
    """x for JSON: a complex number as [re, im], an array as nested lists, a number that is not finite as its string."""
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, np.ndarray):
        return jsonable(x.tolist())
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (complex, np.complexfloating)):
        return [jsonable(float(x.real)), jsonable(float(x.imag))]
    if isinstance(x, (float, np.floating)):
        return float(x) if math.isfinite(x) else str(float(x))
    if isinstance(x, (int, np.integer)):
        return int(x)
    return x


def write_json(path, obj):
    with open(path, 'x', encoding='utf-8') as f:
        json.dump(jsonable(obj), f, indent=1)
    return sha_file(path)


def read_held(path, sha):
    """A JSON output read back, held to the SHA-256 logged when it was written."""
    if sha_file(path) != sha:
        raise RuntimeError(f'{path} differs from its SHA-256')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def fmt(x, spec='.3g'):
    return 'unavailable' if x is None else format(x, spec)


def step_line(V, f, s, b):
    """A task's line in the console."""
    head = f'{V} h0/{f}: '
    if s['disposition'] != 'read':
        return head + f"{s['disposition']}, {s['why']}" + (f" ({s['evolution']['runs_finished']} runs finished)"
                                                            if 'evolution' in s else '')
    r = s['read']
    if 'fit' not in r:
        return head + f"read incomplete: {r['why']}"
    m = r['measures']
    parts = [(f"split {m['split']:.3e} b_g, spread {m['spread']:.3e}, mirror {m['mirror']:.3e}" if m['measured'] else
              f"triple not measured, {m['why']}"), f"floor {fmt(floor_of(r, b))} (M8.20's {fmt(m820_floor(r, b))})"]
    for name, _ in LINES:
        L = r['lines'][name]
        said = ('admitted' if L.get('admitted') else f"refused at its {L['stage']}" if L['complete'] else
                f"incomplete at its {L['stage']}")
        parts.append(f'{name}: {said}')
    return head + ', '.join(parts) + f" ({s['seconds']:.0f} s)"


def main(argv):
    run, rehearse = '--run' in argv, '--rehearse' in argv
    if run == rehearse or not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        print(__doc__.split('Usage:')[1])
        print('refused: give exactly one of --run and --rehearse, under python3 -I -B')
        return 2
    me = sha_file(os.path.abspath(__file__))
    if run and not logged(me, DEVLOG):
        print(f"refused: this file's SHA-256, {me}, is not in M8.20.1's DEVLOG.md")
        return 2
    now = time.gmtime()
    if run:
        outdir = os.path.join(OUT, 'run_' + time.strftime('%Y%m%dT%H%M%SZ', now))
        os.makedirs(outdir, exist_ok=False)
    else:
        outdir = tempfile.mkdtemp(prefix='m8201-reads-rehearsal-')
    for d in ('tasks', 'arrays'):
        os.makedirs(os.path.join(outdir, d), exist_ok=False)
    console = open(os.path.join(outdir, 'run.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        console.write(msg + '\n')
        console.flush()
    mode = 'run' if run else 'rehearse'
    log(f"M8.20.1 reads, {'the run at C3' if run else 'a rehearsal on the toy point'}, start "
        f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', now)}; reads.py {me}; synthetic/tier1.py {sha_file(TIER1)}; "
        f"synthetic/rule_a/readcore_rule_a.py {sha_file(RULE_A)}")
    pool, hashes = None, {}

    def fail(x):
        if pool is not None:
            pool.close(kill=True)
        log(f'the script failed, at {x.spec}: {x.error!r}; it stops, and nothing is read')
        hashes['failure.json'] = write_json(os.path.join(outdir, 'failure.json'), dict(at=x.spec, error=repr(x.error),
                                                                                       traceback=x.text))
        log(f"failure.json {hashes['failure.json']}")
        console.close()
        return 3
    try:
        sv = stored_values()
        b = sv['b']
        log(f"stored: h0 {sv['h0']!r}, C-bar {sv['cbar']!r}, n0 {sv['n0']}, b_g {b!r}, the stored centre "
            f"{sv['centre']!r}, M8.20's split {sv['split820']:.4f} b_g")
        pool = POOL(JOBS)
        t0 = time.time()
        [refd] = pool.run(reference_job, [dict(mode=mode, sv=sv, outdir=outdir)])
        if not refd['ok']:
            log(f"step 1 failed: {refd['step1']['field']}: {refd['step1']['why']}; nothing else runs")
            hashes['result.json'] = write_json(os.path.join(outdir, 'result.json'), dict(step1=refd['step1']))
            log(f"result.json {hashes['result.json']}")
            pool.close()
            console.close()
            return 1
        hashes.update(refd['files'])
        log(f"the reference step 1 ({time.time() - t0:.1f} s): lam {refd['lam']!r}, state {refd['state']}, P "
            f"{refd['P']}, control 1 at the point {refd['control1_point']:.3e}")
        for V in VARIANTS:
            v = refd['variants'][V]
            log(f"{V}: delta {v['delta']!r}, {v['source']}; H(0) {v['H0']!r}, its own h0 {v['h0']!r} and C-bar "
                f"{v['cbar']!r} beside M8.20's {sv['h0']!r} and {sv['cbar']!r}; {v['file']} {v['sha']}")
        for k in ('reference.npz', 'reference.json'):
            log(f'{k} {hashes[k]}')
        specs = [dict(variant=V, f=f, mode=mode, sv=sv, outdir=outdir, state=refd['state'], P=refd['P'],
                      directions=refd['variants'][V]['file'], directions_sha=refd['variants'][V]['sha'])
                 for f in sorted(STEPS, reverse=True) for V in VARIANTS]
        done = pool.run(task, specs, done=lambda d: log(f"task {d['variant']} h0/{d['f']}: {d['disposition']} "
                                                        f"({d['seconds']:.0f} s), {d['file']} {d['sha']}"))
        pool.close()
        steps = {V: {} for V in VARIANTS}
        for d in done:
            hashes[d['file']] = d['sha']
            s = steps[d['variant']][d['f']] = read_held(os.path.join(outdir, d['file']), d['sha'])
            if 'arrays' in s:
                hashes[s['arrays']['file']] = s['arrays']['sha']
        for V in VARIANTS:
            for f in STEPS:
                log(step_line(V, f, steps[V][f], b))
        rechk, check = recheck(outdir, steps, refd, sv, refd['targets'])
        for V in VARIANTS:
            log(f"{V}: the saved arrays re-demodulated at the measured rotation " +
                ('reproduce every read exactly' if check[V] else 'DO NOT reproduce every read: ' + str(
                    {f: e.get('exact', e.get('why')) for f, e in rechk[V].items()})))
        hashes['redemod.json'] = write_json(os.path.join(outdir, 'redemod.json'), dict(steps=rechk, check=check))
        arms = {V: steps[V][1].get('arm') for V in VARIANTS}
        for V in VARIANTS:
            a = arms[V] or {}
            why = {name: (a.get(name) or {}).get('why') or a.get('none') or 'no read at h0' for name, _ in LINES}
            log(f'{V} arm at h0: ' + '; '.join(f'{name}: {arm_state(a.get(name))} ({why[name]})' for name, _ in LINES))
        ref = ld.reference(ld.load(STEM, N, EPS))
        scores = {V: {name: score_ladder(steps[V], name, ref, sv['h0']) for name, _ in LINES} for V in VARIANTS}
        for V in VARIANTS:
            for name, _ in LINES:
                x = scores[V][name]
                said = x['why'] if not x['scored'] else '; '.join(
                    f"{o['kind']}: {o['why']}" for o in x['result']['outcomes']) or 'no outcome against it'
                log(f'{V} (R1) to (R3), {name}, unscored: {said}')
        hashes['scores.json'] = write_json(os.path.join(outdir, 'scores.json'), scores)
        rd = readings(steps, rechk, check, arms, b)
        for k in range(3, 10):
            r = rd['rows'][k]
            log(f"row {k}: {r['state']}" + (f"; lacks {'; '.join(r['lacks'])}" if r.get('lacks') else '') +
                (f"; missing {'; '.join(r['missing'])}" if k == 9 and r.get('missing') else ''))
        log(f"the split at h0 against M8.20's {sv['split820']:.4f} b_g: " +
            ', '.join(f"{V} {fmt(rd['splits'][V][1], '.4f')}" for V in VARIANTS))
        log(f"the outcome: {rd['outcome']}")
        hashes['result.json'] = write_json(os.path.join(outdir, 'result.json'), dict(
            mode=mode, stored={k: v for k, v in sv.items() if k != 'fixed'}, reference=refd['files'], readings=rd,
            check=check, arms=arms, seconds=time.time() - t0))
    except Failure as x:
        return fail(x)
    except Exception as e:
        return fail(Failure('the main process', e))
    for k in sorted(hashes):
        log(f'{k} {hashes[k]}')
    console.close()
    print(f"run.out {sha_file(os.path.join(outdir, 'run.out'))}\nfolder {outdir}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
