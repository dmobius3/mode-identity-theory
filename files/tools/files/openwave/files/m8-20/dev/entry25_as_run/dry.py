"""The dry run (the merged terms, THE TESTS BEFORE THE FREEZE, test 1, and THE CONTROLS' ceilings; DRIVER_PLAN.md, test 1).

Every round-off control's floor is measured by the same machinery with the cubic off, where each stepper's answer is
exact in exact arithmetic, on development states, at the cutoffs and the longest durations each governs:
- **the multi-level states,** in R1 to R5 at N = 16 and 24: reversibility, the charges, equivariance and the energy at
  each step of the ladder (controls 4, 7, 8 and 9);
- **the rigid floors,** in R1 and R3 at 16 and 24, at each step of the ladder h0 to h0/32: the matched wave's state
  error, and the continuum-started wave's state error at t5 and its energy (controls 5 and 9);
- **control 3's floors,** the free modes, which run with the cubic off already, so the dry run reads their error as
  their floor;
- **the charges over the most steps of any member's run** at each cutoff, from the durations and the ladder, in that
  member's slot, observed every h0 of time (control 7 on the members' runs);
- **the cubic's algebraic floors,** its phase and right-SU(2) equivariance, at 16, 24 and 32. Control 1 reports them.
  They are computed on the nonzero cubic and set no ceiling, so the zero-map requirement governs the trajectory floors
  alone.

Its states are drawn by controls.Ctx.rng, [seed, control, slot, N, draw], from the development seed its caller gives.

**The arms:**
- every floor run is planned before any runs, and a plan with a run whose cubic is on is refused before the first;
- a ceiling table missing a cutoff is refused by check_ceilings, which write_guard.py calls before it writes FROZEN.json.

**The ceilings** are the larger of 1e-10 and ten times each floor (qcontrols.ceiling), for controls 3, 4, 5's matched
wave, 7 and 8, and for the members' charges at each cutoff."""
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

MEMBER_CUTOFFS = (16, 24, 32)


class Refused(Exception):
    """The dry run refused its plan or a ceiling table."""


def free_h0(N):
    """The step at the free-field limit, 1.6/sqrt(N(N+2)), as the terms state it for N = 16, 24 and 32."""
    return 1.6 / math.sqrt(N * (N + 2))


def charge_runs():
    """The charges' floor runs at the registered sizes: at each cutoff, the most steps of any member's run, by
    loader.duration and (R1)'s ladder at the free-field step, in that member's slot, observed every h0 of time. The step
    is smaller at amplitude, so the count is a lower bound."""
    out = {}
    for stem, N, eps in ld.reads():
        T = ld.duration(ld.load(stem, N, eps))
        f = score.LADDER[-1] if score.has_ladder(dict(member=stem, N=N, eps=eps)) else 1
        steps = int(math.ceil(T / (free_h0(N) / f)))
        if N not in out or steps > out[N]['steps']:
            out[N] = dict(slot=ld.FROZEN['cases'][ld.CASES[stem]]['slot'], N=N, steps=steps, every=f, h=free_h0(N) / f,
                          member=stem, eps=eps, T=T)
    return [out[N] for N in MEMBER_CUTOFFS]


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
        out[f'{slot}/strang/{j}'] = dict(state_t5=m['t5'], state_max=m['max'], energy=c['energy']['max'], h=R['hs'][j],
                                         steps=c['steps'])
    return out


def floor_charges(ctx, spec):
    """A development multi-level state in the member's slot, with the cubic off, over the member's step count at its
    step, its charges observed every h0 of time: their largest change, normalized as control 7 normalizes it."""
    A = ct.setup_A(ctx, spec['slot'], spec['N'])
    S, c0, v0 = A['S'], A['c0'], A['v0']
    D = S.D
    Q0, scale = D.charges(c0, v0), np.linalg.norm(c0) * np.linalg.norm(v0)
    worst = [0.0]

    def obs(s, c, v):
        Q = D.charges(c, v)
        worst[0] = max(worst[0], max(abs(Q[k] - Q0[k]) / (D.norms[k] * scale) for k in Q0))

    ct.evolve('strang', c0, v0, spec['h'], spec['steps'], S, ct.ZERO, None, spec['every'], obs)
    return dict(spec, floor=worst[0], observations=spec['steps'] // spec['every'])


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
    for each cutoff. The floors, keyed as the controls read them."""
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
            floors['charges'][str(s['N'])] = r
            ctx.log(f"  charges at N={s['N']} in {s['slot']} over {s['steps']} steps, every {s['every']}: {r['floor']:.1e}")
            ctx.clear()
    for slot in P['slots']:
        for N in P['N1']:
            floors['cubic'][f'{slot}/{N}'] = r = floor_cubic(ctx, slot, N)
            ctx.log(f"  cubic {slot} N={N}: phase {r['phase']:.1e}, right SU(2) {r['right_su2']:.1e}")
            ctx.clear()
    return floors


def ceilings(floors):
    """The terms' ceilings from the dry run's floors: the larger of 1e-10 and ten times each floor, for controls 3, 4,
    5's matched wave, 7 and 8 at every key the controls read, and for the members' charges at each cutoff."""
    return dict(c3={k: qc.ceiling(v) for k, v in floors['c3'].items()},
                c4={k: qc.ceiling(v['rev']) for k, v in floors['A'].items()},
                c7={k: qc.ceiling(v['charge']) for k, v in floors['A'].items()},
                c8={k: qc.ceiling(v['equiv']) for k, v in floors['A'].items()},
                c5={N: {k: qc.ceiling(v['state_max']) for k, v in B.items() if k.endswith('/0')} for N, B in floors['B'].items()},
                members_c7={N: qc.ceiling(v['floor']) for N, v in floors['charges'].items()})


def check_ceilings(table, P, member_cutoffs=MEMBER_CUTOFFS):
    """Refused unless the table holds every slot and cutoff the controls and the members read: controls 4, 7 and 8 at
    each slot and multi-level cutoff, control 3 at each, control 5 at each rigid slot and cutoff, and the members'
    charges at each of their cutoffs. write_guard.py calls this before it writes FROZEN.json."""
    want_A = {(s, N) for s in P['slots'] for N in P['NA']}
    for part in ('c3', 'c4', 'c7', 'c8'):
        have = {(k.split('/')[0], int(k.split('/')[1])) for k in table.get(part, {})}
        if want_A - have:
            raise Refused(f'the ceiling table lacks control {part[1:]} at {sorted(want_A - have)}')
    for N in P['rigid_N']:
        have = {k.split('/')[0] for k in table.get('c5', {}).get(str(N), {})}
        if set(P['rigid']) - have:
            raise Refused(f'the ceiling table lacks control 5 at N = {N} in {sorted(set(P["rigid"]) - have)}')
    missing = [N for N in member_cutoffs if str(N) not in table.get('members_c7', {})]
    if missing:
        raise Refused(f"the ceiling table lacks the members' charges at N = {missing}")
