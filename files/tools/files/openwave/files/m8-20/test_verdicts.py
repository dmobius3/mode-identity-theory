"""Every verdict path, the part that needs no driver (the merged terms, THE TESTS BEFORE THE FREEZE, test 4; DRIVER_PLAN.md,
§ The tests). Case: synthetic, and the loader on two pinned stored records. Each registered outcome is a synthetic record
of what a read measured, scored by score.py against a reference built apart from it, and each verdict path a synthetic run
record; the test asserts what the terms give each. A record carrying references of its own, a flag or a Krein result
out of place, an h0 not finite or not the one fixed, a member under another slot, a missing or failed N = 16
dependency, an obligation met by a report, an item whose 'passed' or 'scored' is not a bool, and a point stopped early,
whose record holds only what it reached, are among the outcomes: nothing may pass by omission, and nothing a stop
prevented is counted against it. Two cases read the loader's real references, on M8.16.1's pinned stored records, with no
evolution: their schema, and P5's groups, which N = 16 and 24 store in different orders. Control 9's drift line, as the terms
read it since the answer of 2026-11-30 on #512, has its three outcomes as synthetic steps and rows of qcontrols.drift_step
and drift_row, with their verdicts at the common gates: a drift within 1e-2 of the oscillation passes, a drift within twice
the floor alone passes and is reported so, and a drift beyond both fails. Each arm mutates a temporary copy of score.py, or
of qcontrols.py for control 9's drift, once, and the case it targets must then turn red. THE READ's step 1, member.member_state,
runs on stand-ins for the instrument, since no member is continued before the registered run: a recording stand-in
returns the stored point's own groups, read-only, and each case plants one miss, which must be a failed admission with
its field named; its arms mutate a temporary copy of member.py.

Usage: python3 -I -B test_verdicts.py"""
import copy
import importlib.util
import math
import os
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score  # noqa: E402  (the code under test)
import loader  # noqa: E402  (the reference's real schema, from the pinned stored records; nothing evolves)
import qcontrols as qc  # noqa: E402  (control 9's drift line, as the amended terms read it; nothing evolves)
import member as mbr  # noqa: E402  (THE READ's step 1, on stand-ins: no member is continued or evolved)


