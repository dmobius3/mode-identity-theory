#!/usr/bin/env python3
"""The tests of jacobian.py, on synthetic stand-ins only: constructed matrices, constructed records and the toy point
(jacobian.toy_point). Nothing here continues a member or steps anything at C3: member.member_state is replaced by a
refusal before any test runs, and the test that reaches main's run path replaces member_point by a tripwire and the
DEVLOG by a temporary file. The stored values are read, as the script reads them. Where a test plants a failure, it
replaces one routine (numpy's, the instrument's or the script's own) for that test alone and restores it.

Usage: python3 -I -B test_jacobian.py [the jacobian.py under test]. The default is the file beside this one; a mutated
copy beside it may be given instead, to see that the tests catch the mutation. Exit 0 when every test passes."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'
import contextlib  # noqa: E402
import importlib.util  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import traceback  # noqa: E402
from types import SimpleNamespace  # noqa: E402

import numpy as np  # noqa: E402
from scipy.linalg import block_diag, expm  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, 'jacobian.py')
_spec = importlib.util.spec_from_file_location('jacobian_under_test', TARGET)
j = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(j)


class Continued(Exception):
    """A member was about to be continued: no test may reach member.member_state."""


def _refuse(*args, **kwargs):
    raise Continued('member.member_state reached in a test')


j.mb.member_state = _refuse
SEED = 7305121                 # a development seed, used by no other run or test
SV = j.stored_values()
PT = j.toy_point(SV)
TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


def close(a, b, tol):
    return float(np.max(np.abs(np.asarray(a) - np.asarray(b)))) <= tol


def same_spectrum(a, b, tol):
    a, b = np.asarray(a, complex), np.asarray(b, complex)
    return len(a) == len(b) and all(np.abs(b - z).min() <= tol for z in a) and all(np.abs(a - z).min() <= tol for z in b)


def rotation_matrix(e, t):
    """The exact linear flow of c'' = -e c over t on (Re c, Im c, Re v, Im v)."""
    w = np.sqrt(np.concatenate([e, e]))
    C, S = np.diag(np.cos(w * t)), np.diag(np.sin(w * t))
    return np.block([[C, S / w], [-S * w, C]])


def toy_generator():
    """The toy's A and W, as toy_point builds its record."""
    L = np.diag(np.concatenate([PT.e - PT.lam] * 2)) + j.dcubic(PT.F, PT.c0, float(np.linalg.norm(PT.c0)))
    A, _, W = j.ln.first_order(L, PT.w0)
    return A, W


# ---- the records -----------------------------------------------------------------------------------------------------
@test
def stored_values_as_entry_17_states_them():
    assert SV['h0'] == 0.05814318277992533 and SV['cbar'] == 9.385107416749738
    assert SV['gamma'] == 0.019186720402220442 and SV['pnorm'] == 1.0301257633919858
    assert SV['b'] == 1.987615979995781e-05 and SV['index'] == 24 and (SV['cls'], SV['size']) == ('real', 3)
    assert len(SV['rot820']) == 3 and abs(SV['w820'] - 7.0713209544) < 5e-11
    assert abs(SV['w820'] - math.sqrt(SV['lam_stored']) - 2.531e-4) < 5e-8
    assert abs(SV['im820'] / SV['b'] - 0.133) < 5e-4


@test
def the_partner_and_the_reads_targets():
    groups = [dict(idx=[0, 1, 2], centre=0.02 + 0j, cls='real'), dict(idx=[3, 4, 5], centre=-0.0200001 + 0j, cls='real'),
              dict(idx=[6], centre=-0.02 + 0j, cls='real'), dict(idx=[7, 8, 9], centre=-0.05 + 0j, cls='real'),
              dict(idx=[10, 11, 12], centre=-0.02 + 1e-9j, cls='complex')]
    idx, d = j.partner(dict(groups=groups), [2, 0, 1])
    assert idx == [3, 4, 5] and abs(d - 1e-7) < 1e-12, (idx, d)
    import driver as dv
    ref = dict(groups=[dict(stored=[PT.sv['centre'].real, 0.0], cls='real', size=3, lead=[0.0198, 0.0])])
    tg = dv.targets_of(ref, PT.rec['r'])
    assert len(tg) == 1 and sorted(tg[0]['idx']) == sorted(PT.plus) and tg[0]['b'] == j.rc.tolerance(0.0198 + 0j)
    assert sorted(j.partner(PT.rec['r'], PT.plus)[0]) == sorted(PT.minus)
    assert PT.toy['kernel'] == 2 and PT.Q.shape == (PT.n, PT.n - 2)


