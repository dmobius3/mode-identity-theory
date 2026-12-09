#!/usr/bin/env python3
"""The freeze's frozen values, written once after the maintainer's go (the terms, THE FREEZE; DRIVER_PLAN.md items 8 and
9), after M8.16.1's run/write_guard.py.

Usage: python3 -I -B write_guard.py FLOORS_JSON GO_LINK

Before it runs, the governing texts are beside the driver as guard.TERMS names them, byte for byte, and MANIFEST_PIN
holds the manifest's SHA-256 (pin_manifest.py). FLOORS_JSON is the dry run's floors, reviewed before the go (the terms'
test 1). GO_LINK is the maintainer's go for these terms and this manifest. The code checks only that one is given; the
operator gives the maintainer's own, and the freeze block's PR precedes the registered run.

Each input is held to the one reviewed, by a SHA-256 the manifest holds, never by hashing the input itself. It refuses:
- if FROZEN.json or FROZEN_PIN exists, or no go is given;
- if the manifest differs from MANIFEST_PIN;
- unless each governing text beside the driver is its filed copy in terms/, byte for byte, and hashes to its line in
  terms/SHA256SUMS;
- unless M8.16.1's run/FROZEN.json is the loader's pin, from its RECORD.md and FROZEN_PIN;
- unless each stored record matches its pin (loader.PINS), read from M8.16.1's folder in the tree;
- unless each read's duration is step 7's rule's value, loader.duration's and the rule's again recomputed from the
  record's JSON apart from the loader;
- unless the floors file's bytes hash to the reviewed dry run's, guard.REVIEWED_FLOORS, checked before anything in them
  is read; then unless the floors are whole and their ceilings theirs (dry.check_floors and dry.check_ceilings, at
  qcontrols.QREG). The same bytes are parsed and recorded.
Then it draws the registered seed, a nonnegative 63-bit integer from the operating system's randomness, refused if it is
M8.20's registered seed, read from M8.20's FROZEN.json held to its FROZEN_PIN, so that this task's is its own, and
refused if it is a development seed, one that development_seeds.json lists, a file the manifest holds; and it writes
FROZEN.json and, after it, FROZEN_PIN, its SHA-256, each by exclusive create. A seed a test gives is not drawn, and is
refused only if it is M8.20's: the tests give development seeds of their own.

FROZEN.json holds:
- values: every item of the governing texts' FROZEN VALUES the code reads, each from the code that holds it
  (frozen_values), the class line and the mirror among them;
- members: the 41 reads, each with its member, slot, cutoff and amplitude, M8.16.1's frozen points up to it, its stored
  record, its duration and its directions' count k;
- records: the members' stored records' SHA-256; and m8161: M8.16.1's FROZEN.json and run/seeds.py, by SHA-256;
- floors and ceilings: the dry run's, with the floors file's SHA-256;
- seed and identifiers: the registered seed, and the table every member's draw is made by (guard.identifiers);
- terms_sha256, each governing text's SHA-256 by its name, and manifest_sha256, go, environment and written.
The functions take a root, so the guard's tests run them on temporary trees."""
import datetime
import hashlib
import json
import math
import os
import platform
import secrets
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
M820 = os.path.normpath(os.path.join(HERE, '..', '..', 'm8-20'))   # M8.20's folder, whose registered seed is not this task's
sys.path.insert(0, HERE)
import guard  # noqa: E402  (the prototype and the pinned instrument on the path)
import loader as ld  # noqa: E402
import readcore as rc  # noqa: E402
import score  # noqa: E402
import member as mb  # noqa: E402
import qcontrols as qc  # noqa: E402
import dry  # noqa: E402

import numpy as np  # noqa: E402
import scipy  # noqa: E402


def frozen_values():
    """Every item of the governing texts' FROZEN VALUES that the code reads, each from the code that holds it: M8.20's,
    and the class line and the mirror that M8.20.1's terms add. test_constants.py checks each against the texts and the
    code."""
    R = qc.QREG
    return dict(
        tolerance=dict(b_g=rc.tolerance(1.0), floor_tenth=score.FLOOR_TENTH),
        ladder=list(score.LADDER), window=score.WINDOW, ratio=list(score.RATIO), ten_floors=score.TEN_FLOORS,
        no_ladder_factor=score.NO_LADDER_FACTOR,
        perturbation=dict(delta=mb.DELTA, k=sorted({max(g['size'] for g in ld.load(*r).groups) for r in ld.reads()})),
        read=dict(slow_circle=rc.SLOW_RADIUS, rank_cutoff=rc.RANK_REL, mode_fraction=rc.MODE_FRACTION, floor_share=rc.FLOOR_SHARE),
        fft_tolerance=R['cubic_tol'], ceilings=dict(base=qc.CEILING_BASE, floors=qc.CEILING_FLOORS),
        drift=dict(oscillation=R['drift'], allowance=R['drift_allowance'], floors=R['floor']),
        control1_snapshots=['first', 'middle', 'last'],
        agreement=mb.HOLD_REL,
        rigid=dict(point=qc.RIGID_POINT, cutoffs=list(qc.RIGID_CUTOFFS), relative=qc.CONTROL6_REL,
                   development=list(qc.DEV_POINTS)),
        admission=dict(class_line=rc.CLASS_LINE, mirror=1.0))


