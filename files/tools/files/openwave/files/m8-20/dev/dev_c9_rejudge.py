"""Development: control 9's drift line as the terms read it since the answer of 2026-11-30 on #512, applied to stored
control 9 records, with no state evolved (DEVLOG entry 42).

For each record's rows of the splitting, each step's largest oscillation A, its drift D and the floor F the record holds
are judged by qcontrols.drift_step: read where A exceeds ten floors, and held within the larger of 1e-2 of A, the filed
line, and twice F, the allowance. Beside it stand the verdict the record holds, under the filed line, and that verdict
recomputed here from the same numbers. The script checks that every recorded verdict is the filed line's, that no step
the filed line passes fails the amended one, and it lists every step whose verdict changes, with its label.

Usage: python3 -I -B dev_c9_rejudge.py RECORD [RECORD ...]   (control 9 records, 09_c9.json)"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import qcontrols as qc  # noqa: E402


def rejudge(path):
    raw = open(path, 'rb').read()
    rec = json.loads(raw)
    P = rec['params']
    assert P['floor'] == qc.QREG['floor'] and P['drift'] == qc.QREG['drift'], 'a record under other read or line constants'
    rows = [r for r in rec['result']['rows'] if r.get('part') == 'energy drift' and r.get('kind') == 'strang']
    assert rows, 'no drift row of the splitting'
    print(f"{os.path.relpath(path, HERE)}: SHA-256 {hashlib.sha256(raw).hexdigest()}; kappa {P['kappa']}, N {P['NB']}, T9 {P['T9']}")
    out = []
    for r in rows:
        for j, (x, F) in enumerate(zip(r['drift'], r['floors'])):
            A, D = x['largest'], x['drift']
            filed = bool(A <= P['floor'] * F or D <= P['drift'] * A)
            s = qc.drift_step(A, D, F, qc.QREG)
            assert x['ok'] == filed, f"{r['slot']} step {j}: the record's verdict is not the filed line's"
            assert not (filed and not s['ok']), f"{r['slot']} step {j}: a filed pass fails the amended line"
            out.append((r['slot'], j, A / F, D / F, filed, s['ok'], s['on_allowance']))
            mark = 'not read' if not s['read'] else ('on the allowance alone' if s['on_allowance'] else ('within 1e-2' if s['within_line'] else 'beyond both'))
            print(f"  {r['slot']} h0/{2 ** j}: A {A / F:.4g} floors, D {D / F:.3g} floors; filed {'pass' if filed else 'FAIL'}, amended {'pass' if s['ok'] else 'FAIL'} ({mark})")
    changed = [o for o in out if o[4] != o[5]]
    print(f"  {len(out)} steps: filed {sum(not o[4] for o in out)} failing, amended {sum(not o[5] for o in out)} failing; "
          f"changed {len(changed)}: " + ('; '.join(f'{s} h0/{2 ** j} at {a:.3g} floors, D {d:.3g}, on the allowance {lab}' for s, j, a, d, _, _, lab in changed) or 'none'))
    return out


def main():
    total = []
    for p in sys.argv[1:]:
        total += rejudge(os.path.abspath(p))
    changed = [o for o in total if o[4] != o[5]]
    print(f'in all: {len(total)} steps; {len(changed)} change, every one from FAIL to a pass on the allowance alone: '
          f'{all(o[5] and o[6] for o in changed)}; no filed pass fails the amended line')
    return all(o[5] and o[6] for o in changed)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
