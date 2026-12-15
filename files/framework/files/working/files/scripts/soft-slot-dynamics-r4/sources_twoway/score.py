"""M8.20.1's scoring: (R1) to (R3), the outcomes, the reports and the verdict (the merged terms: THE REFERENCES AND THE
TOLERANCE; THE VERDICT, STOPPING AND OUTCOMES; DRIVER_PLAN.md, items 3 and 5). Pure functions on records and on the
references they are held to: nothing here touches the instrument, evolves a state or reads a file, so test_verdicts.py
(the terms' test 4) drives every outcome with synthetic records.

A point's record holds what the read measured, and nothing it is judged against (DRIVER_PLAN.md, item 2), each complex
value as [re, im], two finite numbers, and each flag a Python bool:
  member, slot, N, eps   the point, `member` the loader's stem (C2a, C2a_R5, C2b, C3, P5, C3R_R4, T3_R4), `slot` its own
  ladder                 True where (R1) places a ladder: h0, h0/8, h0/16 and h0/32 (has_ladder)
  h0                     the step its runs used, finite and positive: the one the driver fixed before them; absent
                         where none was fixed, as when step 1's continuation failed
  admission              {'ok': bool, 'why': str}: step 1's agreement with the stored record, every read's mode
                         admission, and step 8's refits; 'why' names the failure where 'ok' is False
  past_cbar              True when a run of the point passed C-bar and stopped
  reads                  one per step the point reached: 'f' (h = h0/f), 'hw' (the largest h w_max over the step's
                         runs, each on its own certified bound), and one entry per group of the reference, in its order:
                         'centres', 'floors' (step 8's) and 'krein': readcore.krein's (sign, definite) for an imaginary
                         group, (1, True), (-1, True) or (0, False); None for a real group or a complex quartet

The reference a point is held to, apart from its record: loader.reference(point) at the stored point, with the point it
belongs to and its slot as M8.16.1 froze them, the stored reached amplitude 'eps_reached', and per stored slow group, in
the stored record's order, which the read's admission holds: 'index' (its spectrum index), 'cls', 'size', 'sign',
'stored' (its stored centre), 'lead' (Theorem 4.2's L_g at eps_reached), 'stored_dev' (|stored - lead|/|lead|), and
'next_order' and 'kappa_s' (M8.16.1's c_g(N) and the kappa s_g it froze beside it, or None for both).

Every record is held to its header: its flags, each a Python bool; its point and slot, the reference's; its ladder,
(R1)'s placement; no references of its own; and, where its admission failed, the failure named. A record that names its
own stop, a failed admission or a run past C-bar, is recorded with that outcome alone: what its stop prevented is not
asked of it, so no step, no h0 and no read is required, and nothing of it is scored. A record that claims its admission
and no stop is held to all it measured: its h0, finite and positive and the step the driver fixed before its evolution
(h0 = 1.6/w_bar in the terms), given apart; (R1)'s steps, each once; and each read's arrays, values and Krein results.
Without a ladder, it also takes its N = 16 dependency: the score_point result of the same member and amplitude at
N = 16, passed, whose error at its own h0, e16, and that h0, h16, give the allowance 2|e16|(h0/h16)^2. A record that
fails any of these fails its admission before any value is scored; so does a point without a ladder whose dependency is
missing, failed or another point's.

What this contract leaves to the driver, each owed an integration test in the driver's piece: the obligations, built from
FROZEN.json's schedule, never from the run; every reference, built by loader.reference at every registered read before
any run; each point's h0, fixed and recorded before its evolution and passed here apart; the N = 16 dependency, the
recorded score itself, checked by its SHA-256, never a dictionary rebuilt on a resume; each result routed to its own
slot's items; and the recorded outcomes, unchanged on a resume.

A run's items, as the driver records them: {'check', 'where', 'passed', 'why'}, 'passed' a Python bool, and 'scored', a
Python bool too where it is written: False on a report that stops nothing and meets no obligation, as Verlet's
cross-check. An arm's item passes when its named check went red. What the frozen run owes is a list of (check, where)
for each of 'common', 'R2', 'R4' and 'R5', built from the frozen schedule, never from the run's own items."""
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
    """A number as the record holds it: an int or a float, never a bool, finite, and not below zero where nonneg."""
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(x) and (x >= 0 or not nonneg)


def pair_ok(c):
    """A complex value as the record holds it: [re, im], two finite numbers."""
    return isinstance(c, (list, tuple)) and len(c) == 2 and all(finite(v) for v in c)


def krein_ok(k, cls):
    """A read's Krein result for a group of class `cls`: for an imaginary group, readcore.krein's (sign, definite), one of
    (1, True), (-1, True) and (0, False), its sign an int and its definiteness a bool; for a real group or a complex
    quartet, None."""
    if cls != 'imag':
        return k is None
    return (isinstance(k, (list, tuple)) and len(k) == 2 and type(k[0]) is int and type(k[1]) is bool
            and (k[0], k[1]) in ((1, True), (-1, True), (0, False)))


def dep_error(g):
    """A dependency group's error at h0, from its report, keyed by step as text so that it survives a record's JSON."""
    return g['by_read'][str(LADDER[0])]['error']


