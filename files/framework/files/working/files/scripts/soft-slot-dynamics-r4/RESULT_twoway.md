# R4's stop at C3: the two-way read along fresh directions, the result

**Status (2026-12-15):** run once, `out/twoway_20261215T161409Z/`, from 2026-12-15T16:14:09Z to the assembly at 2026-12-15T21:32:34Z. The script was `twoway_read.py` at its frozen SHA-256 (`eaf386ff…`), calling the C3 read's `c3_read.py` (`b27c687e…`) unchanged, under `DESIGN_twoway_v3.md` (`1d8e6c0f…`). The MIT checkout was main's `2eb8c823`, clean, its three code folders' trees the pin's, `7a1ef221`. Graded as `DESIGN_twoway_v3.md` § 4 registered it, by `twoway_read.py --assemble`; the terms, the reading and what § 4 reports in every case are in `reading.json`.

## The registered outcome

**The two-way read stops.** It admits C3's triple, its centre agreeing, in five of the seven judged sets; in sets 2 and 4 its six are not formed. By § 4, Paper 3 cannot report the triple by the two-way read, and the cause of `R4`'s stop stays OPEN.

| Term | Value |
|---|---|
| The reproduction: the record's set's four fits against the C3 read's | ranks 924, 925, 990, 970, the C3 read's; every spectrum bit for bit; passed |
| The round trip, set 1's first direction | 4.9 × 10⁻¹⁴ of `\|(q, p)\|`, against 10⁻¹⁰; passed |
| Sets judged | 7 of 7 |
| The two-way read admits, its centre agreeing | 5 of 7: sets 1, 3, 5, 6 and 7 |
| The forward read admits | 2 of 7: sets 3 and 7 |
| The backward read admits | 5 of 7: sets 1, 3, 5, 6 and 7 |
| The record's pattern, in the forward read | 5 of 7 |

**Which gate refused the two-way read,** where § 4 says the next design starts. In sets 2 and 4, three of the four fits hold five slow eigenvalues passing the gates, not six: both forward fits, and the backward fit on all the observations. Each holds a sixth inside the slow circle, on the forward-decaying side, whose fitted fraction at `t = 0` is below 10⁻³: the fraction gate, which § 5 registered ("An eigenvalue whose fitted fraction there is below 10⁻³ does not count toward that fit's required six"). The six are then not formed in either fit of either set. The sixth, its `|Re|` less the stored centre:

| Set | Read | Fit | `\|Re\|` less the stored centre, `b_g` | Fraction at `t = 0` |
|---|---|---|---|---|
| 2 | forward | all | 175 | 1.3 × 10⁻⁴ |
| 2 | forward | first nine tenths | 64.6 | 1.3 × 10⁻⁴ |
| 2 | backward | all | 0.768 | 2.0 × 10⁻⁴ |
| 4 | forward | all | 32.4 | 5.8 × 10⁻⁴ |
| 4 | forward | first nine tenths | 20.0 | 7.3 × 10⁻⁴ |
| 4 | backward | all | 0.579 | 7.1 × 10⁻⁴ |

The backward fits on the first nine tenths hold six in both sets, their forward-decaying half's smallest fraction 4.1 × 10⁻³ and 1.2 × 10⁻³.

**The controls.** Every set passed in both reads: control 1 at most 1.3 × 10⁻¹⁵, against 10⁻¹¹, and control 7 at most 1.8 × 10⁻¹⁴, against 10⁻¹⁰. No run stopped past C-bar, every run finished, and no set was excluded. Within a set the two reads' measured rotations differ by at most 1.5 × 10⁻¹². Each fresh set's `h₀` is the record's within 5 × 10⁻¹², and every set ran 6,256 steps.

**§ 2's two questions, in the registered terms:**
1. **The two-way read** admits the triple, its centre agreeing, in sets 1, 3, 5, 6 and 7, and is not formed in sets 2 and 4: it does not hold.
2. **The forward read** fails its admission in five sets, 1, 2, 4, 5 and 6, and admits in sets 3 and 7. In sets 1, 5 and 6 it is refused as along the record's directions, its eigenvalues right of the imaginary axis not mirrored on the left within `b_g`, 1.03 to 4.05 `b_g` off; in sets 2 and 4 by the count, five slow eigenvalues against six.

The backward read admits in the five sets where the two-way read does; in sets 2 and 4 its fit on all the observations holds five.