def module_from(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---- synthetic references and records ----------------------------------------------------------------------------
def imag_ref(index=0, stored_im=0.0205, lead_im=0.02, sign=1, size=1, next_order=None, kappa_s=None):
    return dict(index=index, cls='imag', size=size, sign=sign, stored=[0.0, stored_im], lead=[0.0, lead_im],
                stored_dev=abs(stored_im - lead_im) / abs(lead_im), next_order=next_order, kappa_s=kappa_s)


def real_ref(index=0, stored_re=0.0101, lead_re=0.01, size=3):
    return dict(index=index, cls='real', size=size, sign=None, stored=[stored_re, 0.0], lead=[lead_re, 0.0],
                stored_dev=abs(stored_re - lead_re) / abs(lead_re), next_order=None, kappa_s=None)


def complex_ref(index=1, stored=(0.000545, 0.000152), lead=(0.00054, 0.00015)):
    s, l = complex(*stored), complex(*lead)
    return dict(index=index, cls='complex', size=1, sign=None, stored=list(stored), lead=list(lead), stored_dev=abs(s - l) / abs(l), next_order=None, kappa_s=None)


def reads_for(groups, fs, E0, floors, hw0):
    """Reads whose errors fall as E0/f^2 from each group's stored centre, a ratio of exactly 4."""
    out = []
    for f in fs:
        cen = []
        for g in groups:
            s, d = complex(*g['stored']), E0 / f ** 2
            cen.append([s.real + d, s.imag] if g['cls'] == 'real' else [s.real, s.imag + d])
        out.append(dict(f=f, hw=hw0 / f, centres=cen, floors=[floors] * len(groups),
                        krein=[[g['sign'], True] if g['cls'] == 'imag' else None for g in groups]))
    return out


def ladder_point(m, E0=2e-3, floors=1e-9, hw0=1.6, groups=None, member='C2a', eps=1.0, eps_reached=1.0):
    """A point on a ladder at N = 16, with its reference in p['_ref'] and the h0 fixed for it in p['_h0']: b_g = 2e-5 for
    the default group."""
    groups = groups or [imag_ref()]
    return dict(member=member, slot='R4', N=16, eps=eps, ladder=True, h0=0.08, admission=dict(ok=True, why=None), past_cbar=False,
                reads=reads_for(groups, m.LADDER, E0, floors, hw0), _h0=0.08,
                _ref=dict(member=member, slot='R4', N=16, eps=eps, eps_reached=eps_reached, groups=groups))


def dep16_for(m, member='C2a', eps=1.0, E0=5e-5):
    """The N = 16 dependency: the score of a passing point of that member and amplitude, its error at h0 E0."""
    r = scored(m, ladder_point(m, E0=E0, member=member, eps=eps, eps_reached=eps))
    assert r['passed'], r['outcomes']
    return r


def noladder_point(m, member='C2a', eps=1.0, err=4e-5, dep=True):
    """N = 24 without a ladder: |e(h0)| = err, and the dependency's error 5e-5 at h16 = 0.08, so the allowance is
    b_g + 2 (5e-5)(0.05/0.08)^2 = 5.9e-5."""
    g = imag_ref()
    s = g['stored'][1]
    p = dict(member=member, slot='R4', N=24, eps=eps, ladder=False, h0=0.05,
             admission=dict(ok=True, why=None), past_cbar=False,
             reads=[dict(f=1, hw=0.08, centres=[[0.0, s + err]], floors=[1e-9], krein=[[1, True]])], _h0=0.05,
             _ref=dict(member=member, slot='R4', N=24, eps=eps, eps_reached=eps, groups=[g]))
    if dep:
        p['_dep'] = dep16_for(m, member, eps)
    return p


def read_of(p, f):
    return next(r for r in p['reads'] if r['f'] == f)


def scored(m, p):
    rec = {k: v for k, v in p.items() if not k.startswith('_')}
    return m.score_point(rec, p['_ref'], p.get('_dep'), h0=p['_h0'])


def kinds(m, p):
    return [o['kind'] for o in scored(m, p)['outcomes']]


def whys(m, p):
    return [o['why'] for o in scored(m, p)['outcomes']]


def P_pass(m):
    k = kinds(m, ladder_point(m))
    return k == [], f'outcomes {k}'


def P_admission(m):
    p = ladder_point(m)
    p['admission'] = dict(ok=False, why='step 1: the recomputed lambda misses the stored one by 3e-9 relative')
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_cbar(m):
    p = ladder_point(m)
    p['past_cbar'] = True
    k = kinds(m, p)
    return k == ['past C-bar'], f'outcomes {k}'


def P_missing(m):
    """A point that claims its admission and no stop, but lacks a read of its ladder: it fails its admission, since
    nothing passes by omission."""
    p = ladder_point(m)
    p['reads'] = [r for r in p['reads'] if r['f'] != 16]
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_unresolved(m):
    p = ladder_point(m, E0=1.5e-2)
    read_of(p, 32)['floors'] = [3e-6]
    k = kinds(m, p)
    return k == ['Unresolved'], f'outcomes {k}'


def P_value(m):
    k = kinds(m, ladder_point(m, E0=3e-2))
    return k and set(k) == {'failed value'}, f'outcomes {k}'


def P_ratio(m):
    p = ladder_point(m)
    l8, l16 = (read_of(p, f)['centres'][0][1] for f in (8, 16))
    read_of(p, 32)['centres'][0][1] = l16 - (l8 - l16) / 5
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_window(m):
    k = kinds(m, ladder_point(m, hw0=2.4))
    return k == ['no eligible ratio'], f'outcomes {k}'


def P_floors(m):
    p = ladder_point(m)
    read_of(p, 16)['floors'] = [3e-6]
    k = kinds(m, p)
    return k == ['no eligible ratio'], f'outcomes {k}'


def P_finer(m):
    p = ladder_point(m)
    read_of(p, 8)['floors'] = [5e-6]
    k = kinds(m, p)
    return k == [], f'outcomes {k}'


def P_sign(m):
    p = ladder_point(m)
    for r in p['reads']:
        r['krein'] = [[-1, True]]
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_definite(m):
    p = ladder_point(m, groups=[imag_ref(sign=-1, size=2)])
    read_of(p, 1)['krein'] = [[0, False]]      # the double group's form indefinite at h0, as the Krein arm reads it
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_r2(m):
    p = ladder_point(m)
    p['_ref']['groups'][0]['stored_dev'] = 0.03
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_noladder(m):
    k = kinds(m, noladder_point(m))
    return k == [], f'outcomes {k}'


def P_real(m):
    k = kinds(m, ladder_point(m, E0=1e-3, groups=[real_ref()]))
    return k == [], f'outcomes {k}'


def P_quartet(m):
    k = kinds(m, ladder_point(m, E0=2e-4, groups=[complex_ref(index=0)]))
    return k == [], f'outcomes {k}'


def P_two(m):
    p = ladder_point(m, E0=2e-4, groups=[imag_ref(), complex_ref()])
    read_of(p, 32)['centres'][0][1] += 3e-5
    w = whys(m, p)
    return bool(w) and all(x.startswith('group 0') for x in w), f'outcomes {[x[:7] for x in w]}'


def P_two_second(m):
    p = ladder_point(m, E0=2e-4, groups=[imag_ref(), complex_ref()])
    read_of(p, 32)['centres'][1][1] += 1e-6
    w = whys(m, p)
    return bool(w) and all(x.startswith('group 1') for x in w), f'outcomes {[x[:7] for x in w]}'


def P_reports(m):
    """Every read reported, the two-term residual on M8.16.1's own kappa_s at the stored reached amplitude off the nominal
    one, and the next-order floor at N = 24."""
    p = ladder_point(m, groups=[imag_ref(next_order=[0.0, 0.5], kappa_s=[0.0, 0.0201])], eps_reached=0.9999998)
    r = scored(m, p)
    by = r['groups'][0]['by_read']
    c, e = complex(*read_of(p, 32)['centres'][0]), 0.9999998
    want = abs(c - e * 0.0201j - e ** 2 * 0.5j) / (e * 0.0201)      # M8.16.1's kappa_s, apart from L_g's 0.02
    s = scored(m, noladder_point(m))
    ok = (sorted(map(int, by)) == [1, 8, 16, 32] and all({'error', 'deviation', 'stored_dev', 'floor', 'krein', 'two_term'} <= set(x) for x in by.values())
          and abs(by['32']['two_term'] - want) <= 1e-12 * want and 'next_order_floor' not in r and abs(s['next_order_floor'][0] - 4e-5) <= 1e-12)
    return ok, f"steps {sorted(map(int, by))}; residual {by['32']['two_term']:.9g} against {want:.9g}; next-order floor {s.get('next_order_floor')}"


def P_no_residual(m):
    r = scored(m, ladder_point(m))
    return all('two_term' not in x for x in r['groups'][0]['by_read'].values()), 'a group without a next-order value reports no residual'


def P_no_groups(m):
    p = ladder_point(m)
    p['_ref']['groups'] = []
    for r in p['reads']:
        r['centres'], r['floors'], r['krein'] = [], [], []
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_short(m):
    p = ladder_point(m)
    p['_ref']['groups'].append(real_ref(index=1))     # the reference holds a group the record does not
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_own_refs(m):
    """A record carrying a stored centre of its own, shifted with its reads by half the leading order."""
    p = ladder_point(m)
    p['groups'] = [dict(imag_ref(stored_im=0.0305))]
    for r in p['reads']:
        r['centres'][0][1] += 0.01
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_wrong_ref(m):
    p = ladder_point(m)
    p['_ref']['N'] = 24
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_twice(m):
    p = ladder_point(m)
    wrong = copy.deepcopy(read_of(p, 32))
    wrong['centres'][0][1] += 1e-3
    p['reads'].insert(0, wrong)
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_ladder_flag(m):
    k = kinds(m, noladder_point(m, member='C2b', eps=2.0))     # (R1) places a ladder at C2b at eps = 2, N = 24
    return k == ['failed admission'], f'outcomes {k}'


def P_bad_class(m):
    p = ladder_point(m)
    p['_ref']['groups'][0]['cls'] = 'imaginary'
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_bad_sign(m):
    p = ladder_point(m)
    p['_ref']['groups'][0]['sign'] = None
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_negative_floor(m):
    p = ladder_point(m)
    read_of(p, 16)['floors'] = [-1e-9]
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_nan(m):
    p = ladder_point(m)
    read_of(p, 8)['hw'] = math.nan
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_dep_missing(m):
    k = kinds(m, noladder_point(m, dep=False))
    return k == ['failed admission'], f'outcomes {k}'


def P_dep_failed(m):
    p = noladder_point(m)
    p['_dep'] = dict(p['_dep'], passed=False)
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_dep_other(m):
    p = noladder_point(m)
    p['_dep'] = dict(p['_dep'], eps=2.0)
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_dep_inflated(m):
    """A large error at N = 24 fails against the allowance its true dependency gives, whatever a record might claim."""
    p = noladder_point(m, err=2e-4)
    k = kinds(m, p)
    return k and set(k) == {'failed value'}, f'outcomes {k}'


def L_reference(m):
    """loader.reference on two pinned stored records, P5 and C2a at eps = 1, N = 16: its schema, the slot M8.16.1 froze
    for each, R4, its next-order values and kappa_s where M8.16.1 froze them and only there, each as FROZEN.json writes
    it, and a record built on it scored as passing, with its residuals."""
    out = []
    for stem in ('P5', 'C2a'):
        sp = loader.load(stem, 16, 1.0)
        ref = loader.reference(sp)
        lead = loader.leading(stem, sp.eps_reached)
        gs = ref['groups']
        ok = (ref['member'] == stem and ref['slot'] == 'R4' and ref['N'] == 16 and ref['eps'] == 1.0 and ref['eps_reached'] == sp.eps_reached
              and len(gs) == len(lead) == len(sp.groups) and sorted(g['index'] for g in gs) == list(range(len(lead)))
              and all(set(g) == {'index', 'cls', 'size', 'sign', 'stored', 'lead', 'stored_dev', 'next_order', 'kappa_s'} for g in gs)
              and all(abs(g['stored_dev'] - abs(complex(*g['stored']) - complex(*g['lead'])) / abs(complex(*g['lead']))) == 0 for g in gs)
              and all((g['sign'] in (-1, 1)) == (g['cls'] == 'imag') for g in gs))
        has_no = [g['next_order'] is not None for g in gs]
        ok = ok and (all(has_no) if stem == 'P5' else not any(has_no))
        fz = {x['spectrum_index']: x for x in loader.FROZEN['cases'][loader.CASES[stem]].get('next_order', {}).get('16', [])}
        ok = ok and all((g['kappa_s'] is None) == (g['next_order'] is None) for g in gs) and all(
            g['next_order'] == [float(v) for v in fz[g['index']]['c_g']] and g['kappa_s'] == [float(v) for v in fz[g['index']]['kappa_s']]
            for g in gs if g['next_order'] is not None)
        b = [m.rc.tolerance(complex(*g['lead'])) for g in gs]
        reads = []
        for f in m.LADDER:
            cen = []
            for g, bg in zip(gs, b):
                s, d = complex(*g['stored']), 50 * bg / f ** 2
                cen.append([s.real + d, s.imag] if g['cls'] == 'real' else [s.real, s.imag + d])
            reads.append(dict(f=f, hw=1.6 / f, centres=cen, floors=[1e-15] * len(gs), krein=[[g['sign'], True] if g['cls'] == 'imag' else None for g in gs]))
        rec = dict(member=stem, slot='R4', N=16, eps=1.0, ladder=True, h0=0.08, admission=dict(ok=True, why=None), past_cbar=False, reads=reads)
        r = m.score_point(rec, ref, h0=0.08)
        resid = [('two_term' in x) for row in r['groups'] for x in row['by_read'].values()]
        ok = ok and r['passed'] and (all(resid) if stem == 'P5' else not any(resid))
        out.append(f"{stem}: {len(gs)} groups, next-order {sum(has_no)}, {'passed' if r['passed'] else r['outcomes']}")
        if not ok:
            return False, '; '.join(out)
    return True, '; '.join(out)


def P_h0(m):
    """A point without a ladder whose h0 is not finite, as fixed: refused, though its error 2e-4 lies outside its true
    allowance."""
    p = noladder_point(m, err=2e-4)
    p['h0'] = p['_h0'] = math.inf
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_h0_ladder(m):
    """On a ladder, an h0 not a number, below zero or zero, each as fixed: each refused."""
    out = []
    for h in (math.nan, -0.08, 0.0):
        p = ladder_point(m)
        p['h0'] = p['_h0'] = h
        out.append(kinds(m, p))
    return out == [['failed admission']] * 3, f'outcomes {out}'


def P_h0_inflated(m):
    """The record's h0 ten times the one fixed before its evolution, which would widen the allowance a hundredfold, from
    5.9e-5 to 3.9e-3, past its error of 2e-4: refused."""
    p = noladder_point(m, err=2e-4)
    p['h0'] = 0.5
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_flags(m):
    """A flag held as a string, the admission's 'false', past C-bar's 'false' and the ladder's 'True': each refused, none
    read as true."""
    out = []
    for edit in (lambda p: p['admission'].update(ok='false'), lambda p: p.update(past_cbar='false'), lambda p: p.update(ladder='True')):
        p = ladder_point(m)
        edit(p)
        out.append(kinds(m, p))
    return out == [['failed admission']] * 3, f'outcomes {out}'


def P_krein(m):
    """A Krein result out of place at one read: definiteness held as 'False', a sign of 2, an imaginary group with none,
    and a real triple carrying one: each refused, none read as a measurement."""
    out = []
    for groups, E0, k in (([imag_ref()], 2e-3, [1, 'False']), ([imag_ref()], 2e-3, [2, True]), ([imag_ref()], 2e-3, None),
                          ([real_ref()], 1e-3, [1, True])):
        p = ladder_point(m, E0=E0, groups=groups)
        read_of(p, 16)['krein'] = [k]
        out.append(kinds(m, p))
    return out == [['failed admission']] * 4, f'outcomes {out}'


def P_centre(m):
    """A centre with three components: refused, not read by its first two."""
    p = ladder_point(m)
    read_of(p, 32)['centres'][0] = read_of(p, 32)['centres'][0] + [0.0]
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_wrong_slot(m):
    """C2a, an R4 member, labelled R2: refused, so that its result cannot reach R2's verdict."""
    p = ladder_point(m)
    p['slot'] = 'R2'
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def L_cross_cutoff(m):
    """P5 at eps = 1 on its pinned stored records at N = 16 and 24, which store its groups in different orders: a point at
    N = 24 takes each group's allowance from the N = 16 group of its own spectrum index, each with an error of its own."""
    refs = {N: loader.reference(loader.load('P5', N, 1.0)) for N in (16, 24)}
    order = {N: [g['index'] for g in refs[N]['groups']] for N in refs}
    h16, h24 = 0.08, 0.05

    def tol(g):
        return m.rc.tolerance(complex(*g['lead']))

    def record(N, fs, d, h0):
        gs = refs[N]['groups']
        reads = []
        for f in fs:
            cen = []
            for g in gs:
                s, x = complex(*g['stored']), d(g) / f ** 2
                cen.append([s.real + x, s.imag] if g['cls'] == 'real' else [s.real, s.imag + x])
            reads.append(dict(f=f, hw=1.6 / f, centres=cen, floors=[1e-15] * len(gs),
                              krein=[[g['sign'], True] if g['cls'] == 'imag' else None for g in gs]))
        return dict(member='P5', slot='R4', N=N, eps=1.0, ladder=N == 16, h0=h0, admission=dict(ok=True, why=None),
                    past_cbar=False, reads=reads)
    dep = m.score_point(record(16, m.LADDER, lambda g: 50 * (1 + g['index']) * tol(g), h16), refs[16], h0=h16)
    r = m.score_point(record(24, m.LADDER[:1], lambda g: 0.0, h24), refs[24], dep, h0=h24)
    e16 = {x['index']: x['by_read']['1']['error'] for x in dep['groups']}
    want = {g['index']: tol(g) + 2 * e16[g['index']] * (h24 / h16) ** 2 for g in refs[24]['groups']} if dep['passed'] else {}
    got = {x['index']: x['bound'] for x in r['groups']}
    ok = (order[16] != order[24] and dep['passed'] and r['passed'] and len(set(e16.values())) == len(e16) == 3
          and sorted(got) == sorted(want) and all(abs(got[i] - want[i]) <= 1e-15 * want[i] for i in want))
    shown = ', '.join(f'{i}: {got[i]:.4g}' for i in sorted(got))
    return ok, f'stored orders {order[16]} at N = 16 and {order[24]} at N = 24; allowances by index {shown}'


def P_continuation(m):
    """Step 1's continuation failed before any evolution: no h0 was fixed and no read made, and the record says so. Its
    failed admission keeps its own reason, and no step, h0 or read is asked of it."""
    p = ladder_point(m)
    why = 'step 1: the continuation stopped at eps = 0.62 of 1'
    p['admission'] = dict(ok=False, why=why)
    del p['h0'], p['reads']
    p['_h0'] = None
    r = scored(m, p)
    got = [(o['kind'], o['why']) for o in r['outcomes']]
    return got == [('failed admission', why)] and r['passed'] is False, f'outcomes {got}'


def P_cbar_short(m):
    """A run past C-bar that stopped before h0/32, so its record lacks that read: the run past C-bar is its outcome, and the
    read its stop prevented is not counted against it."""
    p = ladder_point(m)
    p['past_cbar'] = True
    p['reads'] = [r for r in p['reads'] if r['f'] != 32]
    k = kinds(m, p)
    return k == ['past C-bar'], f'outcomes {k}'


def P_admission_reason(m):
    """A failed admission that names no reason, None or empty: refused, since the record must name the failure."""
    out = []
    for why in (None, ''):
        p = ladder_point(m)
        p['admission'] = dict(ok=False, why=why)
        out.append(whys(m, p))
    ok = all(len(w) == 1 and isinstance(w[0], str) and w[0].startswith('the record:') for w in out)
    return ok, f'outcomes {out}'


def P_bool_number(m):
    """A number held as a bool, a floor of True and a centre's real part of False: each refused, neither read as 1 or 0."""
    out = []
    for edit in (lambda p: read_of(p, 16).update(floors=[True]), lambda p: read_of(p, 32)['centres'][0].__setitem__(0, False)):
        p = ladder_point(m)
        edit(p)
        out.append(kinds(m, p))
    return out == [['failed admission']] * 2, f'outcomes {out}'


# ---- synthetic runs ----------------------------------------------------------------------------------------------
def item(check, where, passed=True, scored=True):
    return dict(check=check, where=where, passed=passed, scored=scored, why='' if passed else 'synthetic failure')


OWED = dict(common=[('control 1', 'R1 to R5'), ('control 2', 'R1 to R5'), ('controls 3, 4, 7, 8, 9', 'R1 and R3'),
                    ('control 5', 'R1 N=16'), ('control 6', 'R1 N=16'), ('arm: the kick', 'R1 N=16'),
                    ('arm: the broken pair', 'C3 eps=2 N=16'), ('arm: the Krein sign', 'T3/R4 eps=1 N=16')],
            R2=[('controls 3, 4, 7, 8, 9', 'R2'), ('C2b', 'eps=1 N=16')],
            R4=[('controls 3, 4, 7, 8, 9', 'R4'), ('C3', 'eps=2 N=16'), ('T3/R4', 'eps=1 N=16'), ('C2a', 'eps=1 N=16')],
            R5=[('controls 3, 4, 7, 8, 9', 'R5'), ('C2a/R5', 'eps=1 N=16')])


def green_run():
    return {k: [item(c, w) for c, w in v] for k, v in OWED.items()}


def V_all(m):
    v = m.verdict(green_run(), OWED)
    return all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in m.SLOTS) and v['stopped'] is None, v['text']


