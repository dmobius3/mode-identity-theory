"""M8.20's scoring: (R1) to (R3), the outcomes, the reports and the verdict (the merged terms: THE REFERENCES AND THE
TOLERANCE; THE VERDICT, STOPPING AND OUTCOMES; DRIVER_PLAN.md, items 3 and 5). Pure functions on records and on the
references they are held to: nothing here touches the instrument, evolves a state or reads a file, so test_verdicts.py
(the terms' test 4) drives every outcome with synthetic records.

A point's record holds what the read measured, and nothing it is judged against (DRIVER_PLAN.md, item 2), complex values
as [re, im]:
  member, slot, N, eps   the point, `member` the loader's stem (C2a, C2a_R5, C2b, C3, P5, C3R_R4, T3_R4)
  ladder                 True where (R1) places a ladder: h0, h0/8, h0/16 and h0/32 (has_ladder)
  h0                     the point's h0
  admission              {'ok': bool, 'why': str}: step 1's agreement with the stored record, every read's mode
                         admission, and step 8's refits
  past_cbar              True when a run of the point passed C-bar and stopped
  reads                  one per step: 'f' (h = h0/f), 'hw' (the largest h w_max over the step's runs, each on its own
                         certified bound), and one entry per group of the reference, in its order: 'centres', 'floors'
                         (step 8's) and 'krein', [sign, definite], or None where no sign is read

The reference a point is held to, apart from its record: loader.reference(point) at the stored point, with the point it
belongs to, the stored reached amplitude 'eps_reached', and per stored slow group, in the stored record's order, which the
read's admission holds: 'index' (its spectrum index), 'cls', 'size', 'sign', 'stored' (its stored centre), 'lead'
(Theorem 4.2's L_g at eps_reached), 'stored_dev' (|stored - lead|/|lead|) and 'next_order' (M8.16.1's c_g(N), or None).

Without a ladder, the point also takes its N = 16 dependency: the score_point result of the same member and amplitude at
N = 16, passed, whose error at its own h0, e16, and that h0, h16, give the allowance 2|e16|(h0/h16)^2. A record carrying references of its own,
held to another point's reference, or with a step, an array or a value out of place, fails its admission before any value
is scored; so does a point without a ladder whose dependency is missing, failed or another point's.

A run's items, as the driver records them: {'check', 'where', 'passed', 'why'}, 'passed' a Python bool, with 'scored':
False on a report that stops nothing and meets no obligation, as Verlet's cross-check. An arm's item passes when its named
check went red. What the frozen run owes is a list of (check, where) for each of 'common', 'R2', 'R4' and 'R5', built from
the frozen schedule, never from the run's own items."""
import math

import readcore as rc

LADDER = (1, 8, 16, 32)       # (R1)'s ladder: h0/f
WINDOW = 0.25                 # h w_max at most this at a ratio's three steps
RATIO = (3.5, 4.5)            # the ratio of successive differences
TEN_FLOORS = 10.0             # both differences above ten floors of their finer reads
FLOOR_TENTH = 0.1             # step 8: Unresolved when the floor exceeds a tenth of (R1)'s bound
NO_LADDER_FACTOR = 2.0        # without a ladder: b_g + 2|e16|(h0/h16)^2
SLOTS = ('R1', 'R2', 'R3', 'R4', 'R5')
RIGID = ('R1', 'R3')          # they qualify with the common gates
APART = ('R2', 'R4', 'R5')    # each scored apart, on its own controls and members
OWED_KEYS = ('common',) + APART
CLASSES = ('imag', 'real', 'complex')


def z(x):
    return complex(x[0], x[1])


def label(point):
    return f"{point['member']} eps={point['eps']:g} N={point['N']}"


def has_ladder(point):
    """Where (R1) places a ladder: at N = 16 at every point, and at N = 24 for C2b and C3 at eps = 2."""
    return point['N'] == 16 or (point['N'] == 24 and point['member'] in ('C2b', 'C3') and point['eps'] == 2)