**The run.** Step 1 took 29 minutes in each job, the four at once. Each read's runs took 64 to 70 minutes, the round trip 21. The jobs ended from 21:16 to 21:32, and the assembly followed: 5 h 18 min in all, against the design's 5.5 hours (INFERRED there). Each job's resident memory peaked at 1,090 to 1,245 MiB, sampled every ten minutes (`out/twoway_20261215T161409Z.memory.txt`). No job stopped early.

## What the reads show

Read after the run. Nothing here changes the outcome. Every figure is from the run's outputs (DERIVED).

1. **Wherever the two-way six formed, it admitted and its centre agreed.** In sets 1, 3, 5, 6 and 7 its centre lies 0.538 to 0.542 `b_g` above the stored centre, and its change on the first nine tenths is at most 3.9 × 10⁻³ `b_g`, against `B` = 1.941 `b_g` and its tenth. The backward read's centre lies within 4.8 × 10⁻⁴ `b_g` of the two-way read's in each of these sets. Where the forward read admits, in sets 3 and 7, its centre lies 0.659 and 0.649 above, its change on the first nine tenths 0.069 and 0.053, and it agrees too.

2. **The sixth sits apart from its fit's other forward-decaying modes in the forward fits, and beside them in the backward fits.** In the forward fits its `|Re|` lies 20.0 to 174.9 `b_g` above the stored centre, 19.5 to 174.3 `b_g` from the fit's two gated forward-decaying eigenvalues; in the backward fits on all the observations, 0.58 and 0.77 `b_g` above it, within 0.23 `b_g` of them.

3. **The forward-decaying half's fractions at `t = 0`,** the smallest of each fit's gated forward-decaying eigenvalues; the sixth below the gate is not among them, and "five" marks a fit holding five:

| Set | Forward, all | Forward, first nine tenths | Backward, all | Backward, first nine tenths |
|---|---|---|---|---|
| the record's | 0.019 | 9.6 × 10⁻³ | 0.015 | 0.012 |
| 1 | 1.9 × 10⁻³ | 2.1 × 10⁻³ | 1.7 × 10⁻³ | 0.038 |
| 2 | 0.085, five | 0.043, five | 0.061, five | 4.1 × 10⁻³ |
| 3 | 0.011 | 0.011 | 0.013 | 0.018 |
| 4 | 9.7 × 10⁻³, five | 0.046, five | 7.9 × 10⁻³, five | 1.2 × 10⁻³ |
| 5 | 0.011 | 0.015 | 0.039 | 0.032 |
| 6 | 8.4 × 10⁻³ | 0.010 | 0.017 | 0.019 |
| 7 | 0.031 | 0.011 | 0.017 | 0.019 |

   Where the six formed, in every fit of the record's set and sets 1, 3, 5, 6 and 7, the smallest of them is 1.7 × 10⁻³, in set 1's backward fit on all the observations. Along the record's directions § 1 gave 0.0096 to 0.050 forward.

4. **The excitation's third singular value is smallest in sets 4 and 2, by a narrow margin.** `member.excitation`'s three singular values on the triple's eigenvectors, as the record reports them; a group is spanned when all three are nonzero. Every direction's share in the targets' eigenspaces is 0.490 to 0.499, an even split being 0.5.

| Set | First | Second | Third |
|---|---|---|---|
| the record's | 0.1609 | 0.1148 | 0.0740 |
| 1 | 0.1531 | 0.1201 | 0.0312 |
| 2 | 0.2117 | 0.0934 | 0.0226 |
| 3 | 0.1628 | 0.1207 | 0.0668 |
| 4 | 0.1761 | 0.0995 | 0.0169 |
| 5 | 0.1543 | 0.0913 | 0.0231 |
| 6 | 0.1486 | 0.1193 | 0.0787 |
| 7 | 0.1824 | 0.0658 | 0.0242 |

   The two sets where the six did not form hold the two smallest third values, 0.0169 and 0.0226; set 5's, 0.0231, is 2 per cent above set 2's, and its six formed. Found after the run in seven sets, this is an association, not a tested cause.

## Limits

- **One point, one step, seven sets,** as § 5 says: C3 at `ε = 2`, `N = 32`, at `h₀`.
- **The fraction gate at `t = 0` is readcore's,** applied in each fit to its own modes, as § 5 registered.
- **Why the sixth falls below the gate in sets 2 and 4 is not tested,** nor whether it is the triple's third mode, fitted weakly (OPEN).
- **MIT's read.** It applies M8.20.1's admission to six eigenvalues from two fits, re-scores nothing, and leaves M8.20.1's verdict untouched: `R4` stays NOT QUALIFIED.

