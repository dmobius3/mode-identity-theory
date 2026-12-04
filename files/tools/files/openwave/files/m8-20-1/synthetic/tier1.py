"""M8.20.1, Tier 1 (bench, 2026-12-04): the read on synthetic systems carrying the stages test 2's systems lacked.

Purely synthetic. No member is continued or evolved, and C3's stored operator is not stepped. From the pinned record this
reads only what test 2 reads (each point's stored groups, generalized kernel, tolerances b_g and duration, through
loader.py and test_read.stored) and, for C3 at eps = 2, N = 16, the h0 its registered read used (fixed.json) and that
read's admission message (point.json). The read is member.py's and readcore.py's at the pin, imported read-only.

The systems. At C3, N = 16, eps = 2 and 0.25, a linear Hamiltonian system carries every stored group, slow and fast, as
test 2's does, but on the octahedral group's isotypic decomposition, stage (iv): a group of size 3 is one degree of
freedom of the three-dimensional sector T, of size 2 one of E, of size 1 one of A, of size 5 one of T and one of E at its
frequency; three of the generalized kernel's chains are one degree of freedom of T (as a triplet of charges would be),
the rest are in A with the two weak directions. The lab frame's complex structure commutes with the group, as the phase
commutes with a member's spatial symmetries. Each sector is mixed by its own random symplectic map, so every map the
dynamics uses is I_d (x) X on each sector and the stored triple is held exactly, by Schur's lemma. The directions are
drawn as test 2 draws them (test_read.System.directions), without regard to the sectors. The lab frame, the pair, the
demodulation at the measured rotation, the projection, the fit and the floor are test 2's and the read's.

Every random form the stages add (the step's split, the drift's Q_k, the quartic) is drawn in canonical coordinates with
no part on the generalized kernel's or the weak directions' degrees of freedom, so that the kernel's chains and the weak
directions stay exact: a member's kernel comes from its continuous symmetries, which leave its Hamiltonian, and a step
that keeps them, free of the orbit coordinates, and the registered read held six slow eigenvalues at h0. (Run 1 drew
them in the mixed coordinates, touching the kernel, and its reads of those stages let extra slow eigenvalues in.)

The stages, each alone and then together:
- exact: the flow, sampled every h0: test 2 with (iv) alone, at two direction seeds;
- (i) step: a Strang splitting of the Hamiltonian into two parts that do not commute, both equivariant, as the member's
  splitting is to rounding (control 1), stepped at h0/f, f = 1, 2, 4, 8, 16, 32, observed every h0; the split's size set
  so the median relative error of the fast groups' eigenvalues at h0 is 9.1e-5, the geometric middle of the terms'
  3.6e-5 to 2.3e-4; and, as a contrast, a split that breaks the symmetry, set alike;
- (ii) drift: the linearization varying in time, equivariantly, as the base state's oscillation about the step's own
  relative equilibrium would vary it: G(t) = G + eta / sqrt(K) sum_k cos(Omega_k t + phi_k) Q_k, each Q_k equivariant
  and Hamiltonian at |Q_k| = |G| sector by sector, Omega_k the A sector's K frequencies, taken to first order in eta over
  each observation interval (Duhamel); and the frame, the perturbation turning faster than the carrier by dw, so the
  demodulation at the carrier's measured rotation is off by dw;
- (iii) cubic: an equivariant quartic potential on the T sector's positions, its rate kappa a^2 at relative amplitude a,
  kappa in units of kappa_m = eps / (2 sqrt(lambda)), the carrier's own shift (INFERRED scale), at delta and delta / 2,
  stepped by Strang with the exact linear flow at h0/16;
- together: (i) to (iv) on the ladder, the drift and the frame scaled by (h/h0)^2, at two direction seeds: (T1) at the
  sizes the step's drift sets by the chain stated in main() (INFERRED); (T2) the drift and the frame at the largest sizes
  of their scans at which the eps = 2 read still holds six slow eigenvalues, scaled to eps = 0.25 as the chain scales
  them, the cubic at kappa_m; (T3) T2 with the cubic at 1e4 kappa_m, which does not fall with the step;
- planted: the triple split by a term that breaks the symmetry into a quartet and a pair 0.5 and 2 b_g off the real
  axis, through the whole read;
- (R3)'s backstop: T3_R4's double imaginary group at eps = 2, N = 16 planted as a quartet 0.5 b_g off the imaginary
  axis, on test 2's own System, and the same point as stored.

Each read is judged under M8.20's rule (readcore.pairs, the axis line at a tenth of b_g) and under rule (a), fixed
2026-12-04T15:51:21Z (the axis line at b_g), by a copy of readcore.py with that line and its messages changed, written
beside this script (rule_a/). Every admitted slow eigenvalue is kept. The admission's cases on stand-in fits, test 2's
and the successor's (RECON_v1 section 4.5), run first, under both rules, with the successor's two arms.

A refusal is recorded with the fit that made it: the read's own, or the floor's refit on nine tenths of the observations,
which member.read also refuses on.

Usage: python3 -I -B -u tier1.py [--quick]. A full run writes out/run_<its UTC start>/run.out (the console) and
tier1_results.json, each once; --quick writes nothing.
Development seed 7302020, used by no other run or test."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import importlib.util  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing as mp  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
from scipy.linalg import expm  # noqa: E402

M820 = ('/Users/blake/mode-identity-theory/.claude/worktrees/mode-identity-openwave-options-91b14d/files/tools/files/'
        'openwave/files/m8-20')
sys.path.insert(0, M820)
import member as mb  # noqa: E402
import readcore as rc  # noqa: E402
import loader as ld  # noqa: E402
import test_read as t2  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
RULE_A = os.path.join(HERE, 'rule_a', 'readcore_rule_a.py')
RULE_NOCHECK = os.path.join(HERE, 'rule_a', 'readcore_rule_a_nocheck.py')
SEED = 7302020
N = 16
SECTORS = (('T', 3), ('E', 2), ('A', 1))
SIZE_TO = {3: 'T', 2: 'E', 1: 'A', 5: 'TE'}
FAST_TARGET = math.sqrt(3.6e-5 * 2.3e-4)     # the geometric middle of the terms' relative errors at h0
LADDER = (1, 2, 4, 8, 16, 32)
CUBIC_SUB = 16                                # Strang substeps per observation for the cubic alone
EDITS = [("    line = score.FLOOR_TENTH * g['b']\n", "    line = 1.0 * g['b']\n"),
         ("off the imaginary axis, beyond a tenth of b_g'", "off the imaginary axis, beyond b_g'"),
         ("off the real axis, beyond a tenth of b_g'", "off the real axis, beyond b_g'"),
         ("from an axis, within a tenth of b_g'", "from an axis, within b_g'")]
NOCHECK = ('        why = pairs(fit.lam[members[i]], g)\n', '        why = None\n')


# ---- rule (a), as a copy of readcore.py ---------------------------------------------------------------------------

def write_rules():
    src = open(rc.__file__, encoding='utf-8').read()
    new = src
    for old, rep in EDITS:
        assert new.count(old) == 1, old
        new = new.replace(old, rep)
    assert new.count(NOCHECK[0]) == 1
    nocheck = new.replace(*NOCHECK)
    os.makedirs(os.path.dirname(RULE_A), exist_ok=True)
    for path, text in ((RULE_A, new), (RULE_NOCHECK, nocheck)):
        if os.path.exists(path):
            assert open(path, encoding='utf-8').read() == text, path
        else:
            with open(path, 'x', encoding='utf-8') as f:
                f.write(text)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_RULES = {}


def rules():
    if not _RULES:
        _RULES['m8.20'] = rc
        _RULES['a'] = load_module(RULE_A, 'readcore_rule_a')
        _RULES['nocheck'] = load_module(RULE_NOCHECK, 'readcore_rule_a_nocheck')
    return _RULES


def registered():
    """The registered read at C3, eps = 2, N = 16: its h0 and the |Im| its admission message gives."""
    base = os.path.join(M820, 'record', 'reads', 'C3_eps2_N16')
    with open(os.path.join(base, 'fixed.json'), encoding='utf-8') as f:
        h0 = float(json.load(f)['h0'])
    with open(os.path.join(base, 'point.json'), encoding='utf-8') as f:
        txt = f.read()
    return h0, float(re.search(r'an eigenvalue ([0-9.]+e[-+][0-9]+) off the real axis', txt).group(1))


# ---- the octahedral system ----------------------------------------------------------------------------------------

class OctSystem:
    """A linear Hamiltonian system carrying the stored groups on the isotypic sectors T (3), E (2) and A (1). Sector s
    has n_s degrees of freedom, n_s = 2 r_s, and its lab multiplicity coordinates (Re zeta, Im zeta, Re zeta', Im zeta'),
    r_s each, so that the lab x = (Re zeta, Im zeta, Re zeta', Im zeta') holds d_s copies of them. Attributes as test 2's
    System where test_read.System.directions reads them (S, Si, Qt, Qs, R, Vw, weak_coords, dim), and V0, J."""

    def __init__(self, groups, sdim, rng):
        dofs = {s: [] for s, _ in SECTORS}
        for g in groups:
            slow = abs(g['c']) < rc.SLOW_RADIUS
            if g['cls'] == 'imag':
                if g['neg'] not in (0, g['size']):
                    raise ValueError('a group of mixed Krein signs')
                spec = ('ell', (-1.0 if g['neg'] == g['size'] else 1.0) * g['c'].imag, slow)
            elif g['cls'] == 'real':
                spec = ('rea', g['c'].real, slow)
            else:
                raise ValueError('a quartet: the octahedral system carries none')
            for s in SIZE_TO[g['size']]:
                dofs[s].append(spec)
        if sdim // 2 < 3:
            raise ValueError('a kernel too small for a triplet')
        dofs['T'].append(('ker', 0.0, False))
        dofs['A'] += [('ker', 0.0, False)] * (sdim // 2 - 3) + [('weak', 0.0, False)] * 2
        self.dofs, self.d = dofs, dict(SECTORS)
        self.n = {s: len(v) for s, v in dofs.items()}
        if any(v % 2 for v in self.n.values()):
            raise ValueError(f'a sector with an odd number of degrees of freedom: {self.n}')
        self.r = {s: v // 2 for s, v in self.n.items()}
        self.q = sum(d * self.r[s] for s, d in SECTORS)
        self.dim = 4 * self.q
        off, o = {}, 0
        for s, d in SECTORS:
            off[s], o = o, o + d * self.r[s]
        self.idx = {s: np.array([[beta * self.q + off[s] + a * self.r[s] + k for beta in range(4) for k in range(self.r[s])]
                                 for a in range(d)]) for s, d in SECTORS}
        self.Js, self.Hc, self.Sb, self.Sib, self.B, self.G = {}, {}, {}, {}, {}, {}
        for s, _ in SECTORS:
            n = self.n[s]
            H = np.zeros((2 * n, 2 * n))
            for j, (kind, val, _) in enumerate(dofs[s]):
                if kind == 'ell':
                    H[j, j] = H[n + j, n + j] = val
                elif kind == 'rea':
                    H[j, n + j] = H[n + j, j] = val
                elif kind == 'ker':
                    H[n + j, n + j] = 1.0
            Js = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
            K = rng.normal(size=(2 * n, 2 * n))
            S = expm(Js @ (0.15 * (K + K.T) / np.sqrt(2 * n)))
            Si = np.linalg.inv(S)
            self.Js[s], self.Hc[s], self.Sb[s], self.Sib[s] = Js, H, S, Si
            self.B[s] = Si.T @ H @ Si
            self.G[s] = Js @ self.B[s]
        self.S, self.Si, self.J = self.lab(self.Sb), self.lab(self.Sib), self.lab(self.Js)
        self.Hlab, self.Bx, self.Glab = self.lab(self.Hc), self.lab(self.B), self.lab(self.G)
        q2 = 2 * self.q
        assert np.array_equal(self.J, np.block([[np.zeros((q2, q2)), np.eye(q2)], [-np.eye(q2), np.zeros((q2, q2))]]))
        assert np.abs(self.S @ self.J @ self.S.T - self.J).max() < 1e-10

        def coords(kinds, slow_only=False):
            qs, ps = [], []
            for s, d in SECTORS:
                n = self.n[s]
                for j, (kind, _, slow) in enumerate(dofs[s]):
                    if kind in kinds and (slow or not slow_only):
                        for a in range(d):
                            qs.append(self.idx[s][a, j])
                            ps.append(self.idx[s][a, n + j])
            return np.array(qs, int), np.array(ps, int)
        kq, kp = coords(('ker',))
        sq, sp = coords(('ell', 'rea'), slow_only=True)
        wq, wp = coords(('weak',))
        # the kernel's and the weak directions' canonical coordinates, q and p: sector by sector, and in the lab
        self.inert = {s: np.array([j for j, (kind, _, _) in enumerate(dofs[s]) if kind in ('ker', 'weak')] +
                                  [self.n[s] + j for j, (kind, _, _) in enumerate(dofs[s]) if kind in ('ker', 'weak')], int)
                      for s, _ in SECTORS}
        self.inert_lab = np.concatenate([kq, kp, wq, wp])
        self.V0 = self.S[:, np.concatenate([kq, kp])]
        self.Vt = self.S[:, np.concatenate([sq, sp])]
        self.Vw = self.S[:, np.concatenate([wq, wp])]
        self.weak_coords = np.concatenate([wq, wp])
        self.R = self.Si[kp, :]
        self.Qt = np.linalg.qr(self.Vt)[0]
        self.Qs = np.linalg.qr(np.hstack([self.Vt, self.V0]))[0]
        self.gamma_dof = [j for j, (kind, _, slow) in enumerate(dofs['T']) if kind == 'rea' and slow]
        self.omegas = np.array(sorted(abs(val) for kind, val, _ in dofs['A'] if kind == 'ell'))

    def lab(self, blocks):
        M = np.zeros((self.dim, self.dim), dtype=np.result_type(*blocks.values()))
        for s, d in SECTORS:
            for a in range(d):
                ix = self.idx[s][a]
                M[np.ix_(ix, ix)] = blocks[s]
        return M


def strang(Ga, Gb, h):
    A2 = expm(0.5 * h * Ga)
    return A2 @ expm(h * Gb) @ A2


def fast_errors(pairs, h):
    """The relative errors of the stepped fast eigenvalues, log(mu) / h against the generator's."""
    errs = []
    for G, Ga, Gb in pairs:
        lam_h = np.log(np.linalg.eigvals(strang(Ga, Gb, h)).astype(complex)) / h
        for z in np.linalg.eigvals(G):
            if abs(z) > rc.SLOW_RADIUS:
                errs.append(abs(lam_h[np.argmin(np.abs(lam_h - z))] - z) / abs(z))
    return np.array(errs)


