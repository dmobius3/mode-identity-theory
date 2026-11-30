"""The dry run (the merged terms, THE TESTS BEFORE THE FREEZE, test 1, and THE CONTROLS' ceilings; DRIVER_PLAN.md, test 1).

Every round-off control's floor is measured by the same machinery with the cubic off, where each stepper's answer is
exact in exact arithmetic, on development states, at the cutoffs and the longest durations each governs:
- **the multi-level states,** in R1 to R5 at N = 16 and 24: reversibility, the charges, equivariance and the energy at
  each step of the ladder (controls 4, 7, 8 and 9);
- **the rigid floors,** in R1 and R3 at 16 and 24, at each step of the ladder h0 to h0/32: the matched wave's state
  error at t5 and at its largest, which control 5 reads the continuum-started wave's convergence at t5 against, as the
  prototype's dry run does; and the continuum-started wave's energy (control 9), whose floor sets the ten floors above which control 9
  reads a step and, since the terms' amendment of 2026-11-30, the drift line's allowance, twice it. The energy's drift over the run is kept beside its
  maximum, a diagnostic no line reads. With the cubic off these are free waves of a development single-level state on E0, at the steps the rigid point's energy sets. No rigid family
  is evolved or read, so the split's "never at 1 at any cutoff" holds: they are its "single-level states from
  development seeds";
- **control 3's floors,** the free modes, which run with the cubic off already, so the dry run reads their error as
  their floor;
- **the members' charges,** one run for each member slot and cutoff, covering every read there (below);
- **the cubic's algebraic floors,** its phase and right-SU(2) equivariance, at 16, 24 and 32. Control 1 reports them.
  They are computed on the nonzero cubic and set no ceiling, so the zero-map requirement governs the trajectory floors
  alone.

**The members' coverage.** At each member slot and cutoff, the charges' run lasts the longest duration of any read
there, and one free-field step more. It runs at the smallest step any read there takes: that read's h0, by its lower
bound, over its finest ladder step. So its step count and its final time each reach every read's there. The free-field
step bounds every read's h0, so a run rounded up to whole steps, or to whole observation blocks of h0, still ends inside
it. The lower bound is the design's section 5 bound on pinned stationary information alone, without continuing a member:
- a member's carrier has H = lambda m - V4, at most lambda m, since its stationary equation gives
  sum e|c|^2 = lambda m - 4 V4, with m = ||c0||^2 the stored record's, and V4 is at least zero (DERIVED); m lies below
  eps at every registered read, from 0.736 to 0.9996 of it, so lambda eps bounds H, and coverage refuses a read where it
  would not;
- its initial energy is taken a tenth above that, COVER_MARGIN, which covers the perturbation at delta = 1e-5 with room
  (INFERRED);
- the registered run checks each evolution's actual integer step count and step against the completed charges run
  before it starts (check_coverage), and refuses one the run does not reach.

The run is observed every smallest h0 of time there, as the members' runs are. Its record keeps its schedule and the
observations it completed, and check_floors holds both to the schedule coverage builds. The members' charge ceilings
are kept by slot and cutoff.

Its states are drawn by controls.Ctx.rng, [seed, control, slot, N, draw], from the development seed its caller gives.

**The checks:**
- every floor run is planned before any runs, and a plan with a run whose cubic is on is refused before the first;
- check_floors holds the floors whole: their exact keys, as the controls and the members' runs read them, every value a
  finite number at least zero, and each charges run's record its schedule's, with its observations completed;
- check_ceilings holds the ceiling table whole: its exact keys, every value valid, and each equal to qcontrols.ceiling of
  its own floor.

write_guard.py calls both before it writes FROZEN.json."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import qcontrols as qc  # noqa: E402  (puts the prototype on the path, and its context)
import controls as ct  # noqa: E402  (the prototype's, read only)
import loader as ld  # noqa: E402
import score  # noqa: E402

COVER_MARGIN = 0.1            # a member's initial energy taken a tenth above lambda eps, for its step's lower bound
SCHEDULE = ('slot', 'N', 'T', 'margin', 'h', 'steps', 'every', 'reads')     # a charges run's schedule, as coverage builds it
_SIZES = {}


class Refused(Exception):
    """The dry run refused its plan, its floors, a ceiling table or a run its coverage does not reach."""


def free_h0(N):
    """The step at the free-field limit, 1.6/sqrt(N(N+2)), the design's section 5 step with C-bar = 0."""
    return 1.6 / math.sqrt(N * (N + 2))


