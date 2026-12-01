"""The qualification's read, the part that does not touch the instrument: the one-step map fitted on the subspace the data
support, the mode fraction, the slow circle, mode admission against stored groups with their pairs and quartets, the
read's floor, the Krein test and the convergence ratio of successive differences (the terms, § THE READ and § THE
REFERENCES AND THE TOLERANCE).
Development code: nothing here is registered until the freeze.

A trajectory is an array of real observations, one column per observation, taken every dt. Every read below works on
the observations of all of a point's directions at once."""
import itertools

import numpy as np

RANK_REL = 1e-8        # the fit's singular-value cutoff, relative to the largest (the prototype's rank6)
MODE_FRACTION = 1e-3   # the least share of a trajectory's projected data an admitted mode carries
SLOW_RADIUS = 1.0      # the slow circle: every stored slow group lies inside, every stored fast one outside
FLOOR_SHARE = 0.9      # the floor's refit uses the first nine tenths of the observations


class Fit:
    """The exact one-step map fitted at the data's numerical rank (exact DMD on the stacked snapshot pairs)."""

    def __init__(self, trajectories, dt, rank_rel=RANK_REL):
        X = np.hstack([t[:, :-1] for t in trajectories])
        Y = np.hstack([t[:, 1:] for t in trajectories])
        U, s, Vh = np.linalg.svd(X, full_matrices=False)
        r = int(np.sum(s > rank_rel * s[0]))
        self.rank, self.singular = r, s
        Ur, sr, Vr = U[:, :r], s[:r], Vh[:r].conj().T
        Atil = Ur.conj().T @ Y @ Vr / sr
        mu, Wt = np.linalg.eig(Atil)
        self.mu = mu
        self.modes = (Y @ Vr / sr) @ Wt / mu          # exact DMD modes, one column per eigenvalue
        self.lam = np.log(mu.astype(complex)) / dt
        # each trajectory's start expanded in the modes: its share in each mode
        Phi = self.modes
        self.share = np.zeros((len(trajectories), r))
        for i, t in enumerate(trajectories):
            b = np.linalg.lstsq(Phi, t[:, 0].astype(complex), rcond=None)[0]
            self.share[i] = np.abs(b) * np.linalg.norm(Phi, axis=0) / np.linalg.norm(t[:, 0])
        self.fraction = self.share.max(axis=0)

    def admitted(self, radius=SLOW_RADIUS, fraction=MODE_FRACTION):
        """Indices of the admitted slow eigenvalues: inside the circle, with a mode carrying at least `fraction`."""
        return [j for j in range(self.rank) if abs(self.lam[j]) < radius and self.fraction[j] >= fraction]


def representative(lam):
    """The member a group is read by: an imaginary pair by its member in the upper half plane, a quartet by its member
    in the first quadrant, a real pair by its positive member. Every eigenvalue of the real map folds to it."""
    return complex(abs(lam.real), abs(lam.imag))


PER_GROUP = {'imag': 2, 'real': 2, 'complex': 4}   # eigenvalues of the real map per pair or quartet


def admit(fit, stored, radius=SLOW_RADIUS, fraction=MODE_FRACTION):
    """Match the admitted slow eigenvalues to the stored groups, one to one with multiplicity.

    `stored` is a list of dicts with 'c' (the stored centre, complex, in its representative quadrant), 'cls' ('imag',
    'real' or 'complex'), 'size' and 'b', the group's tolerance b_g. Every admitted eigenvalue is folded to its
    representative and goes to the nearest stored group. Where that group's class holds two or more stored groups, it
    must lie inside half the distance from the group's centre to the nearest other group of the class; where the class
    holds one group, class and multiplicity assign it, and (R1) judges the agreement. A group of size k needs exactly k
    pairs, or k quartets, of read eigenvalues: their count, and their form as pairs and quartets judged by pairs().
    Returns (centres, members), the centre of each group the mean of its members' representatives, or raises Admission
    with the cause."""
    if any('b' not in g for g in stored):
        raise ValueError("admission needs each stored group's tolerance b")
    idx = fit.admitted(radius, fraction)
    want = sum(PER_GROUP[g['cls']] * g['size'] for g in stored)
    if len(idx) != want:
        raise Admission(f'rank: {len(idx)} admitted slow eigenvalues against {want} for the stored groups')
    members = {i: [] for i in range(len(stored))}
    for j in idx:
        z = representative(fit.lam[j])
        near = min(range(len(stored)), key=lambda i: abs(z - stored[i]['c']))
        same = [i for i, g in enumerate(stored) if g['cls'] == stored[near]['cls']]
        if len(same) > 1:
            gap = min(abs(stored[near]['c'] - stored[i]['c']) for i in same if i != near)
            if abs(z - stored[near]['c']) >= gap / 2:
                raise Admission(f'match: {z:.6g} lies outside half the gap of its nearest group')
        members[near].append(j)
    for i, g in enumerate(stored):
        if len(members[i]) != PER_GROUP[g['cls']] * g['size']:
            raise Admission(f'match: stored group {i}, {g["cls"]} of size {g["size"]}, matched by {len(members[i])} eigenvalues')
        why = pairs(fit.lam[members[i]], g)
        if why is not None:
            raise Admission(f'match: stored group {i}, {g["cls"]} of size {g["size"]}: {why}')
    centres = [complex(np.mean([representative(fit.lam[j]) for j in members[i]])) for i in range(len(stored))]
    return centres, members


