# R4's stop at C3: the two-way read along fresh directions

**Status (2026-12-15):** design v3, final, after the reviews of v1 and v2 (`ADJUDICATION_twoway_v1.md`, `ADJUDICATION_twoway_v2.md`). Nothing has run. This is MIT's own work for Paper 3: it reads C3 at `ε = 2`, `N = 32` with M8.20.1's own code, scores nothing, and files nothing on OpenWave. M8.20.1's verdict is untouched: `R4` stays NOT QUALIFIED.

**Purpose.** The C3 read ended with no reading: the forward ladder falls and the reversed-order fit shows no swap, but read backward, neither half is spread against the other (`RESULT_c3.md`). Its design had named, under one of its readings, the read Paper 3 would then need: "Paper 3 then needs a read that takes each half from where it grows: forward for the growing half, backward for the decaying half. That read's own test is the next design." (`DESIGN_c3_v3.md` § 4). That reading did not fall, and the C3 read registers no next step. Read after the run, its outputs show that read admitting C3's triple along the record's directions at every step, where the forward read's refit at `h₀` does not admit it; the backward read alone admits it too (§ 1). This design tests that read along fresh directions at `h₀`, and fixes in advance what each outcome is read as.

**What reading the point costs.** Nothing more: the C3 read has read it, and `R4` is not offered to the arm again (`DESIGN_c3_v3.md`, its opening).

## 1. What the C3 read shows

**Registered** (`RESULT_c3.md`): no reading. The forward-decaying half's range at `h₀/8` is 1/78 and 1/132 of its range at `h₀`, against the line of 1/8: it falls. Read backward at `h₀`, the forward-decaying half's range is 2.3 and 6.5 times the forward-growing half's, against the line of 100: neither a swap nor no swap. The reversed-order fit shows no swap.

**Read after the run.** Nothing here was registered. Every figure is from the C3 read's outputs (DERIVED; `tools/twoway_posthoc.py`, its output `tools/twoway_posthoc.out`). Along the record's directions at `h₀`, in `b_g` = 1.9876 × 10⁻⁵, each half named by the forward dynamics:

| Read | Fit | Forward-growing half | Forward-decaying half | Mirror | Admitted |
|---|---|---|---|---|---|
| Forward | All | 9.0 × 10⁻⁵ | 0.664 | 0.478 | yes |
| Forward | First nine tenths | 1.6 × 10⁻⁴ | 1.468 | 1.395 | no |
| Backward | All | 1.5 × 10⁻³ | 3.5 × 10⁻³ | 2.4 × 10⁻³ | yes |
| Backward | First nine tenths | 1.0 × 10⁻³ | 6.8 × 10⁻³ | 4.0 × 10⁻³ | yes |
| Two-way | All | 9.0 × 10⁻⁵ | 3.5 × 10⁻³ | 2.9 × 10⁻³ | yes |
| Two-way | First nine tenths | 1.6 × 10⁻⁴ | 6.8 × 10⁻³ | 3.8 × 10⁻³ | yes |

A half's figure is the range of its real parts; the mirror is `readcore.measures`'; "admitted" is `readcore.admit` against the read's targets. The two-way read takes its forward-growing half from the forward read and its forward-decaying half from the backward read (§ 3). The forward read's refit is refused as the record's is: "its eigenvalues right of the imaginary axis not mirrored on the left within b_g, 2.77e-05 off".

- **The two-way read admits the triple at every step of the ladder,** in both fits, its mirror 1/122 to 1/1,575 of the forward read's. At `h₀/8` it is 3.4 × 10⁻⁵ and 7.2 × 10⁻⁵ `b_g`, against the forward read's 9.1 × 10⁻³ and 0.011. The backward read alone admits at every step too, its mirror 0.49 to 1.06 times the two-way read's.
- **The halves' fractions.** At the first observation, `t = 0`, the same state in both reads, the forward-decaying modes' fractions are 0.0096 to 0.050 in the forward fits and 0.012 to 0.051 in the backward fits; the forward-growing modes' are 0.67 to 1.73 forward and 0.57 to 0.84 backward. Over the window each half grows or decays 20.1 times (the forward-growing half's centre times the stored duration, exponentiated), so the halves part about 405 times.
- **The frames agree.** The forward and backward reads' measured rotations differ by at most 1.5 × 10⁻¹².
- **The centre.** The two-way six's centre lies 0.539 `b_g` above the stored centre in both fits. M8.20.1's (R1) bound without a ladder is 1.941 `b_g` here (§ 4), and the centre's change from all the observations to the first nine tenths is 0.00016 `b_g`, against a tenth of the bound.