def sizes(slot, N):
    """The basis's m, r and lowest eigenvalue lambda_0 at a slot and cutoff."""
    if (slot, N) not in _SIZES:
        B = ct.basis.Basis(slot, N)
        _SIZES[(slot, N)] = (B.m, B.r, float(B.levels[0] * (B.levels[0] + 2)))
    return _SIZES[(slot, N)]


def member_slot(stem):
    return ld.FROZEN['cases'][ld.CASES[stem]]['slot']


def member_keys():
    """Every member slot and cutoff the terms read, as '{slot}/{N}'."""
    return {f'{member_slot(stem)}/{N}' for stem, N, _ in ld.reads()}


def step_bound(P, slot, N, lam, eps):
    """A lower bound on a member's h0 by the design's section 5 bound, from pinned stationary information alone: C-bar =
    2 H(0) / ((1 - 0.8^2) lambda_0), with H(0) at most lambda m, which coverage holds below lambda eps, taken at
    lambda eps (1 + COVER_MARGIN), and h0 = 2 (0.8) / w-bar."""
    m, r, lam0 = sizes(slot, N)
    cbar = 2 * lam * eps * (1 + COVER_MARGIN) / ((1 - P['margin'] ** 2) * lam0)
    return P['margin'] * 2 / math.sqrt(N * (N + 2) + 3 * (m / r) * cbar)


