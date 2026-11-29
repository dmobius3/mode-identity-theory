"""Development: the timing run for the cost (DRIVER_PLAN.md, the development runs in this step, and its cost section),
with no member continued or evolved. For each slot and cutoff the controls and the members use, a fresh process builds
the prototype's Slot and measures:
- one step of the splitting with the FFT cubic, after a warm-up step;
- one step with the cubic off;
- one diagnostics call, the energy and the charges;
- the builds of the basis with its FFT cubic and of the dense functional;
- the peak memory.

Its state is a development multi-level state, from development seed 7300404 through the prototype's multi_level. The
rigid slots also give the step at the rigid point, kappa = 1, by the design's section 5 formula alone.

From these timings, loader.duration and the prototype's schedules it writes the cost (INFERRED) of:
- the registered controls, splitting only;
- the dry run;
- the members' runs, against the terms' COMPUTE.

Every count is at the step the design's formula gives a development state, and a member's at the free-field step, so
the counts are estimates, not bounds.

Usage: python3 -I -B -u dev_timing.py            the whole run
       python3 -I -B dev_timing.py one SLOT N    one measurement, in its own process"""
import json
import math
import os
import resource
import subprocess
import sys
import time

QUAL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARM = os.path.join(QUAL, 'prototype')
SEED = 7300404
PAIRS = [(s, N) for N in (16, 24) for s in ('R1', 'R2', 'R3', 'R4', 'R5')] + [(s, 32) for s in ('R2', 'R4', 'R5')]
TIMEOUT = 1800


def one(slot, N):
    sys.path.insert(0, ARM)
    import numpy as np
    import controls as ct          # the prototype's helpers, read only
    from instrument import functional as fn
    t0 = time.perf_counter()
    S = ct.Slot(slot, N)
    build = time.perf_counter() - t0
    t0 = time.perf_counter()
    S.F = fn.Functional(S.B)
    build_dense = time.perf_counter() - t0
    D = S.D
    rng = np.random.default_rng([SEED, ct.SID[slot], N])
    c, v = ct.multi_level(S, rng)
    h, cbar, wbar = ct.step5(S, D.energy(c, v), ct.REG)
    out = dict(slot=slot, N=N, m=int(S.B.m), r=int(S.B.r), levels=len(S.B.levels), spinorial=bool(S.quat),
               h_ml=h, wbar_ml=wbar, cbar_ml=cbar, build=build, build_dense=build_dense)
    if slot in ('R1', 'R3'):
        phi = ct.on_level(S, np.random.default_rng([SEED, ct.SID[slot], N, 1]), S.low, 1.0)
        Om = float(np.sqrt(S.lam0 + 1.0))
        out['h_rig'], _, out['wbar_rig'] = ct.step5(S, D.energy(phi, 1j * Om * phi), ct.REG)
    c1, v1 = ct.evolve('strang', c, v, h, 1, S, S.X.cubic, None)
    t0 = time.perf_counter()
    ct.evolve('strang', c1, v1, h, 20, S, S.X.cubic, None)
    out['t_fft'] = (time.perf_counter() - t0) / 20
    t0 = time.perf_counter()
    ct.evolve('strang', c1, v1, h, 2000, S, ct.ZERO, None)
    out['t_zero'] = (time.perf_counter() - t0) / 2000
    t0 = time.perf_counter()
    for _ in range(5):
        D.energy(c1, v1), D.charges(c1, v1)
    out['t_diag'] = (time.perf_counter() - t0) / 5
    out['peak_gb'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == 'darwin' else 1024) / 1e9
    print(json.dumps(out))


def free_h0(N):
    return 1.6 / math.sqrt(N * (N + 2))


