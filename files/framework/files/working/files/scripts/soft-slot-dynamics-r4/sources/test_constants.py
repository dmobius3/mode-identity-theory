#!/usr/bin/env python3
"""Every constant (M8.20's terms, THE TESTS BEFORE THE FREEZE, test 5, as M8.20.1's terms change it; DRIVER_PLAN.md, The
tests, 5), as M8.16.1's test 2.

Usage: python3 -I -B test_constants.py [M8_20_1_TERMS M8_20_TERMS]

It reads the two governing texts, by default their filed copies terms/m8_20_1_task_details.md and
terms/m8_20_task_details.md, and prints each one's SHA-256 beside the one terms/SHA256SUMS gives. It runs on a test
FROZEN.json that write_guard.py writes on a temporary tree in the repository's layout, as test_guard.py builds one: this
folder, both texts beside the driver, the arm in M8.20's folder, M8.16.1's run/seeds.py, run/FROZEN.json and the seven
members' stored records, a development seed of its own, the go 'test', and the dry run's floors at the registered
sizes, guard.REVIEWED_FLOORS. No member is continued or evolved, and no instrument call is made.

Claims, derived before the run:
  1. Forward. Every item of the governing texts' FROZEN VALUES, M8.20's section and M8.20.1's FROZEN VALUES: WHAT IS
     NEW, is one of four kinds:
     (a) a literal the code reads, located by name or by its occurrences on an anchored line of a named function, equal
         to the value the text states, and held, equal, in FROZEN.json; or, for the registered seed, the freeze's own
         draw and its refusal of M8.20's;
     (b) a value its calculation reproduces: k at each read from the stored groups, each read's duration from its stored
         record by step 7's rule computed here, apart from the loader and write_guard.py, and the floors' ceilings;
     (c) an unscored report, excluded with its reason. Neither section holds one;
     (d) a value a registered test holds, its file in the manifest: test 2's checks of the class line, test_read.LINE_IN
         and LINE_OUT, and their arm at a tenth of b_g, whose expected red cases, the LINE_IN ones, are each green
         unmutated.
     Test 5 holds the class line's factor apart from the floor's tenth, each against the check that applies it: the
     class line, readcore.CLASS_LINE, in readcore.pairs, which reads no score.FLOOR_TENTH; the tenth, score.FLOOR_TENTH,
     on step 8's Resolved line, in a module that reads no class line. FROZEN.json holds nothing else but each read's
     member, case, slot, points and record, checked against M8.16.1's frozen cases and the terms' 41 reads in order; and
     the freeze's own record, its governing texts' and manifest's SHA-256, the go, the environment and the time, which
     guard.frozen checks (test_guard.py).
  2. Coverage. Every number in each section is claimed by exactly one of its items, or is a reference or a name, which
     is not a value: a section number after a section sign, the 256 of SHA-256, or a whole number naming a pull request
     after '#', a DEVLOG entry, a check, a control, a step or a test. Every item's anchor occurs once in its section.
  3. Reverse. Every numeric literal of score.py, qcontrols.py, dry.py, driver.py, member.py, readcore.py and loader.py,
     and of guard.py, write_guard.py, pin_manifest.py and freeze_block.py, which hold the seeds' scheme and the freeze,
     found by a scan of the code itself, outside the structural contexts M8.16.1's scan sets apart (subscripts and slice
     bounds, the exponents of squares and square roots, the numbers 0 and +-1, range bounds), is on exactly one of the
     lists, each entry with its function, its line's anchor and its reason, and no entry is stale. The class line's
     factor, 1.0, is one of those numbers, which claim 1 holds by name. The lists: FROZEN VALUES; registered elsewhere
     in the terms, the section named; held from M8.16.1, each equal to its FROZEN.json; QREG's, on claim 4's table; the
     seeds' scheme; a formula's own constant; a lookup or float guard; a record's shape or the command line; the dry
     run's step bound; an unscored report; the driver's job layout. No seed is a code literal. Where M8.20's terms
     tabulate an entry's values, the members' amplitudes and cutoffs, they are checked against the text.
  4. The registered parameters. Every key of qcontrols.QREG, the prototype's REG with the terms' changes, is on its
     table with its value and its kind: a FROZEN VALUES item; registered elsewhere in the terms; the prototype's schedule,
     which its controls hold; replaced, where the prototype's controls read it and qcontrols sets the row's verdict on
     its ceiling; given per context or by the caller; or read by no code the qualification runs, which a scan of its
     modules and of the prototype's functions they reach confirms. A key the table names is read, unless it is unused.
  5. The drift's lines. FROZEN VALUES' "twice the dry run's floor" is QREG['drift_allowance'], 2.0, beside the drift
     line's 10⁻² and ten floors, the prototype's REG 'drift' and 'floor'; qcontrols.drift_step reads exactly those three,
     on its two anchored lines; and FROZEN.json holds the three.
Arms, each of which must turn its claim red:
  A1. a registered literal changed, score.WINDOW to 0.5 in a copy of score.py: claim 1, by equality.
  A2. a new tolerance put into a copy of score.py, 1.07 on the Resolved line: claim 3 names it.
  A3. a number put into a copy of M8.20's FROZEN VALUES, right after a control's reference, claimed by no item:
      claim 2 names it, since a reference must not swallow a value.
  A4. a key added to a copy of QREG: claim 4 names it.
  A5. QREG's drift allowance changed to 3.0 in a copy of qcontrols.py: claim 5, and claim 1 by equality.
  A6. a value no item claims, values.extra, added to a copy of FROZEN.json: claim 1 names it.
  A7. the class line read from step 8's tenth in a copy of readcore.pairs, M8.20's two lines in place of the line, score
      imported and score.FLOOR_TENTH times b_g: claim 1, the class line's item.
  A8. test 2's admitted case at 0.4 b_g in a copy of test_read.py: claim 1, by equality, test 2's checks' item.
A1 and A2 are DRIVER_PLAN.md's; A3 to A6 give each other claim, and claim 1's last part, an arm; A7 and A8 give
M8.20.1's class line and test 2's checks theirs.

driver.py is the driver's piece (DRIVER_PLAN.md item 10). Until it is built, the scan names it absent, and the test
exits 2 with no failure, not 0, since it is incomplete.
"""
import ast
import hashlib
import importlib.util
import inspect
import json
import math
import os
import re
import shutil
import sys
import tempfile
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402  (puts the prototype on the path)
import loader as ld  # noqa: E402
import readcore as rc  # noqa: E402
import score  # noqa: E402
import member as mb  # noqa: E402  (puts M8.16.1's instrument on the path, through the arm's pin)
import qcontrols as qc  # noqa: E402
import controls as ct  # noqa: E402  (the prototype's, read only)
import dry  # noqa: E402
import pin_manifest as pm  # noqa: E402
import write_guard as wg  # noqa: E402
from instrument import devtools  # noqa: E402  (M8.16.1's)
import test_read  # noqa: E402  (test 2, whose file holds its checks of the class line)

TEXTS = [os.path.join(HERE, 'terms', n) for n in guard.TERMS]      # the governing texts' filed copies
SUMS = os.path.join(HERE, 'terms', 'SHA256SUMS')
FLOORS = os.path.join(HERE, *guard.REVIEWED_FLOORS[0].split('/'))   # the reviewed dry run's floors
SEED = 7301414                  # a development seed, used by no other run
TR = {'mod': test_read}         # test 2's module, which arm A8 replaces by a copy
QREL = 'files/tools/files/openwave/files/m8-20-1/run'
MREL = 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1'
TOKEN = re.compile(r'(?<![A-Za-z0-9_.])(\d+(?:\.\d+)?×10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+|10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+|\d+(?:\.\d+)?(?:/\d+)?%?)'
                   r'(?![A-Za-z0-9_])')
SCAN = ('score', 'qcontrols', 'dry', 'driver', 'member', 'readcore', 'loader', 'guard', 'write_guard', 'pin_manifest',
        'freeze_block')
out = []


def say(s=''):
    print(s, flush=True)
    out.append(s)


def get(F, *ks):
    for k in ks:
        F = F[k]
    return F


def on_line(path, func, anchor, value):
    """How many times the numeric literal value occurs on the lines of func, in the module at path, that hold anchor."""
    src = open(path, encoding='utf-8').read()
    lines = src.splitlines()
    fn = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == func)
    return sum(1 for n in ast.walk(fn) if isinstance(n, ast.Constant) and type(n.value) in (int, float)
               and n.value == value and anchor in lines[n.lineno - 1])


