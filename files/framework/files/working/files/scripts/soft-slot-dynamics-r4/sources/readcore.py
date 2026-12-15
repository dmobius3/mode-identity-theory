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
CLASS_LINE = 1.0       # the class line: the mode admission classes an eigenvalue by its axis at this factor on b_g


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
    - their class, at the class line, CLASS_LINE times b_g (M8.20.1's terms, the mode admission's second sentence): a
      real group's lie within b_g of the real axis, an imaginary group's within b_g of the imaginary axis, and a
      quartet's more than b_g off both. The line's factor is a frozen value of its own, independent of step 8's tenth
      (score.FLOOR_TENTH);
    - their signs: an imaginary group's half above the real axis and half below, a real group's half on each side of
      the imaginary axis, a quartet's a quarter in each quadrant;
    - their mirror pairing, for a real group and a quartet (the admission's third sentence): each eigenvalue right of
      the imaginary axis matched one to one with one on the left within b_g of its mirror image, -conj of it, at the
      least largest distance. A fitted map need not keep the Hamiltonian pairing, and a shift of all the group's real
      parts keeps the folded centre (R1) reads.
    b_g is the group's 'b'."""
    line = CLASS_LINE * g['b']
    lams = np.asarray(lams, dtype=complex)
    re, im, s = lams.real, lams.imag, g['size']
    if g['cls'] == 'imag':
        off = float(np.abs(re).max())
        if off > line:
            return f'an eigenvalue {off:.3g} off the imaginary axis, beyond b_g'
        if int((im > 0).sum()) != s or int((im < 0).sum()) != s:
            return 'not split evenly above and below the real axis'
    elif g['cls'] == 'real':
        off = float(np.abs(im).max())
        if off > line:
            return f'an eigenvalue {off:.3g} off the real axis, beyond b_g'
        if int((re > 0).sum()) != s or int((re < 0).sum()) != s:
            return 'not split evenly left and right of the imaginary axis'
        return mirror(lams, re, g['b'])
    else:
        near = float(min(np.abs(re).min(), np.abs(im).min()))
        if near <= line:
            return f'an eigenvalue {near:.3g} from an axis, within b_g'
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


def admit_kept(fit, stored, radius, fits, name):
    """admit() on the fit inside radius, with the fit's spectrum kept in fits, a list, under name, and the admission's
    result beside it: ok, or the Admission's message, which is raised again once it is kept. Without fits, admit()
    alone. The spectrum is read off this fit, and no fit is repeated (M8.20.1's terms, DEFINITION OF DONE: WHAT IS
    ADDED)."""
    if fits is None:
        return admit(fit, stored, radius=radius)
    try:
        out = admit(fit, stored, radius=radius)
    except Admission as e:
        fits.append(dict(fit=name, fitted=True, admission=dict(ok=False, why=str(e)), **spectrum(fit, stored, radius)))
        raise
    fits.append(dict(fit=name, fitted=True, admission=dict(ok=True, why=None), **spectrum(fit, stored, radius)))
    return out


def spectrum(fit, stored, radius=SLOW_RADIUS, fraction=MODE_FRACTION):
    """A fit's spectrum as the record keeps it, reported and never scored: its rank; every fitted eigenvalue, [real,
    imaginary], in the fit's order, with its mode's fraction; the indices admitted inside radius at fraction; and for
    each stored group the admitted eigenvalues nearest it, each folded to its representative and assigned to the
    nearest stored centre as admit() assigns it, with the group's measures (measures())."""
    idx = fit.admitted(radius, fraction)
    near = {i: [] for i in range(len(stored))}
    for j in idx:
        z = representative(fit.lam[j])
        near[min(range(len(stored)), key=lambda i: abs(z - stored[i]['c']))].append(int(j))
    return dict(rank=int(fit.rank), eigenvalues=[[float(z.real), float(z.imag)] for z in fit.lam],
                fractions=[float(x) for x in fit.fraction], admitted=[int(j) for j in idx],
                groups=[dict(nearest=near[i], **measures(fit.lam[near[i]], g)) for i, g in enumerate(stored)])


def measures(lams, g):
    """A stored group's measures on the admitted eigenvalues nearest it, reported unscored (M8.20.1's terms, STATED
    LIMITS: WHAT IS ADDED), each {'value', 'in_b_g', 'why'}: absolute, in units of b_g, the group's 'b', and None, or
    both None with the reason it is absent. The group is identified where those eigenvalues number its pairs' or
    quartets'; every measure of a group not identified is absent, and so is a measure its class does not define, or
    one that needs a split its eigenvalues do not make.
    - split, how far its eigenvalues lie off the group's axis: the largest |Im| of a real group's, the largest |Re| of
      an imaginary group's; a quartet's lie off both axes, so it has none;
    - spread, how far apart they lie on each side: the larger peak to peak of the real parts right and left of the
      imaginary axis, at a real group; of the imaginary parts above and below the real axis, at an imaginary group;
      and at a quartet, the largest distance between two in one quadrant;
    - mirror, at a real group or a quartet: the least largest distance of the mode admission's mirror pairing, each
      eigenvalue right of the imaginary axis matched one to one with one on the left, as mirror() measures it."""
    lams = np.asarray(lams, dtype=complex)
    b, s, cls, n = g['b'], g['size'], g['cls'], len(lams)
    re, im, want = lams.real, lams.imag, PER_GROUP[g['cls']] * g['size']

    def m(value, why=None):
        if why:
            return dict(value=None, in_b_g=None, why=why)
        return dict(value=float(value), in_b_g=float(value / b), why=None)

    out = dict(count=n, identified=n == want)
    if n != want:
        why = f'not identified: {n} admitted eigenvalues lie nearest it, against {want}'
        return dict(out, split=m(None, why), spread=m(None, why), mirror=m(None, why))
    if cls == 'imag':
        sides = [lams[im > 0], lams[im < 0]]
        even = all(len(x) == s for x in sides)
        return dict(out, split=m(np.abs(re).max()),
                    spread=m(max(np.ptp(x.imag) for x in sides)) if even else
                    m(None, 'not split evenly above and below the real axis'),
                    mirror=m(None, "the mode admission's mirror is at a real group or a quartet, not an imaginary one"))
    if cls == 'real':
        sides = [lams[re > 0], lams[re < 0]]
        even, uneven = all(len(x) == s for x in sides), 'not split evenly left and right of the imaginary axis'
        out.update(split=m(np.abs(im).max()), spread=m(max(np.ptp(x.real) for x in sides)) if even else m(None, uneven))
    else:
        quads = [lams[(re > 0) & (im > 0)], lams[(re > 0) & (im < 0)],
                 lams[(re < 0) & (im > 0)], lams[(re < 0) & (im < 0)]]
        even, uneven = all(len(x) == s for x in quads), 'not a quarter in each quadrant'
        out.update(split=m(None, 'a quartet lies off both axes, so it has no axis to be split from'),
                   spread=m(max(max(abs(p - q) for p in x for q in x) for x in quads)) if even else m(None, uneven))
    if not even:
        return dict(out, mirror=m(None, uneven))
    right, left = lams[re > 0], lams[re < 0]
    best = min(max(abs(l + np.conj(r)) for r, l in zip(right, perm)) for perm in itertools.permutations(left))
    return dict(out, mirror=m(best))


def floor(trajectories, dt, stored, centres, share=FLOOR_SHARE, radius=SLOW_RADIUS, fits=None):
    """The read's floor, step 8: each matched group's change of centre when the fit uses the first `share` of the observations,
    one value per stored group, in their order. With fits, a list, the refit's spectrum is kept there (admit_kept)."""
    cut = [t[:, :max(3, int(share * t.shape[1]))] for t in trajectories]
    c2, _ = admit_kept(Fit(cut, dt), stored, radius, fits, 'floor')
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
