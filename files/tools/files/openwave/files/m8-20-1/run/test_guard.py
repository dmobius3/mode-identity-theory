#!/usr/bin/env python3
"""The guard's tests (DRIVER_PLAN.md, beyond the six: test_guard.py), as M8.16.1 kept its guard's tests.
- item 7: guard.frozen's checks, and the terms' four refusals and the two for the seeds, each beside its green parent,
  and again under python -O, where require_debug refuses outright;
- item 8: the seeds' scheme: the same identifiers give the same draws in separate processes, changing any one changes
  them, and the identifiers' table follows § THE MEMBERS;
- item 9: pin_manifest.py, write_guard.py and freeze_block.py, each refusal beside its green parent;
- the freeze's provenance: the inputs held to the ones reviewed, the dry run's floors by guard.REVIEWED_FLOORS and each
  governing text by its filed copy in terms/, and M8.16.1's run/FROZEN.json and run/seeds.py held to FROZEN.json's
  record of them, each refused when changed, with the checks before them re-pinned so that only the new one can see it;
  and a symbolic link in the tree, a linked folder among them, and M8.16.1's run/seeds.py absent, each refused by the
  manifest itself, at the pin and at run time;
- the arm, M8.20's prototype/, which the manifest holds in place (M8.20.1's terms, THE INSTRUMENT AND THE ARM: WHAT
  CHANGES): a file of it changed or added, its folder absent or a link, and a link within it, each refused at run time,
  and a file of it changed or untracked, at the pin; and the freeze's seed: M8.20's registered seed refused by value
  (M8.20.1's terms, FROZEN VALUES: WHAT IS NEW), read from M8.20's FROZEN.json only once it holds to its pin, and a
  drawn seed that development_seeds.json lists refused, 7302222 planted as the draw.
The tests that need the driver come with it (DRIVER_PLAN.md, item 10): the gate record's file, a resume through the
driver, and the bootstrap reads through a resume after one of them is recorded.

Every test runs on a temporary tree in the repository's layout: a copy of this folder, both governing texts beside the
driver as filed, the arm in M8.20's folder, and M8.16.1's run/seeds.py, run/FROZEN.json, the seven members' stored
records and its instrument's twelve, which the freeze block names. The pin's git checks run on a synthetic repository
holding that tree. The floors are guard.REVIEWED_FLOORS, the full dry run's at the registered sizes (M8.20's DEVLOG.md
entries 31 and 32). No member is continued or evolved, no instrument call is made, and no registered seed is drawn: the
tests give a development seed of their own, M8.20's registered seed is given only to be refused, and the one draw is
planted, a development seed, to be refused.

Usage: python3 -I -B test_guard.py"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import types

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402
import pin_manifest as pm  # noqa: E402
import write_guard as wg  # noqa: E402
import freeze_block as fb  # noqa: E402
import loader as ld  # noqa: E402

QREL = 'files/tools/files/openwave/files/m8-20-1/run'
MREL = 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1'
FLOORS = os.path.join(HERE, *guard.REVIEWED_FLOORS[0].split('/'))   # the reviewed dry run's floors
ARM_SKIP = shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store')   # what guard.arm_aside sets aside in the arm
GO = 'https://example.invalid/go'
SEED = 7301313                  # a development seed, used by no other run
TMP = tempfile.mkdtemp()
res = []


def c(name, ok, det):
    res.append(bool(ok))
    print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)


def refused(fn, *a, **k):
    """(True, the refusal) if fn raises PermissionError, else (False, what it returned)."""
    try:
        out = fn(*a, **k)
        return False, f'proceeded: {str(out)[:60]}'
    except PermissionError as e:
        return True, str(e)


def tree(terms=True):
    """A temporary tree: (its root, the folder, M8.16.1's folder), the arm in M8.20's folder. The governing texts beside
    the driver come from terms/ alone, and only when terms is true, so that a tree without them lacks them whether or
    not this folder holds them."""
    root = tempfile.mkdtemp(dir=TMP)
    q, m = os.path.join(root, QREL), os.path.join(root, MREL)
    skip = lambda d, names: [n for n in names if n in ('__pycache__', '.DS_Store')
                             or os.path.relpath(os.path.join(d, n), HERE).replace(os.sep, '/') in guard.ASIDE_DIRS + guard.ASIDE_FILES
                             + guard.TERMS]
    shutil.copytree(HERE, q, ignore=skip)
    shutil.copytree(guard.arm(HERE), guard.arm(q), ignore=ARM_SKIP)
    os.makedirs(os.path.join(m, 'run', 'out'))
    for rel in ['run/seeds.py', 'run/FROZEN.json'] + [f'run/out/{s}.json' for s in ld.MEMBERS]:
        shutil.copy2(os.path.join(ld.M8161, rel), os.path.join(m, rel))
    shutil.copytree(os.path.join(ld.M8161, 'instrument'), os.path.join(m, 'instrument'),
                    ignore=shutil.ignore_patterns(*fb.INSTRUMENT_ASIDE))
    if terms:
        for name in guard.TERMS:
            shutil.copy2(os.path.join(HERE, 'terms', name), os.path.join(q, name))
    return root, q, m


def frozen_tree():
    root, q, m = tree()
    pm.pin(q, git=False)
    wg.write(q, FLOORS, GO, seed=SEED)
    return root, q, m


def repin(q, change):
    """FROZEN.json edited by change and re-pinned, so that the pin's own check passes and the next one is reached."""
    path = os.path.join(q, 'FROZEN.json')
    F = json.load(open(path, encoding='utf-8'))
    change(F)
    text = json.dumps(F, indent=1) + '\n'
    open(path, 'w', encoding='utf-8').write(text)
    open(os.path.join(q, 'FROZEN_PIN'), 'w', encoding='utf-8').write(__import__('hashlib').sha256(text.encode('utf-8')).hexdigest() + '\n')


def repin_manifest(q):
    """MANIFEST_PIN rewritten to the tree's manifest now, and FROZEN.json re-pinned to it, so that the manifest's own
    check passes and the next one is reached."""
    _, h = guard.manifest(q)
    open(os.path.join(q, 'MANIFEST_PIN'), 'w', encoding='utf-8').write(h + '\n')
    repin(q, lambda F: F.update(manifest_sha256=h))


def append(path, text=' '):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(text)


def under_O(code, *args):
    p = subprocess.run([sys.executable, '-O', '-I', '-B', '-c', f'import sys\nsys.path.insert(0, {HERE!r})\n' + code, *args],
                       capture_output=True, text=True)
    return p.returncode, p.stdout.strip(), (p.stderr.strip().splitlines() or [''])[-1]


def test_frozen():
    root, q, m = frozen_tree()
    F = guard.frozen(q)
    c('frozen: the green parent', F['seed'] == SEED and len(F['members']) == 41 and len(F['records']) == 7,
      f"a valid freeze on a temporary tree: 41 reads, 7 records, the seed it was given")
    cases = []
    r, q2, m2 = tree()
    cases.append(('no FROZEN.json', q2, 'no freeze'))
    r, q3, m3 = frozen_tree()
    F3 = json.load(open(os.path.join(q3, 'FROZEN.json'), encoding='utf-8'))
    F3['seed'] += 1
    open(os.path.join(q3, 'FROZEN.json'), 'w', encoding='utf-8').write(json.dumps(F3, indent=1) + '\n')
    cases.append(('FROZEN.json edited, its pin not', q3, 'differs from its pin'))
    r, q4, m4 = frozen_tree()
    append(os.path.join(q4, 'score.py'), '\n')
    cases.append(('a file of the manifest changed', q4, 'differs from the frozen manifest'))
    for name in guard.TERMS:
        r, q5, m5 = frozen_tree()
        append(os.path.join(q5, name))
        cases.append((f'the governing text beside the driver, {name}, changed, which the manifest holds', q5,
                      'differs from the frozen manifest'))
    r, q8, m8 = frozen_tree()
    repin(q8, lambda F: F['terms_sha256'].update({guard.TERMS[1]: '0' * 64}))
    cases.append(("FROZEN.json's SHA-256 of the second governing text wrong, re-pinned", q8,
                  f'the governing text beside the driver, {guard.TERMS[1]}, differs from the frozen one'))
    r, q14, m14 = frozen_tree()
    repin(q14, lambda F: F.update(terms_sha256=F['terms_sha256'][guard.TERMS[1]]))
    cases.append(("FROZEN.json's terms SHA-256 one string, as M8.20's held it, re-pinned", q14,
                  "does not hold the governing texts' SHA-256"))
    r, q9, m9 = frozen_tree()
    repin(q9, lambda F: F.update(manifest_sha256='0' * 64))
    cases.append(("FROZEN.json's manifest SHA-256 wrong, re-pinned", q9, 'differs from the frozen manifest'))
    r, q6, m6 = frozen_tree()
    append(os.path.join(m6, 'run', 'out', 'C3.json'))
    cases.append(('a stored record changed', q6, 'stored record run/out/C3.json differs'))
    r, q7, m7 = frozen_tree()
    append(os.path.join(m7, 'run', 'seeds.py'), '\n')
    cases.append(("M8.16.1's run/seeds.py changed", q7, 'differs from the frozen manifest'))
    r, q10, m10 = frozen_tree()
    append(os.path.join(m10, 'run', 'FROZEN.json'), '\n')
    cases.append(("M8.16.1's run/FROZEN.json changed, M8.20's pins untouched", q10, "M8.16.1's run/FROZEN.json differs"))
    r, q11, m11 = frozen_tree()
    append(os.path.join(m11, 'run', 'seeds.py'), '\n')
    repin_manifest(q11)
    cases.append(("M8.16.1's run/seeds.py changed, the manifest and FROZEN.json re-pinned", q11, "M8.16.1's run/seeds.py differs"))
    r, q12, m12 = frozen_tree()
    os.symlink(os.path.relpath(os.path.join(m12, 'run'), q12), os.path.join(q12, 'alias'))
    cases.append(("a folder linked into the tree after the freeze, M8.16.1's run/", q12, "symbolic link in the manifest's folders: alias"))
    r, q13, m13 = frozen_tree()
    os.remove(os.path.join(m13, 'run', 'seeds.py'))
    cases.append(("M8.16.1's run/seeds.py absent", q13, "run/seeds.py cannot be read"))
    r, q15, m15 = frozen_tree()
    append(os.path.join(guard.arm(q15), 'controls.py'), '\n')
    cases.append(("a file of the arm changed, M8.20's prototype/controls.py", q15, 'differs from the frozen manifest'))
    r, q16, m16 = frozen_tree()
    append(os.path.join(guard.arm(q16), 'extra.py'), 'x = 1\n')
    cases.append(("a file added to the arm's folder", q16, 'differs from the frozen manifest'))
    r, q17, m17 = frozen_tree()
    shutil.rmtree(guard.arm(q17))
    cases.append(("the arm's folder absent", q17, f"the arm's folder, {guard.ARM_LABEL}, is absent"))
    r, q18, m18 = frozen_tree()
    shutil.rmtree(guard.arm(q18))
    os.symlink(guard.arm(HERE), guard.arm(q18))
    cases.append(("the arm's folder a symbolic link to the arm itself", q18, 'is absent or a symbolic link'))
    r, q19, m19 = frozen_tree()
    os.symlink('controls.py', os.path.join(guard.arm(q19), 'link.py'))
    cases.append(("a symbolic link among the arm's files", q19, f"symbolic link in the arm's files: {guard.ARM_LABEL}/link.py"))
    r, q20, m20 = frozen_tree()
    os.symlink(os.path.relpath(os.path.join(m20, 'run'), guard.arm(q20)), os.path.join(guard.arm(q20), 'alias'))
    cases.append(("a folder linked into the arm's folder", q20, f"symbolic link in the arm's folders: {guard.ARM_LABEL}/alias"))
    for what, path, why in cases:
        ok, det = refused(guard.frozen, path)
        c(f'frozen refuses: {what}', ok and why in det, det)
    ok, det = refused(guard.require_seeds_file, q7)
    c("require_seeds_file refuses: M8.16.1's run/seeds.py changed", ok, det)
    ok, det = refused(guard.require_seeds_file, q11)
    c("require_seeds_file: the re-pinned seeds pass it, so frozen's own check is what refuses them", not ok,
      'the manifest re-pinned over the changed file')
    ok, det = refused(guard.require_seeds_file, q)
    c('require_seeds_file: the green parent', not ok, 'the seeds file holds to its manifest line, under the pinned manifest')
    return q, cases


def test_refusals(q):
    F = guard.frozen(q)
    p16 = ld.load('P5', 16, 1.0)
    ok1, d1 = refused(guard.require_member, 'P5', 16, 0.5)
    ok2, d2 = refused(guard.require_member, 'C2a', 20, 1.0)
    g1, _ = refused(guard.require_member, 'P5', 16, 1.0)
    c('the first refusal: a member, amplitude or cutoff not in § THE MEMBERS', ok1 and ok2 and not g1,
      f'P5 at eps = 0.5 and C2a at N = 20 refused; P5 at N = 16, eps = 1 proceeds')
    bad = ld.StoredPoint('P5', 16, 1.0, dict(eps_reached=p16.eps_reached, lam=p16.lam, m=p16.m, groups=[], record=dict(type=None)), '0' * 64)
    ok, det = refused(guard.require_record, F, bad)
    g, _ = refused(guard.require_record, F, p16)
    c('the second refusal: a stored record whose SHA-256 differs from the freeze\'s', ok and not g, f'{det}; the pinned record proceeds')
    before = [refused(guard.require_slot, False, *r)[0] for r in (('P5', 16, 1.0), ('C2b', 24, 2.0), ('C3', 24, 2.0))]
    boot = [refused(guard.require_slot, False, *r)[0] for r in guard.BOOTSTRAP]
    after = [refused(guard.require_slot, True, *r)[0] for r in (('P5', 16, 1.0), ('C2b', 24, 2.0))]
    truthy = refused(guard.require_slot, 'yes', 'P5', 16, 1.0)[0]
    c('the third refusal: a read in a slot before the common gates have passed', all(before) and not any(boot) and not any(after) and truthy,
      'three reads refused before the gates, C3 at N = 24 among them; the two bootstrap reads proceed; after the gates both '
      'proceed; a gate record read as anything but True refuses')
    ok, det = refused(guard.require_resume, ['common gates: control 1 failed'])
    g, _ = refused(guard.require_resume, [])
    c('the fourth refusal: a resume past a recorded stop', ok and not g, f'{det}; a resume with no stop proceeds')
    s = F['seed']
    rs = [refused(guard.require_seed, *a) for a in ((s, False, F), (SEED + 1, True, F), (SEED + 1, True, None))]
    gs = [refused(guard.require_seed, *a)[0] for a in ((s, True, F), (SEED + 1, False, F), (SEED + 1, False, None))]
    types = [refused(guard.require_seed, x, False, F)[0] for x in (-1, 1.5, True, '7')]
    c('the seeds: the registered seed outside the registered run, and a development seed inside it',
      all(r[0] for r in rs) and not any(gs) and all(types),
      f'{rs[0][1]}; {rs[1][1]}; with no freeze, no registered run; each green parent proceeds; a negative, a fraction, a '
      'boolean and a string refused')
    ok, det = refused(guard.require_debug)
    c('require_debug: the green parent', not ok, 'proceeds with asserts on')


def test_under_O(q, cases):
    code = '''
import json, guard, loader as ld
q, bad = sys.argv[1], json.loads(sys.argv[2])
def refused(fn, *a):
    try:
        fn(*a)
        return False
    except PermissionError:
        return True
F = guard.frozen(q)
p = ld.load('P5', 16, 1.0)
out = dict(
    debug=refused(guard.require_debug),
    frozen_green=not refused(guard.frozen, q),
    frozen_bad=[refused(guard.frozen, b) for b in bad],
    member=[refused(guard.require_member, 'P5', 16, 0.5), not refused(guard.require_member, 'P5', 16, 1.0)],
    record=[refused(guard.require_record, F, ld.StoredPoint('P5', 16, 1.0, dict(eps_reached=1, lam=1, m=1, groups=[], record=dict(type=None)), '0' * 64)),
            not refused(guard.require_record, F, p)],
    slot=[refused(guard.require_slot, False, 'P5', 16, 1.0), not refused(guard.require_slot, False, 'C3', 16, 2.0),
          not refused(guard.require_slot, True, 'P5', 16, 1.0)],
    resume=[refused(guard.require_resume, ['a stop']), not refused(guard.require_resume, [])],
    seed=[refused(guard.require_seed, F['seed'], False, F), refused(guard.require_seed, 1, True, F),
          not refused(guard.require_seed, F['seed'], True, F), not refused(guard.require_seed, 1, False, F)])
print(json.dumps(out))
'''
    rc_, out, err = under_O(code, q, json.dumps([p for _, p, _ in cases]))
    try:
        d = json.loads(out)
    except ValueError:
        c('under python -O', False, f'exit {rc_}: {err}')
        return
    flat = [d['debug'], d['frozen_green']] + d['frozen_bad'] + d['member'] + d['record'] + d['slot'] + d['resume'] + d['seed']
    c('under python -O: every refusal holds, and every green parent proceeds', rc_ == 0 and all(flat),
      f"require_debug refuses; frozen's {len(d['frozen_bad'])} refusals and its green parent; the four refusals, the seeds' "
      f"two, each with its green parent: {sum(flat)} of {len(flat)}")


def test_seeds():
    ids = (SEED, 'directions', 'R4', 16, 'C2a', 1.0, 0)
    here = guard.member_rng(*ids).normal(size=4).tolist()
    code = f'import json, guard\nprint(json.dumps(guard.member_rng(*{ids!r}).normal(size=4).tolist()))'
    p = subprocess.run([sys.executable, '-I', '-B', '-c', f'import sys\nsys.path.insert(0, {HERE!r})\n' + code], capture_output=True, text=True)
    there = json.loads(p.stdout) if p.returncode == 0 else None
    c('the seeds: the same identifiers, the same draws in a separate process', there == here, f'{here[:2]} in both')
    guard.PURPOSES['a second purpose'] = 2
    try:
        alts = dict(seed=(SEED + 1, 'directions', 'R4', 16, 'C2a', 1.0, 0), purpose=(SEED, 'a second purpose', 'R4', 16, 'C2a', 1.0, 0),
                    slot=(SEED, 'directions', 'R5', 16, 'C2a', 1.0, 0), N=(SEED, 'directions', 'R4', 24, 'C2a', 1.0, 0),
                    member=(SEED, 'directions', 'R4', 16, 'C3', 1.0, 0), e=(SEED, 'directions', 'R4', 16, 'C2a', 2.0, 0),
                    draw=(SEED, 'directions', 'R4', 16, 'C2a', 1.0, 1))
        changed = {k: guard.member_rng(*v).normal(size=4).tolist() != here for k, v in alts.items()}
    finally:
        del guard.PURPOSES['a second purpose']
    c('the seeds: changing any one identifier changes the draws', all(changed.values()) and list(changed) == list(guard.DRAW_ORDER),
      f"each of {', '.join(changed)}")
    with open(os.path.join(HERE, 'terms', 'm8_20_task_details.md'), encoding='utf-8') as f:
        terms = f.read()
    table = terms.split('## THE MEMBERS', 1)[1].split('\n\n')[2].split('\n')[2:]
    first = [row.split('|')[1].strip() for row in table]
    named = {'C2a, the coherent orbit': 'C2a', 'C2a/R5, the coherent orbit': 'C2a_R5', 'C2b, weight 7/2': 'C2b', 'C3, the octahedron': 'C3',
             'P5, the pentagonal pyramid': 'P5', 'C3R, the C3 ray': 'C3R_R4', 'the hexagon': 'T3_R4'}
    rows = {named[n]: i for i, n in enumerate(first, 1)}
    t = guard.identifiers()
    c("the seeds' identifiers: the members by their rows of § THE MEMBERS, e = round(4 eps)",
      rows == t['members'] and t['e'] == {'0.25': 1, '0.5': 2, '1.0': 4, '2.0': 8} and t['order'] == list(guard.DRAW_ORDER),
      f"rows {t['members']}; e {t['e']}")
    ok, det = refused(guard.member_rng, SEED, 'directions', 'R4', 16, 'C2a', 0.3)
    ok2, _ = refused(guard.member_rng, -1, 'directions', 'R4', 16, 'C2a', 1.0)
    c('the seeds: an amplitude not in the terms, or a negative seed, refused', ok and ok2, det)
    bad = [refused(guard.member_rng, SEED, 'directions', 'R4', 16, 'C2a', 1.0, 1.5), refused(guard.member_rng, SEED, 'directions', 'R4', 16.0, 'C2a', 1.0),
           refused(guard.member_rng, SEED, 'directions', 'R4', 16, 'C2a', 1.0, True)]
    same = guard.member_rng(SEED, 'directions', 'R4', np.int64(16), 'C2a', 1.0, np.int64(0)).normal(size=4).tolist() == here
    c('the seeds: a fractional draw, a float cutoff or a bool draw refused, never truncated; numpy integers drawn as integers',
      all(r[0] for r in bad) and same, f'{bad[0][1]}; {bad[1][1]}')


def test_pin():
    root, q, m = tree()
    git = lambda *a: subprocess.run(['git', '-c', 'user.name=test', '-c', 'user.email=test@example.invalid', '-C', root, *a],
                                    capture_output=True, check=True)
    git('init', '-q')
    git('add', '-A')
    git('commit', '-q', '-m', 'a synthetic tree')
    append(os.path.join(q, 'stray.py'), 'x = 1\n')
    ok1, d1 = refused(pm.pin, q)
    os.remove(os.path.join(q, 'stray.py'))
    append(os.path.join(q, 'score.py'), '\n')
    ok2, d2 = refused(pm.pin, q)
    git('checkout', '-q', '--', os.path.join(QREL, 'score.py'))
    append(os.path.join(m, 'run', 'seeds.py'), '\n')
    ok3, d3 = refused(pm.pin, q)
    git('checkout', '-q', '--', os.path.join(MREL, 'run', 'seeds.py'))
    with open(os.path.join(root, '.git', 'info', 'exclude'), 'a', encoding='utf-8') as f:
        f.write('ignored.py\n')
    append(os.path.join(q, 'ignored.py'), 'x = 1\n')
    ok5, d5 = refused(pm.pin, q)
    os.remove(os.path.join(q, 'ignored.py'))
    os.remove(os.path.join(q, 'score.py'))
    ok6, d6 = refused(pm.pin, q)
    git('checkout', '-q', '--', os.path.join(QREL, 'score.py'))
    git('rm', '-q', '--cached', os.path.join(MREL, 'run', 'seeds.py'))
    git('commit', '-q', '-m', 'the seeds file untracked')
    ok7, d7 = refused(pm.pin, q)
    git('add', os.path.join(MREL, 'run', 'seeds.py'))
    git('commit', '-q', '-m', 'the seeds file tracked again')
    os.symlink('score.py', os.path.join(q, 'link.py'))
    git('add', os.path.join(QREL, 'link.py'))
    git('commit', '-q', '-m', 'a symbolic link')
    ok8, d8 = refused(pm.pin, q)
    git('rm', '-q', os.path.join(QREL, 'link.py'))
    git('commit', '-q', '-m', 'the link removed')
    os.symlink(os.path.relpath(os.path.join(m, 'run'), q), os.path.join(q, 'alias'))
    ok9, d9 = refused(pm.pin, q)
    os.remove(os.path.join(q, 'alias'))
    os.rename(os.path.join(m, 'run', 'seeds.py'), os.path.join(m, 'run', 'seeds.away'))
    ok10, d10 = refused(pm.pin, q)
    os.rename(os.path.join(m, 'run', 'seeds.away'), os.path.join(m, 'run', 'seeds.py'))
    arm = guard.arm(q)
    append(os.path.join(arm, 'controls.py'), '\n')
    ok11, d11 = refused(pm.pin, q)
    git('checkout', '-q', '--', os.path.join(os.path.relpath(arm, root), 'controls.py'))
    append(os.path.join(arm, 'stray.py'), 'x = 1\n')
    ok12, d12 = refused(pm.pin, q)
    os.remove(os.path.join(arm, 'stray.py'))
    green, dg = refused(pm.pin, q)
    ok4, d4 = refused(pm.pin, q)
    c('pin_manifest refuses a file git does not track', ok1 and 'stray.py' in d1, d1)
    c('pin_manifest refuses a changed file of the manifest', ok2 and 'score.py' in d2, d2)
    c("pin_manifest refuses M8.16.1's run/seeds.py changed", ok3 and guard.SEEDS[0] in d3, d3)
    c('pin_manifest refuses an ignored file the manifest takes', ok5 and 'ignored.py' in d5, d5)
    c('pin_manifest refuses a tracked file deleted', ok6 and 'score.py' in d6, d6)
    c("pin_manifest refuses M8.16.1's run/seeds.py untracked at HEAD", ok7 and guard.SEEDS[0] in d7, d7)
    c('pin_manifest refuses a committed symbolic link', ok8 and 'link.py' in d8, d8)
    c('pin_manifest refuses an untracked folder linked into the tree, before descending into it', ok9 and 'alias' in d9, d9)
    c("pin_manifest refuses M8.16.1's run/seeds.py absent, by PermissionError", ok10 and 'run/seeds.py' in d10, d10)
    c("pin_manifest refuses a changed file of the arm, M8.20's prototype/", ok11 and f'{guard.ARM_LABEL}/controls.py' in d11, d11)
    c("pin_manifest refuses a file in the arm's folder git does not track", ok12 and f'{guard.ARM_LABEL}/stray.py' in d12, d12)
    c('pin_manifest: the green parent, a clean checkout', not green and os.path.exists(os.path.join(q, 'MANIFEST_PIN')),
      'pinned, the pin its manifest\'s SHA-256')
    c('pin_manifest refuses a second pin', ok4 and 'written once' in d4, d4)


def test_write():
    root, q, m = tree()
    pm.pin(q, git=False)
    F = wg.write(q, FLOORS, GO, seed=SEED)
    ok, det = refused(wg.write, q, FLOORS, GO, seed=SEED)
    c('write_guard: the green parent, then a second freeze refused', F['seed'] == SEED and ok, det)
    r, q2, m2 = tree()
    pm.pin(q2, git=False)
    ok, det = refused(wg.write, q2, FLOORS, '', seed=SEED)
    c('write_guard refuses: no go', ok and det == 'no go', det)
    append(os.path.join(q2, 'score.py'), '\n')
    ok, det = refused(wg.write, q2, FLOORS, GO, seed=SEED)
    c('write_guard refuses: the manifest differs from MANIFEST_PIN', ok and 'MANIFEST_PIN' in det, det)
    r, q3, m3 = tree(terms=False)
    pm.pin(q3, git=False)
    ok, det = refused(wg.write, q3, FLOORS, GO, seed=SEED)
    c('write_guard refuses: the governing texts not beside the driver', ok and 'not beside the driver' in det, det)
    r, q4, m4 = tree()
    pm.pin(q4, git=False)
    append(os.path.join(m4, 'run', 'out', 'C3.json'))
    ok, det = refused(wg.write, q4, FLOORS, GO, seed=SEED)
    c('write_guard refuses: a stored record not its pin', ok and 'C3.json' in det, det)
    r, q5, m5 = tree()
    pm.pin(q5, git=False)
    floors = json.load(open(FLOORS, encoding='utf-8'))
    del floors['A']['R4/24/strang']
    short = os.path.join(TMP, 'floors_short.json')
    json.dump(floors, open(short, 'w', encoding='utf-8'))
    ok, det = refused(wg.write, q5, short, GO, seed=SEED)
    c("write_guard refuses: a floors file not the reviewed one, before its contents are read", ok and 'not the reviewed' in det, det)
    ok, det = refused(wg.write, q5, short, GO, seed=SEED, expected=sha(short))
    c('write_guard refuses: a ceiling table missing a cutoff (the terms\' test 1 arm), given its own expected SHA-256',
      ok and 'R4/24/strang' in det, det[:120])
    floors = json.load(open(FLOORS, encoding='utf-8'))
    floors['A']['R1/16/strang']['rev'] = 1.0
    changed = os.path.join(TMP, 'floors_changed.json')
    json.dump(floors, open(changed, 'w', encoding='utf-8'))
    valid, _ = refused(wg.floors_and_ceilings, changed, sha(changed))
    ok, det = refused(wg.write, q5, changed, GO, seed=SEED)
    c('write_guard refuses: a valid floors file with one value changed, R1/16/strang rev at 1.0', not valid and ok and 'not the reviewed' in det,
      f'whole by test 1\'s checks, refused by its SHA-256: {det}')
    d32 = re.search(r'(?ms)^## 32\. (.*?)(?=^## \d+\. |\Z)', open(os.path.join(wg.M820, 'DEVLOG.md'), encoding='utf-8').read()).group(1)
    c("the reviewed floors: guard.REVIEWED_FLOORS hashes to the SHA-256 M8.20's DEVLOG.md entry 32 logged",
      sha(os.path.join(HERE, guard.REVIEWED_FLOORS[0])) == guard.REVIEWED_FLOORS[1] and f"wrote `floors.json` `{guard.REVIEWED_FLOORS[1]}`" in d32,
      guard.REVIEWED_FLOORS[0])
    for name in guard.TERMS:
        r, q6, m6 = tree()
        append(os.path.join(q6, name), 'one more line\n')
        pm.pin(q6, git=False)
        ok, det = refused(wg.write, q6, FLOORS, GO, seed=SEED)
        c(f'write_guard refuses: another {name} beside the driver, the manifest pinned over it',
          ok and f'{name}, is not its filed copy' in det, det)
    r, q7, m7 = tree()
    for t in (guard.TERMS[0], f'{guard.FILED_TERMS[0]}/{guard.TERMS[0]}'):
        append(os.path.join(q7, *t.split('/')), 'one more line\n')
    pm.pin(q7, git=False)
    ok, det = refused(wg.write, q7, FLOORS, GO, seed=SEED)
    c("write_guard refuses: M8.20.1's terms and their filed copy changed alike, SHA256SUMS not", ok and 'is not its filed copy' in det, det)
    r, q8, m8 = tree()
    pm.pin(q8, git=False)
    append(os.path.join(m8, 'run', 'FROZEN.json'), '\n')
    ok, det = refused(wg.write, q8, FLOORS, GO, seed=SEED)
    c("write_guard refuses: M8.16.1's run/FROZEN.json not the loader's pin", ok and "loader's pin" in det, det)
    real = ld.duration
    ld.duration = lambda p: real(p) * (1 + 1e-12)
    try:
        ok, det = refused(wg.write, q5, FLOORS, GO, seed=SEED)
    finally:
        ld.duration = real
    c("write_guard refuses: a duration not its rule's value", ok and 'duration' in det, det)
    ok, det = refused(wg.write, q5, FLOORS, GO, seed=-3)
    c('write_guard refuses: a seed that is not a nonnegative integer', ok, det)
    ok, det = refused(wg.write, q5, FLOORS, GO, seed=wg.m820_seed())
    c("write_guard refuses: M8.20's registered seed, given only to be refused (M8.20.1's terms, FROZEN VALUES: WHAT IS NEW)",
      ok and "M8.20's registered seed" in det and not os.path.exists(os.path.join(q5, 'FROZEN.json')), det)
    saved, wg.secrets = wg.secrets, types.SimpleNamespace(randbits=lambda k: 7302222)
    try:
        ok, det = refused(wg.write, q5, FLOORS, GO)
    finally:
        wg.secrets = saved
    dev = wg.development_seeds(q5)
    c("write_guard refuses: a drawn seed that development_seeds.json lists, 7302222 planted as the draw (M8.20.1's terms, "
      "FROZEN VALUES: WHAT IS NEW), while a given one is written, as the green parent above writes SEED",
      ok and 'a development seed' in det and not os.path.exists(os.path.join(q5, 'FROZEN.json')) and {7302222, SEED} <= dev,
      f'{det}; {len(dev)} development seeds listed, SEED among them')
    fake = os.path.join(TMP, 'm8-20-changed')
    os.makedirs(fake)
    for p in ('FROZEN.json', 'FROZEN_PIN'):
        shutil.copy2(os.path.join(wg.M820, p), os.path.join(fake, p))
    append(os.path.join(fake, 'FROZEN.json'), '\n')
    saved, wg.M820 = wg.M820, fake
    try:
        ok, det = refused(wg.write, q5, FLOORS, GO, seed=SEED)
    finally:
        wg.M820 = saved
    c("write_guard refuses: M8.20's FROZEN.json not at its pin, so its seed cannot be held apart",
      ok and "M8.20's FROZEN.json differs from its pin" in det and not os.path.exists(os.path.join(q5, 'FROZEN.json')), det)


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def test_block():
    root, q, m = frozen_tree()
    text = fb.write(q)
    rows = len(guard.manifest(q)[0].splitlines())
    texts = all(f"`{n}`: SHA-256 `{guard.sha256(os.path.join(q, n))}`" in text for n in guard.TERMS)
    arm = sum(line.startswith(f'| `{guard.ARM_LABEL}/') for line in text.splitlines())
    want = sum(line.split('  ', 1)[1].startswith(f'{guard.ARM_LABEL}/') for line in guard.manifest(q)[0].splitlines())
    c('freeze_block: the green parent', f'{rows} files, SHA-256' in text and f'`{SEED}`' in text and '"members"' in text
      and guard.SEEDS[0] in text and texts and arm == want > 0,
      f"{len(text.splitlines())} lines: the {rows} files of the manifest, the arm's {arm} among them, the seed, each "
      "governing text's SHA-256, FROZEN.json in full")
    try:
        fb.write(q)
        again = False
    except FileExistsError:
        again = True
    c('freeze_block refuses a second block', again, 'written once, by exclusive create')
    r, q2, m2 = frozen_tree()
    append(os.path.join(q2, 'FROZEN.json'))
    ok, det = refused(fb.build, q2)
    c('freeze_block refuses an invalid freeze', ok, det)
    inst = [line for line in text.splitlines() if line.startswith('| `m8-16-1/instrument/')]
    c("freeze_block names the instrument's twelve, each with its pin", len(inst) == 12,
      f'{len(inst)} rows, through {fb.INSTRUMENT_PIN}')
    r, q3, m3 = frozen_tree()
    append(os.path.join(m3, 'instrument', 'linear.py'), '\n')
    ok, det = refused(fb.build, q3)
    c('freeze_block refuses an instrument file that differs from its pin', ok and 'linear.py' in det, det)
    r, q4, m4 = frozen_tree()
    append(os.path.join(m4, 'instrument', 'extra.py'), 'x = 1\n')
    ok, det = refused(fb.build, q4)
    c("freeze_block refuses a thirteenth file in the instrument's folder", ok and 'exactly the 12' in det, det)


def main():
    print(f'seed {SEED}; floors {os.path.relpath(FLOORS, HERE)}', flush=True)
    try:
        q, cases = test_frozen()
        test_refusals(q)
        test_under_O(q, cases)
        test_seeds()
        test_pin()
        test_write()
        test_block()
        code = 'import guard\nguard.require_debug()\nprint("proceeded")'
        rc_, out, err = under_O(code)
        c('require_debug refuses under python -O', rc_ != 0 and 'refused under python -O' in err and out == '', err)
    finally:
        shutil.rmtree(TMP)
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