def read_names(obj):
    """Every name and attribute the source of obj reads, a module or a function."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(obj)))
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}


def section(text, head):
    i = text.index(head)
    return text[i:text.index('\n## ', i + 1)]


def reference(s, i):
    """Whether the number at s[i] is a reference or part of a name, not a value: a section number after a section sign;
    the 256 of SHA-256; or a whole number naming a pull request after '#', a DEVLOG entry, a check, a control, a step or
    a test, as in 'control 1's snapshots' or "test 2's checks". A decimal, a fraction or a power of ten after 'control'
    stays a value."""
    if s[max(0, i - 2):i] == '§ ' or s[max(0, i - 4):i] == 'SHA-':
        return True
    m = TOKEN.match(s, i)
    if not (m and re.fullmatch(r'\d+', m.group(1))):
        return False
    return (s[max(0, i - 1):i] == '#' or s[max(0, i - 6):i] == 'check ' or s[max(0, i - 8):i] == 'control '
            or s[max(0, i - 5):i] in ('step ', 'test ')
            or bool(re.search(r'entr(?:y|ies) (?:\d+(?:, | to | and ))*$', s[max(0, i - 60):i])))


# ------------------------------------------------------------------------------------------------- the test FROZEN.json
def frozen_json(tmp, tpaths):
    """FROZEN.json as write_guard.py writes it, on a temporary tree in the repository's layout: the governing texts at
    tpaths beside the driver, in guard.TERMS' order, and the arm in M8.20's folder."""
    q, m = os.path.join(tmp, QREL), os.path.join(tmp, MREL)
    skip = lambda d, names: [n for n in names if n in ('__pycache__', '.DS_Store')  # noqa: E731
                             or os.path.relpath(os.path.join(d, n), HERE).replace(os.sep, '/') in guard.ASIDE_DIRS + guard.ASIDE_FILES]
    shutil.copytree(HERE, q, ignore=skip)
    shutil.copytree(guard.arm(HERE), guard.arm(q), ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
    os.makedirs(os.path.join(m, 'run', 'out'))
    for rel in ['run/seeds.py', 'run/FROZEN.json'] + [f'run/out/{s}.json' for s in ld.MEMBERS]:
        shutil.copy2(os.path.join(ld.M8161, rel), os.path.join(m, rel))
    for name, path in zip(guard.TERMS, tpaths):
        shutil.copy2(path, os.path.join(q, name))
    pm.pin(q, git=False)
    wg.write(q, FLOORS, 'test', seed=SEED)
    with open(os.path.join(q, 'FROZEN.json'), encoding='utf-8') as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------------------------ claim 1
def durations(F):
    """Step 7's rule at each read, from the stored record's JSON, apart from the loader and write_guard.py: the larger of
    one period of the slowest imaginary slow group and three e-foldings of the smallest positive real part, each where it
    applies, the slow groups those inside the circle of modulus 1."""
    raw, bad = {}, []
    for r in F['members']:
        if r['member'] not in raw:
            with open(os.path.join(ld.M8161, 'run', 'out', f"{r['member']}.json"), encoding='utf-8') as f:
                raw[r['member']] = json.load(f)
        pts = raw[r['member']]['cutoffs'][str(r['N'])]['points']
        key = [k for k in pts if abs(float(k) - r['eps']) < 1e-9]
        slow = [(complex(*g['c']), g['cls']) for g in pts[key[0]]['groups'] if abs(complex(*g['c'])) < 1]
        im = [abs(z.imag) for z, cls in slow if cls == 'imag']
        re_ = [abs(z.real) for z, cls in slow if cls in ('real', 'complex')]
        T = max(([2 * math.pi / min(im)] if im else []) + ([3 / min(re_)] if re_ else []))
        if T != r['duration']:
            bad.append(f"{r['member']} N = {r['N']} eps = {r['eps']}: {r['duration']!r} against {T!r}")
    return (len(F['members']) == 41 and not bad,
            bad[:3] or f"41 reads, each equal to the rule computed here, {min(r['duration'] for r in F['members']):.4g} to "
                       f"{max(r['duration'] for r in F['members']):.4g}")


def items(F, text):
    """The forward items: (anchor, tokens, kind, check), check() -> (ok, detail)."""
    Q = qc.QREG
    prefix = re.search(r'refusing a file whose SHA-256 is not `([0-9a-f]+)…`', text).group(1)
    floors = json.load(open(FLOORS, encoding='utf-8'))
    ladder = all(score.has_ladder(dict(N=N, member=s, eps=e)) == (N == 16 or (N == 24 and s in ('C2b', 'C3') and e == 2))
                 for s, N, e in ld.reads())
    want_k = {'C3': 3, 'T3_R4': 2}
    m8_lines = dict(line.split('  ', 1)[::-1] for line in devtools.manifest(ld.M8161)[0].strip().split('\n'))
    q_lines = dict(line.split('  ', 1)[::-1] for line in guard.manifest()[0].strip().split('\n'))
    A, B = 'a', 'b'
    return [
        ('the tolerance, `b_g = 10⁻³ |L_g|`', ['10⁻³'], A,
         lambda: (rc.tolerance(1.0) == 1e-3 and on_line(rc.__file__, 'tolerance', 'return 1e-3 * abs(lead)', 1e-3) == 1
                  and get(F, 'values', 'tolerance', 'b_g') == 1e-3, 'readcore.tolerance; FROZEN.json values.tolerance.b_g')),
        ("and the floor's tenth of it;", [], A,
         lambda: (score.FLOOR_TENTH == 0.1 == get(F, 'values', 'tolerance', 'floor_tenth')
                  and inspect.getsource(score).count('resolved=F <= FLOOR_TENTH * B') == 1 and 'CLASS_LINE' not in read_names(score),
                  "score.FLOOR_TENTH, on step 8's Resolved line, in a module that reads no class line")),
        ('the ladder, `h₀`, `h₀/8`, `h₀/16` and `h₀/32`, where (R1) places it;', ['8', '16', '32'], A,
         lambda: (tuple(score.LADDER) == (1, 8, 16, 32) and get(F, 'values', 'ladder') == [1, 8, 16, 32] and ladder,
                  'score.LADDER; score.has_ladder at the 41 reads: N = 16, and N = 24 for C2b and C3 at eps = 2')),
        ('the window, 0.25;', ['0.25'], A,
         lambda: (score.WINDOW == 0.25 == get(F, 'values', 'window') == Q['hw_read'], "score.WINDOW, QREG['hw_read']")),
        ("the ratios' interval, [3.5, 4.5], of successive differences on the reads;", ['3.5', '4.5'], A,
         lambda: (tuple(score.RATIO) == (3.5, 4.5) == tuple(Q['ratio']) and get(F, 'values', 'ratio') == [3.5, 4.5],
                  "score.RATIO, QREG['ratio']")),
        ('and ten floors;', [], A,
         lambda: (score.TEN_FLOORS == 10 == get(F, 'values', 'ten_floors') == Q['floor'], "score.TEN_FLOORS, QREG['floor']")),
        ('the factor 2 of reads without a ladder;', ['2'], A,
         lambda: (score.NO_LADDER_FACTOR == 2 == get(F, 'values', 'no_ladder_factor'), 'score.NO_LADDER_FACTOR')),
        ('the perturbation, `δ = 10⁻⁵`, drawn as two parts of equal norm,', ['10⁻⁵'], A,
         lambda: (mb.DELTA == 1e-5 == get(F, 'values', 'perturbation', 'delta'), 'member.DELTA')),
        ('and its directions, `k` = 3, 2 or 1;', ['3', '2', '1'], B,
         lambda: (all(r['k'] == want_k.get(r['member'], 1) for r in F['members']) and len(F['members']) == 41
                  and get(F, 'values', 'perturbation', 'k') == [1, 2, 3],
                  "the stored groups' largest multiplicity at all 41 reads: 3 at C3, 2 at the hexagon, 1 elsewhere")),
        ('the slow circle, of modulus 1;', ['1'], A,
         lambda: (rc.SLOW_RADIUS == 1 == ld.SLOW_RADIUS == get(F, 'values', 'read', 'slow_circle'),
                  'readcore.SLOW_RADIUS, loader.SLOW_RADIUS')),
        ("the fit's cutoff, 10⁻⁸ of the largest singular value;", ['10⁻⁸'], A,
         lambda: (rc.RANK_REL == 1e-8 == Q['rank6'] == get(F, 'values', 'read', 'rank_cutoff'),
                  "readcore.RANK_REL, QREG['rank6'] for control 6")),
        ('the mode fraction, 10⁻³;', ['10⁻³'], A,
         lambda: (rc.MODE_FRACTION == 1e-3 == get(F, 'values', 'read', 'mode_fraction'), 'readcore.MODE_FRACTION')),
        ("and the floor's nine tenths;", [], A,
         lambda: (rc.FLOOR_SHARE == 0.9 == get(F, 'values', 'read', 'floor_share')
                  and on_line(qc.__file__, 'perturbed_read', "('nine_tenths', max(3, int(0.9 *", 0.9) == 1,
                  "readcore.FLOOR_SHARE; control 6's floor, qcontrols.perturbed_read")),
        ("the duration's rule: the larger of one slowest period and three e-foldings;", [], B, lambda: durations(F)),
        ('the FFT and energy-gradient tolerance, 10⁻¹¹,', ['10⁻¹¹'], A,
         lambda: (Q['cubic_tol'] == 1e-11 == get(F, 'values', 'fft_tolerance'), "QREG['cubic_tol'], controls 1 and 2")),
        ("and the ceilings' base, 10⁻¹⁰, with ten floors;", ['10⁻¹⁰'], A,
         lambda: (qc.CEILING_BASE == 1e-10 and qc.CEILING_FLOORS == 10
                  and get(F, 'values', 'ceilings') == dict(base=1e-10, floors=10), 'qcontrols.CEILING_BASE, CEILING_FLOORS')),
        ("the drift, within the larger of 10⁻² of the largest oscillation and twice the dry run's floor;", ['10⁻²'], A,
         lambda: (Q['drift'] == 1e-2 and Q['drift_allowance'] == 2 and get(F, 'values', 'drift', 'oscillation') == 1e-2
                  and get(F, 'values', 'drift', 'allowance') == 2, "QREG['drift'] and QREG['drift_allowance'] (claim 5)")),
        ("control 1's snapshots, the first, middle and last observations of every run;", [], A,
         lambda: (on_line(mb.__file__, 'pair_runs', 'for i in sorted({0, n // 2, n - 1})', 2) == 1
                  and get(F, 'values', 'control1_snapshots') == ['first', 'middle', 'last'],
                  'member.pair_runs: observations 0, n // 2 and n - 1')),
        ("the stored record's agreement, 10⁻¹⁰;", ['10⁻¹⁰'], A,
         lambda: (mb.HOLD_REL == 1e-10 == get(F, 'values', 'agreement'), 'member.HOLD_REL')),
        ('the rigid point, `‖φ‖² = 1`, at `N = 16` and 24, within `10⁻³` relative;', ['1', '16', '24', '10⁻³'], A,
         lambda: (qc.RIGID_POINT == 1 == Q['kappa'] and tuple(qc.RIGID_CUTOFFS) == (16, 24) == tuple(Q['rigid_N'])
                  and qc.CONTROL6_REL == 1e-3 and get(F, 'values', 'rigid', 'point') == 1
                  and get(F, 'values', 'rigid', 'cutoffs') == [16, 24] and get(F, 'values', 'rigid', 'relative') == 1e-3,
                  "qcontrols.RIGID_POINT, RIGID_CUTOFFS, CONTROL6_REL; QREG['kappa'] and QREG['rigid_N']")),
        ('and the development points, `‖φ‖²` = 0.5 and 2, which are never registered.', ['0.5', '2'], A,
         lambda: (tuple(qc.DEV_POINTS) == (0.5, 2) and qc.RIGID_POINT not in qc.DEV_POINTS
                  and get(F, 'values', 'rigid', 'development') == [0.5, 2], 'qcontrols.DEV_POINTS')),
        ('the floors and ceilings, from the dry run;', [], B,
         lambda: (get(F, 'floors') == floors and get(F, 'ceilings') == json.loads(json.dumps(dry.ceilings(floors)))
                  and get(F, 'floors_sha256') == guard.sha256(FLOORS),
                  f"the dry run's floors, {os.path.relpath(FLOORS, HERE)}, and dry.ceilings of them")),
        ("every point's duration, from the stored records;", [], B, lambda: durations(F)),
        ('every seed.', [], A,
         lambda: (type(get(F, 'seed')) is int and F['seed'] >= 0
                  and get(F, 'identifiers') == json.loads(json.dumps(guard.identifiers())),
                  'one nonnegative integer, and the identifiers table, guard.identifiers')),
        ("its `run/FROZEN.json`, for the members' cases, frozen spectra, `Q(u)`, `s` and `λ₀`;", [], A,
         lambda: (get(F, 'm8161', 'frozen_sha256') == ld.PINS['run/FROZEN.json'] and F['m8161']['frozen_sha256'].startswith(prefix)
                  and guard.sha256(os.path.join(ld.M8161, 'run', 'FROZEN.json')) == F['m8161']['frozen_sha256'],
                  f"loader.PINS, beginning {prefix} as § THEOREM 4.2'S VALUES gives it")),
        ("its stored records, for the members' points;", [], A,
         lambda: (get(F, 'records') == {f'run/out/{s}.json': ld.PINS[f'run/out/{s}.json'] for s in ld.MEMBERS}
                  and all(guard.sha256(os.path.join(ld.M8161, rel)) == h for rel, h in F['records'].items()),
                  "the seven records, each its pin in M8.16.1's RECORD.md")),
        ('and its `run/seeds.py`, for their seeds.', [], A,
         lambda: (get(F, 'm8161', 'seeds_sha256') == m8_lines['run/seeds.py'] == q_lines[guard.SEEDS[0]],
                  f"M8.16.1's manifest line, and this folder's, {guard.SEEDS[0]}")),
    ]


def test2_line():
    """Test 2's checks of the class line, as test_read.py holds them, kind (d): LINE_IN and LINE_OUT, and the arm that
    moves the line to a tenth of b_g, M8.20's, whose expected red cases, the LINE_IN ones, are each green unmutated."""
    tr = TR['mod']
    arm = [a for a in tr.PART_ARMS if a[1] is rc and a[2] == "    line = CLASS_LINE * g['b']\n"]
    green = {name for name, ok, _ in tr.pairs_cases(rc) if ok}
    ok = (tr.LINE_IN == 0.5 and tr.LINE_OUT == 2.0 and len(arm) == 1 and arm[0][3] == "    line = 0.1 * g['b']\n"
          and len(arm[0][5]) == 3 and arm[0][5] <= green)
    return ok, (f"test_read.LINE_IN {tr.LINE_IN!r} and LINE_OUT {tr.LINE_OUT!r}; its arm at a tenth of b_g, red on "
                f"{len(arm[0][5]) if arm else 0} cases, each green unmutated")


