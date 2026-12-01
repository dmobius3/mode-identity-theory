#!/usr/bin/env python3
"""The freeze's frozen values, written once after the maintainer's go (the terms, THE FREEZE; DRIVER_PLAN.md items 8 and
9), after M8.16.1's run/write_guard.py.

Usage: python3 -I -B write_guard.py FLOORS_JSON GO_LINK

Before it runs, the filed terms are beside the driver as m8_20_task_details.md, byte for byte, and MANIFEST_PIN holds
the manifest's SHA-256 (pin_manifest.py). FLOORS_JSON is the dry run's floors, reviewed before the go (the terms' test
1). It refuses:
- if FROZEN.json or FROZEN_PIN exists, or no go is given;
- if the manifest differs from MANIFEST_PIN, or the terms are not beside the driver;
- unless each stored record matches its pin (loader.PINS), read from M8.16.1's folder in the tree;
- unless each read's duration is step 7's rule's value, loader.duration's and the rule's again recomputed from the
  record's JSON apart from the loader;
- unless the floors are whole and their ceilings theirs (dry.check_floors and dry.check_ceilings, at qcontrols.QREG).
Then it draws the registered seed, a nonnegative 63-bit integer from the operating system's randomness, and writes
FROZEN.json and, after it, FROZEN_PIN, its SHA-256, each by exclusive create.

FROZEN.json holds:
- values: every item of the terms' FROZEN VALUES the code reads, each from the code that holds it (frozen_values), with
  the admission's two readings of the gap in the terms;
- members: the 41 reads, each with its member, slot, cutoff and amplitude, M8.16.1's frozen points up to it, its stored
  record, its duration and its directions' count k;
- records: the members' stored records' SHA-256; and m8161: M8.16.1's FROZEN.json and run/seeds.py, by SHA-256;
- floors and ceilings: the dry run's, with the floors file's SHA-256;
- seed and identifiers: the registered seed, and the table every member's draw is made by (guard.identifiers);
- terms_sha256, manifest_sha256, go, environment and written.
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
    """Every item of the terms' FROZEN VALUES that the code reads, each from the code that holds it. test_constants.py
    checks each against the terms and the code."""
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
        admission=dict(axis=score.FLOOR_TENTH, mirror=1.0))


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


def floors_and_ceilings(path):
    with open(path, encoding='utf-8') as f:
        floors = json.load(f)
    table = dry.ceilings(floors)
    try:
        dry.check_ceilings(table, floors, qc.QREG)
    except dry.Refused as e:
        raise PermissionError(f'the dry run\'s floors or ceilings: {e}')
    return floors, table


def environment():
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, platform=platform.platform(),
                machine=platform.machine())


def write(root, floors_path, go, seed=None):
    """The freeze's FROZEN.json and FROZEN_PIN in the tree at root. seed: drawn here unless a test gives one."""
    for p in ('FROZEN.json', 'FROZEN_PIN'):
        if os.path.exists(os.path.join(root, p)):
            raise PermissionError(f'{p} exists: the freeze is written once')
    if not go:
        raise PermissionError('no go')
    _, msha = guard.manifest(root)
    mpin = os.path.join(root, 'MANIFEST_PIN')
    if not os.path.exists(mpin) or open(mpin, encoding='utf-8').read().strip() != msha:
        raise PermissionError('the manifest differs from MANIFEST_PIN')
    terms = os.path.join(root, guard.TERMS)
    if not os.path.exists(terms):
        raise PermissionError('the filed terms are not beside the driver')
    recs = records(root)
    mems = members(root)
    floors, table = floors_and_ceilings(floors_path)
    seed = secrets.randbits(63) if seed is None else seed
    guard.require_seed(seed, False)
    m8 = guard.m8161(root)
    F = dict(values=frozen_values(), members=mems, records=recs,
             m8161=dict(frozen_sha256=guard.sha256(os.path.join(m8, 'run', 'FROZEN.json')),
                        seeds_sha256=guard.sha256(os.path.join(m8, guard.SEEDS[1]))),
             floors=floors, ceilings=table, floors_sha256=guard.sha256(floors_path),
             seed=seed, identifiers=guard.identifiers(),
             terms_sha256=guard.sha256(terms), manifest_sha256=msha, go=go, environment=environment(),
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