def raw_duration(record, N, eps, stem=''):
    """Step 7's rule again, from a record's JSON as read from the tree, apart from the loader."""
    cut = record['cutoffs'][str(N)]
    keys = [k for k in cut['points'] if abs(float(k) - eps) < 1e-9]
    if len(keys) != 1:
        raise PermissionError(f'{stem} at N = {N}: no single stored point at eps = {eps}')
    slow = [(complex(*g['c']), g['cls']) for g in cut['points'][keys[0]]['groups'] if abs(complex(*g['c'])) < rc.SLOW_RADIUS]
    im = [abs(c.imag) for c, cls in slow if cls == 'imag']
    re_ = [abs(c.real) for c, cls in slow if cls in ('real', 'complex')]
    return max(([2 * math.pi / min(im)] if im else []) + ([3 / min(re_)] if re_ else []))


def members(root):
    """The 41 reads, each refused unless its duration is its rule's value both ways."""
    out, raw = [], {}
    for stem, N, eps in ld.reads():
        if stem not in raw:
            with open(os.path.join(guard.m8161(root), 'run', 'out', f'{stem}.json'), encoding='utf-8') as f:
                raw[stem] = json.load(f)
        case = ld.FROZEN['cases'][ld.CASES[stem]]
        pts = [p['eps'] for p in case['points']]
        p = ld.load(stem, N, eps)
        T = ld.duration(p)
        if T != raw_duration(raw[stem], N, eps, stem):
            raise PermissionError(f'{stem} at N = {N}, eps = {eps:g}: the duration {T!r} is not its rule\'s value')
        out.append(dict(member=stem, case=ld.CASES[stem], slot=case['slot'], N=N, eps=eps, points=pts[:pts.index(eps) + 1],
                        record=f'run/out/{stem}.json', duration=T, k=max(g['size'] for g in p.groups)))
    return out


def records(root):
    """Each member's stored record, read from M8.16.1's folder in the tree, refused unless it matches its pin."""
    out = {}
    for stem in ld.MEMBERS:
        rel = f'run/out/{stem}.json'
        h = guard.sha256(os.path.join(guard.m8161(root), rel))
        if h != ld.PINS[rel]:
            raise PermissionError(f'the stored record {rel} differs from its pin')
        out[rel] = h
    return out


def floors_and_ceilings(path, expected=None):
    """The dry run's floors at path, refused unless their bytes hash to the reviewed dry run's, guard.REVIEWED_FLOORS,
    before anything in them is read; then held whole, with their ceilings, by test 1's checks at QREG. A test may give an
    expected SHA-256 of its own; the command line cannot. Returns the floors, their ceilings and the SHA-256 of the bytes
    parsed."""
    with open(path, 'rb') as f:
        data = f.read()
    h = hashlib.sha256(data).hexdigest()
    if h != (guard.REVIEWED_FLOORS[1] if expected is None else expected):
        raise PermissionError(f"the floors file is not the reviewed dry run's: its SHA-256 is {h}")
    floors = json.loads(data.decode('utf-8'))
    table = dry.ceilings(floors)
    try:
        dry.check_ceilings(table, floors, qc.QREG)
    except dry.Refused as e:
        raise PermissionError(f'the dry run\'s floors or ceilings: {e}')
    return floors, table, h