def new_items(F):
    """The forward items of M8.20.1's FROZEN VALUES: WHAT IS NEW: (anchor, tokens, kind, check), check() -> (ok,
    detail)."""
    A, D = 'a', 'd'
    pairs = lambda: textwrap.dedent(inspect.getsource(rc.pairs))  # noqa: E731
    write = lambda: inspect.getsource(wg.write)  # noqa: E731
    return [
        ("**the class line,** its factor 1 multiplying `b_g`, independent of step 8's unchanged factor of a tenth;", ['1'], A,
         lambda: (type(rc.CLASS_LINE) is float and rc.CLASS_LINE == 1 == get(F, 'values', 'admission', 'class_line')
                  and pairs().count("line = CLASS_LINE * g['b']") == 1 and not read_names(rc.pairs) & {'FLOOR_TENTH', 'score'},
                  'readcore.CLASS_LINE, which readcore.pairs applies and which reads no score.FLOOR_TENTH')),
        ("and **the mirror,** within `b_g`, as #767's second reading drew it;", [], A,
         lambda: (get(F, 'values', 'admission', 'mirror') == 1.0 and pairs().count("return mirror(lams, re, g['b'])") == 2
                  and inspect.getsource(rc.mirror).count('if best > b:') == 1,
                  'readcore.mirror, called by readcore.pairs with b_g unscaled at a real group and a quartet')),
        ("**test 2's checks of the line,** at 0.5 and 2 `b_g`, and their arm at a tenth of `b_g`;", ['0.5', '2'], D,
         test2_line),
        ("**the registered seed,** this task's own, fixed at the freeze, neither M8.20's nor a development seed,", [], A,
         lambda: (write().count('development, drawn = development_seeds(root), seed is None') == 1
                  and write().count('seed = secrets.randbits(63) if seed is None else seed') == 1
                  and write().count('if seed == m820_seed():') == 1 and write().count('if drawn and seed in development:') == 1
                  and type(get(F, 'seed')) is int and F['seed'] != wg.m820_seed() and SEED in wg.development_seeds(HERE),
                  "write_guard.write: a fresh 63-bit draw at the freeze, M8.20's registered seed refused by value, a drawn "
                  "seed refused where development_seeds.json, which the manifest holds, lists it; this test's own, given, "
                  "listed")),
    ]


VALUES_KEYS = dict(tolerance={'b_g', 'floor_tenth'}, ladder=None, window=None, ratio=None, ten_floors=None,
                   no_ladder_factor=None, perturbation={'delta', 'k'},
                   read={'slow_circle', 'rank_cutoff', 'mode_fraction', 'floor_share'}, fft_tolerance=None,
                   ceilings={'base', 'floors'}, drift={'oscillation', 'allowance', 'floors'}, control1_snapshots=None,
                   agreement=None, rigid={'point', 'cutoffs', 'relative', 'development'}, admission={'class_line', 'mirror'})