def header(point, ref):
    """Why the record's header cannot be read, or None: what every record holds, a point stopped early included. Its
    flags, each a Python bool; no references of its own; its point and slot, the reference's; its ladder, (R1)'s
    placement; a reference that holds its groups as the loader gives them; and, where its admission failed, the failure
    named."""
    if 'groups' in point:
        return 'the record carries references of its own; they come from the loader'
    if not all(type(x) is bool for x in (point['ladder'], point['past_cbar'], point['admission']['ok'])):
        return 'a flag is not a bool'
    if (ref['member'], ref['slot'], ref['N'], ref['eps']) != (point['member'], point['slot'], point['N'], point['eps']):
        return "the reference is another point's, or the record names another slot"
    if point['ladder'] != has_ladder(point):
        return "its ladder differs from (R1)'s placement"
    gs = ref['groups']
    if (not gs or any(g['cls'] not in CLASSES for g in gs) or any((g['sign'] is None) != (g['cls'] != 'imag') for g in gs)
            or any((g['next_order'] is None) != (g['kappa_s'] is None) for g in gs)):
        return 'the reference holds no group, or one whose class, sign or next-order value is out of place'
    if not point['admission']['ok'] and not (isinstance(point['admission'].get('why'), str) and point['admission']['why']):
        return 'its failed admission names no reason'
    return None


def malformed(point, ref, dep16, h0):
    """Why a record that claims its admission and no stop cannot be scored as written, or None, so that nothing passes by
    omission: its h0, its steps, each read's arrays, values and Krein results, and its dependency."""
    if not finite(point.get('h0'), True) or point['h0'] == 0:
        return 'its h0 is not finite and positive'
    if point['h0'] != h0:
        return f"its h0, {point['h0']!r}, is not the {h0!r} fixed before its evolution"
    gs = ref['groups']
    fs = [r['f'] for r in point.get('reads', [])]
    if len(set(fs)) != len(fs):
        return 'a step read twice'
    if sorted(set(fs)) != list(LADDER if point['ladder'] else LADDER[:1]):
        return f"its steps {sorted(fs)} are not (R1)'s"
    for r in point['reads']:
        if not len(r['centres']) == len(r['floors']) == len(r['krein']) == len(gs):
            return f"the read at h0/{r['f']} lacks an entry for a group"
        if not finite(r['hw'], True) or not all(finite(x, True) for x in r['floors']) or not all(pair_ok(c) for c in r['centres']):
            return f"the read at h0/{r['f']} holds a value that is not finite, a centre not two numbers, or a floor or bound below zero"
        if not all(krein_ok(k, g['cls']) for k, g in zip(r['krein'], gs)):
            return f"the read at h0/{r['f']} holds a Krein result out of place for its group's class"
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
    """M8.16.1's two-term residual, |lambda_g - eps kappa s_g - eps^2 c_g| / (eps |kappa s_g|), with the kappa_s and c_g(N) it
    froze for the group, at the stored reached amplitude, as its checks.py computes it."""
    ks = z(g['kappa_s'])
    return abs(c - eps * ks - eps ** 2 * z(g['next_order'])) / (eps * abs(ks))


def score_point(point, ref, dep16=None, *, h0):
    """Each group's step 8, (R1), (R2) and (R3) at the point, against its reference, its reports at every read, and the
    point's outcomes, kept apart: none is a pass by omission. `h0` is the step the driver fixed for the point before its
    evolution, given apart from the record, or None where none was fixed. A record whose header cannot be read is
    recorded before any of its flags is read. A failed admission or a run past C-bar is recorded with its own outcome,
    and nothing of the point is scored; a record that claims its admission and no stop, but is malformed, fails its
    admission before any value is scored. Reported, unscored: each group's error, deviation, floor and sign at every
    read; the two-term residual where the reference holds a next-order value; and at N = 24 the next-order floor, the
    error at h0."""
    res = dict(point=label(point), member=point['member'], slot=point['slot'], N=point['N'], eps=point['eps'], h0=point.get('h0'),
               outcomes=[], groups=[])

    def out(kind, why):
        res['outcomes'].append(dict(kind=kind, why=why))
    bad = header(point, ref)
    if bad:
        out('failed admission', f'the record: {bad}')
    else:
        if not point['admission']['ok']:
            out('failed admission', point['admission']['why'])
        if point['past_cbar']:
            out('past C-bar', 'a run of the point passed C-bar and stopped')
        if not res['outcomes']:
            bad = malformed(point, ref, dep16, h0)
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
            row['r3'] = all(k[1] is True and k[0] == g['sign'] for k in ks)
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
    """Every item's 'passed' a Python bool, and its 'scored' too where it is written (absent, it is True), as the driver
    writes them: numpy's bool is not True by identity, so such an item would pass failed() and never meet an obligation,
    and a string or None would be read by its truthiness, whatever it says."""
    for k, items in run.items():
        for i in items:
            if type(i['passed']) is not bool:
                raise ValueError(f"{k}: the item {i['check']!r} at {i['where']!r} holds 'passed' as {type(i['passed']).__name__}, not bool")
            if type(i.get('scored', True)) is not bool:
                raise ValueError(f"{k}: the item {i['check']!r} at {i['where']!r} holds 'scored' as {type(i['scored']).__name__}, not bool")


def stops(run):
    """What has stopped: ('run', every slot) after a common gate's failure; otherwise (None, the slots whose remaining
    reads have stopped after a failure of their own). The items are checked as the verdict checks them, since the driver
    calls this during the run."""
    check_items(run)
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
