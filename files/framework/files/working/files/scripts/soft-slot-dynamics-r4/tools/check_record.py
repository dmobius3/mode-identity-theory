"""The record's own check: run from the record's folder, standard library only.

Items: 1 the files against SHA256SUMS; every output the C3 read's, the two-way read's, the mirror read's and their
rehearsals' logs name by SHA-256, kept at it, and the ones not kept exactly those the record names; 2 every run, rehearsal and
development log opens with the SHA-256 of the scripts and design here, and the checkout at its pin, clean, every file at its
pin and blob, or for the two-way read, the checkout with the pin's code folders, clean, and c3_read.py frozen and landed, and
for the mirror read, twoway_read.py too; 3 RECORD.md: every hash, time, tally, figure and code line it quotes, against the files; 4 every
check here rerun on a copy of the folder, with its arms, exiting 0 and equal to its logged output byte for byte (the v4 design
check's log by the superset rule below), and RESULT_c3.md, RESULT_twoway.md and RESULT_mirror.md rewritten byte for byte;
5 RECORD.md's links; 6 RECORD.md's prose.
Usage: python3 -I -B tools/check_record.py <folder> [--arms]
Its outputs, tools/check_record.out and tools/check_record_arms.out, are left out of SHA256SUMS with SHA256SUMS itself.
"""
import ast, copy, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from collections import Counter

LEFT_OUT = 'out/run_20261214T184437Z/jacobian/before.npz'
SELF = ('SHA256SUMS', 'tools/check_record.out', 'tools/check_record_arms.out')
SYN = 'out/run_20261214T152302Z'
C3 = 'out/run_20261214T184437Z'
REH = 'tools/dev_c3/rehearsal_n16'
OUTPUT_LOGS = ['start.out', 'job_fwd.out', 'job_bwd.out', 'job_fwd8.out', 'job_bwd8.out', 'jacobian/run.out', 'assemble.out']
TW = 'out/twoway_20261215T161409Z'
TWDEV = 'tools/dev_twoway'
TW_LOGS = ['start.out', 'job_1.out', 'job_2.out', 'job_3.out', 'job_4.out', 'assemble.out']
TW_ROOTS = [TW, TWDEV + '/rehearsal_n16', TWDEV + '/failpath_gate', TWDEV + '/failpath_incomplete']
TW_NAMED = ['twoway_read.py', 'c3_read.py', 'DESIGN_twoway_v3.md']
MR = 'out/mirror_20261216T030043Z'
MRDEV = 'tools/dev_mirror'
MR_ROOTS = [MR, MRDEV + '/rehearsal_n16', MRDEV + '/failpath_gate', MRDEV + '/failpath_incomplete']
MR_NAMED = ['mirror_read.py', 'twoway_read.py', 'c3_read.py', 'DESIGN_mirror_v3.md']
NOT_KEPT = {C3: [C3 + '/jacobian/before.npz'],
            REH: [REH + '/jacobian/before.json', REH + '/jacobian/before.npz', REH + '/jacobian/spectra.json'],
            **{r: [] for r in TW_ROOTS + MR_ROOTS}}