TOP_KEYS = {'values', 'members', 'records', 'm8161', 'floors', 'ceilings', 'floors_sha256', 'seed', 'identifiers',
            'terms_sha256', 'manifest_sha256', 'go', 'environment', 'written'}
READ_KEYS = {'member', 'case', 'slot', 'N', 'eps', 'points', 'record', 'duration', 'k'}


def rest(F):
    """What FROZEN.json holds beside the items: each read's own fields; and no key besides these and the freeze's own
    record. The admission's class line and mirror, which M8.20's FROZEN.json held here as #767's readings, are items of
    M8.20.1's FROZEN VALUES: WHAT IS NEW."""
    bad = []
    if set(F) != TOP_KEYS:
        bad.append(f'FROZEN.json holds {sorted(set(F) - TOP_KEYS)}, which no item claims, and lacks {sorted(TOP_KEYS - set(F))}')
    V = F.get('values', {})
    if set(V) != set(VALUES_KEYS):
        bad.append(f'values holds {sorted(set(V) - set(VALUES_KEYS))}, which no item claims, and lacks {sorted(set(VALUES_KEYS) - set(V))}')
    bad += [f'values.{k} holds {sorted(V[k])}, not {sorted(sub)}' for k, sub in VALUES_KEYS.items()
            if sub is not None and isinstance(V.get(k), dict) and set(V[k]) != sub]
    rows = F.get('members', [])
    if [(r.get('member'), r.get('N'), r.get('eps')) for r in rows] != ld.reads():
        bad.append("the reads are not the terms' 41, in the loader's order")
    for r in rows:
        case = ld.FROZEN['cases'][ld.CASES[r['member']]]
        pts = [p['eps'] for p in case['points']]
        if set(r) != READ_KEYS or (r['case'], r['slot'], r['points'], r['record']) != (
                ld.CASES[r['member']], case['slot'], pts[:pts.index(r['eps']) + 1], f"run/out/{r['member']}.json"):
            bad.append(f"{r['member']} at N = {r['N']}, eps = {r['eps']}: its fields differ from M8.16.1's frozen case")
    return bad


def claim1_2(F, texts):
    """Claims 1 and 2 over both sections, texts in guard.TERMS' order: M8.20's FROZEN VALUES with its items, and
    M8.20.1's FROZEN VALUES: WHAT IS NEW with its new ones, each item's anchor in its own section."""
    t201, t20 = texts
    bad1, bad2, rows = [], [], []
    for text, head, its in ((t20, '## FROZEN VALUES\n', items(F, t20)), (t201, '## FROZEN VALUES: WHAT IS NEW\n', new_items(F))):
        sec, claimed = section(text, head), []
        for anchor, toks, kind, check in its:
            if sec.count(anchor) != 1:
                bad2.append(f'the anchor {anchor[:50]!r} occurs {sec.count(anchor)} times')
                continue
            i = sec.index(anchor)
            got = [m.group(1) for m in TOKEN.finditer(anchor) if not reference(anchor, m.start())]
            if got != toks:
                bad2.append(f'{anchor[:50]!r} holds {got}, not {toks}')
            claimed.append((i, i + len(anchor)))
            try:
                ok, detail = check()
            except KeyError as e:
                ok, detail = False, f'FROZEN.json lacks {e.args[0]!r}'                # named, never a traceback
            rows.append((kind, anchor, ok, detail))
            if not ok:
                bad1.append(f'({kind}) {anchor[:60]!r}: {detail}')
        for m in TOKEN.finditer(sec):
            if reference(sec, m.start()):
                continue
            hits = sum(a <= m.start() < b for a, b in claimed)
            if hits != 1:
                bad2.append(f"{head[3:].strip()}: {m.group(1)!r} at {sec[max(0, m.start() - 30):m.start()]!r}, claimed {hits} times")
    extra = rest(F)
    rows.append(('rest', 'beside the items', not extra, '; '.join(extra) if extra else "the 41 reads' fields; the freeze's record"))
    bad1 += extra
    return bad1, bad2, rows


# ------------------------------------------------------------------------------------------------------------ claim 3
FV, TERMSREG, HELD, QTAB, SEEDS, FORM, LOOK, SHAPE, DRY, UNSC, JOB = (
    'FROZEN VALUES', 'registered elsewhere in the terms', 'held from M8.16.1', "QREG's, on claim 4's table",
    "the seeds' scheme", "a formula's own constant", 'a lookup or float guard', "a record's shape or the command line",
    "the dry run's step bound", 'an unscored report', "the driver's job layout, which changes the order and the wall time alone")
