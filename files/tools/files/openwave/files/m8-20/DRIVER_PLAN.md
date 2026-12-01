# M8.20: the driver, the guard, the freeze and the tests before the freeze (plan v16, 2026-12-01: v3 of 2026-11-23 with the reviews of v1 and v2 folded, the terms' amendment of 2026-11-30 and the move of 2026-11-29 carried, the member path built and twice reviewed, the guard and the freeze built and closed, and the driver built, with its plumbing pass and the timing run at four jobs, reviewed three times and closed, and the terms sent for the go copied in)

For review first. This plan turns the terms into code in this folder, where the qualification moved on 2026-11-29 (`DEVLOG.md`, entry 37). The terms are `m8_20_task_details.md` at OpenWave `9265c3f0`, as amended at `21808eb7` on 2026-11-30 and updated by the text sent with the request for the go, SHA-256 `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, which is copied in `terms/` and beside the driver. The sections it covers:
- THE READ;
- THE REFERENCES AND THE TOLERANCE;
- THE CONTROLS;
- THE VERDICT, STOPPING AND OUTCOMES;
- MUTATION ARMS;
- THE TESTS BEFORE THE FREEZE;
- FROZEN VALUES;
- THE FREEZE, THE GUARD AND THE RUN.

**What it builds on.**
- The qualification's `member.py`, `readcore.py` and `loader.py` at MIT `094af7df`.
- The prototype's `timearm.py`, `fftcubic.py`, `controls.py` and `pin.py` at `d14d06be`, imported byte for byte.
- M8.16.1's `instrument/`, `run/seeds.py`, `run/FROZEN.json` and `run/out/`, as their pins cover them.

Where a piece has a counterpart in M8.16.1, the plan follows M8.16.1's `DRIVER_PLAN.md` (v2) and says what changes.

**Built so far (2026-12-01):** items 1 and 2 (`member.py`, `DEVLOG.md` entry 45); items 3 and 5 (`score.py`, entries 15 to 23); item 4 (`qcontrols.py`, entries 25 to 29, with control 9's drift line as amended, entry 42); item 8's durations and ceilings (`loader.py`, `dry.py`); test 1 (entries 31 and 32); test 2 (`test_read.py`, entry 46); test 3 (`test_loader.py`, entry 45); test 4's part without the driver (`test_verdicts.py`, with item 1's cases on stand-ins, entry 45); items 7 to 9 (`guard.py`, `pin_manifest.py`, `write_guard.py` and `freeze_block.py`, entries 54, 56 and 58), with `test_guard.py` and tests 5 and 6 (`test_constants.py` and `test_imports.py`) as far as they go without the driver (entries 54, 56 and 58); and the driver, items 6 and 10 (`driver.py`, entry 60), with its tests (`test_driver.py`), tests 5 and 6 completed, the plumbing pass (entry 60) and the timing run at four jobs (entry 61), and its first two reviews' findings taken (entries 63 and 65), and closed by the third (entry 67).

**What it does not do.** Nothing registered is constructed: no member is continued or evolved, no registered seed is drawn, and no `FROZEN.json` is written. The code is built only after review clears it.

## The tree

- **The folder at MIT `094af7df`,** then `qualification/`: `README.md`, `DEVLOG.md` (entries 1 to 14), `readcore.py`, `loader.py`, `member.py` and `dev/`.
- **New:**
  - `driver.py`, `score.py`, `qcontrols.py` and `dry.py`;
  - `guard.py`, `write_guard.py`, `pin_manifest.py` and `freeze_block.py`;
  - `test_read.py`, `test_loader.py`, `test_verdicts.py`, `test_constants.py`, `test_imports.py` and `test_guard.py`;
  - as built, `test_driver.py`, the driver's tests (entry 60).
- **At the freeze:** the filed terms beside the driver as `m8_20_task_details.md`, byte for byte, then `MANIFEST_PIN`, `FROZEN.json`, `FROZEN_PIN` and the freeze block, each set aside from the manifest (item 9).
- **The run** writes `record/`, once.
- **Changed in place, each change logged:** `member.py` (items 1 and 2), `readcore.py` (a docstring, item 2) and `loader.py` (the durations, item 8).

## What is built

**1. The member's state, THE READ step 1: `member.member_state`** (new).
- **As M8.16.1's `driver.run_case` builds a case:**
  - the basis, the functional, and `R2`'s fibre structure;
  - the seed by `seeds.seed_state`, with M8.16.1's guards, checked by `branches.orbit_checks` as `run_case` checks it;
  - then `branches.continue_to` through the case's points at that cutoff, from M8.16.1's `run/FROZEN.json`, in order, solving but not reading those before the point. Each is accepted before it is carried forward: a point not accepted, there or before it, is a failed admission at its amplitude. M8.16.1's own points up to every read were all accepted.
- **The linear record** at the point comes from `member.linear_record`, which already builds it as `driver.read_point` does.
- **Before any value is compared,** a point outside the terms' reads is refused, and `loader.check` refuses a stored record of another case, amplitude, cutoff or pin. Then the recomputed `λ` and the slow groups' eigenvalues, classes, sizes and Krein counts are held to the stored ones within 10⁻¹⁰ relative.
- **A gap in the terms, and its reading.** Step 1 names no outcome for a mismatch.
  - It is a failed admission of the point, with the field named, and so is a seed that fails `run_case`'s check or a continuation that fails before the point. Test 4 drives each.
  - The common gates are a closed list, so a stop would add to them.
  - A stored record whose pin differs is the loader's refusal, before any value is compared, and not a mismatch.
- **Not exercised on a member before the freeze.** Development never touches a member, so the registered run is the first to run this code on one, and its 10⁻¹⁰ agreement checks it at every point. Its sequencing, the loader's checks and its failures are tested before then with stand-ins (test 4).
- **Not on C1.** M8.16.1 builds C1 directly, `c = √ε v` and `λ = 8 + ε` (`driver.run_c1`), so its `ε` is `‖φ‖²` and its points 0.5, 1 and 2 hold the registered rigid point. C1 also has no continuation, and exercises the hold alone, which entry 5 ran at 0.5 and 2 and the plumbing pass runs again.

**2. The read, THE READ steps 2 to 8:** `member.py` and `readcore.py` as they stand, with these additions.
- **Verlet's cross-check.** `pair_runs` takes the stepper, as `controls.evolve` does. Verlet runs at `h₀` at `N = 16` at every point, demodulated at its own measured rotation, and is reported.
- **The read's hooks:**
  - control 1's comparison of the FFT cubic with the pinned one, at the point and at each run's first, middle and last observations;
  - control 7's charges at every observation, by `timearm.Diagnostics`.
- **The eligibility bound.** Each run records the largest `‖c‖²` over every step. (R1)'s window is then read on `step5`'s formula with that value in place of `C̄`.
- **The Krein form's sign flip,** for the registered arm, behind an argument whose default is off.
- **`readcore.floor`'s docstring** still says "the largest change of a matched centre", while its code returns each group's change, as step 8 says. The docstring is corrected and its code is unchanged.
- **The directions' target basis** is exactly the real span of the target eigenvectors, its indices closed under conjugation first, so that a group's representative cluster gives the group's whole plane. Its dimension is the one the group inventory sets, and `excitation` reports each direction's share in that same basis (`member.target_basis`).
- **The Krein results** are None at a real group or a quartet, as `score.py`'s record holds them.
- **The broken pair** measures its rotation on the `+δ` run alone.
- **A gap in the terms, and its reading: a read pair's class.**
  - Mode admission asks for each stored group's `k` read pairs or quartets, and the terms fix no allowance for telling a pair's class at numerical precision.
  - Rounding alone leaves a real group's fitted eigenvalues split into conjugate pairs a little off the real axis: at 7 of C3's 9 reads in test 2, up to 2 × 10⁻⁴ `b_g`.
  - The reading, adopted on 2026-11-30, classes each eigenvalue by its axis at a tenth of `b_g`, borrowing the registered floor's factor as the numerical axis-classification allowance. An imaginary group's eigenvalues lie within it of the imaginary axis, a real group's within it of the real axis, and a quartet's beyond it from both, each split evenly by sign.
  - A second reading, adopted on 2026-12-01: each eigenvalue of a real group or a quartet right of the imaginary axis has its own mirror image on the left within `b_g`, the registered tolerance. A fitted map need not keep the Hamiltonian pairing, and a shift of all a group's real parts keeps the folded centre that (R1) reads. On exact synthetic data, genuine fits mirror within 0.13 `b_g`, P5's at `N = 32` the widest, so a line at the floor's tenth would refuse a genuine read.
  - `readcore.pairs` holds both, reading the tenth from `score.FLOOR_TENTH`, and test 2 tests them.
  - Both readings go to the maintainer in the request for the go, as implementation clarifications, before anything is frozen.
- **A gap in the terms, and its reading: Verlet's runs under controls 1 and 7.**
  - Control 1 is owed "at three snapshots of every run of every member", control 7 "along every member's runs", and Verlet's cross-check "is reported and stops nothing".
  - The reading, adopted on 2026-12-01: control 1 checks the FFT cubic at the states a run reaches, so Verlet's three snapshots join control 1 at the member, a common gate, and a failure there stops the whole run, though the cross-check itself stops nothing. A Verlet run cut short at `C̄` leaves no snapshot, so control 1 holds Verlet's finished runs alone, and the cross-check is reported. Verlet's frequencies, its charges' drift and its energy errors are reported with its cross-check, unscored, since only a failure by the splitting stops a slot.
  - It goes to the maintainer with the admission's two readings.
- **In the driver** (entry 63): the record saves each normalized direction, its position and velocity parts in the instrument's basis, in `fixed.json` before any evolution, as step 3 asks. Every value of controls 1 and 7 is held finite and nonnegative before its largest is taken, and one that is not fails its control, its place named. Control 1 at the point is read first, and where it fails, nothing is evolved. At a point past `C̄`, controls 1 and 7 keep the values of every run that finished, the splitting's and Verlet's: a failure among them stands, a common gate's at control 1, and a control that did not fail is not asked, since its runs did not all finish (entry 65). Verlet past `C̄` leaves control 1's coverage whole, the splitting's runs being finished, and is reported.

**3. The scoring: `score.py`** (new). Pure functions on a point's record, so that test 4 can drive every outcome with synthetic records.
- **(R1).** The tolerance `b_g = 10⁻³|L_g|`, from `loader.leading`.
  - **With a ladder:** Resolved at `h₀/32`; `|e_g(h₀/32)| ≤ b_g`; and the ratio of successive differences in [3.5, 4.5] and eligible. Eligible means `h·ω_max ≤ 0.25` at its three steps by item 2's bound, and both differences above ten floors of their finer reads.
  - **Without a ladder:** Resolved at `h₀`, and `|e_g(h₀)| ≤ b_g + 2|e₁₆|(h₀/h₁₆)²`.
- **(R2).** `d_g` beside M8.16.1's stored deviation, scored within (R1)'s tolerance at the scored read over `|L_g|`, and reported at the other reads. Where M8.16.1 scored a next-order value, the two-term residual is reported beside it, unscored.
- **(R3).** The instrument's Krein form on the read's eigenspace, by `readcore.krein`. On the hexagon's double it must be definite.
- **The outcomes** are kept apart, as the terms list them: a failed value, an Unresolved group, a failed admission, a run past `C̄`, and a point with no eligible ratio.
- **Reported, unscored:** the next-order floor (the error at `h₀` at `N = 24`), Verlet's frequencies, and the members' energy errors.

**4. The controls on this task's states: `qcontrols.py`** (new).
- **A context over `controls.Ctx`.** Its parameters are the prototype's `REG` with these changes:
  - the slots `R1` to `R5`;
  - control 1 at `N = 16`, 24 and 32, and the multi-level states at 16 and 24;
  - the rigid families at 16 and 24, on the ladder `h₀` to `h₀/32`;
  - the window 0.25;
  - the splitting alone, `kinds = ('strang',)`: Verlet's scheme is item 2's cross-check, with no pass line, while every prototype control passes only when both steppers pass;
  - the registered seed, from `FROZEN.json`.

  Its output folders are in `record/`, one for each context below, since `Ctx.save` refuses a file its folder already holds. The prototype's own `Ctx` writes only to its `record/`, which exists, so the qualification's context overrides the constructor and nothing else.
- **One context for each part scored apart.** Each slot scored apart, `R2`, `R4` and `R5`, has its own context, and its controls 3, 4, 7, 8 and 9 read only that slot's states, runs and floors. The common gates' context holds:
  - controls 1 and 2 on the multi-level states of `R1` to `R5`;
  - controls 3, 4, 7, 8 and 9 on those of `R1` and `R3`, which qualify with the common gates;
  - the rigid families' controls.
  - **A reading of the terms:** the common gates name controls 1 and 2 and every control on the rigid families, and `R1` and `R3` qualify with them. Their multi-level states' controls 3, 4, 7, 8 and 9 count nowhere else, so they count there, and none passes by omission.
  - **Why:** the prototype's `c7` and `c8` read every run that `c4` stored in their context, `ctx.runsA`, so a shared context would let one slot's runs enter another's verdict.
  - **Its test:** test 4 plants a failure in `R2` beside passing `R4` and `R5`.
- **The floors.** Every control takes the dry run's floors from `FROZEN.json` as its `floors` argument, so the only floor the registered run measures is step 8's. The prototype's `main` measured them in its own run, by `dry`.
  - The prototype's `setup_B` reads one cutoff, `NB`, and `dry` and `c5` key the rigid floors and runs by slot and stepper.
  - So controls 5 and 6 and control 9's drift run once per cutoff, 16 and then 24, each on that cutoff's floors. Each cutoff takes a fresh context and its own table of frozen floors. Its outputs carry the cutoff, and no rigid run or floor is reused across cutoffs.
- **Controls 1, 2, 3, 4, 7 and 8:** the prototype's functions. On the rows they return, each round-off control's pass line is the terms' ceiling, the larger of 10⁻¹⁰ and ten times its floor. Control 1's 10⁻¹¹ and control 2's are tolerances, not ceilings, and stay.
- **Control 5:** the prototype's `c5` under these parameters, its matched wave held to its ceiling.
- **Control 6** is new, as `dev/dev_control6.py` prototyped it (`DEVLOG.md` entry 11): `controls.perturbed_run` with its snapshots kept, step 8's nine-tenths refit floor for each frequency, (R1)'s ratio rule with its eligibility, and 10⁻³ relative at `h₀/32`. It takes the kick as an argument, the instrument's by default, for the registered arm (item 6).
- **Control 9** is recomposed from the prototype's pieces:
  - the energy order on the multi-level states at `h₀/8`, `h₀/16` and `h₀/32`, by `energy_ladder` and `ratios` under the window;
  - the drift on control 5's continuum waves over 2,000 time units, read where the largest oscillation exceeds ten floors and held within the larger of 10⁻² of it and twice the dry run's floor at the same slot, cutoff and step, as the terms read it since 2026-11-30. Each step is reported against both lines, and a step that passes within twice its floor alone is labelled so (`drift_step`, `drift_row`).

  It drops the prototype's frequency part, which control 6 now carries.
- **On the members' runs:** control 1's snapshots and control 7's charges come from item 2's hooks.
- **Control 10** is reported from the run's timings.
- **`R5`:** the prototype's controls never ran there. The dry run and the plumbing pass run them there first.

**5. The verdict and the stops: `score.verdict`** (new).
- **The common gates:** controls 1 and 2; every control and read on the rigid families in `R1` and `R3`; and the registered run's arms. A failure of one disqualifies the arm in every slot and stops the run. Control 1's part at the members' points and runs is read during the slots. A failure there stops the run in the same way, and every slot is NOT QUALIFIED, those already read included. Test 4 drives it.
- **Per slot:** `R2`, `R4` and `R5` apart, each on controls 3, 4, 7, 8 and 9 on its own states and on its own members' reads. One slot's failure stops that slot's remaining reads, and no other.
- **The text:** QUALIFIED in each slot whose controls and reads all pass, the slots named; NOT QUALIFIED in the rest, the failing check and point named. `R1` and `R3` qualify with the common gates. At a stop of the whole run, NOT QUALIFIED.
- **Verlet's cross-check** stops nothing.

**6. The registered run's arms: `driver.py`** (new). Each runs after its unmutated read, at `h₀`, and fails its named check:
- **the kick at half its factor,** `−(h/2)∇V₄`, on the rigid read in `R1` at `N = 16`, which is control 6's: item 4's control 6 takes the kick as an argument, and the arm passes the halved one;
- **the broken pair,** on C3 at `ε = 2` and `N = 16`, through `to_frame`'s `broken`;
- **the Krein form's sign flipped,** on the hexagon at `ε = 1` and `N = 16`.

An arm left green stops the run as at a common gate. THE RUN puts the arms among the common gates, so C3's and the hexagon's unmutated reads run there, before any slot: they are the only reads in `R2`, `R4` or `R5` the guard admits before the gate record (item 7). Each is kept, its arm runs at once after it, and it is scored with `R4` once the gates pass.

**As built** (entry 60): each arm's item is a common gate's, passing where its check went red. The broken pair and the flipped form are judged in their unmutated read's own job, on that read's runs and fit at `h₀` (`driver.arm_judgment`), and written beside it; the kick is a task of its own once the rigid families' context at `N = 16` is done, read by `qcontrols.c6` at half its factor and judged against that context's control 6 row (`driver.kick_judgment`). An arm whose unmutated read did not complete at `h₀` fails its item.

**A gap in the terms, and its reading: the kick's read incomplete.** The kick's named check is "some frequency outside `b_g + 2|e_g(h₀)|`"; the broken pair's names its admission's failure as well, and the kick's does not. The reading, adopted on 2026-12-01: a kick read that does not read every exact frequency does not reach that check, so the arm is not red; its item fails, and the run stops as at an arm left green (entry 63). It goes to the maintainer with the admission's two readings.

**7. The guard: `guard.py`** (new).
- **As M8.16.1's `devtools.frozen`:**
  - `FROZEN.json`'s SHA-256 equals `FROZEN_PIN`, checked before anything else is read;
  - its manifest SHA-256 equals the running tree's and `MANIFEST_PIN`'s;
  - its terms SHA-256 equals that of the terms beside the driver.
- **The terms' four refusals:**
  - a read or an evolution at a member, amplitude or cutoff not in § THE MEMBERS;
  - a stored record whose SHA-256 differs from the freeze block's;
  - a read in `R2`, `R4` or `R5` before the gate record shows the common gates passed, except the two unmutated reads the registered arms follow, C3 at `ε = 2` and the hexagon at `ε = 1`, at `N = 16`;
  - a resume past a recorded stop.
- **Two more, for the seeds:** the registered seed is refused outside the registered run, and a development seed inside it.
- **And `run/seeds.py`'s bytes,** against its line in the manifest the guard has just held to `MANIFEST_PIN`, before any seed is built. `member.seeds_module` checks the bytes it runs against M8.16.1's own `MANIFEST_PIN`; this holds them to this freeze's too.
- **As built** (entry 54): each refusal raises `PermissionError`, never an assert, so each holds under `python -O`, and `require_debug`, which the driver calls first, refuses `-O` outright, as M8.16.1's `devtools.require` does. `frozen` also holds each stored record `FROZEN.json` names, and M8.16.1's `run/FROZEN.json` and `run/seeds.py`, to its SHA-256 there (entry 56).

**8. The frozen values the run computes: the durations, the seeds and the ceilings.**
- **Durations:** `loader.duration(point)` applies step 7's rule to each stored record, and `write_guard.py` writes each into `FROZEN.json`.
- **Seeds:**
  - one registered integer, drawn at the freeze and held in `FROZEN.json` alone;
  - every member's draw comes from `numpy.random.default_rng` on a list of nonnegative integers, `[seed, purpose, slot, N, member, e, draw]`, as numpy's seeding requires: the slot by `controls.SID`, the member by its row of § THE MEMBERS, 1 to 7, and `e = round(4ε)`, which gives 1, 2, 4 and 8. The table of these identifiers is written into `FROZEN.json`, and no Python hash enters;
  - the controls draw by `controls.Ctx.rng`, `[seed, control, slot, N, draw]`, as the prototype did. Its `int()` would give `ε` = 0.25 and 0.5 one stream, so it draws no member's direction;
  - no seed is a code literal, which test 5's reverse scan checks. `test_guard.py` checks that the same identifiers give the same draws in separate processes, and that changing any one changes the seed sequence.
- **Ceilings:** from the dry run (test 1), into `FROZEN.json`.
- **As built** (entry 54): the scheme is `guard.member_rng`, with its table `guard.identifiers`, and `write_guard.py` draws the registered seed by `secrets.randbits(63)`. `member_rng` refuses a seed, `N` or draw that is not a nonnegative integer as given, never truncating one (entry 56).

**9. The freeze: `pin_manifest.py`, `write_guard.py` and `freeze_block.py`** (new, after M8.16.1's).
- **`pin_manifest.py`** writes `MANIFEST_PIN` over the qualification's folder, with `record/`, `dev/runs/`, `MANIFEST_PIN`, `FROZEN.json`, `FROZEN_PIN` and the freeze block aside, `timearm.py`, `fftcubic.py`, `pin.py`, `controls.py`, `INSTRUMENT.sha256` and M8.16.1's `run/seeds.py`.
  - The instrument's twelve are in it through `INSTRUMENT.sha256`, which `pin.py` checks at import.
  - The pins and the freeze block sit aside because a manifest cannot hold its own pin, and the block, written after them, holds the manifest.
  - The terms' list at the freeze leaves out `run/seeds.py`, which their test 6 names. The manifest follows test 6, and the freeze block says so.
- **`write_guard.py`,** after the go, writes `FROZEN.json` and `FROZEN_PIN`, by exclusive create. `FROZEN.json` holds every frozen value with:
  - the members' points, cutoffs, durations and seeds;
  - the stored records' SHA-256;
  - the dry run's floors and ceilings;
  - the terms' SHA-256, the go and the manifest's SHA-256.

  It refuses unless each stored record matches its pin and each duration is its rule's value.
- **`freeze_block.py`** builds the block from the tree: every manifest file with its SHA-256, `run/seeds.py` among them, both pins, the terms' SHA-256, the environment, the seed, and `FROZEN.json` in full.
- **As built** (entry 54):
  - the manifest also sets aside `DEVLOG.md` and `README.md`, the folder's log and page, which grow during the run and after it, as M8.16.1's lie outside its manifest. The block is `FREEZE_BLOCK.md`;
  - `pin_manifest.py` refuses unless the manifest is the one HEAD's committed files give, compared both ways under one rule of exclusion, `guard.aside`, so that the pin is a clean checkout's: an untracked or ignored file, a deleted one, a changed one and a symbolic link are each refused (entry 56). `guard.manifest` itself refuses a symbolic link in the folders and files it takes, after the exclusions and before it descends or hashes, and M8.16.1's `run/seeds.py` absent, so at the pin and at run time alike (entry 58);
  - `write_guard.py` holds each input to the one reviewed, by a SHA-256 the manifest holds, never by hashing the input itself (entry 56): the floors file to `guard.REVIEWED_FLOORS`, entry 32's, before its contents are read, the same bytes then parsed and recorded; the terms beside the driver to their filed copy in `terms/` and its line in `terms/SHA256SUMS`; and M8.16.1's `run/FROZEN.json` to the loader's pin. It also refuses a second freeze, no go, a manifest that differs from `MANIFEST_PIN`, terms not beside the driver, and floors or ceilings that test 1's checks refuse at `QREG`. `FROZEN.json` also holds the admission's two readings of the gap in the terms, each read's case, slot and points, M8.16.1's `run/FROZEN.json` and `run/seeds.py` by SHA-256, the identifiers' table and the environment;
  - the go is the maintainer's authorization for these terms and this manifest. The code checks only that one is given, so the operator gives the maintainer's own, and the freeze block's PR precedes the registered run (entry 56);
  - the block also names the instrument's twelve, each with its SHA-256, through `INSTRUMENT.sha256`, since test 6 asks that each file the driver imports be named in it. It refuses, as `pin.py` does, unless they are exactly the instrument folder's files and each equals its pin.

**10. The driver: `driver.py`** (new), as M8.16.1's in its outputs, gate record, resume and transcript.
- **The order is THE RUN's:**
  1. the freeze;
  2. the common gates;
  3. each slot, `R2`, `R4` and `R5`: its controls, then its members' reads, cheapest first;
  4. the record.
- **Each output** is written once and logged with its SHA-256. A resume loads each completed item by its logged SHA-256, and never recomputes or overwrites it.
- **Step 1's failure** is recorded under step 1, with its field, apart from the time arm's checks, so that the verdict cannot read it as the time arm's failure.
- **Control 1 at the point itself:** one call of `member.control1` on the member's state, beside the runs' three snapshots.
- **Control 7 on the members' runs:** each charge's drift is computed from the hooks' record as the controls' runs compute it, the largest change from the start over `‖D‖ ‖c(0)‖ ‖v(0)‖` (`controls.run_A`), not as the raw change.
- **Every read's targets carry their tolerance** `b_g`, which the admission needs (`readcore.admit`), the rigid read's included.
- **The target indices** a read passes to `member.target_basis` are whole eigenspaces up to conjugation, without duplicates, with independent eigenvectors: the basis's rank assumes them and does not test them, and the driver's integration tests keep them.
- **Memory.** Test 2's largest system peaked at 6.8 GB at the free-field step and 14.2 GB in the step-bound repeat (entry 49). The job layout limits concurrent memory-heavy reads, allowing for fitting workspaces and the other running jobs. That changes the schedule alone, and no registered number.
- **Carried from the review of piece 3** (entry 56), for the driver and its tests:
  - `require_slot`'s gate flag derived from the authenticated gate record, never given by a caller;
  - the two bootstrap reads not repeated once recorded, through a resume;
  - the `N = 16` dependency a read without a ladder scores against, and its step, taken from the authenticated record;
  - a slot's stop and a common gate's failure each kept as registered;
  - the registered and development seeds kept apart at every draw;
  - the freeze block and the go in place before any registered read, `FROZEN.json` and both pins held to the published block's, since a local file of that name establishes nothing by itself;
  - every module file the run loads from the repository, after its imports and before its first registered read, held to the manifest, the instrument's table or `run/seeds.py`'s row, as test 6 holds the imports;
  - tests 5 and 6 completed with `driver.py`.
- **As built** (entry 60):
  - **The schedule and the obligations** come from the pinned code and `FROZEN.json` at the start, each written once with every read's reference, before any task. Control 1 at a member is owed in the member's slot, so that a slot stopped before a read leaves no common obligation unmet; a failed one is a common item as well, which stops the run with every slot NOT QUALIFIED. Since this scopes a common gate's obligation by slot, it goes to the maintainer with the admission's two readings (entry 63).
  - **The jobs:** one to four single-thread jobs, four by default, each task in a fresh spawned process; the registered run refuses any other count, an int as given (the terms' run format, entry 63). Control 5's continuum runs at each rigid cutoff, six per slot, are tasks of their own, gathered before their context, which then runs the prototype's `c5` with each run taken from its task's output, held to its logged SHA-256 and to its inputs' fingerprint. A task of any kind starts only while it and the tasks running fit the memory budget, a read's estimate from its fit's data, and one estimated beyond the budget alone is refused before any task starts (entry 63). The budget is an estimate, not a measured bound on what the jobs allocate. These change the order and the wall time alone, and `test_constants.py` lists their literals under a category of their own.
  - **The freeze in every job:** each task's job checks `require_debug`, then holds the freeze to the one the run started on, before the task and again after it, before its outputs are taken (`driver.held_freeze`, entry 63): `guard.frozen`, the seeds file, the published block by the SHA-256 the run was given, which fixes `FROZEN.json` in full and both pins, the manifest the run's log records, and its loaded modules. Where it no longer holds, the job returns a marker, its outputs are not taken, and the run is interrupted, not stopped (decided on 2026-12-01, entry 65): nothing computed under a changed tree is taken, every resume holds the whole freeze again, and a resumed task uses the same frozen inputs and seed, with no new draw or numerical choice. This policy goes to the maintainer with the readings (entry 67). The published freeze block's SHA-256 is given on the command line, since the code cannot fetch it. The registered run refuses an interpreter without `-I` and `-B` (`driver.require_flags`, entry 65), and runs in a clone of its own, never the working checkout, so that no edit there reaches it.
  - **The modules run from their sources** (entry 63): before this repository's first import, the driver points `sys.pycache_prefix` at an empty folder, so no compiled cache beside a source is read, `-B` or not, and `check_loaded` refuses a cache beside a loaded source or at its `__cached__`.
  - **The record:** each task's outputs, items and done-mark go to the log in one save with the stops its items show, and so does a score with its item (entry 63), so that an interruption leaves nothing half recorded; a task's partial outputs are moved to `interrupted/` before it runs again. A registered start without a log is refused unless `record/` holds only what a first start leaves before its first save. A start on a log holds its manifest and its block to the tree's and the one given, and reads the stops from the items as well as the log. Then, by the record's state: a finished run returns its verdict as recorded and writes nothing; a stopped one, or one whose verdict is written, is finalized with no task run; any other resumes, scoring the reads done and not scored before it starts a task. No task starts past a recorded stop (`guard.require_resume`). The transcript is the log's events, every start's.
  - **The verdict at a harness error** (entry 63): a task's own exception stops the whole run, so every slot is NOT QUALIFIED, as the terms give a stop of the whole run, the error its own outcome with its task, apart from the items' checks. A job that dies, a task that runs out of memory or disk, which the layout can cause, or a freeze that no longer holds in a job, is an interruption, which a resume takes up again. A read done and never scored is listed in the verdict, with why.
  - **The read** is `driver.read_member`, step 1, then `driver.read_state`, steps 2 to 8 on the state it is given. The rigid families' development reads use `read_state` with their own targets and circle (the plumbing pass, below).
  - **A development run,** `driver.run_dev`, may be given development tasks of a phase of their own, which the gate record does not wait for and the verdict does not read. Its verdict is marked a development run's, in `VERDICT.json` and the transcript. It continues no member: a member's read in it is refused unless a stand-in is given, and its seed is held against a freeze where one exists (entry 63).

## The tests before the freeze

On development inputs only, each logged in `DEVLOG.md` from entry 15, each with its arms red.

1. **The dry run, `dry.py`.** It extends the prototype's `dry` to this task's sizes: every round-off control's floor with the cubic off, at the cutoffs and the longest duration each governs, on development states.
   - **The cubic's algebraic floors,** its phase and right-SU(2) equivariance at 16, 24 and 32, which control 1 reports. They are computed on the nonzero cubic and set no trajectory ceiling, so the zero-map requirement below governs the trajectory floors alone.
   - **The multi-level states' floors** in `R1` to `R5` at 16 and 24: reversibility, charges, equivariance and the energy ladder.
   - **The rigid floors** at 16 and 24 on the ladder.
   - **Control 3's,** the free modes, which run with the cubic off already, so the dry run reads their error as their floor.
   - **The charges' floor over the most steps of any member's run at each cutoff,** from the durations and the ladder. The longest duration is about 6,700 time units, at P5 at `ε = 1`, and the ladder reaches `h₀/32` at `N = 16` at every point and at 24 for C2b and C3 at `ε = 2`. Control 7 reads every member's runs, and round-off builds up step by step.

   **Its arms:**
   - a floor taken with the cubic on, which `dry.py` refuses before any run, since each floor's run must carry the zero map as its cubic; the same run on the zero map is its green parent;
   - a ceiling table missing a cutoff, which `write_guard.py` must refuse. **Its values** go into `FROZEN.json` and are reviewed before the go.
2. **The read, `test_read.py`.** `dev/dev_synthetic.py`'s systems, raised to the slots' dimensions and run at the reads' steps and durations, with the weakly excited directions planted. Its systems:
   - elliptic five, Krein +;
   - the hexagon-like simple and double, Krein −;
   - C3-like;
   - P5-like;
   - added: C2b-like in `R2`'s dimension, C2a/R5-like and C3R-like.

   **The checks:** the fit, the floor, the admission and (R3) recover each spectrum. The cutoff 10⁻⁸ and the fraction 10⁻³ are fixed and unchanged. **The arms:** the mode fraction off, demodulation at the continuum's rotation, the broken pair, the flipped form and one direction for a multiple group.

   **As built** (entries 46, 49 and 51): one system for each of the 41 reads, carrying that read's stored spectrum and generalized kernel in the slot's dimension, observed at the free-field step over the read's duration, so the seven shapes above are the members' own. Its directions remove the kernel's charges, as `member.directions` removes the phase and right-SU(2) charges'. One arm more: the projection left out. Before the reads, it tests the read's parts on synthetic records: the admission's pairs and quartets, with C3's triple read either side of each line, and the directions' target basis through `member.directions` and `member.excitation`, on the representative clusters a record passes.

   The free-field observation step is an upper bound on the registered observation step. It supplies a lower bound on the observation count, not a bound on the conditioning or error of the registered fit. Entry 49 repeats P5's two thinnest reads at the dry run's step bound, a lower bound on the registered step.
3. **The loader, `test_loader.py`.** `dev/dev_loader.py` with two additions from the first review's § 6:
   - **every stored record's fast eigenvalues lie outside the slow circle,** which THE READ step 6 states;
   - **every duration** is reproduced from its record by step 7's rule.

   **Its arm:** `N = 16`'s record supplied for a read at `N = 24`, refused by its cutoff and pin before any value is compared. **As built** (entry 45), three more: a record at another amplitude, another member's, and one that is not the pinned record.
4. **Every verdict path, `test_verdicts.py`.** A synthetic record for each registered outcome is scored by `score.py`, and the test asserts the verdict the terms give it, per slot and at the common gates.
   - **The outcomes:** a failed value, Unresolved, a failed admission, a run past `C̄`, and no eligible ratio.
   - **The arms** (as M8.16.1's test 1 reads its arms): green, red and not discriminating.
   - **The stops,** and the resume after an interruption, through `driver.main` with stand-in reads.
   - **Step 1's failures** through stand-ins: a seed that fails its check, a continuation that fails before the point, and a recomputed record that misses the stored one, each a failed admission.
   - **The parts scored apart:** a failure planted in `R2` beside passing `R4` and `R5`, which neither inherits.
   - **Control 1's part at the members,** failing during the slots, which stops the run with every slot NOT QUALIFIED.
   - **Control 9's drift,** as the amended terms ask: a drift within 10⁻² of the oscillation passes, a drift within twice the floor alone passes and is reported so, and a drift beyond both fails, each a synthetic step and row of `qcontrols.drift_step` and `drift_row`, with its verdict at the common gates. Their arms mutate `qcontrols.py` as the others mutate `score.py`. The driver's integration tests add a seventh: control 9's `on_allowance` steps reach its item and the run's record. The driver builds the common-gate item from an actual control 9 row, keeps its allowance-only steps with their slot and cutoff in the written record, and keeps them in the final report and through a resume; a row beyond both lines takes the same path.
   - **Its arms:** the scoring code mutated, for example the window at 0.5, or ten floors of the larger read. Each mutation must turn its assertion red.
5. **Every constant, `test_constants.py`,** as M8.16.1's test 2:
   - each numeric item in FROZEN VALUES is classified as a literal `FROZEN.json` holds, a value its calculation reproduces, or an unscored report;
   - the reverse scan of `score.py`, `qcontrols.py`, `dry.py`, `driver.py`, `member.py`, `readcore.py` and `loader.py` rejects an unregistered scoring literal;
   - FROZEN VALUES' "twice the dry run's floor" is `QREG['drift_allowance']`, 2.0, beside the drift line's 10⁻² and ten floors, the prototype's `REG` `drift` and `floor`.

   **Its arms:** a registered literal changed, and a new tolerance added to a copy of `score.py`.

   **As built** (entry 54): the scan also covers `guard.py`, `write_guard.py`, `pin_manifest.py` and `freeze_block.py`, which hold the seeds' scheme and the freeze. Two claims more: `QREG`'s keys, each on a table with its value and kind, its unused keys read by no code the qualification runs; and `FROZEN.json` holding nothing beside FROZEN VALUES but the admission's two readings, each checked against the code that applies it, the reads' own fields and the freeze's record. Four arms more, so that each claim has one. Until `driver.py` is built, the test names it absent and exits 2.
6. **Every import, `test_imports.py`,** as M8.16.1's test 3. `driver.py`, `write_guard.py` and `freeze_block.py` are each imported in a fresh `python3 -I -B` process on a temporary copy of the tree. Every module file loaded from the tree must be in the manifest and named in the freeze block: `timearm.py`, `fftcubic.py`, `pin.py`, `controls.py`, the instrument's twelve and `run/seeds.py`. **Its arm:** a module loaded from outside the manifest.

   **As built** (entry 54): the seeds are loaded as the member path loads them, by `member.seeds_module`, which runs their checked bytes outside `sys.modules`, and the instrument's twelve are named in the block's own table (item 9). Two arms more: the block without `run/seeds.py`'s row, and without one of the instrument's. Until `driver.py` is built, the test names it absent and exits 2.

**Beyond the six: `test_guard.py`,** as M8.16.1 kept its guard's tests. Each refusal of item 7 is tested beside its green parent, under `python -O` too. So are the bootstrap reads' exception, beside the refusal and through a resume after one of them is recorded, and the seeds' scheme (item 8). **As built** (entry 54), without the driver: item 7's refusals and `frozen`'s, each beside its green parent and again under `python -O` in one process; item 8's scheme; and item 9's refusals, with the pin's git checks on a synthetic repository and the block's refusals of the instrument. The freeze's provenance too (entry 56): the floors and terms held to the reviewed ones, and M8.16.1's `run/FROZEN.json` and `run/seeds.py` to `FROZEN.json`'s record, each refused when changed, with the checks before it re-pinned; and the clean check's ignored, deleted, untracked and linked files. And a folder linked into the tree, and M8.16.1's `run/seeds.py` absent, refused by the manifest at the pin and by `frozen` (entry 58). The bootstrap reads through a resume, and the gate record's file, come with the driver.

**The driver's tests, `test_driver.py`** (entry 60), a file of their own beside `test_guard.py`: test 4's stops and resume through the driver, the integration tests, the obligations carried under item 10, and the guard's tests that need the driver, the bootstrap reads through a resume and the gate record's file among them, on stand-ins for the tasks. They drive `driver.run_dev` and `driver.run_registered`, the latter on a frozen temporary tree, rather than `driver.main`, which only reads the block's SHA-256 and the jobs from the command line. Tests 5 and 6 are completed with `driver.py`, and exit 0. **With the review's findings** (entry 63), each boundary it found is driven: an interruption right after the save that holds a failed common item, after the last read's save, after a read whose `N = 16` dependency has not run, after a read whose score fails, and between the verdict and the transcript; a common failure committed without its stop; a start on a stopped run and on a finished one; a harness error late in the run, all five slots read; a record without its log; a source changed during a task, and a freeze rewritten whole and consistent between tasks, by the next job and by a resume; the jobs' count; the memory budget, every task held and the largest alone; memory and disk run out; a development read with no stand-in, and a development seed against a freeze; a stale compiled cache, run from its source after the driver's import and refused beside a loaded module; the kick read incomplete; and `read_state` itself, on fakes of `member.py`'s calls with no instrument call, for its saved directions, control 1's places with Verlet's, values that are not numbers, and control 1 failing at the point. **With the second review's** (entry 65): a run that finished before a later one crossed `C̄`, its failing value of control 1 kept as a common gate's; an earlier step's charge that is not a number, kept beside a later step's `C̄`; the same with every value passing, neither control asked; Verlet past `C̄`, stopping nothing; a source changed during a task, an interruption, and on the restored tree a resume that runs the task again; a job whose freeze no longer holds, returning the marker; and the interpreter's flags.

They run again on the filed text before the go, test 1 before the pin. Test 1's rerun is held to `guard.REVIEWED_FLOORS`: a `floors.json` equal to entry 32's byte for byte confirms it; one that differs is reported with the request for the go, and the freeze takes it only after review, with `REVIEWED_FLOORS` moved to it by a logged change before the pin.

## The development runs in this step

- **The tests above,** each with its arms red.
- **The FFT arms at `N = 8` to 32** on development states (MUTATION ARMS).
- **The plumbing pass, `driver.py --dev`.**
  - **Its inputs:** the controls on development states at `N = 12`; the rigid families at `‖φ‖²` = 0.5 and 2 at `N = 16` and 24 through the member path, as entry 5 read them; and stand-ins for the members' reads.
  - **Its claims:** no exception; every output written and logged with its SHA-256; the gate record written; the verdict incomplete; and every module file of this repository its execution paths load, after the first imports too, in the manifest and named in the freeze block, as test 6 asks of the imports (entry 56).
  - **Its rigid reads** at 0.5 and 2 are development readings of the rigid families, which the terms must name as known outcomes before the freeze (the answer of 2026-11-22). Either stand-ins take their place, or their readings go into one last update of the terms' known outcomes before the request for the go: a decision for the driver's piece. Stand-ins are recommended there: the plumbing pass tests scheduling, records, gates, stops and resume, and entries 4, 5 and 10 already ran the member path on the rigid families, and entries 25 and 27 their controls, all named in the terms.
  - **As built** (entry 60):
    - **Decided** (the answer of 2026-12-01): real reads, through the driver's read, their readings one last update of the terms' known outcomes, sent with the request for the go.
    - **Its script,** `dev/dev_plumbing.py`, calls `driver.run_dev` at four jobs; the driver keeps no development entry on its command line. The rigid reads are development tasks beside the run, each through `driver.read_state`, with entry 5's states, duration, directions and circle, and each scored afterwards by `score.score_point` against Theorem 3.7's values. The members' reads are stand-ins in their form, step 1 named a stand-in, and every task's job holds its loaded modules to the tree before and after the task.
    - **Its claims,** as built: no exception and no stop recorded; every output logged with its SHA-256 and held to it at the end; the gate record written; and the verdict marked a development run's, in place of "the verdict incomplete": on stand-ins that pass, the driver's verdict reads QUALIFIED, and the mark keeps it from being taken for the run's.
    - **Its first run** stopped at the rigid families' context on a harness error: the driver took the rigid cutoff's floors before `qcontrols.run_context`, which takes them itself. The context task now passes the floors whole, and `test_driver.py` checks that it does. The second run met every claim, in 23.4 minutes at four jobs, and its eight rigid points each pass the registered scorer against Theorem 3.7's values (entry 60).
    - **Not repeated for the review's findings** (entry 63): they change the driver's orchestration, which the tests drive on stand-ins, and `read_state`'s record and reductions, which a test drives on fakes; the read's numbers are unchanged, and the review asked for no second pass.
- **A timing run** for the cost below. **As built** (entry 61): `dev/dev_timing_jobs.py`, each job measuring as entry 30's timing run did, alone and then four at once.

## The cost (INFERRED)

- **Measured on mains power** (`DEVLOG.md` entry 30), on the schedules `qcontrols.py` and `dry.py` run: about 383 core-hours in all, 11 of them the dry run's, which then ran in 12 core-minutes (entries 31 and 32). The registered run is the other 372: 102 for the controls and 270 for the members' runs, the terms' COMPUTE since the amendment.
- **The wall time** at four single-thread jobs: about 93 hours with the rigid families' runs at `N = 24` spread over the jobs, and about 160 with that context, about 91 hours, on one job before the slots. The driver's job layout decides which (item 10).
- **Not measured** before entry 61: four jobs at once. Each part was timed alone.
- **As built** (entries 60 and 61): at four jobs at once a job's step took 1.27 to 1.31 times its time alone at `N = 24` and about 1.1 at `N = 16`, and at `N = 24` it still rose over five minutes. The driver spreads control 5's continuum runs over the jobs, and the slots wait for the gate record: on entry 30's per-step times, the gates take about 30 hours of wall time and the slots about 68 after them, about 98 hours at a job's time alone, and some 125, a little over five days, at the factor measured. A job's time over hours of sustained load is not measured. These overtake the terms' COMPUTE, about 93 hours at four jobs, so the last update of the terms with the request for the go carries them. The driver's memory budget is an estimate, not a measured bound, and its order can move the wall time a little; control 10 reports the cost from the run's own timings.
- **The tests themselves:** minutes.

## What the plan does not do

- **No member is continued or evolved.** No registered seed is drawn, and no `FROZEN.json`, no go and no freeze are written.
- **No change** to the prototype's files at `d14d06be`, to M8.16.1's files, or to the merged terms.

## The next review

The design is cleared to build. The next review reads the code and its development tests, especially:
- the two bootstrap reads, kept, and scored with `R4`;
- the contexts: one for each slot scored apart, the common gates', and a fresh one at each rigid cutoff;
- the manifest's closure against the imports, `run/seeds.py` included, and what it sets aside;
- the seeds' identifiers and the guard's refusals;
- every failure, stop and resume.

With the driver's first review taken (entry 63), the next reads the changed paths of `driver.py`, the new tests, and the two readings of 2026-12-01. With the second taken (entry 65), a focused patch: its diffs, its regressions' outputs and its files' SHA-256s.

The seven members stay sealed. A static check of this plan says nothing about whether their reads will pass.
