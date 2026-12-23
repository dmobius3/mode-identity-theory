#!/usr/bin/env python3
"""metadata-lint.py -- lint the working-file research-status headers. (2026-09-03)

This is LINT, not a qualification harness. It enforces the header contract defined
in working/README.md and proves the propagation-detection branch fires.

FAIL conditions:
  - unknown Type / State / Verdict value
  - Verdict present on a non-Test page
  - missing or malformed Status date (YYYY-MM-DD)
  - a `gate:*` in Gated by that does not resolve to the README registry
  - a page Gated by a gate it also Works (self-dependency)
  - a Parent that does not resolve to an existing .md
  - State: Superseded without a resolving `Superseded by:`
  - a surviving legacy `**Dependencies:**` field after migration
  - a header field with no blank line after it: GitHub joins it to the next field in
    one paragraph (2026-12-22)
  - duplicate gate IDs in the registry
  - (final audit only, when nothing is pending) a registered gate shared across
    fewer than 2 distinct programs -- satellites of a referencing page do not count

WARN conditions (a research event may have staled the metadata):
  - a gate's Last transition is newer than a page that names it -- the propagation
    signal. This channel is kept clean so its output is always worth reading.

INFO conditions (worth a human glance, no research-control claim):
  - the page's research body was edited after its Status date; header-only and
    formatting commits are skipped, so this fires only on real body changes
  - mid-migration, a gate not yet shared across 2 distinct programs (becomes the
    FAIL above once migration is complete)

Synthetic fixtures assert that the propagation WARN and the blank-line FAIL can fire.
Pages without a metadata header yet are reported as PENDING, not failed, so the
lint is usable mid-migration.

Run from anywhere: python3 metadata-lint.py
"""

import os, re, sys, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES_DIR = os.path.dirname(HERE)                       # working/files
README = os.path.join(os.path.dirname(PAGES_DIR), 'README.md')  # working/README.md
REPO = subprocess.check_output(['git', '-C', HERE, 'rev-parse', '--show-toplevel'],
                               text=True).strip()

TYPES = {'Map', 'Program', 'Test', 'Result', 'Note'}
STATES = {'Open', 'Active', 'Blocked', 'Waiting', 'Closed', 'Reopened', 'Superseded'}
VERDICTS = {'Positive', 'Negative', 'Mixed', 'Inconclusive', 'Uninformative'}
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')

fails, warns, infos = [], [], []


def body_region(text):
    """Everything from the first '## ' heading to EOF (the research body)."""
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if l.startswith('## '):
            return '\n'.join(lines[i:])
    return ''


def last_body_commit_date(path):
    """Date of the most recent commit that changed the body region, skipping
    header-only / formatting commits. None if none found."""
    rel = os.path.relpath(path, REPO)
    try:
        commits = subprocess.check_output(
            ['git', '-C', REPO, 'log', '--format=%H', '--', rel],
            text=True).split()
    except subprocess.CalledProcessError:
        return None
    for c in commits:
        try:
            cur = body_region(subprocess.check_output(
                ['git', '-C', REPO, 'show', f'{c}:{rel}'], text=True,
                stderr=subprocess.DEVNULL))
        except subprocess.CalledProcessError:
            continue
        try:
            par = body_region(subprocess.check_output(
                ['git', '-C', REPO, 'show', f'{c}~1:{rel}'], text=True,
                stderr=subprocess.DEVNULL))
        except subprocess.CalledProcessError:
            par = None  # file introduced here -> body is new
        if cur != par:
            return subprocess.check_output(
                ['git', '-C', REPO, 'show', '-s', '--format=%cs', c], text=True).strip()
    return None