def V_common(m):
    run = green_run()
    run['common'][1]['passed'] = False
    v = m.verdict(run, OWED)
    return v['stopped'] == 'run' and all(v['slots'][s]['verdict'] == 'NOT QUALIFIED' and v['slots'][s]['check'] == 'control 2'
                                         for s in m.SLOTS), v['text']


def V_arm(m):
    run = green_run()
    run['common'][6]['passed'] = False
    v = m.verdict(run, OWED)
    return v['stopped'] == 'run' and all(v['slots'][s]['verdict'] == 'NOT QUALIFIED' for s in m.SLOTS), v['text']


def V_apart(m):
    run = green_run()
    run['R2'][1]['passed'] = False
    v = m.verdict(run, OWED)
    want = dict(R1='QUALIFIED', R2='NOT QUALIFIED', R3='QUALIFIED', R4='QUALIFIED', R5='QUALIFIED')
    return {s: v['slots'][s]['verdict'] for s in m.SLOTS} == want, v['text']


def V_members_c1(m):
    run = green_run()
    run['common'].append(item('control 1', 'at the members: C2a eps=1 N=16, last observation', passed=False))
    v = m.verdict(run, OWED)
    return v['stopped'] == 'run' and all(v['slots'][s]['verdict'] == 'NOT QUALIFIED' for s in m.SLOTS), v['text']