INFERRED from these: read forward, the forward-decaying half starts with fitted mode fractions of a few per cent and ends the window about 400 times further below the growing half, so its exponents are weakly fitted, and an error that falls with the step spreads them: on the forward ladder, at the same observation times, its fractions at `h₀/8` are still 0.005 to 0.063, while its range falls 78 and 132 times by `h₀/8`. Read backward it grows, and its range is 189 and 217 times smaller than read forward. Along the record's directions the forward-growing modes start with large fractions, so read backward, where they decay, they stay fitted too. The two-way read reads each half in the direction of time in which it grows. This explanation is not tested here.

## 2. What the read asks

1. Along fresh directions at the point, does the two-way read admit the triple, its centre agreeing, in every judged set?
2. Along them, does the forward read fail its admission, as it does along the record's?

The backward read's admission is reported beside them.

## 3. What runs

**The point.** Step 1 as the C3 read runs it, `member.member_state` at C3, `ε = 2`, `N = 32`, held to the stored record within `HOLD_REL`, 10⁻¹⁰; control 1 at the point first; the read's targets, one real triple with its `b_g`.

**The sets.** Eight sets of three directions, `k` = 3, the triple's size:
- **the record's set,** the record's three directions, from its `fixed.json`;
- **sets 1 to 7,** drawn as M8.20.1's registered read draws its directions (`driver.py` lines 493 to 494): `member.directions` at the point, at the targets' indices, from `guard.member_rng(20261215, 'directions', 'R4', 32, 'C3', 2.0, d)` for `d` = 1 to 7.

The seed is new because `guard.require_seed` refuses M8.20.1's registered seed outside its registered run: "the registered seed is refused outside the registered run" (`guard.py` line 234). This seed passes `guard.require_seed` as a seed outside the registered run, and no Python or JSON file of the MIT repository holds it (`tools/code_unchanged_main.out`).

Each set's starts are built as the C3 read builds its own: the `±δ` pairs from the continuum's standing wave along the set's three directions, `δ = 10⁻⁵` (`member.DELTA`). Each set's `h₀` and C-bar are `member.step5`'s at its own `H₀`, the largest energy over its six starts, and its step count is `n₀ = ⌈157.15099538845317/h₀⌉`, the stored duration over its `h₀`. For the record's set they are held to `fixed.json`'s within 10⁻¹⁰, as the C3 read held them.

**Per set, two reads,** each as the C3 read's at `f = 1`:
- **forward,** the splitting at `h₀` for `n₀` steps; **backward,** at `−h₀`, the observations falling at `t = 0, −h₀, −2h₀, …`;
- each by `member.pair_runs`, with the FFT cubic, guarded at the set's C-bar, observed every step, and `member.to_frame` given `h₀`, or `−h₀` backward;
- each fitted by `readcore.Fit` at the set's `h₀` on all the observations in the order taken, and on the first `max(3, ⌊0.9 n⌋)` of them, as `readcore.floor` cuts them: backward, those nearest `t = 0`. Each mode's fraction is its share at the first observation, `t = 0`, as `readcore.Fit` takes it;
- per fit, the admission, `readcore.admit` against the read's targets, recorded beside the fit. A failed admission stops nothing.

**The two-way read,** in each fit, all the observations and the first nine tenths. The six are the forward fit's slow eigenvalues right of the imaginary axis and the backward fit's right of it, negated, each passing the radius and fraction gates (`readcore.Fit.admitted`) in its own fit. The backward fit at `h₀`, on observations at `t = 0, −h₀, …`, gives a mode of forward exponent `λ` the exponent `−λ`, so the six are forward exponents. Each keeps its own fit's fraction at `t = 0`. If either fit does not hold six slow eigenvalues passing the gates, three on each side of the axis, the six are not formed and the two-way read does not admit, with why. Otherwise they go to `readcore.admit` unchanged, as a fit holding the six; it reads a fit's eigenvalues and gated indices alone. On the six, its count and its sides hold by construction, so it tests the class line and the mirror.