LISTS = [
    # (module, function, the line's anchor, value or None for every literal on the line, list, reason)
    ('score', '<module>', 'LADDER = (1, 8, 16, 32)', None, FV, 'the ladder, h0 to h0/32'),
    ('score', '<module>', 'WINDOW = 0.25', None, FV, 'the window'),
    ('score', '<module>', 'RATIO = (3.5, 4.5)', None, FV, "the ratios' interval"),
    ('score', '<module>', 'TEN_FLOORS = 10.0', None, FV, 'ten floors'),
    ('score', '<module>', 'FLOOR_TENTH = 0.1', None, FV, "the floor's tenth"),
    ('score', '<module>', 'NO_LADDER_FACTOR = 2.0', None, FV, 'the factor 2 of reads without a ladder'),
    ('score', 'has_ladder', "return point['N'] == 16 or", None, FV,
     'the ladder where (R1) places it: N = 16 at every point, N = 24 for C2b and C3 at eps = 2'),
    ('score', 'pair_ok', 'len(c) == 2', None, SHAPE, 'a complex value is a pair, its real and imaginary parts'),
    ('score', 'krein_ok', 'len(k) == 2', None, SHAPE, 'a Krein result is a pair, its sign and its definiteness'),
    ('score', 'malformed', "(point['member'], point['eps'], 16)", None, TERMSREG,
     "(R1) without a ladder reads the N = 16 read's error and step, § THE REFERENCES AND THE TOLERANCE"),
    ('score', 'score_point', "if point['N'] == 24:", None, UNSC,
     "the next-order floor, the error at h0 at each member at N = 24, § THE REFERENCES AND THE TOLERANCE"),
    ('score', 'check_owed', 'any(len(x) != 2 for x in xs)', None, SHAPE, 'an obligation is a pair, a check and its place'),
    ('readcore', '<module>', 'RANK_REL = 1e-8', None, FV, "the fit's cutoff"),
    ('readcore', '<module>', 'MODE_FRACTION = 1e-3', None, FV, 'the mode fraction'),
    ('readcore', '<module>', 'FLOOR_SHARE = 0.9', None, FV, "the floor's nine tenths"),
    ('readcore', '<module>', "PER_GROUP = {'imag': 2, 'real': 2, 'complex': 4}", None, FORM,
     "the real map's eigenvalues per pair or quartet"),
    ('readcore', 'admit', '>= gap / 2', None, TERMSREG,
     "mode admission: inside half the distance to the nearest other group of the class, § THE READ"),
    ('readcore', 'pairs', 'quads != [s] * 4', None, FORM, "a quartet's four eigenvalues"),
    ('readcore', 'floor', 'max(3, int(share * t.shape[1]))', None, LOOK, 'the refit keeps at least three observations'),
    ('readcore', 'krein', '0.5 * (Hm + Hm.conj().T)', None, FORM, "a matrix's Hermitian part"),
    ('readcore', 'tolerance', 'return 1e-3 * abs(lead)', None, FV, 'the tolerance, b_g = 1e-3 |L_g|'),
    ('loader', '<module>', "MEMBERS = {'C2a': (1.0, 2.0)", None, TERMSREG, "the members' amplitudes, § THE MEMBERS"),
    ('loader', '<module>', "'C3R_R4': (1.0, 2.0), 'T3_R4': (1.0, 2.0)}", None, TERMSREG,
     "the members' amplitudes, § THE MEMBERS"),
    ('loader', 'reads', 'for N in (16, 24) + ((32,) if eps == 2.0', None, TERMSREG,
     'the cutoffs, N = 16 and 24, and 32 at amplitude 2, § THE MEMBERS'),
    ('loader', 'load', 'abs(float(k) - eps) < 1e-9', None, LOOK, "the stored point at the read's amplitude"),
    ('loader', 'duration', 'parts = ([2 * math.pi', 2, FORM, 'a period, 2 pi over the frequency'),
    ('loader', 'duration', 'parts = ([2 * math.pi', 3, FV, "the duration's rule: three e-foldings"),
    ('loader', 'check', 'abs(point.eps - eps) > 1e-12', None, LOOK, "the stored point's amplitude against the read's"),
    ('loader', 'leading', "(8 * math.sqrt(f['lam0'])", None, FORM, "chi = 1/(8 sqrt(lam0) Q(u)), § THEOREM 4.2'S VALUES"),
    ('qcontrols', '<module>', 'CEILING_BASE = 1e-10', None, FV, "the ceilings' base"),
    ('qcontrols', '<module>', 'CEILING_FLOORS = 10.0', None, FV, "the ceilings' ten floors"),
    ('qcontrols', '<module>', 'CONTROL6_REL = 1e-3', None, FV, 'the rigid point within 1e-3 relative'),
    ('qcontrols', '<module>', 'DEV_POINTS = (0.5, 2.0)', None, FV, 'the development points, never registered'),
    ('qcontrols', '<module>', 'RIGID_CUTOFFS = (16, 24)', None, FV, "the rigid point's cutoffs"),
    ('qcontrols', '<module>', 'N1=(16, 24, 32), NA=(16, 24), NB=None, rigid_N=(16, 24), ladder=6', None, QTAB,
     "QREG's cutoffs and ladder: N1, NA, rigid_N and ladder"),
    ('qcontrols', '<module>', 'drift_allowance=2.0)', None, FV, "the drift's allowance, twice the dry run's floor"),
    ('qcontrols', 'perturbed_read', 'dv = dv - 1j * c0 * dN', None, FORM, 'the imaginary unit: the phase direction'),
    ('qcontrols', 'obs', 'ph = np.exp(-1j * s * th)', None, FORM, "the imaginary unit: the scheme's rotating frame"),
    ('qcontrols', 'perturbed_read', "expect = np.array(([2 * R['Om']]", None, FORM,
     "Theorem 3.7's exact spectrum, 2 omega and (4 omega^2 + 2 kappa)^(1/2), § THE MEMBERS"),
    ('qcontrols', 'perturbed_read', 'cut = 0.25 * expect.min()', None, TERMSREG,
     'control 6: the frequencies above a quarter of the smaller exact one, § THE CONTROLS'),
    ('qcontrols', 'perturbed_read', "('nine_tenths', max(3, int(0.9 *", 0.9, FV, "the floor's nine tenths, control 6's"),
    ('qcontrols', 'perturbed_read', "('nine_tenths', max(3, int(0.9 *", 3, LOOK, 'the refit keeps at least three observations'),
    ('qcontrols', 'window_bound', 'return float(h * np.sqrt(S.N * (S.N + 2) + 3 *', None, FORM,
     "the design's section 5 bound, w-bar^2 = N(N+2) + 3(m/r)C-bar, § THE INSTRUMENT AND THE ARM"),
    ('qcontrols', 'c9_order', "[A['h'] / 2 ** j for j in range(P['ladder'])]", None, FORM, "the ladder's halvings, h0/2^j"),
    ('dry', '<module>', 'COVER_MARGIN = 0.1', None, DRY,
     "a member's initial energy taken a tenth above lambda eps, for a lower bound on its step (test 1)"),
    ('dry', 'free_h0', 'return 1.6 / math.sqrt(N * (N + 2))', 1.6, TERMSREG,
     'the step, h0 = 1.6/w-bar, here with C-bar = 0, § THE INSTRUMENT AND THE ARM'),
    ('dry', 'free_h0', 'return 1.6 / math.sqrt(N * (N + 2))', 2, FORM, 'N(N+2), the top level\'s eigenvalue'),
    ('dry', 'sizes', 'B.levels[0] * (B.levels[0] + 2)', None, FORM, 'lambda0 = n0(n0+2)'),
    ('dry', 'step_bound', 'cbar = 2 * lam * eps * (1 + COVER_MARGIN)', None, FORM,
     "the design's section 5 bound, C-bar = 2 H(0)/((1 - margin^2) lambda0)"),
    ('dry', 'step_bound', "return P['margin'] * 2 / math.sqrt(N * (N + 2) + 3 *", None, FORM,
     'h0 = 2 margin/w-bar, w-bar^2 = N(N+2) + 3(m/r)C-bar'),
    ('dry', 'floor_cubic', 'ph = np.exp(2j * np.pi * rng.random())', None, FORM, 'a random phase, e^(2 pi i u)'),
    ('dry', 'floor_cubic', 'q = rng.standard_normal(4)', None, FORM, "a random quaternion's four components"),
    ('member', '<module>', 'MARGIN = 0.8', None, TERMSREG,
     "the step, h0 = 1.6/w-bar = 2 (0.8)/w-bar, the design's section 5 margin, § THE INSTRUMENT AND THE ARM"),
    ('member', '<module>', 'DELTA = 1e-5', None, FV, 'the perturbation'),
    ('member', '<module>', 'HOLD_REL = 1e-10', None, FV, "the stored record's agreement"),
    ('member', '<module>', 'SEED_REL = 1e-12', None, HELD, "M8.16.1's seed check, its FROZEN.json values.solve.seed_check"),
    ('member', '<module>', 'ACCEPT_EPS = 1e-6', None, HELD,
     "M8.16.1's secant tolerance, a point's acceptance, its FROZEN.json values.solve.secant"),
    ('member', '__init__', 'self.n0 * (self.n0 + 2)', None, FORM, 'lambda0 = n0(n0+2)'),
    ('member', 'step5', 'cbar = 2 * H0 / ((1 - MARGIN ** 2) * S.lam0)', None, FORM, "the design's section 5 bound, C-bar"),
    ('member', 'step5', 'wbar = float(np.sqrt(S.N * (S.N + 2) + 3 *', None, FORM, 'w-bar^2 = N(N+2) + 3(m/r)C-bar'),
    ('member', 'step5', 'return MARGIN * 2 / wbar', None, FORM, 'h0 = 2 margin/w-bar'),
    ('member', 'linear_record', 'np.linalg.norm(A, 2)', None, FORM, 'the spectral norm, of order 2'),
    ('member', 'linear_record', 'np.zeros(2 * S.B.m)', None, FORM, "a state's real and imaginary halves"),
    ('member', 'directions', 'b = rng.normal(size=4 * m)', None, FORM, "position and velocity, each with its two halves"),
    ('member', 'directions', 'zeta, zdot = fn.to_complex(x[:2 * m])', None, FORM, 'position and velocity'),
    ('member', 'directions', 'dc, dv = zeta, zdot + 1j * w * zeta', None, FORM, 'the imaginary unit: the lab frame'),
    ('member', 'directions', 'charge_free(S, c0, 1j * w * c0', None, FORM, "the imaginary unit: the carrier's velocity"),
    ('member', 'excitation', 'fn.to_real(dv - 1j * w * dc)', None, FORM, 'the imaginary unit: the rotating frame'),
    ('member', 'pair_runs', 'cs, vs = [c0 + sgn * scale * dc], [1j * w * c0', None, FORM,
     "the imaginary unit: the carrier's velocity"),
    ('member', 'pair_runs', 'for i in sorted({0, n // 2, n - 1})', None, FV,
     "control 1's snapshots: the first, middle and last observations"),
    ('member', 'window_bound', 'return float(h * np.sqrt(S.N * (S.N + 2) + 3 *', None, FORM, "the design's section 5 bound"),
    ('member', 'to_frame', 'mean = cp if broken else 0.5 * (cp + cm)', None, FORM, "the pair's mean"),
    ('member', 'to_frame', 'dcz = (cp - np.exp(1j * w_cont * t)', None, FORM,
     "the imaginary unit: the broken pair's carrier at the continuum's rotation"),
    ('member', 'to_frame', 'dvz = (vp - 1j * w_cont * np.exp(1j * w_cont * t)', None, FORM, 'the imaginary unit: likewise'),
    ('member', 'to_frame', 'dcz, dvz = 0.5 * (cp - cm) / scale, 0.5 * (vp - vm) / scale', None, FORM,
     "the pair's half difference, (x+ - x-)/2, § THE READ step 4"),
    ('member', 'to_frame', 'ph = np.exp(-1j * w * t)', None, FORM, 'the imaginary unit: the rotating frame'),
    ('member', 'to_frame', 'zdot = ph * (dvz - 1j * w * dcz)', None, FORM, 'the imaginary unit: the rotating frame'),
    ('member', 'member_state', "abs(p['eps'] - eps) < 1e-12", None, LOOK, "the read's amplitude among M8.16.1's points"),
    ('guard', '<module>', "BOOTSTRAP = (('C3', 16, 2.0), ('T3_R4', 16, 1.0))", None, TERMSREG,
     'the unmutated reads the registered arms follow, C3 at eps = 2 and the hexagon at eps = 1, at N = 16, § MUTATION ARMS'),
    ('guard', '<module>', 'E_IDS = {0.25: 1, 0.5: 2, 1.0: 4, 2.0: 8}', None, SEEDS,
     "e = round(4 eps), the identifiers' table FROZEN.json holds"),
    ('guard', 'e_id', 'if abs(eps - e) < 1e-12:', None, LOOK, "an amplitude among the table's"),
    ('write_guard', 'raw_duration', 'abs(float(k) - eps) < 1e-9', None, LOOK, "the stored point at the read's amplitude"),
    ('write_guard', 'raw_duration', 'return max(([2 * math.pi', 2, FORM, 'a period, 2 pi over the frequency'),
    ('write_guard', 'raw_duration', 'return max(([2 * math.pi', 3, FV, "the duration's rule: three e-foldings"),
    ('write_guard', 'write', 'secrets.randbits(63)', None, SEEDS,
     "the registered seed's width: a nonnegative 63-bit integer, drawn at the freeze (DRIVER_PLAN.md item 8)"),
    ('write_guard', '<module>', 'if len(sys.argv) != 3:', None, SHAPE, 'the command line: the floors and the go'),
    ('freeze_block', 'instrument', 'if len(rows) != 12 or set(rows) != present:', None, TERMSREG,
     "the instrument's 12 files, § THE INSTRUMENT AND THE ARM"),
    ('driver', '<module>', 'JOBS = 4', None, JOB, 'four single-thread jobs, on the four performance cores'),
    ('driver', '<module>', 'MEMORY_BUDGET = 18e9', None, JOB, "what the running tasks may take together, by their estimates, of the machine's 24 GB"),
    ('driver', '<module>', 'FIT_FACTOR = 10.0', None, JOB, "a read's peak over its fit's data, 9.2 measured (entry 49), rounded up"),
    ('driver', '<module>', 'CONTEXT_MEMORY = 1e9', None, JOB, 'what a context or a continuum run is taken to need'),
    ('driver', 'read_cost', 'return dict(steps=obs * sum(ladder) * F_member', 8, FORM, "a float's 8 bytes"),
    ('driver', 'read_cost', 'return dict(steps=obs * sum(ladder) * F_member', 4, FORM,
     "the read's 4m real rows: position and velocity, each with its two halves"),
    ('driver', 'plan_tasks', 'cost=2 ** j', None, JOB, 'the continuum runs longest first: each halving doubles the steps'),
    ('driver', 'order', "return ({'gate': 0, 'slot': 1, 'dev': 2}[t['phase']], {'continuum': 0,", None, JOB,
     "THE RUN's order: the gates, the slots, then a development run's own tasks; within a phase the continuum runs, "
     "the contexts, the kick, then the reads and any other task"),
    ('driver', 'read_state', "if N == 16 and point['admission']['ok'] and not point['past_cbar']:", None, TERMSREG,
     "Verlet's cross-check at h0 at N = 16, § THE INSTRUMENT AND THE ARM"),
    ('driver', 'read_state', 'starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dv)', None, FORM,
     "the imaginary unit: the carrier's velocity i w phi"),
    ('driver', 'runs_energy', 'out.append([float(abs(S.D.energy(cs[:, i], vs[:, i]) - E0)', None, UNSC,
     "the members' energy errors at each run's middle observation, reported unscored, § THE CONTROLS 9"),
    ('driver', 'arm_judgment', "far = [i for i, (c, g, t) in enumerate(zip(cb, ref['groups'], targets))", None, TERMSREG,
     "the broken pair's line, b_g + 2|e_g(h0)|, § MUTATION ARMS"),
    ('driver', 'kick_judgment', "far = [i for i, (f, x) in enumerate(zip(arm['full']['frequencies'], exp))", None, TERMSREG,
     "the kick's line, b_g + 2|e_g(h0)| of Theorem 3.7's values, § MUTATION ARMS"),
    ('driver', 'task_kick', 'Pc = dict(P, NB=16)', None, TERMSREG, 'the kick arm on the rigid read in R1 at N = 16, § MUTATION ARMS'),
    ('driver', 'task_kick', "factor=0.5, slots=('R1',)", None, TERMSREG, 'the kick with a wrong factor, -(h/2) grad V4, § MUTATION ARMS'),
    ('driver', 'score_read', 'key = label(stem, 16, eps)', None, TERMSREG,
     "(R1) without a ladder: the N = 16 read's error and step, § THE REFERENCES AND THE TOLERANCE"),
]
HELD_CHECKS = [   # each held value against M8.16.1's FROZEN.json
    ('SEED_REL = 1e-12', lambda: mb.SEED_REL == get(ld.FROZEN, 'values', 'solve', 'seed_check'), 'values.solve.seed_check'),
    ('ACCEPT_EPS = 1e-6', lambda: mb.ACCEPT_EPS == get(ld.FROZEN, 'values', 'solve', 'secant'), 'values.solve.secant'),
]