def calibrate(make, h):
    lo, hi = -12.0, 4.0
    for _ in range(44):
        mid = 0.5 * (lo + hi)
        if np.median(fast_errors(make(10 ** mid), h)) < FAST_TARGET:
            lo = mid
        else:
            hi = mid
    c = 10 ** (0.5 * (lo + hi))
    e = fast_errors(make(c), h)
    return dict(scale=float(c), median=float(np.median(e)), low=float(e.min()), high=float(e.max()))


def duhamel(G, Q, om, dt):
    """F = int_0^dt e^{G (dt - u)} Q e^{G u} e^{i om u} du, the first-order term of a cosine-modulated Q over dt."""
    m = G.shape[0]
    Mb = np.zeros((2 * m, 2 * m), complex)
    Mb[:m, :m], Mb[:m, m:], Mb[m:, m:] = G, Q, G + 1j * om * np.eye(m)
    return expm(dt * Mb)[:m, m:]


# ---- the context of a point ----------------------------------------------------------------------------------------

_CTX = {}


def context(eps):
    if eps in _CTX:
        return _CTX[eps]
    code = int(round(eps * 100))
    rng = np.random.default_rng([SEED, code, 0])
    p = ld.load('C3', N, eps)
    groups, sdim = t2.stored('C3', N, eps)
    lead = {g['at']: g['L'] for g in ld.pair_leading(p)}
    targets = [dict(g, b=rc.tolerance(lead[j])) for j, g in enumerate(p.groups)]
    if len(targets) != 1 or targets[0]['cls'] != 'real' or targets[0]['size'] != 3:
        raise ValueError('C3: one slow group, a real triple, expected')
    h0_reg, _ = registered()
    dt = h0_reg if abs(eps - 2.0) < 1e-12 else 1.6 / math.sqrt(N * (N + 2))
    duration = float(ld.duration(p))
    nt = int(math.ceil(duration / dt)) + 1
    lam = float(p.lam)
    sysm = OctSystem(groups, sdim, rng)
    c0 = rng.normal(size=sysm.q) + 1j * rng.normal(size=sysm.q)
    c0 /= np.linalg.norm(c0)

    def sym(Si, inert, ref):
        """A random symmetric form drawn in canonical coordinates with no part on the inert ones (the kernel's and the
        weak directions'), carried to the mixed coordinates x = S y by Si = S^-1 and scaled to |ref|."""
        n = Si.shape[0]
        K = rng.normal(size=(n, n))
        K = 0.5 * (K + K.T)
        K[inert, :] = 0.0
        K[:, inert] = 0.0
        P = Si.T @ K @ Si
        return P * (np.linalg.norm(ref, 2) / np.linalg.norm(P, 2))
    Peq = {s: sym(sysm.Sib[s], sysm.inert[s], sysm.B[s]) for s, _ in SECTORS}
    Pne = sym(sysm.Si, sysm.inert_lab, sysm.Bx)
    nK = len(sysm.omegas)
    Pdr = [{s: sym(sysm.Sib[s], sysm.inert[s], sysm.B[s]) for s, _ in SECTORS} for _ in range(nK)]
    phi = rng.uniform(0.0, 2 * np.pi, nK)
    Z = rng.normal(size=(sysm.n['T'], sysm.n['T']))
    Qc = Z @ Z.T
    zt = [j for j, (kind, _, _) in enumerate(sysm.dofs['T']) if kind in ('ker', 'weak')]
    Qc[zt, :] = 0.0
    Qc[:, zt] = 0.0                               # the quartic on the T sector's canonical positions, the kernel's left out
    Qc /= np.linalg.norm(Qc, 2)
    dirs = {sd: t2.System.directions(sysm, 3, np.random.default_rng([SEED, code, sd])) for sd in (1, 2, 3, 4)}
    wmax = max(np.abs(np.linalg.eigvals(sysm.G[s])).max() for s, _ in SECTORS)
    assert wmax * dt < math.pi, 'a fast frequency past the observation interval'
    ceq = calibrate(lambda c: [(sysm.G[s], sysm.G[s] + c * sysm.Js[s] @ Peq[s], -c * sysm.Js[s] @ Peq[s])
                               for s, _ in SECTORS], dt)
    cne = calibrate(lambda c: [(sysm.Glab, sysm.Glab + c * sysm.J @ Pne, -c * sysm.J @ Pne)], dt)
    split_eq = {s: (sysm.G[s] + ceq['scale'] * sysm.Js[s] @ Peq[s], -ceq['scale'] * sysm.Js[s] @ Peq[s]) for s, _ in SECTORS}
    split_ne = (sysm.Glab + cne['scale'] * sysm.J @ Pne, -cne['scale'] * sysm.J @ Pne)
    E = {s: expm(dt * sysm.G[s]) for s, _ in SECTORS}
    Fst = {}
    for s, _ in SECTORS:
        F = [duhamel(sysm.G[s], sysm.Js[s] @ Pdr[k][s], sysm.omegas[k], dt) for k in range(nK)]
        Fst[s] = np.hstack([f.real.T for f in F] + [f.imag.T for f in F])
    C = dict(eps=eps, p=p, targets=targets, dt=dt, duration=duration, nt=nt, t=dt * np.arange(nt), lam=lam,
             wc=math.sqrt(lam) + t2.TURN16 * (dt / t2.H16) ** 2, sys=sysm, c0=c0, dirs=dirs, Qc=Qc, phi=phi,
             split_eq=split_eq, split_ne=split_ne, E=E, Fst=Fst, ceq=ceq, cne=cne, wmax=float(wmax),
             P=mb.omega_complement(dict(r=dict(V0=sysm.V0), W=sysm.J)), kappa_m=eps / (2 * math.sqrt(lam)))
    _CTX[eps] = C
    return C


