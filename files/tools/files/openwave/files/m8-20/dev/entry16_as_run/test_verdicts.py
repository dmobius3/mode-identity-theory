"""Every verdict path, the part that needs no driver (the merged terms, THE TESTS BEFORE THE FREEZE, test 4; DRIVER_PLAN.md,
§ The tests). Case: synthetic. Each registered outcome is a synthetic point record scored by score.py against a frozen
inventory built apart from it, and each verdict path a synthetic run record, and the test asserts what the terms give it.
A malformed record and an obligation met by a report are among the outcomes, since nothing may pass by omission. Each arm mutates a temporary copy of score.py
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


def complex_group(stored=(0.000545, 0.000152), lead=(0.00054, 0.00015)):
    s, l = complex(*stored), complex(*lead)
    return dict(cls='complex', size=1, sign=None, stored=list(stored), lead=list(lead), stored_dev=abs(s - l) / abs(l))


def frozen_of(groups):
    """The frozen inventory, built from the groups as constructed, before any case edits the record."""
    return [dict(cls=g['cls'], size=g['size'], sign=g['sign'], lead=list(g['lead'])) for g in groups]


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
    return dict(member='C2a', slot='R4', N=16, eps=1.0, eps_reached=1.0, ladder=True, h0=0.08, admission=dict(ok=True, why=None),
                past_cbar=False, groups=groups, reads=reads, frozen=frozen_of(groups))


def read_of(p, f):
    return next(r for r in p['reads'] if r['f'] == f)


def kinds(m, p):
    return [o['kind'] for o in m.score_point(p, p['frozen'])['outcomes']]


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
    k = kinds(m, noladder_point())
    return k == [], f'outcomes {k}'


def noladder_point(member='C2a', eps=1.0):
    g = dict(imag_group(), e16=[0.0, 5e-5], h16=0.08)
    s = g['stored'][1]
    return dict(member=member, slot='R4', N=24, eps=eps, eps_reached=eps, ladder=False, h0=0.05, admission=dict(ok=True, why=None),
                past_cbar=False, groups=[g], reads=[dict(f=1, hw=0.08, centres=[[0.0, s + 4e-5]], floors=[1e-9], krein=[[1, True]])],
                frozen=frozen_of([g]))


def P_real(m):
    k = kinds(m, ladder_point(m, E0=1e-3, groups=[real_group()]))
    return k == [], f'outcomes {k}'


def P_no_groups(m):
    p = ladder_point(m)
    p['groups'] = []
    for r in p['reads']:
        r['centres'], r['floors'], r['krein'] = [], [], []
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_frozen_count(m):
    p = ladder_point(m)
    p['frozen'] = frozen_of([imag_group(), real_group()])     # the frozen spectrum holds a group the record dropped
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_frozen_sign(m):
    p = ladder_point(m)
    p['frozen'][0]['sign'] = -1
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_frozen_lead(m):
    p = ladder_point(m)
    p['frozen'][0]['lead'][1] *= 1 + 1e-6
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_twice(m):
    p = ladder_point(m)
    wrong = copy.deepcopy(read_of(p, 32))
    wrong['centres'][0][1] += 1e-3                             # a wrong read at h0/32 before the right one
    p['reads'].insert(0, wrong)
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_ladder_flag(m):
    k = kinds(m, noladder_point(member='C2b', eps=2.0))     # (R1) places a ladder at C2b at eps = 2, N = 24
    return k == ['failed admission'], f'outcomes {k}'


def P_bad_class(m):
    p = ladder_point(m)
    p['groups'][0]['cls'] = 'imaginary'
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_arrays(m):
    p = ladder_point(m)
    read_of(p, 16)['floors'] = []
    k = kinds(m, p)
    return k == ['failed admission'], f'outcomes {k}'


def P_quartet(m):
    k = kinds(m, ladder_point(m, E0=2e-4, groups=[complex_group()]))
    return k == [], f'outcomes {k}'


def whys(m, p):
    return [o['why'] for o in m.score_point(p, p['frozen'])['outcomes']]


def P_two(m):
    """An imaginary pair and a C3R-like quartet: the pair alone off at h0/32, so every outcome names group 0."""
    p = ladder_point(m, E0=2e-4, groups=[imag_group(), complex_group()])
    read_of(p, 32)['centres'][0][1] += 3e-5
    w = whys(m, p)
    return bool(w) and all(x.startswith('group 0') for x in w), f'outcomes {[x[:7] for x in w]}'


def P_two_second(m):
    """The same two groups, the quartet alone off at h0/32, so every outcome names group 1."""
    p = ladder_point(m, E0=2e-4, groups=[imag_group(), complex_group()])
    read_of(p, 32)['centres'][1][1] += 1e-6
    w = whys(m, p)
    return bool(w) and all(x.startswith('group 1') for x in w), f'outcomes {[x[:7] for x in w]}'


def P_reports(m):
    """Every read reported for each group, the two-term residual by M8.16.1's formula, and the next-order floor at N = 24."""
    p = ladder_point(m, groups=[dict(imag_group(), next_order=[0.0, 0.5])])
    r = m.score_point(p, p['frozen'])
    by = r['groups'][0]['by_read']
    c = complex(*read_of(p, 32)['centres'][0])
    want = abs(c - 0.02j - 1.0 ** 2 * 0.5j) / 0.02
    q = noladder_point()
    s = m.score_point(q, q['frozen'])
    ok = (sorted(by) == [1, 8, 16, 32] and all({'error', 'deviation', 'stored_dev', 'floor', 'krein', 'two_term'} <= set(x) for x in by.values())
          and abs(by[32]['two_term'] - want) <= 1e-12 * want and 'next_order_floor' not in r
          and abs(s['next_order_floor'][0] - 4e-5) <= 1e-12)
    return ok, f"steps {sorted(by)}; residual {by[32]['two_term']:.6g} against {want:.6g}; next-order floor {s.get('next_order_floor')}"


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