def V_report(m):
    run = green_run()
    run['R4'].append(item("Verlet's cross-check", 'C2a eps=1 N=16', passed=False, scored=False))
    v = m.verdict(run, OWED)
    return all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in m.SLOTS), v['text']


def V_incomplete(m):
    run = green_run()
    run['R5'] = run['R5'][:1]
    v = m.verdict(run, OWED)
    return v['slots']['R5']['verdict'] == 'NOT QUALIFIED' and v['slots']['R4']['verdict'] == 'QUALIFIED', v['text']


def V_gates_incomplete(m):
    run = green_run()
    run['common'] = run['common'][:-1]
    v = m.verdict(run, OWED)
    return all(v['slots'][s]['verdict'] == 'NOT QUALIFIED' for s in m.SLOTS), v['text']


def V_owed_report(m):
    run = green_run()
    run['R2'][0].update(passed=False, scored=False)
    v = m.verdict(run, OWED)
    return v['slots']['R2']['verdict'] == 'NOT QUALIFIED' and v['slots']['R4']['verdict'] == 'QUALIFIED', v['text']


def V_owed_invalid(m):
    out = []
    for owed in (dict(OWED, R5=[]), {k: v for k, v in OWED.items() if k != 'R5'}, dict(OWED, R2=OWED['R2'] + OWED['R2'][:1])):
        try:
            m.verdict(green_run(), owed)
            out.append('accepted')
        except ValueError:
            out.append('refused')
    return out == ['refused'] * 3 and m.complete([], []) is False, f'nothing owed, a part missing, an entry twice: {out}'


def V_items_bool(m):
    run = green_run()
    run['R4'][0]['passed'] = np.bool_(True)        # numpy's bool, as a comparison of arrays returns it
    try:
        m.verdict(run, OWED)
        return False, 'accepted'
    except ValueError as e:
        return True, f'refused: {str(e)[:60]}'


def V_scored_bool(m):
    """'scored' out of place: on a required item that passed, as 'false', which truthiness would count toward its
    obligation; and on a failed item, as None, which truthiness would keep from stopping its slot. Each is refused by the
    verdict and by stops(), while a legitimate unscored report beside them is accepted by both."""
    def run_with(edit):
        run = green_run()
        run['R4'].append(item("Verlet's cross-check", 'C2a eps=1 N=16', passed=False, scored=False))
        edit(run)
        return run
    out = []
    for edit in (lambda r: r['R4'][0].update(scored='false'), lambda r: r['R4'][2].update(passed=False, scored=None)):
        for call in (lambda r: m.verdict(r, OWED), m.stops):
            try:
                call(run_with(edit))
                out.append('accepted')
            except ValueError:
                out.append('refused')
    legit = run_with(lambda r: None)
    alone = m.verdict(legit, OWED)['slots']['R4']['verdict'] == 'QUALIFIED' and m.stops(legit) == (None, set())
    return out == ['refused'] * 4 and alone, f"'false' and None, at the verdict and at stops(): {out}; the report alone accepted: {alone}"


def V_stops_items(m):
    """stops(), which the driver calls during the run, refuses numpy's bool as the verdict does."""
    run = green_run()
    run['R4'][0]['passed'] = np.bool_(True)
    try:
        m.stops(run)
        return False, 'accepted'
    except ValueError as e:
        return True, f'refused: {str(e)[:60]}'


def V_stops(m):
    run = green_run()
    run['R4'][2]['passed'] = False
    a = m.stops(run)
    run['common'][0]['passed'] = False
    b = m.stops(run)
    return (a == (None, {'R4'}) and b == ('run', set(m.SLOTS)),
            f'after an R4 failure {a[0]}, {sorted(a[1])}; after a common one {b[0]}, {sorted(b[1])}')


# ---- control 9's drift, as the terms read it since the answer of 2026-11-30: three outcomes, and their verdicts ----
FLOOR = 1.0e-13                # a floor of the dry run's scale; every oscillation and drift below is given in floors


def step_in_floors(q, A, D):
    return q.drift_step(A * FLOOR, D * FLOOR, FLOOR, q.QREG)


def row_in_floors(q, A, D):
    hs = [0.0641 / 2 ** j for j in range(q.QREG['ladder'])]
    return q.drift_row('R1', 'strang', hs, [a * FLOOR for a in A], [d * FLOOR for d in D], [FLOOR] * len(A), q.QREG)


def C_line(q):
    s = step_in_floors(q, 1000.0, 5.0)
    return (s['read'] is True and s['within_line'] is True and s['within_allowance'] is False and s['ok'] is True and s['on_allowance'] is False,
            f"1,000 floors, a drift of 5: line {s['line'] / FLOOR:.3g}, allowance {s['allowance'] / FLOOR:.3g}, ok {s['ok']}, on the allowance {s['on_allowance']}")