# ---- the dynamics ---------------------------------------------------------------------------------------------------

def run_sectors(sysm, dirs, nt, step):
    k = len(dirs)
    Y = {s: np.stack([x[sysm.idx[s]] for x in dirs]).reshape(k * d, -1) for s, d in SECTORS}
    store = {s: np.empty((nt,) + Y[s].shape) for s in Y}
    for s in Y:
        store[s][0] = Y[s]
    for j in range(nt - 1):
        Y = step(Y, j)
        for s in Y:
            store[s][j + 1] = Y[s]
    X = [np.empty((sysm.dim, nt)) for _ in range(k)]
    for s, d in SECTORS:
        st = store[s].reshape(nt, k, d, -1)
        for r in range(k):
            for a in range(d):
                X[r][sysm.idx[s][a], :] = st[:, r, a, :].T
    return X


def run_lab(dirs, nt, M):
    Xa = np.empty((nt, M.shape[0], len(dirs)))
    Xa[0] = np.stack(dirs, axis=1)
    for j in range(nt - 1):
        Xa[j + 1] = M @ Xa[j]
    return [np.ascontiguousarray(Xa[:, :, r].T) for r in range(len(dirs))]


def drift_terms(C, Y, j, eta):
    """eta / sqrt(K) sum_k Re[e^{i (Omega_k t_j + phi_k)} F_k] applied to each sector's rows: the drift's first-order
    part over the observation interval from t_j."""
    om = C['sys'].omegas
    th = om * C['t'][j] + C['phi']
    coef = np.concatenate([np.cos(th), -np.sin(th)]) * (eta / math.sqrt(len(om)))
    out = {}
    for s in Y:
        Zs = (Y[s] @ C['Fst'][s]).reshape(Y[s].shape[0], 2 * len(om), Y[s].shape[1])
        out[s] = np.einsum('k,rkn->rn', coef, Zs)
    return out


