import sys, numpy as np
sys.path.insert(0, "/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_a2/m8_20_1/tier1")
import tier1 as T
import readcore as rc
def show(spec):
    C = T.context(spec['eps']); g = C['targets'][0]; b, gam = g['b'], g['c'].real
    X = T.trajectories(C, spec)
    dw = spec.get('dw', 0.0)
    import member as mb, math
    scale = mb.DELTA * spec.get('dfac', 1.0) * math.sqrt(1 + C['lam'])
    runs = T.lab_runs(X, C['t'], C['c0'], C['wc'], scale, dw)
    trajs, rot = mb.to_frame(runs, scale, C['c0'], C['lam'], C['dt'], C['P'])
    fit = rc.Fit(trajs, C['dt'])
    lams = np.sort_complex(fit.lam[fit.admitted()])
    rel = [f"({(abs(z.real)-gam)/b:+.3f},{z.imag/b:+.3f})" for z in lams]
    print(spec, ' '.join(rel), flush=True)
for sd in (1, 2):
    for eta in (1e-6, 1e-5, 1e-4):
        show(dict(eps=2.0, kind='drift', eta=eta, seed=sd))
for dw in (1e-7, 1e-6, 1e-5):
    show(dict(eps=2.0, kind='frame', dw=dw))
for kk in (1e3, 1e4):
    show(dict(eps=2.0, kind='cubic', kappa=kk))
for f in (1, 2, 4):
    show(dict(eps=2.0, kind='step_ne', f=f))
