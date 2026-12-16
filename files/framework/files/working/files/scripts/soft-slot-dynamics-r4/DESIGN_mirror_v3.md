# R4's stop at C3: the mirror read

**Status (2026-12-16):** design v3, final, after the reviews of v1 and v2 (`ADJUDICATION_mirror_v1.md`, `ADJUDICATION_mirror_v2.md`). Nothing has run. This is MIT's own work for Paper 3: it reads C3 at `ε = 2`, `N = 32` with M8.20.1's own code, scores nothing, and files nothing on OpenWave. M8.20.1's verdict is untouched: `R4` stays NOT QUALIFIED.

**Purpose.** The two-way read stopped. It admitted C3's triple, its centre agreeing, in five of seven fresh sets; in sets 2 and 4 a forward-decaying mode was fitted below the fraction gate at `t = 0`, so its six did not form (`RESULT_twoway.md`). Its design names which gate or test refused as where the next design starts (`DESIGN_twoway_v3.md` § 4). The recon after it (`RECON_next.md`, reviewed, its fixes taken in `ADJUDICATION_recon.md`) finds that M8.20.1's draw puts each direction's target half in the forward-growing triple's eigenspace alone, so that the forward-decaying triple is excited only through the random half (DERIVED). It offers that weak excitation as a common explanation for the stop's observed pattern, the two-way read's stop in its two weakest sets included, though not for which of the better-excited sets the forward read refuses (INFERRED). This design tests it on the directions the forward read has already met at this point: each of those eight sets, the record's and the two-way read's seven, is read forward again with one change, a target half on the forward-decaying triple added to each direction.

**What reading the point costs.** Nothing more: the C3 read has read it, and `R4` is not offered to the arm again (`DESIGN_c3_v3.md`, its opening).

## 1. What is known before the run

**Registered.** Along M8.20.1's draw the forward read admits C3's triple in two of the eight sets it has met at this point, sets 3 and 7 of the two-way read's seven (`RESULT_twoway.md`). Along the record's directions its refit on the first nine tenths is refused: the eigenvalues right of the imaginary axis are "not mirrored on the left within b_g", 1.395 `b_g` off (method note, § 4). In sets 1, 5 and 6 it is refused the same way, 1.03 to 4.05 `b_g` off, and in sets 2 and 4 by the count, five slow eigenvalues against six.

**From the recon** (`RECON_next.md` § 2, computed after the runs, off the record). A set's values on a triple are the singular values of its three directions' coefficients on that triple, as `member.excitation` computes them for the record (`member.py`, lines 141 to 161).
- The target half gives the forward-decaying triple nothing, and the charge removal keeps it so. It moves each column of the target basis by at most 3.6 × 10⁻¹⁴ of its norm at `N = 32`, and the columns put at most 6.4 × 10⁻¹³ on the forward-decaying triple, against 0.12 to 0.18 on the target.
- Along the eight sets the forward-decaying triple's smallest value is 2.7 × 10⁻⁵ to 1.9 × 10⁻³, 0.12 to 8.3 per cent of the forward-growing triple's smallest. Sets 2 and 4 hold its two smallest. Of the five sets above 10⁻³, the forward read admits in two and refuses in three.
- At `N = 16`, where the arm's read passed, the record's set gives the forward-decaying triple 7.1 × 10⁻³, 24 per cent of the other's smallest.

**The draw's calibration** (before the freeze, off the record: `recon/calib_paired.py` and `recon/calib_mirror.py`, their outputs beside them). Nothing is evolved, and every draw comes from throwaway streams, `numpy.random.default_rng([424242, …])`, never a registered seed. This design's draw (§ 3) on the eight sets, 200 frames each, each triple's smallest value:

| Set | Along M8.20.1's draw: growing, decaying | Paired, growing: least to most | Paired, decaying: least to most |
|---|---|---|---|
| The record's | 0.074, 1.2 × 10⁻³ | 0.053 to 0.063 | 0.064 to 0.075 |
| 1 | 0.031, 1.3 × 10⁻⁴ | 0.023 to 0.026 | 0.062 to 0.075 |
| 2 | 0.023, 2.7 × 10⁻⁵ | 0.017 to 0.019 | 0.063 to 0.074 |
| 3 | 0.067, 1.9 × 10⁻³ | 0.048 to 0.056 | 0.064 to 0.074 |
| 4 | 0.017, 1.1 × 10⁻⁴ | 0.012 to 0.014 | 0.062 to 0.075 |
| 5 | 0.023, 1.9 × 10⁻³ | 0.017 to 0.019 | 0.061 to 0.077 |
| 6 | 0.079, 1.0 × 10⁻³ | 0.056 to 0.067 | 0.062 to 0.076 |
| 7 | 0.024, 1.6 × 10⁻³ | 0.017 to 0.020 | 0.063 to 0.073 |