def structural(n, parents):
    """M8.16.1's structural contexts: a subscript or slice; the exponent 2 or 0.5 of a power; 0 and +-1; range bounds."""
    p, v, me = parents.get(n), n.value, n
    if isinstance(p, ast.UnaryOp) and isinstance(p.op, ast.USub):
        me, p, v = p, parents.get(p), -v
    if isinstance(p, (ast.Subscript, ast.Slice)) or (isinstance(p, ast.Tuple) and isinstance(parents.get(p), ast.Subscript)):
        return True
    if isinstance(p, ast.BinOp) and isinstance(p.op, ast.Pow) and p.right is me and v in (2, 0.5):
        return True
    if v in (0, 1, -1):
        return True
    return isinstance(p, ast.Call) and getattr(p.func, 'id', None) == 'range'


def literals(path):
    """(function, value, line) for every numeric literal of the module outside the structural contexts."""
    src = open(path, encoding='utf-8').read()
    tree = ast.parse(src)
    parents = {c: n for n in ast.walk(tree) for c in ast.iter_child_nodes(n)}

    def func_of(n):
        while n in parents:
            n = parents[n]
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return n.name
        return '<module>'
    lines = src.splitlines()
    return [(func_of(n), (-1 if isinstance(parents.get(n), ast.UnaryOp) and isinstance(parents[n].op, ast.USub) else 1) * n.value,
             lines[n.lineno - 1]) for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value) in (int, float, complex)
            and not structural(n, parents)]


def members_table(text):
    """§ THE MEMBERS' table: each member's amplitudes, by loader's stem."""
    stems = {'C2a, the coherent orbit': 'C2a', 'C2a/R5, the coherent orbit': 'C2a_R5', 'C2b, weight 7/2': 'C2b',
             'C3, the octahedron': 'C3', 'P5, the pentagonal pyramid': 'P5', 'C3R, the C3 ray': 'C3R_R4', 'the hexagon': 'T3_R4'}
    rows = section(text, '## THE MEMBERS\n').split('\n\n')[2].split('\n')[2:]
    return {stems[r.split('|')[1].strip()]: tuple(float(x) for x in r.split('|')[5].split(',')) for r in rows}


def claim3(paths, text):
    """(unlisted, stale or unequal, by list, absent)."""
    used, unlisted, by, other, absent = {i: 0 for i in range(len(LISTS))}, [], {}, [], []
    for mod in SCAN:
        if not os.path.exists(paths[mod]):
            absent.append(f'{mod}.py')
            continue
        for fn, v, line in literals(paths[mod]):
            hits = [i for i, (m, f, a, x, _, _) in enumerate(LISTS) if m == mod and f == fn and a in line and (x is None or x == v)]
            if len(hits) != 1:
                unlisted.append(f'{mod}.{fn}: {v!r} on {line.strip()[:70]!r} ({len(hits)} entries)')
                continue
            used[hits[0]] += 1
            by.setdefault(LISTS[hits[0]][4], []).append((mod, fn, v))
    stale = [f'{LISTS[i][0]}.{LISTS[i][1]} {LISTS[i][2]!r}' for i, k in used.items()
             if k == 0 and os.path.exists(paths[LISTS[i][0]])]
    for anchor, check, what in HELD_CHECKS:
        if not check():
            other.append(f"member's {anchor!r} differs from M8.16.1's FROZEN.json {what}")
    if members_table(text) != ld.MEMBERS:
        other.append("loader.MEMBERS differs from § THE MEMBERS' amplitudes")
    reads = ld.reads()
    if len(reads) != 41 or len({(s, e) for s, _, e in reads}) != 17 or any(
            sorted(N for s2, N, e2 in reads if (s2, e2) == (s, e)) != ([16, 24, 32] if e == 2 else [16, 24]) for s, _, e in reads):
        other.append('loader.reads differs from § THE MEMBERS: 17 points and 41 reads, at 16 and 24, and 32 at amplitude 2')
    return unlisted, stale + other, by, absent


# ------------------------------------------------------------------------------------------------------------ claim 4
REG4, TERMS4, SCHED, REPLACED, GIVEN, UNUSED = ('FROZEN VALUES', 'registered elsewhere in the terms', "the prototype's schedule",
                                                'replaced', 'given', 'unused')
