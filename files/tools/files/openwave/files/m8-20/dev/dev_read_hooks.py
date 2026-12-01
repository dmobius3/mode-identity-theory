"""Development: the read's additions of DRIVER_PLAN.md item 2 (member.pair_runs' stepper and hooks, window_bound and
krein_signs), on a development multi-level state in R4 at N = 8, from development seed 7301010. No member, no rigid
family and no stored record: the state is a random unit vector across the slot's levels, carried as if it were a
standing wave, which it is not, since only the hooks are tested here.

The checks:
- the hooks change no observation: the splitting's runs with and without a record are equal, byte for byte;
- the recorded largest ||c||^2 is the step bound's guard's own maximum: a ceiling 1e-12 below it stops the run, and one
  1e-12 above it does not;
- control 1, the FFT cubic against the pinned one, within 1e-11 at each run's first, middle and last observations;
- control 7's charges at every observation, the first the start's;
- Verlet's cross-check runs under the same record, and differs from the splitting;
- the window bound at h0 and C-bar is the design's 1.6;
- the Krein switch: off by default, and on, every imaginary group's sign flipped, with None at a real group.

Usage: python3 -I -B dev_read_hooks.py"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import member as mb  # noqa: E402
import timearm as ta  # noqa: E402
import readcore as rc  # noqa: E402

SEED = 7301010           # a development seed, used by no other run
SLOT, N = 'R4', 8
NSTEPS, EVERY = 300, 5


def main():
    res = []

    def c(name, ok, det):
        res.append(bool(ok))
        print(f'{"PASS" if ok else "FAIL"}  {name}: {det}', flush=True)

    rng = np.random.default_rng(SEED)
    S = mb.Slot(SLOT, N)
    c0 = rng.normal(size=S.B.m) + 1j * rng.normal(size=S.B.m)
    c0 *= 0.3 / np.linalg.norm(c0)
    lam = S.lam0 + 0.09
    w = np.sqrt(lam)
    H0 = S.D.energy(c0, 1j * w * c0)
    h0, cbar, wbar = mb.step5(S, H0)
    dirs = []
    for _ in range(2):
        dc, dv = rng.normal(size=S.B.m) + 1j * rng.normal(size=S.B.m), rng.normal(size=S.B.m) + 1j * rng.normal(size=S.B.m)
        nrm = np.sqrt(np.vdot(dc, dc).real + np.vdot(dv, dv).real)
        dirs.append((dc / nrm, dv / nrm))
    print(f'{SLOT} N = {N}, m = {S.B.m}; seed {SEED}; h0 {h0:.6f}, C-bar {cbar:.6f}; {NSTEPS} steps observed every {EVERY}', flush=True)
    plain, _ = mb.pair_runs(S, c0, lam, dirs, h0, NSTEPS, EVERY, cbar)
    rec = []
    hooked, _ = mb.pair_runs(S, c0, lam, dirs, h0, NSTEPS, EVERY, cbar, record=rec)
    same = all(np.array_equal(a[k][j], b[k][j]) for a, b in zip(plain, hooked) for k in (0, 1) for j in (0, 1))
    c('the hooks change no observation', same and len(rec) == 4, f'{len(rec)} runs, each {rec[0]["observations"]} observations, equal byte for byte')
    # the largest ||c||^2: the guard's own maximum
    dc, dv = dirs[0]
    scale = mb.DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)
    cm = rec[0]['cmax']
    stop_below = stop_above = False
    try:
        ta.strang(c0 + scale * dc, 1j * w * c0 + scale * dv, h0, NSTEPS, S.e, S.X.cubic, cbar=cm * (1 - 1e-12))
    except ta.Ceiling:
        stop_below = True
    try:
        ta.strang(c0 + scale * dc, 1j * w * c0 + scale * dv, h0, NSTEPS, S.e, S.X.cubic, cbar=cm * (1 + 1e-12))
    except ta.Ceiling:
        stop_above = True
    obs_max = max(float(np.vdot(x, x).real) for x in hooked[0][0][0].T)
    c('the largest ||c||^2 is the guard\'s', stop_below and not stop_above and cm >= obs_max,
      f'{cm:.12e}: a ceiling 1e-12 below stops the run, 1e-12 above does not; the observed states reach {obs_max:.12e}')
    worst = max(d for r in rec for _, d in r['c1'])
    picks = rec[0]['c1']
    c('control 1 at the first, middle and last observations', all(len(r['c1']) == 3 for r in rec) and worst <= 1e-11,
      f'at observations {[i for i, _ in picks]} of {rec[0]["observations"]}: at most {worst:.1e}')
    first = S.D.charges(c0 + scale * dc, 1j * w * c0 + scale * dv)
    c("control 7's charges at every observation", all(len(r['charges']) == r['observations'] for r in rec) and rec[0]['charges'][0] == first,
      f'{len(rec[0]["charges"][0])} charges at each of {rec[0]["observations"]} observations, the first the start\'s')
    vrec = []
    ver, _ = mb.pair_runs(S, c0, lam, dirs, h0, NSTEPS, EVERY, cbar, stepper='verlet', record=vrec)
    differs = not np.array_equal(ver[0][0][0], hooked[0][0][0])
    finite = all(np.all(np.isfinite(x)) for p in ver for (cs, vs) in p for x in (cs, vs))
    c("Verlet's cross-check under the same record", len(vrec) == 4 and all(r['stepper'] == 'verlet' for r in vrec) and differs and finite,
      f"{len(vrec)} runs, finite, differing from the splitting's by up to {np.abs(ver[0][0][0] - hooked[0][0][0]).max():.1e}")
    wb = mb.window_bound(S, h0, cbar)
    c('the window bound at h0 and C-bar', abs(wb - 1.6) <= 1e-12, f'{wb:.15f}; at h0/8 with the run\'s own ||c||^2, {mb.window_bound(S, h0 / 8, cm):.6f}')

    class StandInFit:
        modes = np.eye(6)[:, :4]
    form = np.diag([1.0, 1.0, -1.0, -1.0, 1.0, 1.0])
    members, groups = {0: [0, 1], 1: [2, 3], 2: [4, 5]}, [dict(cls='imag'), dict(cls='imag'), dict(cls='real')]
    on, off = mb.krein_signs(dict(B=form), StandInFit, members, groups, flip=True), mb.krein_signs(dict(B=form), StandInFit, members, groups)
    c('the Krein switch', off == [(1, True), (-1, True), None] and on == [(-1, True), (1, True), None], f'off {off}, on {on}')
    print(f'{sum(res)} of {len(res)} checks pass')
    return all(res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
