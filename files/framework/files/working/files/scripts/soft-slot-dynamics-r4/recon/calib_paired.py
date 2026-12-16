"""Before the mirror read's freeze, off the record: the paired draw at C3, eps = 2, at the cutoff on the command line.
Each stored set of three directions, the record's (fixed.json, by c3_read.setup) and, at N = 32, the two-way read's
sets 1 to 7 (its set files), is taken back to member.directions' frame: each direction (dc, dv) to the real vector
y = [dc, dv - i w dc], scaled to the norm member.directions gives x before its last steps, sqrt(2). To each, one unit
vector on the forward-decaying triple is added, B_d O[:, i], with B_d member.target_basis of that triple and O a
Haar-random orthogonal 3 x 3 matrix; then member.directions' last steps: the lab frame, member.charge_free, the
normalization. At N = 16, where no two-way set exists, sets 1 to 7 are stand-ins drawn by member.directions from
guard.member_rng(20261215, 'directions', 'R4', 16, 'C3', 2.0, d). Per set, FRAMES throwaway frames,
numpy.random.default_rng([424242, 7, d, j]) with d = 0 for the record's set, never a registered seed. Measures both
triples' excitation as member.excitation does, and in an orthonormal basis of each eigenspace; checks the measure
against member.excitation itself on the first frames; checks that member.directions' steps, given the stored direction
alone, give it back, and that the charge removal moves neither part. Evolves nothing."""
import json, os, sys, time
import numpy as np
BENCH = '/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_r4'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BENCH)
import c3_read as c3  # noqa: E402
mb, fn, guard = c3.mb, c3.mb.fn, c3.guard
N, FRAMES = int(sys.argv[1]), int(sys.argv[2])
RUN = os.path.join(BENCH, 'out', 'twoway_20261215T161409Z')
t0 = time.time()
P = c3.setup(N, lambda m: print(m, flush=True))
print('setup %.0f s' % (time.time() - t0), flush=True)
S, c0, lam, rec, tg = P['S'], P['c0'], P['lam'], P['rec'], P['targets'][0]
A, V, ev = rec['A'], rec['r']['V'], np.asarray(rec['r']['lam'])
g = complex(np.mean(ev[tg['idx']]))
mine = [gr for gr in rec['r']['groups'] if abs(complex(gr['centre']) + g.conjugate()) < 1e-6]
assert len(mine) == 1
mirror = dict(tg, idx=[int(j) for j in mine[0]['idx']])
grp = {'target': tg, 'mirror': mirror}
print('target', tg['idx'], '| mirror', mirror['idx'], flush=True)
m = S.B.m
w = np.sqrt(lam)
Bd = mb.target_basis(rec, mirror['idx'])


def coef_map(t):
    Vg = V[:, t['idx']]
    U = np.linalg.svd(A - complex(np.mean(ev[t['idx']])) * np.eye(A.shape[0]))[0]
    L = U[:, -len(t['idx']):]
    return np.linalg.solve(L.conj().T @ Vg, L.conj().T), np.linalg.qr(Vg)[1]


maps = {k: coef_map(t) for k, t in grp.items()}
for k in grp:
    print(k, "eigenvector basis's singular values", ['%.4f' % s for s in np.linalg.svd(V[:, grp[k]['idx']], compute_uv=False)], flush=True)


def measure(dirs):
    X = np.array([np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)]) for dc, dv in dirs]).T
    return {k: (np.linalg.svd(M @ X, compute_uv=False), np.linalg.svd(Rg @ (M @ X), compute_uv=False)) for k, (M, Rg) in maps.items()}


def haar(rng):
    Qm, Rm = np.linalg.qr(rng.normal(size=(3, 3)))
    return Qm * np.sign(np.diag(Rm))


def back(dc, dv):
    """A direction in member.directions' frame: the real vector x with dc = zeta, dv = zdot + i w zeta."""
    return np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)])


