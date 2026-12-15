"""Logged check behind DESIGN § 4's code line: is the read that tier1.py imports the read that read R4?
Run once from the MIT checkout named in sources/pins.json (git only, read-only); its output is tools/code_identity.out.

It compares, by source with docstrings removed (ast), the functions the synthetic reads use: M8.20's readcore.py and
member.py at 2c349157, which tier1.py imports, against M8.20.1's run/ copies at 309de849; and every function of
tier1.py's rule (a) copy of readcore.py against run/readcore.py at 309de849. It also gives the blob of run/readcore.py,
run/member.py and run/driver.py at 309de849, at the run's commit dfca3565 and at the pinned commit."""
import ast, subprocess, sys

W, PIN = sys.argv[1], sys.argv[2]
OW = 'files/tools/files/openwave/files/'


def show(rev, path):
    return subprocess.run(['git', '-C', W, 'show', '%s:%s' % (rev, OW + path)], capture_output=True, text=True, check=True).stdout


def blob(rev, path):
    return subprocess.run(['git', '-C', W, 'rev-parse', '%s:%s' % (rev, OW + path)], capture_output=True, text=True, check=True).stdout.strip()


def funcs(src):
    out = {}
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            for m in ast.walk(n):
                if isinstance(m, (ast.FunctionDef, ast.ClassDef)) and m.body and isinstance(m.body[0], ast.Expr) \
                        and isinstance(m.body[0].value, ast.Constant) and isinstance(m.body[0].value.value, str):
                    m.body = m.body[1:] or [ast.Pass()]
            out[n.name] = ast.unparse(n)
    return out


lines = []
for f in ('readcore.py', 'member.py', 'driver.py'):
    b = [blob(r, 'm8-20-1/run/' + f) for r in ('309de849', 'dfca3565', PIN)]
    lines.append('run/%s blob at 309de849, dfca3565, %s: %s; %s' % (f, PIN[:8], ' '.join(x[:12] for x in b), 'same' if len(set(b)) == 1 else 'DIFFERENT'))
for f, names in (('readcore.py', ('Fit', 'mirror', 'admit')), ('member.py', ('pair_runs', 'to_frame', 'omega_complement'))):
    a, r = funcs(show('2c349157', 'm8-20/' + f)), funcs(show('309de849', 'm8-20-1/run/' + f))
    for n in names:
        lines.append('%s %s: m8-20 at 2c349157 against run/ at 309de849: %s' % (f, n, 'identical' if n in a and a[n] == r.get(n) else 'DIFFERENT'))
ra, r = funcs(show(PIN, 'm8-20-1/synthetic/rule_a/readcore_rule_a.py')), funcs(show('309de849', 'm8-20-1/run/readcore.py'))
diff = sorted(n for n in set(ra) | set(r) if ra.get(n) != r.get(n))
lines.append('rule (a) copy against run/readcore.py at 309de849: %d functions compared, differing: %s' % (len(set(ra) | set(r)), ', '.join(diff) or 'none'))
for n in diff:
    if n in ra and n in r:
        x, y = ra[n].splitlines(), r[n].splitlines()
        lines.append('  %s, rule (a) only: %s' % (n, ' | '.join(l.strip() for l in x if l not in y)))
        lines.append('  %s, run/ only: %s' % (n, ' | '.join(l.strip() for l in y if l not in x)))
    else:
        lines.append('  %s: only in %s' % (n, 'rule (a)' if n in ra else 'run/'))
cl = [l for l in show('309de849', 'm8-20-1/run/readcore.py').splitlines() if l.startswith('CLASS_LINE = ')]
lines.append('run/readcore.py at 309de849: ' + cl[0].split('#')[0].strip())
print('\n'.join(lines))
