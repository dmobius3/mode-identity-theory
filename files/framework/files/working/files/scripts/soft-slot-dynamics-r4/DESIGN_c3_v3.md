# R4's stop at C3, read at the member: the ladder and the backward read

**Status (2026-12-14):** design v3, final, after the reviews of v1 and v2 (`ADJUDICATION_c3_v1.md`, `ADJUDICATION_c3_v2.md`). Nothing has run. This is MIT's own work for Paper 3: it reads C3 at `ε = 2`, `N = 32` with M8.20.1's own code, scores nothing, and files nothing on OpenWave. M8.20.1's verdict is untouched.

**Purpose.** The synthetic test of 2026-12-14 ended as registered: H is not supported, and "the next step is a read of C3 itself at `ε = 2`, `N = 32`, with a ladder and a backward read, on MIT's side" (`DESIGN_v4.md` § 3; `RESULT.md`). The method note's § 5.1 leaves R4's cause OPEN: "Whether the spread belongs to the shorter window, the step or the dynamics is OPEN: the point has no ladder, so the record holds no finer step there." This read gives the point a ladder and a backward read, and fixes in advance what each outcome is read as.

**What reading the point costs.** M8.20.1's page records the development rule: "no other point read in that development is registered afterwards". After this read, C3 at `ε = 2`, `N = 32` could not be registered again. The page also records that "as the arm's last qualification `R4` is not offered to it again", so no registration of the arm waits on it.

## 1. What the records show

**At `N = 32`, the record.** The read at `h₀` along the record's three directions, from `fits_1.json`, by the half measure of `DESIGN_v4.md` § 3 (the range of a half's real parts, in `b_g` = 1.9876 × 10⁻⁵):

| Fit | Forward-growing half | Forward-decaying half | Ratio |
|---|---|---|---|
| All observations | 9.0 × 10⁻⁵ `b_g` | 0.664 `b_g` | 7,396 |
| First nine tenths | 1.6 × 10⁻⁴ `b_g` | 1.468 `b_g` | 9,304 |

The point has no ladder, no backward read and no reversed-order fit. The read took 88 minutes, from 14:19:35Z to 15:47:42Z on 2026-12-12.

**At `N = 16`, the member read at every halving.** M8.20.1's diagnostic reads of 2026-12-07 read C3 at `ε = 2`, `N = 16` at `h₀` and every halving to `h₀/32`, in three variants: A, M8.20's saved directions at `δ`; B, the same directions at `δ/2`; C, fresh directions at `δ`. From their fits to `h₀/8` (DERIVED):
- **The spread is on the forward-decaying half at `h₀`.** In the six fits it is 60 to 744 times the forward-growing half's.
- **Both halves fall with the step.** The forward-decaying half's range fell 29 to 66 times from `h₀` to `h₀/8` in the six fits. A fall as `h²` gives 64 over three halvings; one as `h`, 8. The single halvings ranged 2.2 to 6.8.
- **Halving `δ` left it unchanged.** A and B differ by `δ` alone, and at `h₀` their forward-decaying ranges agree within 0.02 per cent in both fits. The pairs' half-difference cancels every even order in `δ`, so the data's nonlinear remainder falls fourfold when `δ` halves. Under the same scaling of the fitted range, which the data's symmetry does not by itself establish, the remainder's contribution at `N = 16` is about 0.02 per cent of the spread.

**At `N = 16`, the step's map.** M8.20.1's Jacobian of 2026-12-06 linearized the splitting's one step at the start of the runs, at `h₀` and every halving to `h₀/32`, in three frames: turning at the rotation of that one step, at the continuum's, and at `h₀` at the rotation M8.20's read measured, the diagnostic reads' own. In every frame and at every step, the triple's halves spread at most 5.5 × 10⁻⁷ `b_g`, and its six eigenvalues lie that close to the real axis (DERIVED, from its `spectra.json`). Its triple's centre, the mean of the six `|Re|`, moves with the frame's rotation, by 0.25 to 0.36 per unit of rotation at `h₀`. At `h₀` it is 0.01787 at the one step's rotation, 0.01916 at the continuum's and 0.01923 at the reads', against the reads' 0.01924 in each variant: in the reads' own frame the two differ by 0.06 per cent. At `h₀/8` it is 0.01917 at the one step's rotation and 0.01919 at the continuum's, against the reads' 0.01919 (DERIVED).

So at `N = 16` the step's one-step map at the start holds the triple tight in both halves, in every frame, while the reads' fit at `h₀` spreads its decaying half by 0.25 to 0.61 `b_g`, and that spread falls with the step. The spread is absent from the one-step spectrum at the start and present in the trajectory fit (DERIVED). Where along the trajectory or in the fit it enters, these records do not say. `N = 32` has no such record.