def C_allowance(q):
    s = step_in_floors(q, 13.2, 1.09)
    r = row_in_floors(q, [1e5, 1e4, 1e3, 228.0, 13.2, 1.1], [0.3, 0.3, 0.5, 0.6, 1.09, 0.8])
    return (s['read'] is True and s['within_line'] is False and s['within_allowance'] is True and s['ok'] is True and s['on_allowance'] is True
            and r['ok'] is True and r['on_allowance'] == [4],
            f"13.2 floors, a drift of 1.09: line {s['line'] / FLOOR:.3g}, allowance {s['allowance'] / FLOOR:.3g}, ok {s['ok']}, on the allowance {s['on_allowance']}; "
            f"in a row, ok {r['ok']}, reported on the allowance at steps {r['on_allowance']}")


def C_beyond(q):
    a, b = step_in_floors(q, 13.2, 2.5), step_in_floors(q, 1000.0, 12.0)
    return (a['read'] is True and a['ok'] is False and a['on_allowance'] is False and b['read'] is True and b['ok'] is False,
            f"13.2 floors with 2.5: ok {a['ok']}; 1,000 floors with 12: ok {b['ok']}")


def C_both(q):
    s = step_in_floors(q, 150.0, 1.2)
    return (s['within_line'] is True and s['within_allowance'] is True and s['ok'] is True and s['on_allowance'] is False,
            f"150 floors, a drift of 1.2, inside both lines: ok {s['ok']}, labelled {s['on_allowance']}")


def C_unread(q):
    s = step_in_floors(q, 9.0, 5.0)
    return (s['read'] is False and s['ok'] is True and s['on_allowance'] is False,
            f"9 floors, a drift of 5: read {s['read']}, ok {s['ok']}")


def C_invalid(q):
    bad = [(float('nan'), 1e-14, FLOOR), (1e-12, float('inf'), FLOOR), (1e-12, 1e-14, -FLOOR), (True, 1e-14, FLOOR), (1e-12, None, FLOOR)]
    res = [q.drift_step(A, D, F, q.QREG) for A, D, F in bad]
    return (all(r['ok'] is False and r['invalid'] is True for r in res), f"{sum(not r['ok'] for r in res)} of {len(res)} invalid measurements fail")


def C_nan(q):
    s = q.drift_step(float('nan'), 1e-14, FLOOR, q.QREG)
    return (s['ok'] is False and s['invalid'] is True, f"a NaN oscillation: ok {s['ok']}, invalid {s['invalid']}")


def C_row(q):
    A, D = [1e5, 150.0, 13.2, 9.0, 16.4, 13.2], [5.0, 1.2, 1.09, 5.0, 0.74, 2.5]
    bad = row_in_floors(q, A, D)
    good = row_in_floors(q, A, D[:5] + [1.5])
    return (bad['ok'] is False and bad['on_allowance'] == [2, 4] and good['ok'] is True and good['on_allowance'] == [2, 4, 5],
            f"with one step beyond both: ok {bad['ok']}, on the allowance at {bad['on_allowance']}; without it: ok {good['ok']}, at {good['on_allowance']}")


def C_row_shape(q):
    try:
        q.drift_row('R1', 'strang', [0.1] * 5, [1e-12] * 5, [1e-14] * 5, [FLOOR] * 5, q.QREG)
        return False, 'a row short of a step accepted'
    except ValueError as e:
        return True, f'refused: {str(e)[:60]}'


def V_c9_beyond(m):
    r = row_in_floors(qc, [1e5, 150.0, 13.2, 9.0, 16.4, 13.2], [5.0, 1.2, 1.09, 5.0, 0.74, 2.5])
    run = green_run()
    run['common'].append(dict(item("control 9's drift", 'R1 N=24', passed=r['ok']), on_allowance=r['on_allowance']))
    v = m.verdict(run, OWED)
    return (r['ok'] is False and v['stopped'] == 'run' and all(v['slots'][s]['verdict'] == 'NOT QUALIFIED' and v['slots'][s]['check'] == "control 9's drift" for s in m.SLOTS),
            v['text'])


def V_c9_allowance(m):
    r = row_in_floors(qc, [1e5, 150.0, 13.2, 9.0, 16.4, 13.2], [5.0, 1.2, 1.09, 5.0, 0.74, 1.5])
    run = green_run()
    it = dict(item("control 9's drift", 'R1 N=24', passed=r['ok']), on_allowance=r['on_allowance'])
    run['common'].append(it)
    v = m.verdict(run, OWED)
    return (r['ok'] is True and v['stopped'] is None and all(v['slots'][s]['verdict'] == 'QUALIFIED' for s in m.SLOTS)
            and r['on_allowance'] == [2, 4, 5], f"{v['text']} Its item carries the allowance steps {it['on_allowance']}.")


QCASES = [("control 9: a drift within 1e-2 of the oscillation passes", C_line),
          ("control 9: a drift within twice the floor alone passes and is reported so", C_allowance),
          ("control 9: a drift beyond both fails", C_beyond),
          ("control 9: a drift inside both lines passes, not labelled", C_both),
          ("control 9: a step within ten floors is not read", C_unread),
          ("control 9: a measurement not a finite number at least zero fails", C_invalid),
          ("control 9: a NaN oscillation fails, never passing as unread", C_nan),
          ("control 9: a row passes when every step does, naming its allowance steps", C_row),
          ("control 9: a row short of a step refused", C_row_shape)]

QARMS = [('the allowance dropped', "line, allowance = P['drift'] * A, P['drift_allowance'] * F", "line, allowance = P['drift'] * A, 0.0 * F", C_allowance),
         ('the allowance unlabelled', 'on_allowance=read and within_allowance and not within_line, invalid=False)', 'on_allowance=False, invalid=False)', C_allowance),
         ('the filed line dropped', 'ok=(not read) or within_line or within_allowance', 'ok=(not read) or within_allowance', C_line),
         ('the label on every pass the allowance covers', 'on_allowance=read and within_allowance and not within_line', 'on_allowance=read and within_allowance', C_both),
         ('a NaN passing as unread', '    if not all(valid(x) for x in (A, D, F)):', '    if False:', C_nan),
         ('every step read', "read = A > P['floor'] * F", 'read = True', C_unread),
         ('the row passing on its first step', "ok=all(x['ok'] for x in steps)", "ok=steps[0]['ok']", C_row)]