def finish(x):
    """member.directions' steps after x: the lab frame, member.charge_free, the normalization; and how far the charge
    removal moved x, relative to its norm."""
    zeta, zdot = fn.to_complex(x[:2 * m]), fn.to_complex(x[2 * m:])
    dc, dv = zeta, zdot + 1j * w * zeta
    q, p = fn.to_real(dc), fn.to_real(dv)
    dq, dp = mb.charge_free(S, c0, 1j * w * c0, q, p)
    moved = np.linalg.norm(np.concatenate([dq - q, dp - p])) / np.linalg.norm(np.concatenate([q, p]))
    dc, dv = fn.to_complex(dq), fn.to_complex(dp)
    nrm = np.sqrt(np.vdot(dc, dc).real + np.vdot(dv, dv).real)
    return (dc / nrm, dv / nrm), moved


def stored(d):
    if d == 0:
        return P['dirs']
    if N == 32:
        st = json.load(open(os.path.join(RUN, 'set_%d.json' % d)))['directions']
        return [(np.array([complex(*z) for z in s[0]]), np.array([complex(*z) for z in s[1]])) for s in st]
    return mb.directions(S, rec, c0, lam, list(tg['idx']), 3, guard.member_rng(20261215, 'directions', 'R4', N, 'C3', 2.0, d))


out, t1 = {}, time.time()
for d in range(0, 8):
    olds = stored(d)
    xs = [np.sqrt(2) * back(dc, dv) / np.linalg.norm(back(dc, dv)) for dc, dv in olds]
    again = [finish(x) for x in xs]
    back_dev = max(max(np.max(np.abs(a[0][0] - o[0])), np.max(np.abs(a[0][1] - o[1]))) for a, o in zip(again, olds))
    old = measure(olds)
    rows, moved = [], [a[1] for a in again]
    for j in range(FRAMES):
        O = haar(np.random.default_rng([424242, 7, d, j]))
        new = []
        for i, x in enumerate(xs):
            dn, mv = finish(x + Bd @ O[:, i])
            new.append(dn)
            moved.append(mv)
        mm = measure(new)
        if j < 2:
            share, values = mb.excitation(rec, new, lam, [tg, mirror])
            dev = max(abs(x - y) / y for x, y in zip(list(mm['target'][0]) + list(mm['mirror'][0]), values[0] + values[1]))
            assert dev < 1e-8, dev
        rows.append({k: [list(map(float, mm[k][0])), list(map(float, mm[k][1]))] for k in grp})
    s3 = {k: [r[k][0][2] for r in rows] for k in grp}
    s3o = {k: [r[k][1][2] for r in rows] for k in grp}
    s1 = {k: [r[k][0][0] for r in rows] for k in grp}
    out[d] = dict(back_dev=float(back_dev), moved=float(max(moved)), old={k: [list(map(float, old[k][0])), list(map(float, old[k][1]))] for k in grp},
                  frames=rows)
    print(('set %s: the steps give the stored direction back within %.1e; the charge removal moves at most %.1e | old: growing %s, '
           'decaying %s') % ('record' if d == 0 else d, back_dev, max(moved), ['%.3g' % v for v in old['target'][0]],
                             ['%.3g' % v for v in old['mirror'][0]]), flush=True)
    for k in grp:
        print(('   paired %-6s: s1 median %.4f | s3 min %.2e median %.2e max %.2e | orthonormal s3 min %.2e median %.2e') % (
            k, np.median(s1[k]), min(s3[k]), np.median(s3[k]), max(s3[k]), min(s3o[k]), np.median(s3o[k])), flush=True)
    for line in (5e-3, 1e-2, 2e-2):
        print('   line %.0e: both triples clear it in %.3f of the frames' % (line, np.mean([min(r['target'][0][2], r['mirror'][0][2]) >= line for r in rows])), flush=True)
json.dump(dict(N=N, frames=FRAMES, sets={str(k): v for k, v in out.items()}), open(os.path.join(HERE, 'calib_paired_n%d.json' % N), 'w'), indent=1)
print('done %.0f s (the draws %.0f s)' % (time.time() - t0, time.time() - t1), flush=True)
