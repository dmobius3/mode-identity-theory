# R4's stop at C3: the mirror read, the result

**Status (2026-12-16):** run once, `out/mirror_20261216T030043Z/`, from 2026-12-16T03:00:43Z to the assembly at 2026-12-16T06:29:40Z. The script was `mirror_read.py` at its frozen SHA-256 (`09927e42…`), calling the two-way read's `twoway_read.py` (`eaf386ff…`) and the C3 read's `c3_read.py` (`b27c687e…`) unchanged, under `DESIGN_mirror_v3.md` (`9e04dbc0…`). The MIT checkout was main's `887910e8`, clean, its three code folders' trees the pin's, `7a1ef221`. Graded as `DESIGN_mirror_v3.md` § 4 registered it, by `mirror_read.py --assemble`; the terms, the reading and what § 4 reports in every case are in `reading.json`. Set 0 is the record's set, paired; sets 1 to 7 are the two-way read's, paired.

## The registered outcome

**The mirror read holds.** In each of the eight sets both triples cleared the line, and the forward read admits C3's triple, its centre agreeing. By § 4, Paper 3 can report C3's triple at `N = 32` by the forward read along these directions, beside M8.20.1's stop (What follows).

| Term | Value |
|---|---|
| The reproduction: the record's directions' two forward fits against the C3 read's | ranks 924 and 925, the C3 read's; both spectra bit for bit; step 1 held to `fixed.json` bit for bit; passed |
| The line: each triple's smallest value at least 10⁻² | cleared on both triples in 8 of 8 sets; the least value 0.0131, set 4's forward-growing triple |
| Sets judged | 8 of 8 |
| The read passes: both fits admit, and the centre agrees | 8 of 8 |
| The record's paired set, set 0 | judged; the read passes |
| Passes where the forward read along M8.20.1's draw was refused | 6: sets 0, 1, 2, 4, 5 and 6 |
| Fails where that read admitted | none of 2: sets 3 and 7 |
| The record's pattern, counted | 3 fits of 16: sets 2 and 5 on all the observations; set 0 on the first nine tenths |

**The controls.** Every set passed: control 1 at most 1.2 × 10⁻¹⁵, against 10⁻¹¹, and control 7 at most 2.1 × 10⁻¹⁴, against 10⁻¹⁰. No run stopped past C-bar, every run finished, and no set was excluded. Each paired set's `h₀` is the record's within 4 × 10⁻¹¹, and every set ran 6,256 steps.

**§ 2's question, in the registered terms:**
1. **With a target half added on the forward-decaying triple,** the forward read admits C3's triple, its centre agreeing, in every judged set: in each of the eight.

Beside it, the forward read along M8.20.1's draw admitted, its centre agreeing, in sets 3 and 7. It was refused in set 0 on the first nine tenths, in sets 5 and 6 on all the observations and in set 1 on both, its eigenvalues right of the imaginary axis not mirrored on the left within `b_g`, 1.03 to 4.05 `b_g` off; and in sets 2 and 4 on both, by the count, five slow eigenvalues against six.

**The run.** Step 1 took 29 to 30 minutes in each job, the four at once. Each set's runs took 64 to 66 minutes with the four jobs at once; set 1's, job 1's last, took 49, the other three jobs ending within its first three minutes. The jobs ended from 05:40 to 06:29, and the assembly followed: 3 h 29 min in all, against the design's estimate, about 4 hours (INFERRED there). Each job's resident memory peaked at 1,282 to 1,598 MiB, sampled every ten minutes (`out/mirror_20261216T030043Z.memory.txt`). No job stopped early.

## What the reads show

Read after the run. Nothing here changes the outcome. Every figure is from the run's outputs and the earlier reads' files (DERIVED).

1. **The centre lies where the two-way read's did.** In the eight sets it lies 0.535 to 0.541 `b_g` above the stored centre, and its change on the first nine tenths is at most 4.4 × 10⁻³ `b_g`, against `B` = 1.941 `b_g` and its tenth. In sets 1, 3, 5, 6 and 7, where the two-way read admitted, it lies 2.7 × 10⁻³ to 3.5 × 10⁻³ `b_g` below the two-way read's centre. In sets 3 and 7, where the forward read along M8.20.1's draw admitted, that read's centre lay 0.659 and 0.649 `b_g` above the stored centre, and the paired read's lies 0.12 and 0.11 `b_g` below it.