**The synthetic test.** On Tier 1's systems at C3's groups at `N = 32`, a linearization moving in time spread both halves at the chain's sizes. The forward-decaying half was at most 180 times the forward-growing half, against the record's 7,396 and 9,304 (`RESULT.md`). What spreads `R4`'s decaying half leaves its growing half within 2 × 10⁻⁴ `b_g`.

## 2. What the read asks

1. **The step.** At `N = 32`, does the forward-decaying half's spread fall with the step, as at `N = 16`? If it does, `R4`'s stop is step-sensitive. If it does not, it persists at the ladder's finest step.
2. **The half.** Read backward in time, which half carries the spread? If the forward-growing half does, the spread follows whichever modes decay in the data. If the forward-decaying half still does, it stays with that half.
3. **The fit's direction.** Fitted last observation to first, which half carries it? This takes no new run.

## 3. What runs

**The point.** Step 1 as the read runs it, `member.member_state` at C3, `ε = 2`, `N = 32`: C3 continued from M8.16.1's seed through its frozen points and held to the stored record within `HOLD_REL`, 10⁻¹⁰. Control 1 at the point is checked first, as `driver.read_state` checks it.

**The read's fixed parameters,** from the record's `fixed.json`: the three directions, `δ = 10⁻⁵` (`member.DELTA`), and `h₀` = 0.025123. `h₀` is recomputed by `member.step5` from the starts and held to the record's value. The window is 6,256 steps of `h₀`, the stored duration 157.151 rounded up to a whole step, observed every `h₀`: 6,257 observations.

**The forward ladder.** At `h₀/f`, `f` = 1, 2, 4 and 8, for `6,256 f` steps, observed every `f` steps:
- the runs: `member.pair_runs`, the `±δ` pairs from the continuum's standing wave under the splitting, with the FFT cubic, guarded at C-bar as `member.step5` gives it with `h₀`;
- the frame: `member.to_frame` at the observation step `h₀`;
- the fits: `readcore.Fit` on all the observations, and the floor's refit on the first `max(3, ⌊0.9 n⌋)` of the `n`, as `readcore.floor` cuts them. Each fit's admission (`readcore.admit`) against the read's targets is recorded beside it. Unlike `member.read`, a failed admission stops nothing: every fit is made and read.

At `f = 1` this is the record's read.

**The backward ladder.** The same starts, the splitting at `−h₀/f`, for the same steps:
- the observations fall at `t = 0, −h₀, −2h₀, …`;
- `member.to_frame` is given that step, `−h₀`, so that it measures the carrier's rotation and demodulates at it as the forward read does;
- the fit is at `h₀` on the observations in the order taken, so its exponents carry the opposite sign convention to the forward read's: a forward-decaying mode is fitted right of the imaginary axis;
- the refit is on the first nine tenths, those nearest `t = 0`, as the floor cuts.

DERIVED from `timearm.strang` (lines 50 to 74): the splitting at `−h` is the inverse of the splitting at `h` in exact arithmetic.
- Its rotation is three shears with coefficients `a = tan(φ/2)/w` and `b = −w sin φ`, `φ = wh/2`, and both are odd in `h`.
- The sequence is palindromic, so negating `a` and `b` inverts it.
- The kick `v − h F(c)` is inverted by `−h`.

So the backward read reads the same stepped member, its orbit continued to negative time under the map inverted. The inverse of a fixed linear map has every eigenvalue inverted; the exponents fitted to the backward trajectories need not be the forward's with their signs changed exactly.

The backward ladder's steps below `h₀` enter no reading. They are reported, beside the forward ladder's.

In floating point, M8.20's control 4 ran the splitting forward and back within 6 × 10⁻¹⁵ against a line of 10⁻¹⁰.

**The reversed-order fit.** Each forward set's projected observations, fitted last to first at `h₀`: all of them, and for the refit the first nine tenths in time, reversed. No new run. Each mode's fraction is taken by `readcore.Fit`'s share (lines 35 to 41) on the reversed data's last observation, the window's start in time, in place of its first, so that the gate judges the same state's share as the forward fit does; the admission recorded beside the fit uses the same fraction. Taken on the first, it would judge the window's end. In the synthetic run the forward-decaying modes' fractions were 0.080 to 1.8 forward and 0.0010 to 0.022 in reverse order; the record's smallest, 0.0187 and 0.0096, would fall below the gate's 10⁻³ (INFERRED).