## What follows

§ 4 for this reading: "Paper 3 cannot then report the triple by it, and the cause of `R4`'s stop stays OPEN. Which gate or test refused the two-way read, in which set and fit, is where the next design starts." The gate is the fraction gate at `t = 0`, through the count of six, in sets 2 and 4: in both forward fits and in the backward fit on all the observations. What comes next is not registered here.

## Every fit

The count is the slow eigenvalues passing the gates, right and left of the imaginary axis; for the two-way read, whether its six are formed. Each set's file holds the fits' eigenvalues and fractions.

| Set | Read | Fit | Rank | Count | Admitted | Why not |
|---|---|---|---|---|---|---|
| the record's | forward | all | 924 | 3, 3 | yes |  |
| the record's | forward | first nine tenths | 925 | 3, 3 | no | the mirror, 1.39 `b_g` off |
| the record's | backward | all | 990 | 3, 3 | yes |  |
| the record's | backward | first nine tenths | 970 | 3, 3 | yes |  |
| the record's | two-way | all | | formed | yes |  |
| the record's | two-way | first nine tenths | | formed | yes |  |
| 1 | forward | all | 907 | 3, 3 | no | the mirror, 4.05 `b_g` off |
| 1 | forward | first nine tenths | 908 | 3, 3 | no | the mirror, 3.32 `b_g` off |
| 1 | backward | all | 983 | 3, 3 | yes |  |
| 1 | backward | first nine tenths | 964 | 3, 3 | yes |  |
| 1 | two-way | all | | formed | yes |  |
| 1 | two-way | first nine tenths | | formed | yes |  |
| 2 | forward | all | 902 | 3, 2 | no | the count, 5 against 6 |
| 2 | forward | first nine tenths | 903 | 3, 2 | no | the count, 5 against 6 |
| 2 | backward | all | 981 | 2, 3 | no | the count, 5 against 6 |
| 2 | backward | first nine tenths | 961 | 3, 3 | yes |  |
| 2 | two-way | all | | not formed | no | neither fit holds six |
| 2 | two-way | first nine tenths | | not formed | no | the forward fit does not hold six |
| 3 | forward | all | 918 | 3, 3 | yes |  |
| 3 | forward | first nine tenths | 917 | 3, 3 | yes |  |
| 3 | backward | all | 978 | 3, 3 | yes |  |
| 3 | backward | first nine tenths | 958 | 3, 3 | yes |  |
| 3 | two-way | all | | formed | yes |  |
| 3 | two-way | first nine tenths | | formed | yes |  |
| 4 | forward | all | 912 | 3, 2 | no | the count, 5 against 6 |
| 4 | forward | first nine tenths | 912 | 3, 2 | no | the count, 5 against 6 |
| 4 | backward | all | 986 | 2, 3 | no | the count, 5 against 6 |
| 4 | backward | first nine tenths | 964 | 3, 3 | yes |  |
| 4 | two-way | all | | not formed | no | neither fit holds six |
| 4 | two-way | first nine tenths | | not formed | no | the forward fit does not hold six |
| 5 | forward | all | 905 | 3, 3 | no | the mirror, 1.36 `b_g` off |
| 5 | forward | first nine tenths | 903 | 3, 3 | yes |  |
| 5 | backward | all | 987 | 3, 3 | yes |  |
| 5 | backward | first nine tenths | 968 | 3, 3 | yes |  |
| 5 | two-way | all | | formed | yes |  |
| 5 | two-way | first nine tenths | | formed | yes |  |
| 6 | forward | all | 923 | 3, 3 | no | the mirror, 1.03 `b_g` off |
| 6 | forward | first nine tenths | 922 | 3, 3 | yes |  |
| 6 | backward | all | 982 | 3, 3 | yes |  |
| 6 | backward | first nine tenths | 963 | 3, 3 | yes |  |
| 6 | two-way | all | | formed | yes |  |
| 6 | two-way | first nine tenths | | formed | yes |  |
| 7 | forward | all | 900 | 3, 3 | yes |  |
| 7 | forward | first nine tenths | 901 | 3, 3 | yes |  |
| 7 | backward | all | 984 | 3, 3 | yes |  |
| 7 | backward | first nine tenths | 962 | 3, 3 | yes |  |
| 7 | two-way | all | | formed | yes |  |
| 7 | two-way | first nine tenths | | formed | yes |  |