LOGS = {  # log: (its first line's marker, the files whose SHA-256 it must carry)
    SYN + '/run.out': ('run;', ['r4_halves.py', 'DESIGN_v4.md']),
    'tools/r4_halves_dev.out': ('dev;', ['r4_halves.py', 'DESIGN_v4.md']),
    **{C3 + '/job_%s.out' % j: ('job %s,' % j, ['c3_read.py', 'DESIGN_c3_v3.md', 'c3_jacobian.py']) for j in ('fwd', 'bwd', 'fwd8', 'bwd8')},
    C3 + '/jacobian/run.out': ('run;', ['c3_jacobian.py', 'DESIGN_c3_v3.md']),
    C3 + '/assemble.out': ('assemble,', ['c3_read.py', 'DESIGN_c3_v3.md']),
    C3 + '/start.out': ('start,', ['c3_read.py', 'DESIGN_c3_v3.md']),
    **{C3 + '/console_%s.txt' % j: ('job %s,' % j, ['c3_read.py', 'DESIGN_c3_v3.md', 'c3_jacobian.py']) for j in ('fwd', 'bwd', 'fwd8', 'bwd8')},
    C3 + '/console_jacobian.txt': ('run;', ['c3_jacobian.py', 'DESIGN_c3_v3.md']),
    C3 + '/console_assemble.txt': ('assemble,', ['c3_read.py', 'DESIGN_c3_v3.md']),
    'tools/dev_c3/jacobian_dev.out': ('dev;', ['c3_jacobian.py', 'DESIGN_c3_v3.md']),
    'tools/dev_c3/read_dev.out': ('dev,', ['c3_read.py', 'DESIGN_c3_v3.md', 'c3_jacobian.py']),
    **{REH + '/' + f: ('REHEARSAL', ['c3_jacobian.py', 'DESIGN_c3_v3.md'] + ([] if f.startswith('jacobian') else ['c3_read.py']))
       for f in OUTPUT_LOGS},
    **{TW + '/' + f: ('two-way read, %s, start' % f[:-4].replace('_', ' '), TW_NAMED) for f in TW_LOGS},
    **{r + '/' + f: ('two-way read, %s, REHEARSAL at N = 16, start' % f[:-4].replace('_', ' '), TW_NAMED)
       for r in TW_ROOTS[1:] for f in TW_LOGS},
    TWDEV + '/dev.out': ('two-way read, dev, start', TW_NAMED),
    **{MR + '/' + f: ('mirror read, %s, start' % f[:-4].replace('_', ' '), MR_NAMED) for f in TW_LOGS},
    **{r + '/' + f: ('mirror read, %s, REHEARSAL at N = 16, start' % f[:-4].replace('_', ' '), MR_NAMED)
       for r in MR_ROOTS[1:] for f in TW_LOGS},
    MRDEV + '/dev.out': ('mirror read, dev, start', MR_NAMED),
}
FAIL_LOGS = {TW_ROOTS[2]: ['start.out', 'job_1.out', 'job_2.out', 'assemble.out'],
             TW_ROOTS[3]: ['start.out', 'job_1.out', 'job_4.out', 'assemble.out'],
             MR_ROOTS[2]: ['start.out', 'job_1.out', 'job_2.out', 'job_3.out', 'assemble.out'],
             MR_ROOTS[3]: ['start.out', 'job_1.out', 'job_4.out', 'assemble.out']}
LOGS = {k: v for k, v in LOGS.items() if k.rsplit('/', 1)[0] not in FAIL_LOGS or k.split('/')[-1] in FAIL_LOGS[k.rsplit('/', 1)[0]]}
TW_DONE = [TW + '/job_%d.out' % j for j in range(1, 5)] + [TW_ROOTS[1] + '/job_%d.out' % j for j in range(1, 5)]
MR_DONE = [MR + '/job_%d.out' % j for j in range(1, 5)] + [MR_ROOTS[1] + '/job_%d.out' % j for j in range(1, 5)]
RERUNS = [  # (logged output, command after python3 -I -B)
    ('check_design_v4.out', ['tools/check_design.py', '.', 'v4']),
    ('check_design_v4_arms.out', ['tools/check_design.py', '.', 'v4', '--arms']),
    ('tools/check_result.out', ['tools/check_result.py', '.']),
    ('tools/check_result_arms.out', ['tools/check_result.py', '.', '--arms']),
    ('tools/check_c3_v3.out', ['tools/check_c3.py', '.']),
    ('tools/check_c3_v3_arms.out', ['tools/check_c3.py', '.', '--arms']),
    ('tools/check_c3_result.out', ['tools/check_c3_result.py', '.']),
    ('tools/check_c3_result_arms.out', ['tools/check_c3_result.py', '.', '--arms']),
    ('tools/check_twoway_result.out', ['tools/check_twoway_result.py', '.']),
    ('tools/check_twoway_result_arms.out', ['tools/check_twoway_result.py', '.', '--arms']),
    ('tools/check_mirror_impl.out', ['tools/check_mirror_impl.py', '.']),
    ('tools/check_mirror_impl_arms.out', ['tools/check_mirror_impl.py', '.', '--arms']),
    ('tools/check_mirror_result.out', ['tools/check_mirror_result.py', '.']),
    ('tools/check_mirror_result_arms.out', ['tools/check_mirror_result.py', '.', '--arms']),
]
REWRITES = [('tools/make_result_c3.py', 'RESULT_c3.md'), ('tools/make_result_twoway.py', 'RESULT_twoway.md'),
            ('tools/make_result_mirror.py', 'RESULT_mirror.md')]
