"""Paper 3, R4's stop at C3: the mirror read at eps = 2, N = 32, as DESIGN_mirror_v3.md fixes it (final, its SHA-256 in
LOG.md). Bench, 2026-12-16. MIT's own read: it scores nothing, files nothing on OpenWave, and leaves M8.20.1's verdict
untouched.

The code. The two-way read's functions, imported unchanged from twoway_read.py, which must stand in LOG.md as frozen and
in the landed R4 record's SHA256SUMS on MIT's checkout at the same SHA-256: point, fit_read, read_centres (with its
centre_test), gated, least_largest, landed, provenance, ending, and Gate's held and wait. Through it, the C3 read's
(c3_read.py, frozen and landed the same way): run_set, halves, against, write_out, held_outputs, read_held, sha and
frozen_in_log; and M8.20.1's member.py, readcore.py, loader.py, driver.py, guard.py and score.py, with what they import,
read-only from the MIT checkout, on twoway_read.provenance's terms.

What a job runs (§ 3):
- the point: twoway_read.point at C3, eps = 2, N (step 1, control 1 at the point, the read's targets, the record's set
  held to its fixed.json, the stored reference and the N = 16 dependency); and the forward-decaying triple, the
  recomputed record's one group at minus the target's centre, held to the three eigenvalues nearest that;
- its paired sets' draws, every one before anything is evolved. For set d, 0 to 7: its three directions as stored, the
  record's fixed.json for 0 and for 1 to 7 the two-way read's set_d.json, held to the SHA-256 its job logged and to the
  landed record's list; and O from guard.member_rng(SEED, 'directions', slot, N, 'C3', 2.0, d), the seed first passed
  through guard.require_seed as a seed outside the registered run: the factor Q of the QR of one 3 x 3 draw of standard
  normals, each column times the sign of R's matching diagonal entry. For direction i: y = [dc, dv - i w dc], real;
  x = sqrt(2) y/|y| + B_d O[:, i], with B_d member.target_basis of the forward-decaying triple; then member.directions'
  steps after its x (member.py, lines 132 to 137). The set's starts, H0, member.step5's h0, C-bar and w-bar, and n0, as
  twoway_read.fresh forms them; its values on both triples, member.excitation's and in orthonormal bases, beside the
  stored directions' own; the stored directions given back by the steps from y alone; all logged;
- the reproduction, in job 1 first: the record's set unchanged, read forward (c3_read.run_set at f = 1) and fitted
  (twoway_read.fit_read); its two fits against the C3 read's set_fwd_1.json, held to its job's logged SHA-256 and to
  the landed list, the six matched one to one at the least largest distance, every pair within c3_read.R0_TOL b_g, and
  the record's set not excluded. Its result, repro.json, opens every paired set's fit: no paired set is fitted before
  it records a pass, and if it fails no job runs or fits anything more. If job 1 ends without writing it, killed or
  stopped, the gate closes as for a failure (twoway_read.Gate, its look made for this script's jobs);
- per paired set, the forward read, run once the gate is not closed and fitted once it has opened; the halves; the
  centres (twoway_read.read_centres: the centre test where both fits admit); beside it, the same set's forward read
  along M8.20.1's draw: the two-way read's as its set_d.json holds it, and for the record's set the C3 read's, its
  centres taken here post hoc.

The jobs, one per performance core: 1 (the reproduction, the record's paired set 0, set 1), 2 (sets 2, 3), 3 (sets 4,
5), 4 (sets 6, 7). Each runs step 1 itself. Every output is written once and its SHA-256 logged in the job's log.

The assembly (§ 4) is refused while any job's log has no ending line and its process still runs. It reads every output
held to its logged SHA-256: the reproduction first; then every paired set: the judged sets, those with controls 1 and 7,
the guard and every run passing and both triples' smallest values at least LINE in member.excitation's measure; in
each, whether the read passes (admits in both fits, its centre agreeing), the record's pattern by fit, and the pairs;
then the readings table (judge). A judged set where the read fails is a stop, the run complete or not, its missing sets
named; otherwise a set without its output leaves the run incomplete and no reading is made (a set goes unjudged only
by what it measured, never because a job died).

Usage:
  python3 -I -B -u mirror_read.py --dev              the development checks: the readings table and the terms on planted
                                                     sets; at N = 16, variant C's draw against its file, the seeds, and
                                                     the record's directions given back by the paired steps; at N = 32,
                                                     step 1 and the eight paired draws with their values, no evolution,
                                                     and the forward reads along M8.20.1's draw beside them
  python3 -I -B -u mirror_read.py --start            makes out/mirror_<UTC start>/ and logs the provenance; prints it
  python3 -I -B -u mirror_read.py --job NAME DIR     one job, 1 to 4, into DIR
  python3 -I -B -u mirror_read.py --assemble DIR     the readings, once every job has ended (refused while one runs)
--start, --job and --assemble are refused unless this file's SHA-256 stands in LOG.md as frozen. With --n16 each takes
the same path at C3's point at N = 16, a rehearsal: --start then makes a temporary folder, no freeze is needed, the
stored directions are the two-way read's rehearsal's (tools/dev_twoway/rehearsal_n16/), and the reproduction is held to
the C3 read's own rehearsal at N = 16 (tools/dev_c3/rehearsal_n16/)."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import twoway_read as tw  # noqa: E402  (the two-way read's functions; it imports c3_read, which puts M8.20.1's run/ on the path)
from twoway_read import c3, sc, guard, ld, rc, mb  # noqa: E402,F401
fn = mb.fn
assert tw.c3 is c3 and c3.mb is mb and sc.rc is rc and mb.rc is rc, "the two-way read's imports are not the mirror read's"

SEED = 20261216
SETS = tuple(range(8))               # 0: the record's paired set; 1 to 7: the two-way read's sets, paired
MIN_JUDGED = 5
LINE = 1e-2                          # § 4: each triple's smallest value, as member.excitation measures it, at least this
GIVE_BACK = 1e-14                    # § 3: given y alone, the steps give each stored direction back within this
JOBS = {'1': ['record', 0, 1], '2': [2, 3], '3': [4, 5], '4': [6, 7]}
TWOWAY_RUN = 'out/twoway_20261215T161409Z'
TWOWAY_REHEARSAL = 'tools/dev_twoway/rehearsal_n16'
DESIGN = 'DESIGN_mirror_v3.md'
READINGS = ('The mirror read holds', 'The mirror read stops')
FITS = tw.FITS
NO_REPRO = 'the reproduction failed or was not made, so nothing else is run or fitted'


class Stop(c3.Stop):
    """The job ends here, with why."""


def fmt(xs, p=3):
    return '[' + ', '.join(f'{x:.{p}g}' for x in xs) + ']'


# ---- provenance -----------------------------------------------------------------------------------------------------
def provenance():
    """twoway_read.provenance's terms (its checkout, trees, blobs and pins, and c3_read.py frozen and landed), and
    twoway_read.py frozen in LOG.md and in the landed record's list."""
    pv = tw.provenance()
    me2 = c3.sha(tw.__file__)
    pv.update(twoway_read=me2, twoway_ok=dict(frozen=c3.frozen_in_log(me2), landed=tw.landed().get('twoway_read.py') == me2))
    pv['ok'] = bool(pv['ok'] and all(pv['twoway_ok'].values()))
    return pv