def scored_f(point):
    """The read (R1) scores: h0/32 on a ladder, h0 without one."""
    return LADDER[-1] if point['ladder'] else LADDER[0]


def bound(point, g, e16, h16):
    """(R1)'s bound at the scored read: b_g on a ladder; b_g + 2|e16|(h0/h16)^2 without one, from the N = 16 dependency."""
    b = rc.tolerance(z(g['lead']))
    if point['ladder']:
        return b
    return b + NO_LADDER_FACTOR * e16 * (point['h0'] / h16) ** 2


def finite(x, nonneg=False):
    return isinstance(x, (int, float)) and math.isfinite(x) and (x >= 0 or not nonneg)


def dep_error(g):
    """A dependency group's error at h0, from its report, keyed by step as text so that it survives a record's JSON."""
    return g['by_read'][str(LADDER[0])]['error']


def malformed(point, ref, dep16):
    """Why the record cannot be scored as written, or None, so that nothing passes by omission."""
    if 'groups' in point:
        return 'the record carries references of its own; they come from the loader'
    if (ref['member'], ref['N'], ref['eps']) != (point['member'], point['N'], point['eps']):
        return "the reference is another point's"
    gs = ref['groups']
    fs = [r['f'] for r in point.get('reads', [])]
    if point['ladder'] != has_ladder(point):
        return "its ladder differs from (R1)'s placement"
    if len(set(fs)) != len(fs):
        return 'a step read twice'
    if sorted(set(fs)) != list(LADDER if point['ladder'] else LADDER[:1]):
        return f"its steps {sorted(fs)} are not (R1)'s"
    if not gs or any(g['cls'] not in CLASSES for g in gs) or any((g['sign'] is None) != (g['cls'] != 'imag') for g in gs):
        return 'the reference holds no group, or one whose class or sign is out of place'
    for r in point['reads']:
        if not len(r['centres']) == len(r['floors']) == len(r['krein']) == len(gs):
            return f"the read at h0/{r['f']} lacks an entry for a group"
        if not finite(r['hw'], True) or not all(finite(x, True) for x in r['floors']) or not all(finite(v) for c in r['centres'] for v in c):
            return f"the read at h0/{r['f']} holds a value that is not finite, or a floor or bound below zero"
    if not point['ladder']:
        d = dep16
        if d is None or d.get('passed') is not True:
            return 'the N = 16 dependency is missing or did not pass'
        if (d['member'], d['eps'], d['N']) != (point['member'], point['eps'], 16):
            return "the N = 16 dependency is another point's"
        if sorted(x['index'] for x in d['groups']) != sorted(g['index'] for g in gs) or not finite(d['h0'], True) or d['h0'] == 0:
            return "the N = 16 dependency's groups or step are not this point's"
        if not all(finite(dep_error(x), True) for x in d['groups']):
            return "the N = 16 dependency's error is not finite"
    return None


def two_term(c, g, eps):
    """M8.16.1's two-term residual, |lambda_g - eps kappa s_g - eps^2 c_g| / (eps |kappa s_g|): with L_g = eps kappa s_g,
    |lambda_g - L_g - eps^2 c_g(N)| / |L_g|, at the stored reached amplitude."""
    L = z(g['lead'])
    return abs(c - L - eps ** 2 * z(g['next_order'])) / abs(L)


