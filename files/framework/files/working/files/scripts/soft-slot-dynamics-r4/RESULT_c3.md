# R4's stop at C3, read at the member: the result

**Status (2026-12-15):** run once, `out/run_20261214T184437Z/`, from 2026-12-14T18:44:47Z to the assembly at 2026-12-15T04:01:15Z. The scripts were `c3_read.py` and `c3_jacobian.py` at their frozen SHA-256s (`b27c687e…`, `cbf69914…`), under `DESIGN_c3_v3.md` (`3ef97c1a…`). The MIT checkout was `7a1ef221`, clean, with every file the scripts read at its pin. Graded as `DESIGN_c3_v3.md` § 4 registered it, by `c3_read.py --assemble`; the terms, the reading and what § 4 reports in every case are in `reading.json`.

## The registered outcome

**No reading: the backward read at `h₀` is neither a swap nor no swap.** The forward ladder falls and the reversed-order fit shows no swap, but read backward, neither half is spread against the other. No row of § 4's table takes that, so the read is reported as it falls.

| Term | All observations | First nine tenths | Value |
|---|---|---|---|
| R0: the record at `h₀`, the six matched | rank 924, the record's 924; the six within 0 `b_g` | rank 925, the record's 925; within 0 `b_g` | passed, bit for bit |
| R0: the record's pattern | 7,396 | 9,304 | held |
| The forward ladder: the forward-decaying half at `h₀/8` against `h₀` | 1/78 | 1/132 | falls |
| The backward read at `h₀` | 2.3 | 6.5 | neither |
| The reversed-order fit at `h₀` | 4,680 | 730 | no swap |

In the rows of the pattern, the backward read and the reversed-order fit, each figure is the forward-decaying half's range over the forward-growing half's; the line is 100 either way. R1 passed: run forward over the window at `h₀` and back, the first direction's `+δ` run returned within 6.2 × 10⁻¹⁴ of `|(q, p)|`, against 10⁻¹⁰.

**The controls.** Every set passed: control 1 at most 1.3 × 10⁻¹⁵, against 10⁻¹¹, and control 7 at most 3.4 × 10⁻¹⁴, against 10⁻¹⁰. No run stopped past C-bar, every run finished, and no set was excluded. All 24 fits count, six slow eigenvalues passing the gates with three on each side. The forward read's refit at `h₀` fails its admission against the targets, as the record's refit does; § 4 counts it, and R0 matched it bit for bit. The other 23 fits are admitted.

**§ 2's three questions, in the registered terms:**
1. **The step.** The forward-decaying half's range falls with the step: at `h₀/8` it is 1/78 of its range at `h₀` on all the observations and 1/132 on the first nine tenths, against the line of 1/8.
2. **The half.** Read backward, neither half is spread against the other. The forward-decaying half's range is the larger, by 2.3 and 6.5 times, against the line of 100.
3. **The fit's direction.** Fitted last observation to first, the forward-decaying half still carries the spread: no swap.

**The run.** Step 1 took 29 minutes in each job, the four at once, against 16 alone. The runs took 69 minutes at `h₀` and 8.3 hours at `h₀/8`. The Jacobian, after the forward job at `h₀/8`, ended at 2026-12-15T04:00:50Z. In all, 9 h 16 min, against the design's 8 to 9 hours (INFERRED there).

## What the reads show

Read after the run. Nothing here changes the outcome. Every figure is from the run's outputs (DERIVED).

1. **The forward fall is uneven.** The forward-decaying half's range, in `b_g`:

| Fit | `h₀` | `h₀/2` | `h₀/4` | `h₀/8` |
|---|---|---|---|---|
| All | 0.664 | 0.300 | 0.287 | 8.6 × 10⁻³ |
| First nine tenths | 1.468 | 0.127 | 0.175 | 0.011 |

   Halving by halving it falls 2.2, 1.05 and 33.5 times on all the observations, and 11.5, 0.73 and 15.8 on the first nine tenths: the middle halving leaves it flat in one fit and raises it in the other. At `N = 16` the single halvings ranged 2.2 to 6.8 (§ 1). Over the three halvings it falls 78 and 132 times, against 29 to 66 at `N = 16` and 64 for a fall as `h²`. The 100-times pattern holds at every step: the forward-decaying half's range is 2,900 to 44,000 times the forward-growing half's forward, and 730 to 340,000 times in reverse order. The forward-growing half's range falls too, 40 and 117 times from `h₀` to `h₀/8`.

2. **Read backward, the triple barely spreads, and both halves fall about as the square of the step.** The ranges, in `b_g`:

| Fit, half | `−h₀` | `−h₀/2` | `−h₀/4` | `−h₀/8` |
|---|---|---|---|---|
| All, forward-growing | 1.5 × 10⁻³ | 3.7 × 10⁻⁴ | 9.4 × 10⁻⁵ | 2.1 × 10⁻⁵ |
| All, forward-decaying | 3.5 × 10⁻³ | 9.8 × 10⁻⁴ | 2.4 × 10⁻⁴ | 5.2 × 10⁻⁵ |
| First nine tenths, forward-growing | 1.0 × 10⁻³ | 3.8 × 10⁻⁴ | 9.7 × 10⁻⁵ | 2.6 × 10⁻⁵ |
| First nine tenths, forward-decaying | 6.8 × 10⁻³ | 1.7 × 10⁻³ | 4.6 × 10⁻⁴ | 1.2 × 10⁻⁴ |

   At `−h₀` the forward-decaying half's range is 189 and 217 times below the forward read's. Each halving divides each half's range by 2.7 to 4.6, and the three together by 40 to 73; a fall as `h²` gives 4 and 64. In all eight backward fits the forward-decaying half's range stays the larger, by 2.3 to 6.5 times: the lean does not reverse, where the synthetic drift's did (`RESULT.md`).

3. **On all the observations, the read's centre sits where the Jacobian's does at the read's measured rotation.** At `h₀`, the six's centre, the mean of their `|Re|`, lies 0.439 `b_g` above the stored centre; the Jacobian at the read's measured rotation puts it 0.444 above, 0.005 `b_g` away. At `h₀/8` the read's lies 0.008 above and the Jacobian's 0.007. On the first nine tenths at `h₀` the read's lies 0.79 above, 0.34 from the Jacobian's. Backward, it lies 0.54 above at `−h₀` and 0.008 at `−h₀/8`, divided by 4.0 at each halving.

4. **At `N = 32`, as at `N = 16`, the step's map at the start holds the triple tight.** The Jacobian resolved the six at `h₀` and `h₀/8` in all three frames. Its check against central differences passed at 2.2 × 10⁻¹² and 5.7 × 10⁻¹² of its largest entry, against 10⁻⁶, and none of the six's imaginary parts reached 10 `U`. Its halves' ranges are at most 2.7 × 10⁻⁷ `b_g`, and its largest `|Im|` 8.4 × 10⁻⁹ `b_g`. The read's fit at `h₀` spreads its forward-decaying half by 0.664 and 1.468 `b_g`. So the spread is absent from the one-step spectrum at the start and present in the forward trajectory's fit, at `N = 32` as at `N = 16`; the backward trajectory's fit holds both halves within 0.007 `b_g`. The Jacobian's six follow, with the ranges, the largest `|Im|` and the centre less the stored in `b_g`; the rotation and `U` are in the exponents' own units, not divided by `b_g`:

| Step | Frame | Rotation | `U`, not in `b_g` | Forward-growing half | Forward-decaying half | Largest `\|Im\|` | Centre less the stored |
|---|---|---|---|---|---|---|---|
| `h₀` | the one step's | 7.070339 | 1.5 × 10⁻⁹ | 5.8 × 10⁻⁹ | 1.0 × 10⁻⁸ | 1.1 × 10⁻⁹ | −9.5501 |
| `h₀` | the continuum's | 7.071068 | 5.4 × 10⁻¹⁰ | 2.0 × 10⁻⁸ | 2.5 × 10⁻⁸ | 0 | −0.1273 |
| `h₀` | the read's measured | 7.071116 | 3.5 × 10⁻¹⁰ | 2.5 × 10⁻⁸ | 3.5 × 10⁻⁸ | 0 | +0.4443 |
| `h₀/8` | the one step's | 7.071056 | 3.5 × 10⁻¹⁰ | 1.0 × 10⁻⁷ | 4.6 × 10⁻⁸ | 0 | −0.1381 |
| `h₀/8` | the continuum's | 7.071068 | 1.7 × 10⁻¹⁰ | 1.6 × 10⁻⁷ | 1.1 × 10⁻⁷ | 0 | −0.0019 |
| `h₀/8` | the read's measured | 7.071069 | 2.5 × 10⁻¹⁰ | 2.6 × 10⁻⁷ | 2.7 × 10⁻⁷ | 8.4 × 10⁻⁹ | +0.0069 |

## Limits

- **One set of directions, the record's,** as § 5 says.
- **The ladder stops at `h₀/8`.** Its middle halving did not fall. Whether the fall goes on below `h₀/8` is not tested.
- **The table's rows need a spread in the backward read.** Read backward, the triple here carries none at the 100-times line, so no row applies. The rehearsal at `N = 16` gave the same before the run (`tools/dev_c3/rehearsal_n16/`, development output), and the frozen design ran as it stood.
- **The Jacobian is local,** at the start of the runs.