# ---- the point and the triples --------------------------------------------------------------------------------------
def coefficient_maps(P):
    """For each triple, the target's then the forward-decaying one's: member.excitation's map from a direction's real
    rotating-frame vector to its coefficients on the triple's eigenvectors (member.py, lines 156 to 159), and R of the
    QR of those eigenvectors, which carries the coefficients into an orthonormal basis of the triple's eigenspace; as
    recon/calib_paired.py takes them."""
    A, V, ev = P['rec']['A'], P['rec']['r']['V'], np.asarray(P['rec']['r']['lam'])
    out = []
    for t in P['triples']:
        Vg = V[:, t['idx']]
        U = np.linalg.svd(A - complex(np.mean(ev[t['idx']])) * np.eye(A.shape[0]))[0]
        L = U[:, -len(t['idx']):]
        out.append((np.linalg.solve(L.conj().T @ Vg, L.conj().T), np.linalg.qr(Vg)[1]))
    return out


def point(N, log):
    """twoway_read.point at N, and the forward-decaying triple: the recomputed record's one group at minus the target's
    centre, held to the three eigenvalues nearest that; member.target_basis on it; both triples' coefficient maps."""
    P = tw.point(N, log)
    P['b'] = P['targets'][0]['b']
    rec, tg = P['rec'], P['targets'][0]
    ev = np.asarray(rec['r']['lam'])
    g = complex(np.mean(ev[tg['idx']]))
    near = sorted(sorted(range(len(ev)), key=lambda j: abs(ev[j] + g.conjugate()))[:3])
    mine = [gr for gr in rec['r']['groups'] if abs(complex(gr['centre']) + g.conjugate()) < 1e-6]
    if len(mine) != 1 or sorted(int(j) for j in mine[0]['idx']) != near:
        raise Stop("the forward-decaying triple is not the record's one group at minus the target's centre, the three "
                   "eigenvalues nearest it")
    P['mirror'] = dict(idx=near, centre=complex(mine[0]['centre']), cls=mine[0]['cls'])
    P['triples'] = [dict(idx=[int(j) for j in tg['idx']]), dict(idx=near)]
    P['Bd'] = mb.target_basis(rec, near)
    P['maps'] = coefficient_maps(P)
    log(f"the forward-decaying triple: indices {near}, centre {P['mirror']['centre']!r}, class {P['mirror']['cls']}; the "
        f"target's {P['triples'][0]['idx']}, centre {g!r}")
    return P


def measure(P, dirs):
    """A set's values on both triples, the target's then the forward-decaying one's: member.excitation's own, the line's
    measure (§ 4); beside them, each triple's values in an orthonormal basis of its eigenspace, and how far the maps'
    values stand from member.excitation's, relative, at most."""
    share, values = mb.excitation(P['rec'], dirs, P['lam'], P['triples'])
    w = np.sqrt(P['lam'])
    X = np.array([np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)]) for dc, dv in dirs]).T
    ortho, apart = [], 0.0
    for (M, Rg), v in zip(P['maps'], values):
        a = M @ X
        ortho.append([float(s) for s in np.linalg.svd(Rg @ a, compute_uv=False)])
        apart = max(apart, float(np.max(np.abs(np.linalg.svd(a, compute_uv=False) - np.asarray(v)) / np.asarray(v))))
    smallest = [float(min(v)) for v in values]
    return dict(values=values, smallest=smallest, clears=bool(all(x >= LINE for x in smallest)), orthonormal=ortho,
                orthonormal_smallest=[min(v) for v in ortho], maps_apart=apart, share_both=share)


# ---- the paired draw ------------------------------------------------------------------------------------------------
def haar(rng):
    """O: the factor Q of the QR of one 3 x 3 draw of standard normals, each column times the sign of R's matching
    diagonal entry, which makes O Haar-distributed."""
    Qm, Rm = np.linalg.qr(rng.normal(size=(3, 3)))
    return Qm * np.sign(np.diag(Rm))