def score_point(point, ref, dep16=None):
    """Each group's step 8, (R1), (R2) and (R3) at the point, against its reference, its reports at every read, and the
    point's outcomes, kept apart: none is a pass by omission. A failed admission, a run past C-bar or a malformed record
    is recorded before any value is scored. Reported, unscored: each group's error, deviation, floor and sign at every
    read; the two-term residual where the reference holds a next-order value; and at N = 24 the next-order floor, the
    error at h0."""
    res = dict(point=label(point), member=point['member'], slot=point['slot'], N=point['N'], eps=point['eps'], h0=point['h0'],
               outcomes=[], groups=[])

    def out(kind, why):
        res['outcomes'].append(dict(kind=kind, why=why))
    if not point['admission']['ok']:
        out('failed admission', point['admission']['why'])
    if point['past_cbar']:
        out('past C-bar', 'a run of the point passed C-bar and stopped')
    bad = malformed(point, ref, dep16)
    if bad:
        out('failed admission', f'the record: {bad}')
    if res['outcomes']:
        res['passed'] = False
        return res
    reads = {r['f']: r for r in point.get('reads', [])}
    fs = scored_f(point)
    e16, h16 = {}, None
    if not point['ladder']:
        e16, h16 = {x['index']: dep_error(x) for x in dep16['groups']}, dep16['h0']
    for gi, g in enumerate(ref['groups']):
        B = bound(point, g, e16.get(g['index']), h16)
        c = z(reads[fs]['centres'][gi])
        e = abs(c - z(g['stored']))
        F = reads[fs]['floors'][gi]
        L = z(g['lead'])
        dev = abs(c - L) / abs(L)
        row = dict(group=gi, index=g['index'], cls=g['cls'], size=g['size'], bound=B, error=e, floor=F, resolved=F <= FLOOR_TENTH * B,
                   value=e <= B, deviation=dev, stored_dev=g['stored_dev'], r2=abs(dev - g['stored_dev']) <= B / abs(L))
        row['by_read'] = {}
        for f, r in sorted(reads.items()):
            cf = z(r['centres'][gi])
            rep = dict(centre=[cf.real, cf.imag], error=abs(cf - z(g['stored'])), deviation=abs(cf - L) / abs(L),
                       stored_dev=g['stored_dev'], floor=r['floors'][gi], krein=r['krein'][gi])
            if g['next_order'] is not None:
                rep['two_term'] = two_term(cf, g, ref['eps_reached'])
            row['by_read'][str(f)] = rep
        if not row['resolved']:
            out('Unresolved', f'group {gi}: its floor {F:.3g} exceeds a tenth of its bound {B:.3g} at h0/{fs}')
        if not row['value']:
            out('failed value', f'group {gi}: |e_g(h0/{fs})| = {e:.3g} exceeds its bound {B:.3g}')
        if point['ladder']:
            ratio, d1, d2 = rc.successive_ratio(*(z(reads[f]['centres'][gi]) for f in LADDER[1:]))
            window = all(reads[f]['hw'] <= WINDOW for f in LADDER[1:])
            floors = d1 > TEN_FLOORS * reads[LADDER[2]]['floors'][gi] and d2 > TEN_FLOORS * reads[LADDER[3]]['floors'][gi]
            row.update(ratio=ratio, d1=d1, d2=d2, window=window, above_floors=floors, eligible=window and floors,
                       in_range=RATIO[0] <= ratio <= RATIO[1])
            if not row['eligible']:
                out('no eligible ratio', f'group {gi}: ' + ('h w_max over the window' if not window else
                                                            'a difference within ten floors of its finer read'))
            elif not row['in_range']:
                out('failed value', f'group {gi}: its ratio {ratio:.4g} lies outside [{RATIO[0]}, {RATIO[1]}]')
        if not row['r2']:
            out('failed value', f'group {gi}: (R2) its deviation {dev:.4g} against the stored {g["stored_dev"]:.4g}')
        if g['cls'] == 'imag':
            ks = [reads[f]['krein'][gi] for f in sorted(reads)]
            row['r3'] = all(k is not None and bool(k[1]) and k[0] == g['sign'] for k in ks)
            if not row['r3']:
                out('failed value', f'group {gi}: (R3) the Krein form is not definite with the stored sign at every read')
        res['groups'].append(row)
    if point['N'] == 24:
        res['next_order_floor'] = [row['by_read'][str(LADDER[0])]['error'] for row in res['groups']]
    res['passed'] = not res['outcomes']
    return res


def failed(items):
    """The first scored item that failed, or None. A report ('scored': False) never fails."""
    return next((i for i in items if i.get('scored', True) and not i['passed']), None)