def pairs(lams, g):
    """Whether the eigenvalues matched to a stored group form its pairs or quartets: None if they do, or why not.
    - their class: an imaginary group's lie within a tenth of b_g of the imaginary axis, a real group's within it of the
      real axis, and a quartet's more than it off both. The tenth borrows the registered floor's factor
      (score.FLOOR_TENTH, FROZEN VALUES) as the numerical allowance for classing an eigenvalue by its axis, since rounding
      leaves a real group's eigenvalues split into conjugate pairs a little off the real axis;
    - their signs: an imaginary group's half above the real axis and half below, a real group's half on each side of
      the imaginary axis, a quartet's a quarter in each quadrant;
    - their mirror pairing, for a real group and a quartet: each eigenvalue right of the imaginary axis has its own
      mirror image on the left, -conj of it, within b_g, the registered tolerance. A fitted map need not keep the
      Hamiltonian pairing, and a shift of all the group's real parts keeps the folded centre (R1) reads. An imaginary
      group's eigenvalues lie on the axis within the tenth, so their mirror images are themselves.
    b_g is the group's 'b'."""
    import score                      # the floor's tenth, one registered value, read where it is held
    line = score.FLOOR_TENTH * g['b']
    lams = np.asarray(lams, dtype=complex)
    re, im, s = lams.real, lams.imag, g['size']
    if g['cls'] == 'imag':
        off = float(np.abs(re).max())
        if off > line:
            return f'an eigenvalue {off:.3g} off the imaginary axis, beyond a tenth of b_g'
        if int((im > 0).sum()) != s or int((im < 0).sum()) != s:
            return 'not split evenly above and below the real axis'
    elif g['cls'] == 'real':
        off = float(np.abs(im).max())
        if off > line:
            return f'an eigenvalue {off:.3g} off the real axis, beyond a tenth of b_g'
        if int((re > 0).sum()) != s or int((re < 0).sum()) != s:
            return 'not split evenly left and right of the imaginary axis'
        return mirror(lams, re, g['b'])
    else:
        near = float(min(np.abs(re).min(), np.abs(im).min()))
        if near <= line:
            return f'an eigenvalue {near:.3g} from an axis, within a tenth of b_g'
        quads = [int(((re > 0) & (im > 0)).sum()), int(((re > 0) & (im < 0)).sum()), int(((re < 0) & (im > 0)).sum()),
                 int(((re < 0) & (im < 0)).sum())]
        if quads != [s] * 4:
            return 'not a quarter in each quadrant'
        return mirror(lams, re, g['b'])
    return None


def mirror(lams, re, b):
    """None if each eigenvalue right of the imaginary axis has its own mirror image, -conj of it, among those on the
    left within b, matched one to one at the least largest distance; else why not."""
    right, left = lams[re > 0], lams[re < 0]
    best = min(max(abs(l + np.conj(r)) for r, l in zip(right, perm)) for perm in itertools.permutations(left))
    if best > b:
        return f'its eigenvalues right of the imaginary axis not mirrored on the left within b_g, {best:.3g} off'
    return None


class Admission(Exception):
    """The read's mode admission failed; the message names the rank or the match."""


def floor(trajectories, dt, stored, centres, share=FLOOR_SHARE, radius=SLOW_RADIUS):
    """The read's floor, step 8: each matched group's change of centre when the fit uses the first `share` of the observations,
    one value per stored group, in their order."""
    cut = [t[:, :max(3, int(share * t.shape[1]))] for t in trajectories]
    c2, _ = admit(Fit(cut, dt), stored, radius=radius)
    return [abs(a - b) for a, b in zip(centres, c2)]


def krein(form, fit, members):
    """The Krein test on a group's read eigenspace: the Hermitian restriction of the real symmetric form to the span of
    the group's read modes. Returns (sign, definite): +1 or -1 where the restriction is definite, with definite True."""
    V = fit.modes[:, members]
    Hm = V.conj().T @ form @ V
    w = np.linalg.eigvalsh(0.5 * (Hm + Hm.conj().T))
    if np.all(w > 0):
        return 1, True
    if np.all(w < 0):
        return -1, True
    return 0, False


def successive_ratio(l8, l16, l32):
    """|lambda(h0/8) - lambda(h0/16)| / |lambda(h0/16) - lambda(h0/32)|, which cancels a bias that does not depend on the step."""
    d1, d2 = abs(l8 - l16), abs(l16 - l32)
    return d1 / d2 if d2 > 0 else float('inf'), d1, d2


def tolerance(lead):
    """b_g = 10^-3 |L_g|, with L_g Theorem 4.2's leading order at the point."""
    return 1e-3 * abs(lead)
