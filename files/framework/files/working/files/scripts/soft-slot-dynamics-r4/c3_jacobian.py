"""Paper 3, R4's stop at C3: the splitting's one-step Jacobian at C3, eps = 2, N = 32, at h0 and h0/8, reported only, as
DESIGN_c3_v3.md § 3 fixes it (final, its SHA-256 in LOG.md). Bench, 2026-12-14.

By M8.20.1's jacobian.py, imported read-only from the MIT checkout at the pinned commit, with its functions unchanged:
base_step, dcubic, tangent_map, check_map, frame_map, compress, couplings, before_step, identify, projector, estimate,
detected, read_spectrum, step_summary, partner, make_point, tier1_triple, jsonable and write_json. jacobian.py imports
M8.20's member, readcore and loader, as its N = 16 run did, so this runs in its own process, after c3_read.py's forward
job at h0/8.

What replaces jacobian.py's fixtures, which are fixed at N = 16 and read M8.20's record:
- stored_values: M8.20.1's record at N = 32 (fixed.json's h0 and C-bar, reports.json's rotation at h0, the mean of its
  three), and the stored triple's centre, class, size, projector norm, condition, gamma and b_g from M8.16.1's pinned
  record at N = 32, read as jacobian.stored_values reads them at N = 16. im820, the |Im| M8.20's admission refused at
  N = 16, has no counterpart at N = 32 and is stored as not a number;
- member_point: step 1 at N = 32 (member.member_state), the read's targets (M8.20's driver.targets_of, as
  jacobian.member_point takes them), the partner group and make_point, as jacobian.member_point at N = 16. Its
  dimension checks: 4 m = 1,264 real coordinates; the kernel's dimension is reported, and P's rank with it;
- the steps: h0 and h0/8, not LADDER's six. At each, before_step is called as at f = 1, with that step stored in h0's
  place and the measured rotation at that step in M8.20's (w820), since it adds the measured rotation's frame at f = 1
  alone: at h0 the record's, at h0/8 the rotation c3_read.py's forward read measured there (the mean of its three);
- compute: before_step at both steps, everything before any eigenvalue written out and hashed, then the spectra, as
  jacobian.compute orders them. No reading: jacobian.reading's table is LADDER's, and this decides nothing.

Frames, as jacobian.py names them and as this reports them: 'read', the one step's rotation, reported as one_step;
'continuum', sqrt(lam); 'm820', the measured rotation at that step, reported as measured. Per step and frame: resolved
or why not (jacobian.step_summary, at that frame), the six, each half's range of real parts, the largest |Im| and the
centre, the mean of the six |Re|, in b_g; the check and U.

Usage:
  python3 -I -B -u c3_jacobian.py --dev        at N = 16: this compute on jacobian.py's own point and stored values
                                               reproduces its run's spectra at h0 and h0/8 (sources/
                                               n16_jacobian_spectra.json), and this file's stored values and point at
                                               N = 16 are jacobian.py's; writes a temporary folder
  python3 -I -B -u c3_jacobian.py --run DIR    at N = 32, into DIR/jacobian/, once DIR/set_fwd_8.json is written and held
                                               to the SHA-256 its job logged; refused unless this file's SHA-256 stands
                                               in LOG.md as frozen. With --n16, the same path at N = 16 as a rehearsal,
                                               after c3_read.py's rehearsal jobs; no freeze needed"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import copy  # noqa: E402
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
MIT = '/Users/blake/mode-identity-theory/.claude/worktrees/m8-chat-continuation-e3a174'
OW_REL = 'files/tools/files/openwave/files'
OW = os.path.join(MIT, OW_REL)
RUN = os.path.join(OW, 'm8-20-1', 'run')
JAC = os.path.join(OW, 'm8-20-1', 'jacobian', 'jacobian.py')
with open(os.path.join(HERE, 'sources', 'pins.json'), encoding='utf-8') as _f:
    PINS = json.load(_f)
COMMIT = PINS['mit_commit']

_spec = importlib.util.spec_from_file_location('jacobian', JAC)
jac = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(jac)
rc, ld, mb = jac.rc, jac.ld, jac.mb

STEM, EPS = 'C3', 2.0
STEPS = (1, 8)                     # h0/f: h0 and h0/8
COORDS = {16: 200, 32: 1264}       # 4 m: m = 50 and 316 at C3's slot at N = 16 and 32
FRAMES = {'read': 'one_step', 'continuum': 'continuum', 'm820': 'measured'}


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def git(*args):
    return subprocess.run(['git', '-C', MIT] + list(args), capture_output=True, text=True, check=True).stdout.strip()


def provenance():
    """The checkout at the pin and clean where the code and the records are read; jacobian.py at its pin and blob."""
    head = git('rev-parse', 'HEAD')
    dirty = git('status', '--porcelain', '--', OW_REL + '/m8-20-1', OW_REL + '/m8-20',
                'files/framework/files/working/files/scripts/soft-slot-dynamics-m8-16-1')
    files = {'jacobian.py': JAC, 'member.py': mb.__file__, 'readcore.py': rc.__file__, 'loader.py': ld.__file__,
             'tier1.py': jac.TIER1}
    out = dict(head=head, pinned=COMMIT, clean=not dirty, numpy=np.__version__,
               files={k: dict(path=os.path.relpath(v, MIT), sha256=sha(v)) for k, v in files.items()})
    out['at_pins'] = {'jacobian.py': out['files']['jacobian.py']['sha256'] == sha(os.path.join(HERE, 'sources', 'jacobian.py')),
                      'tier1.py': out['files']['tier1.py']['sha256'] == PINS['tier1.py']}
    out['blobs'] = {k: git('hash-object', v) == git('rev-parse', '%s:%s' % (COMMIT, os.path.relpath(v, MIT))) for k, v in files.items()}
    out['ok'] = head == COMMIT and out['clean'] and all(out['at_pins'].values()) and all(out['blobs'].values())
    return out


# ---- the fixtures at N = 32 -----------------------------------------------------------------------------------------
def stored_triple(n):
    """The stored triple at cutoff n, as jacobian.stored_values reads it at N = 16: the one slow group of M8.16.1's
    pinned record at the point (loader's pin), its centre, class, size, projector norm and condition, with
    b_g = readcore.tolerance of its leading order, as driver.targets_of forms it."""
    stored = ld.load(STEM, n, EPS)
    ld.check(stored, STEM, n, EPS)
    rel = f'run/out/{STEM}.json'
    with open(os.path.join(ld.M8161, rel), 'rb') as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != ld.PINS.get(rel):
        raise ld.Refused(f'{rel} differs from its pin')
    cut = json.loads(raw)['cutoffs'][str(n)]['points']
    key = [k for k in cut if abs(float(k) - EPS) < 1e-9]
    summ = cut[key[0]]['summary']['groups']
    slow = [(i, g) for i, g in enumerate(summ) if abs(complex(*g['c'])) < rc.SLOW_RADIUS]
    ref = ld.reference(stored)['groups']
    if len(slow) != 1 or len(ref) != 1 or slow[0][1]['cls'] != 'real' or slow[0][1]['size'] != 3:
        raise ld.Refused('the point: one slow group, a real triple, expected')
    i, g = slow[0]
    centre = complex(*g['c'])
    if centre != complex(*ref[0]['stored']):
        raise ld.Refused("the summary's slow group is not the reference's")
    return dict(index=i, cls=g['cls'], size=int(g['size']), centre=centre, gamma=centre.real, pnorm=float(g['pnorm']),
                cond=float(g['cond']), b=rc.tolerance(complex(*ref[0]['lead'])), lam_stored=float(stored.lam))


def stored_values_n(n=32):
    """M8.20.1's record at n and the stored triple there, under the keys jacobian.py reads."""
    base = os.path.join(RUN, 'record', 'reads', f'C3_eps2_N{n}')
    with open(os.path.join(base, 'fixed.json'), encoding='utf-8') as f:
        fx = json.load(f)
    with open(os.path.join(base, 'reports.json'), encoding='utf-8') as f:
        rp = json.load(f)
    rot = [float(x) for x in rp['rotation']['1']]
    return dict(h0=float(fx['h0']), cbar=float(fx['cbar']), rot820=rot, w820=sum(rot) / len(rot), im820=math.nan,
                **stored_triple(n))


def member_point_n(sv, n=32):
    """Step 1 at n, then the point, as jacobian.member_point at N = 16: (point, None), or (None, the failed field and
    why)."""
    import driver as dv
    if os.path.dirname(os.path.abspath(dv.__file__)) != jac.M820:
        raise RuntimeError(f'driver imported from {dv.__file__}, not M8.20\'s')
    st = mb.member_state(STEM, n, EPS)
    if not st['ok']:
        return None, dict(field=st['field'], why=st['why'], seed=st.get('seed'), solved=st.get('solved'))
    S, c0, lam, rec = st['S'], st['c'], st['lam'], st['rec']
    tg = dv.targets_of(ld.reference(st['stored']), rec['r'])
    if len(tg) != 1 or tg[0]['cls'] != sv['cls'] or tg[0]['size'] != sv['size'] or tg[0]['b'] != sv['b']:
        return None, dict(field='targets', why=f'the read\'s targets {tg!r} are not the stored triple')
    if 4 * S.B.m != COORDS[n]:
        return None, dict(field='dimensions', why=f'm = {S.B.m}')
    minus, dist = jac.partner(rec['r'], tg[0]['idx'])
    pt = jac.make_point(S.e, S.X.cubic, c0, lam, rec, tg[0]['idx'], minus, sv)
    pt.step1 = dict(seed=st['seed'], solved=st['solved'], partner_distance=dist, V0=int(rec['r']['V0'].shape[1]))
    return pt, None


# ---- the two steps --------------------------------------------------------------------------------------------------
def at_step(pt, f, w_measured):
    """The point as before_step reads it at f = 1, for the step h0/f: h0/f in h0's place and the measured rotation at
    that step in M8.20's. With no measured rotation (its runs stopped past C-bar), no measured frame."""
    p = copy.copy(pt)
    if w_measured is None:
        p.sv, p.m820 = dict(pt.sv, h0=pt.sv['h0'] / f), False
    else:
        p.sv = dict(pt.sv, h0=pt.sv['h0'] / f, w820=float(w_measured))
    return p


def frame_summary(b, sp, name):
    """jacobian.step_summary at the frame name: the frame put in the read frame's place, the rest as it stands."""
    if 'stopped' in b or not b['check']['passed']:
        return jac.step_summary(b, sp)
    if name not in b['frames']:
        return dict(f=b['f'], resolved=False, why=f'no frame {name} at this step')
    bb = dict(b, frames=dict(b['frames'], read=b['frames'][name]))
    ss = dict(sp, read=sp[name])
    return jac.step_summary(bb, ss)


def halves(six, b, centre):
    """The six in b_g: each half's range of real parts, the largest |Im|, and the centre, the mean of the six |Re|."""
    z = np.array([complex(*x) for x in six], complex)
    right, left = z[z.real > 0], z[z.real < 0]
    return dict(six=[[float(x.real), float(x.imag)] for x in z],
                right_range_bg=float(np.ptp(right.real) / b) if len(right) else None,
                left_range_bg=float(np.ptp(left.real) / b) if len(left) else None,
                im_bg=float(np.abs(z.imag).max() / b), centre=float(np.abs(z.real).mean()),
                centre_minus_stored_bg=float((np.abs(z.real).mean() - centre.real) / b))


def compute(pt, outdir, log, triple, steps):
    """steps: [(f, the measured rotation at h0/f, or None)]. Every step's before-data, written and hashed before any eigenvalue;
    then the spectra, written; then the summary. Returns (summary, hashes)."""
    befores, mats, pts = [], {}, {}
    arrays = dict(c0=pt.c0, v0=1j * pt.w0 * pt.c0, P=pt.P, Q=pt.Q, Vrec_plus=pt.Vrec[:, pt.plus],
                  Vrec_minus=pt.Vrec[:, pt.minus])
    for f, wm in steps:
        t0 = time.time()
        pts[f] = at_step(pt, f, wm)
        b, arr, mats[f] = jac.before_step(pts[f], 1)
        b['f'] = f
        befores.append(b)
        arrays.update({f'f{f}_{k}': v for k, v in arr.items()})
        log(f"h0/{f}: " + (b['stopped'] if 'stopped' in b else
                           f"h {b['h']!r}, w {b['w']!r} (w - omega {b['w_minus_omega']:.3e}), check {b['check']['rel']:.2e} "
                           f"{'passed' if b['check']['passed'] else 'FAILED'}, " +
                           ', '.join(f"{FRAMES[k]} at {v['w']!r}: {v['failed']}" if 'failed' in v else
                                     f"{FRAMES[k]} at {v['w']!r}: |dM_P| {v['dMP']:.2e}, U before {v['U_pre']:.3e}"
                                     for k, v in b['frames'].items()))
            + f" ({time.time() - t0:.1f} s)")
    hashes = {'before.json': jac.write_json(os.path.join(outdir, 'before.json'),
                                            dict(befores=befores, stored=pt.sv, qgap=pt.qgap, lam=pt.lam, w0=pt.w0,
                                                 triple_idx=dict(plus=pt.plus, minus=pt.minus),
                                                 step1=getattr(pt, 'step1', None), steps=steps))}
    with open(os.path.join(outdir, 'before.npz'), 'xb') as f:
        np.savez_compressed(f, **arrays)
    hashes['before.npz'] = sha(os.path.join(outdir, 'before.npz'))
    for k, v in hashes.items():
        log(f'{k} {v}, written before any eigenvalue')
    spectra, summary = [], dict(steps=[], b=pt.sv['b'], stored_centre=pt.sv['centre'])
    for b in befores:
        f = b['f']
        if 'stopped' in b or not b['check']['passed']:
            spectra.append(dict(f=f, none='no spectrum: ' + (b.get('stopped') or 'the check failed')))
            summary['steps'].append(dict(f=f, h=b['h'], frames={}, why=spectra[-1]['none']))
            continue
        sp = dict(f=f)
        for name, fr in b['frames'].items():
            sp[name] = (dict(none=f"no spectrum: {fr['failed']}", unavailable=[]) if 'failed' in fr else
                        jac.read_spectrum(pts[f], b['h'], fr, *mats[f][name], triple))
        spectra.append(sp)
        row = dict(f=f, h=b['h'], w_one_step=b['w'], check=b['check'], frames={})
        for name in b['frames']:
            s = frame_summary(b, sp, name)
            fr = dict(w=b['frames'][name]['w'], resolved=s['resolved'], why=s['why'], U=s.get('U'), split=s.get('split'),
                      detected=s.get('detected'))
            if 'six' in sp[name]:
                fr.update(halves(sp[name]['six'], pt.sv['b'], pt.sv['centre']))
            row['frames'][FRAMES[name]] = fr
            log(f"h0/{f}, {FRAMES[name]}: " + (f"resolved, U {s['U']:.3e}" if s['resolved'] else f"not resolved: {s['why']}")
                + (f"; ranges {fr['right_range_bg']:.3e} and {fr['left_range_bg']:.3e} b_g, largest |Im| {fr['im_bg']:.3e} b_g, "
                   f"centre {fr['centre']!r}" if 'six' in fr and fr['right_range_bg'] is not None and fr['left_range_bg'] is not None else ''))
        summary['steps'].append(row)
    hashes['spectra.json'] = jac.write_json(os.path.join(outdir, 'spectra.json'), spectra)
    hashes['summary.json'] = jac.write_json(os.path.join(outdir, 'summary.json'), summary)
    return summary, hashes, spectra


# ---- the development check at N = 16 --------------------------------------------------------------------------------
def same(a, b):
    """Bit for bit, through JSON's floats."""
    return json.dumps(jac.jsonable(a), sort_keys=True) == json.dumps(jac.jsonable(b), sort_keys=True)


def dev(log):
    ok = True
    sv16 = jac.stored_values()
    mine = stored_triple(16)
    eq = {k: mine[k] == sv16[k] for k in mine}
    log(f"stored triple at N = 16, this file's against jacobian.stored_values: {eq}")
    ok &= all(eq.values())
    sv32 = stored_values_n(32)
    log(f"stored at N = 32: h0 {sv32['h0']!r}, C-bar {sv32['cbar']!r}, rotation {sv32['w820']!r}, centre {sv32['centre']!r}, "
        f"pnorm {sv32['pnorm']!r}, b_g {sv32['b']!r}, im820 {sv32['im820']!r}")
    t0 = time.time()
    pt, fail = jac.member_point(sv16)
    assert fail is None, fail
    log(f"jacobian.member_point at N = 16 ({time.time() - t0:.1f} s): V0 {pt.rec['r']['V0'].shape[1]}, P rank {pt.Q.shape[1]}")
    out = tempfile.mkdtemp(prefix='c3-jacobian-dev-')
    summ, hashes, spectra = compute(pt, out, log, jac.tier1_triple(), [(1, sv16['w820']), (8, sv16['w820'])])
    with open(os.path.join(HERE, 'sources', 'n16_jacobian_spectra.json'), encoding='utf-8') as f:
        ref = {x['f']: x for x in json.load(f)}
    mine_sp = {x['f']: x for x in json.loads(json.dumps(jac.jsonable(spectra)))}
    for f, frames in ((1, ('read', 'continuum', 'm820')), (8, ('read', 'continuum'))):
        for name in frames:
            r = same(mine_sp[f][name], ref[f][name])
            log(f"h0/{f}, {name}: the whole spectrum record against the N = 16 run's: {'the same' if r else 'DIFFERS'}")
            ok &= r
    ok &= 'm820' in mine_sp[8] and 'm820' not in ref[8]
    log(f"h0/8 has the measured frame here ({'m820' in mine_sp[8]}) and not in the N = 16 run ({'m820' in ref[8]}), "
        f"at {sv16['w820']!r} in this check")
    log(f"outputs in {out}: {hashes}")
    return ok


def main(argv):
    run, devmode = '--run' in argv, '--dev' in argv
    if run == devmode or not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        print(__doc__.split('Usage:')[1])
        print('refused: give exactly one of --run DIR and --dev, under python3 -I -B')
        return 2
    now = time.gmtime()
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', now)
    me = sha(os.path.abspath(__file__))
    console = None
    n = 16 if '--n16' in argv else 32
    if run and n == 32 and not frozen_in_log(me):
        print(f"refused: this file's SHA-256, {me}, is not in LOG.md as frozen")
        return 2
    if run:
        d = argv[argv.index('--run') + 1]
        outdir = os.path.join(d, 'jacobian')
        os.makedirs(outdir, exist_ok=False)
        console = open(os.path.join(outdir, 'run.out'), 'x', encoding='utf-8')

    def log(msg):
        print(msg, flush=True)
        if console is not None:
            console.write(msg + '\n')
            console.flush()
    pv = provenance()
    log(f"Paper 3 C3 Jacobian, start {stamp}, {'run' if run else 'dev'}{', REHEARSAL at N = 16' if run and n == 16 else ''}; "
        f"c3_jacobian.py {me}; "
        f"design {sha(os.path.join(HERE, 'DESIGN_c3_v3.md'))}; jacobian.py {pv['files']['jacobian.py']['sha256']}")
    log(f"MIT checkout {pv['head']} (pin {pv['pinned']}), clean {pv['clean']}, at pins {pv['at_pins']}, blobs {pv['blobs']}, "
        f"numpy {pv['numpy']}")
    assert pv['ok'], 'the checkout is not the pinned, clean code'
    if not run:
        ok = dev(log)
        log(f"dev: {'ALL PASS' if ok else 'FAILED'}")
        return 0 if ok else 1
    # the measured rotation at h0/8: the forward read's there, held to the SHA-256 its job logged
    held = held_outputs(d)
    path = os.path.join(d, 'set_fwd_8.json')
    if held.get('set_fwd_8.json') != sha(path):
        log('refused: set_fwd_8.json is not held to its logged SHA-256')
        return 2
    with open(path, encoding='utf-8') as f:
        s8 = json.load(f)
    rot8 = [float(x) for x in s8['rotation']] if s8.get('rotation') else None
    if rot8 is None:
        log('the forward set at h0/8 measured no rotation, so the measured frame at h0/8 is not made')
    sv = stored_values_n(n)
    log(f"stored: h0 {sv['h0']!r}, C-bar {sv['cbar']!r}, gamma {sv['gamma']!r}, pnorm {sv['pnorm']!r}, b_g {sv['b']!r}, "
        f"the record's rotation at h0 {sv['w820']!r}, this read's at h0/8 {rot8}")
    t0 = time.time()
    pt, fail = member_point_n(sv, n)
    if fail is not None:
        log(f"step 1 failed: {fail['field']}: {fail['why']}; nothing else runs")
        jac.write_json(os.path.join(outdir, 'summary.json'), dict(step1=fail))
        console.close()
        return 1
    log(f"step 1 held ({time.time() - t0:.1f} s): lam {pt.lam!r}, the partner group at {pt.step1['partner_distance']:.2e}, "
        f"V0 {pt.step1['V0']}")
    log(f'P: rank {pt.Q.shape[1]} of {pt.n}, singular values {pt.qgap[0]:.3e} and {pt.qgap[1]:.3e} across the cut')
    steps = [(1, sv['w820']), (8, None if rot8 is None else sum(rot8) / len(rot8))]
    summ, hashes, _ = compute(pt, outdir, log, jac.tier1_triple(), steps)
    for k, v in hashes.items():
        log(f'sha256 {v} jacobian/{k}')
    log(f"end {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    console.close()
    print(f"run.out {sha(os.path.join(outdir, 'run.out'))}")
    return 0


def frozen_in_log(me):
    with open(os.path.join(HERE, 'LOG.md'), encoding='utf-8') as f:
        return any(me in line and 'FROZEN' in line for line in f)


def held_outputs(d):
    """Every output a job logged, 'sha256 <hash> <name>', from the jobs' logs in d."""
    out = {}
    for name in os.listdir(d):
        if name.startswith('job_') and name.endswith('.out'):
            with open(os.path.join(d, name), encoding='utf-8') as f:
                for line in f:
                    m = re.match(r'sha256 ([0-9a-f]{64}) (\S+)$', line.strip())
                    if m:
                        out[m.group(2)] = m.group(1)
    return out


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