@test
def tier1s_triple_as_its_file_has_it():
    t = j.tier1_triple()
    out = t(np.array([0.02 + 1e-6j, 0.02 - 1e-6j, 0.0201, -0.02, -0.02, -0.0199]), dict(b=2e-5, c=0.02 + 0j))
    assert out['count'] == 6 and abs(out['im_max_bg'] - 0.05) < 1e-12 and out['pairs'] == 1
    assert abs(out['dev_bg'] - 5.0) < 1e-9 and abs(out['spread_bg'] - 5.0) < 1e-9
    assert t.__code__.co_filename == j.TIER1


# ---- the map and its derivative ----------------------------------------------------------------------------------------
@test
def dcubic_exact_for_a_homogeneous_cubic():
    rng = np.random.default_rng(SEED)
    m = 4
    K = rng.normal(size=(m, m))
    K = K + K.T
    c = rng.normal(size=m) + 1j * rng.normal(size=m)

    def F(z):
        return (K @ np.abs(z) ** 2) * z

    def dF(z, d):
        return (K @ (2 * (np.conj(z) * d).real)) * z + (K @ np.abs(z) ** 2) * d
    exact = np.empty((2 * m, 2 * m))
    for k in range(2 * m):
        d = np.zeros(m, complex)
        d[k % m] = 1 if k < m else 1j
        exact[:, k] = j.fn.to_real(dF(c, d))
    tol = 1e-13 * np.abs(exact).max()
    for sigma in (np.linalg.norm(c), np.linalg.norm(c) / 2, 3.7):
        assert close(j.dcubic(F, c, sigma), exact, tol), sigma
    # the formula assumes homogeneity: the derivative of a linear term is lost
    assert close(j.dcubic(lambda z: F(z) + 0.3 * z, c, np.linalg.norm(c)), exact, tol)


@test
def tangent_map_is_the_splitting_linearized():
    e, h = PT.e, SV['h0']
    n2 = 2 * len(e)
    assert close(j.tangent_map(e, np.zeros((n2, n2)), h), rotation_matrix(e, h), 1e-13)
    rng = np.random.default_rng(SEED + 1)
    D = rng.normal(size=(n2, n2))
    D = D + D.T
    R = rotation_matrix(e, h / 2)
    K = np.block([[np.eye(n2), np.zeros((n2, n2))], [-h * D, np.eye(n2)]])
    assert close(j.tangent_map(e, D, h), R @ K @ R, 1e-12)


@test
def the_check_passes_the_cubic_and_fails_a_lost_derivative():
    b, _, _ = j.before_step(PT, 1)
    assert b['check']['passed'] and b['check']['rel'] < 1e-9, b['check']
    bad = SimpleNamespace(**vars(PT))
    F0 = PT.F
    bad.F = lambda c: F0(c) + 0.3 * c
    b2, _, mats = j.before_step(bad, 1)
    assert not b2['check']['passed'] and b2['check']['rel'] > 1e-4, b2['check']


@test
def the_guard_holds_on_the_base_step_and_the_check_and_not_on_the_tangent_map():
    calls, sigmas = [], []
    strang, dcubic = j.ta.strang, j.dcubic

    def rec_strang(c, v, h, nsteps, e, cubic, cbar=None, **kw):
        calls.append(cbar)
        return strang(c, v, h, nsteps, e, cubic, cbar=cbar, **kw)

    def rec_dcubic(F, c, sigma):
        sigmas.append(sigma)
        return dcubic(F, c, sigma)
    j.ta.strang, j.dcubic = rec_strang, rec_dcubic
    try:
        b, _, _ = j.before_step(PT, 2)
    finally:
        j.ta.strang, j.dcubic = strang, dcubic
    n = PT.n
    assert calls[0] == SV['cbar']                          # the base step
    assert calls[1:1 + 2 * n] == [None] * (2 * n)          # the two tangent maps
    assert calls[1 + 2 * n:] == [SV['cbar']] * (2 * n)     # the check's steps
    assert sigmas == [b['sigma'], b['sigma'] / 2]
    low = SimpleNamespace(**vars(PT))
    low.sv = dict(PT.sv, cbar=0.5)
    b, arr, mats = j.before_step(low, 1)
    assert b['stopped'].startswith('the base step') and arr == {} and mats == {}


@test
def w_is_measured_once_on_the_base_step():
    b, _, _ = j.before_step(PT, 1)
    c1, _, _ = j.base_step(PT, b['h'])
    assert b['w'] == float(np.angle(np.vdot(PT.c0, c1)) / b['h'])
    assert abs(b['w'] - PT.w0) > 1e-5
    assert b['frames']['read']['w'] == b['w'] and b['frames']['continuum']['w'] == PT.w0
    assert 'm820' not in b['frames']
    at = SimpleNamespace(**vars(PT))
    at.m820 = True
    b1, _, _ = j.before_step(at, 1)
    b2, _, _ = j.before_step(at, 2)
    assert b1['frames']['m820']['w'] == SV['w820'] and 'm820' not in b2['frames']