**Before anything is read:**
- **The reproduction.** The record's set's four fits, forward and backward on all the observations and on the first nine tenths, against the C3 read's (`set_fwd_1.json`, `set_bwd_1.json`): in each, the six matched one to one by complex distance at the least largest distance, every pair within 10⁻² `b_g`, as the C3 read matched the record. The record's set must also pass controls 1 and 7 and the guard, in both reads. The ranks, and whether the spectra are the C3 read's bit for bit, are reported. If it fails, nothing else is read, and the difference is the finding. No fresh set is fitted before it has passed.
- **The round trip.** Set 1's first direction's `+δ` run, forward over its window at its `h₀` and back at `−h₀`, within control 4's line, 10⁻¹⁰ of `|(q, p)|`, as the C3 read's round trip. If it fails, the backward and two-way reads are not judged.
- **Controls 1 and 7, and the guard,** in both reads of every set, as the C3 read judges them: control 1 within 10⁻¹¹ and control 7 within `R4`'s ceiling at `N = 32`, 10⁻¹⁰. A set with either control failed or not a finite number, a run stopped past C-bar, or a run not finished, in either read, is not judged, and is reported.

**Per set, reported.** The directions' excitation, as the record reports it (`member.excitation`); the set's `H₀`, `h₀`, C-bar and `n₀`; controls 1 and 7; the two reads' measured rotations. Per fit: the rank; the gated slow eigenvalues, with their fractions at the first observation and at the last; each half's range, mean `|Re|` and largest `|Im|`; `readcore.measures`; the admission and why. For the two-way six in each fit: `readcore.measures`, the admission and why. For each read that admits: its centre less the stored, and its centre's change from all the observations to the first nine tenths, against (R1)'s bound (§ 4).

**The jobs.** Four, one per performance core, each on one thread, two sets each: job 1, the record's set and set 1, with the round trip between them; job 2, sets 2 and 3; job 3, sets 4 and 5; job 4, sets 6 and 7. Each job runs step 1 itself, then each set forward and then backward; jobs 2 to 4 fit nothing until job 1's reproduction records a pass.

**Before the run.** At `N = 16` alone, where M8.20.1's development read C3's point, the draw is checked: redrawing M8.20.1's development variant C, `guard.member_rng(7302222, 'directions', 'R4', 16, 'C3', 2.0, 0)`, must give its `directions_C.json` bit for bit (`bb17cdca…`, `sources/n16_reads_run.out`). The whole path is rehearsed there too. At `N = 32` nothing is evolved before the run: step 1 and the seven sets' draws, with their excitation, alone.

**The code.** The C3 read's functions (`c3_read.py`, frozen at `b27c687e…`), with M8.20.1's `member.py`, `readcore.py`, `loader.py`, `driver.py` and `guard.py` and what they import, read-only from MIT, clean, at a commit where the code's folders are the pin's. They are the same trees at `7a1ef221` and at main's `2eb8c823` (`tools/code_unchanged_main.out`). One new bench script, `twoway_read.py`, adds the draws, the two-way read and the readings, and is frozen before the run, as the C3 read's scripts were. Every output is written once, with its SHA-256 logged.