HASHED = {  # RECORD.md's short hashes: the file each one names
    'r4_halves.py': 'r4_halves.py', 'DESIGN_v4.md': 'DESIGN_v4.md', 'c3_read.py': 'c3_read.py',
    'c3_jacobian.py': 'c3_jacobian.py', 'DESIGN_c3_v3.md': 'DESIGN_c3_v3.md',
    'twoway_read.py': 'twoway_read.py', 'DESIGN_twoway_v3.md': 'DESIGN_twoway_v3.md',
    'mirror_read.py': 'mirror_read.py', 'DESIGN_mirror_v3.md': 'DESIGN_mirror_v3.md',
}
SUPERSET = {  # logged before sources/ gained the C3 read's files: rerun, it adds one line per source added since
    'check_design_v4.out': re.compile(r'^PASS  2  source (\S+) matches its pin$'),
}
QUOTES = [  # (what RECORD.md says, the note it comes from, what the note says)
    ('puts at most 6.4 × 10⁻¹³ on the forward-decaying triple', 'DESIGN_mirror_v3.md',
     ['the columns put at most 6.4 × 10⁻¹³ on the forward-decaying triple']),
    ("that triple's smallest value is 2.7 × 10⁻⁵ to 1.9 × 10⁻³", 'DESIGN_mirror_v3.md',
     ["the forward-decaying triple's smallest value is 2.7 × 10⁻⁵ to 1.9 × 10⁻³"]),
    ("H is not supported: the drift does not make the pattern at the chain's sizes.", 'RESULT.md',
     ["H is not supported: the drift does not make the pattern at the chain's sizes."]),
    ('P1 and P5 hold; P2, P3 and P4 fail.', 'RESULT.md',
     ['| P1, the exact flow | holds |', '| P2, the drift, forward | fails |', '| P3, the drift, backward | fails |',
      '| P4, reverse order, at `η₀` | fails |', '| P5, the size, at `η₀` | holds |']),
    ('No reading, reported as it falls.', 'RESULT_c3.md', ['so the read is reported as it falls']),
    ('The forward ladder falls, 1/78 and 1/132 against the line of 1/8', 'RESULT_c3.md',
     ['| 1/78 | 1/132 | falls |', 'against the line of 1/8']),
    ('shows no swap, 4,680 and 730', 'RESULT_c3.md', ['| 4,680 | 730 | no swap |']),
    ('neither half is spread against the other, 2.3 and 6.5 against the line of 100', 'RESULT_c3.md',
     ['| 2.3 | 6.5 | neither |', 'by 2.3 and 6.5 times, against the line of 100']),
    ('No row of the design\'s table takes that outcome.', 'RESULT_c3.md', ["No row of § 4's table takes that"]),
    ('all 24 fits count', 'RESULT_c3.md', ['All 24 fits count']),
    ('the C3 read 9 h 16 min', 'RESULT_c3.md', ['In all, 9 h 16 min']),
    ('**The two-way read stops.**', 'RESULT_twoway.md', ['## The registered outcome\n\n**The two-way read stops.**']),
    ('It admits the triple, its centre agreeing, in five of the seven fresh sets, 1, 3, 5, 6 and 7', 'RESULT_twoway.md',
     ['| The two-way read admits, its centre agreeing | 5 of 7: sets 1, 3, 5, 6 and 7 |', '| Sets judged | 7 of 7 |']),
    ('in sets 2 and 4 its six are not formed', 'RESULT_twoway.md', ['in sets 2 and 4 its six are not formed']),
    ('its fitted fraction at `t = 0` below the gate of 10⁻³', 'RESULT_twoway.md', ['| 2 | forward | all | 175 | 1.3 × 10⁻⁴ |',
     '| 4 | forward | first nine tenths | 20.0 | 7.3 × 10⁻⁴ |']),
    ('Read alone, the forward read admits in sets 3 and 7.', 'RESULT_twoway.md', ['| The forward read admits | 2 of 7: sets 3 and 7 |']),
    ('the two-way read 5 h 18 min', 'RESULT_twoway.md', ['5 h 18 min in all']),
    ('**The mirror read holds.**', 'RESULT_mirror.md', ['## The registered outcome\n\n**The mirror read holds.**']),
    ('In each of the eight sets both triples cleared the line', 'RESULT_mirror.md',
     ['In each of the eight sets both triples cleared the line', '| Sets judged | 8 of 8 |',
      '| The read passes: both fits admit, and the centre agrees | 8 of 8 |']),
    ('It passes in sets 0, 1, 2, 4, 5 and 6, where the forward read along M8.20.1\'s draw was refused', 'RESULT_mirror.md',
     ["| Passes where the forward read along M8.20.1's draw was refused | 6: sets 0, 1, 2, 4, 5 and 6 |"]),
    ('and in sets 3 and 7, where it admitted', 'RESULT_mirror.md', ['| Fails where that read admitted | none of 2: sets 3 and 7 |']),
    ('weak excitation of the forward-decaying triple as a contributor to the refusals the paired draw resolves, INFERRED, and '
     'not separated from the normalization\'s scaling', 'DESIGN_mirror_v3.md',
     ["weak excitation of the forward-decaying triple as a contributor to the refusals the paired draw resolves: INFERRED from this "
      "read, set by set beside the forward read along M8.20.1's draw, and not separated from the normalization's scaling (§ 5)"]),
    ('the mirror read 3 h 29 min', 'RESULT_mirror.md', ['3 h 29 min in all']),
]
NOT_KEPT_SAID = ("The rehearsal's `jacobian/before.json`, `before.npz` and `spectra.json` are not here; "
                 "`tools/dev_c3/rehearsal_n16/jacobian/run.out` names them by their SHA-256s.")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def gather(folder):
    F = {'files': {}, 'sums': None, 'reruns': {}, 'rc': {}, 'rewrite': {}, 'folder': folder}
    for d, _, fs in os.walk(folder):
        for f in fs:
            p = os.path.relpath(os.path.join(d, f), folder)
            if '__pycache__' in p or f == '.DS_Store':
                continue
            F['files'][p] = open(os.path.join(d, f), 'rb').read()
    F['sums'] = F['files'].get('SHA256SUMS', b'').decode()
    tmp = tempfile.mkdtemp()
    try:
        work = os.path.join(tmp, 'r')
        shutil.copytree(folder, work, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store'))
        for out, cmd in RERUNS:
            r = subprocess.run([sys.executable, '-I', '-B'] + cmd, cwd=work, capture_output=True)
            F['reruns'][out] = r.stdout
            F['rc'][out] = r.returncode
        F['rewrite'] = {}
        for tool, note in REWRITES:
            r = subprocess.run([sys.executable, '-I', '-B', tool, '.', '--force'], cwd=work, capture_output=True)
            F['rewrite'][note] = (r.returncode, open(os.path.join(work, note), 'rb').read())
    finally:
        shutil.rmtree(tmp)
    return F


def checks(F):
    fl, rows = F['files'], []

    def add(item, name, ok):
        rows.append((item, name, bool(ok)))

    # 1. the files
    listed = {}
    for line in F['sums'].splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        add(1, 'SHA256SUMS line well formed: %s' % line[:80], m)
        if m:
            listed[m.group(2)] = m.group(1)
    want = sorted(p for p in fl if p not in SELF)
    add(1, 'SHA256SUMS lists every file but itself and the check\'s output, sorted, once each',
        list(listed) == want and len(F['sums'].splitlines()) == len(want))
    bad = [p for p in want if listed.get(p) != sha(fl[p])]
    add(1, 'every file at its SHA-256 (%d files; %d differ)' % (len(want), len(bad)), not bad)
    add(1, '%s is left out' % LEFT_OUT, LEFT_OUT not in fl)
    jr = fl.get(C3 + '/jacobian/run.out', b'').decode()
    npz = re.findall(r'^sha256 ([0-9a-f]{64}) jacobian/before\.npz$', jr, re.M)
    add(1, 'its SHA-256 is logged in jacobian/run.out', len(npz) == 1)
    for root, gone in NOT_KEPT.items():
        logged = {}
        for log in (TW_LOGS if root in TW_ROOTS else OUTPUT_LOGS):
            for hx, q in re.findall(r'^sha256 ([0-9a-f]{64}) (\S+)$', fl.get(root + '/' + log, b'').decode(), re.M):
                logged[root + '/' + q] = hx
        absent = sorted(q for q in logged if q not in fl)
        wrong = [q for q in logged if q in fl and sha(fl[q]) != logged[q]]
        add(1, 'every output %s\'s logs name by SHA-256 and keep is at it (%d logged, %d kept, %d differ)'
            % (root, len(logged), len(logged) - len(absent), len(wrong)), logged and not wrong)
        add(1, 'the outputs %s\'s logs name and do not keep are exactly %s' % (root, ', '.join(gone) or 'none'), absent == sorted(gone))

    # 2. the logs
    for log, (mark, named) in LOGS.items():
        lines = fl.get(log, b'').decode().splitlines() or ['', '']
        first, second = lines[0], lines[1] if len(lines) > 1 else ''
        add(2, '%s opens with %s' % (log, ', '.join(named)), mark in first and all(sha(fl.get(n, b'')) in first for n in named))
        if log.startswith(TWDEV + '/failpath_') or log.startswith(MRDEV + '/failpath_'):
            pass
        elif log in TW_DONE + MR_DONE:
            add(2, '%s ends done' % log, re.fullmatch(r'end \S+Z: done', lines[-1]))
        elif '/job_' in log or '/console_' in log and 'assemble' not in log or log.endswith('jacobian/run.out'):
            add(2, '%s ends done' % log, lines[-1].endswith(': done') or any(x.startswith('end 20') for x in lines[-2:]))
        if any(log.startswith(r + '/') for r in MR_ROOTS) or log == MRDEV + '/dev.out':
            m = re.match(r"MIT checkout (887910e8[0-9a-f]{32}) \(pin (7a1ef221[0-9a-f]{32})\), clean True, trees the pin's (\{[^}]*\}), "
                         r"blobs (\{[^}]*\}), at pins (\{[^}]*\}), c3_read.py (\{[^}]*\}), twoway_read.py (\{[^}]*\}), numpy \S+$", second)
            try:
                flags = [ast.literal_eval(m.group(k)) for k in (3, 4, 5, 6, 7)] if m else []
            except (ValueError, SyntaxError):
                flags = []
            add(2, '%s: the checkout at 887910e8, clean, the pin\'s code folders, every file at its pin and blob, c3_read.py and '
                'twoway_read.py frozen and landed' % log, len(flags) == 5 and all(d and all(v is True for v in d.values()) for d in flags)
                and flags[3] == flags[4] == {'frozen': True, 'landed': True})
            continue
        if any(log.startswith(r + '/') for r in TW_ROOTS) or log == TWDEV + '/dev.out':
            m = re.match(r"MIT checkout (2eb8c823[0-9a-f]{32}) \(pin (7a1ef221[0-9a-f]{32})\), clean True, trees the pin's (\{[^}]*\}), "
                         r"blobs (\{[^}]*\}), at pins (\{[^}]*\}), c3_read.py (\{[^}]*\}), numpy \S+$", second)
            try:
                flags = [ast.literal_eval(m.group(k)) for k in (3, 4, 5, 6)] if m else []
            except (ValueError, SyntaxError):
                flags = []
            add(2, '%s: the checkout at 2eb8c823, clean, the pin\'s code folders, every file at its pin and blob, c3_read.py frozen and landed'
                % log, len(flags) == 4 and all(d and all(v is True for v in d.values()) for d in flags) and flags[3] == {'frozen': True, 'landed': True})
            continue
        m = re.match(r'MIT checkout (7a1ef221[0-9a-f]{32}) \(pin \1\), clean True, at pins (\{[^}]*\}), blobs (\{[^}]*\})', second)
        try:
            flags = [ast.literal_eval(m.group(2)), ast.literal_eval(m.group(3))] if m else []
        except (ValueError, SyntaxError):
            flags = []
        add(2, '%s: the checkout at its pin, clean, every file at its pin and blob' % log,
            len(flags) == 2 and all(d and all(v is True for v in d.values()) for d in flags))

    # 3. RECORD.md's quotes
    rec = fl.get('RECORD.md', b'').decode()
    for name, f in HASHED.items():
        add(3, 'RECORD.md names %s by its SHA-256' % name, ('`%s` `%s`' % (name, sha(fl.get(f, b''))[:8])) in rec)
    add(3, 'RECORD.md names before.npz by its logged SHA-256', npz and ('`%s`' % npz[0][:8]) in rec)
    full = re.search(r'commit/(7a1ef221[0-9a-f]{32})\)', rec)
    add(3, 'RECORD.md links the checkout\'s commit in full, as the logs name it',
        full and all(full.group(1) in fl.get(log, b'').decode() for log in LOGS))
    syn = fl.get(SYN + '/run.out', b'').decode()
    s0 = re.search(r'start (\S+)Z, run;', syn)
    s1 = re.search(r'end (\S+)Z$', syn.strip())
    add(3, 'the synthetic run\'s times, from its log', s0 and s1 and
        ('%s, %sZ to %sZ' % (s0.group(1)[:10], s0.group(1)[11:], s1.group(1)[11:])) in rec)
    starts = sorted(re.match(r'.*start (\S+Z);', fl.get(C3 + '/job_%s.out' % j, b' start xZ;').decode().split('\n')[0]).group(1)
                    for j in ('fwd', 'bwd', 'fwd8', 'bwd8'))
    a0 = re.match(r'.*start (\S+Z);', fl.get(C3 + '/assemble.out', b' start xZ;').decode().split('\n')[0]).group(1)
    add(3, 'the C3 read\'s times, from its logs', ('%s to %s' % (starts[0], a0)) in rec)
    t0 = re.match(r'.*start (\S+Z);', fl.get(TW + '/start.out', b' start xZ;').decode().split('\n')[0]).group(1)
    t1 = re.match(r'.*start (\S+Z);', fl.get(TW + '/assemble.out', b' start xZ;').decode().split('\n')[0]).group(1)
    add(3, 'the two-way read\'s times, from its logs', ('%s, %s to %s' % (t0[:10], t0[11:], t1[11:])) in rec)
    full2 = re.search(r'commit/(2eb8c823[0-9a-f]{32})\)', rec)
    add(3, 'RECORD.md links the two-way read\'s checkout in full, as its logs name it',
        full2 and all(full2.group(1) in fl.get(log, b'').decode() for log in LOGS if '2eb8c823' in fl.get(log, b'').decode()[:2000])
        and all(full2.group(1) in fl.get(TW + '/' + f, b'').decode() for f in TW_LOGS))
    m0 = re.match(r'.*start (\S+Z);', fl.get(MR + '/start.out', b' start xZ;').decode().split('\n')[0]).group(1)
    m1 = re.match(r'.*start (\S+Z);', fl.get(MR + '/assemble.out', b' start xZ;').decode().split('\n')[0]).group(1)
    add(3, 'the mirror read\'s times, from its logs', ('%s, %s to %s' % (m0[:10], m0[11:], m1[11:])) in rec)
    full3 = re.search(r'commit/(887910e8[0-9a-f]{32})\)', rec)
    add(3, 'RECORD.md links the mirror read\'s checkout in full, as its logs name it',
        full3 and all(full3.group(1) in fl.get(log, b'').decode() for log in LOGS if any(log.startswith(r + '/') for r in MR_ROOTS)))
    for out, _ in RERUNS:
        tail = fl.get(out, b'').decode().strip().split('\n')[-1]
        m = re.search(r'(\d+) checks(?: in (\d+) items)?[,:]', tail) or re.search(r'(\d+)(?:/| of )(\d+) (?:arms )?red', tail)
        quoted = (('%s checks' % m.group(1)) if 'checks' in tail else ('%s of %s arms red' % (m.group(1), m.group(2)))) if m else None
        add(3, 'RECORD.md quotes %s\'s tally as logged (%s)' % (out, quoted), quoted and quoted in rec and
            ('ALL PASS' in tail or 'red' in tail))
    for said, note, src in QUOTES:
        txt = fl.get(note, b'').decode()
        add(3, 'RECORD.md: "%s", as %s has it' % (said[:60], note), said in rec and all(x in txt for x in src))
    add(3, 'RECORD.md names the rehearsal\'s outputs not kept', NOT_KEPT_SAID in rec)
    for path, cited, lines in CODE_LINES:
        body = fl.get(path, b'').decode().split('\n')
        add(3, 'RECORD.md cites %s at %s, and the lines hold what it says' % (path, cited),
            ('[`%s`](%s), %s' % (path, path, cited)) in rec
            and all(len(body) >= n and body[n - 1].strip() == s for n, s in lines))

    # 4. reruns
    pins = set(json.loads(fl.get('sources/pins.json', b'{}') or b'{}')) - {'mit_commit', 'method_note_from'}
    for out, cmd in RERUNS:
        got, logged = F['reruns'].get(out, b''), fl.get(out, b'')
        c = ' '.join(cmd)
        add(4, '%s exits 0' % c, F['rc'].get(out) == 0)
        if out not in SUPERSET:
            add(4, '%s rerun equals %s byte for byte' % (c, out), got == logged)
            continue
        rx = SUPERSET[out]
        g, l = got.decode().splitlines() or [''], logged.decode().splitlines() or ['']
        add(4, '%s rerun: every line but the sources\' as %s logs them, in order' % (c, out),
            [x for x in g[:-1] if not rx.match(x)] == [x for x in l[:-1] if not rx.match(x)])
        gsrc, lsrc = Counter(x for x in g[:-1] if rx.match(x)), Counter(x for x in l[:-1] if rx.match(x))
        lnamed = {rx.match(x).group(1) for x in lsrc}
        extra = gsrc - lsrc
        enamed = {rx.match(x).group(1) for x in extra}
        add(4, '%s rerun: every source line logged, once each, all pinned' % c,
            not (lsrc - gsrc) and all(n == 1 for n in gsrc.values()) and lnamed <= pins)
        add(4, '%s rerun: the %d lines more name exactly the pinned sources the log does not, and the record says %d more'
            % (c, sum(extra.values()), len(enamed)),
            enamed == pins - lnamed and sum(extra.values()) == len(enamed) and ('%d more' % len(enamed)) in rec)
        add(4, '%s rerun: both footers count their own lines, ALL PASS' % c,
            g[-1] == '--- %d checks, 0 failed; ALL PASS' % (len(g) - 1) and l[-1] == '--- %d checks, 0 failed; ALL PASS' % (len(l) - 1))
    for tool, note in REWRITES:
        rc, body = F['rewrite'].get(note, (1, b''))
        add(4, '%s rewrites %s byte for byte' % (tool.split('/')[-1], note), rc == 0 and body == fl.get(note))

    # 5. links
    for t in re.findall(r'\]\(([^)#\s]+)(?:#[^)]*)?\)', rec):
        if re.match(r'[a-z]+:', t):
            continue
        p = os.path.normpath(os.path.join(F['folder'], t))
        inside = not t.startswith('../')
        add(5, 'RECORD.md link %s resolves%s' % (t, '' if inside else ' (outside the folder)'),
            (t in fl or any(k.startswith(t.rstrip('/') + '/') for k in fl)) if inside else os.path.exists(p))

    # 6. prose
    add(6, 'RECORD.md has no em or en dash', '—' not in rec and '–' not in rec)
    add(6, 'RECORD.md is one line per paragraph', not re.search(r'[^\n|]\n[a-z]', rec))
    return rows


def report(rows):
    lines = ['%s  item %d: %s' % ('ok  ' if ok else 'BAD ', i, n) for i, n, ok in rows]
    bad = [r for r in rows if not r[2]]
    items = len({i for i, _, _ in rows})
    lines.append('%d checks in %d items: %s' % (len(rows), items, 'ALL PASS' if not bad else '%d BAD' % len(bad)))
    return '\n'.join(lines), bad


def rerun_lines(F, out, fn):
    G = copy.deepcopy(F)
    lines = G['reruns'][out].decode().split('\n')
    G['reruns'][out] = '\n'.join(fn(lines)).encode()
    return G


def swap_first_two(lines):
    i = [k for k, x in enumerate(lines) if x.startswith('PASS  3')][:2]
    lines[i[0]], lines[i[1]] = lines[i[1]], lines[i[0]]
    return lines


def resummed(G, path):
    G['sums'] = '\n'.join(('%s  %s' % (sha(G['files'][path]), path)) if l.endswith('  ' + path) else l
                          for l in G['sums'].split('\n'))
    return G


def flip(F, path, old, new):
    G = copy.deepcopy(F)
    b = G['files'][path]
    assert old.encode() in b, (path, old)
    G['files'][path] = b.replace(old.encode(), new.encode(), 1)
    return G


CODE_LINES = [  # (file, how RECORD.md cites its lines, (line, its text) the citation rests on)
    ('r4_halves.py', 'line 162', [(162, 'dirs = {sd: t2.System.directions(sysm, 3, np.random.default_rng(key + [sd])) for sd in seeds}')]),
    ('sources/test_read.py', 'lines 150 to 169', [(150, 'def directions(self, k, rng):'),
                                                 (158, 'a = self.Qt @ rng.normal(size=self.Qt.shape[1])'), (169, 'return out')]),
    ('sources/tier1.py', 'lines 219, 227 and 231', [(219, "sq, sp = coords(('ell', 'rea'), slow_only=True)"),
                                                   (227, 'self.Vt = self.S[:, np.concatenate([sq, sp])]'),
                                                   (231, 'self.Qt = np.linalg.qr(self.Vt)[0]')]),
]


ARMS = [
    (1, 'a byte of a carried file', lambda F: flip(F, 'c3_read.py', 'import', 'imporT')),
    (1, 'before.npz put back', lambda F: {**F, 'files': {**F['files'], LEFT_OUT: b'x'}}),
    (2, 'a log names another design', lambda F: flip(F, C3 + '/job_bwd8.out', 'design 3ef9', 'design 3ef8')),
    (3, 'a figure in RECORD.md', lambda F: flip(F, 'RECORD.md', '1/132', '1/123')),
    (3, 'a tally in RECORD.md', lambda F: flip(F, 'RECORD.md', '97 checks', '96 checks')),
    (4, 'a logged output', lambda F: flip(F, 'tools/check_c3_v3_arms.out', 'arms red', 'arms  red')),
    (4, 'a line of the superset log', lambda F: flip(F, 'check_design_v4.out', 'PASS  3', 'PASS 3')),
    (4, 'RESULT_c3.md edited', lambda F: flip(F, 'RESULT_c3.md', 'falls', 'fall')),
    (5, 'a broken link', lambda F: flip(F, 'RECORD.md', '](RESULT.md)', '](RESULTS.md)')),
    (6, 'a dash', lambda F: flip(F, 'RECORD.md', 'outside M8', 'outside M8 —')),
    (4, 'the superset rerun\'s footer at 999 checks', lambda F: rerun_lines(F, 'check_design_v4.out', lambda L: [
        re.sub(r'^--- \d+ checks', '--- 999 checks', x) for x in L])),
    (4, 'the superset rerun reordered', lambda F: rerun_lines(F, 'check_design_v4.out', swap_first_two)),
    (4, 'a rerun exits 1', lambda F: {**F, 'rc': {**F['rc'], 'tools/check_result.out': 1}}),
    (2, 'a logged pin flag False', lambda F: flip(F, C3 + '/job_fwd.out', "'member.py': True", "'member.py': False")),
    (1, 'a rehearsal output edited, SHA256SUMS made to agree', lambda F: resummed(
        flip(F, REH + '/reading.json', '{', '{ '), REH + '/reading.json')),
    (1, 'a two-way output edited, SHA256SUMS made to agree', lambda F: resummed(
        flip(F, TW + '/r1.json', '{', '{ '), TW + '/r1.json')),
    (2, 'a two-way log names another design', lambda F: flip(F, TW + '/job_3.out', 'design 1d8e', 'design 1d8f')),
    (2, 'a two-way log with c3_read.py not landed', lambda F: flip(F, TWDEV + '/failpath_gate/job_2.out', "'landed': True", "'landed': False")),
    (3, 'a two-way figure in RECORD.md', lambda F: flip(F, 'RECORD.md', 'sets 3 and 7', 'sets 3 and 6')),
    (4, 'RESULT_twoway.md edited', lambda F: flip(F, 'RESULT_twoway.md', 'The two-way read stops', 'The two-way read stop')),
    (1, 'a mirror output edited, SHA256SUMS made to agree', lambda F: resummed(
        flip(F, MR + '/reading.json', '{', '{ '), MR + '/reading.json')),
    (2, 'a mirror log names another design', lambda F: flip(F, MR + '/job_2.out', 'design 9e04', 'design 9e05')),
    (2, 'a mirror log with twoway_read.py not landed', lambda F: flip(
        F, MRDEV + '/failpath_incomplete/job_4.out', "twoway_read.py {'frozen': True, 'landed': True}",
        "twoway_read.py {'frozen': True, 'landed': False}")),
    (3, 'a mirror figure in RECORD.md', lambda F: flip(F, 'RECORD.md', 'sets 0, 1, 2, 4, 5 and 6', 'sets 0, 1, 2, 4, 5 and 7')),
    (4, 'RESULT_mirror.md edited', lambda F: flip(F, 'RESULT_mirror.md', 'The mirror read holds', 'The mirror read hold')),
    (3, 'an excitation figure in RECORD.md', lambda F: flip(F, 'RECORD.md', '2.7 × 10⁻⁵ to 1.9', '2.7 × 10⁻⁴ to 1.9')),
    (3, 'a cited code line moved in RECORD.md', lambda F: flip(F, 'RECORD.md', 'lines 219, 227 and 231', 'lines 219, 228 and 231')),
    (3, 'a cited code line changed in its file', lambda F: flip(F, 'sources/tier1.py', 'self.Vt = self.S[:, np.concatenate([sq, sp])]',
                                                               'self.Vt = self.S[:, np.concatenate([sp, sq])]')),
]


def main(argv):
    F = gather(os.path.abspath(argv[1]))
    if '--arms' in argv:
        lines, red = [], 0
        for item, name, f in ARMS:
            G = f(F)
            bad = sorted({i for i, _, ok in checks(G) if not ok})
            hit = item in bad
            red += hit
            lines.append('%s  arm item %d: %s -> red items %s' % ('RED ' if hit else 'MISS', item, name, bad))
        lines.append('arms: %d of %d red' % (red, len(ARMS)))
        print('\n'.join(lines))
        return 0 if red == len(ARMS) else 1
    text, bad = report(checks(F))
    print(text)
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