**Per fit.** As `DESIGN_v4.md` § 3 sets them:
- the slow eigenvalues passing the radius and mode-fraction gates (`readcore.Fit.admitted`), whatever the admission against the targets then finds, split at the imaginary axis and named by the forward dynamics;
- per half: the range of the real parts, their mean `|Re|`, the largest `|Im|` and each mode's fraction;
- per fit: the mirror (`readcore.measures`), the rank and the admission under the read's rules.

That makes 8 trajectory sets and 12 reads, each with two fits.

**The controls, before anything is read:**
- **R0, the record reproduced.** At `h₀` forward, each fit's six slow eigenvalues are matched one to one with the record's by complex distance, and each pair must lie within 10⁻² `b_g`. Both fits must also hold the record's pattern: the forward-decaying half spread against the forward-growing half, 100 times. The ranks, the largest difference over the matched spectrum, and whether the spectrum is the record's bit for bit are reported. A wrong state, step or frame moves the centre far more: at `N = 16` the frame's rotation alone moved it 68 `b_g`. If R0 fails, nothing else is read, and the difference is the finding.
- **R1, reversibility at the point.** The first direction's `+δ` run goes forward over the window at `h₀` and back. It must return within control 4's line, 10⁻¹⁰ of `|(q, p)|`. If it does not, the backward reads are not judged: no reading counts their halves as a swap or as no swap.
- **Controls 1 and 7, and the guard,** as the read judges them: control 1, the FFT cubic against the instrument's, within 10⁻¹¹ (`cubic_tol`); control 7, the charges' drift, within `R4`'s ceiling at `N = 32`, 10⁻¹⁰ (`FROZEN.json`). The record's read gave 1.0 × 10⁻¹⁵ and 1.1 × 10⁻¹⁴. A set with either control failed or not a finite number, a run stopped past C-bar, or a run that did not finish enters no comparison, and is reported.

**The code.** M8.20.1's `member.py`, `readcore.py` and `loader.py`, with the time arm and the FFT cubic they import, read-only from MIT at `7a1ef221`. The checkout is checked clean there and every file against its pin. M8.20.1's registered run read the record at `dfca3565`, and its code is the same at both: the time arm's folder is the same tree, and no file of the run's code differs (`tools/code_unchanged.out`). The record does not log numpy's version; this read logs it. Two new bench scripts: `c3_read.py` adds the backward and reversed-order reads and the per-half measures, and `c3_jacobian.py` the one-step Jacobian. Every output is written once, with its SHA-256 logged.

**The one-step Jacobian, reported only.** The splitting's one step linearized at the start of the runs, `(c₀, iωc₀)`, at `h₀` and `h₀/8`, by M8.20.1's `jacobian.py` with its functions unchanged: the base step under the guard, the cubic's derivative at `σ` and `σ/2`, the tangent map on the `4m` = 1,264 real coordinates, its check against central differences within 10⁻⁶ of its largest entry (`CHECK_REL`), the compression by the read's projection, the triple's identification (six inside the slow circle, three on each side), and the rounding estimate `U`, an imaginary-axis departure counted only at 10 `U` or more. A step is resolved, as `jacobian.py` resolves it, only where the check passes, the triple is identified and the estimate is usable; otherwise it is reported unresolved, with why. Its point is step 1 at `N = 32`, as the read's, and its stored values are M8.20.1's record's (`fixed.json`'s `h₀` and C-bar, `reports.json`'s rotation), with the stored triple's centre, projector norm, `γ` and `b_g` from M8.16.1's record at `N = 32`, as `stored_values` takes them at `N = 16`. They replace `jacobian.py`'s `member_point` and `stored_values`, which are fixed at `N = 16` and read M8.20's record. Three fixtures change with them: the steps are `h₀` and `h₀/8`, not `LADDER`'s six; at `h₀/8`, `before_step` is called as at `f = 1`, with `h₀/8` and this read's rotation stored in place of `h₀` and the record's, since it adds the measured rotation's frame at `f = 1` alone; and `im820`, the `|Im|` M8.20's admission refused at `N = 16`, has no counterpart at `N = 32` and is stored as not a number. Its frames turn at the rotation the read measures at that step (at `h₀` the record's, 7.071116; at `h₀/8` this read's own), at the continuum's, and at the one step's, which `jacobian.py` names `read` and this read reports as the one step's. Per step and frame it reports the six, each half's range, the largest `|Im|` and the centre, in `b_g`. It decides no reading. It runs in the forward job at `h₀/8`, after that read.

