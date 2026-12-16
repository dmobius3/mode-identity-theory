"""Write paper3_r4/RESULT_mirror.md from the mirror read's run outputs, the C3 read's and the two-way read's run files
beside them, and the design's calibration output: every table and figure computed here, nothing typed but words.
Standard library only.
Usage: python3 -I -B tools/make_result_mirror.py <paper3_r4 folder> [--force]"""
import hashlib, json, math, os, re, sys

RUN = 'out/mirror_20261216T030043Z'
C3RUN = 'out/run_20261214T184437Z'
TWRUN = 'out/twoway_20261215T161409Z'
FITS = ('full', 'floor')
FITNAME = {'full': 'all', 'floor': 'first nine tenths'}
SETS = list(range(8))
NAMES = ('The mirror read holds', 'The mirror read stops')
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
HOLD = ("Paper 3 can then report C3's triple at `N = 32` by the forward read along these directions, beside M8.20.1's stop, and "
        "weak excitation of the forward-decaying triple as a contributor to the refusals the paired draw resolves: INFERRED from this "
        "read, set by set beside the forward read along M8.20.1's draw, and not separated from the normalization's scaling (§ 5). "
        "A hold does not need the record's own set judged. M8.20.1's verdict is untouched.")


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sci(x, d=1):
    """x as m × 10ⁿ, or plainly when 0.01 <= |x| < 1000."""
    if x == 0:
        return '0'
    if 0.01 <= abs(x) < 1000:
        return ('%.' + str(max(d + 1 - int(math.floor(math.log10(abs(x)))) - 1, 0)) + 'f') % x
    m, e = (('%.' + str(d) + 'e') % x).split('e')
    return '%s × 10%s' % (m, str(int(e)).translate(SUP))


def fx(x, n=3):
    return ('%.' + str(n) + 'f') % x


WORDS = ('no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight')


def nw(n):
    return WORDS[n] if 0 <= n < len(WORDS) else str(n)


def lst(xs):
    xs = [str(x) for x in xs]
    return ', '.join(xs[:-1]) + ' and ' + xs[-1] if len(xs) > 1 else xs[0]


def z(p):
    return complex(p[0], p[1])


def off_bg(why, b):
    """The b_g distance a mirror refusal names, or None."""
    m = re.search(r'not mirrored on the left within b_g, ([0-9.e-]+) off$', why or '')
    return float(m.group(1)) / b if m else None