@test
def the_frame_is_to_frames():
    rng = np.random.default_rng(SEED + 2)
    m, T, lam, dt = 5, 7, 2.3, 0.1
    cp, vp, cm, vm = (rng.normal(size=(m, T)) + 1j * rng.normal(size=(m, T)) for _ in range(4))
    c0 = rng.normal(size=m) + 1j * rng.normal(size=m)
    trajs, rot = j.mb.to_frame([((cp, vp), (cm, vm))], 1.0, c0, lam, dt, np.eye(4 * m), mode='continuum')
    t = dt * np.arange(T)
    assert rot == [math.sqrt(lam)]
    assert close(trajs[0], j.to_x(0.5 * (cp - cm), 0.5 * (vp - vm), math.sqrt(lam), t), 1e-15)
    x = rng.normal(size=(4 * m, 3))
    assert close(j.to_x(*j.from_x(x, 1.7), 1.7, 0.0), x, 1e-14)
    J = rng.normal(size=(4 * m, 4 * m))
    w, h = 1.7, 0.05
    co, si = math.cos(w * h), math.sin(w * h)
    I = np.eye(m)
    Rm = np.kron(np.eye(2), np.block([[co * I, si * I], [-si * I, co * I]]))       # multiplication by e^{-iwh}
    assert same_spectrum(np.linalg.eigvals(j.frame_map(J, w, h)), np.linalg.eigvals(Rm @ J), 1e-10)
    assert close(j.frame_map(np.eye(4 * m), w, 0.0), np.eye(4 * m), 1e-15)


# ---- the kernel's treatment ------------------------------------------------------------------------------------------
@test
def the_kernel_projection_and_the_couplings():
    P, Q, h = PT.P, PT.Q, SV['h0']
    assert close(P @ P, P, 1e-12) and close(P @ Q, Q, 1e-12) and close(Q.T @ Q, np.eye(Q.shape[1]), 1e-12)
    A, W = toy_generator()
    M = expm(h * A)
    assert close(M.T @ W @ M, W, 1e-12)                                # the flow is W-symplectic and keeps V0
    cin, cout = j.couplings(P, M)
    assert cin < 1e-12 and cout < 1e-12, (cin, cout)
    rng = np.random.default_rng(SEED + 3)
    X = rng.normal(size=M.shape)
    In = np.eye(PT.n)
    keeps = M + 1e-3 * (In - P) @ X @ P                               # keeps V0, not P's range
    cin, cout = j.couplings(P, keeps)
    assert cin < 1e-12 and cout > 1e-5, (cin, cout)
    assert close(j.compress(Q, P, keeps), j.compress(Q, P, M), 1e-12)
    leaks = M + 1e-3 * P @ X @ (In - P)                               # keeps P's range, not V0
    cin, cout = j.couplings(P, leaks)
    assert cin > 1e-5 and cout < 1e-12, (cin, cout)
    lamA = np.linalg.eigvals(A)
    outside = lamA[np.abs(lamA) > 1e-3]
    nu = np.log(np.linalg.eigvals(j.compress(Q, P, M)).astype(complex)) / h
    assert len(outside) == PT.n - 2 and same_spectrum(nu, outside, 1e-9)


# ---- the spectra -----------------------------------------------------------------------------------------------------
@test
def identification_by_the_count_and_the_signs():
    sv = dict(cls='real', size=3)
    fast = [3j, -3j, 2 + 1j, 2 - 1j]
    good = np.array([0.02, 0.019 + 1e-6j, 0.019 - 1e-6j, -0.02, -0.021, -0.019] + fast)
    r = j.identify(good, sv)
    assert r['identified'] and sorted(r['plus']) == [0, 1, 2] and sorted(r['minus']) == [3, 4, 5]
    assert not j.identify(good[1:], sv)['identified']                                              # five
    assert not j.identify(np.array([0.02, 0.021, 0.019, 0.018, -0.02, -0.019] + fast), sv)['identified']   # four and two
    assert not j.identify(np.array([0.02, 0.021, 1e-3j, -0.02, -0.021, -0.019] + fast), sv)['identified']  # one on the axis
    assert not j.identify(np.concatenate([good, [0.5 + 0.5j]]), sv)['identified']                  # seven inside
    assert j.identify(np.concatenate([good, [1.5]]), sv)['identified']                              # one outside


