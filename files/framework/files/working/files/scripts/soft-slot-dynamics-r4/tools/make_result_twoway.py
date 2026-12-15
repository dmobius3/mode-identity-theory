"""Write paper3_r4/RESULT_twoway.md from the two-way read's run outputs: every table and figure computed here, nothing
typed but words. Standard library only.
Usage: python3 -I -B tools/make_result_twoway.py <paper3_r4 folder> [--force]"""
import hashlib, json, math, os, re, sys

RUN = 'out/twoway_20261215T161409Z'
FITS = ('full', 'floor')
FITNAME = {'full': 'all', 'floor': 'first nine tenths'}
READNAME = {'fwd': 'forward', 'bwd': 'backward', 'two': 'two-way'}
SETS = ['record'] + list(range(1, 8))
NAMES = ('The two-way read holds where the forward read stops', 'Both reads hold', 'The two-way read stops')
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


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


def setname(d):
    return "the record's" if d == 'record' else str(d)


def build(B):
    R = os.path.join(B, RUN)
    J = {d: json.load(open(os.path.join(R, 'set_%s.json' % d))) for d in SETS}
    rd = json.load(open(os.path.join(R, 'reading.json')))
    rp = json.load(open(os.path.join(R, 'repro.json')))
    r1 = json.load(open(os.path.join(R, 'r1.json')))
    logs = {k: open(os.path.join(R, k), encoding='utf-8').read() for k in sorted(os.listdir(R)) if k.endswith('.out')}
    mem = open(os.path.join(B, RUN + '.memory.txt'), encoding='utf-8').read()
    c3r = json.load(open(os.path.join(B, 'out/run_20261214T184437Z/reading.json')))
    stored = c3r['jacobian']['stored_centre'][0]
    b = J['record']['b']
    assert all(J[d]['b'] == b for d in SETS) and c3r['b'] == b
    fresh = list(range(1, 8))
    judged = rd['judged']
    S = rd['sets']

    stamp = lambda k: re.search(r'start (\S+Z);', logs[k].split('\n')[0]).group(1)   # noqa: E731
    t0, ta = stamp('start.out'), stamp('assemble.out')
    ends = sorted(re.search(r'^end (\S+Z): done$', logs['job_%d.out' % j], re.M).group(1) for j in range(1, 5))
    tm = lambda s: int(s[11:13]) * 60 + int(s[14:16]) + int(s[17:19]) / 60.0   # noqa: E731
    total = tm(ta) - tm(t0)
    step1 = [float(re.search(r'^step 1 held \(([0-9.]+) s\)', logs['job_%d.out' % j], re.M).group(1)) / 60 for j in range(1, 5)]
    runs = [J[d]['runs'][w]['seconds_runs'] / 60 for d in SETS for w in ('fwd', 'bwd')]
    c1 = max(J[d]['runs'][w]['control1']['worst'] for d in SETS for w in ('fwd', 'bwd'))
    c7 = max(J[d]['runs'][w]['control7']['worst'] for d in SETS for w in ('fwd', 'bwd'))
    assert not any(J[d]['runs'][w]['excluded'] or J[d]['runs'][w]['past_cbar'] for d in SETS for w in ('fwd', 'bwd'))
    rot = max(abs(x - y) for d in SETS for x, y in zip(J[d]['runs']['fwd']['rotation'], J[d]['runs']['bwd']['rotation']))
    peaks = {}
    for line in mem.splitlines():
        m = re.match(r'\s+(\d+) (\d+)$', line)
        if m:
            peaks[m.group(1)] = max(peaks.get(m.group(1), 0), int(m.group(2)))
    assert len(peaks) == 4
    h0r = J['record']['h0']
    h0dev = max(abs(J[d]['h0'] - h0r) / h0r for d in fresh)
    n0s = {J[d]['n0'] for d in SETS}
    assert n0s == {6256}

    def slow(d, w, k):
        return [complex(*p) for p in J[d]['reads'][w][k]['slow']]

    def decaying(w, z):   # the forward-decaying side: left in the forward fit, right in the backward fit
        return z.real < 0 if w == 'fwd' else z.real > 0

    sub = []   # eigenvalues inside the slow circle below the fraction gate, by set and fit
    for d in SETS:
        for w in ('fwd', 'bwd'):
            for k in FITS:
                f = J[d]['reads'][w][k]
                ev = [complex(*p) for p in f['eigenvalues']]
                for j, (z, fr) in enumerate(zip(ev, f['fractions_all'])):
                    if abs(z) < 1.0 and fr < 1e-3:
                        sub.append((d, w, k, z, fr))
    notformed = [d for d in fresh if not all(J[d]['two_way'][k]['formed'] for k in FITS)]
    formed = [d for d in fresh if d not in notformed]
    short = [(d, w, k) for d in SETS for w in ('fwd', 'bwd') for k in FITS
             if len(slow(d, w, k)) != 6]
    assert {(d, w, k) for d, w, k, _, _ in sub} == set(short), 'every short fit holds one sub-gate eigenvalue, and only they'
    assert all(len(slow(d, w, k)) == 5 and decaying(w, z) for d, w, k, z, _ in sub)
    assert sorted({d for d, _, _ in short}) == notformed
    minfr = {(d, w, k): min(fr for z, fr in zip(slow(d, w, k), J[d]['reads'][w][k]['fractions']) if decaying(w, z))
             for d in SETS for w in ('fwd', 'bwd') for k in FITS}
    cen = {d: J[d]['centres'] for d in SETS}
    B_ = {round(cen[d]['two']['bound_bg'], 6) for d in SETS if cen[d]['two']}
    assert len(B_) == 1
    Bv = B_.pop()
    off = {}
    for d in SETS:
        for k in FITS:
            a = J[d]['reads']['fwd'][k]['admission']
            if not a['ok'] and 'mirrored' in a['why']:
                off[(d, k)] = float(re.search(r'([0-9.e-]+) off$', a['why']).group(1)) / b
    fwd_ok = [d for d in fresh if S[str(d)]['fwd_admits']]
    bwd_ok = [d for d in fresh if S[str(d)]['bwd_admits']]
    two_ok = [d for d in fresh if S[str(d)]['two_admits'] and S[str(d)]['two_agrees']]
    fwd_no = [d for d in fresh if d not in fwd_ok]
    mirror_sets = sorted({d for (d, k) in off if d != 'record'})
    count_sets = [d for d in fwd_no if d not in mirror_sets]
    assert rd['reading'] == NAMES[2] and judged == fresh and rd['missing'] == []
    ranks = [J['record']['reads'][w][k]['rank'] for w in ('fwd', 'bwd') for k in FITS]
    assert rp['passed'] and all(v['bit_for_bit'] for v in rp['fits'].values())
    assert [rp['fits']['%s %s' % (w, k)]['record_rank'] for w in ('fwd', 'bwd') for k in FITS] == ranks
    lst = lambda xs: ', '.join(str(x) for x in xs[:-1]) + ' and ' + str(xs[-1]) if len(xs) > 1 else str(xs[0])   # noqa: E731
    two_c = [cen[d]['two']['error_bg'] for d in formed]
    two_f = [cen[d]['two']['floor_bg'] for d in formed]
    zc = lambda x: complex(x[0], x[1])   # noqa: E731
    bwd_gap = max(abs(zc(cen[d]['bwd']['centre']) - zc(cen[d]['two']['centre'])) / b for d in formed)
    exc = {d: J[d]['excitation'] for d in SETS}
    shares = [x for d in fresh for x in exc[d]['share']]
    third = {d: exc[d]['values'][0][2] for d in SETS}
    order = sorted(fresh, key=lambda d: third[d])
    assert set(order[:2]) == set(notformed)
    nxt = order[2]

    L = []
    w_ = L.append
    w_("# R4's stop at C3: the two-way read along fresh directions, the result")
    w_('')
    w_("**Status (2026-12-15):** run once, `%s/`, from %s to the assembly at %s. The script was `twoway_read.py` at its frozen SHA-256 "
       "(`%s…`), calling the C3 read's `c3_read.py` (`%s…`) unchanged, under `DESIGN_twoway_v3.md` (`%s…`). The MIT checkout was main's "
       "`2eb8c823`, clean, its three code folders' trees the pin's, `7a1ef221`. Graded as `DESIGN_twoway_v3.md` § 4 registered it, by "
       "`twoway_read.py --assemble`; the terms, the reading and what § 4 reports in every case are in `reading.json`."
       % (RUN, t0, ta, sha(os.path.join(B, 'twoway_read.py'))[:8], sha(os.path.join(B, 'c3_read.py'))[:8],
          sha(os.path.join(B, 'DESIGN_twoway_v3.md'))[:8]))
    w_('')
    w_('## The registered outcome')
    w_('')
    w_("**%s.** It admits C3's triple, its centre agreeing, in %s of the %s judged sets; in sets %s its six are not formed. By § 4, Paper 3 "
       "cannot report the triple by the two-way read, and the cause of `R4`'s stop stays OPEN." % (NAMES[2], nw(len(two_ok)), nw(len(judged)), lst(notformed)))
    w_('')
    w_('| Term | Value |')
    w_('|---|---|')
    w_("| The reproduction: the record's set's four fits against the C3 read's | ranks %s, the C3 read's; every spectrum bit for bit; passed |" % ', '.join(str(r) for r in ranks))
    w_("| The round trip, set 1's first direction | %s of `\\|(q, p)\\|`, against 10⁻¹⁰; passed |" % sci(r1['rev']))
    w_('| Sets judged | %d of %d |' % (len(judged), len(fresh)))
    w_('| The two-way read admits, its centre agreeing | %d of %d: sets %s |' % (len(two_ok), len(judged), lst(two_ok)))
    w_('| The forward read admits | %d of %d: sets %s |' % (len(fwd_ok), len(judged), lst(fwd_ok)))
    w_('| The backward read admits | %d of %d: sets %s |' % (len(bwd_ok), len(judged), lst(bwd_ok)))
    w_("| The record's pattern, in the forward read | %d of %d |" % (rd['counts']['pattern'], len(judged)))
    w_('')
    nshort = sorted({(w, k) for d, w, k in short})
    assert nshort == [('bwd', 'full'), ('fwd', 'floor'), ('fwd', 'full')]
    w_("**Which gate refused the two-way read,** where § 4 says the next design starts. In sets %s, three of the four fits hold five slow "
       "eigenvalues passing the gates, not six: both forward fits, and the backward fit on all the observations. Each holds a sixth inside the "
       "slow circle, on the forward-decaying side, whose fitted fraction at `t = 0` is below 10⁻³: the fraction gate, which § 5 registered "
       "(\"An eigenvalue whose fitted fraction there is below 10⁻³ does not count toward that fit's required six\"). The six are then not "
       "formed in either fit of either set. The sixth, its `|Re|` less the stored centre:" % lst(notformed))
    w_('')
    w_('| Set | Read | Fit | `\\|Re\\|` less the stored centre, `b_g` | Fraction at `t = 0` |')
    w_('|---|---|---|---|---|')
    for d, w, k, z, fr in sorted(sub, key=lambda t: (t[0], t[1] == 'bwd', t[2] == 'floor')):
        w_('| %s | %s | %s | %s | %s |' % (d, READNAME[w], FITNAME[k], sci((abs(z.real) - stored) / b, 2), sci(fr)))
    w_('')
    bf = [minfr[(d, 'bwd', 'floor')] for d in notformed]
    w_("The backward fits on the first nine tenths hold six in both sets, their forward-decaying half's smallest fraction %s." % lst([sci(x) for x in bf]))
    w_('')
    w_('**The controls.** Every set passed in both reads: control 1 at most %s, against 10⁻¹¹, and control 7 at most %s, against 10⁻¹⁰. '
       'No run stopped past C-bar, every run finished, and no set was excluded. Within a set the two reads\' measured rotations differ by at '
       'most %s. Each fresh set\'s `h₀` is the record\'s within %s, and every set ran %s steps.'
       % (sci(c1), sci(c7), sci(rot), sci(h0dev, 0), '{:,}'.format(n0s.pop())))
    w_('')
    w_("**§ 2's two questions, in the registered terms:**")
    w_("1. **The two-way read** admits the triple, its centre agreeing, in sets %s, and is not formed in sets %s: it does not hold."
       % (lst(two_ok), lst(notformed)))
    w_("2. **The forward read** fails its admission in %s sets, %s, and admits in sets %s. In sets %s it is refused as along the record's "
       "directions, its eigenvalues right of the imaginary axis not mirrored on the left within `b_g`, %s to %s `b_g` off; in sets %s by the "
       "count, five slow eigenvalues against six."
       % (nw(len(fwd_no)), lst(fwd_no), lst(fwd_ok), lst(mirror_sets), fx(min(v for (d, k), v in off.items() if d != 'record'), 2),
          fx(max(v for (d, k), v in off.items() if d != 'record'), 2), lst(count_sets)))
    w_('')
    w_('The backward read admits in the %s sets where the two-way read does; in sets %s its fit on all the observations holds five.'
       % (nw(len(bwd_ok)), lst(notformed)))
    w_('')
    assert bwd_ok == two_ok
    s1 = '%d minutes' % round(step1[0]) if round(min(step1)) == round(max(step1)) else '%d to %d minutes' % (round(min(step1)), round(max(step1)))
    w_("**The run.** Step 1 took %s in each job, the four at once. Each read's runs took %d to %d minutes, the round trip %d. "
       "The jobs ended from %s to %s, and the assembly followed: %d h %02d min in all, against the design's 5.5 hours (INFERRED there). "
       "Each job's resident memory peaked at {:,} to {:,} MiB, sampled every ten minutes (`%s.memory.txt`). No job stopped early.".format(min(peaks.values()), max(peaks.values()))
       % (s1, round(min(runs)), round(max(runs)), round(r1['seconds'] / 60), ends[0][11:16], ends[-1][11:16],
          int(total // 60), round(total % 60), RUN))
    w_('')
    w_('## What the reads show')
    w_('')
    w_('Read after the run. Nothing here changes the outcome. Every figure is from the run\'s outputs (DERIVED).')
    w_('')
    fw_c = {d: cen[d]['fwd'] for d in fwd_ok}
    w_("1. **Wherever the two-way six formed, it admitted and its centre agreed.** In sets %s its centre lies %s to %s `b_g` above the stored "
       "centre, and its change on the first nine tenths is at most %s `b_g`, against `B` = %s `b_g` and its tenth. The backward read's centre lies "
       "within %s `b_g` of the two-way read's in each of these sets. Where the forward read admits, in sets %s, its centre lies %s above, its "
       "change on the first nine tenths %s, and it agrees too."
       % (lst(formed), fx(min(two_c)), fx(max(two_c)), sci(max(two_f), 1), fx(Bv), sci(bwd_gap, 1), lst(fwd_ok),
          lst([fx(fw_c[d]['error_bg']) for d in fwd_ok]), lst([fx(fw_c[d]['floor_bg'], 3) for d in fwd_ok])))
    assert all(fw_c[d]['agrees'] for d in fwd_ok)
    w_('')
    fsub = [(abs(z.real) - stored) / b for d, w, k, z, fr in sub if w == 'fwd']
    bsub = [(abs(z.real) - stored) / b for d, w, k, z, fr in sub if w == 'bwd']
    near = {}
    for d, w, k, z, fr in sub:
        g = [x for x in slow(d, w, k) if decaying(w, x)]
        near[(d, w, k)] = max(abs(abs(z.real) - abs(x.real)) for x in g) / b
    fnear = [near[t] for t in near if t[1] == 'fwd']
    bnear = [near[t] for t in near if t[1] == 'bwd']
    w_("2. **The sixth sits apart from its fit's other forward-decaying modes in the forward fits, and beside them in the backward fits.** In "
       "the forward fits its `|Re|` lies %s to %s `b_g` above the stored centre, %s to %s `b_g` from the fit's two gated forward-decaying "
       "eigenvalues; in the backward fits on all the observations, %s and %s `b_g` above it, within %s `b_g` of them."
       % (fx(min(fsub), 1), fx(max(fsub), 1), fx(min(fnear), 1), fx(max(fnear), 1), fx(min(bsub), 2), fx(max(bsub), 2), fx(max(bnear), 2)))
    w_('')
    w_("3. **The forward-decaying half's fractions at `t = 0`,** the smallest of each fit's gated forward-decaying eigenvalues; the sixth below "
       "the gate is not among them, and \"five\" marks a fit holding five:")
    w_('')
    w_('| Set | Forward, all | Forward, first nine tenths | Backward, all | Backward, first nine tenths |')
    w_('|---|---|---|---|---|')
    for d in SETS:
        w_('| %s | %s |' % (setname(d), ' | '.join(sci(minfr[(d, w, k)], 1) + (', five' if len(slow(d, w, k)) == 5 else '')
                                                   for w in ('fwd', 'bwd') for k in FITS)))
    w_('')
    ok_min, md, mw, mk = min((minfr[(d, w, k)], d, w, k) for d in ['record'] + formed for w in ('fwd', 'bwd') for k in FITS)
    w_("   Where the six formed, in every fit of the record's set and sets %s, the smallest of them is %s, in %s %s fit on %s. Along the "
       "record's directions § 1 gave 0.0096 to 0.050 forward."
       % (lst(formed), sci(ok_min, 1), "the record's set's" if md == 'record' else "set %d's" % md, READNAME[mw],
          'all the observations' if mk == 'full' else 'the first nine tenths'))
    w_('')
    w_("4. **The excitation's third singular value is smallest in sets %s, by a narrow margin.** `member.excitation`'s three singular values "
       "on the triple's eigenvectors, as the record reports them; a group is spanned when all three are nonzero. Every direction's share in "
       "the targets' eigenspaces is %s to %s, an even split being 0.5." % (lst(order[:2]), fx(min(shares)), fx(max(shares))))
    w_('')
    w_('| Set | First | Second | Third |')
    w_('|---|---|---|---|')
    for d in SETS:
        w_('| %s | %s |' % (setname(d), ' | '.join(fx(v, 4) for v in exc[d]['values'][0])))
    w_('')
    w_("   The two sets where the six did not form hold the two smallest third values, %s; set %d's, %s, is %d per cent above set %d's, and "
       "its six formed. Found after the run in seven sets, this is an association, not a tested cause."
       % (lst([fx(third[d], 4) for d in order[:2]]), nxt, fx(third[nxt], 4), round(100 * (third[nxt] / third[order[1]] - 1)), order[1]))
    w_('')
    w_('## Limits')
    w_('')
    w_('- **One point, one step, seven sets,** as § 5 says: C3 at `ε = 2`, `N = 32`, at `h₀`.')
    w_("- **The fraction gate at `t = 0` is readcore's,** applied in each fit to its own modes, as § 5 registered.")
    w_('- **Why the sixth falls below the gate in sets %s is not tested,** nor whether it is the triple\'s third mode, fitted weakly (OPEN).' % lst(notformed))
    w_("- **MIT's read.** It applies M8.20.1's admission to six eigenvalues from two fits, re-scores nothing, and leaves M8.20.1's verdict "
       "untouched: `R4` stays NOT QUALIFIED.")
    w_('')
    w_('## What follows')
    w_('')
    w_("§ 4 for this reading: \"Paper 3 cannot then report the triple by it, and the cause of `R4`'s stop stays OPEN. Which gate or test "
       "refused the two-way read, in which set and fit, is where the next design starts.\" The gate is the fraction gate at `t = 0`, through "
       "the count of six, in sets %s: in both forward fits and in the backward fit on all the observations. What comes next is not registered here."
       % lst(notformed))
    w_('')
    w_('## Every fit')
    w_('')
    w_('The count is the slow eigenvalues passing the gates, right and left of the imaginary axis; for the two-way read, whether its six are '
       'formed. Each set\'s file holds the fits\' eigenvalues and fractions.')
    w_('')
    w_('| Set | Read | Fit | Rank | Count | Admitted | Why not |')
    w_('|---|---|---|---|---|---|---|')

    def why(a):
        if a['ok']:
            return ''
        if 'mirrored' in a['why']:
            return 'the mirror, %s `b_g` off' % fx(float(re.search(r'([0-9.e-]+) off$', a['why']).group(1)) / b, 2)
        if a['why'].startswith('rank:'):
            return 'the count, %s against 6' % re.match(r'rank: (\d+) ', a['why']).group(1)
        if a['why'].startswith('the forward and the backward fits do not hold six'):
            return 'neither fit holds six'
        if a['why'].startswith('the forward fit does not hold six'):
            return 'the forward fit does not hold six'
        if a['why'].startswith('the backward fit does not hold six'):
            return 'the backward fit does not hold six'
        return a['why']
    for d in SETS:
        for w in ('fwd', 'bwd', 'two'):
            for k in FITS:
                if w == 'two':
                    t = J[d]['two_way'][k]
                    w_('| %s | two-way | %s | | %s | %s | %s |' % (setname(d), FITNAME[k], 'formed' if t['formed'] else 'not formed',
                                                               'yes' if t['admission']['ok'] else 'no', why(t['admission'])))
                else:
                    f = J[d]['reads'][w][k]
                    zs = slow(d, w, k)
                    w_('| %s | %s | %s | %d | %d, %d | %s | %s |' % (setname(d), READNAME[w], FITNAME[k], f['rank'], sum(z.real > 0 for z in zs),
                                                                 sum(z.real < 0 for z in zs), 'yes' if f['admission']['ok'] else 'no', why(f['admission'])))
    return '\n'.join(L) + '\n'


def main(argv):
    B = argv[1]
    text = build(B)
    out = os.path.join(B, 'RESULT_twoway.md')
    if os.path.exists(out) and '--force' not in argv:
        print('exists: %s (give --force to write it again)' % out)
        return 2
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    print('%s  %d lines  sha256 %s' % (out, text.count('\n'), sha(out)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