# ---- THE READ, step 1: member_state on stand-ins (DRIVER_PLAN.md, item 1, and test 4's step 1 failures) ------------
class StandIn:
    """The instrument's calls for member_state, with no instrument and no member: each call is recorded; the seed checks
    return the frozen Q, k and r; the continuation reaches each frozen amplitude, and at the target the stored lambda;
    the record returns the stored point's own slow groups, read-only, with their partners and fast groups beside them.
    plant: one miss, by name."""

    class S:
        B, Fn, K = 'B', 'Fn', None

    def __init__(self, stem, N, eps, **plant):
        self.case = loader.FROZEN['cases'][loader.CASES[stem]]
        self.stored, self.target, self.plant, self.calls = loader.load(stem, N, eps), eps, plant, []

    def slot(self, slot, N):
        self.calls.append(('slot', slot, N))
        return self.S()

    def seed(self, name, B):
        self.calls.append(('seed', name))
        return np.ones(4, dtype=complex)

    def orbit_checks(self, S, u):
        self.calls.append(('orbit_checks',))
        Q = float(self.case['Q']['value']) * (1 + self.plant.get('dQ', 0.0))
        return dict(Q=Q, crit=self.plant.get('crit', 0.0), k=self.case['k'] + self.plant.get('dk', 0), r=self.case['r'])

    def continue_to(self, S, lam0, eps, c_prev, lam_prev, slope, acc):
        self.calls.append(('continue_to', eps, acc))
        if self.plant.get('fail_at') == eps:
            return dict(ok=False, reason='the stand-in fails here')
        at = abs(eps - self.target) < 1e-12
        lam = self.stored.lam * (1 + self.plant.get('dlam', 0.0)) if at else lam0 + eps
        miss = self.plant.get('miss_eps', 0.0) if at else (2e-6 if self.plant.get('miss_mid') == eps else 0.0)
        return dict(ok=True, c=c_prev, lam=lam, eps=eps + miss, slope=slope, steps=[dict(accepted=True)])

    def record(self, S, c, lam, case):
        self.calls.append(('record',))
        groups = []
        for i, g in enumerate(self.stored.groups):
            if self.plant.get('drop') and i == 0:
                continue
            cg = g['c'] * (1 + (self.plant.get('dc', 0.0) if i == 0 else 0.0))
            cls = g['cls']
            if self.plant.get('cls') and i == 0:          # the same eigenvalue, read as a quartet
                cg, cls = complex(abs(cg.real) + 1e-14 * abs(cg), abs(cg.imag)), 'complex'
            size = g['size'] + (1 if self.plant.get('size') and i == 0 else 0)
            neg = (g['neg'] + 1) if (self.plant.get('neg') and i == 0) else g['neg']
            parts = {'imag': [cg, cg.conjugate()], 'real': [cg, -cg], 'complex': [cg, cg.conjugate(), -cg, -cg.conjugate()]}[cls]
            groups += [dict(centre=z, cls=cls, idx=list(range(size)), neg=neg, status='definite') for z in parts]
        groups += [dict(centre=complex(0, w), cls='imag', idx=[0], neg=0, status='definite') for w in (13.9, -13.9, 17.9, -17.9)]
        return dict(r=dict(groups=groups))


def run_member(m, stem, N, eps, **plant):
    I = StandIn(stem, N, eps, **plant)
    return m.member_state(stem, N, eps, I=I), I


def M_pass(m):
    out, det = [], []
    for stem, N, eps in (('C2a', 16, 1.0), ('P5', 16, 1.0), ('C3', 16, 2.0)):
        r, I = run_member(m, stem, N, eps)
        pts = [p['eps'] for p in I.case['points'] if p['eps'] <= eps + 1e-12]
        want = [('slot', I.case['slot'], N), ('seed', loader.CASES[stem]), ('orbit_checks',)] + \
               [('continue_to', e, i > 0) for i, e in enumerate(pts)] + [('record',)]
        out.append(r['ok'] is True and I.calls == want)
        det.append(f"{stem} eps={eps:g}: ok {r['ok']}, {len(pts)} points solved in order, the record read once, last")
    return all(out), '; '.join(det)


def M_seed(m):
    a, _ = run_member(m, 'C2a', 16, 1.0, dQ=2e-12)
    b, _ = run_member(m, 'C2a', 16, 1.0, dQ=0.5e-12)
    c, Ic = run_member(m, 'C2a', 16, 1.0, crit=2e-12)
    d, _ = run_member(m, 'C2a', 16, 1.0, dk=1)
    return (a['ok'] is False and a['field'] == 'seed' and b['ok'] is True and c['field'] == 'seed' and d['field'] == 'seed'
            and not any(x[0] == 'continue_to' for x in Ic.calls), f"Q off 2e-12: {a['why'][:40]}; 0.5e-12 passes; criticality and k refused; nothing solved")


def M_continuation(m):
    r, I = run_member(m, 'C2a', 16, 1.0, fail_at=0.5)
    return (r['ok'] is False and r['field'] == 'continuation' and 'eps = 0.5' in r['why'] and ('record',) not in I.calls
            and [x[1] for x in I.calls if x[0] == 'continue_to'] == [0.25, 0.5], r['why'])


def M_accepted(m):
    a, _ = run_member(m, 'C2a', 16, 1.0, miss_eps=2e-6)
    b, _ = run_member(m, 'C2a', 16, 1.0, miss_eps=0.5e-6)
    return a['field'] == 'accepted' and b['ok'] is True, f"{a['why'][:60]}; within 1e-6 accepted"


def M_accepted_mid(m):
    r, I = run_member(m, 'C2a', 16, 1.0, miss_mid=0.5)
    return (r['field'] == 'accepted' and 'eps = 0.5' in r['why'] and ('record',) not in I.calls
            and [x[1] for x in I.calls if x[0] == 'continue_to'] == [0.25, 0.5], f"{r['why'][:60]}; nothing solved after it")


def M_unread(m):
    I = StandIn('P5', 16, 1.0)
    try:
        m.member_state('P5', 16, 0.5, I=I)
        return False, 'P5 at N = 16, eps = 0.5 not refused'
    except loader.Refused as e:
        return I.calls == [], f'{str(e)[:60]}; nothing called'


def M_lambda(m):
    a, _ = run_member(m, 'C2a', 16, 1.0, dlam=2e-10)
    b, _ = run_member(m, 'C2a', 16, 1.0, dlam=0.5e-10)
    return a['field'] == 'lambda' and b['ok'] is True, f"2e-10 off: {a['why'][:50]}; 0.5e-10 held"


def M_eigen(m):
    a, _ = run_member(m, 'C2a', 16, 1.0, dc=2e-10)
    b, _ = run_member(m, 'C2a', 16, 1.0, dc=0.5e-10)
    return a['field'] == 'eigenvalue' and b['ok'] is True, f"2e-10 off: {a['why'][:60]}; 0.5e-10 held"


def M_class(m):
    r, _ = run_member(m, 'C2a', 16, 1.0, cls=True)
    return r['field'] == 'class', r['why'][:80]


def M_krein(m):
    r, _ = run_member(m, 'C2a', 16, 1.0, neg=True)
    return r['field'] == 'Krein count', r['why'][:80]


def M_size(m):
    r, _ = run_member(m, 'C3', 16, 2.0, size=True)
    return r['field'] == 'size', r['why'][:80]


def M_drop(m):
    r, _ = run_member(m, 'C2a', 16, 1.0, drop=True)
    return r['field'] == 'groups', r['why'][:80]


def M_refused(m):
    det, ok = [], []
    for args in (('C2a', 20, 1.0), ('C2a', 16, 0.3)):
        I = StandIn('C2a', 16, 1.0)
        try:
            m.member_state(*args, I=I)
            ok.append(False)
        except loader.Refused as e:
            ok.append(I.calls == [])
            det.append(str(e)[:40])
    I = StandIn('C2a', 16, 1.0)
    real = m.ld.load
    m.ld.load = lambda stem, N, eps: real('C2a', 16, 1.0)          # N = 16's point supplied for a read at N = 24
    try:
        m.member_state('C2a', 24, 1.0, I=I)
        ok.append(False)
    except loader.Refused as e:
        ok.append(I.calls == [])
        det.append(str(e)[:40])
    finally:
        m.ld.load = real
    return all(ok) and len(ok) == 3, '; '.join(det) + '; nothing called'


def M_seeds(m):
    before = list(sys.path)
    sd = m.seeds_module()
    ok = sd.base('C2a') == 'C2a' and sd.base('C2a:ladder') == 'C2a' and sys.path == before and 'seeds' not in sys.modules
    return ok, (f"M8.16.1's manifest at its pin, run/seeds.py its line, run as {sd.__name__}; the import path "
                f"{'unchanged' if sys.path == before else 'changed'}")