@test
def projector_norms_and_tests():
    rng = np.random.default_rng(SEED + 4)
    n = 8
    S = rng.normal(size=(n, n)) + 3 * np.eye(n)
    B = np.zeros((n, n))
    B[0:2, 0:2] = [[0.9, -0.2], [0.2, 0.9]]
    for k, x in enumerate([0.5, 0.6, 0.7, 1.1, 1.2, 1.3], start=2):
        B[k, k] = x
    A = S @ B @ np.linalg.inv(S)
    mu, V = np.linalg.eig(A)
    Vinv, nA = np.linalg.inv(V), np.linalg.norm(A, 2)
    assert np.sum(np.abs(mu.imag) > 0.1) == 2
    for k in range(n):
        p = j.projector(A, nA, mu, V, Vinv, [k])
        assert p['ok'], p
        assert abs(p['pnorm'] - np.linalg.norm(V[:, k]) * np.linalg.norm(Vinv[k])) <= 1e-10 * p['pnorm'], p
        assert p['right'] < 1e-12 and p['left'] < 1e-12 and p['idem'] < 1e-12, p
    pair = [int(k) for k in np.flatnonzero(np.abs(mu.imag) > 0.1)]
    assert j.projector(A, nA, mu, V, Vinv, pair)['ok']
    Vbad = Vinv.copy()
    Vbad[2] += 1e-6 * Vbad[3]                     # Y^H X still the identity; the left vector no longer one
    p = j.projector(A, nA, mu, V, Vbad, [2])
    assert not p['ok'] and 'left vectors' in p['why'] and p['left_rel'] == p['left'] / nA, p
    Qo = np.linalg.qr(rng.normal(size=(n, n)))[0]
    An = Qo @ np.diag(np.arange(1.0, n + 1)) @ Qo.T
    mu, V = np.linalg.eig(An)
    Vinv = np.linalg.inv(V)
    assert all(abs(j.projector(An, np.linalg.norm(An, 2), mu, V, Vinv, [k])['pnorm'] - 1) < 1e-12 for k in range(n))
    Aj = np.diag([1.0, 1.0 + 1e-12, 3, 4, 5, 6, 7, 8])
    Aj[0, 1] = 1.0
    mu, V = np.linalg.eig(Aj)
    Vinv = np.linalg.inv(V)
    grp = [int(k) for k in np.flatnonzero(np.abs(mu - 1) < 1e-6)]
    p = j.projector(Aj, np.linalg.norm(Aj, 2), mu, V, Vinv, grp)
    assert len(grp) == 2 and not p['ok'] and 'defective' in p['why'], p


@test
def the_estimate():
    h, sv = 0.01, dict(pnorm=1.03, gamma=0.02)

    def one(pn, right, left):
        return dict(pnorm=pn, right=right, left=left)
    projs = {'half_plus': one(1.5, 9e-9, 9e-9), 'half_minus': one(1.2, 9e-9, 9e-9)}
    for k in range(6):
        projs[f'one_{k}'] = one(1.7 if k == 5 else 1.1, 1e-15, 4e-14 if k == 3 else 1e-15)
    est = j.estimate(dict(dMP=2e-15, normP=2.0, normM=3.0), projs, np.array([1.0002] * 3 + [0.9, 0.9998, 0.9998]), h, sv)
    assert est['p'] == 1.7 and est['r'] == 4e-14 and abs(est['g'] - 1 / 0.9) < 1e-15, est
    assert abs(est['U'] - 1.7 * 4e-14 * (1 / 0.9) / h) < 1e-12 * est['U'], est
    est = j.estimate(dict(dMP=1e-10, normP=2.0, normM=3.0), projs, np.array([1.0005] * 3 + [1.0001] * 3), h, sv)
    g = math.exp(0.02 * h)
    assert est['g'] == g and abs(est['U'] - 1.7 * 1e-10 * g / h) < 1e-12 * est['U'], est
    est = j.estimate(dict(dMP=0.0, normP=2.0, normM=3e3), projs, np.array([1.0005] * 3 + [1.0001] * 3), h, dict(sv, pnorm=2.5))
    assert est['p'] == 2.5 and abs(est['U'] - 2.5 * j.cv.U * 6e3 * g / h) < 1e-12 * est['U'], est


@test
def detection_at_ten_U():
    assert j.detected(1.0, 10.0) and not j.detected(1.0, 9.99) and not j.detected(1.0, 0.0)


def planted(delta, h, gamma, rng):
    """A real map with the six slow eigenvalues e^{h nu}, nu = gamma +/- i delta and gamma and their mirrors (with
    delta = 0, three distinct real values each side), and fast ones, under a fixed similarity."""
    def pair(a, b):
        return math.exp(h * a) * np.array([[math.cos(h * b), -math.sin(h * b)], [math.sin(h * b), math.cos(h * b)]])

    def side(s):
        two = pair(s * gamma, delta) if delta else np.diag([math.exp(h * s * gamma * 1.01), math.exp(h * s * gamma * 0.99)])
        return [two, np.array([[math.exp(h * s * gamma)]])]
    B = block_diag(*(side(1) + side(-1) + [pair(0.0, 3.0), pair(0.0, 4.5), pair(-0.1, 2.0)]))
    S = rng.normal(size=B.shape) + 3 * np.eye(B.shape[0])
    return S @ B @ np.linalg.inv(S)