QTABLE = {
    # key: (value, kind, reason)
    'seed': (None, GIVEN, "the caller's: the registered seed from FROZEN.json, or a development one; QCtx refuses None"),
    'slots': (('R1', 'R2', 'R3', 'R4', 'R5'), TERMS4, 'the slots read here, R1 to R5, § THE CONTROLS'),
    'rigid': (('R1', 'R3'), TERMS4, 'the rigid families in R1 and R3, § THE MEMBERS'),
    'kinds': (('strang',), TERMS4, "the splitting alone; Verlet's scheme is the cross-check, § THE INSTRUMENT AND THE ARM"),
    'cubic_tol': (1e-11, REG4, 'the FFT and energy-gradient tolerance, controls 1 and 2'),
    'ceiling': (1e-10, REPLACED, "the design's flat ceiling, which controls 3, 4, 5 and 8 read; qcontrols sets each row on "
                                 'its ceiling'),
    'charge_tol': (1e-10, REPLACED, "control 7's flat line; qcontrols sets each row on its ceiling"),
    'ratio': ((3.5, 4.5), REG4, "the ratios' interval, controls 5 and 9 (controls.ratios)"),
    'hw_read': (0.25, REG4, 'the window, score.WINDOW, where the design read 0.5'),
    'drift': (1e-2, REG4, "the drift's line, 1e-2 of the largest oscillation"),
    'quarter': (0.25, UNUSED, "the prototype's rule of its section 4, controls.rule, not run here"),
    'margin': (0.8, TERMS4, "the step, h0 = 1.6/w-bar = 2 (0.8)/w-bar, § THE INSTRUMENT AND THE ARM"),
    'floor': (10.0, REG4, "ten floors: the ratios' eligibility (controls.ratios) and the drift's read line"),
    'N1': ((16, 24, 32), TERMS4, 'controls 1 and 2 at N = 16, 24 and 32, § THE CONTROLS'),
    'NA': ((16, 24), TERMS4, 'the multi-level states at N = 16 and 24, § THE CONTROLS'),
    'NB': (None, GIVEN, "the rigid families' cutoff, set per context from rigid_N (qcontrols.contexts)"),
    'N10': ((16, 24, 32), UNUSED, "the prototype's control 10, not run: the cost is reported from the run's timings"),
    'cost_slot': ('R4', UNUSED, "the prototype's control 10"),
    'states1': (2, SCHED, 'the multi-level states per slot and cutoff, besides the lowest (controls.c1_states)'),
    'dirs2': (2, SCHED, "control 2's directions per state"),
    'TA': (20.0, SCHED, "the multi-level runs' duration (controls.setup_A)"),
    'nobsA': (200, SCHED, 'their observations (controls.setup_A)'),
    'kappa': (1.0, REG4, 'the rigid point, ||phi||^2 = 1, to which qcontrols.require_split holds the registered run'),
    'ladder': (6, TERMS4, "the rigid families' ladder carried to h0/32, h0/2^j for j < 6, § THE MEMBERS"),
    'T9': (2000.0, TERMS4, "control 9's drift over 2,000 time units, § THE CONTROLS"),
    'dtobs9': (0.2, SCHED, "control 5's observation spacing (controls.setup_B)"),
    't5': (50.0, SCHED, "control 5's convergence, read at t = 50 (controls.setup_B)"),
    'T6': (100.0, SCHED, "control 6's runs (controls.setup_B)"),
    'eps6': (1e-5, SCHED, "control 6's perturbation, relative (controls.perturbed_run)"),
    'rank6': (1e-8, REG4, "the fit's cutoff, control 6's (controls.dmd)"),
    'time6': (2000, UNUSED, "the prototype's control 6's timing, controls.c6, which qcontrols.c6 replaces"),
    'cost_steps': ({'fft': 20, 'dense': 3}, UNUSED, "the prototype's control 10"),
    'fe': (dict(N=12, level=2, nq=3, amp2=1e-6, T=20.0, every=100), UNUSED, "the prototype's control 11, not repeated"),
    'rigid_N': ((16, 24), REG4, 'the rigid point at N = 16 and 24'),
    'drift_allowance': (2.0, REG4, "twice the dry run's floor"),
}
WRAPPED = ('c3', 'c4', 'c5', 'c7', 'c8')   # the prototype's controls whose rows qcontrols sets on their ceilings
PARAMS = ('P', 'Pc', 'REG', 'QREG')         # the names the parameters are read through, beside ctx.P and self.P


def key_reads(node):
    """The parameters a node reads: P['key'], Pc['key'], REG['key'], QREG['key'], ctx.P['key'] or self.P['key'], or the
    same through .get('key')."""
    def params(v):
        return (isinstance(v, ast.Name) and v.id in PARAMS) or (isinstance(v, ast.Attribute) and v.attr == 'P')
    keys = set()
    for n in ast.walk(node):
        if (isinstance(n, ast.Subscript) and params(n.value) and isinstance(n.slice, ast.Constant)
                and isinstance(n.slice.value, str)):
            keys.add(n.slice.value)
        elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'get' and params(n.func.value)
              and n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
            keys.add(n.args[0].value)
    return keys


def readers(paths):
    """{key: readers}: the functions that read each string key, among the qualification's modules and the prototype's
    functions they reach, from the names they call as controls.<name>, and every method of its classes."""
    R, called = {}, set()
    for mod in SCAN:
        if not os.path.exists(paths[mod]):
            continue
        tree = ast.parse(open(paths[mod], encoding='utf-8').read())
        for fn in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
            for k in key_reads(fn):
                R.setdefault(k, set()).add(f'{mod}.{fn.name}')
        called |= {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                   and n.value.id == 'ct'}
    proto = ast.parse(open(ct.__file__, encoding='utf-8').read())
    fns = {n.name: n for n in proto.body if isinstance(n, ast.FunctionDef)}
    todo = [fns[c] for c in called if c in fns]
    todo += [m for c in proto.body if isinstance(c, ast.ClassDef) for m in c.body if isinstance(m, ast.FunctionDef)]
    seen = set()
    while todo:
        fn = todo.pop()
        if id(fn) in seen:
            continue
        seen.add(id(fn))
        for k in key_reads(fn):
            R.setdefault(k, set()).add(f'controls.{fn.name}')
        todo += [fns[n.id] for n in ast.walk(fn) if isinstance(n, ast.Name) and n.id in fns]
    return R


def claim4(Q, paths):
    bad = []
    if set(Q) != set(QTABLE):
        bad.append(f'QREG keys off the table: {sorted(set(Q) - set(QTABLE))}; on the table, not in QREG: {sorted(set(QTABLE) - set(Q))}')
    R = readers(paths)
    for k in sorted(set(Q) & set(QTABLE)):
        value, kind, _ = QTABLE[k]
        if Q[k] != value:
            bad.append(f'{k}: {Q[k]!r}, not the table\'s {value!r}')
        who = R.get(k, set())
        if kind == UNUSED and who:
            bad.append(f'{k}, unused on the table, is read by {sorted(who)}')
        if kind != UNUSED and not who:
            bad.append(f'{k}, {kind} on the table, is read by no function the qualification runs')
        if kind == REPLACED:
            outside = sorted(w for w in who if w not in {f'controls.{c}' for c in WRAPPED})
            if outside:
                bad.append(f'{k} is read outside the controls qcontrols sets on their ceilings: {outside}')
    for c in WRAPPED:
        src = inspect.getsource(getattr(qc, c))
        if "row['ok'] = bool(" not in src or 'ceiling(' not in src:
            bad.append(f'qcontrols.{c} does not set its rows on their ceilings')
    return bad, R


# ------------------------------------------------------------------------------------------------------------ claim 5
def claim5(F):
    Q, bad = qc.QREG, []
    if not (Q['drift_allowance'] == 2.0 and Q['drift'] == 1e-2 == ct.REG['drift'] and Q['floor'] == 10.0 == ct.REG['floor']):
        bad.append(f"QREG's drift {Q['drift']!r}, floor {Q['floor']!r} and allowance {Q['drift_allowance']!r}, against the "
                   f"prototype's REG drift {ct.REG['drift']!r} and floor {ct.REG['floor']!r}")
    src = textwrap.dedent(inspect.getsource(qc.drift_step))
    for line in ("read = A > P['floor'] * F", "line, allowance = P['drift'] * A, P['drift_allowance'] * F"):
        if src.count(line) != 1:
            bad.append(f'drift_step does not hold {line!r} once')
    keys = key_reads(ast.parse(src))
    if keys != {'floor', 'drift', 'drift_allowance'}:
        bad.append(f'drift_step reads {sorted(keys)}')
    try:
        if get(F, 'values', 'drift') != dict(oscillation=1e-2, allowance=2.0, floors=10.0):
            bad.append(f"FROZEN.json's drift is {F['values']['drift']}")
    except KeyError as e:
        bad.append(f'FROZEN.json lacks {e.args[0]!r}')
    return bad


# ------------------------------------------------------------------------------------------------------------- the run
def copy_module(name, path, old, new, tmp):
    """A copy of a module with one replacement, loaded under its own name."""
    src = open(path, encoding='utf-8').read()
    if src.count(old) != 1:
        raise SystemExit(f'the arm\'s anchor {old!r} moved')
    p = os.path.join(tmp, f'{name}.py')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(src.replace(old, new, 1))
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, p