Given `y` alone, the steps give each stored direction back within 4.0 × 10⁻¹⁶, and the charge removal moves a direction, paired or not, by at most 3.9 × 10⁻¹⁴ of its norm. The calibration's measure agrees with `member.excitation` itself within 10⁻⁸ on each set's first two frames.

Fresh draws, 1,000 sets each, from the same point: along M8.20.1's own draw the forward-decaying triple's smallest value has median 1.2 × 10⁻³ and at most 6.5 × 10⁻³; with `member.directions` given both triples' indices, the recon's draw, both triples clear 10⁻² in 53 per cent of the sets; with one Haar frame per triple, in 100 per cent.

INFERRED from these: M8.20.1's draw leaves the forward-decaying triple weak in nearly every draw, not only in the eight sets read: none of the calibration's 1,000 gives it 10⁻², the largest 6.5 × 10⁻³, so the rate of draws that do is below 0.3 per cent at 95 per cent confidence. A fresh draw over both triples leaves a triple's smallest value below 10⁻² in 47 per cent of the sets, by chance. Pairing lifts the forward-decaying triple's smallest value to 0.061 to 0.077 in every set, and the forward-growing triple keeps 0.71 to 0.87 of its values.

## 2. What the read asks

1. With a target half added on the forward-decaying triple, and the directions otherwise unchanged, does the forward read admit C3's triple, its centre agreeing, in every judged set?

Beside it, set by set: the forward read along M8.20.1's draw, the two-way read's for sets 1 to 7 and the C3 read's for the record's set.

## 3. What runs

**The point.** Step 1 as the C3 read runs it, `member.member_state` at C3, `ε = 2`, `N = 32`, held to the stored record within `HOLD_REL`, 10⁻¹⁰; control 1 at the point first; the read's targets, one real triple with its `b_g`. **The forward-decaying triple** is the recomputed record's group at minus the target's centre. The record keeps each cluster as its own group; at `N = 16` and `N = 32` that group is the three eigenvalues nearest minus the target's centre (`recon/calib_mirror_n16.out`, `recon/calib_mirror_n32.out`).

**The reads.** Nine, each forward:
- **the reproduction,** along the record's three directions, from its `fixed.json`, unchanged;
- **eight paired sets:** the record's set, draw 0, and the two-way read's sets 1 to 7, draws 1 to 7, each its three directions with a target half added on the forward-decaying triple.

**The paired draw.** For set `d`: its three directions as stored, the record's in its `fixed.json` and set `d`'s in the two-way read's `set_d.json`, at the SHA-256 its job logged; and `O`, one 3 × 3 orthogonal matrix from `guard.member_rng(20261216, 'directions', 'R4', 32, 'C3', 2.0, d)`: the factor `Q` of `QR`, one 3 × 3 draw of standard normals, each column of `Q` multiplied by the sign of the matching diagonal entry of `R`, which makes `O` Haar-distributed. For each direction `i`:
1. `y`, the direction in `member.directions`' own frame: the real vector `[dc, dv − i w dc]`, from which that function's lab step gives `(dc, dv)`;
2. `x = √2 y/‖y‖ + B_d O[:, i]`, with `B_d` `member.target_basis` of the forward-decaying triple. `member.directions` builds `x = a/‖a‖ + b/‖b‖`, of norm `√2`, its target half `a/‖a‖` a unit vector in the target's eigenspace; the added term is a unit vector in the forward-decaying triple's;
3. `member.directions`' last steps (`member.py`, lines 113 to 138): the lab frame, `member.charge_free`, the normalization.

Given `y` alone, these steps give each stored direction back (§ 1). With the added term, each direction's stored part, its forward-growing triple's coefficients and its random part alike, is scaled by one factor, the normalization's, and the forward-decaying triple's coefficients are the added frame's with the stored direction's own small part. Each set's values on both triples are logged before any evolution, with each triple's values in an orthonormal basis of its eigenspace beside them.

**The seed** is new, fixed here before any draw from it: `guard.require_seed` refuses M8.20.1's registered seed outside its registered run (`guard.py` line 234), and the two-way read's seed, `20261215`, gave the stored directions this design pairs. It is not M8.20.1's registered seed (`sources/m8_20_1_FROZEN.json`), so `guard.require_seed` passes it outside the registered run, and no Python or JSON file at MIT's main holds it as a number of its own; its digits fall only inside one stored float there (`tools/code_unchanged_main_mirror.out`).

