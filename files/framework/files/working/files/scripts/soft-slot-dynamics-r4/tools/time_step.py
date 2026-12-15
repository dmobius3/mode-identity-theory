"""The cost of one step of the time arm's splitting with the FFT cubic, at C3's slot (R4) at N = 16 and N = 32, on a
random state of norm 0.5 with v = i sqrt(50) c. No point is read: no continuation, no member state, no fit. Run against
the MIT checkout at the pin, one BLAS thread. Usage: python3 -I -B tools/time_step.py <MIT checkout>"""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import sys, time, subprocess
import numpy as np
MIT = sys.argv[1]
RUN = os.path.join(MIT, 'files/tools/files/openwave/files/m8-20-1/run')
sys.path.insert(0, RUN)
import member as mb, loader as ld, timearm as ta  # noqa: E402
head = subprocess.run(['git', '-C', MIT, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
print(f'MIT checkout {head}; {time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}')
slot = ld.FROZEN['cases'][ld.CASES['C3']]['slot']
for N, h, n in ((16, 0.05814318277984338, 400), (32, 0.025123314318710174, 200)):
    S = mb.Slot(slot, N)
    rng = np.random.default_rng(1)
    c = rng.normal(size=S.B.m) + 1j * rng.normal(size=S.B.m)
    c *= 0.5 / np.linalg.norm(c)
    v = 1j * np.sqrt(50.0) * c
    ta.strang(c.copy(), v.copy(), h, 5, S.e, S.X.cubic)
    t0 = time.perf_counter()
    ta.strang(c.copy(), v.copy(), h, n, S.e, S.X.cubic)
    dt = (time.perf_counter() - t0) / n
    print(f'slot {slot}, N = {N}: m = {S.B.m}; the splitting at h = {h:.6f}, {n} steps: {dt * 1e3:.2f} ms a step')