def frame_of(P, dc, dv):
    """y: a lab-frame direction in member.directions' own frame, the real vector [dc, dv - i w dc]."""
    w = np.sqrt(P['lam'])
    return np.concatenate([fn.to_real(dc), fn.to_real(dv - 1j * w * dc)])


def finish(P, x):
    """member.directions' steps after its x (member.py, lines 132 to 137): the lab frame, member.charge_free, the
    normalization."""
    S, c0, m, w = P['S'], P['c0'], P['S'].B.m, np.sqrt(P['lam'])
    zeta, zdot = fn.to_complex(x[:2 * m]), fn.to_complex(x[2 * m:])
    dc, dv = zeta, zdot + 1j * w * zeta
    dq, dp = mb.charge_free(S, c0, 1j * w * c0, fn.to_real(dc), fn.to_real(dv))
    dc, dv = fn.to_complex(dq), fn.to_complex(dp)
    nrm = np.sqrt(np.vdot(dc, dc).real + np.vdot(dv, dv).real)
    return dc / nrm, dv / nrm


def give_back(P, dirs):
    """The steps given y alone, no term added: how far they leave each stored direction, at most, in any entry."""
    worst = 0.0
    for dc, dv in dirs:
        y = frame_of(P, dc, dv)
        a, b = finish(P, np.sqrt(2) * y / np.linalg.norm(y))
        worst = max(worst, float(np.max(np.abs(a - dc))), float(np.max(np.abs(b - dv))))
    return worst


def paired(P, d, dirs):
    """Set d's paired directions (§ 3) from its stored ones, and O."""
    guard.require_seed(SEED, False, P['F'])
    O = haar(guard.member_rng(SEED, 'directions', P['slot'], P['N'], c3.STEM, c3.EPS, d))
    out = []
    for i, (dc, dv) in enumerate(dirs):
        y = frame_of(P, dc, dv)
        out.append(finish(P, np.sqrt(2) * y / np.linalg.norm(y) + P['Bd'] @ O[:, i]))
    return out, O


def stored(P, d):
    """Set d's three directions as stored, their source, and the stored set: the record's fixed.json for 0, as
    c3_read.setup reads it; for 1 to 7 the two-way read's set_d.json (its rehearsal's at N = 16), held to the SHA-256
    its job logged and to the landed record's list."""
    if d == 0:
        path = os.path.join(P['record'], 'fixed.json')
        return P['dirs'], dict(file=os.path.relpath(path, c3.MIT), sha256=c3.sha(path)), None
    base = TWOWAY_RUN if P['N'] == 32 else TWOWAY_REHEARSAL
    run, name = os.path.join(HERE, base), f'set_{d}.json'
    held = c3.held_outputs(run)
    st = c3.read_held(run, name, held)
    if tw.landed().get(f'{base}/{name}') != held[name]:
        raise Stop(f"the two-way read's {base}/{name} is not in the landed record's list at the SHA-256 its job logged")
    if st['draw'] != d or st['N'] != P['N']:
        raise Stop(f"the two-way read's {base}/{name} is not set {d} at N = {P['N']}")
    dirs = [(np.array([complex(*z) for z in a]), np.array([complex(*z) for z in b])) for a, b in st['directions']]
    return dirs, dict(file=f'{base}/{name}', sha256=held[name]), st


def state(P, d, dirs, drawn_by):
    """Set d at the point along dirs: its starts, H0, member.step5's h0, C-bar and w-bar, and n0, as twoway_read.fresh
    forms them (its lines 178 to 184)."""
    c0, w = P['c0'], np.sqrt(P['lam'])
    scale = mb.DELTA * np.sqrt(np.vdot(c0, c0).real + w ** 2 * np.vdot(c0, c0).real)
    starts = [(c0 + s * scale * dc, 1j * w * c0 + s * scale * dvv) for dc, dvv in dirs for s in (1.0, -1.0)]
    H0 = max(float(P['S'].D.energy(c, v)) for c, v in starts)
    h0, cbar, wbar = mb.step5(P['S'], H0)
    return dict(P, name=str(d), draw=d, dirs=dirs, scale=scale, starts=starts, H0=H0, h0=h0, cbar=cbar, wbar=wbar,
                n0=int(math.ceil(P['duration'] / h0)), held=None, drawn_by=drawn_by)


# ---- the reads ------------------------------------------------------------------------------------------------------
def forward_of(fr, centre, b):
    """A forward read's terms: the ranks; whether it admits in both fits and its centre agrees; each refusal; the record's
    pattern by fit (c3_read.halves and c3_read.against)."""
    hv = {k: c3.halves(fr[k], b, 'fwd') for k in FITS}
    admits = all(fr[k]['admission']['ok'] for k in FITS)
    agrees = bool(centre and centre['agrees'])
    return dict(ranks={k: fr[k]['rank'] for k in FITS}, admits=bool(admits), agrees=agrees, passes=bool(admits and agrees),
                refusals={k: fr[k]['admission']['why'] for k in FITS if not fr[k]['admission']['ok']}, centre=centre,
                pattern={k: bool(hv[k]['six'] and c3.against(hv[k]['decay'], hv[k]['grow'])) for k in FITS})