MCASES = [("step 1: the stand-in member path, points solved in order, the record read once, at the point", M_pass),
          ("step 1: a seed off its guards, a failed admission, nothing solved", M_seed),
          ("step 1: a continuation failing before the point, a failed admission naming it", M_continuation),
          ("step 1: a point not accepted, a failed admission", M_accepted),
          ("step 1: a point before it not accepted, a failed admission naming it, nothing solved after", M_accepted_mid),
          ("step 1: a frozen point the terms do not read, refused before any call", M_unread),
          ("step 1: lambda off the stored, a failed admission", M_lambda),
          ("step 1: an eigenvalue off the stored, a failed admission", M_eigen),
          ("step 1: a class off the stored, a failed admission", M_class),
          ("step 1: a Krein count off the stored, a failed admission", M_krein),
          ("step 1: a size off the stored, a failed admission", M_size),
          ("step 1: a group missing, a failed admission", M_drop),
          ("step 1: a wrong cutoff, a wrong amplitude or another cutoff's stored point refused before any call", M_refused),
          ("step 1: M8.16.1's seeds, by its manifest's pin", M_seeds)]

MARMS = [('the seed unchecked', "    if not (abs(chk['Q'] - Qx) / Qx < SEED_REL and chk['crit'] <= SEED_REL and (chk['k'], chk['r']) == (case['k'], case['r'])):",
          '    if False:', M_seed),
         ('the continuation failure ignored', "        if not res['ok']:\n            return failed('continuation'", "        if False:\n            return failed('continuation'", M_continuation),
         ('the points solved past the target', "    pts = case['points'][:keys[0] + 1]", "    pts = case['points']", M_pass),
         ('the hold loosened', 'HOLD_REL = 1e-10 ', 'HOLD_REL = 1e-8 ', M_lambda),
         ('the Krein count unheld', "        for k in ('cls', 'size', 'neg'):", "        for k in ('cls', 'size'):", M_krein),
         ('a point not accepted passing', "        if not accepted:\n", '        if False:\n', M_accepted),
         ("the earlier points' acceptance unchecked", "        if not accepted:\n", "        if not accepted and abs(p['eps'] - eps) < 1e-12:\n", M_accepted_mid),
         ("a point outside the reads admitted", "    if (stem, N, eps) not in ld.reads():\n", "    if False:\n", M_unread),
         ('the stored point unchecked', '    ld.check(stored, stem, N, eps)\n', '', M_refused),
         ('the partners read as groups', '        if rep and abs(c) < rc.SLOW_RADIUS:', '        if abs(c) < rc.SLOW_RADIUS:', M_pass),
         ("the seeds checked against another file's line", "lines.get('run/seeds.py')", "lines.get('run/driver.py')", M_seeds),
         ('the import path left changed', '        sys.path[:] = saved\n', '        pass\n', M_seeds)]


CASES = [('a passing point on a ladder', P_pass), ('a failed admission at step 1', P_admission), ('a run past C-bar', P_cbar),
         ('a read missing from the ladder', P_missing), ('an Unresolved group, by step 8 at h0/32', P_unresolved),
         ('a failed value, |e_g| over b_g', P_value), ('a failed value, a ratio of 5', P_ratio),
         ('no eligible ratio: h w_max over the window', P_window), ('no eligible ratio: a difference within ten floors', P_floors),
         ("eligible on the finer read's floors, not the larger's", P_finer), ('a failed value: (R3), the sign differs', P_sign),
         ("a failed value: (R3), the double group's form indefinite at h0", P_definite), ('a failed value: (R2) alone', P_r2),
         ('a point without a ladder, inside the factor 2 of its dependency', P_noladder), ('a real triple, with no sign read', P_real),
         ('a complex quartet', P_quartet), ('two groups, the first off: every outcome names it', P_two),
         ('two groups, the second off: every outcome names it', P_two_second),
         ('every read reported, the residual at the reached amplitude, the next-order floor', P_reports),
         ('no next-order value, no residual', P_no_residual), ('a reference with no groups', P_no_groups),
         ('a record short of a group the reference holds', P_short), ('a record carrying a stored centre of its own', P_own_refs),
         ("another point's reference", P_wrong_ref), ('a step read twice, the wrong read first', P_twice),
         ('C2b at eps=2 N=24 without its ladder', P_ladder_flag), ('a class misspelt', P_bad_class),
         ('an imaginary group without a sign', P_bad_sign), ('a floor below zero', P_negative_floor), ('a bound not finite', P_nan),
         ('no N = 16 dependency', P_dep_missing), ('an N = 16 dependency that failed', P_dep_failed),
         ("another point's dependency", P_dep_other), ('a large error at N = 24 against its true dependency', P_dep_inflated),
         ("the loader's reference, on P5 and C2a at eps=1 N=16", L_reference),
         ("P5's groups in two stored orders: each allowance by its own spectrum index", L_cross_cutoff),
         ('an h0 not finite, as fixed, without a ladder', P_h0), ('an h0 not a number, below zero or zero, on a ladder', P_h0_ladder),
         ('an h0 ten times the one fixed before the evolution', P_h0_inflated), ('a flag held as a string', P_flags),
         ('a Krein result out of place', P_krein), ('a centre with three components', P_centre),
         ('C2a, an R4 member, labelled R2', P_wrong_slot),
         ("a continuation's failure before any evolution, with no h0 or read: its own reason", P_continuation),
         ('a run past C-bar, its ladder short: past C-bar alone', P_cbar_short),
         ('a failed admission naming no reason', P_admission_reason), ('a number held as a bool', P_bool_number),
         ('every slot QUALIFIED', V_all), ('a common gate failed: the run stops, every slot NOT QUALIFIED', V_common),
         ('an arm left green: the run stops', V_arm), ('R2 fails alone: R4 and R5 stay QUALIFIED', V_apart),
         ("control 1 at the members fails during the slots: the run stops", V_members_c1),
         ("Verlet's cross-check fails: nothing stops", V_report), ('R5 not complete: NOT QUALIFIED alone', V_incomplete),
         ('the common gates not complete: no slot qualifies', V_gates_incomplete),
         ('an owed control written as a report: its slot NOT QUALIFIED', V_owed_report),
         ('obligations empty, missing or repeated: refused', V_owed_invalid), ("an item's 'passed' as numpy's bool: refused", V_items_bool),
         ('what stops, after each failure', V_stops), ("stops() given numpy's bool: refused", V_stops_items),
         ("'scored' held as a string or None: refused at the verdict and at stops()", V_scored_bool),
         ("control 9's drift beyond both lines at the common gates: the run stops, every slot NOT QUALIFIED", V_c9_beyond),
         ("control 9's drift passing on the allowance alone: every slot QUALIFIED, its item carrying the allowance steps", V_c9_allowance)]

