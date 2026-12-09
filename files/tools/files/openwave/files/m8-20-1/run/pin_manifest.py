#!/usr/bin/env python3
"""The manifest's pin (the terms, THE FREEZE; DRIVER_PLAN.md item 9), after M8.16.1's run/pin_manifest.py. It writes
MANIFEST_PIN once, by exclusive create, with the SHA-256 of guard.manifest(): this folder, every file but those the
guard sets aside, with M8.16.1's run/seeds.py and the arm's files. It runs on MIT main before the maintainer's go.

It refuses if MANIFEST_PIN exists, and, unless told it runs on a temporary tree, unless the manifest is the one HEAD's
committed files give, so that the pin is a clean checkout's and not a working tree's. The pin lies outside what it
pins, and the freeze block copies it.

Usage: python3 -I -B pin_manifest.py"""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402


def committed(root):
    """{name: SHA-256} of the manifest HEAD's committed files give, named as guard.manifest names them, with the names of
    those committed as symbolic links: the files of HEAD in this folder that guard.aside does not set aside, those in the
    arm's folder that guard.arm_aside does not, and M8.16.1's run/seeds.py, each hashed from its blob's own bytes."""
    git = lambda *a, data=None: subprocess.run(['git', '-C', top, *a], input=data, capture_output=True, check=True).stdout
    root = os.path.realpath(root)
    top = os.path.realpath(subprocess.run(['git', '-C', root, 'rev-parse', '--show-toplevel'], capture_output=True,
                                          check=True).stdout.decode().strip())
    folder = os.path.relpath(root, top).replace(os.sep, '/')
    arm = os.path.relpath(os.path.realpath(guard.arm(root)), top).replace(os.sep, '/')
    seeds = os.path.relpath(os.path.realpath(os.path.join(guard.m8161(root), guard.SEEDS[1])), top).replace(os.sep, '/')
    rows, links = {}, []
    for entry in filter(None, git('ls-tree', '-r', '-z', '--full-tree', 'HEAD', '--', folder, arm, seeds).decode().split('\0')):
        meta, path = entry.split('\t', 1)
        mode, _, blob = meta.split()
        if path.startswith(arm + '/'):
            name = f'{guard.ARM_LABEL}/{path[len(arm) + 1:]}'
            if guard.arm_aside(path[len(arm) + 1:]):
                continue
        else:
            name = guard.SEEDS[0] if path == seeds else path[len(folder) + 1:]
            if name != guard.SEEDS[0] and guard.aside(name):
                continue
        rows[name] = blob
        if mode == '120000':
            links.append(name)
    out = git('cat-file', '--batch', data=''.join(f'{b}\n' for b in rows.values()).encode())
    blobs, i = {}, 0
    while i < len(out):
        j = out.index(b'\n', i)
        blob, _, size = out[i:j].decode().split()
        blobs[blob] = out[j + 1:j + 1 + int(size)]
        i = j + 1 + int(size) + 1
    return {name: hashlib.sha256(blobs[b]).hexdigest() for name, b in rows.items()}, links


def unclean(root):
    """The files where the manifest of the tree at root and the one HEAD's committed files give differ, each named as the
    manifest names it: a file the manifest takes that HEAD does not hold, untracked or ignored; a file HEAD holds that the
    manifest lacks, deleted; a file whose bytes are not HEAD's; and a file HEAD holds as a symbolic link. A link in the
    tree itself guard.manifest refuses before any of these is compared."""
    root = os.path.realpath(root)
    text, _ = guard.manifest(root)
    live = dict(line.split('  ', 1)[::-1] for line in text.strip().split('\n'))
    want, links = committed(root)
    bad = {n for n in set(live) | set(want) if live.get(n) != want.get(n)}
    return sorted(bad | set(links))


def pin(root=HERE, git=True):
    path = os.path.join(root, 'MANIFEST_PIN')
    if os.path.exists(path):
        raise PermissionError('MANIFEST_PIN exists: the pin is written once')
    if git:
        bad = unclean(root)
        if bad:
            raise PermissionError(f'the manifest is not the one HEAD\'s committed files give: {bad[:4]}')
    text, h = guard.manifest(root)
    with open(path, 'x', encoding='utf-8') as f:
        f.write(h + '\n')
    return text, h


if __name__ == '__main__':
    text, h = pin()
    print(text, end='')
    print('pinned', h)