2. **The forward-decaying half's fractions at `t = 0`,** the smallest of each fit's gated forward-decaying eigenvalues, paired and along M8.20.1's draw; "five" marks a fit holding five:

| Set | Paired, all | Paired, first nine tenths | M8.20.1's draw, all | M8.20.1's draw, first nine tenths |
|---|---|---|---|---|
| 0 | 0.55 | 0.51 | 0.019 | 9.6 × 10⁻³ |
| 1 | 0.55 | 0.53 | 1.9 × 10⁻³ | 2.1 × 10⁻³ |
| 2 | 0.57 | 0.63 | 0.085, five | 0.043, five |
| 3 | 0.45 | 0.98 | 0.011 | 0.011 |
| 4 | 0.60 | 0.48 | 9.7 × 10⁻³, five | 0.046, five |
| 5 | 0.41 | 0.36 | 0.011 | 0.015 |
| 6 | 0.53 | 0.69 | 8.4 × 10⁻³ | 0.010 |
| 7 | 0.47 | 0.42 | 0.031 | 0.011 |

   Paired, the smallest is 0.36 to 0.98; along M8.20.1's draw it was 1.9 × 10⁻³ to 0.085, the sixth below the gate in sets 2 and 4 not among them.

3. **The forward-decaying half is tight against `b_g`.** Its range, the peak to peak of its real parts, is 1.8 × 10⁻³ to 0.042 `b_g` in the paired fits; along M8.20.1's draw, where a fit held six, it was 0.24 to 4.11 `b_g`. The forward-growing half's is 8.2 × 10⁻⁵ to 5.5 × 10⁻⁴ `b_g` paired. The mirror pairing's least largest distance, `readcore.measures`' mirror, is 3.3 × 10⁻³ to 0.032 `b_g` in every paired fit, against the `b_g` the admission allows. The record's pattern, the forward-decaying half's range at least 100 times the forward-growing half's, holds in 3 paired fits of 16, and held in every fit that held six along M8.20.1's draw, 12 of 16.

4. **The values on the two triples,** each triple's smallest, as `member.excitation` gives them, along the stored directions and paired:

| Set | Stored: growing, decaying | Paired: growing, decaying | Paired growing over stored |
|---|---|---|---|
| 0 | 0.0740, 1.2 × 10⁻³ | 0.0573, 0.0692 | 0.78 |
| 1 | 0.0312, 1.3 × 10⁻⁴ | 0.0231, 0.0635 | 0.74 |
| 2 | 0.0226, 2.7 × 10⁻⁵ | 0.0175, 0.0679 | 0.77 |
| 3 | 0.0668, 1.9 × 10⁻³ | 0.0492, 0.0644 | 0.74 |
| 4 | 0.0169, 1.1 × 10⁻⁴ | 0.0131, 0.0655 | 0.78 |
| 5 | 0.0231, 1.9 × 10⁻³ | 0.0175, 0.0620 | 0.76 |
| 6 | 0.0787, 1.0 × 10⁻³ | 0.0605, 0.0671 | 0.77 |
| 7 | 0.0242, 1.6 × 10⁻³ | 0.0195, 0.0705 | 0.80 |

   The forward-growing triple keeps 0.74 to 0.80 of its stored value. Each paired value lies inside the range the calibration's 200 frames gave its set and triple (`recon/calib_paired_n32.out`).

## Limits

- **One point, one step, eight sets,** as § 5 says: C3 at `ε = 2`, `N = 32`, at `h₀`. "Holds" is in every judged set, here all eight, not in every draw.
- **Not M8.20.1's draw.** The read admits along M8.20.1's directions with the paired change; it does not say M8.20.1's draw would admit.
- **The normalization scales the rest,** the forward-growing triple's values to 0.74 to 0.80 of the stored ones', and the hold does not separate the added excitation from that scaling.
- **The cause stays INFERRED.** The paired change removes the stop in every judged set; how the weak excitation produces the refusals along M8.20.1's draw is not tested.
- **MIT's read.** It applies M8.20.1's admission and (R1)'s centre tests to the forward read along directions of its own, re-scores nothing, and leaves M8.20.1's verdict untouched: `R4` stays NOT QUALIFIED.

