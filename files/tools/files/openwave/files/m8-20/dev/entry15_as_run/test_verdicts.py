"""Every verdict path, the part that needs no driver (the merged terms, THE TESTS BEFORE THE FREEZE, test 4; DRIVER_PLAN.md,
§ The tests). Case: synthetic. Each registered outcome is a synthetic point record scored by score.py, and each verdict
path a synthetic run record, and the test asserts what the terms give it. Each arm mutates a temporary copy of score.py
once, and the case it targets must then turn red. Nothing here touches the instrument, evolves a state or reads a file
but score.py; the stops and the resume through the driver follow with the driver.

Usage: python3 -I -B test_verdicts.py"""
import copy
import importlib.util
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score  # noqa: E402  (the code under test)


def module_from(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---- synthetic points --------------------------------------------------------------------------------------------
def imag_group(stored_im=0.0205, lead_im=0.02, sign=1, size=1):
    return dict(cls='imag', size=size, sign=sign, stored=[0.0, stored_im], lead=[0.0, lead_im],
                stored_dev=abs(stored_im - lead_im) / abs(lead_im))


def real_group(stored_re=0.0101, lead_re=0.01, size=3):
    return dict(cls='real', size=size, sign=None, stored=[stored_re, 0.0], lead=[lead_re, 0.0],
                stored_dev=abs(stored_re - lead_re) / abs(lead_re))


def ladder_point(m, E0=2e-3, floors=1e-9, hw0=1.6, groups=None):
    """A point on a ladder whose read errors fall as E0/f^2, a ratio of exactly 4: b_g = 2e-5 for the default group."""
    groups = groups or [imag_group()]
    reads = []
    for f in m.LADDER:
        cen = []
        for g in groups:
            s = complex(*g['stored'])
            d = E0 / f ** 2
            cen.append([s.real + d, s.imag] if g['cls'] == 'real' else [s.real, s.imag + d])
        reads.append(dict(f=f, hw=hw0 / f, centres=cen, floors=[floors] * len(groups),
                          krein=[[g['sign'], True] if g['cls'] == 'imag' else None for g in groups]))
    return dict(member='C2a', slot='R4', N=16, eps=1.0, ladder=True, h0=0.08, admission=dict(ok=True, why=None),
                past_cbar=False, groups=groups, reads=reads)


def read_of(p, f):
    return next(r for r in p['reads'] if r['f'] == f)


def kinds(m, p):
    return [o['kind'] for o in m.score_point(p)['outcomes']]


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
    read_of(p, 32)['floors'] = [3e-6]          # over a tenth of b_g = 2e-5, with every difference still eligible
    k = kinds(m, p)
    return k == ['Unresolved'], f'outcomes {k}'


def P_value(m):
    k = kinds(m, ladder_point(m, E0=3e-2))   # |e(h0/32)| = 2.9e-5 over b_g, and (R2) with it
    return k and set(k) == {'failed value'}, f'outcomes {k}'


def P_ratio(m):
    p = ladder_point(m)
    l8, l16 = (read_of(p, f)['centres'][0][1] for f in (8, 16))
    read_of(p, 32)['centres'][0][1] = l16 - (l8 - l16) / 5          # a ratio of 5, eligible, |e(h0/32)| inside b_g
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_window(m):
    k = kinds(m, ladder_point(m, hw0=2.4))     # h w_max = 0.3 at h0/8
    return k == ['no eligible ratio'], f'outcomes {k}'


def P_floors(m):
    p = ladder_point(m)
    read_of(p, 16)['floors'] = [3e-6]          # the first difference within ten floors of its finer read, h0/16
    k = kinds(m, p)
    return k == ['no eligible ratio'], f'outcomes {k}'


def P_finer(m):
    p = ladder_point(m)
    read_of(p, 8)['floors'] = [5e-6]           # ten of these exceed the first difference, which only the larger read's floor would count
    k = kinds(m, p)
    return k == [], f'outcomes {k}'


def P_sign(m):
    p = ladder_point(m)
    for r in p['reads']:
        r['krein'] = [[-1, True]]
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_definite(m):
    p = ladder_point(m, groups=[imag_group(sign=-1, size=2)])
    for r in p['reads']:
        r['krein'] = [[-1, True]]
    read_of(p, 1)['krein'] = [[0, False]]      # the double group's form indefinite at h0, as the Krein arm reads it
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_r2(m):
    p = ladder_point(m)
    p['groups'][0]['stored_dev'] = 0.03        # (R1) holds; the stored deviation disagrees with the read's
    k = kinds(m, p)
    return k == ['failed value'], f'outcomes {k}'


def P_noladder(m):
    """N = 24 without a ladder: |e(h0)| = 4e-5 lies inside b_g + 2|e16|(h0/h16)^2 = 5.9e-5, and outside b_g + |e16|(h0/h16)^2."""
    g = dict(imag_group(), e16=[0.0, 5e-5], h16=0.08)
    s = g['stored'][1]
    p = dict(member='C2a', slot='R4', N=24, eps=1.0, ladder=False, h0=0.05, admission=dict(ok=True, why=None),
             past_cbar=False, groups=[g], reads=[dict(f=1, hw=0.08, centres=[[0.0, s + 4e-5]], floors=[1e-9], krein=[[1, True]])])
    k = kinds(m, p)
    return k == [], f'outcomes {k}'


def P_real(m):
    k = kinds(m, ladder_point(m, E0=1e-3, groups=[real_group()]))
    return k == [], f'outcomes {k}'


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
    run['common'][6]['passed'] = False          # the broken pair's arm left green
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


def V_stops(m):
    run = green_run()
    run['R4'][2]['passed'] = False
    a = m.stops(run)
    run['common'][0]['passed'] = False
    b = m.stops(run)
    return (a == (None, {'R4'}) and b == ('run', set(m.SLOTS)),
            f'after an R4 failure {a[0]}, {sorted(a[1])}; after a common one {b[0]}, {sorted(b[1])}')     # sorted, so the output is the same in every process


CASES = [('a passing point on a ladder', P_pass), ('a failed admission at step 1', P_admission), ('a run past C-bar', P_cbar),
         ('a read missing from the ladder', P_missing), ('an Unresolved group, by step 8 at h0/32', P_unresolved),
         ('a failed value, |e_g| over b_g', P_value), ('a failed value, a ratio of 5', P_ratio),
         ('no eligible ratio: h w_max over the window', P_window), ('no eligible ratio: a difference within ten floors', P_floors),
         ("eligible on the finer read's floors, not the larger's", P_finer), ('a failed value: (R3), the sign differs', P_sign),
         ("a failed value: (R3), the double group's form indefinite at h0", P_definite), ('a failed value: (R2) alone', P_r2),
         ('a point without a ladder, inside the factor 2', P_noladder), ('a real triple, with no sign read', P_real),
         ('every slot QUALIFIED', V_all), ('a common gate failed: the run stops, every slot NOT QUALIFIED', V_common),
         ('an arm left green: the run stops', V_arm), ('R2 fails alone: R4 and R5 stay QUALIFIED', V_apart),
         ("control 1 at the members fails during the slots: the run stops", V_members_c1),
         ("Verlet's cross-check fails: nothing stops", V_report), ('R5 not complete: NOT QUALIFIED alone', V_incomplete),
         ('the common gates not complete: no slot qualifies', V_gates_incomplete), ('what stops, after each failure', V_stops)]

ARMS = [("the window at 0.5", 'WINDOW = 0.25', 'WINDOW = 0.5', P_window),
        ("ten floors of the larger read", "TEN_FLOORS * reads[LADDER[2]]['floors'][gi]",
         "TEN_FLOORS * max(reads[LADDER[1]]['floors'][gi], reads[LADDER[2]]['floors'][gi])", P_finer),
        ('the factor 2 at 1', 'NO_LADDER_FACTOR = 2.0', 'NO_LADDER_FACTOR = 1.0', P_noladder),
        ("step 8 at its whole bound", 'FLOOR_TENTH = 0.1', 'FLOOR_TENTH = 1.0', P_unresolved),
        ('one slot failing them all', "            f = failed(run.get(s, []))",
         "            f = next((failed(run.get(t, [])) for t in APART if failed(run.get(t, [])) is not None), None)", V_apart),
        ('a slot passing incomplete', "            elif not complete(run.get(s, []), owed[s]):", "            elif False:", V_incomplete),
        ('a report scored', "i.get('scored', True) and not i['passed']", "not i['passed']", V_report),
        ('(R3) at the scored read alone', "ks = [reads[f]['krein'][gi] for f in sorted(reads)]", "ks = [reads[fs]['krein'][gi]]", P_definite)]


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
            ok, detail = case(module_from(path, f'score_arm{i}'))
            res.append(not ok)
            print(f'{"PASS" if not ok else "FAIL"}  arm refused: {what} -> {case.__name__} red: {detail}')
    print(f'{sum(res)} of {len(res)} checks pass')
    sys.exit(0 if all(res) else 1)


if __name__ == '__main__':
    main()
