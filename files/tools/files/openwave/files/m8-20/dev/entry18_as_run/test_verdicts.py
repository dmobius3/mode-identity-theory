"""Every verdict path, the part that needs no driver (the merged terms, THE TESTS BEFORE THE FREEZE, test 4; DRIVER_PLAN.md,
§ The tests). Case: synthetic, and the loader on two pinned stored records. Each registered outcome is a synthetic record
of what a read measured, scored by score.py against a reference built apart from it, and each verdict path a synthetic run
record; the test asserts what the terms give each. A record carrying references of its own, a missing or failed N = 16
dependency, an obligation met by a report and an item whose 'passed' is not a bool are among the outcomes, since nothing
may pass by omission. One case reads the reference's real schema from the loader, on M8.16.1's pinned stored records,
with no evolution. Each arm mutates a temporary copy of score.py once, and the case it targets must then turn red.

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


def module_from(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---- synthetic references and records ----------------------------------------------------------------------------
def imag_ref(index=0, stored_im=0.0205, lead_im=0.02, sign=1, size=1, next_order=None):
    return dict(index=index, cls='imag', size=size, sign=sign, stored=[0.0, stored_im], lead=[0.0, lead_im],
                stored_dev=abs(stored_im - lead_im) / abs(lead_im), next_order=next_order)


def real_ref(index=0, stored_re=0.0101, lead_re=0.01, size=3):
    return dict(index=index, cls='real', size=size, sign=None, stored=[stored_re, 0.0], lead=[lead_re, 0.0],
                stored_dev=abs(stored_re - lead_re) / abs(lead_re), next_order=None)


def complex_ref(index=1, stored=(0.000545, 0.000152), lead=(0.00054, 0.00015)):
    s, l = complex(*stored), complex(*lead)
    return dict(index=index, cls='complex', size=1, sign=None, stored=list(stored), lead=list(lead), stored_dev=abs(s - l) / abs(l), next_order=None)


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
    """A point on a ladder at N = 16, with its reference in p['_ref']: b_g = 2e-5 for the default group."""
    groups = groups or [imag_ref()]
    return dict(member=member, slot='R4', N=16, eps=eps, ladder=True, h0=0.08, admission=dict(ok=True, why=None), past_cbar=False,
                reads=reads_for(groups, m.LADDER, E0, floors, hw0), _ref=dict(member=member, N=16, eps=eps, eps_reached=eps_reached, groups=groups))


def dep16_for(m, member='C2a', eps=1.0, E0=5e-5):
    """The N = 16 dependency: the score of a passing point of that member and amplitude, its error at h0 E0."""
    p = ladder_point(m, E0=E0, member=member, eps=eps, eps_reached=eps)
    r = m.score_point(p, p['_ref'])
    assert r['passed'], r['outcomes']
    return r


def noladder_point(m, member='C2a', eps=1.0, err=4e-5, dep=True):
    """N = 24 without a ladder: |e(h0)| = err, and the dependency's error 5e-5 at h16 = 0.08, so the allowance is
    b_g + 2 (5e-5)(0.05/0.08)^2 = 5.9e-5."""
    g = imag_ref()
    s = g['stored'][1]
    p = dict(member=member, slot='R4', N=24, eps=eps, ladder=False, h0=0.05,
             admission=dict(ok=True, why=None), past_cbar=False,
             reads=[dict(f=1, hw=0.08, centres=[[0.0, s + err]], floors=[1e-9], krein=[[1, True]])],
             _ref=dict(member=member, N=24, eps=eps, eps_reached=eps, groups=[g]))
    if dep:
        p['_dep'] = dep16_for(m, member, eps)
    return p


def read_of(p, f):
    return next(r for r in p['reads'] if r['f'] == f)


def scored(m, p):
    rec = {k: v for k, v in p.items() if not k.startswith('_')}
    return m.score_point(rec, p['_ref'], p.get('_dep'))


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
    """Every read reported, the two-term residual at the stored reached amplitude off the nominal one, and the next-order
    floor at N = 24."""
    p = ladder_point(m, groups=[imag_ref(next_order=[0.0, 0.5])], eps_reached=0.9999998)
    r = scored(m, p)
    by = r['groups'][0]['by_read']
    c = complex(*read_of(p, 32)['centres'][0])
    want = abs(c - 0.02j - 0.9999998 ** 2 * 0.5j) / 0.02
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
    """loader.reference on two pinned stored records, P5 and C2a at eps = 1, N = 16: its schema, its next-order values
    where M8.16.1 froze them and only there, and a record built on it scored as passing, with its residuals."""
    out = []
    for stem in ('P5', 'C2a'):
        sp = loader.load(stem, 16, 1.0)
        ref = loader.reference(sp)
        lead = loader.leading(stem, sp.eps_reached)
        gs = ref['groups']
        ok = (ref['member'] == stem and ref['N'] == 16 and ref['eps'] == 1.0 and ref['eps_reached'] == sp.eps_reached
              and len(gs) == len(lead) == len(sp.groups) and sorted(g['index'] for g in gs) == list(range(len(lead)))
              and all(set(g) == {'index', 'cls', 'size', 'sign', 'stored', 'lead', 'stored_dev', 'next_order'} for g in gs)
              and all(abs(g['stored_dev'] - abs(complex(*g['stored']) - complex(*g['lead'])) / abs(complex(*g['lead']))) == 0 for g in gs)
              and all((g['sign'] in (-1, 1)) == (g['cls'] == 'imag') for g in gs))
        has_no = [g['next_order'] is not None for g in gs]
        ok = ok and (all(has_no) if stem == 'P5' else not any(has_no))
        b = [m.rc.tolerance(complex(*g['lead'])) for g in gs]
        reads = []
        for f in m.LADDER:
            cen = []
            for g, bg in zip(gs, b):
                s, d = complex(*g['stored']), 50 * bg / f ** 2
                cen.append([s.real + d, s.imag] if g['cls'] == 'real' else [s.real, s.imag + d])
            reads.append(dict(f=f, hw=1.6 / f, centres=cen, floors=[1e-15] * len(gs), krein=[[g['sign'], True] if g['cls'] == 'imag' else None for g in gs]))
        rec = dict(member=stem, slot='R4', N=16, eps=1.0, ladder=True, h0=0.08, admission=dict(ok=True, why=None), past_cbar=False, reads=reads)
        r = m.score_point(rec, ref)
        resid = [('two_term' in x) for row in r['groups'] for x in row['by_read'].values()]
        ok = ok and r['passed'] and (all(resid) if stem == 'P5' else not any(resid))
        out.append(f"{stem}: {len(gs)} groups, next-order {sum(has_no)}, {'passed' if r['passed'] else r['outcomes']}")
        if not ok:
            return False, '; '.join(out)
    return True, '; '.join(out)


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


def V_stops(m):
    run = green_run()
    run['R4'][2]['passed'] = False
    a = m.stops(run)
    run['common'][0]['passed'] = False
    b = m.stops(run)
    return (a == (None, {'R4'}) and b == ('run', set(m.SLOTS)),
            f'after an R4 failure {a[0]}, {sorted(a[1])}; after a common one {b[0]}, {sorted(b[1])}')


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
         ('every slot QUALIFIED', V_all), ('a common gate failed: the run stops, every slot NOT QUALIFIED', V_common),
         ('an arm left green: the run stops', V_arm), ('R2 fails alone: R4 and R5 stay QUALIFIED', V_apart),
         ("control 1 at the members fails during the slots: the run stops", V_members_c1),
         ("Verlet's cross-check fails: nothing stops", V_report), ('R5 not complete: NOT QUALIFIED alone', V_incomplete),
         ('the common gates not complete: no slot qualifies', V_gates_incomplete),
         ('an owed control written as a report: its slot NOT QUALIFIED', V_owed_report),
         ('obligations empty, missing or repeated: refused', V_owed_invalid), ("an item's 'passed' as numpy's bool: refused", V_items_bool),
         ('what stops, after each failure', V_stops)]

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
        ("numpy's bool accepted", "            if type(i['passed']) is not bool:", '            if False:', V_items_bool)]


def main():
    res = []
    for what, case in CASES:
        ok, detail = case(score)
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
    print(f'{sum(res)} of {len(res)} checks pass')
    sys.exit(0 if all(res) else 1)


if __name__ == '__main__':
    main()