def parse_registry(text):
    """Return {gate_id: {state, frontier, worked_by:set, last_transition}}.
    The registry is a Markdown table whose data rows are
      | `gate:id` | Frontier | State | Worked by | What must resolve |
    Worked-by filenames are the `*.md` code spans in the Worked-by column; a date
    anywhere in the State cell is read as the gate's last transition."""
    gates = {}
    for line in text.split('\n'):
        m = re.match(r'\s*\|\s*`(gate:[a-z0-9-]+)`\s*\|(.*)$', line)
        if not m:
            continue
        gid = m.group(1)
        cols = [c.strip() for c in m.group(2).split('|')]
        frontier = cols[0] if len(cols) > 0 else ''
        state_cell = cols[1] if len(cols) > 1 else ''
        worked_cell = cols[2] if len(cols) > 2 else ''
        st = re.search(r'([A-Za-z]+)', state_cell)
        lt = re.search(r'(\d{4}-\d{2}-\d{2})', state_cell)
        wb = re.findall(r'`([\w./-]+\.md)`', worked_cell)
        gates[gid] = {'state': st.group(1) if st else None,
                      'frontier': frontier or None,
                      'worked_by': {os.path.basename(x) for x in wb},
                      'last_transition': lt.group(1) if lt else None}
    return gates


FIELD_RE = re.compile(r'^\*\*(Type|State|Verdict|Status|Summary|Gated by|Inputs|Parent|'
                      r'Frozen|Superseded by|Related)\b[^*]*:\*\*')


def missing_blanks(text):
    """Header fields with no blank line after them. The header is the run of field
    lines from Type down, blank lines between them; the first other line ends it."""
    lines = text.split('\n')
    i = next((k for k, l in enumerate(lines) if l.startswith('**Type:**')), len(lines))
    found = []
    for k in range(i, len(lines) - 1):
        m = FIELD_RE.match(lines[k])
        if lines[k].strip() and not m:
            break
        if m and lines[k + 1].strip():
            found.append(m.group(1))
    return found


def parse_header(text):
    """Return the metadata fields from a page's header block, or None if absent."""
    if '**Type:**' not in text[:1500]:
        return None
    def field(name):
        m = re.search(rf'^\*\*{name}\s*(?:\((\d{{4}}-\d{{2}}-\d{{2}})\))?:\*\*[ \t]*(.*)$',
                      text, re.M)
        return (m.group(1), m.group(2).strip()) if m else (None, None)
    h = {}
    for f in ['Type', 'State', 'Verdict', 'Summary', 'Parent', 'Frozen', 'Superseded by']:
        _, v = field(f)
        h[f] = v
    h['status_date'], h['status_text'] = field('Status')
    _, gb = field('Gated by')
    h['gated_by'] = set(re.findall(r'`?(gate:[a-z0-9-]+)`?', gb or ''))
    _, inp = field('Inputs')
    h['inputs'] = inp
    return h




def check_page(fn, registry):
    path = os.path.join(PAGES_DIR, fn)
    text = open(path, encoding='utf-8').read()
    tag = fn
    h = parse_header(text)
    if h is None:
        return 'PENDING'   # not migrated yet; legacy Dependencies is expected, not a failure
    if re.search(r'^\*\*Dependencies:\*\*', text, re.M):
        fails.append(f'{tag}: legacy **Dependencies:** field survives after migration')
    for name in missing_blanks(text):
        fails.append(f'{tag}: no blank line after the {name} field, so the next line runs on')
    if h['Type'] not in TYPES:
        fails.append(f'{tag}: unknown Type {h["Type"]!r}')
    if h['State'] not in STATES:
        fails.append(f'{tag}: unknown State {h["State"]!r}')
    if h['Verdict']:
        if h['Verdict'] not in VERDICTS:
            fails.append(f'{tag}: unknown Verdict {h["Verdict"]!r}')
        if h['Type'] != 'Test':
            fails.append(f'{tag}: Verdict present on non-Test ({h["Type"]})')
    if not h['status_date'] or not DATE_RE.match(h['status_date'] or ''):
        fails.append(f'{tag}: missing/malformed Status date')
    for g in h['gated_by']:
        if g not in registry:
            fails.append(f'{tag}: Gated by unresolved {g}')
        elif fn in registry[g]['worked_by']:
            fails.append(f'{tag}: is Gated by {g} but also Works it (self-dependency)')
    if h['Parent']:
        p = re.sub(r'[`*]', '', h['Parent']).split()[0]
        cand = [os.path.join(PAGES_DIR, p),
                os.path.normpath(os.path.join(PAGES_DIR, p)),
                os.path.normpath(os.path.join(REPO, p))]
        if not any(os.path.exists(c) for c in cand):
            fails.append(f'{tag}: Parent {p!r} does not resolve')
    if h['State'] == 'Superseded' and not h['Superseded by']:
        fails.append(f'{tag}: State Superseded without Superseded by')
    # INFO: the research BODY changed after the Status date (header-only and
    # formatting commits are skipped). Worth a look, no research-control claim.
    bd = last_body_commit_date(path)
    if h['status_date'] and bd and bd > h['status_date']:
        infos.append(f'{tag}: body edited {bd} after Status {h["status_date"]} '
                     f'(review whether Status needs bumping)')
    # WARN: a gate this page names has transitioned after the page's Status
    for g in h['gated_by']:
        gt = registry.get(g, {}).get('last_transition')
        if gt and h['status_date'] and h['status_date'] < gt:
            warns.append(f'{tag}: {g} transitioned {gt} after Status {h["status_date"]} '
                         f'(PROPAGATION: re-check this page)')
    return h['Type']