def beside(P, d, st):
    """Set d's forward read along M8.20.1's draw (§ 2): the two-way read's for 1 to 7, as its set_d.json holds it, its
    centre test the two-way read's own; for the record's set the C3 read's (set_fwd_1.json, held to its job's logged
    SHA-256 and to the landed list), its centres taken here post hoc by twoway_read.read_centres at the record's h0."""
    if d != 0:
        out = forward_of(st['reads']['fwd'], st['centres']['fwd'], P['b'])
        return dict(out, source=f"{TWOWAY_RUN if P['N'] == 32 else TWOWAY_REHEARSAL}/set_{d}.json", h0=st['h0'],
                    excluded=[x for x in st['excluded'] if x.startswith('fwd: ')])
    base = tw.C3_RUN if P['N'] == 32 else tw.C3_REHEARSAL
    run, name = os.path.join(HERE, base), 'set_fwd_1.json'
    held = c3.held_outputs(run)
    x = c3.read_held(run, name, held)
    if tw.landed().get(f'{base}/{name}') != held[name]:
        raise Stop(f"the C3 read's {base}/{name} is not in the landed record's list at the SHA-256 its job logged")
    fr = x['reads']['fwd']
    return dict(forward_of(fr, tw.read_centres(fr, P), P['b']), source=f'{base}/{name}', h0=P['h0'], excluded=x['excluded'])


def read_forward(C, log, gate):
    """A set's forward read: run unless the gate has closed, fitted once it has opened; the halves and the centres."""
    s = dict(set=C['name'], draw=C['draw'], N=C['N'], b=C['b'], directions=[[dc, dvv] for dc, dvv in C['dirs']],
             drawn_by=C['drawn_by'], excitation=C['excitation'], H0=C['H0'], h0=C['h0'], cbar=C['cbar'], wbar=C['wbar'],
             n0=C['n0'], held=C.get('held'), runs={}, reads={})
    if gate is not None and gate.look() is False:
        return dict(s, reads=None, why=NO_REPRO)
    r, trajs = c3.run_set(C, 'fwd', 1)
    log(f"set {C['name']} fwd: runs {r['seconds_runs']} s, control 1 {r['control1']['worst']}, control 7 "
        f"{r['control7']['worst']}, past C-bar {r['past_cbar'] is not None}, rotation {r.get('rotation')}, "
        f"excluded {r['excluded'] or 'no'}")
    s['runs']['fwd'] = r
    if trajs is not None:
        if gate is not None and not gate.wait():
            del trajs
            return dict(s, reads=None, why=NO_REPRO)
        s['reads']['fwd'] = tw.fit_read(trajs, C)
        del trajs
    s['excluded'] = [f'fwd: {x}' for x in r['excluded']]
    s['halves'] = {w: {k: c3.halves(s['reads'][w][k], C['b'], w) for k in FITS} for w in s['reads']}
    s['centres'] = {w: tw.read_centres(s['reads'][w], C) for w in s['reads']}
    if 'fwd' in s['reads']:
        fr, cen = s['reads']['fwd'], s['centres']['fwd']
        log(f"  set {C['name']} fwd: " + '; '.join(
            f"{k}: rank {fr[k]['rank']}, six {s['halves']['fwd'][k]['six']}, admitted {fr[k]['admission']['ok']}" for k in FITS)
            + (f"; centre {cen['error_bg']:.4g} b_g, floor {cen['floor_bg']:.3g} b_g against {cen['bound_bg']:.4g}, "
               f"agrees {cen['agrees']}" if cen else ''))
    return s


def reproduction(s, N):
    """The record's set's two forward fits against the C3 read's, held to its job's logged SHA-256 and to the landed list;
    as twoway_read.reproduction makes it, for the forward read alone."""
    base = tw.C3_RUN if N == 32 else tw.C3_REHEARSAL
    d = os.path.join(HERE, base)
    held, sums, name = c3.held_outputs(d), tw.landed(), 'set_fwd_1.json'
    theirs = c3.read_held(d, name, held)['reads']['fwd']
    files = {name: dict(sha256=held[name], landed=sums.get(f'{base}/{name}') == held[name])}
    out = dict(source=base, files=files, excluded=s.get('excluded'), fits={})
    mine_all = s['reads'].get('fwd') if s.get('reads') else None
    for k in FITS:
        t, mine = theirs[k], (mine_all[k] if mine_all else None)
        row = dict(record_rank=t['rank'], rank=mine['rank'] if mine else None)
        a, tt = (tw.gated(mine)[0] if mine else []), tw.gated(t)[0]
        row['six'] = len(a) == 6 and len(tt) == 6
        row['largest_bg'] = tw.least_largest(a, tt) / s['b'] if row['six'] else None
        row['within'] = bool(row['six'] and row['largest_bg'] <= c3.R0_TOL)
        row['bit_for_bit'] = bool(mine and mine['eigenvalues'] == t['eigenvalues'])
        out['fits'][k] = row
    out['passed'] = bool(all(f['landed'] for f in files.values()) and mine_all is not None and not s['excluded']
                         and all(r['within'] for r in out['fits'].values()))
    return out


# ---- the jobs and the gate ------------------------------------------------------------------------------------------
def running(d, name):
    """Whether a Python process runs mirror_read.py --job NAME on the folder d: twoway_read.running's test, for this
    script."""
    tag, key = os.path.basename(os.path.normpath(d)), f'mirror_read.py --job {name} '
    ps = subprocess.run(['ps', '-axww', '-o', 'command='], capture_output=True, text=True, check=True).stdout
    for c in ps.splitlines():
        c = c.strip()
        if key in c and 'python' in os.path.basename(c.split(' ', 1)[0]).lower():
            arg = c.split(key, 1)[1].split(' --', 1)[0].strip()
            if arg and os.path.basename(os.path.normpath(arg)) == tag:
                return True
    return False