ARMS = [("the window at 0.5", 'WINDOW = 0.25', 'WINDOW = 0.5', P_window),
        ("ten floors of the larger read", "TEN_FLOORS * reads[LADDER[2]]['floors'][gi]",
         "TEN_FLOORS * max(reads[LADDER[1]]['floors'][gi], reads[LADDER[2]]['floors'][gi])", P_finer),
        ('the factor 2 at 1', 'NO_LADDER_FACTOR = 2.0', 'NO_LADDER_FACTOR = 1.0', P_noladder),
        ("step 8 at its whole bound", 'FLOOR_TENTH = 0.1', 'FLOOR_TENTH = 1.0', P_unresolved),
        ('one slot failing them all', "            f = failed(run.get(s, []))",
         "            f = next((failed(run.get(t, [])) for t in APART if failed(run.get(t, [])) is not None), None)", V_apart),
        ('a slot passing incomplete', "            elif not complete(run.get(s, []), owed[s]):", "            elif False:", V_incomplete),
        ('a report scored', "i.get('scored', True) and not i['passed']", "not i['passed']", V_report),
        ('(R3) at the scored read alone', "ks = [reads[f]['krein'][gi] for f in sorted(reads)]", "ks = [reads[fs]['krein'][gi]]", P_definite),
        ('a report meeting an obligation', "have = {(i['check'], i['where']) for i in items if i.get('scored', True) and i.get('passed') is True}",
         "have = {(i['check'], i['where']) for i in items}", V_owed_report),
        ('the arrays uncounted', "        if not len(r['centres']) == len(r['floors']) == len(r['krein']) == len(gs):", '        if False:', P_short),
        ('a step read twice allowed', '    if len(set(fs)) != len(fs):', '    if False:', P_twice),
        ("the ladder's placement unchecked", "    if point['ladder'] != has_ladder(point):", '    if False:', P_ladder_flag),
        ("a record's own references accepted", "    if 'groups' in point:", '    if False:', P_own_refs),
        ('a failed dependency accepted', "        if d is None or d.get('passed') is not True:", '        if d is None:', P_dep_failed),
        ('the residual at the nominal amplitude', "two_term(cf, g, ref['eps_reached'])", "two_term(cf, g, point['eps'])", P_reports),
        ('a floor below zero accepted', "not all(finite(x, True) for x in r['floors'])", "not all(finite(x) for x in r['floors'])", P_negative_floor),
        ("numpy's bool accepted", "            if type(i['passed']) is not bool:", '            if False:', V_items_bool),
        ("the point's h0 unchecked", "    if not finite(point.get('h0'), True) or point['h0'] == 0:", '    if False:', P_h0),
        ('the fixed h0 not compared', "    if point['h0'] != h0:", '    if False:', P_h0_inflated),
        ('the flags untyped', "    if not all(type(x) is bool for x in (point['ladder'], point['past_cbar'], point['admission']['ok'])):",
         '    if False:', P_flags),
        ('a Krein result out of place accepted', "        if not all(krein_ok(k, g['cls']) for k, g in zip(r['krein'], gs)):",
         '        if False:', P_krein),
        ("a centre's components uncounted", "not all(pair_ok(c) for c in r['centres'])", "not all(finite(v) for c in r['centres'] for v in c)", P_centre),
        ('the slot not compared', "(ref['member'], ref['slot'], ref['N'], ref['eps']) != (point['member'], point['slot'], point['N'], point['eps'])",
         "(ref['member'], ref['N'], ref['eps']) != (point['member'], point['N'], point['eps'])", P_wrong_slot),
        ('the dependency matched by place', "e16, h16 = {x['index']: dep_error(x) for x in dep16['groups']}, dep16['h0']",
         "e16, h16 = {i: dep_error(x) for i, x in enumerate(dep16['groups'])}, dep16['h0']", L_cross_cutoff),
        ('stops() without the item check', "    check_items(run)\n    if failed(run.get('common', [])) is not None:",
         "    if failed(run.get('common', [])) is not None:", V_stops_items),
        ("the residual on L_g, not M8.16.1's kappa_s",
         "    ks = z(g['kappa_s'])\n    return abs(c - eps * ks - eps ** 2 * z(g['next_order'])) / (eps * abs(ks))",
         "    return abs(c - z(g['lead']) - eps ** 2 * z(g['next_order'])) / abs(z(g['lead']))", P_reports),
        ('a stopped point held to its measurements', "        if not res['outcomes']:", '        if True:', P_cbar_short),
        ('the measurements never asked', "        if not res['outcomes']:", '        if False:', P_missing),
        ("a failed admission's reason unasked",
         "    if not point['admission']['ok'] and not (isinstance(point['admission'].get('why'), str) and point['admission']['why']):",
         '    if False:', P_admission_reason),
        ("'scored' untyped", "            if type(i.get('scored', True)) is not bool:", '            if False:', V_scored_bool),
        ('a bool taken for a number', 'not isinstance(x, bool) and ', '', P_bool_number)]


def main():
    res = []
    for what, case in CASES:
        ok, detail = case(score)
        res.append(ok)
        print(f'{"PASS" if ok else "FAIL"}  {what}: {detail}')
    for what, case in MCASES:
        try:
            ok, detail = case(mbr)
        except Exception as e:
            ok, detail = False, f'{type(e).__name__}: {e}'
        res.append(ok)
        print(f'{"PASS" if ok else "FAIL"}  {what}: {detail}')
    for what, case in QCASES:
        ok, detail = case(qc)
        res.append(ok)
        print(f'{"PASS" if ok else "FAIL"}  {what}: {detail}')
    src = open(score.__file__, encoding='utf-8').read()
    with tempfile.TemporaryDirectory() as tmp:
        for i, (what, old, new, case) in enumerate(ARMS):
            assert src.count(old) == 1, old
            path = os.path.join(tmp, f'score_arm{i}.py')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(src.replace(old, new))
            try:
                mod = module_from(path, f'score_arm{i}')
            except Exception as e:               # a mutation that does not load is the arm's defect, never a red
                res.append(False)
                print(f'FAIL  arm {what}: the mutated scoring does not load: {type(e).__name__}')
                continue
            try:
                ok, detail = case(mod)
            except Exception as e:               # the mutated scoring breaks on the case's record: the case does not hold
                ok, detail = False, f'{type(e).__name__}: {e}'
            res.append(not ok)
            print(f'{"PASS" if not ok else "FAIL"}  arm refused: {what} -> {case.__name__} red: {detail}')
        qsrc = open(qc.__file__, encoding='utf-8').read()
        for i, (what, old, new, case) in enumerate(QARMS):
            assert qsrc.count(old) == 1, old
            path = os.path.join(tmp, f'qcontrols_arm{i}.py')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(qsrc.replace(old, new))
            try:
                mod = module_from(path, f'qcontrols_arm{i}')
            except Exception as e:               # a mutation that does not load is the arm's defect, never a red
                res.append(False)
                print(f'FAIL  arm {what}: the mutated controls do not load: {type(e).__name__}')
                continue
            try:
                ok, detail = case(mod)
            except Exception as e:               # the mutated controls break on the case's steps: the case does not hold
                ok, detail = False, f'{type(e).__name__}: {e}'
            res.append(not ok)
            print(f'{"PASS" if not ok else "FAIL"}  arm refused: {what} -> {case.__name__} red: {detail}')
        msrc = open(mbr.__file__, encoding='utf-8').read()
        for i, (what, old, new, case) in enumerate(MARMS):
            assert msrc.count(old) == 1, old
            path = os.path.join(tmp, f'member_arm{i}.py')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(msrc.replace(old, new))
            try:
                mod = module_from(path, f'member_arm{i}')
            except Exception as e:
                res.append(False)
                print(f'FAIL  arm {what}: the mutated member path does not load: {type(e).__name__}')
                continue
            try:
                ok, detail = case(mod)
            except Exception as e:
                ok, detail = False, f'{type(e).__name__}: {e}'
            res.append(not ok)
            print(f'{"PASS" if not ok else "FAIL"}  arm refused: {what} -> {case.__name__} red: {detail}')
    print(f'{sum(res)} of {len(res)} checks pass')
    sys.exit(0 if all(res) else 1)


if __name__ == '__main__':
    main()
