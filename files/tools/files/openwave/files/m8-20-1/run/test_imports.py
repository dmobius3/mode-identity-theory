#!/usr/bin/env python3
"""Every import (the terms, THE TESTS BEFORE THE FREEZE, test 6; DRIVER_PLAN.md, The tests, 6), as M8.16.1's test 3.

Usage: python3 -I -B test_imports.py

On a temporary tree in the repository's layout, it runs the freeze as test_guard.py does: the manifest pinned, FROZEN.json
written by write_guard.py with a development seed of its own and the go 'test', and the freeze block built by
freeze_block.py. The tree is a copy of this folder with both governing texts beside the driver as filed; the arm in
M8.20's folder, prototype/, which the run imports in place; and the part of M8.16.1's folder the run reads: what its
manifest covers (instrument/, run/ and reference/m815, with its pins), its RECORD.md, from which the loader reads the
stored records' pins, and the seven members' stored records. Each entry is then loaded in a fresh python3 -I -B process
on the copy: driver.py, write_guard.py and freeze_block.py, imported; and the seeds, M8.16.1's run/seeds.py, loaded as
the member path loads them, by member.seeds_module, which runs the checked bytes as a module of their own and is the
run's only load of them. Nothing is solved or evolved.

Claims, derived before the run:
  1. Each entry loads only module files of the copy that are in the manifest and named in the block with their SHA-256,
     equal to the file's: this folder's files under their own paths; the arm's under m8-20/prototype/<name>; M8.16.1's
     run/seeds.py under m8-16-1/run/seeds.py; and M8.16.1's instrument, which the manifest holds through
     m8-20/prototype/INSTRUMENT.sha256, in the block's table of the instrument under m8-16-1/instrument/<name>.
  2. The seeds: the member path loads M8.16.1's run/seeds.py, its bytes equal to the manifest's line, to its row in the
     block and to the line M8.16.1's own manifest gives it.
  3. The terms' list: the arm's timearm.py, fftcubic.py, pin.py and controls.py are each loaded by an entry and named in
     the block under m8-20/prototype/, and the block names the instrument's twelve, each equal to INSTRUMENT.sha256 and
     to its file.
Arms, each of which must turn its claim red:
  A1. a module loaded from outside the manifest, dev/runs/extra.py, which the manifest sets aside, imported by a copy of
      write_guard.py: claim 1 names it.
  A2. the block with run/seeds.py's row dropped: claim 2.
  A3. the block with one of the instrument's rows dropped: claim 3.
A1 is DRIVER_PLAN.md's; A2 and A3 give the other claims an arm.

driver.py is the driver's piece (DRIVER_PLAN.md item 10). Until it is built, its entry is named absent, and the test
exits 2 with no failure, not 0, since it is incomplete.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402  (puts the arm, M8.20's prototype/, and through its pin M8.16.1's instrument, on the path)
import loader as ld  # noqa: E402
import pin_manifest as pm  # noqa: E402
import write_guard as wg  # noqa: E402
import freeze_block as fb  # noqa: E402
from instrument import devtools  # noqa: E402  (M8.16.1's)

TEXTS = [os.path.join(HERE, 'terms', n) for n in guard.TERMS]      # the governing texts' filed copies
FLOORS = os.path.join(HERE, *guard.REVIEWED_FLOORS[0].split('/'))   # the reviewed dry run's floors
SEED = 7301515                  # a development seed, used by no other run
QREL = 'files/tools/files/openwave/files/m8-20-1/run'
AREL = os.path.normpath(os.path.join(QREL, guard.ARM_REL)).replace(os.sep, '/')   # the arm, M8.20's prototype/
MREL = 'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1'
ENTRIES = (('driver.py', 'import driver'), ('write_guard.py', 'import write_guard'), ('freeze_block.py', 'import freeze_block'),
           ('the seeds', 'import member\n_m = member.seeds_module()\nEXTRA = [_m.__file__]'))
NAMED = tuple(f'{guard.ARM_LABEL}/{n}' for n in ('timearm.py', 'fftcubic.py', 'pin.py', 'controls.py'))
out = []


def say(s=''):
    print(s, flush=True)
    out.append(s)


def tree():
    """(root, the folder, M8.16.1's folder) of a temporary tree in the repository's layout, the arm in M8.20's
    folder."""
    root = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    q, m = os.path.join(root, QREL), os.path.join(root, MREL)
    skip = lambda d, names: [n for n in names if n in ('__pycache__', '.DS_Store')  # noqa: E731
                             or os.path.relpath(os.path.join(d, n), HERE).replace(os.sep, '/') in guard.ASIDE_DIRS + guard.ASIDE_FILES]
    shutil.copytree(HERE, q, ignore=skip)
    shutil.copytree(guard.arm(HERE), guard.arm(q), ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
    mskip = lambda d, names: [n for n in names if n in ('__pycache__', '.DS_Store')  # noqa: E731
                              or os.path.relpath(os.path.join(d, n), ld.M8161).replace(os.sep, '/') in devtools.OUTPUT_DIRS]
    for d in devtools.MANIFEST_DIRS:
        shutil.copytree(os.path.join(ld.M8161, d), os.path.join(m, d), ignore=mskip)
    shutil.copy2(os.path.join(ld.M8161, 'RECORD.md'), os.path.join(m, 'RECORD.md'))
    os.makedirs(os.path.join(m, 'run', 'out'))
    for s in ld.MEMBERS:
        shutil.copy2(os.path.join(ld.M8161, 'run', 'out', f'{s}.json'), os.path.join(m, 'run', 'out', f'{s}.json'))
    for name, path in zip(guard.TERMS, TEXTS):
        shutil.copy2(path, os.path.join(q, name))
    return root, q, m


def loaded(root, q, code):
    """The module files under root that a fresh python3 -I -B process loads running code, relative to root, with any
    module the code names in EXTRA, as the seeds' module, which runs outside sys.modules."""
    probe = (f"import os, sys, json\nsys.path.insert(0, {q!r})\n{code}\n"
             f"r = os.path.realpath({root!r}) + os.sep\n"
             "fs = {os.path.realpath(m.__file__) for m in list(sys.modules.values()) if getattr(m, '__file__', None)}\n"
             "fs |= {os.path.realpath(x) for x in globals().get('EXTRA', [])}\n"
             "print(json.dumps(sorted(os.path.relpath(f, r) for f in fs if f.startswith(r))))")
    p = subprocess.run([sys.executable, '-I', '-B', '-c', probe], capture_output=True, text=True, cwd=root)
    if p.returncode:
        raise RuntimeError(p.stderr.strip()[-600:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def label(rel):
    """A loaded file's name as the manifest and the block name it."""
    rel = rel.replace(os.sep, '/')
    if rel.startswith(AREL + '/'):
        return f'{guard.ARM_LABEL}/' + rel[len(AREL) + 1:]
    if rel.startswith(QREL + '/'):
        return rel[len(QREL) + 1:]
    if rel.startswith(MREL + '/'):
        return 'm8-16-1/' + rel[len(MREL) + 1:]
    return rel


def tables(block):
    """The block's two tables of files: the manifest's and the instrument's, each {name: SHA-256}."""
    secs = {}
    for part in block.split('\n## ')[1:]:
        secs[part.split('\n', 1)[0]] = dict(re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$', part, re.M))
    return secs.get('The manifest', {}), secs.get('The instrument', {})


def claim1(root, q, block, loads):
    man = {path: h for h, path in (line.split('  ', 1) for line in guard.manifest(q)[0].splitlines())}
    mtab, itab = tables(block)
    bad = []
    for name, files in loads.items():
        for rel in files:
            lab, live = label(rel), guard.sha256(os.path.join(root, rel))
            if lab.startswith('m8-16-1/instrument/'):
                if itab.get(lab) != live:
                    bad.append(f"{name}: {lab} is not named in the block's table of the instrument with its SHA-256")
            elif man.get(lab) != live:
                bad.append(f'{name}: {lab} is not in the manifest')
            elif mtab.get(lab) != live:
                bad.append(f'{name}: {lab} is not named in the block with its SHA-256')
    return bad


def claim2(q, m, block, loads):
    lab = guard.SEEDS[0]
    mtab, _ = tables(block)
    live = guard.sha256(os.path.join(m, guard.SEEDS[1]))
    mine = dict(line.split('  ', 1)[::-1] for line in guard.manifest(q)[0].strip().split('\n')).get(lab)
    theirs = dict(line.split('  ', 1)[::-1] for line in devtools.manifest(m)[0].strip().split('\n')).get('run/seeds.py')
    bad = [] if lab in {label(r) for r in loads.get('the seeds', [])} else ['the member path did not load run/seeds.py']
    if not live == mine == mtab.get(lab) == theirs:
        bad.append(f"run/seeds.py: its bytes {live[:12]}, the manifest's line {str(mine)[:12]}, the block's row "
                   f"{str(mtab.get(lab))[:12]}, M8.16.1's manifest line {str(theirs)[:12]}")
    return bad


def claim3(q, m, block, loads):
    mtab, itab = tables(block)
    every = {label(r) for files in loads.values() for r in files}
    bad = [f'{n} is loaded by no entry' for n in NAMED if n not in every]
    bad += [f'{n} is not named in the block' for n in NAMED if n not in mtab]
    with open(os.path.join(guard.arm(q), fb.INSTRUMENT_PIN.rsplit('/', 1)[1]), encoding='utf-8') as f:
        pinned = {f'm8-16-1/instrument/{os.path.basename(rel.strip())}': h for h, rel in (line.split(None, 1) for line in f if line.strip())}
    if len(pinned) != 12 or itab != pinned:
        bad.append(f"the block's table of the instrument, {len(itab)} rows, is not INSTRUMENT.sha256's {len(pinned)}")
    bad += [f'{lab} differs from its pin' for lab, h in pinned.items()
            if guard.sha256(os.path.join(m, 'instrument', lab.rsplit('/', 1)[1])) != h]
    return bad


def main():
    guard.require_debug()
    say("Every import (DRIVER_PLAN.md, test 6), on a temporary tree in the repository's layout; nothing solved.")
    root, q, m = tree()
    try:
        mpin = open(os.path.join(m, 'run', 'MANIFEST_PIN'), encoding='utf-8').read().strip()
        say(f"   M8.16.1's manifest on the copy hashes to its MANIFEST_PIN: {devtools.manifest(m)[1] == mpin}")
        pm.pin(q, git=False)
        wg.write(q, FLOORS, 'test', seed=SEED)
        block = fb.build(q)
        mtab, itab = tables(block)
        say(f"   the freeze on the copy: the manifest pinned, FROZEN.json written with seed {SEED}, the block built: "
            f"{len(mtab)} files in its manifest, {len(itab)} in its table of the instrument")
        loads, absent = {}, []
        for name, code in ENTRIES:
            if name.endswith('.py') and not os.path.exists(os.path.join(q, name)):
                absent.append(name)
                continue
            loads[name] = loaded(root, q, code)
        b1 = claim1(root, q, block, loads)
        say(f"1. {'PASS' if not b1 else 'FAIL'}: {', '.join(loads)} load only files in the manifest, each named in the block "
            f"with its SHA-256" + ''.join(f'\n      {b}' for b in b1))
        for name, files in loads.items():
            labs = [label(r) for r in files]
            inst = [x for x in labs if x.startswith('m8-16-1/instrument/')]
            say(f"      {name}: {len(labs)} files, {len(inst)} of the instrument's: "
                + ', '.join(x for x in labs if not x.startswith('m8-16-1/instrument/')))
        if absent:
            say(f"      absent: {', '.join(absent)}, the driver's piece (DRIVER_PLAN.md item 10): the test is incomplete")
        b2 = claim2(q, m, block, loads)
        say(f"2. {'PASS' if not b2 else 'FAIL'}: the member path loads M8.16.1's run/seeds.py, equal to the manifest's line, "
            f"its row in the block and M8.16.1's own manifest line" + ''.join(f'\n      {b}' for b in b2))
        b3 = claim3(q, m, block, loads)
        say(f"3. {'PASS' if not b3 else 'FAIL'}: {', '.join(n.rsplit('/', 1)[1] for n in NAMED)} loaded and named; the instrument's "
            f"twelve in the block, each its pin and its file" + ''.join(f'\n      {b}' for b in b3))

        say('arms, each of which must turn its claim red:')
        os.makedirs(os.path.join(q, 'dev', 'runs'), exist_ok=True)
        with open(os.path.join(q, 'dev', 'runs', 'extra.py'), 'w', encoding='utf-8') as f:
            f.write('VALUE = 1\n')
        src = open(os.path.join(q, 'write_guard.py'), encoding='utf-8').read()
        anchor = 'import dry  # noqa: E402\n'
        if src.count(anchor) != 1:
            raise SystemExit('the A1 anchor moved')
        with open(os.path.join(q, 'write_guard_a1.py'), 'w', encoding='utf-8') as f:
            f.write(src.replace(anchor, anchor + "sys.path.insert(0, os.path.join(HERE, 'dev', 'runs'))\nimport extra  # noqa: E402\n", 1))
        a1 = [b for b in claim1(root, q, block, {'write_guard_a1': loaded(root, q, 'import write_guard_a1')})
              if 'dev/runs/extra.py is not in the manifest' in b]
        os.remove(os.path.join(q, 'write_guard_a1.py'))
        say(f"   A1. dev/runs/extra.py imported by a copy of write_guard.py: {'RED' if a1 else 'GREEN'}, {a1[:1]}")
        cut = '\n'.join(line for line in block.splitlines() if not line.startswith(f'| `{guard.SEEDS[0]}` |'))
        a2 = bool(claim2(q, m, cut, loads))
        say(f"   A2. the block without {guard.SEEDS[0]}'s row: {'RED' if a2 else 'GREEN'}")
        drop = sorted(itab)[0]
        cut3 = '\n'.join(line for line in block.splitlines() if not line.startswith(f'| `{drop}` |'))
        a3 = bool(claim3(q, m, cut3, loads))
        say(f"   A3. the block without {drop}'s row: {'RED' if a3 else 'GREEN'}")
    finally:
        shutil.rmtree(root, ignore_errors=True)
    n = bool(b1) + bool(b2) + bool(b3) + (not a1) + (not a2) + (not a3)
    say(f'{n} failed' + (f"; incomplete: {', '.join(absent)} absent" if absent else ''))
    if n:
        raise SystemExit(1)
    if absent:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