class Gate(tw.Gate):
    """twoway_read.Gate: whether paired sets may be fitted, the reproduction's result once job 1 has written it and
    logged its SHA-256; its look asks for this script's job 1."""
    def look(self):
        if self.state is None:
            self.state = self.held()
        if self.state is None and not running(self.d, '1'):
            self.state = self.held()
            if self.state is None:
                self.state = False
                e = tw.ending(self.d, '1')
                self.log('the reproduction not made: job 1 has ended without it, ' + (f'its ending line "{e}"' if e else 'with no ending line in its log'))
        return self.state


def prepare(P, d, log):
    """Set d's paired draw and state, before anything is evolved, with its values, the stored directions' values and
    give-back, its frame, and the forward read beside it."""
    dirs, source, st = stored(P, d)
    new, O = paired(P, d, dirs)
    C = state(P, d, new, f"the stored directions ({source['file']}), paired: O from guard.member_rng({SEED}, 'directions', "
                         f"'{P['slot']}', {P['N']}, '{c3.STEM}', {c3.EPS}, {d})")
    C['excitation'] = measure(P, new)
    extra = dict(stored=dict(source, excitation=measure(P, dirs), give_back=give_back(P, dirs)), frame=O, beside=beside(P, d, st))
    ex, sx = C['excitation'], extra['stored']['excitation']
    log(f"set {d}: H0 {C['H0']!r}, h0 {C['h0']!r}, C-bar {C['cbar']!r}, n0 {C['n0']}; each triple's smallest value, the "
        f"target's and the forward-decaying one's: paired {fmt(ex['smallest'])} (orthonormal {fmt(ex['orthonormal_smallest'])}), "
        f"stored {fmt(sx['smallest'])} (orthonormal {fmt(sx['orthonormal_smallest'])}); both clear {LINE}: {ex['clears']}; the "
        f"stored directions given back within {extra['stored']['give_back']:.1e}; beside, the forward read along "
        f"M8.20.1's draw admits {extra['beside']['admits']}, agrees {extra['beside']['agrees']}")
    return C, extra


def job(name, d, log, N=32):
    """One job's items, in order, at C3's point at N: every paired draw first, then the reads."""
    P = point(N, log)
    gate = Gate(d, log)
    ready = {item: prepare(P, item, log) for item in JOBS[name] if item != 'record'}
    for item in JOBS[name]:
        if item == 'record':
            C = dict(P, drawn_by="the record's fixed.json", excitation=measure(P, P['dirs']))
            log(f"the record's set: H0 {C['H0']!r}, h0 {C['h0']!r}, C-bar {C['cbar']!r}, n0 {C['n0']}; each triple's "
                f"smallest value {fmt(C['excitation']['smallest'])}")
            s = read_forward(C, log, None)
            r = reproduction(s, N)
            c3.write_out(d, 'set_record.json', s, log)
            c3.write_out(d, 'repro.json', r, log)
            log('the reproduction ' + ('passed' if r['passed'] else 'FAILED') + ': ' + '; '.join(
                f"{k}: ranks {x['rank']}/{x['record_rank']}, six within {x['largest_bg']} b_g, bit for bit {x['bit_for_bit']}"
                for k, x in r['fits'].items()) + f"; excluded {r['excluded'] or 'no'}; landed {[f['landed'] for f in r['files'].values()]}")
            gate.state = r['passed']
            if not r['passed']:
                log('the reproduction failed: this job reads nothing more')
                return False
            continue
        C, extra = ready[item]
        s = read_forward(C, log, gate)
        s.update(extra)
        c3.write_out(d, f'set_{item}.json', s, log)
        if s['reads'] is None:
            log('the reproduction failed or was not made: this job reads nothing more')
            return False
    return True


# ---- the assembly ---------------------------------------------------------------------------------------------------
def summary(s):
    """A paired set's terms (§ 4): whether it is judged; whether the read passes in it; the record's pattern by fit; the
    same set's forward read along M8.20.1's draw, beside."""
    if s.get('reads') is None:
        return dict(judged=False, why=s.get('why', 'not read'))
    smallest = [float(min(v)) for v in s['excitation']['values']]
    clears = all(x >= LINE for x in smallest)
    fwd = forward_of(s['reads']['fwd'], s['centres']['fwd'], s['b']) if 'fwd' in s['reads'] else None
    b = s['beside']
    return dict(judged=bool(fwd is not None and not s['excluded'] and clears), excluded=s['excluded'], smallest=smallest,
                clears=bool(clears), admits=bool(fwd and fwd['admits']), agrees=bool(fwd and fwd['agrees']),
                passes=bool(fwd and fwd['passes']), refusals=fwd['refusals'] if fwd else None,
                pattern=fwd['pattern'] if fwd else None, centre=fwd['centre'] if fwd else None,
                beside={k: b[k] for k in ('source', 'admits', 'agrees', 'passes', 'refusals', 'pattern', 'centre')})


def why_not(sm):
    """Why a paired set is not judged."""
    if sm is None:
        return 'no output'
    if 'why' in sm:
        return sm['why']
    if sm['excluded']:
        return f"excluded: {sm['excluded']}"
    return f"below the line: smallest values {sm['smallest']}"