@test
def a_planted_split_is_read():
    rng, h, triple = np.random.default_rng(SEED + 5), 0.05, j.tier1_triple()
    for delta in (1e-6, 0.0):
        M = planted(delta, h, SV['gamma'], rng)
        pt = SimpleNamespace(sv=dict(SV), Q=np.eye(M.shape[0]), plus=[], minus=[], Vrec=None)
        fr = dict(dMP=0.0, normP=1.0, normM=float(np.linalg.norm(M, 2)), U_pre=1e-6)
        out = j.read_spectrum(pt, h, fr, M, M, triple)
        assert out['identification']['identified'] and out['usable'], out.get('why')
        assert not out['detected_pre']
        assert abs(out['split'] - delta) < 1e-11, (delta, out['split'])
        assert out['detected'] == (delta > 0) and out['measures']['count'] == 6
        assert abs(out['measures']['im_max_bg'] - delta / SV['b']) < 1e-6
        assert abs(out['class_lines']['tenth'] - delta / (0.1 * SV['b'])) < 1e-6
        assert len(out['nu_M']) == M.shape[0] and len(out['slow_M']) == 6


@test
def an_unusable_projector_leaves_its_step_unresolved():
    rng, h, triple = np.random.default_rng(SEED + 6), 0.05, j.tier1_triple()
    M = planted(1e-6, h, SV['gamma'], rng)
    pt = SimpleNamespace(sv=dict(SV), Q=np.eye(M.shape[0]), plus=[], minus=[], Vrec=None)
    fr = dict(dMP=0.0, normP=1.0, normM=float(np.linalg.norm(M, 2)), U_pre=1e-13)
    good = j.read_spectrum(pt, h, fr, M, M, triple)
    keep, calls = j.projector, []

    def last_fails(*args):
        calls.append(args[-1])
        out = keep(*args)
        return dict(out, ok=False, why='planted') if len(calls) == 8 else out
    j.projector = last_fails
    try:
        bad = j.read_spectrum(pt, h, fr, M, M, triple)
    finally:
        j.projector = keep
    assert good['usable'] and not bad['usable'] and 'planted' in bad['why'], bad['why']
    b = dict(f=1, check=dict(passed=True, rel=0.0), frames=dict(read=dict(U_pre=1e-13)))
    s = j.step_summary(b, dict(read=bad, continuum=good))
    assert not s['resolved'] and 'planted' in s['why'], s
    assert j.step_summary(b, dict(read=good, continuum=bad))['resolved']


@test
def a_value_that_is_not_finite_resolves_nothing():
    rng, h, triple = np.random.default_rng(SEED + 7), 0.05, j.tier1_triple()
    # the projector: residuals that are not finite fail its tests, named
    A = rng.normal(size=(6, 6)) + 3 * np.eye(6)
    mu, V = np.linalg.eig(A)
    Vinv, An = np.linalg.inv(V), A.copy()
    An[0, 1] = np.nan
    p = j.projector(An, np.linalg.norm(A, 2), mu, V, Vinv, [0])
    assert not p['ok'] and p['why'] == 'not finite: right, left, left_rel', p
    # the estimate: a projector norm that is not finite, which Python's max passes over where it is not the first
    # argument, and a U that overflows, each leave the estimate unusable, named, with no detection read
    M = planted(0.0, h, SV['gamma'], rng)
    pt = SimpleNamespace(sv=dict(SV), Q=np.eye(M.shape[0]), plus=[], minus=[], Vrec=None)
    fr = dict(dMP=0.0, normP=1.0, normM=float(np.linalg.norm(M, 2)), U_pre=1e-13)
    good = j.read_spectrum(pt, h, fr, M, M, triple)
    assert good['usable'] and good['detected'] is False, good.get('why')
    keep, calls = j.projector, []

    def fifth_not_finite(*args):
        calls.append(args[-1])
        out = keep(*args)
        return dict(out, pnorm=math.nan) if len(calls) == 5 else out
    j.projector = fifth_not_finite
    try:
        hid = j.read_spectrum(pt, h, fr, M, M, triple)
    finally:
        j.projector = keep
    assert not hid['usable'] and hid['why'] == 'the estimate: not finite: pnorm' and hid['detected'] is None, hid['why']
    huge = j.read_spectrum(pt, h, dict(fr, dMP=1e308), M, M, triple)
    assert not huge['usable'] and huge['estimate']['U'] == math.inf and huge['detected'] is None, huge['why']
    assert huge['why'] == 'the estimate: U = inf, not finite and positive', huge['why']
    # such a step is not resolved, and the ladder cannot read its first row
    b = dict(f=4, check=dict(passed=True, finite=True, rel=0.0), frames=dict(read=dict(U_pre=1e-13)))
    for bad in (hid, huge):
        s = j.step_summary(b, dict(read=bad))
        assert not s['resolved'] and s['why'] == bad['why'], s
    steps = [j.step_summary(dict(b, f=f), dict(read=huge if f == 4 else good)) for f in j.LADDER]
    assert j.reading(steps, 'detected') == dict(row=None, resolved=[1, 2, 8, 16, 32], detected=[], incomplete=[4])
    # the check passes only on finite values
    b1, arr, _ = j.before_step(PT, 1)
    J = arr['J1'].copy()
    J[0, 0] = np.inf
    _, chk = j.check_map(PT, b1['h'], J)
    assert b1['check']['passed'] and b1['check']['finite'] and not chk['passed'] and not chk['finite'], chk
    # the slow circle admits nothing that is not finite, so the six identified are finite
    six, fast, sv = [0.02, 0.019, 0.021, -0.02, -0.021, -0.019], [3j, -3j, 2 + 1j, 2 - 1j], dict(cls='real', size=3)
    nu = np.array(six + fast + [np.nan, complex(np.inf, 0.0), complex(0.0, np.nan)])
    r = j.identify(nu, sv)
    assert r['identified'] and np.all(np.isfinite(nu[r['six']])), r
    assert not j.identify(np.array(six[:5] + [np.nan] + fast), sv)['identified']