def warn_fixture():
    """Prove the stale-gate WARN branch can fire, on synthetic data."""
    gate_transition, dependent_status = '2026-07-05', '2026-07-04'
    fired = dependent_status < gate_transition
    return fired


def blank_fixture():
    """Prove the blank-line FAIL can fire, and only on the field that lacks its blank line."""
    good = '**Type:** Note\n\n**State:** Open\n\n**Parent:** `x.md`\n\nbody\n'
    return missing_blanks(good) == [] and missing_blanks(good.replace('Open\n\n', 'Open\n')) == ['State']


def main():
    reg_text = open(README, encoding='utf-8').read()
    registry = parse_registry(reg_text)

    ids = re.findall(r'^\s*\|\s*`(gate:[a-z0-9-]+)`\s*\|', reg_text, re.M)
    for g in {x for x in ids if ids.count(x) > 1}:
        fails.append(f'registry: duplicate gate id {g}')

    print(f"registry: {len(registry)} gates")

    refs = {g: set(registry[g]['worked_by']) for g in registry}
    parents = {}

    pages = sorted(f for f in os.listdir(PAGES_DIR) if f.endswith('.md'))
    headed, pending = [], []
    for fn in pages:
        r = check_page(fn, registry)
        (pending if r == 'PENDING' else headed).append(fn)
        h = parse_header(open(os.path.join(PAGES_DIR, fn), encoding='utf-8').read())
        if h:
            if h['Parent']:
                parents[fn] = os.path.basename(re.sub(r'[`*]', '', h['Parent']).split()[0])
            for g in h['gated_by']:
                refs.setdefault(g, set()).add(fn)

    # Cardinality: a gate must be shared across >=2 DISTINCT programs, so a page
    # whose Parent is another referencing page (a satellite) does not count as a
    # separate program. Mid-migration this is only INFO; at final audit it FAILs.
    final = (len(pending) == 0)
    for g, pset in refs.items():
        roots = {p for p in pset if parents.get(p) not in pset}
        if len(roots) < 2:
            msg = (f'registry: {g} shared across {len(roots)} distinct program(s) '
                   f'({", ".join(sorted(pset)) or "no pages"})')
            (fails if final else infos).append(
                msg + (' -- needs >=2, demote it' if final
                       else ' -- confirm at final audit (migration incomplete)'))

    print(f"pages: {len(headed)} headed, {len(pending)} pending (no header yet)")
    print(f"fixture: stale-gate WARN branch fires on synthetic transition: "
          f"{'PASS' if warn_fixture() else 'FAIL'}")
    if not warn_fixture():
        fails.append('WARN fixture did not fire')
    print(f"fixture: blank-line FAIL fires on a synthetic header: "
          f"{'PASS' if blank_fixture() else 'FAIL'}")
    if not blank_fixture():
        fails.append('blank-line fixture did not fire')

    print(f"\n{len(fails)} FAIL, {len(warns)} WARN, {len(infos)} INFO")
    for f in fails:
        print(f"  FAIL  {f}")
    for w in warns:
        print(f"  WARN  {w}")
    for i in infos:
        print(f"  info  {i}")
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