def judge(sums, repro_ok):
    """§ 4's terms and readings, from the paired sets' summaries and the reproduction."""
    judged = [n for n in SETS if n in sums and sums[n]['judged']]
    failing = [n for n in judged if not sums[n]['passes']]
    out = dict(judged=judged, passing=[n for n in judged if sums[n]['passes']], failing=failing,
               not_judged={n: why_not(sums.get(n)) for n in SETS if n not in judged},
               counts=dict(judged=len(judged), passes=len(judged) - len(failing),
                           admits=sum(sums[n]['admits'] for n in judged), agrees=sum(sums[n]['agrees'] for n in judged),
                           pattern={k: sum(sums[n]['pattern'][k] for n in judged) for k in FITS},
                           pattern_either=sum(any(sums[n]['pattern'].values()) for n in judged)),
               pairs=dict(passes_where_refused=[n for n in judged if sums[n]['passes'] and not sums[n]['beside']['admits']],
                          fails_where_admitted=[n for n in judged if not sums[n]['passes'] and sums[n]['beside']['admits']]),
               record=dict(judged=0 in judged, passes=bool(0 in judged and sums[0]['passes'])))
    if not repro_ok:
        return dict(out, reading=None, why='the reproduction failed or was not made: nothing else is read, and the difference is the finding')
    if failing:
        return dict(out, reading=READINGS[1], why=f'the read fails in judged sets {failing}')
    missing = [n for n in SETS if n not in sums]
    if missing:
        return dict(out, reading=None, why=f'the run is incomplete: sets {missing} have no output')
    if len(judged) >= MIN_JUDGED:
        return dict(out, reading=READINGS[0], why=f'the read passes in each of {len(judged)} judged sets')
    return dict(out, reading=None, why=f'{len(judged)} sets judged, fewer than {MIN_JUDGED}, the read passing in each')


def assemble(d, log, N=32):
    held = c3.held_outputs(d)
    repro = c3.read_held(d, 'repro.json', held) if 'repro.json' in held else None
    sets = {n: c3.read_held(d, f'set_{n}.json', held) for n in SETS if f'set_{n}.json' in held}
    sums = {n: summary(s) for n, s in sets.items()}
    out = judge(sums, bool(repro and repro['passed']))
    out.update(N=N, jobs={j: tw.ending(d, j) or ('gone without an ending line' if os.path.exists(os.path.join(d, f'job_{j}.out')) else 'no log')
                          for j in JOBS},
               repro=repro, sets=sums, missing=[n for n in SETS if n not in sets],
               figures={n: dict(H0=s['H0'], h0=s['h0'], cbar=s['cbar'], n0=s['n0'], excitation=s['excitation'],
                                stored=s.get('stored'), frame=s.get('frame')) for n, s in sets.items()},
               controls={n: {w: dict(excluded=r['excluded'], control1=r['control1']['worst'], control7=r['control7']['worst'],
                                     past_cbar=r['past_cbar'], rotation=r.get('rotation')) for w, r in s['runs'].items()}
                         for n, s in sets.items()})
    return out


# ---- the development check ------------------------------------------------------------------------------------------
def planted_set(values, ok=(True, True), agrees=True, beside_admits=False, excluded=(), spread=1e-3):
    """A paired set's output with planted fits, values and centre test, as read_forward and job write it."""
    fr = {}
    for k, o in zip(FITS, ok):
        fr[k] = tw.planted_fit([0.02, 0.02 + 2e-5, 0.02 - 2e-5], [-0.02 - spread, -0.02, -0.02 + spread], ok=o)
        fr[k]['rank'] = 6
    cen = dict(agrees=agrees, error_bg=0.5, floor_bg=0.05, bound_bg=1.94) if all(ok) else None
    bes = dict(source='planted', admits=beside_admits, agrees=beside_admits, passes=beside_admits, refusals={},
               pattern={k: False for k in FITS}, centre=None)
    return dict(reads={'fwd': fr}, excluded=list(excluded), b=1e-4, excitation=dict(values=values), centres={'fwd': cen},
                beside=bes)


