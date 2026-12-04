# M8.20.1: C3's triple through the read's stages, on synthetic systems

Purely synthetic: no member was continued or evolved, and C3's stored operator was not stepped. The read is M8.20's `member.py` and `readcore.py` at the pin, imported unchanged from [`m8-20/`](/files/tools/files/openwave/files/m8-20/). The candidate class line is a copy of `readcore.py` with the axis line at `b_g` and its three messages changed, fixed at 2026-12-04T15:51:21Z before any of this ran: rule (a) in the code and the log. The script calls this work Tier 1, the synthetic part, before any read of C3 itself. The script and its outputs are in this folder (§ 5), and the log is M8.20.1's [`DEVLOG.md`](/files/tools/files/openwave/files/m8-20-1/DEVLOG.md). Numbers are in `b_g` unless marked: the tolerance M8.20's terms register for a group's value, a thousandth of its leading order, `b_g = 10⁻³ |L_g|`. "Off the axis" is the largest `|Im|` among the triple's six eigenvalues (the class test's quantity, the one M8.20's record keeps), "spread" the largest range of their real parts on one side, "mirror" the mirror test's value.

## In short

1. **The step alone cannot split the triple if it keeps the octahedral symmetry.** At every step from `h₀` to `h₀/32`, at both amplitudes, the equivariant splitting moved the triple along the real axis (4.77 at `h₀`, `ε = 2`, near fourfold less per halving below `h₀/2`) and left it on the axis at rounding (off it at most 8.4 × 10⁻⁵, spread at most 4.2 × 10⁻⁴). A splitting that breaks the symmetry split it into a quartet and a pair, mirrored, falling as `h²`. Schur's lemma, by which every map that keeps the symmetry acts as one matrix on each sector's multiplicity space (§ 1), holds in the read.
2. **The fit splits it when the linearization varies in time.** An equivariant drift, fitted from directions that do not respect the symmetry, put the triple off the axis linearly in the drift's size: at `ε = 2`, 0.0096 in the median of four direction seeds (up to 0.039) at `η = 10⁻⁶` and 0.093 (up to 0.42) at `10⁻⁵`. The registered 0.133 lies inside that range near `η₀` = 7.3 × 10⁻⁶, the size the step's error sets by an INFERRED chain (§ 1). The same drift spreads the triple along the axis, by a multiple of its distance off it that depended strongly on the direction seed in these scans, hardly on the drift's size: at `ε = 2` about 1 at seed 1, 2.0 to 3.4 at seed 4, 115 to 124 at seed 2 and 1,370 to 2,420 at seed 3, at every size (at 0.25, 2.6 and 41). The ratio of the scans' medians is 7.9 to 12.5 (§ 2); the median of the 14 reads' own ratios, those with `|Im|` above 10⁻³, is 3.05. The mirror test sees the spread: at the 8 reads of item 4 its value was 0.77 to 1.15 times the spread.
3. **The cubic and the frame reach the registered order only far beyond their INFERRED sizes:** the cubic at 10⁴ `κ_m`, its split quartering at `δ/2` (ratios 3.98 to 4.01); the frame at a rotation error near 6 × 10⁻⁶, extrapolated linearly from its scan, a thousand times the chain's `dw₀`.
4. **The candidate line may not be enough on its own.** Of the 22 synthetic reads off the axis by 0.05 to 0.5, which include the contrast splitting and the cubic at 10⁴ `κ_m`, M8.20's line admitted 3 and the candidate 17. The five the candidate refused failed checks it leaves as they are: the mirror at `b_g` (3) or the floor's refit on rank (2). Of the 8 among them driven by the drift, the candidate admitted 4. If C3's real split is the drift's, its read at `h₀` may fail the mirror or the floor under the candidate as well, and the broken pair's arm would stop a successor at the same gate, as #771's adjudication ruled. M8.20's record cannot tell; a read of C3 at `h₀` can.
5. **(R3) backs the candidate at an imaginary group:** `T3_R4`'s double group planted as a quartet 0.5 off its axis was admitted by the candidate and refused by the Krein test.

## 1. What ran

