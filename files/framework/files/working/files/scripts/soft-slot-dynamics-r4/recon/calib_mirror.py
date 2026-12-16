"""Before the mirror read's freeze, off the record: what the draw over both triples gives the two triples' excitation at
C3, eps = 2, at the cutoff on the command line. Draws sets of three directions from throwaway streams,
numpy.random.default_rng([424242, kind, i]), never a registered seed: member.directions at the target's indices alone
(the arm's draw, kind 0), at the target's and the mirror's together (kind 1), and, kind 2, with the target half
built from one Haar-random orthonormal frame per triple, by a replica of member.directions' steps, checked bit for bit
against member.directions on a Gaussian target half. Measures each set as member.excitation
does, with each group's left null space computed once; checks that against member.excitation itself on the first sets.
Also gives each triple's eigenvector basis's singular values, and the excitation measured in an orthonormal basis of
each eigenspace, which does not depend on numpy's choice of eigenvectors. Evolves nothing."""
import json, os, sys, time
import numpy as np
BENCH = '/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_r4'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BENCH)
import c3_read as c3  # noqa: E402
mb = c3.mb
fn = mb.fn
N, SETS = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
P = c3.setup(N, lambda m: print(m, flush=True))
print('setup %.0f s' % (time.time() - t0), flush=True)
S, c0, lam, rec, tg = P['S'], P['c0'], P['lam'], P['rec'], P['targets'][0]
A, V, ev = rec['A'], rec['r']['V'], np.asarray(rec['r']['lam'])
g = complex(np.mean(ev[tg['idx']]))
near = sorted(range(len(ev)), key=lambda j: abs(ev[j] + g.conjugate()))[:3]
groups = [(complex(gr['centre']), gr['cls'], [int(j) for j in gr['idx']]) for gr in rec['r']['groups']]
mine = [x for x in groups if abs(x[0] + g.conjugate()) < 1e-6]
print('target', tg['idx'], 'centre', g, '| record groups at minus it:', mine, '| nearest three:', sorted(near), flush=True)
assert len(mine) == 1 and sorted(mine[0][2]) == sorted(near), 'the mirror group is not the nearest three'
mirror = dict(tg, idx=mine[0][2])
grp = {'target': tg, 'mirror': mirror}


def coef_map(t):
    """member.excitation's map from a direction's real rotating-frame vector to its coefficients on group t."""
    Vg = V[:, t['idx']]
    U = np.linalg.svd(A - complex(np.mean(ev[t['idx']])) * np.eye(A.shape[0]))[0]
    L = U[:, -len(t['idx']):]
    return np.linalg.solve(L.conj().T @ Vg, L.conj().T), np.linalg.qr(Vg)[1]


maps = {k: coef_map(t) for k, t in grp.items()}
for k in grp:
    print(k, "eigenvector basis's singular values", ['%.4f' % s for s in np.linalg.svd(V[:, grp[k]['idx']], compute_uv=False)], flush=True)
w = np.sqrt(lam)


def measure(dirs):
    X = np.array([np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)]) for dc, dv in dirs]).T
    out = {}
    for k in grp:
        M, Rg = maps[k]
        alpha = M @ X
        out[k] = (np.linalg.svd(alpha, compute_uv=False), np.linalg.svd(Rg @ alpha, compute_uv=False))
    return out


def haar(rng):
    """A Haar-random 3 x 3 orthogonal matrix: QR of a Gaussian matrix, R's diagonal made positive."""
    Qm, Rm = np.linalg.qr(rng.normal(size=(3, 3)))
    return Qm * np.sign(np.diag(Rm))


def draw(idx, rng, frames):
    """member.directions' steps, k = 3, with the target half either Gaussian in target_basis(idx), as the arm draws it,
    or, with frames, one orthonormal frame per triple: a_i = B_g O_g[:, i] + B_d O_d[:, i], O drawn first per set."""
    m = S.B.m
    Qt, Qs = mb.target_basis(rec, idx), mb.outside_basis(rec, idx)
    if frames:
        Bg, Bd = mb.target_basis(rec, tg['idx']), mb.target_basis(rec, mirror['idx'])
        Og, Od = haar(rng), haar(rng)
    out = []
    for i in range(3):
        a = (Bg @ Og[:, i] + Bd @ Od[:, i]) if frames else Qt @ rng.normal(size=Qt.shape[1])
        b = rng.normal(size=4 * m)
        b = b - Qs @ (Qs.T @ b)
        x = a / np.linalg.norm(a) + b / np.linalg.norm(b)
        zeta, zdot = fn.to_complex(x[:2 * m]), fn.to_complex(x[2 * m:])
        dc, dv = zeta, zdot + 1j * w * zeta
        dq, dp = mb.charge_free(S, c0, 1j * w * c0, fn.to_real(dc), fn.to_real(dv))
        dc, dv = fn.to_complex(dq), fn.to_complex(dp)
        nrm = np.sqrt(np.vdot(dc, dc).real + np.vdot(dv, dv).real)
        out.append((dc / nrm, dv / nrm))
    return out