**The cost.** One step of the splitting at C3's slot at `N = 32` (`m` = 316) took 72.0 ms, on a random state with no point read (`tools/time_step.out`). At `N = 16` the same timing gives 6.47 ms, and the diagnostic reads ran at 7.6 to 8.3 ms a step. Scaled the same way, the 1.13 × 10⁶ steps here take 26 to 29 hours of one core. The two sets at `h₀/8` take 7 to 8 hours each and set the length. Each job runs step 1 first, and the record's read at `h₀` took 88 minutes, 30 to 35 more than its runs by this estimate, for step 1, the controls and the fits. The Jacobian adds about 15 minutes, 12,640 evaluations of the cubic. So the read takes about 8 to 9 hours on the four cores (INFERRED). Each set holds its observations, about 0.4 GB.

## 4. What decides, fixed before anything runs

**What counts.** A fit counts when six of its slow eigenvalues pass the radius and mode-fraction gates, three on each side of the imaginary axis, whatever the admission against the targets then finds: the record's failing refit counts. A test that needs a fit that does not count, or a set that § 3's controls exclude, is not judged.

**The terms:**
- **Spread against,** as `DESIGN_v4.md` § 3: one half's range at least 100 times the other's, and not zero. The record's ratios, 7,396 and 9,304, clear it.
- **Falls with the step:** the forward-decaying half's range in the forward read at `h₀/8` is at most an eighth of its range at `h₀`, in both fits. An eighth is the fall of a first-order error over three halvings.
- **Does not fall:** at `h₀/8` it is at least half its range at `h₀`, in both fits.
- **Swap,** in the backward read or the reversed-order fit at `h₀`: the forward-growing half spread against the forward-decaying half, in both fits.
- **No swap:** the forward-decaying half spread against the forward-growing half, in both fits.

**The readings:**

| Forward ladder | Backward read at `h₀` | Reversed-order fit at `h₀` | Reading |
|---|---|---|---|
| falls | swap | no swap | **Step-sensitive, on the data's weak half** |
| falls | no swap | no swap | **Step-sensitive, on the forward-decaying half** |
| does not fall | swap | no swap | **Step-persistent, on the data's weak half** |
| does not fall | no swap | no swap | **Step-persistent, on the forward-decaying half** |
| any | swap | swap | **Sensitive to fitting order** |
| anything else | | | reported as it falls |

What each means:
- **Step-sensitive, on the data's weak half.** `R4`'s spread falls with the step, as at `N = 16`, and lands on whichever half decays in the data. Paper 3 can then report `R4`'s stop as step-sensitive at `h₀`, with the triple's halves at `h₀/8` as this read gives them.
- **Step-sensitive, on the forward-decaying half.** The same, except that the spread stays on the forward-decaying half when the data run backward.
- **Step-persistent, on the data's weak half.** The spread does not fall by the ladder's finest step, and it follows the half that decays in the data. Paper 3 then needs a read that takes each half from where it grows: forward for the growing half, backward for the decaying half. That read's own test is the next design.
- **Step-persistent, on the forward-decaying half.** The spread persists at the ladder's finest step and stays on the forward-decaying half in the two directional contrasts at `h₀`. What makes it is OPEN: the fit, the projection, a dependence on the step the ladder does not resolve, or the member's motion; the `±δ` remainder is tested at `N = 16` only. The Jacobian reports whether the step's map at the start holds the triple mirrored at `N = 32`.
- **Sensitive to fitting order.** Reversing the fitting order alone changes which half carries the spread. The next design follows from it.

**What is reported in every case:**
- every fit's halves, mirror, rank and admission, at every step and in every direction;
- each halving's fall in both halves;
- the growing half's range on the ladder;
- R0's and R1's values;
- controls 1 and 7 as the read reports them;
- the Jacobian's six in each frame at `h₀` and `h₀/8`, its check and `U`.

Nothing is scored, and no line here is M8.20.1's admission.

## 5. Limits

- **One set of directions, the record's.** At `N = 16` the spread's size at `h₀` depended on the directions: 0.32 `b_g` along A's on all the observations, 0.38 along C's, and 1.10 along M8.20.1's registered read's. This reads the pattern along the record's directions only.
- **The ladder stops at `h₀/8`, for cost.** `N = 16`'s went to `h₀/32`, and its first halvings were uneven, 2.2 to 6.8. So the fall is judged over all three halvings, with a line at first order's.
- **The Jacobian is local.** It linearizes the one step at the start of the runs, not the step along them.
- **A reading names a pattern, not its cause.** Under the step-sensitive readings, which term of the step's error moves the read stays OPEN.
