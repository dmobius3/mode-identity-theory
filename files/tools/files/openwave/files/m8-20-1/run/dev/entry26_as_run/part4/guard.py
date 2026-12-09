"""The guard (the terms, THE FREEZE, THE GUARD AND THE RUN; DRIVER_PLAN.md items 7 and 8): the freeze's checks, as
M8.16.1's devtools.frozen makes them; the terms' four refusals and two for the seeds; and the scheme every member's draw
follows. Development code until the freeze.

The freeze, in this folder (DRIVER_PLAN.md item 9): MANIFEST_PIN, the manifest's SHA-256, written by pin_manifest.py
before the go; FROZEN.json and FROZEN_PIN, its SHA-256, written by write_guard.py after it; FREEZE_BLOCK.md, written by
freeze_block.py; and the two governing texts beside the driver, byte for byte: M8.20.1's terms, m8_20_1_task_details.md,
and M8.20's, m8_20_task_details.md, which they inherit (M8.20.1's terms, THE FREEZE, THE GUARD AND THE RUN: WHAT
CHANGES).

The manifest is every file in this folder but those set aside, with M8.16.1's run/seeds.py, from which the members'
seeds come (the terms' test 6), its line labelled m8-16-1/run/seeds.py, and the arm's files, which this folder imports
in place from M8.20's prototype/, unchanged, each line labelled m8-20/prototype/<file> (M8.20.1's terms, THE INSTRUMENT
AND THE ARM: WHAT CHANGES). Set aside:
- the run's record/ and the development outputs dev/runs/, which are written after the pin;
- MANIFEST_PIN, FROZEN.json, FROZEN_PIN and FREEZE_BLOCK.md, since a manifest cannot hold its own pin, and the block,
  written after the pins, holds the manifest;
- DEVLOG.md and README.md, the folder's log and page, which grow during the run and after it;
- caches, compiled files and .DS_Store, here and in the arm's folder.

The freeze's inputs are held to the ones reviewed, each by a SHA-256 committed in the manifest, never by hashing the
input itself (write_guard.py): the dry run's floors, REVIEWED_FLOORS, the file this folder's test 1 wrote, byte for
byte the one M8.20's DEVLOG.md entry 32 logged and entry 34 reviewed; and the governing texts beside the driver, each
of which must be its filed copy in terms/, byte for byte, at its line in terms/SHA256SUMS.

Every refusal raises PermissionError, never an assert, so each holds under python -O; require_debug, which the driver
calls first, refuses to run under -O at all, as M8.16.1's devtools.require does, since -O removes the asserts the other
code keeps."""
import hashlib
import json
import numbers
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARM_REL = os.path.join('..', '..', 'm8-20', 'prototype')   # the arm, M8.20's prototype/ at MIT d14d06be, in M8.20's folder
for _p in (os.path.normpath(os.path.join(HERE, ARM_REL)), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import controls as ct  # noqa: E402  (the prototype's slot identifiers, SID, as its controls draw by them)
import loader as ld  # noqa: E402  (the terms' members and reads, and the stored records' pins)

RUN_ROOT = HERE              # the tree the guard reads; the tests point it at a temporary copy
M8161_REL = os.path.join('..', '..', '..', '..', '..', '..', 'framework', 'files', 'working', 'files', 'scripts', 'soft-slot-dynamics-m8-16-1')
SEEDS = ('m8-16-1/run/seeds.py', os.path.join('run', 'seeds.py'))   # its manifest label, and its path in M8.16.1's folder
ARM_LABEL = 'm8-20/prototype'                                       # the arm's files' label in the manifest
ASIDE_DIRS = ('record', 'dev/runs')
ASIDE_FILES = ('MANIFEST_PIN', 'FROZEN.json', 'FROZEN_PIN', 'FREEZE_BLOCK.md', 'DEVLOG.md', 'README.md')
TERMS = ('m8_20_1_task_details.md', 'm8_20_task_details.md')        # the governing texts beside the driver
FILED_TERMS = ('terms', 'terms/SHA256SUMS')                          # their filed copies' folder, and their lines
REVIEWED_FLOORS = ('../../m8-20/dev/runs/20261129T150829Z/floors.json',   # the dry run's floors, M8.20's entries 32 and 34
                   '8fdc8d24a1f0fdc270e191964a26cb725ae9660b8d9af339e47096bf5b9691f0')
BOOTSTRAP = (('C3', 16, 2.0), ('T3_R4', 16, 1.0))   # the two unmutated reads the registered arms follow (item 7)
PURPOSES = {'directions': 1}                         # what a member's draw is for
MEMBER_ROWS = {stem: i for i, stem in enumerate(ld.MEMBERS, 1)}   # § THE MEMBERS, row by row
E_IDS = {0.25: 1, 0.5: 2, 1.0: 4, 2.0: 8}            # e = round(4 eps)
DRAW_ORDER = ('seed', 'purpose', 'slot', 'N', 'member', 'e', 'draw')


def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def m8161(root=None):
    return os.path.normpath(os.path.join(RUN_ROOT if root is None else root, M8161_REL))


def arm(root=None):
    """The arm's folder beside this one in the tree at root: M8.20's prototype/, the arm at MIT d14d06be."""
    return os.path.normpath(os.path.join(RUN_ROOT if root is None else root, ARM_REL))


def arm_aside(rel):
    """Whether the manifest sets aside the arm's file at rel, a path relative to the arm's folder: under a __pycache__
    folder, a compiled file or .DS_Store, as M8.20's manifest set them aside there."""
    parts = rel.split('/')
    return '__pycache__' in parts[:-1] or parts[-1].endswith('.pyc') or parts[-1] == '.DS_Store'


def aside(rel):
    """Whether the manifest sets aside the file at rel, a path relative to this folder with '/' between its parts: in
    record/ or dev/runs/, or under a __pycache__ folder; one of ASIDE_FILES; or a compiled file or .DS_Store. One rule,
    for guard.manifest and pin_manifest.unclean alike."""
    parts = rel.split('/')
    return (any('/'.join(parts[:i]) in ASIDE_DIRS for i in range(1, len(parts))) or '__pycache__' in parts[:-1]
            or rel in ASIDE_FILES or parts[-1].endswith('.pyc') or parts[-1] == '.DS_Store')


def manifest(root=None):
    """(text, SHA-256): one line 'sha256  path' per file of the manifest (the module docstring), sorted by path. A
    symbolic link in the folders and files it takes, after the exclusions, is refused before it is hashed or descended
    into, since os.walk would pass over a linked folder and Python could still import through it; and so is M8.16.1's
    run/seeds.py, if it is absent, unreadable or a link, and the arm's folder, if it is absent or a link."""
    root = RUN_ROOT if root is None else root
    link = lambda rel: os.path.islink(os.path.join(root, *rel.split('/')))
    entries = []
    for dp, dn, fns in os.walk(root):
        rel_dp = os.path.relpath(dp, root).replace(os.sep, '/')
        rel_dp = '' if rel_dp == '.' else rel_dp + '/'
        dn[:] = sorted(x for x in dn if x != '__pycache__' and f'{rel_dp}{x}' not in ASIDE_DIRS)
        for x in dn:
            if link(f'{rel_dp}{x}'):
                raise PermissionError(f"a symbolic link in the manifest's folders: {rel_dp}{x}")
        for fn in fns:
            rel = f'{rel_dp}{fn}'
            if aside(rel):
                continue
            if link(rel):
                raise PermissionError(f"a symbolic link in the manifest's files: {rel}")
            entries.append((rel, sha256(os.path.join(root, rel))))
    a = arm(root)
    if os.path.islink(a) or not os.path.isdir(a):
        raise PermissionError(f"the arm's folder, {ARM_LABEL}, is absent or a symbolic link")
    for dp, dn, fns in os.walk(a):
        rel_dp = os.path.relpath(dp, a).replace(os.sep, '/')
        rel_dp = '' if rel_dp == '.' else rel_dp + '/'
        dn[:] = sorted(x for x in dn if x != '__pycache__')
        for x in dn:
            if os.path.islink(os.path.join(dp, x)):
                raise PermissionError(f"a symbolic link in the arm's folders: {ARM_LABEL}/{rel_dp}{x}")
        for fn in fns:
            rel = f'{rel_dp}{fn}'
            if arm_aside(rel):
                continue
            if os.path.islink(os.path.join(dp, fn)):
                raise PermissionError(f"a symbolic link in the arm's files: {ARM_LABEL}/{rel}")
            entries.append((f'{ARM_LABEL}/{rel}', sha256(os.path.join(dp, fn))))
    seeds = os.path.join(m8161(root), SEEDS[1])
    try:
        if os.path.islink(seeds):
            raise OSError('a symbolic link')
        entries.append((SEEDS[0], sha256(seeds)))
    except OSError as e:
        raise PermissionError(f"M8.16.1's run/seeds.py cannot be read for the manifest: {e.strerror or e}")
    text = ''.join(f'{h}  {rel}\n' for rel, h in sorted(entries))
    return text, hashlib.sha256(text.encode('utf-8')).hexdigest()


def frozen(root=None):
    """FROZEN.json, validated, or PermissionError. In this order, as devtools.frozen: its SHA-256 equals FROZEN_PIN,
    checked before anything else is read; its manifest SHA-256 equals the running tree's and MANIFEST_PIN's; it holds
    each governing text's SHA-256 by its name, each equal to that of its copy beside the driver; and each stored record
    it names, and M8.16.1's run/FROZEN.json and run/seeds.py, equals its SHA-256 there."""
    root = RUN_ROOT if root is None else root
    path, pin = os.path.join(root, 'FROZEN.json'), os.path.join(root, 'FROZEN_PIN')
    if not (os.path.exists(path) and os.path.exists(pin)):
        raise PermissionError('no freeze: FROZEN.json or its pin is absent')
    with open(path, 'rb') as f:
        raw = f.read()
    with open(pin, encoding='utf-8') as f:
        pinned = f.read().strip()
    if hashlib.sha256(raw).hexdigest() != pinned:
        raise PermissionError('FROZEN.json differs from its pin, FROZEN_PIN')
    F = json.loads(raw.decode('utf-8'))
    _, msha = manifest(root)
    mpin = os.path.join(root, 'MANIFEST_PIN')
    if not os.path.exists(mpin):
        raise PermissionError('MANIFEST_PIN is absent')
    with open(mpin, encoding='utf-8') as f:
        mpinned = f.read().strip()
    if mpinned != msha or F.get('manifest_sha256') != msha:
        raise PermissionError('the running tree differs from the frozen manifest')
    texts = F.get('terms_sha256')
    if not isinstance(texts, dict) or sorted(texts) != sorted(TERMS):
        raise PermissionError("FROZEN.json does not hold the governing texts' SHA-256, each by its name")
    for name in TERMS:
        p = os.path.join(root, name)
        if not os.path.exists(p) or sha256(p) != texts[name]:
            raise PermissionError(f'the governing text beside the driver, {name}, differs from the frozen one')
    for rel, h in F.get('records', {}).items():
        p = os.path.join(m8161(root), rel)
        if not os.path.exists(p) or sha256(p) != h:
            raise PermissionError(f"the stored record {rel} differs from FROZEN.json's")
    held = F.get('m8161', {})
    for rel, key in (('run/FROZEN.json', 'frozen_sha256'), ('run/seeds.py', 'seeds_sha256')):
        p = os.path.join(m8161(root), *rel.split('/'))
        if not os.path.exists(p) or sha256(p) != held.get(key):
            raise PermissionError(f"M8.16.1's {rel} differs from FROZEN.json's")
    return F


def require_seeds_file(root=None):
    """M8.16.1's run/seeds.py, read now, against its line in the manifest, which frozen() has just held to MANIFEST_PIN:
    the driver calls this before any seed is built, so that the bytes member.seeds_module checks against M8.16.1's own
    MANIFEST_PIN are also this freeze's."""
    root = RUN_ROOT if root is None else root
    text, _ = manifest(root)
    lines = dict(l.split('  ', 1)[::-1] for l in text.strip().split('\n'))
    with open(os.path.join(root, 'MANIFEST_PIN'), encoding='utf-8') as f:
        if f.read().strip() != hashlib.sha256(text.encode('utf-8')).hexdigest():
            raise PermissionError('the running tree differs from MANIFEST_PIN')
    if sha256(os.path.join(m8161(root), SEEDS[1])) != lines.get(SEEDS[0]):
        raise PermissionError("M8.16.1's run/seeds.py differs from its line in the manifest")


def require_member(stem, N, eps):
    """The terms' first refusal: a read or an evolution at a member, amplitude or cutoff not in § THE MEMBERS."""
    if (stem, N, eps) not in ld.reads():
        raise PermissionError(f'{stem} at N = {N}, eps = {eps:g} is not in the terms\' members')


def require_record(F, point):
    """The second: a stored record whose SHA-256 differs from the freeze's (FROZEN.json's, as the freeze block shows it)."""
    rel = f'run/out/{point.stem}.json'
    if F.get('records', {}).get(rel) != point.sha:
        raise PermissionError(f'the stored record {rel} differs from the freeze\'s SHA-256')


def require_slot(gates_passed, stem, N, eps):
    """The third: a read in R2, R4 or R5 before the common gates have passed, but for the two unmutated reads the
    registered arms follow, C3 at eps = 2 and the hexagon at eps = 1, at N = 16 (DRIVER_PLAN.md items 6 and 7)."""
    if gates_passed is not True and (stem, N, eps) not in BOOTSTRAP:
        raise PermissionError(f'{stem} at N = {N}, eps = {eps:g}: the common gates have not passed')


def require_resume(stops):
    """The fourth: a resume past a recorded stop. stops: the stops the run's log records."""
    if stops:
        raise PermissionError(f'a resume past a recorded stop: {stops[0]}')


def require_seed(seed, registered, F=None):
    """The two for the seeds: the registered seed outside the registered run, and a development seed inside it. F is
    FROZEN.json, validated; without a freeze there is no registered seed, and no registered run."""
    if not isinstance(seed, int) or isinstance(seed, bool) or seed < 0:
        raise PermissionError(f'a seed must be a nonnegative integer, not {seed!r}')
    if registered:
        if F is None or seed != F.get('seed'):
            raise PermissionError('the registered run takes the registered seed alone')
    elif F is not None and seed == F.get('seed'):
        raise PermissionError('the registered seed is refused outside the registered run')


def require_debug():
    """Refused under python -O, which removes asserts, as M8.16.1's devtools.require is."""
    if not __debug__:
        raise PermissionError('refused under python -O, which removes asserts')


def e_id(eps):
    for e, i in E_IDS.items():
        if abs(eps - e) < 1e-12:
            return i
    raise PermissionError(f'eps = {eps!r} is no amplitude of the terms')


def member_rng(seed, purpose, slot, N, stem, eps, draw=0):
    """A member's draw: numpy.random.default_rng on [seed, purpose, slot, N, member, e, draw], every one a nonnegative
    integer: the slot by controls.SID, the member by its row of § THE MEMBERS, e = round(4 eps). The seed, N and draw
    must each be a nonnegative integer as given: a float or a bool is refused, never truncated. No Python hash enters."""
    for name, x in (('seed', seed), ('N', N), ('draw', draw)):
        if not isinstance(x, numbers.Integral) or isinstance(x, bool) or x < 0:
            raise PermissionError(f"a draw's {name} must be a nonnegative integer, not {x!r}")
    return np.random.default_rng([int(seed), PURPOSES[purpose], ct.SID[slot], int(N), MEMBER_ROWS[stem], e_id(eps), int(draw)])


def identifiers():
    """The identifiers' table, as FROZEN.json holds it."""
    slots = sorted({ld.FROZEN['cases'][ld.CASES[s]]['slot'] for s in ld.MEMBERS})
    return dict(order=list(DRAW_ORDER), purposes=dict(PURPOSES), slots={s: ct.SID[s] for s in slots},
                members=dict(MEMBER_ROWS), e={str(k): v for k, v in E_IDS.items()})
