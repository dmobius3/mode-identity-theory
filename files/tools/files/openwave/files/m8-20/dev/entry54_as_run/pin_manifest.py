#!/usr/bin/env python3
"""The manifest's pin (the terms, THE FREEZE; DRIVER_PLAN.md item 9), after M8.16.1's run/pin_manifest.py. It writes
MANIFEST_PIN once, by exclusive create, with the SHA-256 of guard.manifest(): this folder, every file but those the
guard sets aside, with M8.16.1's run/seeds.py. It runs on MIT main before the maintainer's go.

It refuses if MANIFEST_PIN exists, and, unless told it runs on a temporary tree, if git does not track a file the
manifest takes or holds one changed since the last commit, so that the pin is a clean checkout's and not a working
tree's with local files in it. The pin lies outside what it pins, and the freeze block copies it.

Usage: python3 -I -B pin_manifest.py"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard  # noqa: E402


def unclean(root):
    """The files the manifest takes that git does not track, or holds changed since the last commit, each named as the
    manifest names it. git reports paths from the repository's top, so each is taken back to this folder."""
    root = os.path.realpath(root)
    text, _ = guard.manifest(root)
    taken = {line.split('  ', 1)[1] for line in text.strip().split('\n')}
    git = lambda *a: subprocess.run(['git', '-C', root, *a], capture_output=True, check=True).stdout.decode()
    top = os.path.realpath(git('rev-parse', '--show-toplevel').strip())
    seeds = os.path.realpath(os.path.join(guard.m8161(root), guard.SEEDS[1]))
    folder, seeds_top = os.path.relpath(root, top), os.path.relpath(seeds, top)
    paths = git('ls-files', '--others', '--exclude-standard', '--full-name', '-z', '--', '.').split('\0')
    paths += subprocess.run(['git', '-C', top, 'diff', '--name-only', '-z', 'HEAD', '--', folder, seeds_top],
                            capture_output=True, check=True).stdout.decode().split('\0')
    out = set()
    for p in filter(None, paths):
        full = os.path.realpath(os.path.join(top, p))
        name = guard.SEEDS[0] if full == seeds else os.path.relpath(full, root).replace(os.sep, '/')
        if name in taken:
            out.add(name)
    return sorted(out)


def pin(root=HERE, git=True):
    path = os.path.join(root, 'MANIFEST_PIN')
    if os.path.exists(path):
        raise PermissionError('MANIFEST_PIN exists: the pin is written once')
    if git:
        bad = unclean(root)
        if bad:
            raise PermissionError(f'the manifest would take files git does not track, or holds changed: {bad[:4]}')
    text, h = guard.manifest(root)
    with open(path, 'x', encoding='utf-8') as f:
        f.write(h + '\n')
    return text, h


if __name__ == '__main__':
    text, h = pin()
    print(text, end='')
    print('pinned', h)