both = list(tg['idx']) + list(mirror['idx'])
for i in range(2):
    mine_d = draw(both, np.random.default_rng([424242, 9, i]), False)
    arm_d = mb.directions(S, rec, c0, lam, both, 3, np.random.default_rng([424242, 9, i]))
    same = all(np.array_equal(x[0], y[0]) and np.array_equal(x[1], y[1]) for x, y in zip(mine_d, arm_d))
    print('the replica of member.directions gives its directions bit for bit:', same, flush=True)
    assert same
res = {0: [], 1: [], 2: []}
for kind in (0, 1, 2):
    for i in range(SETS):
        rng = np.random.default_rng([424242, kind, i])
        if kind == 2:
            dirs = draw(both, rng, True)
        else:
            dirs = mb.directions(S, rec, c0, lam, list(tg['idx']) + ([] if kind == 0 else list(mirror['idx'])), 3, rng)
        m = measure(dirs)
        if i < 2:
            share, values = mb.excitation(rec, dirs, lam, [tg, mirror])
            dev = max(abs(a - b) / b for a, b in zip(list(m['target'][0]) + list(m['mirror'][0]), values[0] + values[1]))
            print('kind %d set %d against member.excitation: largest relative difference %.1e' % (kind, i, dev), flush=True)
            assert dev < 1e-8
        res[kind].append({k: [list(map(float, m[k][0])), list(map(float, m[k][1]))] for k in grp})
    print('kind %d: %d sets, %.0f s' % (kind, SETS, time.time() - t0), flush=True)


def q(xs, p):
    return float(np.quantile(xs, p))


summary = {}
for kind in (0, 1, 2):
    for k in grp:
        for b, name in ((0, 'excitation'), (1, 'orthonormal')):
            s3 = [r[k][b][2] for r in res[kind]]
            s1 = [r[k][b][0] for r in res[kind]]
            summary['%d %s %s' % (kind, k, name)] = dict(s1_median=q(s1, 0.5), s3_q01=q(s3, 0.01), s3_q05=q(s3, 0.05),
                                                       s3_q10=q(s3, 0.1), s3_median=q(s3, 0.5), s3_max=max(s3))
            print('kind %d %-6s %-11s  s1 median %.4f | s3 1%% %.2e 5%% %.2e 10%% %.2e median %.2e max %.2e' % (
                kind, k, name, q(s1, 0.5), q(s3, 0.01), q(s3, 0.05), q(s3, 0.1), q(s3, 0.5), max(s3)), flush=True)
lines = {}
from math import comb
for kind in (1, 2):
    for line in (1e-3, 2e-3, 5e-3, 7.1e-3, 1e-2, 2e-2, 5e-2):
        clear = float(np.mean([min(r['target'][0][2], r['mirror'][0][2]) >= line for r in res[kind]]))
        p5 = sum(comb(7, j) * clear ** j * (1 - clear) ** (7 - j) for j in range(5, 8))
        lines['%d %g' % (kind, line)] = dict(per_set=clear, all_seven=clear ** 7, at_least_five=p5)
        print('kind %d line %.1e: a set clears it with both triples %.3f; all seven %.3f; at least five of seven %.3f' % (
            kind, line, clear, clear ** 7, p5), flush=True)
json.dump(dict(N=N, sets=SETS, summary=summary, lines=lines, sets_kind0=res[0][:50], sets_kind1=res[1][:50], sets_kind2=res[2][:50]),
          open(os.path.join(HERE, 'calib_mirror_n%d.json' % N), 'w'), indent=1)
print('done %.0f s' % (time.time() - t0), flush=True)