def main():
    guard.require_debug()
    tpaths = [os.path.abspath(a) for a in sys.argv[1:3]] if len(sys.argv) > 2 else TEXTS
    texts = [open(p, encoding='utf-8').read() for p in tpaths]
    text = texts[1]                                                  # M8.20's, whose tables claim 3 checks
    sums = dict(line.split('  ', 1)[::-1] for line in open(SUMS, encoding='utf-8').read().strip().split('\n'))
    say("Every constant (DRIVER_PLAN.md, test 5): both governing texts' FROZEN VALUES against the code and a test FROZEN.json.")
    for name, p in zip(guard.TERMS, tpaths):
        say(f"   {name}, {os.path.relpath(p, HERE)}: {guard.sha256(p)}; terms/SHA256SUMS gives {sums.get(name)}")
    tmp = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    try:
        F = frozen_json(tmp, tpaths)
        say(f"   FROZEN.json written by write_guard.py on a temporary tree: seed {F['seed']}, go {F['go']!r}, "
            f"{len(F['members'])} reads, floors {os.path.relpath(FLOORS, HERE)}")
        paths = {m: os.path.join(HERE, f'{m}.py') for m in SCAN}
        bad1, bad2, rows = claim1_2(F, texts)
        say(f"1. {'PASS' if not bad1 else 'FAIL'}: the forward items, {sum(k in ('a', 'b', 'c', 'd') for k, *_ in rows)}: "
            f"{sum(k == 'a' for k, *_ in rows)} of kind (a), {sum(k == 'b' for k, *_ in rows)} of kind (b), none of kind (c), "
            f"{sum(k == 'd' for k, *_ in rows)} of kind (d), and what FROZEN.json holds beside them"
            + ''.join(f'\n      {b}' for b in bad1))
        for kind, anchor, ok, detail in rows:
            say(f"      ({kind}) {'ok ' if ok else 'BAD'} {anchor[:58]!r}: {detail if isinstance(detail, str) else detail}")
        say(f"2. {'PASS' if not bad2 else 'FAIL'}: coverage: every number in both sections claimed once, each anchor once"
            + ''.join(f'\n      {b}' for b in bad2[:12]))
        unlisted, stale, by, absent = claim3(paths, text)
        ok3 = not unlisted and not stale
        say(f"3. {'PASS' if ok3 else 'FAIL'}: the reverse scan of {', '.join(m + '.py' for m in SCAN)}: every literal on exactly "
            f"one list, no entry stale, the held values equal to M8.16.1's FROZEN.json, the members' amplitudes and cutoffs "
            f"the text's" + ''.join(f'\n      unlisted: {u}' for u in unlisted) + ''.join(f'\n      stale or unequal: {s}' for s in stale))
        if absent:
            say(f"      absent: {', '.join(absent)}, the driver's piece (DRIVER_PLAN.md item 10): the scan is incomplete")
        for k in (FV, TERMSREG, HELD, QTAB, SEEDS, FORM, LOOK, SHAPE, DRY, UNSC, JOB):
            n = len(by.get(k, []))
            say(f"      {k}: {n} literal{'' if n == 1 else 's'}")
        say('      the lists other than FROZEN VALUES, each with its reason:')
        for m, f, a, x, lst, why in LISTS:
            if lst != FV:
                say(f"        [{lst}] {m}.{f} {a.strip()[:44]!r}{'' if x is None else f' {x!r}'}: {why}")
        bad4, R = claim4(qc.QREG, paths)
        say(f"4. {'PASS' if not bad4 else 'FAIL'}: QREG's {len(qc.QREG)} keys, each on its table with its value and kind"
            + ''.join(f'\n      {b}' for b in bad4))
        for kind in (REG4, TERMS4, SCHED, REPLACED, GIVEN, UNUSED):
            say(f'      {kind}: ' + '; '.join(f'{k} {QTABLE[k][0]!r}' for k in QTABLE if QTABLE[k][1] == kind))
        bad5 = claim5(F)
        say(f"5. {'PASS' if not bad5 else 'FAIL'}: the drift's lines: QREG['drift_allowance'] {qc.QREG['drift_allowance']!r} beside "
            f"QREG['drift'] {qc.QREG['drift']!r} and QREG['floor'] {qc.QREG['floor']!r}, the prototype's REG drift and floor; "
            f"drift_step reads those three, on its two lines" + ''.join(f'\n      {b}' for b in bad5))

        say('arms, each of which must turn its claim red:')
        arms = []
        mod, _ = copy_module('score_a1', score.__file__, 'WINDOW = 0.25 ', 'WINDOW = 0.5  ', tmp)
        saved = score.WINDOW
        score.WINDOW = mod.WINDOW
        try:
            hit = [b for b in claim1_2(F, texts)[0] if 'the window, 0.25' in b]
        finally:
            score.WINDOW = saved
        arms.append(('A1. score.WINDOW 0.5 in a copy of score.py: claim 1, the window\'s item', bool(hit)))
        a2dir = os.path.join(tmp, 'a2')
        os.makedirs(a2dir)
        _, p2 = copy_module('score', score.__file__, 'resolved=F <= FLOOR_TENTH * B', 'resolved=F <= 1.07 * FLOOR_TENTH * B', a2dir)
        u2 = claim3(dict(paths, score=p2), text)[0]
        arms.append((f"A2. 1.07 on the Resolved line of a copy of score.py: claim 3 names it, {[u.split(' on ')[0] for u in u2 if '1.07' in u][:1]}",
                     any('1.07' in u for u in u2)))
        mark = '\n\n**Fixed at the freeze'
        if text.count(mark) != 1:
            raise SystemExit('the A3 anchor moved')
        t3 = text.replace(mark, "\n- control 9's line, 0.37;" + mark, 1)
        b3 = claim1_2(F, (texts[0], t3))[1]
        arms.append(("A3. \"control 9's line, 0.37\" in a copy of FROZEN VALUES: claim 2 names 0.37, not the control's 9",
                     any("'0.37'" in b for b in b3) and not any("'9'" in b for b in b3)))
        b4, _ = claim4(dict(qc.QREG, new_tol=1e-9), paths)
        arms.append(('A4. a key, new_tol, added to a copy of QREG: claim 4 names it', any('new_tol' in b for b in b4)))
        mod5, _ = copy_module('qcontrols_a5', qc.__file__, 'drift_allowance=2.0)', 'drift_allowance=3.0)', tmp)
        saved = qc.QREG
        qc.QREG = mod5.QREG
        try:
            r5, r1 = bool(claim5(F)), any('drift' in b for b in claim1_2(F, texts)[0])
        finally:
            qc.QREG = saved
        arms.append((f"A5. QREG's drift allowance 3.0 in a copy of qcontrols.py: claim 5 {'red' if r5 else 'green'}, claim 1 "
                     f"{'red' if r1 else 'green'}", r5 and r1))
        F6 = json.loads(json.dumps(F))
        F6['values']['extra'] = 1.0
        arms.append(('A6. values.extra added to a copy of FROZEN.json: claim 1 names it',
                     any("['extra']" in b for b in claim1_2(F6, texts)[0])))
        mod7, _ = copy_module('readcore_a7', rc.__file__, "    line = CLASS_LINE * g['b']\n",
                              "    import score\n    line = score.FLOOR_TENTH * g['b']\n", tmp)     # M8.20's two lines
        saved = rc.pairs
        rc.pairs = mod7.pairs
        try:
            hit = [b for b in claim1_2(F, texts)[0] if 'the class line' in b]
        finally:
            rc.pairs = saved
        arms.append(("A7. the class line read from step 8's tenth in a copy of readcore.pairs: claim 1, the class line's item",
                     bool(hit)))
        path = list(sys.path)
        try:
            mod8, _ = copy_module('test_read_a8', test_read.__file__, 'LINE_IN, LINE_OUT = 0.5, 2.0', 'LINE_IN, LINE_OUT = 0.4, 2.0', tmp)
        finally:
            sys.path[:] = path
        TR['mod'] = mod8
        try:
            hit = [b for b in claim1_2(F, texts)[0] if "test 2's checks of the line" in b]
        finally:
            TR['mod'] = test_read
        arms.append(("A8. test 2's admitted case at 0.4 b_g in a copy of test_read.py: claim 1, by equality, test 2's checks' "
                     "item", bool(hit)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for label, red in arms:
        say(f"   {label}: {'RED' if red else 'GREEN'}")
    n_fail = bool(bad1) + bool(bad2) + (not ok3) + bool(bad4) + bool(bad5) + sum(not red for _, red in arms)
    say(f"{n_fail} failed" + (f"; incomplete: {', '.join(absent)} absent" if absent else ''))
    if n_fail:
        raise SystemExit(1)
    if absent:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
