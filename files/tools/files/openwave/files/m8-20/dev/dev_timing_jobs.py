"""Development: the timing run at four jobs at once (DRIVER_PLAN.md, the cost: "Not measured: four jobs at once"), with no
member continued or evolved. Entry 30 timed each part alone; the registered run puts four single-thread jobs on the four
performance cores at once, for hours. Here each job measures, as entry 30's dev_timing.py measured, on a development
multi-level state from development seed 7301919 through the prototype's multi_level, at the design's section 5 step:
- the step of the splitting with the FFT cubic, in chunks of 20 steps;
- the diagnostics call, the energy and the charges, five after each chunk;
continuously for a fixed time: 90 seconds alone, and 300 together, so that a sustained load can show itself in the
together runs' first and last thirds. The parts, at the members' cutoffs:
- R2, R3, R4 and R5 at N = 24, each alone, one after another, then the four together, one job each;
- R4 at N = 16 alone, then four jobs of it together;
- R4 at N = 24 alone again at the end, so that a change in the machine's other load between the first alone runs and
  the together runs shows itself.
Each job reports its median per-step and per-call times over its chunks, and its first and last thirds apart; the ratio of
together to alone is the load's factor on a job's time (INFERRED for the registered run, whose mix differs).

The conditions are read from pmset at the start and the end.

Usage: python3 -I -B -u dev_timing_jobs.py OUT_DIR       the whole run, about 20 minutes, its outputs into OUT_DIR
       python3 -I -B dev_timing_jobs.py one SLOT N SECONDS   one job, in its own process"""
import json
import os
import statistics
import subprocess
import sys
import time

QUAL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARM = os.path.join(QUAL, 'prototype')
SEED = 7301919
ALONE, TOGETHER = 90.0, 300.0
ENV = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1',
           NUMEXPR_NUM_THREADS='1')


def one(slot, N, seconds):
    sys.path.insert(0, ARM)
    import numpy as np
    import controls as ct          # the prototype's helpers, read only
    S = ct.Slot(slot, N)
    D = S.D
    rng = np.random.default_rng([SEED, ct.SID[slot], N])
    c, v = ct.multi_level(S, rng)
    h, _, _ = ct.step5(S, D.energy(c, v), ct.REG)
    c, v = ct.evolve('strang', c, v, h, 2, S, S.X.cubic, None)          # warm-up
    steps, diags, t_end = [], [], time.perf_counter() + seconds
    while time.perf_counter() < t_end:
        t0 = time.perf_counter()
        c, v = ct.evolve('strang', c, v, h, 20, S, S.X.cubic, None)
        t1 = time.perf_counter()
        for _ in range(5):
            D.energy(c, v), D.charges(c, v)
        t2 = time.perf_counter()
        steps.append((t1 - t0) / 20)
        diags.append((t2 - t1) / 5)
    k = max(1, len(steps) // 3)
    print(json.dumps(dict(slot=slot, N=N, h=h, chunks=len(steps), step=statistics.median(steps), diag=statistics.median(diags),
                          step_first=statistics.median(steps[:k]), step_last=statistics.median(steps[-k:]))))


def launch(parts, seconds):
    """The parts at once, one process each; their reports, in order."""
    procs = [subprocess.Popen([sys.executable, '-I', '-B', os.path.abspath(__file__), 'one', s, str(N), str(seconds)], env=ENV,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for s, N in parts]
    out = []
    for p in procs:
        o, e = p.communicate()
        out.append(json.loads(o.strip().splitlines()[-1]) if p.returncode == 0 else dict(error=e.strip().splitlines()[-1][:200]))
    return out


def pmset():
    r = subprocess.run(['pmset', '-g', 'batt'], capture_output=True, text=True)
    lp = subprocess.run(['pmset', '-g'], capture_output=True, text=True)
    low = [line.strip() for line in lp.stdout.splitlines() if 'lowpowermode' in line]
    return ' '.join(r.stdout.split()) + ('; ' + low[0] if low else '')


def busy():
    """The machine's other load, as ps reads it: each system process using more than a tenth of a core by name, and the
    rest of the processes above a tenth together, unnamed."""
    r = subprocess.run(['ps', '-axo', '%cpu=,comm='], capture_output=True, text=True)
    rows, other = [], 0.0
    for line in r.stdout.splitlines():
        cpu, _, name = line.strip().partition(' ')
        if not cpu or float(cpu) <= 10:
            continue
        if name.strip().startswith(('/System/', '/usr/')):
            rows.append(f'{os.path.basename(name.strip())} {float(cpu):.0f}%')
        else:
            other += float(cpu)
    return ', '.join(rows + [f'other processes {other:.0f}%']) if rows or other else 'none'


def main():
    lines = []

    def say(s):
        print(s, flush=True)
        lines.append(s)
    say(f'dev_timing_jobs: seed {SEED}; {ALONE:.0f} s alone and {TOGETHER:.0f} s together per measurement; {pmset()}')
    say('busy processes at the start: ' + busy())
    res = {}
    mix = [('R2', 24), ('R3', 24), ('R4', 24), ('R5', 24)]
    for part in mix + [('R4', 16)]:
        res[('alone',) + part] = launch([part], ALONE)[0]
    for part, r in zip(mix, launch(mix, TOGETHER)):
        res[('together',) + part] = r
    for i, r in enumerate(launch([('R4', 16)] * 4, TOGETHER)):
        res[('together', 'R4', 16, i)] = r
    res[('alone again', 'R4', 24)] = launch([('R4', 24)], ALONE)[0]
    say('per step with the FFT cubic and per diagnostics call, median over 20-step chunks; first and last thirds of the steps:')
    for key, r in res.items():
        if 'error' in r:
            say(f'  {key}: {r["error"]}')
            continue
        say(f"  {' '.join(map(str, key))}: step {1e3 * r['step']:.2f} ms ({1e3 * r['step_first']:.2f}, {1e3 * r['step_last']:.2f}), "
            f"diagnostics {1e3 * r['diag']:.2f} ms, {r['chunks']} chunks")
    say('together over alone:')
    for s, N in mix:
        a, t = res[('alone', s, N)], res[('together', s, N)]
        say(f"  {s}/{N}, one job each: step {t['step'] / a['step']:.2f}, diagnostics {t['diag'] / a['diag']:.2f}")
    a, b = res[('alone', 'R4', 24)], res[('alone again', 'R4', 24)]
    say(f"  R4/24 alone, again at the end over the first time: step {b['step'] / a['step']:.2f}, diagnostics {b['diag'] / a['diag']:.2f}")
    a = res[('alone', 'R4', 16)]
    for i in range(4):
        t = res[('together', 'R4', 16, i)]
        say(f"  R4/16, job {i + 1} of four: step {t['step'] / a['step']:.2f}, diagnostics {t['diag'] / a['diag']:.2f}")
    say(f'end: {pmset()}')
    say('busy processes at the end: ' + busy())
    out = sys.argv[1]
    with open(os.path.join(out, 'dev_timing_jobs.out'), 'x', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    with open(os.path.join(out, 'dev_timing_jobs.json'), 'x', encoding='utf-8') as f:
        json.dump({' '.join(map(str, k)): v for k, v in res.items()}, f, indent=1)


if __name__ == '__main__':
    if sys.argv[1] == 'one':
        one(sys.argv[2], int(sys.argv[3]), float(sys.argv[4]))
    else:
        main()