def V_owed_report(m):
    run = green_run()
    run['R2'][0].update(passed=False, scored=False)           # an owed control written as a report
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
         ('a record with no groups', P_no_groups), ('a group the frozen spectrum holds and the record dropped', P_frozen_count),
         ('a sign against the frozen one', P_frozen_sign), ('an L_g against the frozen one', P_frozen_lead),
         ('a step read twice, the wrong read first', P_twice), ('C2b at eps=2 N=24 without its ladder', P_ladder_flag),
         ('a class misspelt', P_bad_class), ('a read short of a group', P_arrays), ('a complex quartet', P_quartet),
         ('two groups, the first off: every outcome names it', P_two), ('two groups, the second off: every outcome names it', P_two_second),
         ('every read reported, the residual and the next-order floor', P_reports),
         ('every slot QUALIFIED', V_all), ('a common gate failed: the run stops, every slot NOT QUALIFIED', V_common),
         ('an arm left green: the run stops', V_arm), ('R2 fails alone: R4 and R5 stay QUALIFIED', V_apart),
         ("control 1 at the members fails during the slots: the run stops", V_members_c1),
         ("Verlet's cross-check fails: nothing stops", V_report), ('R5 not complete: NOT QUALIFIED alone', V_incomplete),
         ('the common gates not complete: no slot qualifies', V_gates_incomplete),
         ('an owed control written as a report: its slot NOT QUALIFIED', V_owed_report),
         ('obligations empty, missing or repeated: refused', V_owed_invalid), ('what stops, after each failure', V_stops)]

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
        ('the inventory uncounted', '    if not gs or len(gs) != len(frozen):', '    if not gs:', P_frozen_count),
        ('a step read twice allowed', '    if len(set(fs)) != len(fs):', '    if False:', P_twice),
        ("the ladder's placement unchecked", "    if point['ladder'] != has_ladder(point):", '    if False:', P_ladder_flag),
        ('the frozen sign unread', "if (g['cls'], g['sign'], g['size']) != (x['cls'], x['sign'], x['size'])",
         "if (g['cls'], g['size']) != (x['cls'], x['size'])", P_frozen_sign)]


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