def complete(items, owed):
    """Whether something is owed and every (check, where) owed is among the scored items that passed: a report never
    meets an obligation."""
    have = {(i['check'], i['where']) for i in items if i.get('scored', True) and i.get('passed') is True}
    return bool(owed) and all(tuple(x) in have for x in owed)


def check_owed(owed):
    """The frozen obligations, validated before any verdict reads them, and by write_guard.py and the driver's start, so
    that a malformed list is refused before any run: exactly the four parts, each owed something, each entry a (check,
    where) once. Whether they enumerate the frozen schedule, every read and control, is the driver's check against
    FROZEN.json, since nothing here holds the schedule."""
    if sorted(owed) != sorted(OWED_KEYS):
        raise ValueError(f'the obligations name {sorted(owed)}, not {sorted(OWED_KEYS)}')
    for k in OWED_KEYS:
        xs = [tuple(x) for x in owed[k]]
        if not xs or len(set(xs)) != len(xs) or any(len(x) != 2 for x in xs):
            raise ValueError(f'the obligations of {k} are empty, repeated or malformed')


def check_items(run):
    """Every item's 'passed' a Python bool, as the driver writes it: numpy's bool is not True by identity, so such an item
    would pass failed() and never meet an obligation."""
    for k, items in run.items():
        for i in items:
            if type(i['passed']) is not bool:
                raise ValueError(f"{k}: the item {i['check']!r} at {i['where']!r} holds 'passed' as {type(i['passed']).__name__}, not bool")


def stops(run):
    """What has stopped: ('run', every slot) after a common gate's failure; otherwise (None, the slots whose remaining
    reads have stopped after a failure of their own)."""
    if failed(run.get('common', [])) is not None:
        return 'run', set(SLOTS)
    return None, {s for s in APART if failed(run.get(s, [])) is not None}


def verdict(run, owed):
    """The verdict from the run's items and what the frozen run owes. The common gates' failure stops the run and every
    slot is NOT QUALIFIED, those already read included; R1 and R3 qualify with the common gates; R2, R4 and R5 each
    qualify on their own items, all owed, all scored and all passed."""
    check_owed(owed)
    check_items(run)
    v = dict(slots={}, stopped=None)
    c = failed(run.get('common', []))
    if c is not None:
        v['stopped'] = 'run'
        for s in SLOTS:
            v['slots'][s] = dict(verdict='NOT QUALIFIED', check=c['check'], where=c['where'])
    elif not complete(run.get('common', []), owed['common']):
        for s in SLOTS:
            v['slots'][s] = dict(verdict='NOT QUALIFIED', check='the common gates', where='not complete')
    else:
        for s in RIGID:
            v['slots'][s] = dict(verdict='QUALIFIED')
        for s in APART:
            f = failed(run.get(s, []))
            if f is not None:
                v['slots'][s] = dict(verdict='NOT QUALIFIED', check=f['check'], where=f['where'])
            elif not complete(run.get(s, []), owed[s]):
                v['slots'][s] = dict(verdict='NOT QUALIFIED', check='its reads', where='not complete')
            else:
                v['slots'][s] = dict(verdict='QUALIFIED')
    v['text'] = text(v)
    return v


def text(v):
    """QUALIFIED in each slot whose controls and every read at every point pass, the slots named; NOT QUALIFIED in the
    rest, with the failing check and point named."""
    q = [s for s in SLOTS if v['slots'][s]['verdict'] == 'QUALIFIED']
    n = [s for s in SLOTS if s not in q]
    parts = []
    if v['stopped'] == 'run':
        parts.append('The run stopped at a common gate.')
    if q:
        parts.append('QUALIFIED in ' + ', '.join(q) + '.')
    if n:
        parts.append('NOT QUALIFIED in ' + '; '.join(f"{s} ({v['slots'][s]['check']}, {v['slots'][s]['where']})" for s in n) + '.')
    return ' '.join(parts)