@test
def the_reading_of_the_table():
    def st(f, resolved, det=False, pre=False):
        return dict(f=f, resolved=resolved, detected=det, detected_pre=pre)
    lad = list(j.LADDER)
    assert j.reading([st(f, True) for f in lad], 'detected') == dict(row=1, resolved=lad, detected=[])
    some = [st(f, True, det=(f == 8)) for f in lad]
    assert j.reading(some, 'detected') == dict(row=2, resolved=lad, detected=[8])
    assert j.reading(some, 'detected_pre')['row'] == 1
    r = j.reading([st(f, f != 32) for f in lad], 'detected')
    assert r['row'] is None and r['incomplete'] == [32], r
    assert j.reading([st(f, f != 32, det=(f == 32)) for f in lad], 'detected')['row'] is None
    assert j.reading([st(f, f != 32, det=(f == 2)) for f in lad], 'detected') == dict(row=2, resolved=lad[:5], detected=[2])


# ---- the run ---------------------------------------------------------------------------------------------------------
@test
def the_toy_end_to_end_writes_before_any_eigenvalue():
    eig, eigvals = np.linalg.eig, np.linalg.eigvals
    with tempfile.TemporaryDirectory() as out:
        def after_before(f):
            def g(*args, **kwargs):
                files = os.listdir(out)
                assert 'before.json' in files and 'before.npz' in files, files
                return f(*args, **kwargs)
            return g
        np.linalg.eig, np.linalg.eigvals = after_before(eig), after_before(eigvals)
        try:
            res, hashes = j.compute(PT, out, lambda msg: None, j.tier1_triple())
        finally:
            np.linalg.eig, np.linalg.eigvals = eig, eigvals
        assert res['read']['row'] == 1 and res['read']['resolved'] == list(j.LADDER) and not res['both'], res['read']
        assert sorted(hashes) == ['before.json', 'before.npz', 'result.json', 'spectra.json']
        assert all(j.sha_file(os.path.join(out, k)) == v for k, v in hashes.items())
        with np.load(os.path.join(out, 'before.npz')) as z:
            keys = set(z.files)
            assert np.array_equal(z['Vrec_plus'], PT.Vrec[:, PT.plus]) and np.array_equal(z['Vrec_minus'], PT.Vrec[:, PT.minus])
        want = {'c0', 'v0', 'P', 'Q', 'Vrec_plus', 'Vrec_minus'} | {f'f{f}_{k}' for f in j.LADDER
                                                                     for k in ('c1', 'v1', 'cm', 'D1', 'D2', 'J1', 'J2')}
        assert keys == want, keys ^ want
        with open(os.path.join(out, 'spectra.json'), encoding='utf-8') as f:
            sp = json.load(f)
        assert all(len(s['read']['nu_M']) == PT.n and len(s['continuum']['nu_M']) == PT.n for s in sp)
        with open(os.path.join(out, 'before.json'), encoding='utf-8') as f:
            bj = json.load(f)
        assert [b['f'] for b in bj['befores']] == list(j.LADDER)
        with np.load(os.path.join(out, 'before.npz')) as z:
            for b in bj['befores']:
                for name, fr in b['frames'].items():
                    M = j.frame_map(z[f"f{b['f']}_J1"], fr['w'], b['h'])
                    MP = j.compress(z['Q'], z['P'], M)
                    MP2 = j.compress(z['Q'], z['P'], j.frame_map(z[f"f{b['f']}_J2"], fr['w'], b['h']))
                    dMP, nM = float(np.linalg.norm(MP - MP2, 2)), float(np.linalg.norm(M, 2))
                    U_pre = PT.sv['pnorm'] * max(dMP, j.cv.U * fr['normP'] * nM) * math.exp(PT.sv['gamma'] * b['h']) / b['h']
                    assert (fr['dMP'], fr['normM'], fr['U_pre']) == (dMP, nM, U_pre), (b['f'], name)
        assert bj['triple_idx'] == dict(plus=PT.plus, minus=PT.minus), bj['triple_idx']