def cost(T):
    """The INFERRED cost in core-seconds of each part, from the timings T[(slot, N)]."""
    sys.path.insert(0, QUAL)
    import loader as ld
    import score
    parts = {}
    # the controls, splitting only, at N = 16 and 24: multi-level states in R1 to R5; rigid families in R1 and R3
    for N in (16, 24):
        for s in ('R1', 'R2', 'R3', 'R4', 'R5'):
            t = T[(s, N)]
            K = math.ceil(20.0 / t['h_ml'])
            maps = 4 if t['spinorial'] else 3
            parts[f'controls 4, 7, 8 on {s}/{N}'] = K * (2 + maps) * t['t_fft'] + 200 * t['t_diag']
            parts[f'control 9 energy order on {s}/{N}'] = K * (8 + 16 + 32) * t['t_fft'] + 600 * t['t_diag']
        for s in ('R1', 'R3'):
            t = T[(s, N)]
            K0, K6 = 2000.0 / t['h_rig'], math.ceil(100.0 / t['h_rig'])
            parts[f'control 5 and 9 drift on {s}/{N}'] = 64 * K0 * t['t_fft'] + 6 * 10000 * t['t_diag']
            parts[f'control 6 on {s}/{N}'] = 63 * K6 * t['t_fft']
    # the dry run: the same runs with the cubic off, and the charges over the most steps of any member's run
    rows = [(stem, N, eps, ld.duration(ld.load(stem, N, eps)), score.has_ladder(dict(member=stem, N=N, eps=eps))) for stem, N, eps in ld.reads()]
    slot_of = {'C2a': 'R4', 'C2a_R5': 'R5', 'C2b': 'R2', 'C3': 'R4', 'P5': 'R4', 'C3R_R4': 'R4', 'T3_R4': 'R4'}
    for N in (16, 24):
        dry = 0.0
        for s in ('R1', 'R2', 'R3', 'R4', 'R5'):
            t = T[(s, N)]
            K = math.ceil(20.0 / t['h_ml'])
            dry += K * (2 + (4 if t['spinorial'] else 3) + 63) * t['t_zero'] + 800 * t['t_diag']
        for s in ('R1', 'R3'):
            t = T[(s, N)]
            dry += (64 * 2000.0 / t['h_rig'] + 63 * math.ceil(100.0 / t['h_rig'])) * t['t_zero'] + 6 * 10000 * t['t_diag']
        top = max((r for r in rows if r[1] == N), key=lambda r: r[3] / (free_h0(N) / (32 if r[4] else 1)))
        t = T[(slot_of[top[0]], N)]
        f = 32 if top[4] else 1
        dry += top[3] / (free_h0(N) / f) * t['t_zero'] + top[3] / free_h0(N) * t['t_diag']
        parts[f'the dry run at {N}'] = dry
    # the members' runs, as the terms' COMPUTE counts them: two runs per direction, at the free-field step and its ladder
    k_of = {'C3': 3, 'T3_R4': 2}
    for stem, N, eps, Tm, lad in rows:
        t = T[(slot_of[stem], N)]
        k = k_of.get(stem, 1)
        steps = sum(Tm / (free_h0(N) / f) for f in ((1, 8, 16, 32) if lad else (1,)))
        obs = (4 if lad else 1) * Tm / free_h0(N)
        x = 2 * k * (steps * t['t_fft'] + obs * t['t_diag'])
        if N == 16:
            x += 2 * k * (Tm / free_h0(N)) * (t['t_fft'] + t['t_diag'])      # Verlet's cross-check at h0
        parts[f'member {stem}'] = parts.get(f'member {stem}', 0.0) + x
    return parts


def main():
    res = {}
    for s, N in PAIRS:
        t0 = time.perf_counter()
        try:
            r = subprocess.run([sys.executable, '-I', '-B', os.path.abspath(__file__), 'one', s, str(N)], cwd=os.path.dirname(os.path.abspath(__file__)),
                               capture_output=True, text=True, timeout=TIMEOUT)
            ok = r.returncode == 0
            row = json.loads(r.stdout.strip().splitlines()[-1]) if ok else dict(error=r.stderr.strip().splitlines()[-1][:200])
        except subprocess.TimeoutExpired:
            row = dict(error=f'timed out after {TIMEOUT} s')
        row['wall'] = time.perf_counter() - t0
        res[(s, N)] = row
        if 'error' in row:
            print(f'{s} N={N}: {row["error"]} ({row["wall"]:.0f} s)', flush=True)
        else:
            print(f"{s} N={N}: m {row['m']}, r {row['r']}; build {row['build']:.1f} s, dense {row['build_dense']:.1f} s; "
                  f"h0 {row['h_ml']:.4f} (w-bar {row['wbar_ml']:.1f})" + (f", rigid h0 {row['h_rig']:.4f}" if 'h_rig' in row else '')
                  + f"; step {row['t_fft'] * 1e3:.2f} ms, cubic off {row['t_zero'] * 1e6:.1f} us, diagnostics {row['t_diag'] * 1e3:.2f} ms; "
                  f"peak {row['peak_gb']:.2f} GB ({row['wall']:.0f} s)", flush=True)
    if any('error' in r for r in res.values()):
        print('the cost is not computed: a measurement failed', flush=True)
        return False
    parts = cost(res)
    print('the cost (INFERRED), core-hours:', flush=True)
    for k, v in parts.items():
        print(f'  {k}: {v / 3600:.2f}', flush=True)
    groups = dict(controls=sum(v for k, v in parts.items() if k.startswith('control')), dry=sum(v for k, v in parts.items() if k.startswith('the dry')),
                  members=sum(v for k, v in parts.items() if k.startswith('member')))
    for k, v in groups.items():
        print(f'in all, {k}: {v / 3600:.1f} core-hours', flush=True)
    print(f'in all: {sum(groups.values()) / 3600:.1f} core-hours, about {sum(groups.values()) / 3600 / 4:.1f} hours of wall time at four single-thread jobs', flush=True)
    return True


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'one':
        one(sys.argv[2], int(sys.argv[3]))
    else:
        sys.exit(0 if main() else 1)