def kick(Y, h, kap, Qc, k):
    """The quartic's kick on the T sector's rows (direction, copy), in canonical coordinates: V = sum_a s_a^2 / 4 +
    (sum_a s_a)^2 / 4 with s_a = q_a . Qc q_a, q_a the copy's positions; invariant under the octahedral group acting on
    the copies by signed permutations, and free of the kernel's position, where Qc vanishes."""
    n = Qc.shape[0]
    q = Y[:, :n]
    Qq = q @ Qc
    sa = np.einsum('ij,ij->i', q, Qq)
    tot = np.repeat(sa.reshape(k, 3).sum(axis=1), 3)
    Y = Y.copy()
    Y[:, n:] -= (h * kap) * (sa + tot)[:, None] * Qq
    return Y


def lab_runs(X, t, c0, wc, scale, dw=0.0):
    """test_read.lab_runs on given rotating-frame trajectories, the perturbation turning at wc + dw while the carrier
    turns at wc; identical to it at dw = 0. The pair's second-order terms are kept, which the half difference cancels."""
    runs = []
    rot = np.exp(1j * wc * t)
    wp = wc + dw
    rotp = rot if dw == 0.0 else np.exp(1j * wp * t)
    car = rot * c0[:, None]
    for x in X:
        q = x.shape[0] // 4
        zeta, zdot = x[:q] + 1j * x[q:2 * q], x[2 * q:3 * q] + 1j * x[3 * q:]
        dc, dv = rotp * zeta, rotp * (zdot + 1j * wp * zeta)
        sc, sv = rotp * zeta ** 2, rotp * zeta * zdot
        cp, cm = car + scale * dc + scale ** 2 * sc, car - scale * dc + scale ** 2 * sc
        vp, vm = 1j * wc * car + scale * dv + scale ** 2 * sv, 1j * wc * car - scale * dv + scale ** 2 * sv
        runs.append(((cp, vp), (cm, vm)))
    return runs