Each set's starts are built as the two-way read builds its own: the `±δ` pairs from the continuum's standing wave along the set's three directions, `δ = 10⁻⁵` (`member.DELTA`). Each set's `h₀` and C-bar are `member.step5`'s at its own `H₀`, the largest energy over its six starts, and its step count is `n₀ = ⌈157.15099538845317/h₀⌉`, the stored duration over its `h₀`. For the reproduction they are held to `fixed.json`'s within 10⁻¹⁰.

**Each read,** as the two-way read's forward read: the splitting at `h₀` for `n₀` steps, by `member.pair_runs`, with the FFT cubic, guarded at the set's C-bar, observed every step, and `member.to_frame` given `h₀`; fitted by `readcore.Fit` at the set's `h₀` on all the observations and on the first `max(3, ⌊0.9 n⌋)` of them, as `readcore.floor` cuts them, each mode's fraction its share at the first observation, `t = 0`. Per fit, the admission, `readcore.admit` against the read's targets, recorded beside the fit; where both fits admit, the centre test (§ 4). A failed admission stops nothing.

**Before anything is read:**
- **The reproduction.** Its two fits, on all the observations and on the first nine tenths, against the C3 read's (`set_fwd_1.json`), which the two-way read reproduced bit for bit: in each, the six matched one to one by complex distance at the least largest distance, every pair within 10⁻² `b_g`. It must also pass controls 1 and 7 and the guard. The ranks, and whether the spectra are the C3 read's bit for bit, are reported. If it fails, nothing else is read, and the difference is the finding. No paired set is fitted before it has passed.
- **Controls 1 and 7, and the guard,** in every read, as the C3 read judges them: control 1 within 10⁻¹¹ and control 7 within `R4`'s ceiling at `N = 32`, 10⁻¹⁰. A set with either control failed or not a finite number, a run stopped past C-bar, or a run not finished, is not judged, and is reported.

**Per set, reported.** Its values on both triples, as `member.excitation` gives them and in orthonormal bases, beside the stored directions' own; the set's `H₀`, `h₀`, C-bar and `n₀`; controls 1 and 7; the measured rotation. Per fit: the rank; the gated slow eigenvalues, with their fractions at the first observation and at the last; each half's range, mean `|Re|` and largest `|Im|`; `readcore.measures`; the admission and why; the centre test. Beside each, the same set's forward read along M8.20.1's draw.

**The jobs.** Four, one per performance core, each on one thread: job 1, the reproduction, the record's paired set and set 1; job 2, sets 2 and 3; job 3, sets 4 and 5; job 4, sets 6 and 7. Each job runs step 1 itself, then its reads; jobs 2 to 4 fit nothing until job 1's reproduction records a pass.

**Before the run.** At `N = 16` alone, where M8.20.1's development read C3's point: redrawing M8.20.1's development variant C, `guard.member_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0)`, must give its `directions_C.json` bit for bit (`bb17cdca…`, `sources/n16_reads_run.out`), as before the two-way read; the paired draw's steps, given the record's `N = 16` directions alone, must give them back within 10⁻¹⁴; and the whole path is rehearsed there. At `N = 32` nothing is evolved before the run: step 1 and the eight paired sets' draws, with their values, alone.

**The code.** The two-way read's functions (`twoway_read.py`, frozen at `eaf386ff…`) and the C3 read's (`c3_read.py`, `b27c687e…`), with M8.20.1's `member.py`, `readcore.py`, `loader.py`, `driver.py`, `guard.py` and `score.py` and what they import, read-only from MIT, clean, at a commit where the code's folders are the pin's. They are the same trees at `7a1ef221` and at main's `7767cebf` (`tools/code_unchanged_main_mirror.out`). One new bench script, `mirror_read.py`, adds the paired draw, the forward-only jobs and the readings, and is frozen before the run. Every output is written once, with its SHA-256 logged.

**The cost.** About 4 hours on the four cores, INFERRED from the two-way read's logs, four jobs at once: step 1 took 1,725 to 1,737 s, and one set's forward runs 4,001 to 4,164 s. Job 1 runs 29 + 3 × 69 minutes, the others 29 + 2 × 69; each fit takes seconds.

## 4. What decides, fixed before anything runs