**The cost.** About 5.5 hours on the four cores (INFERRED from the C3 read's logs, four jobs at once). There, step 1 took 29 minutes, the round trip 22, and one set's runs at `h₀` 69 minutes in either direction; each fit took 4.7 to 6.3 seconds. The job with the round trip runs 29 + 22 + 4 × 69 minutes.

## 4. What decides, fixed before anything runs

**The terms:**
- **A judged set:** one of sets 1 to 7 that § 3's controls 1 and 7 and the guard do not exclude. The record's set is the reproduction's, and enters no reading.
- **A read admits in a set** when `readcore.admit` passes in both its fits, all the observations and the first nine tenths: the forward read's and the backward read's on the fit itself, the two-way read's on its six.
- **The two-way read's centre agrees in a set** when (R1)'s two tests without a ladder pass on its six, as M8.20.1's `score.score_point` makes them (the method note's § 1.3). The value: `|e(h₀)| ≤ B`, with `e(h₀)` the centre on all the observations less the stored centre, and `B = b_g + 2|e₁₆|(h₀/h₁₆)²`. The floor: the centre's change from all the observations to the first nine tenths at most `B/10`. The centre is `readcore.admit`'s, the mean of the six's representatives, and `h₀` is the set's own. `e₁₆` and `h₁₆` are M8.20.1's `N = 16` dependency, the error at its own `h₀` and that `h₀`, from its record (`record/scores/C3_eps2_N16.json`): 5.009 × 10⁻⁵ and 0.058143. At the record's `h₀`, `B` is 1.941 `b_g`.
- **A read holds** when it admits in every judged set, and the two-way read only where its centre also agrees in each; **it stops** otherwise. The forward read is judged on its admission alone, the stop `R4` met, and its centre is reported against the same bound.
- **The record's pattern,** as `DESIGN_v4.md` § 3: in the forward read, the forward-decaying half's range at least 100 times the forward-growing half's, and not zero, in both fits. It is counted, and decides nothing.

**The readings:**

| The two-way read | The forward read | Reading |
|---|---|---|
| holds | stops | **The two-way read holds where the forward read stops** |
| holds | holds | **Both reads hold** |
| stops | holds or stops | **The two-way read stops** |
| the reproduction or the round trip failed, or fewer than five sets judged | | not read |

What each means:
- **The two-way read holds where the forward read stops.** Along fresh directions the forward read's admission fails in at least one judged set, and the two-way read admits the triple, its centre agreeing, in every judged set. Paper 3 can then report C3's triple at `N = 32` by the two-way read, as MIT's read beside M8.20.1's, and `R4`'s stop as the forward read's. Which gate refused the forward read, in each set and fit, is reported, and so is whether the backward read alone holds too; why the forward read is refused stays INFERRED.
- **Both reads hold.** Along fresh directions both admit the triple in every judged set, and the two-way read's centre agrees: the forward read's refusal does not recur in any judged draw. Paper 3 can then report `R4`'s stop as found along the record's directions and along none of the judged fresh ones, and C3's triple at `N = 32` by the two-way read, with the forward read's centre against the same bound beside it.
- **The two-way read stops.** Reading each half where it grows does not admit the triple, with its centre agreeing, along every judged fresh set. Paper 3 cannot then report the triple by it, and the cause of `R4`'s stop stays OPEN. Which gate or test refused the two-way read, in which set and fit, is where the next design starts.

**What is reported in every case:** § 3's figures for every set and fit; in how many judged sets each of the three reads admits, in how many the two-way read's centre agrees, and in how many the forward read holds the record's pattern; the reproduction; the round trip.

Nothing is scored, and no line here is M8.20.1's admission.

## 5. Limits

- **One point, one step.** C3 at `ε = 2`, `N = 32`, at `h₀`. At finer steps the two-way read is read only post hoc, along the record's directions (§ 1).
- **Seven sets.** "Holds" means in every judged draw, five to seven, not in every draw. For independent draws passing the eligibility gates, zero refusals in `n` judged draws gives a one-sided 95 per cent upper confidence bound of 1 − 0.05^(1/n) on their refusal rate: about 45 per cent at five, 35 per cent at seven (DERIVED).
- **The two-way mirror pairs two fits.** Its halves come from two fits of two trajectory sets from the same starts, so its mirror measures their agreement; the forward read's mirror measures one fit's.
- **The fraction gate at `t = 0`.** Each fit takes its fractions at its own first observation, `t = 0` in both reads, on its own modes, so the two fits' fractions need not agree. An eigenvalue whose fitted fraction there is below 10⁻³ does not count toward that fit's required six.
- **The centre's bound is (R1)'s without a ladder.** Its allowance comes from the read at `N = 16`, and at `h₀` it nearly doubles `b_g`.
- **The explanation stays INFERRED.** The fractions at the first and last observations are reported; why a read fails is not tested.
- **MIT's read.** The two-way read applies M8.20.1's admission to six eigenvalues from two fits. It is not M8.20.1's read, and it re-scores nothing.