def coverage(P):
    """The members' charges runs at the registered sizes, one for each member slot and cutoff: over the longest duration of
    any read there and one free-field step more, its margin, at the smallest step any read there takes, observed every
    smallest h0 of time there. Each read's duration, finest ladder step, h0 bound, step count, m and eps are kept beside
    its run. Refused where a read's m = ||c0||^2 exceeds its eps, since lambda eps would not bound its energy there."""
    rows = {}
    for stem, N, eps in ld.reads():
        p = ld.load(stem, N, eps)
        if not p.m <= p.eps_reached:
            raise Refused(f'{stem} at N = {N}, eps = {eps}: ||c0||^2 = {p.m} exceeds eps = {p.eps_reached}, so lambda eps does not bound H(0)')
        f = score.LADDER[-1] if score.has_ladder(dict(member=stem, N=N, eps=eps)) else 1
        T = ld.duration(p)
        h0 = step_bound(P, member_slot(stem), N, p.lam, p.eps_reached)
        rows.setdefault((member_slot(stem), N), []).append(dict(member=stem, eps=eps, T=T, finest=f, h0_bound=h0,
                                                               free_h0=free_h0(N), steps=int(math.ceil(T * f / h0)),
                                                               m=float(p.m), eps_reached=float(p.eps_reached)))
    out = []
    for (slot, N), rs in sorted(rows.items()):
        T = max(r['T'] for r in rs)
        h = min(r['h0_bound'] / r['finest'] for r in rs)
        every = max(1, int(min(r['h0_bound'] for r in rs) // h))
        margin = free_h0(N)
        out.append(dict(slot=slot, N=N, T=T, margin=margin, h=h, steps=int(math.ceil((T + margin) / h)), every=every, reads=rs))
    return out


def check_coverage(charges, slot, N, steps, h):
    """Refused, before a registered evolution, unless the dry run's completed charges run at its slot and cutoff covers
    it. charges is the dry run's charges table, as check_floors holds it whole; steps and h are the evolution's actual
    integer step count and step. It must step no finer than the charges run, and end no later: steps times h at most the
    charges run's steps times its step, which a run rounded up to whole observation blocks of h0 still meets."""
    rec = charges.get(f'{slot}/{N}') if isinstance(charges, dict) else None
    if not isinstance(rec, dict):
        raise Refused(f'no charges run covers {slot} at N = {N}')
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1 or not qc.valid(h) or not h > 0:
        raise Refused(f'{slot} at N = {N}: an evolution takes a whole number of steps of a step above zero, not {steps!r} of {h!r}')
    if not (h >= rec['h'] and steps * h <= rec['steps'] * rec['h']):
        raise Refused(f"{slot} at N = {N}: {steps} steps of {h:.6g}, ending at {steps * h:.6g}, lie outside the charges run, "
                      f"{rec['steps']} steps of {rec['h']:.6g}, ending at {rec['steps'] * rec['h']:.6g}")


def plan(P, charges):
    """The floor runs, each with its cubic, every one the zero map: the multi-level states, the rigid families at each
    cutoff, control 3's free modes, the charges' runs and, apart, the cubic's algebraic floors."""
    specs = [dict(part='A', slot=s, N=N, cubic_on=False) for s in P['slots'] for N in P['NA']]
    specs += [dict(part='B', slot=s, N=N, cubic_on=False) for N in P['rigid_N'] for s in P['rigid']]
    specs += [dict(part='c3', cubic_on=False)]
    specs += [dict(part='charges', cubic_on=False, **c) for c in charges]
    return specs


def check_plan(specs):
    """Refused, before any run, unless every floor run carries the zero map as its cubic."""
    on = [s for s in specs if s.get('cubic_on') is not False]
    if on:
        raise Refused(f'a floor is the same run with the cubic off; {len(on)} planned with it on, first {on[0]}')


def floor_A(ctx, slot, N):
    A = ct.setup_A(ctx, slot, N)
    r = ct.run_A(A, 'strang', cubic_on=False)
    return dict(rev=r['rev'], charge=max(r['charge'].values()), equiv=max(r['equiv'].values()), energy=r['energy']['max'],
                energy_ladder=ct.energy_ladder(A, 'strang', False, ctx.P), h=A['h'], steps=A['K'])


def floor_B(ctx, slot):
    R = ct.setup_B(ctx, slot)
    out = {}
    for j in range(ctx.P['ladder']):
        m = ct.matched_run(R, 'strang', j, cubic_on=False)
        c = ct.continuum_run(R, 'strang', j, cubic_on=False)
        out[f'{slot}/strang/{j}'] = dict(state_t5=m['t5'], state_max=m['max'], energy=c['energy']['max'],
                                         energy_drift=c['energy']['drift'], h=R['hs'][j], steps=c['steps'])
    return out


def floor_charges(ctx, spec):
    """A development multi-level state in the member slot, with the cubic off, over the coverage's step count at its step,
    its charges observed every smallest h0 of time: their largest change, normalized as control 7 normalizes it, with the
    observations the run completed, counted as they come."""
    A = ct.setup_A(ctx, spec['slot'], spec['N'])
    S, c0, v0 = A['S'], A['c0'], A['v0']
    D = S.D
    Q0, scale = D.charges(c0, v0), np.linalg.norm(c0) * np.linalg.norm(v0)
    worst, seen = [0.0], [0]

    def obs(s, c, v):
        seen[0] += 1
        Q = D.charges(c, v)
        worst[0] = max(worst[0], max(abs(Q[k] - Q0[k]) / (D.norms[k] * scale) for k in Q0))

    ct.evolve('strang', c0, v0, spec['h'], spec['steps'], S, ct.ZERO, None, spec['every'], obs)
    return dict(spec, floor=worst[0], observations=seen[0])


def floor_cubic(ctx, slot, N):
    S = ctx.slot(slot, N, dense=True)
    c = ct.c1_states(ctx, S)[0]
    rng = ctx.rng('dry', slot, N, 0)
    ph = np.exp(2j * np.pi * rng.random())
    q = rng.standard_normal(4)
    Rm = ct.fn.right_rotation(S.B, ct.su2.quat_to_su2(q / np.linalg.norm(q)))
    G0 = S.F.cubic(c)
    nG = np.linalg.norm(G0)
    return dict(phase=float(np.linalg.norm(np.conj(ph) * S.F.cubic(ph * c) - G0) / nG),
                right_su2=float(np.linalg.norm(Rm.conj().T @ S.F.cubic(Rm @ c) - G0) / nG))


def dry(P, charges, out, dev):
    """The dry run: the plan checked before any run, then each part in a context of its own, the rigid families' in one
    for each cutoff. The floors, keyed as the controls and the members' runs read them."""
    specs = plan(P, charges)
    check_plan(specs)
    floors = dict(A={}, B={str(N): {} for N in P['rigid_N']}, c3={}, charges={}, cubic={})
    ctx = qc.QCtx(dict(P), os.path.join(out, 'multi'), dev)
    ctx.log('the dry run: every floor, the cubic off')
    for s in specs:
        if s['part'] == 'A':
            floors['A'][f"{s['slot']}/{s['N']}/strang"] = r = floor_A(ctx, s['slot'], s['N'])
            ctx.log(f"  {s['slot']} N={s['N']}: rev {r['rev']:.1e}, charge {r['charge']:.1e}, equiv {r['equiv']:.1e}, "
                    f"energy ladder {ct.sci(r['energy_ladder'])}")
            ctx.clear()
    for N in P['rigid_N']:
        cb = qc.QCtx(dict(P, NB=N), os.path.join(out, f'rigid_{N}'), dev)
        for s in specs:
            if s['part'] == 'B' and s['N'] == N:
                rows = floor_B(cb, s['slot'])
                floors['B'][str(N)].update(rows)
                cb.log(f"  {s['slot']} N={N}: the matched wave's floor at each step {ct.sci(r['state_max'] for r in rows.values())}")
        cb.clear()
    r3 = ct.c3(ctx, None)
    for row in r3['rows']:
        floors['c3'][f"{row['slot']}/{row['N']}/{row['level']}"] = row['rel']
    ctx.log(f"  control 3's floors: largest {max(floors['c3'].values()):.1e} over {len(floors['c3'])} levels")
    for s in specs:
        if s['part'] == 'charges':
            r = floor_charges(ctx, s)
            floors['charges'][f"{s['slot']}/{s['N']}"] = r
            ctx.log(f"  charges in {s['slot']} at N={s['N']} over {s['steps']} steps of {s['h']:.3g}, every {s['every']}: {r['floor']:.1e}")
            ctx.clear()
    for slot in P['slots']:
        for N in P['N1']:
            floors['cubic'][f'{slot}/{N}'] = r = floor_cubic(ctx, slot, N)
            ctx.log(f"  cubic {slot} N={N}: phase {r['phase']:.1e}, right SU(2) {r['right_su2']:.1e}")
            ctx.clear()
    return floors


def c3_keys(P):
    """The free modes control 3 reads: every level of each slot at each multi-level cutoff but R4's lowest, as the
    prototype's control 3 selects them."""
    out = set()
    for s in P['slots']:
        for N in P['NA']:
            lv = ct.basis.Basis(s, N).levels
            out |= {f'{s}/{N}/{n}' for n in lv if not (s == 'R4' and n == lv[0])}
    return out


def check_floors(floors, P, cover=None):
    """Refused unless the floors are whole: exactly the keys the controls and the members' runs read, and every value a
    finite number at least zero. Each charges run's record must be its schedule's, field for field and of the same type,
    its key its own slot and cutoff, and its observations the ones that schedule completes. The schedule is coverage's
    at the terms' reads, unless a development run names its own."""
    cover = coverage(P) if cover is None else list(cover)
    sched = {f"{c['slot']}/{c['N']}": c for c in cover}
    bad = []

    def keys(name, have, want):
        if set(have) != set(want):
            bad.append(f'{name}: missing {sorted(set(want) - set(have))[:4]}, unexpected {sorted(set(have) - set(want))[:4]}')

    A = floors.get('A', {})
    keys('A', A, {f'{s}/{N}/strang' for s in P['slots'] for N in P['NA']})
    for k, v in A.items():
        lad = v.get('energy_ladder')
        vals = [v.get(x) for x in ('rev', 'charge', 'equiv', 'energy')] + (list(lad) if isinstance(lad, list) else [None])
        if not isinstance(lad, list) or len(lad) != P['ladder'] or not all(qc.valid(x) for x in vals):
            bad.append(f'A {k}: a value out of place')
    B = floors.get('B', {})
    keys('B', B, {str(N) for N in P['rigid_N']})
    for N, t in B.items():
        keys(f'B {N}', t, {f'{s}/strang/{j}' for s in P['rigid'] for j in range(P['ladder'])})
        for k, v in t.items():
            if not all(qc.valid(v.get(x)) for x in ('state_t5', 'state_max', 'energy', 'energy_drift')):
                bad.append(f'B {N} {k}: a value out of place')
    keys('c3', floors.get('c3', {}), c3_keys(P))
    if not all(qc.valid(x) for x in floors.get('c3', {}).values()):
        bad.append('c3: a value out of place')
    ch = floors.get('charges', {})
    keys('charges', ch, set(sched))
    for k, v in ch.items():
        c = sched.get(k)
        if c is None:
            continue
        if not isinstance(v, dict) or not qc.valid(v.get('floor')):
            bad.append(f'charges {k}: its floor out of place')
            continue
        for f in SCHEDULE:
            if type(v.get(f)) is not type(c[f]) or v.get(f) != c[f]:
                bad.append(f'charges {k}: its {f}, {v.get(f)!r}, is not its schedule\'s, {c[f]!r}')
        done = v.get('observations')
        if isinstance(done, bool) or not isinstance(done, int) or done != c['steps'] // c['every']:
            bad.append(f"charges {k}: {done!r} observations completed, not the schedule's {c['steps'] // c['every']}")
    keys('cubic', floors.get('cubic', {}), {f'{s}/{N}' for s in P['slots'] for N in P['N1']})
    for k, v in floors.get('cubic', {}).items():
        if not all(qc.valid(v.get(x)) for x in ('phase', 'right_su2')):
            bad.append(f'cubic {k}: a value out of place')
    if bad:
        raise Refused('the floors are not whole: ' + '; '.join(bad[:6]))


def ceilings(floors):
    """The terms' ceilings from the dry run's floors: the larger of 1e-10 and ten times each floor, for controls 3, 4,
    5's matched wave, 7 and 8 at every key the controls read, and for the members' charges at each slot and cutoff."""
    return dict(c3={k: qc.ceiling(v) for k, v in floors['c3'].items()},
                c4={k: qc.ceiling(v['rev']) for k, v in floors['A'].items()},
                c7={k: qc.ceiling(v['charge']) for k, v in floors['A'].items()},
                c8={k: qc.ceiling(v['equiv']) for k, v in floors['A'].items()},
                c5={N: {k: qc.ceiling(v['state_max']) for k, v in B.items() if k.endswith('/0')} for N, B in floors['B'].items()},
                members_c7={k: qc.ceiling(v['floor']) for k, v in floors['charges'].items()})


def check_ceilings(table, floors, P, cover=None):
    """Refused unless the floors are whole (check_floors) and the ceiling table is theirs: exactly the keys the controls
    and the members' runs read, every value a finite number at least zero, and each equal to qcontrols.ceiling of its own
    floor."""
    check_floors(floors, P, cover)
    want = ceilings(floors)
    bad = []

    def same(name, have, exp):
        if not isinstance(have, dict) or set(have) != set(exp):
            bad.append(f'{name}: missing {sorted(set(exp) - set(have or {}))[:4]}, unexpected {sorted(set(have or {}) - set(exp))[:4]}')
            return
        for k in exp:
            if not qc.valid(have[k]) or have[k] != exp[k]:
                bad.append(f"{name} {k}: {have[k]!r} is not its floor's ceiling, {exp[k]!r}")

    for part in ('c3', 'c4', 'c7', 'c8', 'members_c7'):
        same(part, table.get(part), want[part])
    have5 = table.get('c5')
    if not isinstance(have5, dict) or set(have5) != set(want['c5']):
        bad.append(f"c5: its cutoffs {sorted(have5 or {})} are not {sorted(want['c5'])}")
    else:
        for N in want['c5']:
            same(f'c5 {N}', have5[N], want['c5'][N])
    if bad:
        raise Refused('the ceiling table is not whole: ' + '; '.join(bad[:6]))