def dev(log):
    ok = True
    # the terms and the readings table on planted sets
    V, LOW, EDGE = [[0.2, 0.1, 0.05], [0.2, 0.1, 0.06]], [[0.2, 0.1, 0.0099], [0.2, 0.1, 0.06]], [[0.2, 0.1, 0.01], [0.2, 0.1, 0.01]]
    good = {n: planted_set(V) for n in SETS}
    cases = [('all eight pass', good, True, READINGS[0]),
             ('set 4 refused in the floor fit', {**good, 4: planted_set(V, ok=(True, False))}, True, READINGS[1]),
             ("set 4's centre refused", {**good, 4: planted_set(V, agrees=False)}, True, READINGS[1]),
             ("0 to 2 below the line, five pass, the record's set not judged", {**good, **{n: planted_set(LOW) for n in (0, 1, 2)}}, True, READINGS[0]),
             ('0 to 3 below the line, four pass', {**good, **{n: planted_set(LOW) for n in (0, 1, 2, 3)}}, True, None),
             ('0 to 3 below the line, set 5 refused', {**good, **{n: planted_set(LOW) for n in (0, 1, 2, 3)}, 5: planted_set(V, ok=(False, True))}, True, READINGS[1]),
             ('set 6 excluded by control 7, refused', {**good, 6: planted_set(V, ok=(False, False), excluded=['fwd: control 7'])}, True, READINGS[0]),
             ('set 2 below the line and refused', {**good, 2: planted_set(LOW, ok=(False, False))}, True, READINGS[0]),
             ('every set at the line exactly', {n: planted_set(EDGE) for n in SETS}, True, READINGS[0]),
             ('every set below the line', {n: planted_set(LOW) for n in SETS}, True, None),
             ('the reproduction failed', good, False, None),
             ('set 7 with no output', {n: good[n] for n in range(7)}, True, None),
             ('set 7 with no output, set 3 refused', {**{n: good[n] for n in range(7)}, 3: planted_set(V, ok=(False, True))}, True, READINGS[1])]
    g = True
    for what, sets, rp, want in cases:
        got = judge({n: summary(s) for n, s in sets.items()}, rp)
        g &= got['reading'] == want
        if got['reading'] != want:
            log(f"  planted terms, {what}: got {got['reading']}, wanted {want}")
    j = judge({n: summary(s) for n, s in cases[11][1].items()}, True)
    g &= j['why'] == 'the run is incomplete: sets [7] have no output' and j['not_judged'] == {7: 'no output'}
    j = judge({n: summary(s) for n, s in cases[12][1].items()}, True)
    g &= j['why'] == 'the read fails in judged sets [3]' and j['not_judged'] == {7: 'no output'}
    j = judge({n: summary(s) for n, s in cases[3][1].items()}, True)
    g &= j['record'] == dict(judged=False, passes=False) and j['judged'] == [3, 4, 5, 6, 7]
    log(f"the readings table and the terms on {len(cases)} planted cases: {'as written' if g else 'WRONG'}; the line taken "
        f"at 10^-2 inclusive, a set below it or excluded deciding nothing, the record's set not needed for a hold, a "
        f"stop at any number judged, even with the run incomplete and its missing sets named, and no other reading from an "
        f"incomplete run")
    ok &= g
    # the pairs, the pattern and the counts
    sets = {**good, 1: planted_set(V, beside_admits=False), 3: planted_set(V, ok=(False, True), beside_admits=True),
            7: planted_set(V, agrees=False, beside_admits=True), 5: planted_set(V, spread=5e-3)}
    j = judge({n: summary(s) for n, s in sets.items()}, True)
    p = (j['pairs'] == dict(passes_where_refused=[0, 1, 2, 4, 5, 6], fails_where_admitted=[3, 7])
         and j['counts']['pattern'] == {'full': 1, 'floor': 1} and j['counts']['pattern_either'] == 1
         and j['counts']['admits'] == 7 and j['counts']['agrees'] == 6 and j['counts']['passes'] == 6)
    log(f"the pairs, the pattern and the counts on planted sets: {p} ({j['pairs']}, {j['counts']})")
    ok &= p
    # N = 16: variant C's draw against its file; the seeds; the record's directions given back
    P16 = point(16, log)
    vc = os.path.join(c3.MIT, c3.OW_REL, 'm8-20-1', 'reads', 'out', 'run_20261207T001423Z', 'directions_C.json')
    with open(vc, encoding='utf-8') as f:
        VC = json.load(f)
    tg = P16['targets']
    dirs = mb.directions(P16['S'], P16['rec'], P16['c0'], P16['lam'], [j for t in tg for j in t['idx']], max(t['size'] for t in tg),
                         guard.member_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0))
    mine = [[[[float(z.real), float(z.imag)] for z in part] for part in pair] for pair in dirs]
    with open(os.path.join(HERE, 'sources', 'n16_reads_run.out'), encoding='utf-8') as f:
        logged = next(line.split()[-1] for line in f if line.startswith('directions_C.json '))
    a1 = mine == VC['directions'] and c3.sha(vc) == logged
    log(f"variant C redrawn at N = 16 (guard.member_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0)): its "
        f"directions_C.json bit for bit {a1}")
    try:
        guard.require_seed(P16['F']['seed'], False, P16['F'])
        a2 = False
    except PermissionError as e:
        a2 = 'refused outside the registered run' in str(e)
    guard.require_seed(SEED, False, P16['F'])
    a2 &= SEED not in (P16['F']['seed'], tw.SEED)
    log(f"guard.require_seed: the registered seed refused here {a2}; {SEED} passes, and is neither it nor the two-way read's")
    gb16 = give_back(P16, P16['dirs'])
    a3 = gb16 <= GIVE_BACK
    log(f"the paired steps given y alone give the record's N = 16 directions back within {gb16:.1e}, against {GIVE_BACK}: {a3}")
    ok &= a1 and a2 and a3
    # N = 32: step 1; the eight sets' stored directions, their give-back, and the paired draws with their values; the
    # forward reads along M8.20.1's draw beside them; the reproduction's comparison on the C3 read's own fits
    P = point(32, log)
    design = {0: (0.074, 1.2e-3), 1: (0.031, 1.3e-4), 2: (0.023, 2.7e-5), 3: (0.067, 1.9e-3), 4: (0.017, 1.1e-4),
              5: (0.023, 1.9e-3), 6: (0.079, 1.0e-3), 7: (0.024, 1.6e-3)}            # DESIGN_mirror_v3 § 1's table
    b1 = b2 = b3 = b4 = True
    clear = {}
    for d in SETS:
        dirs, src, st = stored(P, d)
        gb = give_back(P, dirs)
        b1 &= gb <= GIVE_BACK
        if d:
            again = tw.draw(P, d)
            same = all(np.array_equal(a, x) and np.array_equal(b, y) for (a, b), (x, y) in zip(again, dirs))
            Cs = state(P, d, dirs, '')
            held = all(Cs[k] == st[k] for k in ('H0', 'h0', 'cbar', 'n0'))
            b2 &= same and held
        sx = measure(P, dirs)
        b3 &= all(float(f'{x:.2g}') == y for x, y in zip(sx['smallest'], design[d]))
        C, extra = prepare(P, d, log)
        clear[d] = C['excitation']['clears']
        bs = extra['beside']
        want = d in (3, 7)
        b4 &= bs['admits'] == want and bs['agrees'] == want
        if d == 0:
            b4 &= 'not mirrored on the left within b_g' in bs['refusals'].get('floor', '') and 'full' not in bs['refusals']
        if want:
            b4 &= (round(bs['centre']['error_bg'], 3), round(bs['centre']['floor_bg'], 3)) == {3: (0.659, 0.069), 7: (0.649, 0.053)}[d]
        log(f"  set {d}: stored from {src['file']}" + (f", the two-way read's draw redrawn bit for bit {same}, its H0, h0, "
                                                      f"C-bar and n0 as stored bit for bit {held}" if d else '')
            + f"; stored values as design § 1's table gives them {[float(f'{x:.2g}') for x in sx['smallest']] == list(design[d])}")
    log(f"at N = 32: every stored direction given back within {GIVE_BACK} {b1}; the two-way read's sets redrawn and held "
        f"{b2}; the stored directions' smallest values as design § 1's table gives them {b3}; the forward reads along "
        f"M8.20.1's draw beside them as RESULT_twoway and the method note give them (admitted, the centre agreeing, in sets "
        f"3 and 7 alone; the record's refused in its floor fit) {b4}")
    ok &= b1 and b2 and b3 and b4
    log(f"the eight paired sets clearing the line on both triples (reported, not a check): {clear}")
    held = c3.held_outputs(os.path.join(HERE, tw.C3_RUN))
    S = dict(b=P['b'], excluded=[], reads={'fwd': c3.read_held(os.path.join(HERE, tw.C3_RUN), 'set_fwd_1.json', held)['reads']['fwd']})
    r = reproduction(S, 32)
    b5 = r['passed'] and all(x['bit_for_bit'] and x['largest_bg'] == 0.0 for x in r['fits'].values())
    log(f"the reproduction's comparison on the C3 read's own forward fits: passed {r['passed']}, bit for bit and 0 b_g apart in "
        f"both fits {b5}")
    ok &= b5
    return ok