@test
def a_numerical_failure_keeps_the_ladder():
    rng, h, triple = np.random.default_rng(SEED + 8), 0.05, j.tier1_triple()
    maps = dict(split=planted(1e-6, h, SV['gamma'], rng), none=planted(0.0, h, SV['gamma'], rng))
    maps['nan'] = maps['none'].copy()
    maps['nan'][0, 1] = np.nan                               # its eigensolve raises np.linalg.LinAlgError
    n, normM = maps['none'].shape[0], float(np.linalg.norm(maps['none'], 2))
    pt = SimpleNamespace(sv=dict(SV), Q=np.eye(n), P=np.eye(n), plus=[], minus=[], Vrec=np.eye(n),
                         c0=np.zeros(1, complex), w0=1.0, lam=1.0, qgap=[1.0, 0.0])
    plan = {1: ('split', 'split'), 2: ('nan', 'none'), 4: ('none', 'none'), 8: ('none', 'nan'),
            16: ('failed', 'none'), 32: ('none', 'none')}
    held, seen, eig, eigvals, keep = [], [], np.linalg.eig, np.linalg.eigvals, j.before_step

    def planted_before(continuum8):
        def before(p, f):
            rec = dict(f=f, h=h, w=1.0, w_minus_omega=0.0, sigma=1.0, frames={},
                       check=dict(tau=1e-5, err=0.0, top=1.0, rel=1e-3 if f == 4 else 0.0, finite=True, passed=f != 4))
            mats = {}
            for name, kind in zip(('read', 'continuum'), plan[f]):
                kind = continuum8 if (f, name) == (8, 'continuum') else kind
                if kind == 'failed':
                    rec['frames'][name] = dict(w=1.0, failed='a 2-norm before the spectrum: planted')
                    continue
                M = maps[kind].copy()
                if f == 4:
                    held.append(M)
                rec['frames'][name] = dict(w=1.0, normM=normM, normP=1.0, dMP=0.0, coupling_in=0.0,
                                           coupling_out=0.0, U_pre=1e-13)
                mats[name] = (M, M)
            return rec, {}, mats
        return before

    def traced(f):
        def g(a, *args, **kwargs):
            seen.append(id(a))
            return f(a, *args, **kwargs)
        return g
    runs = []
    for continuum8 in ('nan', 'none'):
        held.clear()
        seen.clear()
        j.before_step, np.linalg.eig, np.linalg.eigvals = planted_before(continuum8), traced(eig), traced(eigvals)
        try:
            with tempfile.TemporaryDirectory() as out:
                res, _ = j.compute(pt, out, lambda msg: None, triple)
                with open(os.path.join(out, 'spectra.json'), encoding='utf-8') as f:
                    sp = {x['f']: x for x in json.load(f)}
        finally:
            j.before_step, np.linalg.eig, np.linalg.eigvals = keep, eig, eigvals
        assert len(held) == 2 and not any(id(M) in seen for M in held), 'a step whose check failed was eigensolved'
        runs.append((res, sp))
    (res, sp), (res2, _) = runs
    # the detection before the failure kept, the failed steps named, row 2
    assert res['read'] == dict(row=2, resolved=[1, 8, 32], detected=[1]), res['read']
    why = {x['f']: x['why'] for x in res['steps']}
    assert why[2].startswith("M_P's eigenvalues: ") and why[4].startswith('the check: ') and why[16].endswith('planted'), why
    assert sp[4]['none'] == 'no spectrum: the check failed' and sp[16]['read']['none'].endswith('planted')
    assert sp[2]['read']['unavailable'][0].startswith("the full M's eigenvalues: ")
    # a failure in another frame changes nothing read
    assert sp[8]['continuum']['identification']['why'].startswith("M_P's eigenvalues: ") and sp[8]['read']['usable']
    assert res2['read'] == res['read'] and res2['steps'] == res['steps'] and res2['read_pre'] == res['read_pre']
    # values reported only: principal angles that fail leave the reading as it was
    b1, _, mats = j.before_step(PT, 1)
    M, MP = mats['read']
    base = j.read_spectrum(PT, b1['h'], b1['frames']['read'], M, MP, triple)
    angle = j.ln.principal_angle

    def fails(*args, **kwargs):
        raise np.linalg.LinAlgError('planted')
    j.ln.principal_angle = fails
    try:
        lost = j.read_spectrum(PT, b1['h'], b1['frames']['read'], M, MP, triple)
    finally:
        j.ln.principal_angle = angle
    assert base['usable'] and set(base['angles']) == {'plus', 'minus'} and base['unavailable'] == [], base['unavailable']
    assert lost['angles'] == dict(plus=None, minus=None) and len(lost['unavailable']) == 2, lost['unavailable']
    assert all(lost[k] == base[k] for k in ('usable', 'estimate', 'split', 'detected', 'detected_pre'))
    # a projector whose routine fails is named with the test it served
    mu, V = np.linalg.eig(maps['none'])
    qr = np.linalg.qr
    np.linalg.qr = fails
    try:
        p = j.projector(maps['none'], normM, mu, V, np.linalg.inv(V), [0])
    finally:
        np.linalg.qr = qr
    assert not p['ok'] and p['why'] == "the projector's norm: a linear-algebra routine failed (planted)", p
    # the 2-norms before the spectrum: with a cubic that is not finite the check fails, and each frame's SVD, named
    bad = SimpleNamespace(**vars(PT))
    bad.F = lambda c: PT.F(c) * np.nan
    b, _, mats = j.before_step(bad, 1)
    assert not b['check']['passed'] and not b['check']['finite'] and mats == {}, b['check']
    assert all(fr['failed'].startswith('a 2-norm before the spectrum: ') for fr in b['frames'].values()), b['frames']


