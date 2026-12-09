#!/usr/bin/env python3
"""The freeze block, built from the tree after the go (the terms, THE FREEZE; DRIVER_PLAN.md item 9), after M8.16.1's
run/freeze_block.py. Every value is read from a file:
- the governing texts' SHA-256 and the go, from FROZEN.json, which guard.frozen validates first;
- the manifest's table, every file with its SHA-256, M8.16.1's run/seeds.py among them, and both pins. The terms' list
  at the freeze leaves run/seeds.py out, which their test 6 names; the manifest follows test 6, and the block says so;
- the instrument's twelve, each with its SHA-256, through the arm's INSTRUMENT.sha256, which the manifest holds and
  pin.py checks at import (DRIVER_PLAN.md item 9): the terms' test 6 asks that each file the driver imports be named in
  the block, the twelve among them. The block refuses, as pin.py does, unless they are exactly the files of M8.16.1's
  instrument folder and each equals its pin;
- the environment, as FROZEN.json records it and read again now, with their differences;
- the registered seed and the identifiers every member's draw is made by;
- the stored records and M8.16.1's files, by SHA-256, as FROZEN.json names them;
- FROZEN.json in full.
It writes FREEZE_BLOCK.md once, by exclusive create.

Usage: python3 -I -B freeze_block.py"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402
import write_guard as wg  # noqa: E402

INSTRUMENT_PIN = f'{guard.ARM_LABEL}/INSTRUMENT.sha256'   # in the arm's folder, as the manifest labels it
INSTRUMENT_ASIDE = ('__pycache__', '.DS_Store')     # as pin.py sets them aside


def instrument(root):
    """The instrument's twelve as INSTRUMENT.sha256 pins them, read from the tree at root: (label, SHA-256) for each,
    labelled m8-16-1/instrument/<name>, sorted. Refused unless the pinned paths are twelve, distinct, in M8.16.1's
    instrument folder and exactly its files, and each file's bytes equal its pin."""
    proto = guard.arm(root)
    folder = os.path.realpath(os.path.join(guard.m8161(root), 'instrument'))
    with open(os.path.join(proto, 'INSTRUMENT.sha256'), encoding='utf-8') as f:
        pinned = [line.split(None, 1) for line in f if line.strip()]
    rows = {}
    for h, rel in pinned:
        path = os.path.realpath(os.path.join(proto, rel.strip()))
        if os.path.dirname(path) != folder or path in rows:
            raise PermissionError(f'{rel.strip()} is not one of the instrument\'s files, or is pinned twice')
        rows[path] = h
    present = {os.path.realpath(os.path.join(folder, n)) for n in os.listdir(folder) if n not in INSTRUMENT_ASIDE}
    if len(rows) != 12 or set(rows) != present:
        raise PermissionError("the pinned files are not exactly the 12 files of M8.16.1's instrument folder")
    bad = [os.path.basename(p) for p, h in rows.items() if not os.path.isfile(p) or guard.sha256(p) != h]
    if bad:
        raise PermissionError(f'the instrument\'s files differ from their pins: {sorted(bad)}')
    return sorted((f'm8-16-1/instrument/{os.path.basename(p)}', h) for p, h in rows.items())


def build(root):
    """The block's text for the tree at root."""
    F = guard.frozen(root)
    text, msha = guard.manifest(root)
    rows = [line.split('  ', 1) for line in text.splitlines()]
    inst = instrument(root)
    with open(os.path.join(root, 'MANIFEST_PIN'), encoding='utf-8') as f:
        mpin = f.read().strip()
    with open(os.path.join(root, 'FROZEN_PIN'), encoding='utf-8') as f:
        fpin = f.read().strip()
    with open(os.path.join(root, 'FROZEN.json'), encoding='utf-8') as f:
        frozen_text = f.read()
    live = wg.environment()
    diff = sorted(k for k in set(F['environment']) | set(live) if F['environment'].get(k) != live.get(k))
    L = ['# M8.20.1: the freeze block', '',
         '## The terms', '',
         *(f"- The governing text beside the driver, `{name}`: SHA-256 `{F['terms_sha256'][name]}`." for name in guard.TERMS),
         f"- The go: {F['go']}",
         f"- `FROZEN.json` written {F['written']}; its pin, `FROZEN_PIN`, holds `{fpin}`.", '',
         '## The manifest', '',
         f'- {len(rows)} files, SHA-256 `{msha}`; `MANIFEST_PIN` holds `{mpin}`.',
         f'- Among them `{guard.SEEDS[0]}`, M8.16.1\'s `run/seeds.py`, which the terms\' test 6 names and their list at the '
         'freeze leaves out.', '',
         '| file | SHA-256 |', '| --- | --- |']
    L += [f'| `{path}` | `{h}` |' for h, path in rows]
    L += ['', '## The instrument', '',
          f"- M8.16.1's `instrument/`, its {len(inst)} files, through `{INSTRUMENT_PIN}`, which the manifest holds and "
          '`pin.py` checks at import; each file equals its pin.', '',
          '| file | SHA-256 |', '| --- | --- |']
    L += [f'| `{label}` | `{h}` |' for label, h in inst]
    L += ['', '## The environment', '',
          f"- As `FROZEN.json` records it: {', '.join(f'{k} {v}' for k, v in sorted(F['environment'].items()))}.",
          f"- Read again now: {', '.join(f'{k} {v}' for k, v in sorted(live.items()))}.",
          f"- Differences: {', '.join(diff) if diff else 'none'}.", '',
          '## The seed', '',
          f"- The registered seed: `{F['seed']}`.",
          f"- Each member's draw: `numpy.random.default_rng([{', '.join(F['identifiers']['order'])}])`, by the identifiers below.", '',
          '```json', __import__('json').dumps(F['identifiers'], indent=1), '```', '',
          '## The stored records and M8.16.1', '',
          '| file | SHA-256 |', '| --- | --- |']
    L += [f'| `{rel}` | `{h}` |' for rel, h in sorted(F['records'].items())]
    L += [f"| M8.16.1's `run/FROZEN.json` | `{F['m8161']['frozen_sha256']}` |",
          f"| M8.16.1's `run/seeds.py` | `{F['m8161']['seeds_sha256']}` |",
          '', '## `FROZEN.json`', '', '<details><summary>In full</summary>', '', '```json', frozen_text.rstrip('\n'), '```', '',
          '</details>']
    return '\n'.join(L) + '\n'


def write(root=HERE):
    path = os.path.join(root, 'FREEZE_BLOCK.md')
    text = build(root)
    with open(path, 'x', encoding='utf-8') as f:
        f.write(text)
    return text


if __name__ == '__main__':
    write()
    print('written', os.path.join(os.path.basename(HERE), 'FREEZE_BLOCK.md'))
