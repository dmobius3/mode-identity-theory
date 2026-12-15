# R4's stop at C3: where the decaying half's spread comes from

**Status (2026-12-14):** design v4, final: v3 with the fixes its reviews asked for. Nothing has run. This is MIT's own work for Paper 3: no member is stepped, no point any qualification registered is read, and nothing is filed on OpenWave.

**Purpose.** Paper 3 reads the dynamics of the soft slots' branches, the sequel the standing-wave paper's § 6.2 names. The time arm read four of its five slots. In `R4` it stopped at C3, `ε = 2`, `N = 32`, and the method note's § 5.1 leaves the cause OPEN: "the shorter window, the step or the dynamics". This test asks, on synthetic systems, whether a linearization moving in time, read as the arm reads, makes the pattern the record shows there, and why the pattern falls on one half. It can show that the drift is enough to make the pattern, not that the member's error is the drift. The answer sets how Paper 3 reads `R4`.

## 1. What the record shows

The read at that point: `k = 3` directions, each a `±δ` pair, observed every `h₀` = 0.025123 for 6,256 steps, 157.17 time units: the stored duration, 157.15, rounded up to a whole step. The one-step map is fitted by least squares at numerical rank: 924 on all the observations, 925 on the first nine tenths (the floor's refit). The triple's six eigenvalues, from the record's `fits_1.json`, with `b_g` = 1.9876 × 10⁻⁵, which is `10⁻³ |L_g|` with `L_g` = 0.019876 (the record prints it rounded, 1.988e-05):

| Fit | Growing half: range | Decaying half: range | Growing centre | Decaying centre, `|Re|` |
|---|---|---|---|---|
| All observations | 1.8 × 10⁻⁹ (0.0001 `b_g`) | 1.32 × 10⁻⁵ (0.664 `b_g`) | 0.0191006 | 0.0190967 |
| First nine tenths | 3.1 × 10⁻⁹ (0.0002 `b_g`) | 2.92 × 10⁻⁵ (1.468 `b_g`) | 0.0191006 | 0.0191106 |

Three facts follow, DERIVED from the record:

1. **The spread is all on the decaying side,** in both fits, about four orders of magnitude above the growing side. The method note gives this for the refit; the full fit shows the same. The full fit's one pair off the axis, 4.6 × 10⁻⁶ (0.23 `b_g`), is on the decaying side too.
2. **The refit moved the decaying half only.** Between the two fits the growing half's centre moved 1.5 × 10⁻⁹ (0.0001 `b_g`), the decaying half's 1.39 × 10⁻⁵ (0.699 `b_g`).
3. **Every read of C3 at `ε = 2` sits near `b_g` at `h₀`, and at `N = 16` its spread falls with the step.** At `N = 16` the read passed with spreads 1.1 and 0.606 and mirrors 0.852 and 0.538 (all observations, then nine tenths), at rank 192, with the spread again on the decaying half: the growing half's range was 0.0007 and 0.002 `b_g`. On its ladder, observed every `h₀` over the same window, the decaying half's range on all the observations fell to 0.0107, 0.0026 and 0.00053 `b_g` at `h₀/8`, `h₀/16` and `h₀/32`, by 4.1 and 5.0 per halving. A fall as `h²` is one of the signatures the synthetic diagnostic's § 3, item 2, names for a drift that is the step's, signatures "which would support it without identifying it". Across C3's ten fits at `ε = 2`, the decaying half's range is 218 to 9,300 times the growing half's. At `ε = 1`, `N = 24`, the spread was 0.051.

**The mirror's ground,** DERIVED from the code at `7a1ef221`, on one premise the record measures. The arm's step, `timearm.strang` (lines 50 to 74), is the exact rotation of each mode over `h/2`, applied as three shears, then the kick `v = v - h * cubic(c)`, then the rotation again. Each shear is symplectic, and the kick is symplectic exactly when the cubic is a gradient: that is the premise, and the prototype's controls 1 and 2 record of the cubic that "it is that energy's gradient within 9 × 10⁻¹⁶". A rotation by a symmetry keeps the map symplectic, and projecting along an invariant generalized kernel removes only that kernel's eigenvalues, at `μ = 1`. So a fixed linearization's one-step map, read in the frame turning at the step's own rotation and along the step's own generalized kernel, has its spectrum closed under `μ → 1/μ̄`, and its decaying half mirrors its growing half exactly. The read instead demodulates at the carrier's measured rotation (`member.to_frame`) and projects along the continuum's generalized kernel `V0` onto its `W`-complement (`member.omega_complement`, lines 70 to 74), both `V0` and `W` from the continuum's linear record at `√λ` (`member.linear_record`); their departures from the step's own are model errors of the frame's kind; the rotation's is the synthetic diagnostic's frame channel, run there with the kernel exact. The ground is the discrete step's symplecticity: the continuous Hamiltonian structure gives the mirror only for the exact flow's map, which the step's map differs from by the step's error. The mirror holds for the true map, not for its least-squares estimate. So the decaying half's spread is not that of a fixed linearization read in the step's own frame: the linearization moves in time, the read's frame departs from the step's, the fit errs on that half, or more than one of these.

## 2. What the synthetic record of 2026-12-04 already settled

The [synthetic diagnostic](/files/tools/files/openwave/files/m8-20-1/synthetic/README.md) put C3's triple through the read's stages at `N = 16`, on linear Hamiltonian systems that carry the octahedral symmetry, with the read's own code:

- **The exact flow keeps the triple tight at `N = 16`:** spread at most 3.3 × 10⁻³ `b_g`. So at that cutoff the fit alone does not produce a spread of order `b_g` on data from a fixed linearization. At `N = 32` the member's fit has rank 924, against 192 at `N = 16`, and the observation step is 2.3 times shorter; P1 tests it there.
- **A step that keeps the symmetry cannot split the triple.** It moves the triple along the axis.
- **The drift is the leading channel:** the linearization varying in time, as the stepped member's oscillation about the step's own relative equilibrium varies it. It alone reached the registered split's order, 0.133, at its chain size, `η₀ = 2eε/λ` = 7.28 × 10⁻⁶ (INFERRED, an order of magnitude). It spreads the triple along the axis as well as off it, and "The mirror test sees the spread".
- **It named this exposure in advance:** "If C3's real split is the drift's, its read at `h₀` may fail the mirror or the floor under the candidate as well." It wrote that of the point at `N = 16`, where M8.20.1's read passed both; at `N = 32`, the floor's refit failed the mirror.

Not settled there: which half the drift's spread lands on, the read at `N = 32`'s parameters, and a read run backward in time.

## 3. The hypothesis

**H (MOTIVATED).** The drift's error lands on the decaying half because, read forward, the decaying modes' amplitude falls as `e^{−2γt}` against the growing modes': over the window at `γ` = 0.0191, by a factor of about 400, which least squares weighs squared, about 1.6 × 10⁵. The growing modes dominate the half differences over the whole window, so the fit resolves them well. The decaying modes are seen mostly early, so they are the poorly conditioned half, and any change in the data, the last tenth dropped among them, moves them most.

A correction to what I said in chat: there I named conditioning alone. At `N = 16` the exact flow's reads stayed within 3.3 × 10⁻³ `b_g`, far below the record's order; P1 tests `N = 32`. Conditioning amplifies whatever error the data hold, numerical or model, and the drift is the leading model error on record.

**How the halves are named.** By the forward dynamics, mode by mode: the forward-growing half and the forward-decaying half. The read takes `λ = log(μ)/h₀` with `h₀` positive, so in a backward read, and in a fit of the forward data in reverse order, every `λ` changes sign and the forward-decaying half lies right of the imaginary axis. Which side of the axis the spread is on decides nothing; which half, named so, carries it decides.

**The backward read** starts from the same directions at `t = 0` and runs toward negative time, over the same number of steps, under the same time-dependent generator, the drift's cosines continued to negative `t`. Its refit drops the tenth farthest from `t = 0`, as the forward refit does. Tier 1's drift is first order in `η` over each observation interval, not an exact propagator, so before P3 is read the backward map over each interval is checked against the inverse of the forward map over the same interval, in the Frobenius norm relative to the inverse's, the largest over the intervals, in each sector. Without the drift the two differ by rounding alone, and that difference is reported as the check's floor. With it, their difference must fall by a factor between 3.5 and 4.5 when `η` halves from `10 η₀`, as a second-order difference does, and stand at `5 η₀` at least 100 times above the floor; the first-order term is linear in `η`, so that one size checks it at all three. If either fails, the drift's backward reads are not read, in P3 or in the readings. The exact flow's backward reads, in P1, check the rest of the backward machinery.

**The reversed-order fit** takes the forward trajectories and fits each observation's map to the one before it, on the same observations as the forward fits: all of them, and for the refit the first nine tenths in time, the same physical window.

**Three readings,** and what the backward read and the reversed-order fit show under each:

| Reading | Backward read | Reversed-order fit |
|---|---|---|
| H: the data's content decides which half is resolved | the halves swap: the forward-growing half is now the spread one | no swap: the forward-decaying half stays the spread one |
| The fit's direction decides | the halves swap | the halves swap |
| The spread belongs to the forward-decaying modes, whichever way the data run | no swap | no swap |

**Predictions,** each on synthetic systems at C3's `N = 32` stored groups. In a fit, one half is spread against the other when its range is at least 100 times the other's and is not zero; the record's ratios, 218 to 9,300, clear that line.

- **P1, the exact flow, forward, backward and in reverse order:** both halves within 10⁻² `b_g` in both fits.
- **P2, the drift at `η₀/10`, `η₀` and `10 η₀`, forward:** the forward-decaying half spread against the forward-growing half, in both fits.
- **P3, the backward read, at the same three sizes:** the halves swap: the forward-growing half spread against the forward-decaying half, in both fits.
- **P4, the reversed-order fit, at `η₀`:** no swap: the forward-decaying half spread against the forward-growing half, in both fits.
- **P5, the size, at `η₀`:** the forward-decaying half's range in the forward refit within a factor of ten of the record's 1.468 `b_g`, at the median over the seeds that count.

**What decides,** fixed before anything runs:

- **What counts.** A seed counts in a case when each of its fits holds six slow eigenvalues, three on each side of the axis; a missing fit, or one without six, keeps the seed out of that case and is never a pass. P3 and P4 compare a seed's read with its forward read, so there a seed counts only when it counts in both. A prediction is tested at a size when at least two seeds count. It holds when it holds at every seed that counts, at every size at which it is tested, and fails when it fails at every such seed and size; P5 is judged by its median instead. At `N = 16` the scans held six at all four seeds at a drift of 10⁻⁵ and at none at 10⁻⁴, and 10 `η₀` = 7.3 × 10⁻⁵ lies between, so a size can go untested. If `η₀` is untested for any of P2 to P5, the verdict on H is inconclusive.
- **P1 first.** P1 holds only when at least two seeds count in each of its three reads, forward, backward and in reverse order, and every fit that counts is within the tolerance. If P1 fails, the exact flow's reads exceed 10⁻² `b_g` at `N = 32`. That is the finding, and the drift's cases do not test H.
- **H is supported** if P1 to P5 hold. Then a linearization moving in time at the chain's size, as the member's motion about the step's equilibrium moves it, reproduces `R4`'s pattern and its size through the read alone: the pattern needs no property of C3's spectrum. Whether the drift is what stopped `R4` stays OPEN. Paper 3 can then read `R4` with a read that takes each half from where it grows: forward for the growing half, backward for the decaying half, or with the mirror imposed in the fit. A backward read is open to the arm: its splitting ran backward to within 6 × 10⁻¹⁵ in the prototype's control 4. Which of those, and its own test, is the next design.
- **The mechanism without the size.** If P1 to P4 hold and P5 fails, H's pattern holds at a size other than the record's. It is reported so, with no claim on `R4`'s stop.
- **The other readings.** With P1 and P2 holding, the backward read and the reversed-order fit are compared at `η₀`, on the seeds that count in P3 and in P4 there, at least two. If both show the forward-growing half spread against the forward-decaying half, in both fits and at every such seed, that is the second reading, the fit's direction. If both show the forward-decaying half spread against the forward-growing half, on the same terms, that is the third, the modes themselves. H is not supported under either; each is reported as its reading, and the next design follows from it.
- **H is not supported** either if P1 holds and P2 fails. Then the drift does not make the pattern at the chain's sizes, and the next step is a read of C3 itself at `ε = 2`, `N = 32`, with a ladder and a backward read, on MIT's side. Under OpenWave's development rule that point could then never be registered in a successor; `R4` is closed for the arm in any case.
- **Anything else** is reported as it falls, with no reading forced.

## 4. What runs

- **The code:** the synthetic diagnostic's `tier1.py`, at its SHA-256 `bd010efc` in that record, imported read-only for its octahedral system, drift and trajectories; and the read that read `R4`, M8.20.1's `run/readcore.py` and `run/member.py`, byte for byte the same at `309de849`, at the run's commit `dfca3565` and at `7a1ef221`. The fit, the mirror test, the admission, the `±δ` pairs, the frame and the projection are the same code in the copies `tier1.py` imports, at `2c349157`, and its rule (a) class line is the read's (`tools/code_identity.out`). One new script, `r4_halves.py`, adds the `N = 32` context, the per-half measures, the backward trajectories with their check, and the reversed-order fit.
- **The system:** Tier 1's construction at C3's stored groups at `N = 32`, `ε = 2`. The loader holds them (one real group of size 3, `λ` = 50, duration 157.151), checked before this design.
- **The reads:** `k = 3`, `h₀` = 0.025123 and 6,256 steps, as the record's read. Four direction seeds, the diagnostic's development seed (7302020) with a new stream for `N = 32`.
- **The cases:** the exact flow and the drift at the three sizes, each forward and backward, and the exact flow and the drift at `η₀` in reverse order: 4 seeds × 10 = 40 reads, the reversed-order fits made on the forward reads' trajectories. Each keeps both fits: all observations and the first nine tenths. The backward check runs first, on the maps alone.
- **Per read:** for each half, named by the forward dynamics, the range, the centre, the largest `|Im|` and the mode fraction, each mode's share of a trajectory's start (`readcore.Fit`); the mirror test's value; the rank; and each fit's admission under the read's rules.
- **Cost:** the diagnostic's run took two minutes at `N = 16`. This is one background job, expected within minutes to an hour at `N = 32`'s larger system.
- **Output:** `out/run_<UTC start>/run.out` and `results.json`, each written once, then a short record with the five predictions marked and the reading the outcome falls under.

## 5. What it does not do

It steps no member and reads no registered point. It checks no claim on OpenWave's record and asks for no change to `R4`'s verdict. It tests one mechanism, the drift, at orders of magnitude the chain sets. The octahedral protection of the member's triple is INFERRED, as in the diagnostic. A supported H doesn't by itself give Paper 3's read of `R4`, which needs its own design and test.

## 6. For Blake

- **The bench folder:** `dynamics/paper3_r4/`. Its repository home is decided when it lands. A Paper 3 working folder under `files/framework/files/dynamics/` is one option.
- **The run:** on your word, after the review.
