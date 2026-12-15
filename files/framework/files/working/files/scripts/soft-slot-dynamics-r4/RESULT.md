# R4 halves: the result

**Status (2026-12-14):** run once, `out/run_20261214T152302Z/`, 15:23:02Z to 15:48:20Z. The script was `r4_halves.py` at its frozen SHA-256 `e8c1fe55…`, under `DESIGN_v4.md` (`8dfbb06c…`). The MIT checkout was `7a1ef221`, clean, with every file it reads at its pin. Graded as `DESIGN_v4.md` § 3 registered it; the grading is in `results.json`, under `analysis`.

## The registered verdict

**H is not supported: the drift does not make the pattern at the chain's sizes.** P1 holds and P2 fails.

| Prediction | Verdict | Seeds that count |
|---|---|---|
| P1, the exact flow | holds | 4 forward, 4 backward, 3 in reverse order; every fit within 10⁻² `b_g`, the largest range 6.3 × 10⁻⁴ `b_g` |
| P2, the drift, forward | fails | 4 at `η₀/10`, 4 at `η₀`; none at `10 η₀`, untested there |
| P3, the drift, backward | fails | 4 at `η₀/10`, 4 at `η₀`; none at `10 η₀` |
| P4, reverse order, at `η₀` | fails | 2 (seeds 1 and 3) |
| P5, the size, at `η₀` | holds | 4; median 0.315 `b_g`, within a factor of ten of 1.468 |

`η₀` is tested for P2 to P5, so the verdict is not inconclusive. The backward check passed in every sector: the difference fell by 4.000 when `η` halved, and at `5 η₀` stood 2.1 × 10⁵ to 4.6 × 10⁵ times above the floor. The drift's backward reads were therefore read.

## What the reads show

Read after the run. Nothing here changes the verdict.

1. **The spread lands on the half H names, but not by the margin the registration requires.** Forward, the forward-decaying half's range is 5.9 to 180 times the forward-growing half's at `η₀/10`, and 6.2 to 178 times at `η₀`. No drift fit at any seed clears 100 in both fits. Backward, the forward-growing half's range is 7.1 to 58 times the other's at `η₀/10`, and 7.3 to 63 times at `η₀`: the lean reverses. In reverse order at `η₀`, at seeds 1 and 3, the forward-decaying half's range stays the larger, 3.6 to 48 times. The record's ratios are 7,396 on all the observations and 9,304 on the first nine tenths. Those come from the script's own half measure applied to the record's `fits_1.json`, which reproduces the record's spreads of 0.664 and 1.468 `b_g`.
2. **The difference from the record is in the growing half.** The decaying half's range is of the record's order (P5). The growing half's is not:
   - At `η₀` it is 1.9 × 10⁻³ to 3.3 × 10⁻² `b_g`.
   - At `η₀/10` it is 1.6 × 10⁻⁴ to 3.5 × 10⁻³ `b_g`.
   - The record's is 9.0 × 10⁻⁵ and 1.6 × 10⁻⁴ `b_g`.
   - The exact flow's, forward, is 6.3 × 10⁻⁶ to 1.6 × 10⁻⁵ `b_g`.

   On all the observations, both halves' ranges grow 9.6 to 10.8 times from `η₀/10` to `η₀`, at every seed, so their ratio changes little between these two sizes. Neither reproduces the record's ratio. Whatever spread `R4`'s decaying half left its growing half within 2 × 10⁻⁴ `b_g`, which Tier 1's drift at `η₀` does not do.
3. **The exact flow mostly leans the same way, within P1's tolerance.** Forward, its decaying half's range is the larger in seven of its eight fits, up to 53 times its growing half's, at 6.3 × 10⁻⁴ `b_g` and below. Backward, the lean reverses in all eight.
4. **At `10 η₀` no seed counts.** The six hold in both fits only in seed 4's backward read, whose forward read does not hold them. At seed 1, for example, the read admits seven and eight slow eigenvalues, the extra ones near zero. The design allowed for this: at `N = 16` no seed held six at 10⁻⁴.

## Limits

The verdict is on Tier 1's drift, at C3's stored groups at `N = 32`. The sizes 4, 6 and 8 are carried by the rule in `IMPLEMENTATION.md`, item 2, which is INFERRED. A drift of another form is not tested. One synthetic system and four direction seeds. Other sector assignments and drift realizations were not tested. In reverse order the read's mode-fraction gate reads the window's end, where the forward-decaying modes are weakest; it dropped one of them in the full fits of the drift's seeds 2 and 4 and the exact flow's seed 4, so P4 counted two seeds at `η₀` and P1's reverse order three.

## What follows, by the registration

The next step is a read of C3 itself at `ε = 2`, `N = 32`, with a ladder and a backward read, on MIT's side. Under OpenWave's development rule, that point could then never be registered in a successor, and `R4` is closed for the arm in any case.