def triple(lams, g):
    """The read's slow eigenvalues against the stored triple, in b_g: the largest |Im| (the class test's quantity), the
    largest distance of |Re| from gamma, the spread of the real parts on each side, the common shift of |Re|, the mirror
    test's value, the folded centre's distance, and the number of conjugate pairs off the axis."""
    b, gam = g['b'], g['c'].real
    lams = np.asarray(lams, complex)
    out = dict(count=int(len(lams)))
    if len(lams):
        right, left = lams[lams.real > 0], lams[lams.real < 0]
        out['im_max_bg'] = float(np.abs(lams.imag).max() / b)
        out['dev_bg'] = float(np.abs(np.abs(lams.real) - gam).max() / b)
        out['shift_bg'] = float(abs(np.abs(lams.real).mean() - gam) / b)
        out['centre_bg'] = float(abs(complex(np.mean([rc.representative(z) for z in lams])) - g['c']) / b)
        out['pairs'] = int((np.abs(lams.imag) > 1e-3 * b).sum() // 2)
        if len(right) == 3 and len(left) == 3:
            out['spread_bg'] = float(max(np.ptp(right.real), np.ptp(left.real)) / b)
            out['mirror_bg'] = float(min(max(abs(l + np.conj(r)) for r, l in zip(right, perm))
                                         for perm in itertools.permutations(left)) / b)
    return out


def judge(C, X, dw=0.0, dfac=1.0):
    R = rules()
    scale = mb.DELTA * dfac * math.sqrt(1 + C['lam'])
    runs = lab_runs(X, C['t'], C['c0'], C['wc'], scale, dw)
    del X[:]
    trajs, rot = mb.to_frame(runs, scale, C['c0'], C['lam'], C['dt'], C['P'])
    del runs
    fit = rc.Fit(trajs, C['dt'])
    g = C['targets'][0]
    lams = fit.lam[fit.admitted()]
    out = dict(rank=int(fit.rank), rotation_error=float(max(abs(w - C['wc']) for w in rot)),
               slow=[[float(z.real), float(z.imag)] for z in lams], triple=triple(lams, g))
    for name in ('m8.20', 'a'):
        rcm = R[name]
        try:
            centres, members = rcm.admit(fit, C['targets'])
        except rcm.Admission as e:
            out[name] = dict(admitted=False, stage='fit', why=str(e))
            continue
        value = float(abs(centres[0] - g['c']) / g['b'])
        try:                        # member.read refuses on the floor's refit too
            fl = rcm.floor(trajs, C['dt'], C['targets'], centres)
            out[name] = dict(admitted=True, value_bg=value, floor_bg=float(fl[0] / g['b']))
        except rcm.Admission as e:
            out[name] = dict(admitted=False, stage='floor', value_bg=value, why=str(e))
    return out


def trajectories(C, spec):
    sysm, dirs, nt, dt = C['sys'], C['dirs'][spec.get('seed', 1)], C['nt'], C['dt']
    kind, k = spec['kind'], 3
    if kind in ('exact', 'frame'):
        ET = {s: C['E'][s].T for s in C['E']}
        return run_sectors(sysm, dirs, nt, lambda Y, j: {s: Y[s] @ ET[s] for s in Y})
    if kind == 'exact_lab':
        return run_lab(dirs, nt, expm(dt * sysm.Glab))
    if kind == 'step_eq':
        f = spec['f']
        MT = {s: np.linalg.matrix_power(strang(*C['split_eq'][s], dt / f), f).T for s in C['E']}
        return run_sectors(sysm, dirs, nt, lambda Y, j: {s: Y[s] @ MT[s] for s in Y})
    if kind == 'step_ne':
        f = spec['f']
        return run_lab(dirs, nt, np.linalg.matrix_power(strang(*C['split_ne'], dt / f), f))
    if kind == 'drift':
        ET = {s: C['E'][s].T for s in C['E']}
        eta = spec['eta']

        def step(Y, j):
            d = drift_terms(C, Y, j, eta)
            return {s: Y[s] @ ET[s] + d[s] for s in Y}
        return run_sectors(sysm, dirs, nt, step)
    if kind in ('cubic', 'together'):
        f = spec['f'] if kind == 'together' else CUBIC_SUB
        h = dt / f
        kap = spec['kappa'] * C['kappa_m'] * (mb.DELTA * spec.get('dfac', 1.0)) ** 2
        if kind == 'together':
            Ga, Gb = C['split_eq']['T']
            A2, B2 = expm(0.5 * h * Ga), expm(0.5 * h * Gb)
            L1, L2 = B2 @ A2, A2 @ B2
            MT = {s: np.linalg.matrix_power(strang(*C['split_eq'][s], h), f).T for s in ('E', 'A')}
            eta = spec['eta0'] / f ** 2
        else:
            A2 = expm(0.5 * h * sysm.G['T'])
            L1 = L2 = A2
            MT = {s: C['E'][s].T for s in ('E', 'A')}
            eta = 0.0
        Qc = C['Qc']
        Sb, Sib = sysm.Sb['T'], sysm.Sib['T']      # the T sector stepped in its canonical coordinates, y = S^-1 x
        L1T, L2T, SibT, SbT = (Sib @ L1 @ Sb).T, (Sib @ L2 @ Sb).T, Sib.T, Sb.T

        def step(Y, j):
            Zt = Y['T'] @ SibT
            for _ in range(f):
                Zt = kick(Zt @ L1T, h, kap, Qc, k) @ L2T
            out = {'T': Zt @ SbT, 'E': Y['E'] @ MT['E'], 'A': Y['A'] @ MT['A']}
            if eta:
                d = drift_terms(C, Y, j, eta)
                out = {s: out[s] + d[s] for s in out}
            return out
        return run_sectors(sysm, dirs, nt, step)
    if kind == 'planted':
        H = sysm.Hlab.copy()
        jg, n = sysm.gamma_dof[0], sysm.n['T']
        q0, p0 = sysm.idx['T'][0, jg], sysm.idx['T'][0, n + jg]
        q1, p1 = sysm.idx['T'][1, jg], sysm.idx['T'][1, n + jg]
        sb = spec['s'] * C['targets'][0]['b']
        H[q0, p1] += sb
        H[p1, q0] += sb
        H[q1, p0] -= sb
        H[p0, q1] -= sb
        return run_lab(dirs, nt, expm(dt * (sysm.S @ sysm.J @ H @ sysm.Si)))
    raise ValueError(kind)


def krein_read(spec):
    """(R3)'s backstop on test 2's own System at T3_R4, eps = 2, N = 16: the double imaginary group as stored, or
    planted as a quartet spec['a'] b_g off the imaginary axis; the same mixing, carrier and directions for both."""
    R = rules()
    stem, eps = 'T3_R4', 2.0
    p = ld.load(stem, N, eps)
    groups, sdim = t2.stored(stem, N, eps)
    lead = {g['at']: g['L'] for g in ld.pair_leading(p)}
    targets = [dict(g, b=rc.tolerance(lead[j])) for j, g in enumerate(p.groups)]
    dbl = [j for j, g in enumerate(targets) if g['cls'] == 'imag' and g['size'] == 2]
    assert len(dbl) == 1
    tg = targets[dbl[0]]
    groups = list(groups)
    if spec['variant'] == 'quartet':
        hit = [i for i, g in enumerate(groups) if g['cls'] == 'imag' and g['size'] == 2 and abs(g['c'] - tg['c']) < 1e-9]
        assert len(hit) == 1
        groups[hit[0]] = dict(c=complex(spec['a'] * tg['b'], tg['c'].imag), cls='complex', size=1, neg=None)
    rng = np.random.default_rng([SEED, 9000])
    h0 = 1.6 / math.sqrt(N * (N + 2))
    t = h0 * np.arange(int(math.ceil(ld.duration(p) / h0)) + 1)
    lam = float(p.lam)
    wc = math.sqrt(lam) + t2.TURN16 * (h0 / t2.H16) ** 2
    sysm = t2.System(groups, sdim, rng)
    c0 = rng.normal(size=sysm.dim // 4) + 1j * rng.normal(size=sysm.dim // 4)
    c0 /= np.linalg.norm(c0)
    scale = mb.DELTA * math.sqrt(1 + lam)
    k = max(g['size'] for g in targets)
    runs = t2.lab_runs(sysm, sysm.directions(k, rng), t, c0, wc, scale)
    P = mb.omega_complement(dict(r=dict(V0=sysm.V0), W=sysm.J))
    trajs, rot = mb.to_frame(runs, scale, c0, lam, h0, P)
    del runs
    fit = rc.Fit(trajs, h0)
    lams = fit.lam[fit.admitted()]
    want = [(-1 if g['neg'] == g['size'] else 1) if g['cls'] == 'imag' else None for g in targets]
    out = dict(point='T3_R4 eps=2 N=16', double_group=dbl[0], b=tg['b'], nt=len(t), dt=h0, rank=int(fit.rank),
               slow=[[float(z.real), float(z.imag)] for z in lams], planted_signs=want)
    for name in ('m8.20', 'a'):
        rcm = R[name]
        try:
            centres, members = rcm.admit(fit, targets)
            ks = mb.krein_signs(dict(B=sysm.B), fit, members, targets)
            out[name] = dict(admitted=True, krein=[None if x is None else [int(x[0]), bool(x[1])] for x in ks],
                             r3=all(x == (w, True) for x, w in zip(ks, want) if w is not None))
        except rcm.Admission as e:
            out[name] = dict(admitted=False, why=str(e))
    return out


def job(spec):
    t0 = time.time()
    if spec['kind'] == 'krein':
        res = krein_read(spec)
    else:
        C = context(spec['eps'])
        X = trajectories(C, spec)
        dw = spec.get('dw', 0.0) if spec['kind'] == 'frame' else spec.get('dw0', 0.0) / spec.get('f', 1) ** 2
        res = judge(C, X, dw=dw, dfac=spec.get('dfac', 1.0))
        res.update(nt=C['nt'], dt=C['dt'])
    res['spec'] = spec
    res['seconds'] = round(time.time() - t0, 1)
    return res


# ---- the admission's cases on stand-in fits -------------------------------------------------------------------------

def successor_cases(rcm):
    """RECON_v1 section 4.5: C3's triple read as a quartet and a pair, and C2a's first pair off its axis, at 0.5 b_g
    admitted and 2 b_g refused; C3 at eps = 2 and 0.25."""
    out = []
    for eps in (2.0, 0.25):
        g3 = t2.stored_with_b('C3', N, eps)
        gam, b = g3[0]['c'].real, g3[0]['b']

        def split(e):
            return [gam + 1j * e * b, gam - 1j * e * b, -gam + 1j * e * b, -gam - 1j * e * b, gam, -gam]
        u, w = t2.admits(rcm, split(0.5), g3), t2.admits(rcm, split(2.0), g3)
        out.append((f"C3's real triple at eps = {eps:g}, N = 16, read as a quartet and a pair", u[0] and not w[0],
                    f"0.5 b_g: {u[1]}; 2 b_g: {w[1]}"))
    ga = t2.stored_with_b('C2a', N, 1.0)
    base = t2.exact(ga)

    def off(e):
        return [base[0] + e * ga[0]['b'], base[1] + e * ga[0]['b']] + base[2:]
    s0, u, w = t2.admits(rcm, base, ga), t2.admits(rcm, off(0.5), ga), t2.admits(rcm, off(2.0), ga)
    out.append(("C2a's first imaginary pair at eps = 1, N = 16, off its axis", s0[0] and u[0] and not w[0],
                f"as stored: {s0[1]}; 0.5 b_g: {u[1]}; 2 b_g: {w[1]}"))
    return out


def cases():
    R = rules()
    res = {}
    for name in ('m8.20', 'a'):
        res[f"test 2's cases under {name}"] = [[n, bool(ok), d] for n, ok, d in t2.pairs_cases(R[name])]
        res[f"the successor's cases under {name}"] = [[n, bool(ok), d] for n, ok, d in successor_cases(R[name])]
    res["the successor's arm, the check left out, under (a)"] = [[n, bool(ok), d] for n, ok, d in successor_cases(R['nocheck'])]
    return res


# ---- main -----------------------------------------------------------------------------------------------------------

def summary_line(r):
    s = r['spec']
    if s['kind'] == 'krein':
        return (f"krein/{s['variant']}: m8.20 {fmt_rule(r['m8.20'])}; (a) {fmt_rule(r['a'])} [{r['seconds']} s]")
    tr = r['triple']

    def v(key):
        return f"{tr[key]:.3g}" if key in tr else '-'
    return (f"{s['label']}: {tr['count']} slow, |Im| {v('im_max_bg')}, spread {v('spread_bg')}, shift {v('shift_bg')}, "
            f"mirror {v('mirror_bg')} b_g, pairs {tr.get('pairs', '-')}; m8.20 {fmt_rule(r['m8.20'])}; "
            f"(a) {fmt_rule(r['a'])} [{r['seconds']} s]")


def fmt_rule(x):
    if x['admitted']:
        extra = f", value {x['value_bg']:.2g} b_g" if 'value_bg' in x else ''
        extra += f", floor {x['floor_bg']:.2g} b_g" if 'floor_bg' in x else ''
        extra += f", (R3) {'held' if x['r3'] else 'refused'} {x['krein']}" if 'r3' in x else ''
        return 'admitted' + extra
    return f"refused at the {x['stage']} (" + x['why'] + ')' if 'stage' in x else 'refused (' + x['why'] + ')'


def loglog_star(pts, floor, target):
    """The strength at which the |Im| line through the scan's points above the floor reaches the target."""
    use = [(e, v) for e, v in pts if v > floor]
    if len(use) < 2:
        return None, None
    x, y = np.log([e for e, _ in use]), np.log([v for _, v in use])
    slope, icept = np.polyfit(x, y, 1)
    return float(np.exp((math.log(target) - icept) / slope)), float(slope)


def label(s):
    eps = f"eps{s['eps']:g}"
    k = s['kind']
    if k in ('exact', 'exact_lab'):
        return f"{eps}/{k}/seed{s.get('seed', 1)}"
    if k in ('step_eq', 'step_ne'):
        return f"{eps}/{k}/h0over{s['f']}"
    if k == 'drift':
        return f"{eps}/drift/eta{s['eta']:.0e}/seed{s.get('seed', 1)}"
    if k == 'frame':
        return f"{eps}/frame/dw{s['dw']:.0e}/seed{s.get('seed', 1)}"
    if k == 'cubic':
        return f"{eps}/cubic/kappa{s['kappa']:g}xkm/delta{s.get('dfac', 1.0):g}/seed{s.get('seed', 1)}"
    if k == 'together':
        return f"{eps}/{s['set']}/seed{s['seed']}/h0over{s['f']}"
    if k == 'planted':
        return f"{eps}/planted/{s['s']:g}bg"
    return k


DRIFTS = (1e-7, 1e-6, 1e-5, 1e-4)
FRAMES = (1e-8, 1e-7, 1e-6, 1e-5)
KAPPAS = (1.0, 100.0, 1000.0, 10000.0)


def phase_a():
    specs = []
    for eps, seeds in ((2.0, (1, 2, 3, 4)), (0.25, (1, 2))):
        specs += [dict(eps=eps, kind='exact', seed=sd) for sd in seeds]
        specs += [dict(eps=eps, kind=k, f=f) for k in ('step_eq', 'step_ne') for f in LADDER]
        specs += [dict(eps=eps, kind='drift', eta=e, seed=sd) for e in DRIFTS for sd in seeds]
        specs += [dict(eps=eps, kind='frame', dw=w, seed=sd) for w in FRAMES for sd in seeds]
        specs += [dict(eps=eps, kind='cubic', kappa=kk, seed=sd) for kk in KAPPAS for sd in seeds]
        specs += [dict(eps=eps, kind='cubic', kappa=KAPPAS[-1], dfac=0.5, seed=sd) for sd in seeds]
        specs += [dict(eps=eps, kind='planted', s=sv) for sv in (0.5, 2.0)]
    specs += [dict(kind='krein', variant='stored'), dict(kind='krein', variant='quartet', a=0.5)]
    for s in specs:
        s['label'] = label(s) if s['kind'] != 'krein' else f"krein/{s['variant']}"
    return specs


def cost(s):
    w = 8.0 if s.get('eps') == 0.25 else 1.0
    return w * {'together': s.get('f', 1) + 4, 'cubic': CUBIC_SUB + 4, 'step_ne': 6}.get(s['kind'], 4)


def run_all(specs, pool, log):
    out = []
    for r in pool.imap_unordered(job, sorted(specs, key=cost, reverse=True), chunksize=1):
        out.append(r)
        log(summary_line(r))
    return sorted(out, key=lambda r: r['spec']['label'])


def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (np.floating, np.integer)):
        return x.item()
    if isinstance(x, complex):
        return [x.real, x.imag]
    return x


def main(argv):
    quick = '--quick' in argv
    write_rules()
    h0_reg, obs = registered()
    now = time.gmtime()
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', now)
    outdir, console = None, None
    if not quick:                 # each run's outputs in a folder of its own, created once
        outdir = os.path.join(OUT, 'run_' + time.strftime('%Y%m%dT%H%M%SZ', now))
        os.makedirs(outdir, exist_ok=False)
        console = open(os.path.join(outdir, 'run.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        if console is not None:
            console.write(msg + '\n')
            console.flush()
    log(f'M8.20.1 Tier 1, start {stamp}, seed {SEED}, quick {quick}')
    ctx = {}
    for eps in (2.0, 0.25):
        C = context(eps)
        g = C['targets'][0]
        ctx[eps] = dict(dt=C['dt'], nt=C['nt'], duration=C['duration'], lam=C['lam'], wc=C['wc'], gamma=g['c'].real, b=g['b'],
                        q=C['sys'].q, dim=C['sys'].dim, sectors={s: C['sys'].n[s] for s, _ in SECTORS},
                        omegas=C['sys'].omegas.tolist(), wmax=C['wmax'], step_eq=C['ceq'], step_ne=C['cne'],
                        kappa_m=C['kappa_m'])
        log(f"eps = {eps:g}: dt {C['dt']:.6g}, {C['nt']} observations, gamma {g['c'].real:.6g}, b_g {g['b']:.4g}, "
            f"dim {C['sys'].dim}, sectors {ctx[eps]['sectors']}, A frequencies {np.round(C['sys'].omegas, 3).tolist()}; "
            f"step split (equivariant) {C['ceq']}; (not) {C['cne']}")
    obs_bg = obs / ctx[2.0]['b']
    log(f'the registered read: |Im| {obs:.3g} = {obs_bg:.3f} b_g at h0 = {h0_reg:.8g}')
    if quick:
        R = rules()
        assert R['a'] is not rc
        for spec in (dict(eps=2.0, kind='exact', seed=1), dict(eps=2.0, kind='exact_lab', seed=1),
                     dict(eps=2.0, kind='step_eq', f=1), dict(eps=2.0, kind='drift', eta=1e-4, seed=1),
                     dict(eps=2.0, kind='cubic', kappa=1e4, seed=4)):
            spec['label'] = label(spec)
            log(summary_line(job(spec)))
        C = context(2.0)
        Xs = trajectories(C, dict(kind='exact', seed=1))
        Xl = trajectories(C, dict(kind='exact_lab', seed=1))
        log(f"sector flow against the lab flow: {max(np.abs(a - b).max() / np.abs(b).max() for a, b in zip(Xs, Xl)):.1e}")
        sysm, worst = C['sys'], 0.0
        for s, _ in SECTORS:          # the forms' parts on the inert coordinates, in canonical coordinates
            z, n2 = sysm.inert[s], 2 * sysm.n[s]
            Fs = C['Fst'][s]
            for M in [C['split_eq'][s][1]] + [Fs[:, i * n2:(i + 1) * n2].T for i in range(Fs.shape[1] // n2)]:
                Mc = sysm.Sib[s] @ M @ sysm.Sb[s]
                worst = max(worst, np.abs(Mc[z, :]).max(initial=0.0), np.abs(Mc[:, z]).max(initial=0.0))
        Pc = sysm.Si @ C['split_ne'][1] @ sysm.S
        z = sysm.inert_lab
        worst = max(worst, np.abs(Pc[z, :]).max(), np.abs(Pc[:, z]).max())
        log(f"the split forms on the kernel's and the weak directions' coordinates: largest entry {worst:.1e}")
        return True
    res_cases = cases()
    for key, rows in res_cases.items():
        for n, ok, d in rows:
            log(f"{'PASS' if ok else 'FAIL'}  {key}: {n}: {d}")
    with mp.get_context('spawn').Pool(4) as pool:
        specs = phase_a()
        res_a = run_all(specs, pool, log)
        # each scan's summary over the direction seeds, and the sizes for together
        cal = {}
        for eps in (2.0, 0.25):
            mine = [r for r in res_a if r['spec'].get('eps') == eps]
            base = max(r['triple'].get('im_max_bg', 0) for r in mine if r['spec']['kind'] == 'exact')
            scans = {}
            for kind, key, grid in (('drift', 'eta', DRIFTS), ('frame', 'dw', FRAMES), ('cubic', 'kappa', KAPPAS)):
                rows = {}
                for x in grid:
                    rs = [r for r in mine if r['spec']['kind'] == kind and r['spec'][key] == x and r['spec'].get('dfac', 1.0) == 1.0]
                    held = [r for r in rs if r['triple']['count'] == 6]
                    rows[f'{x:g}'] = dict(seeds=len(rs), held=len(held),
                                          im_med=float(np.median([r['triple']['im_max_bg'] for r in held])) if held else None,
                                          im_max=max([r['triple']['im_max_bg'] for r in held], default=None),
                                          spread_med=float(np.median([r['triple']['spread_bg'] for r in held if 'spread_bg' in r['triple']]))
                                          if held else None,
                                          with_pairs=sum(1 for r in held if r['triple']['pairs'] > 0),
                                          a_admitted=sum(1 for r in rs if r['a']['admitted']),
                                          m820_admitted=sum(1 for r in rs if r['m8.20']['admitted']))
                top = max([x for x in grid if rows[f'{x:g}']['held'] == rows[f'{x:g}']['seeds'] > 0], default=None)
                scans[kind] = dict(rows=rows, top=top)
            half = [r for r in mine if r['spec']['kind'] == 'cubic' and r['spec'].get('dfac', 1.0) == 0.5]
            full = {r['spec']['seed']: r for r in mine if r['spec']['kind'] == 'cubic' and r['spec']['kappa'] == KAPPAS[-1]
                    and r['spec'].get('dfac', 1.0) == 1.0}
            quarter = [dict(seed=r['spec']['seed'], im=[full[r['spec']['seed']]['triple'].get('im_max_bg'), r['triple'].get('im_max_bg')],
                            spread=[full[r['spec']['seed']]['triple'].get('spread_bg'), r['triple'].get('spread_bg')]) for r in half]
            cal[eps] = dict(rounding_bg=base, scans=scans, cubic_delta_half=quarter,
                            eta0_chain=2 * FAST_TARGET * eps / ctx[eps]['lam'],
                            dw0_chain=12 * FAST_TARGET / (min(ctx[eps]['omegas']) * ctx[eps]['duration'] ** 2))
            log(f'eps = {eps:g}: rounding {base:.2g} b_g; chain eta0 {cal[eps]["eta0_chain"]:.3g}, dw0 {cal[eps]["dw0_chain"]:.3g}')
            for kind, sc in scans.items():
                for x, row in sc['rows'].items():
                    log(f'  {kind} {x}: {row}')
                log(f'  {kind}: largest size held at every seed {sc["top"]}')
            log(f'  cubic at delta and delta/2, |Im| and spread in b_g by seed: {quarter}')
        top_eta, top_dw = cal[2.0]['scans']['drift']['top'], cal[2.0]['scans']['frame']['top']
        specs_b = []
        for eps in (2.0, 0.25):
            sets = {'together1': (cal[eps]['eta0_chain'], cal[eps]['dw0_chain'], 1.0)}
            if top_eta is not None and top_dw is not None:
                eta2 = top_eta * cal[eps]['eta0_chain'] / cal[2.0]['eta0_chain']
                dw2 = top_dw * cal[eps]['dw0_chain'] / cal[2.0]['dw0_chain']
                sets['together2'] = (eta2, dw2, 1.0)
                sets['together3'] = (eta2, dw2, KAPPAS[-1])
            for name, (eta0, dw0, kap) in sets.items():
                for sd in (1, 2):
                    for f in LADDER:
                        specs_b.append(dict(eps=eps, kind='together', set=name, seed=sd, f=f, eta0=eta0, dw0=dw0, kappa=kap))
        for s in specs_b:
            s['label'] = label(s)
        res_b = run_all(specs_b, pool, log)
    res = dict(seed=SEED, registered=dict(h0=h0_reg, im=obs, im_bg=obs_bg), contexts=ctx, cases=res_cases, calibration=cal,
               alone=res_a, together=res_b)
    path = os.path.join(outdir, 'tier1_results.json')
    with open(path, 'x', encoding='utf-8') as f:
        json.dump(jsonable(res), f, indent=1)
    log(f"wrote {os.path.relpath(path, HERE)}; end {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    console.close()
    return True


if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) else 1)