## What follows

§ 4 registers no next step for an outcome outside its rows. The terms stand as they fell: the forward ladder falls by § 4's line, the reversed-order fit at `h₀` shows no swap, and the backward read at `h₀` shows no spread. What comes next is not registered here.

## Every fit

Ranges and the mirror (`readcore.measures`) in `b_g`; the ratio is the forward-decaying half's range over the forward-growing half's. Each set's file holds the fits' eigenvalues and fractions.

| Step | Read | Observations | Rank | Admitted | Forward-growing half | Forward-decaying half | Ratio | Mirror |
|---|---|---|---|---|---|---|---|---|
| `h₀` | forward | all | 924 | yes | 9.0 × 10⁻⁵ | 0.664 | 7,396 | 0.478 |
| `h₀` | forward | first nine tenths | 925 | no | 1.6 × 10⁻⁴ | 1.468 | 9,304 | 1.395 |
| `h₀` | reversed order | all | 924 | yes | 1.3 × 10⁻⁴ | 0.611 | 4,680 | 0.443 |
| `h₀` | reversed order | first nine tenths | 925 | yes | 1.6 × 10⁻⁴ | 0.114 | 730 | 0.212 |
| `−h₀` | backward | all | 990 | yes | 1.5 × 10⁻³ | 3.5 × 10⁻³ | 2.3 | 2.4 × 10⁻³ |
| `−h₀` | backward | first nine tenths | 970 | yes | 1.0 × 10⁻³ | 6.8 × 10⁻³ | 6.5 | 4.0 × 10⁻³ |
| `h₀/2` | forward | all | 853 | yes | 8.3 × 10⁻⁶ | 0.300 | 36,057 | 0.216 |
| `h₀/2` | forward | first nine tenths | 846 | yes | 4.4 × 10⁻⁵ | 0.127 | 2,921 | 0.120 |
| `h₀/2` | reversed order | all | 853 | yes | 8.1 × 10⁻⁵ | 0.196 | 2,406 | 0.200 |
| `h₀/2` | reversed order | first nine tenths | 846 | yes | 4.1 × 10⁻⁵ | 0.212 | 5,172 | 0.113 |
| `−h₀/2` | backward | all | 904 | yes | 3.7 × 10⁻⁴ | 9.8 × 10⁻⁴ | 2.7 | 5.9 × 10⁻⁴ |
| `−h₀/2` | backward | first nine tenths | 883 | yes | 3.8 × 10⁻⁴ | 1.7 × 10⁻³ | 4.5 | 1.0 × 10⁻³ |
| `h₀/4` | forward | all | 804 | yes | 6.5 × 10⁻⁶ | 0.287 | 44,258 | 0.250 |
| `h₀/4` | forward | first nine tenths | 800 | yes | 1.2 × 10⁻⁵ | 0.175 | 14,397 | 0.169 |
| `h₀/4` | reversed order | all | 804 | yes | 7.2 × 10⁻⁷ | 0.241 | 335,733 | 0.207 |
| `h₀/4` | reversed order | first nine tenths | 800 | yes | 1.5 × 10⁻⁵ | 0.056 | 3,755 | 0.070 |
| `−h₀/4` | backward | all | 844 | yes | 9.4 × 10⁻⁵ | 2.4 × 10⁻⁴ | 2.6 | 1.2 × 10⁻⁴ |
| `−h₀/4` | backward | first nine tenths | 822 | yes | 9.7 × 10⁻⁵ | 4.6 × 10⁻⁴ | 4.7 | 2.5 × 10⁻⁴ |
| `h₀/8` | forward | all | 780 | yes | 2.3 × 10⁻⁶ | 8.6 × 10⁻³ | 3,803 | 9.1 × 10⁻³ |
| `h₀/8` | forward | first nine tenths | 774 | yes | 1.4 × 10⁻⁶ | 0.011 | 8,226 | 0.011 |
| `h₀/8` | reversed order | all | 780 | yes | 2.9 × 10⁻⁶ | 0.026 | 9,092 | 0.018 |
| `h₀/8` | reversed order | first nine tenths | 774 | yes | 2.2 × 10⁻⁶ | 4.7 × 10⁻³ | 2,126 | 3.0 × 10⁻³ |
| `−h₀/8` | backward | all | 806 | yes | 2.1 × 10⁻⁵ | 5.2 × 10⁻⁵ | 2.5 | 1.7 × 10⁻⁵ |
| `−h₀/8` | backward | first nine tenths | 792 | yes | 2.6 × 10⁻⁵ | 1.2 × 10⁻⁴ | 4.5 | 6.6 × 10⁻⁵ |
