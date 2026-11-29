"""M8.20's scoring: (R1) to (R3), the outcomes and the verdict (the merged terms: THE REFERENCES AND THE TOLERANCE; THE
VERDICT, STOPPING AND OUTCOMES; DRIVER_PLAN.md, items 3 and 5). Pure functions on records: nothing here touches the
instrument, evolves a state or reads a file, so test_verdicts.py (the terms' test 4) drives every outcome with synthetic
records.

A point's record, as the read writes it (DRIVER_PLAN.md, item 2), complex values as [re, im]:
  member, slot, N, eps   the point
  ladder                 True where (R1) places a ladder: h0, h0/8, h0/16 and h0/32
  h0                     the point's h0
  admission              {'ok': bool, 'why': str}: step 1's agreement with the stored record, every read's mode
                         admission, and step 8's refits
  past_cbar              True when a run of the point passed C-bar and stopped
  groups                 one per stored slow group: 'cls' ('imag', 'real' or 'complex'), 'size', 'sign' (+1 or -1 for
                         an imaginary group, else None), 'stored' (its stored centre), 'lead' (Theorem 4.2's L_g),
                         'stored_dev' (M8.16.1's deviation from L_g), and without a ladder 'e16' (the group's error at h0
                         at N = 16) and 'h16' (that h0)
  reads                  one per step: 'f' (h = h0/f), 'hw' (h w_max on the run's certified bound), 'centres' and
                         'floors' (step 8's) per group, and 'krein' per group, [sign, definite], or None where no sign
                         is read

A run's items, as the driver records them: {'check', 'where', 'passed', 'why'}, with 'scored': False on a report that
stops nothing, as Verlet's cross-check. An arm's item passes when its named check went red."""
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


def z(x):
    return complex(x[0], x[1])


def label(point):
    return f"{point['member']} eps={point['eps']:g} N={point['N']}"


def scored_f(point):
    """The read (R1) scores: h0/32 on a ladder, h0 without one."""
    return LADDER[-1] if point['ladder'] else LADDER[0]


def bound(point, g):
    """(R1)'s bound at the scored read: b_g on a ladder; b_g + 2|e16|(h0/h16)^2 without one."""
    b = rc.tolerance(z(g['lead']))
    if point['ladder']:
        return b
    return b + NO_LADDER_FACTOR * abs(z(g['e16'])) * (point['h0'] / g['h16']) ** 2


def score_point(point):
    """Each group's step 8, (R1), (R2) and (R3) at the point, and the point's outcomes, kept apart: none is a pass by
    omission. A failed admission, a run past C-bar or a missing read is recorded before any value is scored."""
    res = dict(point=label(point), slot=point['slot'], outcomes=[], groups=[])

    def out(kind, why):
        res['outcomes'].append(dict(kind=kind, why=why))
    if not point['admission']['ok']:
        out('failed admission', point['admission']['why'])
    if point['past_cbar']:
        out('past C-bar', 'a run of the point passed C-bar and stopped')
    reads = {r['f']: r for r in point.get('reads', [])}
    missing = [f for f in (LADDER if point['ladder'] else LADDER[:1]) if f not in reads]
    if missing:
        out('failed admission', f'no read at h0/{missing[0]}')
    if res['outcomes']:
        res['passed'] = False
        return res
    fs = scored_f(point)
    for gi, g in enumerate(point['groups']):
        B = bound(point, g)
        c = z(reads[fs]['centres'][gi])
        e = abs(c - z(g['stored']))
        F = reads[fs]['floors'][gi]
        L = z(g['lead'])
        dev = abs(c - L) / abs(L)
        row = dict(group=gi, cls=g['cls'], size=g['size'], bound=B, error=e, floor=F, resolved=F <= FLOOR_TENTH * B,
                   value=e <= B, deviation=dev, stored_dev=g['stored_dev'], r2=abs(dev - g['stored_dev']) <= B / abs(L))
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
    res['passed'] = not res['outcomes']
    return res


def failed(items):
    """The first scored item that failed, or None. A report ('scored': False) never fails."""
    return next((i for i in items if i.get('scored', True) and not i['passed']), None)


def complete(items, owed):
    """Whether every (check, where) the frozen run owes is among the items."""
    have = {(i['check'], i['where']) for i in items}
    return all(tuple(x) in have for x in owed)


def stops(run):
    """What has stopped: ('run', every slot) after a common gate's failure; otherwise (None, the slots whose remaining
    reads have stopped after a failure of their own)."""
    if failed(run.get('common', [])) is not None:
        return 'run', set(SLOTS)
    return None, {s for s in APART if failed(run.get(s, [])) is not None}


def verdict(run, owed):
    """The verdict from the run's items and what the frozen run owes, both keyed by 'common', 'R2', 'R4' and 'R5'. The
    common gates' failure stops the run and every slot is NOT QUALIFIED, those already read included; R1 and R3
    qualify with the common gates; R2, R4 and R5 each qualify on their own items, all owed and all passed."""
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