## What follows

§ 4 for this reading: "Paper 3 can then report C3's triple at `N = 32` by the forward read along these directions, beside M8.20.1's stop, and weak excitation of the forward-decaying triple as a contributor to the refusals the paired draw resolves: INFERRED from this read, set by set beside the forward read along M8.20.1's draw, and not separated from the normalization's scaling (§ 5). A hold does not need the record's own set judged. M8.20.1's verdict is untouched." The refusals the paired draw resolves are in sets 0, 1, 2, 4, 5 and 6. What comes next is not registered here.

## Every fit

The count is the gated slow eigenvalues, right and left of the imaginary axis. Each set's file holds the fits' eigenvalues and fractions; the forward read along M8.20.1's draw is the C3 read's `set_fwd_1.json` for set 0 and the two-way read's `set_d.json` for sets 1 to 7.

| Set | Directions | Fit | Rank | Count | Admitted | Why not |
|---|---|---|---|---|---|---|
| the reproduction | the record's | all | 924 | 3, 3 | yes |  |
| the reproduction | the record's | first nine tenths | 925 | 3, 3 | no | the mirror, 1.39 `b_g` off |
| 0 | paired | all | 926 | 3, 3 | yes |  |
| 0 | paired | first nine tenths | 927 | 3, 3 | yes |  |
| 0 | M8.20.1's draw | all | 924 | 3, 3 | yes |  |
| 0 | M8.20.1's draw | first nine tenths | 925 | 3, 3 | no | the mirror, 1.39 `b_g` off |
| 1 | paired | all | 908 | 3, 3 | yes |  |
| 1 | paired | first nine tenths | 909 | 3, 3 | yes |  |
| 1 | M8.20.1's draw | all | 907 | 3, 3 | no | the mirror, 4.05 `b_g` off |
| 1 | M8.20.1's draw | first nine tenths | 908 | 3, 3 | no | the mirror, 3.32 `b_g` off |
| 2 | paired | all | 902 | 3, 3 | yes |  |
| 2 | paired | first nine tenths | 903 | 3, 3 | yes |  |
| 2 | M8.20.1's draw | all | 902 | 3, 2 | no | the count, 5 against 6 |
| 2 | M8.20.1's draw | first nine tenths | 903 | 3, 2 | no | the count, 5 against 6 |
| 3 | paired | all | 920 | 3, 3 | yes |  |
| 3 | paired | first nine tenths | 918 | 3, 3 | yes |  |
| 3 | M8.20.1's draw | all | 918 | 3, 3 | yes |  |
| 3 | M8.20.1's draw | first nine tenths | 917 | 3, 3 | yes |  |
| 4 | paired | all | 911 | 3, 3 | yes |  |
| 4 | paired | first nine tenths | 911 | 3, 3 | yes |  |
| 4 | M8.20.1's draw | all | 912 | 3, 2 | no | the count, 5 against 6 |
| 4 | M8.20.1's draw | first nine tenths | 912 | 3, 2 | no | the count, 5 against 6 |
| 5 | paired | all | 904 | 3, 3 | yes |  |
| 5 | paired | first nine tenths | 903 | 3, 3 | yes |  |
| 5 | M8.20.1's draw | all | 905 | 3, 3 | no | the mirror, 1.36 `b_g` off |
| 5 | M8.20.1's draw | first nine tenths | 903 | 3, 3 | yes |  |
| 6 | paired | all | 923 | 3, 3 | yes |  |
| 6 | paired | first nine tenths | 922 | 3, 3 | yes |  |
| 6 | M8.20.1's draw | all | 923 | 3, 3 | no | the mirror, 1.03 `b_g` off |
| 6 | M8.20.1's draw | first nine tenths | 922 | 3, 3 | yes |  |
| 7 | paired | all | 900 | 3, 3 | yes |  |
| 7 | paired | first nine tenths | 901 | 3, 3 | yes |  |
| 7 | M8.20.1's draw | all | 900 | 3, 3 | yes |  |
| 7 | M8.20.1's draw | first nine tenths | 901 | 3, 3 | yes |  |