def filed_terms(root):
    """The governing texts beside the driver, {name: bytes}, refused unless each is its filed copy in terms/, byte for
    byte, and hashes to its line in terms/SHA256SUMS."""
    folder, sums = (os.path.join(root, *p.split('/')) for p in guard.FILED_TERMS)
    with open(sums, encoding='utf-8') as f:
        lines = dict(line.split('  ', 1)[::-1] for line in f.read().strip().split('\n'))
    out = {}
    for name in guard.TERMS:
        beside = os.path.join(root, name)
        if not os.path.exists(beside):
            raise PermissionError(f'the governing text {name} is not beside the driver')
        with open(beside, 'rb') as f:
            data = f.read()
        with open(os.path.join(folder, name), 'rb') as f:
            filed = f.read()
        if data != filed or hashlib.sha256(data).hexdigest() != lines.get(name):
            raise PermissionError(f'the governing text beside the driver, {name}, is not its filed copy in terms/')
        out[name] = data
    return out


def m820_seed():
    """M8.20's registered seed, from its FROZEN.json in its folder, held to its FROZEN_PIN first."""
    with open(os.path.join(M820, 'FROZEN.json'), 'rb') as f:
        raw = f.read()
    with open(os.path.join(M820, 'FROZEN_PIN'), encoding='utf-8') as f:
        if hashlib.sha256(raw).hexdigest() != f.read().strip():
            raise PermissionError("M8.20's FROZEN.json differs from its pin, so its seed cannot be held apart")
    return json.loads(raw.decode('utf-8'))['seed']


def development_seeds(root):
    """The development seeds, from development_seeds.json in the tree at root, a file the manifest holds: every seed that
    M8.20's folder, its prototype's among them, and M8.20.1's document as a development seed, by folder. Refused unless
    each is a nonnegative integer."""
    with open(os.path.join(root, 'development_seeds.json'), encoding='utf-8') as f:
        listed = json.load(f)['seeds']
    seeds = [s for folder in listed.values() for s in folder]
    if not seeds or not all(type(s) is int and s >= 0 for s in seeds):
        raise PermissionError('development_seeds.json lists a seed that is not a nonnegative integer')
    return set(seeds)


def environment():
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, platform=platform.platform(),
                machine=platform.machine())


def write(root, floors_path, go, seed=None, expected=None):
    """The freeze's FROZEN.json and FROZEN_PIN in the tree at root. seed: drawn here unless a test gives one, a drawn
    seed refused if development_seeds.json lists it; expected: the floors' SHA-256, the reviewed dry run's unless a test
    gives its own."""
    for p in ('FROZEN.json', 'FROZEN_PIN'):
        if os.path.exists(os.path.join(root, p)):
            raise PermissionError(f'{p} exists: the freeze is written once')
    if not go:
        raise PermissionError('no go')
    _, msha = guard.manifest(root)
    mpin = os.path.join(root, 'MANIFEST_PIN')
    if not os.path.exists(mpin) or open(mpin, encoding='utf-8').read().strip() != msha:
        raise PermissionError('the manifest differs from MANIFEST_PIN')
    terms = filed_terms(root)
    m8 = guard.m8161(root)
    frozen_sha = guard.sha256(os.path.join(m8, 'run', 'FROZEN.json'))
    if frozen_sha != ld.PINS['run/FROZEN.json']:
        raise PermissionError("M8.16.1's run/FROZEN.json is not the loader's pin")
    recs = records(root)
    mems = members(root)
    floors, table, floors_sha = floors_and_ceilings(floors_path, expected)
    development, drawn = development_seeds(root), seed is None
    seed = secrets.randbits(63) if seed is None else seed
    guard.require_seed(seed, False)
    if seed == m820_seed():
        raise PermissionError("the seed is M8.20's registered seed: M8.20.1's registered seed is its own")
    if drawn and seed in development:
        raise PermissionError('the drawn seed is a development seed, which development_seeds.json lists')
    F = dict(values=frozen_values(), members=mems, records=recs,
             m8161=dict(frozen_sha256=frozen_sha, seeds_sha256=guard.sha256(os.path.join(m8, guard.SEEDS[1]))),
             floors=floors, ceilings=table, floors_sha256=floors_sha,
             seed=seed, identifiers=guard.identifiers(),
             terms_sha256={name: hashlib.sha256(data).hexdigest() for name, data in terms.items()}, manifest_sha256=msha, go=go, environment=environment(),
             written=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    text = json.dumps(F, indent=1) + '\n'
    with open(os.path.join(root, 'FROZEN.json'), 'x', encoding='utf-8') as f:
        f.write(text)
    with open(os.path.join(root, 'FROZEN_PIN'), 'x', encoding='utf-8') as f:
        f.write(hashlib.sha256(text.encode('utf-8')).hexdigest() + '\n')
    return F


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    write(HERE, sys.argv[1], sys.argv[2])
    print('FROZEN.json written; pin', open(os.path.join(HERE, 'FROZEN_PIN'), encoding='utf-8').read().strip())