@test
def the_run_is_refused_until_its_sha256_stands_in_the_devlog():
    me = j.sha_file(TARGET)

    class Reached(Exception):
        pass

    def reached(sv):
        raise Reached()
    keep = j.member_point, j.OUT, j.DEVLOG
    with tempfile.TemporaryDirectory() as tmp:
        log, out = os.path.join(tmp, 'DEVLOG.md'), os.path.join(tmp, 'out')
        with open(log, 'x', encoding='utf-8') as f:
            f.write('no hash here\n')
        assert not j.logged(me, log)
        j.member_point, j.OUT, j.DEVLOG = reached, out, log
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                try:
                    code = j.main(['--run'])
                except Reached:
                    raise AssertionError('the run passed the guard with its SHA-256 absent from the DEVLOG')
            assert code == 2 and "refused: this file's SHA-256" in buf.getvalue() and not os.path.exists(out)
            with open(log, 'a', encoding='utf-8') as f:
                f.write(f'the script {me}\n')
            assert j.logged(me, log)
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    j.main(['--run'])
                    raise AssertionError('a logged run did not reach step 1')
                except Reached:
                    pass
                assert j.main(['--run', '--rehearse']) == 2 and j.main([]) == 2
        finally:
            j.member_point, j.OUT, j.DEVLOG = keep
    r = subprocess.run([sys.executable, '-B', TARGET, '--rehearse'], capture_output=True, text=True, timeout=300)
    assert r.returncode == 2 and 'refused' in r.stdout, r.stdout[-300:]


@test
def the_rehearsal_runs_on_the_toy():
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, '-I', '-B', TARGET, '--rehearse'], capture_output=True, text=True, timeout=300,
                           env=dict(os.environ, TMPDIR=tmp))
        assert r.returncode == 0 and 'the read frame: row 1, resolved [1, 2, 4, 8, 16, 32]' in r.stdout, r.stdout[-500:]
        assert 'a rehearsal on the toy point' in r.stdout and 'the run at C3' not in r.stdout
        assert r.stdout.splitlines()[0].endswith(f'; synthetic/tier1.py {j.sha_file(j.TIER1)}'), r.stdout[:300]


@test
def json_for_the_outputs():
    x = dict(a=np.float64(1.5), b=np.complex128(1 + 2j), c=np.array([[1, 2]]), d=math.inf, e=np.bool_(True),
             f=(np.int64(3),), g=1j)
    assert j.jsonable(x) == dict(a=1.5, b=[1.0, 2.0], c=[[1, 2]], d='inf', e=True, f=[3], g=[0.0, 1.0])
    json.dumps(j.jsonable(x), allow_nan=False)


def main():
    failed = []
    for t in TESTS:
        try:
            t()
            print(f'PASS  {t.__name__}', flush=True)
        except Exception:
            failed.append(t.__name__)
            print(f'FAIL  {t.__name__}\n' + traceback.format_exc(limit=4), flush=True)
    print(f'{len(TESTS) - len(failed)} of {len(TESTS)} passed' + (': FAILED ' + ', '.join(failed) if failed else ''))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
