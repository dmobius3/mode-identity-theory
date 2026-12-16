"""Logged check behind the mirror design's code and seed lines, as tools/code_unchanged_main.py was behind the two-way
design's: does any file of the code the C3 read pinned differ on main?
Run once from the MIT checkout (git only, read-only): python3 -I -B tools/code_unchanged_main_mirror.py <MIT checkout> <pin> <main>.
Its output is tools/code_unchanged_main_mirror.out: the tree of each folder at the pin and at main, the files that differ, and
the git blob of six of the run's files and of the N = 16 score of C3 at eps = 2 at both, so that a carried copy can be checked against the blob offline, and
how many Python or JSON files at main hold the mirror read's seed as a number of its own, and where its digits
fall inside longer numbers."""
import subprocess, sys

W, PIN, MAIN = sys.argv[1], sys.argv[2], sys.argv[3]
SEED = '20261216'                    # the mirror read's seed
FOLDERS = ('files/tools/files/openwave/files/m8-20-1', 'files/tools/files/openwave/files/m8-20',
           'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1')


def git(*a):
    return subprocess.run(['git', '-C', W] + list(a), capture_output=True, text=True, check=True).stdout.strip()


pin, main = git('rev-parse', PIN), git('rev-parse', MAIN)
lines = ['MIT %s (the C3 read\'s pin) against %s (main, %s)' % (pin, main, git('log', '-1', '--format=%s', main))]
for f in FOLDERS:
    a, b = git('rev-parse', '%s:%s' % (pin, f)), git('rev-parse', '%s:%s' % (main, f))
    diff = git('diff', '--name-only', pin, main, '--', f)
    lines.append('%s tree %s %s %s; %d files differ' % (f, a, b, 'same' if a == b else 'DIFFERENT', len(diff.split()) if diff else 0))
for name in ('guard.py', 'driver.py', 'member.py', 'readcore.py', 'loader.py', 'score.py', 'record/scores/C3_eps2_N16.json'):
    path = FOLDERS[0] + '/run/' + name
    a, b = git('rev-parse', '%s:%s' % (pin, path)), git('rev-parse', '%s:%s' % (main, path))
    lines.append('%s blob %s %s %s' % (path, a, b, 'same' if a == b else 'DIFFERENT'))
hits = subprocess.run(['git', '-C', W, 'grep', '-l', '-E', '(^|[^0-9.])%s([^0-9]|$)' % SEED, main, '--', '*.py', '*.json'],
                      capture_output=True, text=True).stdout.split()
lines.append('files at main holding %s as a number of its own, Python or JSON: %d' % (SEED, len(hits)))
inside = subprocess.run(['git', '-C', W, 'grep', '-h', '-o', '-E', '[0-9.]*%s[0-9.]*' % SEED, main, '--', '*.py', '*.json'],
                        capture_output=True, text=True).stdout.split()
lines.append('its digits inside longer numbers there: %d times, in %s' % (len(inside), ', '.join(sorted(set(inside)))))
print('\n'.join(lines))
