"""M8.20.1's controls on this task's states (the terms as amended on 2026-11-30, THE CONTROLS; DRIVER_PLAN.md, item 4).

The prototype's controls.py at MIT d14d06be is imported byte for byte and read only. Its controls 1 to 9 run here under
its REG with the terms' changes, QREG:
- the slots R1 to R5; controls 1 and 2 at N = 16, 24 and 32; the multi-level states at 16 and 24; the rigid families at
  16 and 24, each cutoff in a context of its own, on the ladder h0 to h0/32;
- the window 0.25, where the design read 0.5;
- the splitting alone: Verlet's scheme is the read's cross-check, with no pass line;
- the seed its caller gives: the registered one from FROZEN.json, or a development one in a development run.

The pass lines are the design's with the terms' ceilings: each round-off control's ceiling is the larger of 1e-10 and ten
times its floor, which the dry run measures with the cubic off (dry.py). Control 1's 1e-11 and control 2's are
tolerances, not ceilings, and stay.

Control 6 is new: Theorem 3.7's spectrum read in time in R1 and R3. It runs the prototype's perturbed read with its
snapshots kept, on (R1)'s ladder h0, h0/8, h0/16 and h0/32. Each frequency's floor is the change when the fit uses the
first nine tenths of the observations. A read passes when:
- every step reads every distinct exact frequency, on the full fit and on the refit;
- each frequency is Resolved at h0/32, its floor at most a tenth of its bound, 1e-3 of its exact value;
- each frequency lies within 1e-3 relative of its exact value at h0/32;
- each frequency's ratio of successive differences lies in [3.5, 4.5] and is eligible. Eligible means that h w_max is at
  most 0.25 at its three steps, by the bound with the run's own largest ||c||^2 in place of C-bar, and that both
  differences exceed ten floors of their finer reads.

The kick's factor is an argument, 1 by default, for the registered arm, which halves it.

Control 9 is recomposed:
- the energy order on the multi-level states, its halving ratios read under the window, at h0/8, h0/16 and h0/32;
- the drift on control 5's continuum-started rigid waves, at every step of its ladder over 2,000 time units: read where
  the largest oscillation exceeds ten floors, and held within the larger of 1e-2 of it and twice the floor, the dry run's
  floor of that energy at the same slot, cutoff and step, as the terms read it since the answer of 2026-11-30 on #512.
  Each step is reported against both lines, and a step that passes within twice its floor alone is labelled so.

Its frequency part is control 6's now, and the prototype's linear Verlet row goes with Verlet's pass lines.

The contexts: one over controls.Ctx for each part the verdict scores apart, since the prototype's controls 7 and 8 read
every run its control 4 stored in its context.
- The common gates hold:
  - controls 1 and 2 on R1 to R5;
  - controls 3, 4, 7, 8 and 9 on R1 and R3;
  - the rigid families' controls 5, 6 and 9, at each cutoff.
- R2, R4 and R5 each hold controls 3, 4, 7, 8 and 9 on their own states.

Each context writes into a folder of its own, once.

The split: controls 5 and 6 read the rigid families with the cubic on, so each holds the terms' split before any evolution.
Development reads them only at ||phi||^2 = 0.5 and 2, at N = 16 and 24, never at 1 at any cutoff; the registered run reads
them only at the rigid point, ||phi||^2 = 1, at 16 and 24.

Failures: a control that fails is saved like any other. A control whose prerequisite left its records incomplete is
skipped and recorded so, never run on them: controls 7 and 8 need control 4's runs, and control 9's drift needs control
5's. The registered driver calls run_context context by context with stop_on_failure, so the first control that does
not pass, a failure or a skipped dependant, ends that context and comes back at once; a registered call without the stop
is refused. The driver decides the stops (score.verdict). run() is for development runs alone, which go on past a
failure."""
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ARM = os.path.normpath(os.path.join(HERE, '..', '..', 'm8-20', 'prototype'))   # the arm, in M8.20's folder
for _p in (ARM, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import numpy as np  # noqa: E402
import controls as ct  # noqa: E402  (the prototype's, read only)
import timearm as ta  # noqa: E402
import readcore as rc  # noqa: E402
import score  # noqa: E402  ((R1)'s ladder, window, ratio interval, ten floors and the floor's tenth)

CEILING_BASE = 1e-10          # the ceilings' base, the design's 1e-10
CEILING_FLOORS = 10.0         # ... or ten floors, whichever is larger
CONTROL6_REL = 1e-3           # control 6: within 1e-3 relative of the exact values at h0/32
RIGID_POINT = 1.0             # the terms' rigid point, ||phi||^2 = 1, read only in the registered run
DEV_POINTS = (0.5, 2.0)       # the split's development points, ||phi||^2 = 0.5 and 2, never registered
RIGID_CUTOFFS = (16, 24)      # where the split admits them, and where the registered run reads the rigid point
QREG = dict(ct.REG, seed=None, slots=('R1', 'R2', 'R3', 'R4', 'R5'), rigid=('R1', 'R3'), kinds=('strang',),
            N1=(16, 24, 32), NA=(16, 24), NB=None, rigid_N=(16, 24), ladder=6, hw_read=score.WINDOW,
            drift_allowance=2.0)   # control 9's drift may pass within twice its floor (the terms, as amended on 2026-11-30)
APART = ('R2', 'R4', 'R5')
QFILES = ('qcontrols.py', 'dry.py', 'score.py', 'readcore.py', 'loader.py', 'member.py')


def environment():
    """The prototype's environment record, with the SHA-256 of the qualification's own files beside it."""
    env = ct.environment()
    env['qualification'] = {f: ct.sha256(os.path.join(HERE, f)) for f in QFILES if os.path.exists(os.path.join(HERE, f))}
    return env


class QCtx(ct.Ctx):
    """controls.Ctx with its constructor alone replaced: the parameters it is given, and an output folder of its own,
    made here and written once, since Ctx.save refuses a file its folder already holds."""

    def __init__(self, P, out, dev):
        if P.get('seed') is None:
            raise ValueError('a context needs its seed: the registered one from FROZEN.json, or a development one')
        self.dev, self.P = dev, P
        self.env = environment()
        self.out = out
        os.makedirs(self.out)
        self.cache, self.t0 = {}, time.time()
        self.runsA, self.runsB, self.c6 = {}, {}, {}


def valid(x):
    """A floor or a ceiling as the tables hold it: a number, not a bool, finite and not below zero."""
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(x) and x >= 0


def ceiling(floor):
    """The terms' ceiling of a round-off control: the larger of 1e-10 and ten times its floor. A floor that is not a
    finite number at least zero is refused, never passed through max()."""
    if not valid(floor):
        raise ValueError(f'a floor must be a finite number at least zero, not {floor!r}')
    return max(CEILING_BASE, CEILING_FLOORS * float(floor))


def require_split(ctx):
    """The terms' split, before any rigid family is read with the cubic on."""
    P = ctx.P
    if P['NB'] not in RIGID_CUTOFFS:
        raise ValueError(f"the rigid families are read only at N = {RIGID_CUTOFFS}, not {P['NB']}")
    if ctx.dev and P['kappa'] not in DEV_POINTS:
        raise ValueError(f"development reads the rigid families only at ||phi||^2 = {DEV_POINTS}, never {P['kappa']}")
    if not ctx.dev and P['kappa'] != RIGID_POINT:
        raise ValueError(f"the registered run reads the rigid families at ||phi||^2 = {RIGID_POINT}, not {P['kappa']}")


def judged(P, r):
    """A control's verdict from its rows, by the prototype's by_kind, the splitting alone."""
    bk = ct.by_kind(P, r['rows'])
    r.update(passed=all(bk.values()), by_kind=bk)
    return r


# ---- controls 1 to 5, 7 and 8: the prototype's, each round-off row on its ceiling ----------------------------------
def c1(ctx, floors):
    return ct.c1(ctx, floors)


def c2(ctx, floors):
    return ct.c2(ctx, floors)


def c3(ctx, floors):
    """Control 3, the free modes with the cubic off: each level on its ceiling over the dry run's floor there."""
    r = ct.c3(ctx, floors)
    for row in r['rows']:
        row['floor'] = floors['c3'][f"{row['slot']}/{row['N']}/{row['level']}"]
        row['ceiling'] = ceiling(row['floor'])
        row['ok'] = bool(row['rel'] <= row['ceiling'])
    return judged(ctx.P, r)


def c4(ctx, floors):
    """Control 4, reversibility, on its ceiling; its runs are kept in the context for controls 7 and 8."""
    r = ct.c4(ctx, floors)
    for row in r['rows']:
        row['ceiling'] = ceiling(row['floor'])
        row['ok'] = bool(row['rev'] <= row['ceiling'])
    return judged(ctx.P, r)


def c5(ctx, floors):
    """Control 5, the rigid standing waves: the matched wave on its ceiling, and the continuum-started wave's
    convergence by the prototype's ratios under the window; its continuum runs are kept for control 9's drift."""
    require_split(ctx)
    r = ct.c5(ctx, floors)
    for row in r['rows']:
        row['matched_ceiling'] = ceiling(row['matched_floor'])
        row['ok'] = bool(row['matched']['max'] <= row['matched_ceiling'] and row['convergence']['passed'])
    return judged(ctx.P, r)


def c7(ctx, floors):
    """Control 7, the charges along control 4's runs, each on its ceiling."""
    r = ct.c7(ctx, floors)
    for row in r['rows']:
        row['ceiling'] = ceiling(row['floor'])
        row['ok'] = bool(row['drift'] <= row['ceiling'])
    return judged(ctx.P, r)


def c8(ctx, floors):
    """Control 8, equivariance along control 4's runs, each map on its ceiling."""
    r = ct.c8(ctx, floors)
    for row in r['rows']:
        row['ceiling'] = ceiling(row['floor'])
        row['ok'] = bool(row['error'] <= row['ceiling'])
    return judged(ctx.P, r)


# ---- control 6: new --------------------------------------------------------------------------------------------------
def perturbed_read(R, h, K, P, factor=1.0, fits=None):
    """controls.perturbed_run's read with the cubic on, line for line, its kick scaled by `factor` and its snapshots
    kept: the matched member, perturbed in E0 at relative size eps6 with its first-order phase charge removed,
    demodulated at the scheme's own rotation and fitted by controls.dmd, on all the observations and on their first nine
    tenths. It records the largest ||c||^2 over every step, for the window's certified bound, and keeps every fitted
    eigenvalue of each fit, the one-step map's, [real, imaginary] (M8.20.1's terms, DEFINITION OF DONE: WHAT IS
    ADDED). Each fit is also put in `fits`, where given, by its name as soon as it is made, so that the caller can
    write it whatever follows (c6)."""
    S, phi, kappa = R['S'], R['phi'], R['kappa']
    cubic = S.X.cubic if factor == 1.0 else (lambda c: factor * S.X.cubic(c))
    z0, dz0, th = ta.matched('strang', h, S.lam0, kappa)
    c0, v0 = z0 * phi, dz0 * phi
    dc, dv = R['dpert']
    dN = float(np.imag(np.vdot(dc, v0) + np.vdot(c0, dv)))
    dv = dv - 1j * c0 * dN / np.vdot(c0, c0).real
    sc = P['eps6'] * ct.qp(c0, v0) / ct.qp(dc, dv)
    dc, dv = sc * dc, sc * dv
    low, snaps, top = S.low, [], []

    def obs(s, c, v):
        ph = np.exp(-1j * s * th)
        zc, zv = ph * c[low] - c0[low], ph * v[low] - v0[low]
        snaps.append(np.concatenate([zc.real, zc.imag, zv.real, zv.imag]))
        top.append(np.vdot(c, c).real)

    obs(0, c0 + dc, v0 + dv)
    ct.evolve('strang', c0 + dc, v0 + dv, h, K, S, cubic, R['cbar'], 1, obs)
    n1 = int(low.sum())
    expect = np.array(([2 * R['Om']] if n1 > 1 else []) + [np.sqrt(4 * R['Om'] ** 2 + 2 * kappa)])
    cut = 0.25 * expect.min()
    X = np.array(snaps).T
    out = dict(h=h, steps=K, expected=expect, cmax=max(top))
    for name, cols in (('full', X.shape[1]), ('nine_tenths', max(3, int(0.9 * X.shape[1])))):
        mu, nu, rank = ct.dmd(X[:, :cols], h, P['rank6'])
        pos = np.sort(mu[mu > cut])
        out[name] = dict(frequencies=pos, rank=int(rank), read=len(pos) == len(expect),
                         eigenvalues=[[float(z.real), float(z.imag)] for z in nu])
        if fits is not None:
            fits[name] = out[name]
    return out


def window_bound(S, h, cmax):
    """h w_max's certified bound along a run: the design's section 5 bound with the run's own largest ||c||^2."""
    return float(h * np.sqrt(S.N * (S.N + 2) + 3 * (S.B.m / S.B.r) * cmax))


def score6(R, reads):
    """Control 6's verdict at one rigid slot from its reads on (R1)'s ladder."""
    L = score.LADDER
    exp = reads[L[0]]['expected']
    row = dict(read=all(reads[f]['full']['read'] and reads[f]['nine_tenths']['read'] for f in L))
    if not row['read']:
        row['ok'] = False
        return row
    fr = {f: np.asarray(reads[f]['full']['frequencies']) for f in L}
    fl = {f: np.abs(fr[f] - np.asarray(reads[f]['nine_tenths']['frequencies'])) for f in L}
    b = CONTROL6_REL * exp
    err = np.abs(fr[L[-1]] - exp) / exp
    hw = [window_bound(R['S'], reads[f]['h'], reads[f]['cmax']) for f in L[1:]]
    freq = []
    for i in range(len(exp)):
        ratio, d1, d2 = rc.successive_ratio(fr[L[1]][i], fr[L[2]][i], fr[L[3]][i])
        above = bool(d1 > score.TEN_FLOORS * fl[L[2]][i] and d2 > score.TEN_FLOORS * fl[L[3]][i])
        window = bool(all(x <= score.WINDOW for x in hw))
        freq.append(dict(exact=float(exp[i]), at_h0_32=float(fr[L[-1]][i]), rel_err=float(err[i]), floor=float(fl[L[-1]][i]),
                         resolved=bool(fl[L[-1]][i] <= score.FLOOR_TENTH * b[i]), value=bool(err[i] <= CONTROL6_REL),
                         ratio=float(ratio), d1=float(d1), d2=float(d2), window=window, above_floors=above,
                         eligible=window and above, in_range=bool(score.RATIO[0] <= ratio <= score.RATIO[1])))
    row.update(frequencies=freq, hw=hw, ok=all(x['resolved'] and x['value'] and x['eligible'] and x['in_range'] for x in freq))
    return row


def reference_run(R, P):
    """controls.perturbed_run at h0 with the instrument's kick, the copy's cross-check, with its fit kept (M8.20.1's
    terms, DEFINITION OF DONE: WHAT IS ADDED): controls.dmd is wrapped for this one call, so that the fit the reference
    makes is recorded where it is made, every eigenvalue of its one-step map, [real, imaginary], beside its frequencies,
    rank and read. The prototype is not edited, and its dmd is restored however the call ends. Returns the run's result
    and its record."""
    made, dmd = [], ct.dmd

    def kept(X, h, rank_rel):
        mu, nu, r = dmd(X, h, rank_rel)
        made.append([[float(z.real), float(z.imag)] for z in nu])
        return mu, nu, r
    ct.dmd = kept
    try:
        ref = ct.perturbed_run(R, 'strang', R['h0'], R['K6'], True, P)
    finally:
        ct.dmd = dmd
    if len(made) != 1:
        raise RuntimeError(f'controls.perturbed_run made {len(made)} fits, not one')
    return ref, dict(source='controls.perturbed_run', h=float(ref['h']), steps=int(ref['steps']), rank=int(ref['rank']),
                     frequencies=[float(x) for x in ref['frequencies']], expected=[float(x) for x in ref['expected']],
                     read=bool(ref['read']), eigenvalues=made[0])


C6_FILES = '06_c6_'          # the start of each file control 6 writes where a fit is made, in its context's folder


def c6(ctx, floors, factor=1.0, slots=None, steps=None):
    """Control 6 at each rigid slot of the context, on (R1)'s ladder: Theorem 3.7's frequencies on E0, read in time.
    With `factor` the kick's, and `slots` and `steps` narrowed, it serves the registered arm, whose reads it returns
    unjudged. At h0, with the instrument's kick, the copy is held to controls.perturbed_run, value for value, and that
    run's own fit is kept in the row as its reference, apart from the reads (reference_run). Each fit is also written
    where it is made, in the context's folder (M8.20.1's terms, DEFINITION OF DONE: WHAT IS ADDED): each step's fits
    to 06_c6_<slot>_fits_<f>.json as soon as its read returns or fails after a fit, and the reference's to
    06_c6_<slot>_reference.json before the copy is held to it, so that no later failure, a run past C-bar at a later
    step or slot among them, loses one; the row gathers them as before."""
    require_split(ctx)
    P, rows = ctx.P, []
    steps = tuple(steps or score.LADDER)
    for slot in (slots or P['rigid']):
        R = ct.setup_B(ctx, slot)
        reads, reference = {}, None
        for f in steps:
            fits = {}
            try:
                reads[f] = perturbed_read(R, R['h0'] / f, R['K6'] * f, P, factor, fits=fits)
            finally:
                if fits:                    # this step's fits, each as made, whatever follows them
                    ctx.save(f'{C6_FILES}{slot}_fits_{f}', dict(control=ct.CID['c6'], slot=slot, f=f, h=R['h0'] / f,
                                                                steps=R['K6'] * f, factor=factor, fits=fits))
            if f == 1 and factor == 1.0:
                ref, reference = reference_run(R, P)
                ctx.save(f'{C6_FILES}{slot}_reference', dict(control=ct.CID['c6'], slot=slot, reference=reference))
                if [float(x) for x in ref['frequencies']] != [float(x) for x in reads[f]['full']['frequencies']]:
                    raise RuntimeError(f'{slot}: the copy of the perturbed read differs from controls.perturbed_run')
        row = dict(slot=slot, kind='strang', N=R['S'].N, h0=R['h0'], wbar=R['wbar'], factor=factor, steps=list(steps),
                   reads={str(f): dict(r, expected=list(r['expected'])) for f, r in reads.items()})
        if reference is not None:
            row['reference'] = reference
        if steps == tuple(score.LADDER) and factor == 1.0:
            row.update(score6(R, reads))
        else:
            row['ok'] = None
        rows.append(row)
        ctx.log(f'  {slot} N={R["S"].N}: control 6 ' + ('unjudged' if row['ok'] is None else 'pass' if row['ok'] else 'FAIL'))
        ctx.clear()
    if any(r['ok'] is None for r in rows):
        return dict(passed=None, rows=rows)
    return judged(P, dict(rows=rows))


# ---- control 9: recomposed --------------------------------------------------------------------------------------------
def c9_order(ctx, floors):
    """Control 9's energy order on the context's multi-level states: the relative energy error at each step of the
    ladder over TA, its halving ratios read only under the window, at h0/8 to h0/32, and above ten floors."""
    P, rows = ctx.P, []
    for slot in P['slots']:
        for N in P['NA']:
            A = ct.setup_A(ctx, slot, N)
            for kind in P['kinds']:
                key = f'{slot}/{N}/{kind}'
                errs = ct.energy_ladder(A, kind, True, P)
                q = ct.ratios(errs, floors['A'][key]['energy_ladder'], [A['h'] / 2 ** j for j in range(P['ladder'])],
                              A['wbar'], P)
                rows.append(dict(part='energy order', key=key, kind=kind, **q, ok=q['passed']))
                ctx.log(f'  {key}: energy {ct.sci(errs)} ({q["status"]})')
        ctx.clear()
    return judged(P, dict(rows=rows))


def drift_step(A, D, F, P):
    """Control 9's drift at one step of the ladder, as the terms read it since the answer of 2026-11-30 on #512: the step
    is read where its largest oscillation A exceeds ten floors, P['floor'] times its floor F, and a read step's drift D
    passes within the larger of the filed line, P['drift'] times A, and the allowance, P['drift_allowance'] times F. Both
    lines are reported. A read step that passes within the allowance alone is labelled so (on_allowance). A measurement
    that is not a finite number at least zero fails, so a NaN oscillation can never pass as a step left unread."""
    if not all(valid(x) for x in (A, D, F)):
        return dict(largest=A, drift=D, floor=F, read=None, line=None, allowance=None, within_line=False,
                    within_allowance=False, ok=False, on_allowance=False, invalid=True)
    A, D, F = float(A), float(D), float(F)
    read = A > P['floor'] * F
    line, allowance = P['drift'] * A, P['drift_allowance'] * F
    within_line, within_allowance = D <= line, D <= allowance
    return dict(largest=A, drift=D, floor=F, read=read, line=line, allowance=allowance, within_line=within_line,
                within_allowance=within_allowance, ok=(not read) or within_line or within_allowance,
                on_allowance=read and within_allowance and not within_line, invalid=False)


def drift_row(slot, kind, hs, largest, drifts, floors, P):
    """Control 9's drift at one rigid slot and stepper: drift_step at every step of the ladder. The row passes when every
    step does, and names the steps that passed on the allowance alone."""
    if not len(hs) == len(largest) == len(drifts) == len(floors) == P['ladder']:
        raise ValueError(f"a drift row needs a step, an oscillation, a drift and a floor at each of the {P['ladder']} steps")
    steps = [dict(h=h, **drift_step(a, d, f, P)) for h, a, d, f in zip(hs, largest, drifts, floors)]
    return dict(part='energy drift', slot=slot, kind=kind, energy=list(largest), floors=list(floors), drift=steps,
                ok=all(x['ok'] for x in steps), on_allowance=[j for j, x in enumerate(steps) if x['on_allowance']])


def _over(a, b):
    """a over b for the log alone: NaN where either is not a finite number, or b is zero."""
    return a / b if valid(a) and valid(b) and b > 0 else float('nan')


def c9_drift(ctx, floors):
    """Control 9's drift on control 5's continuum-started rigid waves, at every step of its ladder over T9, by
    drift_row: within the larger of 1e-2 of the largest oscillation and twice the floor, wherever the oscillation
    exceeds ten floors, as the terms read it since the answer of 2026-11-30."""
    P, rows = ctx.P, []
    for slot in P['rigid']:
        for kind in P['kinds']:
            e = ctx.runsB[(slot, kind)]
            efl = [floors['B'][f'{slot}/{kind}/{j}']['energy'] for j in range(P['ladder'])]
            row = drift_row(slot, kind, e['hs'], [x['max'] for x in e['energy']], [x['drift'] for x in e['energy']], efl, P)
            rows.append(row)
            ctx.log(f'  {slot} {kind}: drift ' + ct.sci(_over(x['drift'], x['largest']) for x in row['drift'])
                    + ' of the largest oscillation; in floors ' + ct.sci(_over(x['drift'], x['floor']) for x in row['drift'])
                    + (f"; on the allowance alone at steps {row['on_allowance']}" if row['on_allowance'] else ''))
    return judged(P, dict(rows=rows))


# ---- the contexts and their order ------------------------------------------------------------------------------------
MULTI = (('c3', c3), ('c4', c4), ('c7', c7), ('c8', c8), ('c9', c9_order))
RIGID = (('c5', c5), ('c6', c6), ('c9', c9_drift))


def contexts(P):
    """The contexts in THE RUN's order, each (name, its parameters, its controls): the common gates' controls 1 and 2
    on R1 to R5; their controls 3, 4, 7, 8 and 9 on R1 and R3; the rigid families' at each cutoff, each in a fresh
    context; then R2, R4 and R5, each on its own states."""
    out = [('gates_c1_c2', dict(P), (('c1', c1), ('c2', c2))),
           ('gates_' + '_'.join(P['rigid']), dict(P, slots=P['rigid']), MULTI)]
    out += [(f'gates_rigid_{N}', dict(P, NB=N), RIGID) for N in P['rigid_N']]
    out += [(s, dict(P, slots=(s,)), MULTI) for s in APART]
    return out


def floors_for(floors, Pc):
    """The floors a context reads: at a rigid cutoff, that cutoff's table of rigid floors."""
    return dict(floors, B=floors['B'][str(Pc['NB'])]) if Pc.get('NB') is not None else floors


DEPENDS = {c7: 'c4', c8: 'c4', c9_drift: 'c5'}


def whole(ctx, prerequisite):
    """Whether a prerequisite left its records whole in the context: control 4's runs at every slot, cutoff and stepper;
    control 5's continuum runs at every rigid slot and stepper."""
    P = ctx.P
    if prerequisite == 'c4':
        return all(f'{s}/{N}/{k}' in ctx.runsA for s in P['slots'] for N in P['NA'] for k in P['kinds'])
    if prerequisite == 'c5':
        return all((s, k) in ctx.runsB for s in P['rigid'] for k in P['kinds'])
    raise ValueError(prerequisite)


def run_context(name, Pc, controls, floors, out, dev, stop_on_failure):
    """One context's controls in order, each saved once into the context's folder.
    - A run past C-bar is recorded as that control's failure, as the prototype records it; any other exception propagates.
    - A control whose prerequisite left its records incomplete is skipped and recorded so, never run on them.
    - The first control that does not pass, a failure or a skip, is named. With stop_on_failure, as the registered driver
      must call it, it ends the context, with the controls after it unrun; a registered call without it is refused
      before any context is made.
    The results by control, and the first such control's name, or None."""
    if not dev and stop_on_failure is not True:
        raise ValueError('registered contexts must stop on failure')
    ctx = QCtx(Pc, os.path.join(out, name), dev)
    fl = floors_for(floors, Pc)
    res, first = {}, None
    for cname, f in controls:
        ctx.log(f'{name}: control {ct.CID[cname]}')
        need = DEPENDS.get(f)
        if need is not None and not whole(ctx, need):
            r = dict(passed=None, skipped=f'control {ct.CID[need]} left its records incomplete')
        else:
            try:
                r = f(ctx, fl)
            except ta.Ceiling as e:
                r = dict(passed=False, ceiling=str(e))
        ctx.save(f'{ct.CID[cname]:02d}_{cname}', dict(control=ct.CID[cname], context=name, result=r, params=Pc, env=ctx.env))
        ctx.log(f'{name}: control {ct.CID[cname]} ' + ('skipped' if 'skipped' in r else 'report' if r.get('passed') is None
                                                       else 'pass' if r['passed'] else 'FAIL'))
        res[cname] = r
        if r.get('passed') is not True and first is None:
            first = cname
            if stop_on_failure:
                break
    ctx.clear()
    return res, first


def run(P, floors, out, dev, only=None):
    """Every context in THE RUN's order, or those named in `only`, for a development run alone: each goes on past a
    failure, its dependants skipped where their prerequisite's records are incomplete. The registered driver calls
    run_context itself, context by context, with stop_on_failure, and decides the stops. The results, by context."""
    if not dev:
        raise ValueError('qcontrols.run is for development runs; the registered driver calls run_context with stop_on_failure')
    res = {}
    for name, Pc, controls in contexts(P):
        if only is not None and name not in only:
            continue
        res[name], _ = run_context(name, Pc, controls, floors, out, dev, stop_on_failure=False)
    return res