**The terms:**
- **The line:** each triple's smallest value at least 10⁻², as `member.excitation` measures it, on the forward-growing and on the forward-decaying triple. It is 5.2 times the largest of the forward-decaying triple's smallest values along M8.20.1's draw in the eight sets, 1.9 × 10⁻³, and 1.4 times that smallest value at `N = 16`, where the arm's read passed, 7.1 × 10⁻³. In the calibration every frame of every paired set clears it on both triples, in both measures; the least value is 0.012, set 4's forward-growing triple.
- **A judged set:** one of the eight paired sets that § 3's controls 1 and 7 and the guard do not exclude, and whose two triples both clear the line. A set below the line is run and reported, and not judged. No set is redrawn. The reproduction enters no reading.
- **The read passes in a set** when `readcore.admit` passes in both its fits, all the observations and the first nine tenths, and its centre agrees: (R1)'s two tests without a ladder, as M8.20.1's `score.score_point` makes them and the two-way read made them on its six. The value: `|e(h₀)| ≤ B`, with `e(h₀)` the centre on all the observations less the stored centre, and `B = b_g + 2|e₁₆|(h₀/h₁₆)²` at the set's own `h₀`. The floor: the centre's change from all the observations to the first nine tenths at most `B/10`. The centre is `readcore.admit`'s, from each fit's gated eigenvalues. `e₁₆` and `h₁₆` are M8.20.1's `N = 16` dependency, 5.009 × 10⁻⁵ and 0.058143. At the record's `h₀`, `B` is 1.941 `b_g`.
- **The record's pattern,** as `DESIGN_v4.md` § 3: in a fit, the forward-decaying half's range at least 100 times the forward-growing half's, and not zero. It is counted, and decides nothing.
- **The pairs:** in how many judged sets the read passes where the forward read along M8.20.1's draw was refused, and in how many it fails where that read admitted. They are counted, and decide nothing.

**The readings:**

| The reproduction | The judged sets | Reading |
|---|---|---|
| passed | at least five, the read passing in each | **The mirror read holds** |
| passed | any number, the read failing in at least one | **The mirror read stops** |
| passed | fewer than five, the read passing in each | not read |
| failed | | not read |

What each means:
- **The mirror read holds.** With the forward-decaying triple excited above the line, along directions otherwise those along which the forward read was refused in six of the eight sets, the forward read admits C3's triple, its centre agreeing, in every judged set. Paper 3 can then report C3's triple at `N = 32` by the forward read along these directions, beside M8.20.1's stop, and weak excitation of the forward-decaying triple as a contributor to the refusals the paired draw resolves: INFERRED from this read, set by set beside the forward read along M8.20.1's draw, and not separated from the normalization's scaling (§ 5). A hold does not need the record's own set judged. M8.20.1's verdict is untouched.
- **The mirror read stops.** In at least one judged set, both triples above the line, the forward read fails its admission or its centre: the paired change leaves the read failing there, and the failure's cause stays OPEN. Which gate or test refused, in which set and fit, is where the next design starts: the step read (`RECON_next.md` § 4, C).

**What is reported in every case:** § 3's figures for every set and fit; how many sets are judged, in how many the read passes, and in how many a fit holds the record's pattern; whether the record's own paired set is judged, and whether the read passes in it; the pairs; the reproduction.

Nothing is scored, and no line here is M8.20.1's admission.

## 5. Limits

- **One point, one step.** C3 at `ε = 2`, `N = 32`, at `h₀`.
- **Eight sets.** "Holds" means in every judged set, five to eight, not in every draw. Each paired set is one draw: its stored directions, drawn as M8.20.1's read draws its own, and its frame. They are every set the forward read has met at the point, none chosen by its outcome; no reading rests on a rate over draws, and none is inferred.
- **Not M8.20.1's draw.** A hold says the forward read admits along M8.20.1's directions with the paired change, not that M8.20.1's draw would admit.
- **The normalization scales the rest.** The added term shrinks each direction's stored part: in the calibration the forward-growing triple's values fall to 0.71 to 0.87 of the stored directions', and the random part with them. A hold does not separate the added excitation from that scaling.
- **The line's grounds are post hoc.** They come from the recon's figures, computed after the runs, and from the draw's calibration before the freeze.
- **The cause stays INFERRED.** A hold shows that the paired change removes the stop in the judged sets. It does not show how the weak excitation produces the refusals along M8.20.1's draw.
- **MIT's read.** The mirror read applies M8.20.1's admission and (R1)'s centre tests to the forward read along directions of its own. It is not M8.20.1's read, and it re-scores nothing.