def build(B):
    R = os.path.join(B, RUN)
    J = {d: json.load(open(os.path.join(R, 'set_%s.json' % d))) for d in ['record'] + SETS}
    rd = json.load(open(os.path.join(R, 'reading.json')))
    rp = json.load(open(os.path.join(R, 'repro.json')))
    logs = {k: open(os.path.join(R, k), encoding='utf-8').read() for k in sorted(os.listdir(R)) if k.endswith('.out')}
    mem = open(os.path.join(B, RUN + '.memory.txt'), encoding='utf-8').read()
    c3r = json.load(open(os.path.join(B, C3RUN, 'reading.json')))
    c3f = json.load(open(os.path.join(B, C3RUN, 'set_fwd_1.json')))
    TW = {d: json.load(open(os.path.join(B, TWRUN, 'set_%d.json' % d))) for d in range(1, 8)}
    calib = open(os.path.join(B, 'recon/calib_paired_n32.out'), encoding='utf-8').read()
    stored = c3r['jacobian']['stored_centre'][0]
    b = J['record']['b']
    assert all(J[d]['b'] == b for d in ['record'] + SETS) and c3r['b'] == b
    assert rd['reading'] == NAMES[0] and rd['judged'] == SETS and rd['failing'] == [] and rd['missing'] == [] and rd['not_judged'] == {}
    assert rp['passed'] and all(rp['fits'][k]['bit_for_bit'] for k in FITS)

    # the reads beside: the forward read along M8.20.1's draw, the C3 read's for set 0, the two-way read's for sets 1 to 7
    other = {d: (c3f if d == 0 else TW[d])['reads']['fwd'] for d in SETS}
    mine = {d: J[d]['reads']['fwd'] for d in SETS}
    cen = {d: J[d]['centres']['fwd'] for d in SETS}
    bes = {d: J[d]['beside'] for d in SETS}
    assert all(bes[d]['ranks'] == {k: other[d][k]['rank'] for k in FITS} for d in SETS)
    o_adm = [d for d in SETS if bes[d]['admits']]
    o_no = [d for d in SETS if not bes[d]['admits']]
    assert all(bes[d]['agrees'] for d in o_adm)
    pr = rd['pairs']
    assert pr['passes_where_refused'] == o_no and pr['fails_where_admitted'] == []
    refused = {(d, k): other[d][k]['admission']['why'] for d in SETS for k in FITS if not other[d][k]['admission']['ok']}
    mirror_off = {t: off_bg(w, b) for t, w in refused.items() if off_bg(w, b) is not None}
    count_off = sorted({d for (d, k), w in refused.items() if w.startswith('rank: 5 ')})
    assert set(refused) == set(mirror_off) | {(d, k) for d in count_off for k in FITS}

    def side(fr, left):
        return [z(p) for p in fr['slow'] if (z(p).real < 0) == left]

    def minfr(fr):
        return min(f for p, f in zip(fr['slow'], fr['fractions']) if z(p).real < 0)

    def six(fr):
        return len(side(fr, True)) == 3 and len(side(fr, False)) == 3

    assert all(six(mine[d][k]) for d in SETS for k in FITS)
    five = {(d, k) for d in SETS for k in FITS if not six(other[d][k])}
    assert five == {(d, k) for d in count_off for k in FITS}

    stamp = lambda k: re.search(r'start (\S+Z);', logs[k].split('\n')[0]).group(1)   # noqa: E731
    t0, ta = stamp('start.out'), stamp('assemble.out')
    ends = {j: re.search(r'^end (\S+Z): done$', logs['job_%d.out' % j], re.M).group(1) for j in range(1, 5)}
    tm = lambda s: int(s[11:13]) * 3600 + int(s[14:16]) * 60 + int(s[17:19])   # noqa: E731
    total = (tm(ta) - tm(t0)) / 60.0
    step1 = [float(re.search(r'^step 1 held \(([0-9.]+) s\)', logs['job_%d.out' % j], re.M).group(1)) / 60 for j in range(1, 5)]
    runs = {d: J[d]['runs']['fwd']['seconds_runs'] / 60 for d in ['record'] + SETS}
    s1_start = tm(ends[1]) - J[1]['runs']['fwd']['seconds_runs']
    others_end = max(tm(ends[j]) for j in (2, 3, 4))
    assert s1_start < others_end and all(runs[d] > runs[1] + 10 for d in ['record'] + SETS if d != 1)
    together = [runs[d] for d in ['record'] + SETS if d != 1]
    c1 = max(J[d]['runs']['fwd']['control1']['worst'] for d in ['record'] + SETS)
    c7 = max(J[d]['runs']['fwd']['control7']['worst'] for d in ['record'] + SETS)
    assert not any(J[d]['runs']['fwd']['excluded'] or J[d]['runs']['fwd']['past_cbar'] or J[d]['excluded'] for d in ['record'] + SETS)
    peaks = {}
    for line in mem.splitlines():
        m = re.match(r'\s+(\d+) (\d+)$', line)
        if m:
            peaks[m.group(1)] = max(peaks.get(m.group(1), 0), int(m.group(2)))
    assert len(peaks) == 4
    h0r = J['record']['h0']
    h0dev = max(abs(J[d]['h0'] - h0r) / h0r for d in SETS)
    n0s = {J[d]['n0'] for d in ['record'] + SETS}
    assert len(n0s) == 1
    held = J['record']['held']
    assert all(held[q]['bits'] for q in ('h0', 'cbar', 'wbar', 'H0'))

    ex = {d: J[d]['excitation'] for d in SETS}
    st = {d: J[d]['stored']['excitation'] for d in SETS}
    least = min((ex[d]['smallest'][i], d, i) for d in SETS for i in (0, 1))
    assert least[0] >= 1e-2 and all(ex[d]['clears'] for d in SETS)
    keep = [ex[d]['smallest'][0] / st[d]['smallest'][0] for d in SETS]
    cal = {}
    for blk in re.split(r'^set ', calib, flags=re.M)[1:]:
        name = blk.split(':')[0]
        d = 0 if name == 'record' else int(name)
        lo_hi = [tuple(float(x) for x in re.search(r'paired %s: .*?\| s3 min ([0-9.e-]+) median [0-9.e-]+ max ([0-9.e-]+)' % t, blk).groups())
                 for t in ('target', 'mirror')]
        cal[d] = lo_hi
    inside = all(cal[d][i][0] <= ex[d]['smallest'][i] <= cal[d][i][1] for d in SETS for i in (0, 1))

    pat = {d: {k: rd['sets'][str(d)]['pattern'][k] for k in FITS} for d in SETS}
    assert rd['counts']['pattern'] == {k: sum(pat[d][k] for d in SETS) for k in FITS}
    pat_fits = [(d, k) for d in SETS for k in FITS if pat[d][k]]
    o_pat = sum(bes[d]['pattern'][k] for d in SETS for k in FITS)

    L = []
    w_ = L.append
    w_("# R4's stop at C3: the mirror read, the result")
    w_('')
    w_("**Status (2026-12-16):** run once, `%s/`, from %s to the assembly at %s. The script was `mirror_read.py` at its frozen SHA-256 "
       "(`%s…`), calling the two-way read's `twoway_read.py` (`%s…`) and the C3 read's `c3_read.py` (`%s…`) unchanged, under "
       "`DESIGN_mirror_v3.md` (`%s…`). The MIT checkout was main's `887910e8`, clean, its three code folders' trees the pin's, `7a1ef221`. "
       "Graded as `DESIGN_mirror_v3.md` § 4 registered it, by `mirror_read.py --assemble`; the terms, the reading and what § 4 reports in "
       "every case are in `reading.json`. Set 0 is the record's set, paired; sets 1 to 7 are the two-way read's, paired."
       % (RUN, t0, ta, sha(os.path.join(B, 'mirror_read.py'))[:8], sha(os.path.join(B, 'twoway_read.py'))[:8],
          sha(os.path.join(B, 'c3_read.py'))[:8], sha(os.path.join(B, 'DESIGN_mirror_v3.md'))[:8]))
    w_('')
    w_('## The registered outcome')
    w_('')
    w_("**%s.** In each of the %s sets both triples cleared the line, and the forward read admits C3's triple, its centre agreeing. "
       "By § 4, Paper 3 can report C3's triple at `N = 32` by the forward read along these directions, beside M8.20.1's stop (What follows)."
       % (NAMES[0], nw(len(SETS))))
    w_('')
    w_('| Term | Value |')
    w_('|---|---|')
    w_("| The reproduction: the record's directions' two forward fits against the C3 read's | ranks %s, the C3 read's; both spectra bit for bit; "
       "step 1 held to `fixed.json` bit for bit; passed |" % ' and '.join(str(rp['fits'][k]['rank']) for k in FITS))
    w_("| The line: each triple's smallest value at least 10⁻² | cleared on both triples in %d of %d sets; the least value %s, set %d's "
       "forward-%s triple |" % (sum(ex[d]['clears'] for d in SETS), len(SETS), fx(least[0], 4), least[1], ('growing', 'decaying')[least[2]]))
    w_('| Sets judged | %d of %d |' % (len(rd['judged']), len(SETS)))
    w_('| The read passes: both fits admit, and the centre agrees | %d of %d |' % (rd['counts']['passes'], len(rd['judged'])))
    w_("| The record's paired set, set 0 | %s; the read %s |" % ('judged' if rd['record']['judged'] else 'not judged',
                                                                'passes' if rd['record']['passes'] else 'does not pass'))
    w_("| Passes where the forward read along M8.20.1's draw was refused | %d: sets %s |" % (len(o_no), lst(o_no)))
    w_('| Fails where that read admitted | none of %d: sets %s |' % (len(o_adm), lst(o_adm)))
    by_fit = [(k, [d for d, k_ in pat_fits if k_ == k]) for k in FITS]
    w_("| The record's pattern, counted | %d fits of %d: %s |"
       % (len(pat_fits), 2 * len(SETS), '; '.join('%s %s on %s' % ('sets' if len(ds) > 1 else 'set', lst(ds), {'full': 'all the observations', 'floor': 'the first nine tenths'}[k])
                                                   for k, ds in by_fit if ds)))
    w_('')
    w_('**The controls.** Every set passed: control 1 at most %s, against 10⁻¹¹, and control 7 at most %s, against 10⁻¹⁰. No run stopped '
       "past C-bar, every run finished, and no set was excluded. Each paired set's `h₀` is the record's within %s, and every set ran %s steps."
       % (sci(c1), sci(c7), sci(h0dev, 0), '{:,}'.format(n0s.pop())))
    w_('')
    full_only = sorted(d for (d, k) in mirror_off if k == 'full' and (d, 'floor') not in mirror_off)
    floor_only = sorted(d for (d, k) in mirror_off if k == 'floor' and (d, 'full') not in mirror_off)
    both = sorted({d for (d, k) in mirror_off if (d, 'full') in mirror_off and (d, 'floor') in mirror_off})
    parts = []
    if floor_only:
        parts.append('in set%s %s on the first nine tenths' % ('s' if len(floor_only) > 1 else '', lst(floor_only)))
    if full_only:
        parts.append('in set%s %s on all the observations' % ('s' if len(full_only) > 1 else '', lst(full_only)))
    if both:
        parts.append('in set%s %s on both' % ('s' if len(both) > 1 else '', lst(both)))
    w_("**§ 2's question, in the registered terms:**")
    w_("1. **With a target half added on the forward-decaying triple,** the forward read admits C3's triple, its centre agreeing, in every "
       "judged set: in each of the %s." % nw(len(SETS)))
    w_('')
    w_("Beside it, the forward read along M8.20.1's draw admitted, its centre agreeing, in sets %s. It was refused %s, its eigenvalues right "
       "of the imaginary axis not mirrored on the left within `b_g`, %s to %s `b_g` off; and in sets %s on both, by the count, five slow "
       "eigenvalues against six."
       % (lst(o_adm), ', '.join(parts[:-1]) + ' and ' + parts[-1] if len(parts) > 1 else parts[0],
          fx(min(mirror_off.values()), 2), fx(max(mirror_off.values()), 2), lst(count_off)))
    w_('')
    s1 = '%d minutes' % round(step1[0]) if round(min(step1)) == round(max(step1)) else '%d to %d minutes' % (round(min(step1)), round(max(step1)))
    w_("**The run.** Step 1 took %s in each job, the four at once. Each set's runs took %d to %d minutes with the four jobs at once; set 1's, "
       "job 1's last, took %d, the other three jobs ending within its first %s minutes. The jobs ended from %s to %s, and the assembly "
       "followed: %d h %02d min in all, against the design's estimate, about 4 hours (INFERRED there). Each job's resident memory peaked at {:,} to {:,} MiB, "
       "sampled every ten minutes (`%s.memory.txt`). No job stopped early.".format(min(peaks.values()), max(peaks.values()))
       % (s1, round(min(together)), round(max(together)), round(runs[1]), nw(math.ceil((others_end - s1_start) / 60.0)),
          min(ends.values())[11:16], max(ends.values())[11:16], int(total // 60), round(total % 60), RUN))
    w_('')
    w_('## What the reads show')
    w_('')
    w_("Read after the run. Nothing here changes the outcome. Every figure is from the run's outputs and the earlier reads' files (DERIVED).")
    w_('')
    e_ = [cen[d]['error_bg'] for d in SETS]
    f_ = [cen[d]['floor_bg'] for d in SETS]
    Bv = {round(cen[d]['bound_bg'], 6) for d in SETS}
    assert len(Bv) == 1
    Bv = Bv.pop()
    tw_ok = [d for d in range(1, 8) if TW[d]['centres']['two'] and TW[d]['centres']['two']['agrees']]
    above = [cen[d]['centre'] for d in SETS] + [TW[d]['centres']['two']['centre'] for d in tw_ok] + [bes[d]['centre']['centre'] for d in o_adm]
    assert all(c[0] > stored for c in above), 'every centre compared lies above the stored centre'
    below_tw = [TW[d]['centres']['two']['error_bg'] - cen[d]['error_bg'] for d in tw_ok]
    assert all(x > 0 for x in below_tw)
    below_o = [bes[d]['centre']['error_bg'] - cen[d]['error_bg'] for d in o_adm if d]
    assert all(x > 0 for x in below_o) and [d for d in o_adm if d] == o_adm
    w_("1. **The centre lies where the two-way read's did.** In the %s sets it lies %s to %s `b_g` above the stored centre, and its change on "
       "the first nine tenths is at most %s `b_g`, against `B` = %s `b_g` and its tenth. In sets %s, where the two-way read admitted, it lies "
       "%s to %s `b_g` below the two-way read's centre. In sets %s, where the forward read along M8.20.1's draw admitted, that read's centre "
       "lay %s `b_g` above the stored centre, and the paired read's lies %s `b_g` below it."
       % (nw(len(SETS)), fx(min(e_)), fx(max(e_)), sci(max(f_), 1), fx(Bv), lst(tw_ok), sci(min(below_tw), 1), sci(max(below_tw), 1),
          lst(o_adm), lst([fx(bes[d]['centre']['error_bg']) for d in o_adm]), lst([fx(x, 2) for x in below_o])))
    w_('')
    w_("2. **The forward-decaying half's fractions at `t = 0`,** the smallest of each fit's gated forward-decaying eigenvalues, paired and "
       "along M8.20.1's draw; \"five\" marks a fit holding five:")
    w_('')
    w_("| Set | Paired, all | Paired, first nine tenths | M8.20.1's draw, all | M8.20.1's draw, first nine tenths |")
    w_('|---|---|---|---|---|')
    for d in SETS:
        w_('| %d | %s |' % (d, ' | '.join([sci(minfr(mine[d][k]), 1) for k in FITS]
                                          + [sci(minfr(other[d][k]), 1) + (', five' if (d, k) in five else '') for k in FITS])))
    w_('')
    pm = [minfr(mine[d][k]) for d in SETS for k in FITS]
    om = [minfr(other[d][k]) for d in SETS for k in FITS]
    w_("   Paired, the smallest is %s to %s; along M8.20.1's draw it was %s to %s, the sixth below the gate in sets %s not among them."
       % (sci(min(pm), 1), sci(max(pm), 1), sci(min(om), 1), sci(max(om), 1), lst(count_off)))
    w_('')
    d_rng = [J[d]['halves']['fwd'][k]['decay']['range_bg'] for d in SETS for k in FITS]
    g_rng = [J[d]['halves']['fwd'][k]['grow']['range_bg'] for d in SETS for k in FITS]
    o_rng = []
    for d in SETS:
        for k in FITS:
            if (d, k) not in five:
                x = [v.real for v in side(other[d][k], True)]
                o_rng.append((max(x) - min(x)) / b)
    mm = [mine[d][k]['measures']['mirror']['in_b_g'] for d in SETS for k in FITS]
    w_("3. **The forward-decaying half is tight against `b_g`.** Its range, the peak to peak of its real parts, is %s to %s `b_g` in the paired fits; "
       "along M8.20.1's draw, where a fit held six, it was %s to %s `b_g`. The forward-growing half's is %s to %s `b_g` paired. The mirror "
       "pairing's least largest distance, `readcore.measures`' mirror, is %s to %s `b_g` in every paired fit, against the `b_g` the admission "
       "allows. The record's pattern, the forward-decaying half's range at least 100 times the forward-growing half's, holds in %d paired fits "
       "of %d, and held in every fit that held six along M8.20.1's draw, %d of %d."
       % (sci(min(d_rng), 1), sci(max(d_rng), 1), fx(min(o_rng), 2), fx(max(o_rng), 2), sci(min(g_rng), 1), sci(max(g_rng), 1),
          sci(min(mm), 1), sci(max(mm), 1), len(pat_fits), 2 * len(SETS), o_pat, 2 * len(SETS)))
    assert o_pat == len(o_rng) and all(bes[d]['pattern'][k] for d in SETS for k in FITS if (d, k) not in five)
    w_('')
    w_("4. **The values on the two triples,** each triple's smallest, as `member.excitation` gives them, along the stored directions and paired:")
    w_('')
    w_('| Set | Stored: growing, decaying | Paired: growing, decaying | Paired growing over stored |')
    w_('|---|---|---|---|')
    for d in SETS:
        w_('| %d | %s, %s | %s, %s | %s |' % (d, fx(st[d]['smallest'][0], 4), sci(st[d]['smallest'][1], 1), fx(ex[d]['smallest'][0], 4),
                                             fx(ex[d]['smallest'][1], 4), fx(ex[d]['smallest'][0] / st[d]['smallest'][0], 2)))
    w_('')
    w_("   The forward-growing triple keeps %s to %s of its stored value. %s"
       % (fx(min(keep), 2), fx(max(keep), 2),
          "Each paired value lies inside the range the calibration's 200 frames gave its set and triple (`recon/calib_paired_n32.out`)."
          if inside else "Not every paired value lies inside the range the calibration's 200 frames gave its set and triple (`recon/calib_paired_n32.out`)."))
    w_('')
    w_('## Limits')
    w_('')
    w_("- **One point, one step, eight sets,** as § 5 says: C3 at `ε = 2`, `N = 32`, at `h₀`. \"Holds\" is in every judged set, here all "
       "eight, not in every draw.")
    w_("- **Not M8.20.1's draw.** The read admits along M8.20.1's directions with the paired change; it does not say M8.20.1's draw would admit.")
    w_("- **The normalization scales the rest,** the forward-growing triple's values to %s to %s of the stored ones', and the hold does not "
       "separate the added excitation from that scaling." % (fx(min(keep), 2), fx(max(keep), 2)))
    w_("- **The cause stays INFERRED.** The paired change removes the stop in every judged set; how the weak excitation produces the refusals "
       "along M8.20.1's draw is not tested.")
    w_("- **MIT's read.** It applies M8.20.1's admission and (R1)'s centre tests to the forward read along directions of its own, re-scores "
       "nothing, and leaves M8.20.1's verdict untouched: `R4` stays NOT QUALIFIED.")
    w_('')
    w_('## What follows')
    w_('')
    w_("§ 4 for this reading: \"%s\" The refusals the paired draw resolves are in sets %s. What comes next is not registered here."
       % (HOLD, lst(o_no)))
    w_('')
    w_('## Every fit')
    w_('')
    w_("The count is the gated slow eigenvalues, right and left of the imaginary axis. Each set's file holds the fits' eigenvalues and "
       "fractions; the forward read along M8.20.1's draw is the C3 read's `set_fwd_1.json` for set 0 and the two-way read's `set_d.json` "
       "for sets 1 to 7.")
    w_('')
    w_('| Set | Directions | Fit | Rank | Count | Admitted | Why not |')
    w_('|---|---|---|---|---|---|---|')

    def why(a):
        if a['ok']:
            return ''
        o = off_bg(a['why'], b)
        if o is not None:
            return 'the mirror, %s `b_g` off' % fx(o, 2)
        if a['why'].startswith('rank:'):
            return 'the count, %s against 6' % re.match(r'rank: (\d+) ', a['why']).group(1)
        return a['why']

    def row(name, kind, fr, k):
        return '| %s | %s | %s | %d | %d, %d | %s | %s |' % (name, kind, FITNAME[k], fr['rank'], len(side(fr, False)), len(side(fr, True)),
                                                           'yes' if fr['admission']['ok'] else 'no', why(fr['admission']))
    for k in FITS:
        w_(row('the reproduction', "the record's", J['record']['reads']['fwd'][k], k))
    for d in SETS:
        for kind, fr in (('paired', mine[d]), ("M8.20.1's draw", other[d])):
            for k in FITS:
                w_(row(str(d), kind, fr[k], k))
    return '\n'.join(L) + '\n'


def main(argv):
    B = argv[1]
    text = build(B)
    out = os.path.join(B, 'RESULT_mirror.md')
    if os.path.exists(out) and '--force' not in argv:
        print('exists: %s (give --force to write it again)' % out)
        return 2
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    print('%s  %d lines  sha256 %s' % (out, text.count('\n'), sha(out)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