def main(argv):
    modes = [m for m in ('--dev', '--start', '--job', '--assemble') if m in argv]
    if len(modes) != 1 or not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        print(__doc__.split('Usage:')[1])
        print('refused: give exactly one mode, under python3 -I -B')
        return 2
    mode, me = modes[0], c3.sha(os.path.abspath(__file__))
    n = 16 if '--n16' in argv else 32
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    if mode != '--dev' and n == 32 and not c3.frozen_in_log(me):
        print(f"refused: this file's SHA-256, {me}, is not in LOG.md as frozen")
        return 2
    console, name = None, None
    if mode == '--start':
        if n == 32:
            d = os.path.join(HERE, 'out', 'mirror_' + time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()))
            os.makedirs(d, exist_ok=False)
        else:
            d = tempfile.mkdtemp(prefix='mirror-rehearsal-')
        console = open(os.path.join(d, 'start.out'), 'x', encoding='utf-8')
    elif mode == '--job':
        name, d = argv[argv.index('--job') + 1], argv[argv.index('--job') + 2]
        if name not in JOBS:
            print(f'refused: no job {name}')
            return 2
        console = open(os.path.join(d, f'job_{name}.out'), 'x', encoding='utf-8')
    elif mode == '--assemble':
        d = argv[argv.index('--assemble') + 1]
        busy = [j for j in JOBS if tw.ending(d, j) is None and running(d, j)]
        if busy:
            print(f"refused: job {', '.join(busy)} still running, with no ending line in its log")
            return 2
        console = open(os.path.join(d, 'assemble.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        if console is not None:
            console.write(msg + '\n')
            console.flush()
    pv = provenance()
    log(f"Paper 3 mirror read, {mode[2:]}{' ' + name if mode == '--job' else ''}{', REHEARSAL at N = 16' if n == 16 else ''}, "
        f"start {stamp}; mirror_read.py {me}; twoway_read.py {pv['twoway_read']}; c3_read.py {pv['c3_read']}; design "
        f"{c3.sha(os.path.join(HERE, DESIGN))}")
    log(f"MIT checkout {pv['head']} (pin {pv['pinned']}), clean {pv['clean']}, trees the pin's {pv['trees']}, blobs {pv['blobs']}, "
        f"at pins {pv['at_pins']}, c3_read.py {pv['c3_ok']}, twoway_read.py {pv['twoway_ok']}, numpy {pv['numpy']}")
    if not pv['ok']:
        log('refused: the checkout is not the pinned, clean code, or c3_read.py or twoway_read.py is not the frozen, landed file')
        return 2
    try:
        if mode == '--dev':
            ok = dev(log)
            log(f"dev: {'ALL PASS' if ok else 'FAILED'}")
            return 0 if ok else 1
        if mode == '--start':
            log(f'run folder {d}')
            print(d)
            return 0
        if mode == '--job':
            ok = job(name, d, log, N=n)
            log(f"end {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}: {'done' if ok else 'stopped at the reproduction'}")
            return 0 if ok else 1
        out = assemble(d, log, N=n)
        c3.write_out(d, 'reading.json', out, log)
        for j, e in out['jobs'].items():
            if e in ('gone without an ending line', 'no log'):
                log(f'job {j}: {e}')
        log(f"judged {out['judged']}; passing {out['passing']}; failing {out['failing']}; counts {out['counts']}; pairs "
            f"{out['pairs']}; the record's paired set {out['record']}; not judged {out['not_judged']}")
        log(f"READING: {out['reading'] or 'none'}: {out.get('why', '')}")
        return 0
    except c3.Stop as e:
        log(f'STOPPED: {e}')
        if mode == '--job' and name == '1' and 'repro.json' not in c3.held_outputs(d):
            c3.write_out(d, 'repro.json', dict(passed=False, why=f'the reproduction not made: {e}'), log)
        return 1
    except Exception as e:
        log(f'ENDED WITH AN EXCEPTION: {type(e).__name__}: {e}')
        if mode == '--job' and name == '1' and 'repro.json' not in c3.held_outputs(d):
            c3.write_out(d, 'repro.json', dict(passed=False, why=f'the reproduction not made: {type(e).__name__}: {e}'), log)
        raise
    finally:
        if console is not None:
            console.close()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