**The systems.** At C3, `N = 16`, `ε` = 2 and 0.25, a linear Hamiltonian system carries every stored group, slow and fast, as the qualification's test 2 does, arranged on the octahedral group's isotypic sectors: each group of size 3 is one degree of freedom of the three-dimensional sector, each of size 2 one of the two-dimensional, each of size 1 one of the one-dimensional; three kernel chains sit with the triple's sector, the rest and the two weak directions in the one-dimensional one. Each sector is mixed by its own random symplectic map, so every map of the exact dynamics acts as one matrix on each sector's multiplicity space and the triple is degenerate exactly (Schur's lemma). The directions are drawn as test 2 draws them, blind to the sectors. Every added form is drawn in canonical coordinates with no part on the kernel's or the weak directions' degrees of freedom, so the kernel stays exact, as a member's continuous symmetries keep it.

**The stages,** alone, then together:

| Stage | What it adds | Sizes |
|---|---|---|
| exact | the flow, sampled every `h₀` | 4 direction seeds at `ε = 2`, 2 at 0.25 |
| step | a Strang splitting into two equivariant parts that do not commute, at `h₀/f`, observed every `h₀`; and a contrast split that breaks the symmetry | `f` = 1 to 32; each sized so the fast groups' median relative error at `h₀` is 9.1 × 10⁻⁵, the geometric middle of the terms' 3.6 × 10⁻⁵ to 2.3 × 10⁻⁴ |
| drift | the linearization varied in time, equivariantly, at the one-dimensional sector's frequencies, where a symmetric base state's oscillation lives | relative size `η` = 10⁻⁷ to 10⁻⁴ |
| frame | the perturbation turning faster than the carrier, so the demodulation is off | `dw` = 10⁻⁸ to 10⁻⁵ |
| cubic | an equivariant quartic on the triple's sector | 1 to 10⁴ `κ_m`, at `δ` and `δ/2` |
| together | all of them on the ladder, the drift and the frame scaled by `(h/h₀)²` | T1: the chain's sizes; T2: the largest drift and frame every `ε = 2` seed holds (10⁻⁵, 10⁻⁶); T3: T2 with the cubic at 10⁴ `κ_m` |
| planted | the triple split into a quartet and a pair by a term that breaks the symmetry | 0.5 and 2 off the axis |
| (R3)'s backstop | `T3_R4`'s double imaginary group as a quartet, on test 2's own system | 0.5 off its axis, and as stored |

**The chain** (INFERRED, orders of magnitude). Started at the continuum's state, a stepped member oscillates about the step's own relative equilibrium with relative amplitude about the step's error, `e` = 9.1 × 10⁻⁵, and its linearization moves with it through the cubic term, quadratic in the state, whose share of it is `ε/λ`: `η₀ = 2eε/λ`. The measured rotation is a least-squares slope through the carrier's phase, which wobbles by about `e` at the slowest frequency of the one-dimensional sector, `Ω`: `dw₀ = 12e/(ΩT²)` over the duration `T`. The cubic's scale is the carrier's own shift, `κ_m = ε/(2√λ)`.

| | `ε = 2` | `ε = 0.25` |
|---|---|---|
| observation step | 0.058143, the registered read's `h₀` | 0.094281, the free-field step, coarser than a member's `h₀` there |
| observations | 2,691 | 12,867 |
| `λ`, the member's `ω²`; `Ω` | 50.000; 7.974 | 48.250; 8.030 |
| the triple, `γ`; `b_g` | 0.019187; 1.988 × 10⁻⁵ | 0.0024733; 2.485 × 10⁻⁶ |
| `η₀`; `dw₀`; `κ_m` | 7.28 × 10⁻⁶; 5.6 × 10⁻⁹; 0.141 | 9.43 × 10⁻⁷; 9.2 × 10⁻¹¹; 0.0180 |

**Two runs.** Run 1 drew the added forms in the mixed coordinates, touching the kernel, and its step at `h₀` let in extra slow eigenvalues the registered read did not have; its step, drift, cubic and together reads are set aside. Run 2 drew them clear of the kernel and records which fit refused a read (the read's own, or the floor's refit on nine tenths of the data, on which member.read also refuses). The 34 reads and the cases that use none of those forms came out identical in both runs. Everything below is run 2.

## 2. Results

**Exact.** The triple held: off the axis at most 9.6 × 10⁻⁵ at `ε = 2` and 1.8 × 10⁻⁵ at 0.25; spread at most 3.3 × 10⁻³ (seed 3, whose directions spread the triple most at every stage).

**The step,** `ε = 2`, seed 1:

| Step | Equivariant: along the axis | Equivariant: off it | Contrast: off the axis | Contrast: spread | Contrast: mirror | Contrast under M8.20 / the candidate |
|---|---|---|---|---|---|---|
| `h₀` | 4.77 | 0 | 5.82 | 2.38 | 4.3 × 10⁻⁵ | refused / refused |
| `h₀/2` | 1.68 | 6.7 × 10⁻⁵ | 1.71 | 1.68 | 2.9 × 10⁻⁴ | refused / refused |
| `h₀/4` | 0.448 | 7.1 × 10⁻⁵ | 0.438 | 0.46 | 6.5 × 10⁻⁵ | refused / admitted |
| `h₀/8` | 0.114 | 0 | 0.110 | 0.117 | 3.8 × 10⁻⁴ | refused / admitted |
| `h₀/16` | 0.0286 | 0 | 0.0275 | 0.0295 | 4.1 × 10⁻⁴ | admitted / admitted |
| `h₀/32` | 0.00717 | 0 | 0.00687 | 0.00738 | 4.0 × 10⁻⁴ | admitted / admitted |

Every equivariant read was admitted under both rules (its distance along the axis is (R1)'s to judge, not the admission's). At `ε = 0.25` the equivariant step moved the triple 81.1, 4.73, 2.54, 0.720, 0.185 and 0.0466 along the axis and nothing beyond rounding off it; the contrast split it by 1,460 down to 0.145, refused by M8.20 at every step and admitted by the candidate at `h₀/16` and `h₀/32`.

**The scans,** `ε = 2`, four direction seeds:

| Stage, size | Held six | Off the axis, median (max) | Spread, median | Admitted, M8.20 / the candidate |
|---|---|---|---|---|
| drift 10⁻⁷ | 4 | 0.0012 (0.0039) | 0.013 | 4 / 4 |
| drift 10⁻⁶ | 4 | 0.0096 (0.039) | 0.12 | 3 / 3 |
| drift 10⁻⁵ | 4 | 0.093 (0.42) | 1.1 | 0 / 1 |
| drift 10⁻⁴ | 0 | | | 0 / 0 |
| frame 10⁻⁸ | 4 | 2.4 × 10⁻⁴ (3.3 × 10⁻⁴) | 0.0013 | 4 / 4 |
| frame 10⁻⁷ | 4 | 0.0026 (0.0036) | 0.015 | 4 / 4 |
| frame 10⁻⁶ | 4 | 0.023 (0.028) | 0.16 | 3 / 3 |
| frame 10⁻⁵ | 0 | | | 0 / 0 |
| cubic `κ_m` | 4 | 6.8 × 10⁻⁶ (5.8 × 10⁻⁵) | 3.2 × 10⁻⁴ | 4 / 4 |
| cubic 100 `κ_m` | 4 | 0.0017 (0.0029) | 0.021 | 3 / 3 |
| cubic 1000 `κ_m` | 4 | 0.017 (0.029) | 0.21 | 3 / 3 |
| cubic 10⁴ `κ_m` | 2 | 0.17 (0.19) | 60 | 0 / 1 |

The median grows about tenfold per decade of each; single seeds vary (seed 4 kept the cubic's split on the axis at every size and spread it along). Seed 3 was refused by the mirror at the drift's 10⁻⁶, the frame's 10⁻⁶ and the cubic's 100 and 1000 `κ_m` under both rules. Where a scan lost six slow eigenvalues, at either amplitude, the drift and the cubic added eigenvalues within 5 × 10⁻⁶ of zero (and the drift at 10⁻⁴, seed 3, one at 0.040), the frame eigenvalues 3 × 10⁻⁵ to 0.05 from it. At `δ/2` the cubic's split fell to 0.0733, 0.0378 and 0.0476 at seeds 1 to 3, and its spread by four as well where both reads held six.

At `ε = 0.25`, two seeds: the drift put the triple 0.014 (up to 0.024) off the axis at 10⁻⁷ and 0.14 (up to 0.24) at 10⁻⁶, spread 0.11 and 1.1, with M8.20 admitting 2 and 0 and the candidate 2 and 1; at 10⁻⁵ and 10⁻⁴ no read held six. The frame held six only to 10⁻⁷, off the axis by nothing there but spread 0.62. The cubic left the triple on the axis at every size (at most 4.7 × 10⁻⁶ off) and spread it 0.37 at 1000 `κ_m` and 2.1 at 10⁴, where no read was admitted.

**Together on the ladder,** `ε = 2`, off the axis; "rank" a slow count other than six, under both rules; † refused by M8.20's class line and admitted under the candidate:

| Step | T1, seed 1 | T1, seed 2 | T2, seed 1 | T2, seed 2 | T3, seed 1 | T3, seed 2 |
|---|---|---|---|---|---|---|
| `h₀` | 0.087, floor: rank | 0.016 | rank | rank | rank | rank |
| `h₀/2` | 0.031 | 0.0016 | 0.095 | 0.0033 | rank | 0.143 † |
| `h₀/4` | 0.0077 | 4.8 × 10⁻⁴ | 0.015 | 8.1 × 10⁻⁴ | 0.304 † | 0.163 † |
| `h₀/8` | 0.0026 | 1.4 × 10⁻⁴ | 0.0035 | 2.2 × 10⁻⁴ | 0.295 † | 0.154 † |
| `h₀/16` | 6.1 × 10⁻⁴ | 3.6 × 10⁻⁵ | 0.0010 | 6.0 × 10⁻⁵ | 0.294 † | 0.152 † |
| `h₀/32` | 2.1 × 10⁻⁴ | 7.9 × 10⁻⁶ | 2.8 × 10⁻⁴ | 1.4 × 10⁻⁵ | rank | 0.151 † |

T1 and T2 fall with the step because the model makes the drift and the frame the step's: that is the chain's assumption, not a finding. T3's split does not fall, and the candidate admits it at every step it holds. At `h₀`, at both amplitudes, T2 and T3 lost six to one extra real eigenvalue 0.0017 to 0.015 from zero (and T3 at `h₀/2`, seed 1, `ε = 2`, to one at 0.0070), not explained here; T3's other losses were the cubic's, within 5 × 10⁻⁶ of zero. At `ε = 0.25`, T1 at `h₀` was refused at both seeds under the candidate, by the mirror (spreads 1.4 and 2.4), then admitted at every finer step, its split falling from 0.0065 and 0.041 at `h₀/2` to 0 and 1.0 × 10⁻⁴ at `h₀/32`; T2 alike after a rank refusal at `h₀`; T3 was refused at every step, by the mirror (spreads 2.1 to 6.7) or on rank.

**Planted.** At both amplitudes M8.20 refused the quartet and pair at 0.5 and 2; the candidate admitted 0.5, its folded centre 0.333 from the stored value, and refused 2.

**(R3)'s backstop.** As stored, the double group was admitted under both rules with both groups' Krein signs definite. Planted as a quartet 0.5 off its axis: refused by M8.20's class line; admitted by the candidate and refused by (R3), the double group's read eigenspace not definite.

**The cases** (identical in both runs): test 2's five pass under M8.20; under the candidate its C3 and C2a cases at 0.2 are admitted, reversing test 2's registered refusals; the three a successor would add (C3's triple read as a quartet and a pair at `ε` = 2 and 0.25, and C2a's first imaginary pair off its axis, each admitted at 0.5 and refused at 2) fail under M8.20 and pass under the candidate; with the pairs check left out they fail, so that arm is red.

## 3. What it means (INFERRED)

1. **C3's split needs a channel that breaks the symmetry.** If the triple is carried by a three-dimensional representation of the octahedral group and the member's splitting keeps the symmetry, the step's error moves the triple along the axis and never off it. A repeated real group can be pushed off its axis by an error that breaks its symmetry, of the size that moves it along. For C3 the ground of a revised line should be the fit's, the one such channel that reached the registered order at its chain size here: the axis line claims a resolution of a repeated group finer than a fit of a linearization varying in time gives.
2. **The drift is the leading candidate.** It alone reaches the registered order at its chain size. Its signature in a read of C3, which would support it without identifying it: moves with the direction seed; spreads the triple along the axis as well as off it; and falls as `h²` if the drift is the step's. A drift from a source the step does not set would not fall, and the revised line's ground would not be established.
3. **The cubic and the frame** need sizes far beyond theirs. The variants of a read of C3 bear on them without identifying either: a split that quarters at `δ/2` supports a contribution of third order in the pair's perturbation, which the cubic gives but the nonlinear flow and the fit can give as well; one that moves when the saved half differences are re-demodulated shows a sensitivity to the frame, not that the measured rotation was in error.
4. **The candidate's exposure** is the mirror and the floor's refit, both unchanged. Under the drift, the reads of the registered order passed or failed them about evenly, the mirror following the spread the direction seed sets, and M8.20's record keeps neither the triple's spread nor its mirror at `h₀`. So a request for a read of C3 states this exposure, with the candidate fixed, and asks nothing of the mirror or the floor.

## 4. Limits

- The systems carry the octahedral protection by construction; that the member's triple has it is INFERRED.
- The step is sized on the fast groups; its error on the triple is an output, 4.77 at `h₀` at `ε = 2`, and at `ε = 0.25` 81.1 at a step coarser than a member's.
- The drift is first order over each observation interval, at the one-dimensional sector's frequencies, with random equivariant forms; `η₀`, `dw₀` and `κ_m` are orders of magnitude.
- The frame's leak of the kernel's constant part is the synthetic kernel's, whose chains are not aligned with the complex structure; INFERRED to exaggerate it.
- Two to four direction seeds; seed 3 spread the triple most at every stage.

## 5. Files

In this folder, as run, each with its SHA-256:
- `tier1.py` `bd010efc40eae9ebb51c1229e751ba91df9e6c36f875f5eca20de2e9499177de`: the script of run 2. Run 1's version, `0a40e84c141d5fad6105ecb35f195e0ef92afc4e1c801c2fe89493b8fe9a6932`, was edited into it and is not kept (the log's entries 1 and 3).
- `rule_a/readcore_rule_a.py` `9f5c87308b37171f6db9dc913e222a5c625c9977796fc38d77a613cec70695ff`: the candidate line.
- `rule_a/readcore_rule_a_nocheck.py` `cba0449b00f52aae98c6504891283729b8ee3cd1ab36cc7253965903d7aa8b1d`: the same with the pairs check left out, the successor's arm.
- `out/run_20261204T165246Z/`: run 2, its console `run.out` `31bbb14c9e164ec3302f00b55f94bce696826b35233886ce0892309d9fb4b8ff` and `tier1_results.json` `575f4136c316c7d76584a0102680416bdaa6331c466a11de49b55b425c230ec8`.
- `out/run_20261204T163721Z/`: run 1, kept as run and set aside, its console `run.out` `a3e9c0777640add6a651cff1b695943ee07e19aea9eb6206b89e92035a8adab8` and `tier1_results.json` `3ed345fa752aa30675721e9eb2edc6d98f0c2c18f4994ff3943f4c438a8acfb1`.
- `dev/probe1.py` `9a2f99b8943d5968ca3995014c5dd52139b3973236153af2d47b9401339f4c22`: the probe before run 1 that set the scans' range.
- `dev/analyze2.py` `73fed550b815d1772bcb08d8a366c1f7665c4871bbf2c8a21d71845acb5f87e5` and `dev/count_registered_order.py` `ca5dad270caea96d2e341544a0eca82fd3b9f453c791abc6e97b46d452afe7e5`: the reads of run 2.
- `dev/spread_ratios.py` `a2400852546b2455487b9ce952800b6692bf319977547a856c9604c8abe18083`, `dev/petition_v1_reads.py` `84cbe5615aa3dc8c8e3fffcfe38e33ed4da0eb71f62d0ca69c58adae2b0fb4ee` and `dev/petition_v2_reads.py` `a1117a21a69aab93568ffdfe27da2fd75ecc56b34434347ac1aa5f957807d075`: reads of run 2 for the reviews of this record and of the question for #512.

To rerun: `python3 -I -B -u tier1.py` from this folder, with NumPy and SciPy; it runs four single-thread jobs and writes `out/run_<its UTC start>/`, and `--quick` writes nothing. `tier1.py`, at its lines 73 and 74, and `dev/probe1.py` carry the absolute paths of the machine they ran on: point `M820` at the [`m8-20/`](https://github.com/dmobius3/mode-identity-theory/tree/2c3491577abc9171524b788e028e3c06568cfb72/files/tools/files/openwave/files/m8-20) folder in MIT's tree at `2c349157`, which holds both the pinned qualification code and the registered run's record the diagnostic reads, and `probe1.py`'s path at this folder. The scripts' docstrings cite working notes that are not part of this record.
