# The mirror read: how `mirror_read.py` implements DESIGN_mirror_v3

**Status (2026-12-16):** the implementation of the final design, `DESIGN_mirror_v3.md`, reviewed, with the reviews' fix taken (`ADJUDICATION_mirror_impl.md`), and frozen for the run by its line in `LOG.md`. Nothing has been evolved at `N = 32`. Each choice the design left to the script is named here, with what checks it.

## The code it runs

- **The two-way read's functions, unchanged.** `mirror_read.py` imports `twoway_read.py` and calls its `point`, `fit_read`, `read_centres` (with its `centre_test`), `gated`, `least_largest`, `landed`, `provenance`, `ending` and `Gate`'s `held` and `wait`. Through it, the C3 read's `run_set`, `halves`, `against`, `write_out`, `held_outputs`, `read_held`, `sha` and `frozen_in_log`. It refuses to run unless `twoway_read.py`'s SHA-256 and `c3_read.py`'s each stand in `LOG.md` as frozen and in the landed R4 record's `SHA256SUMS` on MIT's checkout.
- **M8.20.1's code, read-only from MIT,** through those imports: `member.py`, `readcore.py`, `loader.py`, `driver.py`, `guard.py` and `score.py`, with what they import.
- **The checkout,** on `twoway_read.provenance`'s terms: any commit where the three code folders' trees are the pin's, `7a1ef221`, clean in those folders and in the R4 record's folder, every module at its blob at the pin, `readcore.py` and `member.py` at their pins. The record's `887910e8` is such a commit.
- **Threads:** one per process. Four jobs, one per performance core:

  | Job | Contents |
  |---|---|
  | `1` | the reproduction, the record's paired set (0), set 1 |
  | `2` | sets 2 and 3 |
  | `3` | sets 4 and 5 |
  | `4` | sets 6 and 7 |

  Each job runs step 1 itself.
- **Outputs:** `set_record.json` (the reproduction's read), `repro.json`, `set_0.json` to `set_7.json` and `reading.json`. Each is written once, whole, then renamed into place, its SHA-256 logged in its job's log (`c3_read.write_out`). The assembly reads each output held to that SHA-256.
- **Freeze:** `--start`, `--job` and `--assemble` at `N = 32` are refused unless the script's own SHA-256 stands in `LOG.md` as frozen. The launcher is `tools/run_mirror.sh`, the two-way read's `tools/run_twoway.sh` with the script's name changed.

## Choices the design left to the script

1. **The forward-decaying triple.** The recomputed record's group whose centre lies within 10⁻⁶ of minus the target's centre (minus its conjugate; the triple is real), as `recon/calib_mirror.py` found it. There must be exactly one, and its indices must be the three eigenvalues nearest that point, or the job stops. At `N = 32` it is indices 68 to 70, at `N = 16` 125 to 127.
2. **The stored directions.** For the record's set, the `fixed.json` directions `c3_read.setup` reads. For set `d`, 1 to 7, the `directions` of the two-way read's `set_d.json`, held to the SHA-256 its job logged and to the landed record's list; at `N = 16`, the two-way read's rehearsal's. JSON keeps each float exactly, so the directions are the two-way read's draw bit for bit.
3. **The paired draw.**
   - **The seed.** `guard.require_seed(20261216, False, FROZEN)` first, then `O` from one 3 × 3 draw of standard normals, `guard.member_rng(20261216, 'directions', 'R4', N, 'C3', 2.0, d)`.
   - **The frame.** `O` is the factor `Q` of its `QR`, each column times the sign of `R`'s matching diagonal entry. Column `i` goes to the set's direction `i`, in the stored order.
   - **The steps.** `y = [dc, dv − i w dc]`, real; `x = √2 y/‖y‖ + B_d O[:, i]`, with `B_d` `member.target_basis` of the forward-decaying triple. Then `member.directions`' own steps after its `x` (`member.py`, lines 132 to 137), copied: that function draws its own target and random halves, so it cannot be called with a given `x`. The copy is checked by giving each stored direction back from `y` alone, within 10⁻¹⁴.
4. **The set's state.** The starts, `H₀`, `member.step5`'s `h₀`, C-bar and w-bar, and `n₀ = ⌈duration/h₀⌉` are formed as `twoway_read.fresh` forms them, copied for the same reason: `fresh` draws. The copy is checked on the two-way read's sets, whose recorded `H₀`, `h₀`, C-bar and `n₀` it gives back bit for bit.
5. **The values.**
   - **The line's measure.** `member.excitation` itself, called with both triples.
   - **Reported beside it.** Each triple's values in an orthonormal basis of its eigenspace, from the coefficient maps `recon/calib_paired.py` uses (`member.excitation`'s map, then `R` of the `QR` of the triple's eigenvectors). Also how far those maps' values stand from `member.excitation`'s, and each direction's share in both triples' eigenspaces.
   - **The stored directions.** Their values on both triples are reported beside the paired ones.
6. **The order.** Each job draws all its paired sets and logs their values before it evolves anything; job 1 then reads the reproduction first, then sets 0 and 1.
7. **The gate.** It is `twoway_read.Gate`, with its look for job 1's process made for this script, `mirror_read.py --job 1` on the same folder (`ps`). It checks before each set's run and before its fit:
   - **Before the run.** A set is not run once the gate has closed.
   - **Before the fit.** A set's trajectories are held until the gate opens. Jobs 2 to 4 run their first set while job 1 reads the reproduction, so they wait at most minutes.
   - **When it closes.** If the reproduction records a failure, or job 1 ends without writing it, the gate closes. The waiting job writes its set as not fitted and stops.
8. **The fits and the pass.**
   - **The fits.** `twoway_read.fit_read` at the set's `h₀`: `c3_read.read_fits` on all the observations and on the first `max(3, int(0.9 n))`, each mode's fraction at `t = 0`. Each gated eigenvalue's fraction at the last observation comes from a refit held bit for bit.
   - **The pass.** The fit's own admission in both fits, and `twoway_read.read_centres`, which holds `readcore.admit` on each fit's gated eigenvalues to the fit's own admission. Where both admit, it applies (R1)'s two tests without a ladder (`twoway_read.centre_test`, by `score.bound`): the value, `|e(h₀)| ≤ B`, and the floor, the centre's change at most `score.FLOOR_TENTH · B`.
9. **The reproduction.** Its two fits against the C3 read's `set_fwd_1.json` (`reads.fwd`), held to its job's logged SHA-256 and to the landed record's list. The six are matched one to one at the least largest distance, every pair within `c3_read.R0_TOL` `b_g`, and the record's set must be excluded by none of `c3_read.run_set`'s exclusions. Reported: the ranks, and whether each spectrum is the C3 read's bit for bit. Job 1 writes `repro.json` after `set_record.json`. If job 1 stops with an error first, it writes the reproduction as not made.
10. **A judged set.** One of `c3_read.run_set`'s exclusions removes a set from judgment:
    - a run stopped past C-bar;
    - fewer than six runs finished;
    - control 1 or 7 failed or not a finite number.

    A set excluded by none of them is judged if each triple's smallest value, as `member.excitation` gives it, is at least 10⁻². The line is inclusive. A set excluded or below the line is still fitted and reported.
11. **Beside each set.** The same set's forward read along M8.20.1's draw:
    - **Sets 1 to 7.** The two-way read's, as its `set_d.json` holds it, with its own centre test.
    - **The record's set.** The C3 read's `set_fwd_1.json`, held as in 9, its centres taken post hoc by `twoway_read.read_centres` at the record's `h₀`, as the two-way read's development took them.
12. **The pairs and the pattern.**
    - **The pairs, over the judged sets.** "Passes where refused" counts sets where the read passes and the read beside it did not admit in both fits. "Fails where admitted" counts sets where it fails and the read beside it admitted in both fits, whatever its centre.
    - **The record's pattern,** by fit (`c3_read.halves` and `c3_read.against`). It is counted in each fit and in either.
13. **The readings, in order.**
    1. The reproduction must have passed.
    2. If the read fails in any judged set: "The mirror read stops". A set without its output cannot undo a failure measured in another, so the stop is read even if the run is incomplete, and the missing sets are named.
    3. Every paired set must have its output. Otherwise the run is incomplete and no reading is made: a set goes unjudged only by what it measured, never because a job died, so no hold is read without every set. The two-way read asked this before the stop; § 4's table reads a stop at any number (`ADJUDICATION_mirror_impl.md`).
    4. If it passes in at least five judged sets: "The mirror read holds".
    5. Otherwise, fewer than five judged with the read passing in each, no reading.

    Reported in every case:
    - the counts;
    - the pairs;
    - whether the record's own paired set is judged and whether the read passes in it;
    - each set's refusals by fit;
    - its figures and controls.

## What checks it

- **`--dev`** (`tools/dev_mirror/dev.out`, ALL PASS):
  - **Planted cases.** The readings table and the terms on 13 planted cases:
    - a hold, and stops by a refused fit and by a refused centre;
    - a set below the line or excluded deciding nothing, and the line inclusive;
    - a hold without the record's set judged;
    - a stop at four judged, and no reading at four judged all passing or at none;
    - a failed reproduction;
    - an incomplete run: without a failing set, no reading; with one, a stop, the missing set named.

    Then the pairs, the pattern and the counts on planted sets.
  - **At `N = 16`:**
    - variant C redrawn bit for bit against its `directions_C.json`;
    - `guard.require_seed` refusing the registered seed and passing 20261216;
    - the paired steps, given `y` alone, giving the record's `N = 16` directions back within 1.2 × 10⁻¹⁶.
  - **At `N = 32`, with nothing evolved:**
    - step 1, and the forward-decaying triple at indices 68 to 70;
    - each set's stored directions given back within 4.0 × 10⁻¹⁶;
    - the two-way read's sets redrawn by its own draw bit for bit, and their recorded `H₀`, `h₀`, C-bar and `n₀` given back bit for bit by the state's copy;
    - the stored directions' smallest values as § 1's table gives them;
    - the forward reads along M8.20.1's draw as the record has them: admitted, with the centre agreeing, in sets 3 and 7 alone, and the record's refused in its floor fit;
    - the reproduction's comparison on the C3 read's own forward fits, bit for bit.
  - **The eight paired draws at `N = 32`,** from this design's seed, reported, not checked. Every set clears the line on both triples:
    - the forward-growing triple's smallest value is 0.0131 to 0.0605, least in set 4, and about 0.74 to 0.81 of the stored directions';
    - the forward-decaying triple's is 0.0620 to 0.0705;
    - in the orthonormal bases, 0.0115 to 0.0629 and 0.0796 to 0.0883;
    - every `n₀` is 6,256, each `h₀` within 3.7 × 10⁻¹¹ of the record's, relative.
- **The rehearsal at `N = 16`** (`tools/dev_mirror/rehearsal.sh`, `tools/dev_mirror/rehearsal_n16/`): the whole path, four jobs and the assembly.
  - **The reproduction** passed against the C3 read's own rehearsal at `N = 16`, both spectra bit for bit.
  - **The sets.** Every paired set was drawn from the two-way read's rehearsal's directions, run and fitted. Five were judged, sets 0, 2, 3, 4 and 7, and the read passed in each, so the reading there is "The mirror read holds".
  - **Below the line.** Sets 1, 5 and 6 fell below it on their forward-growing triple, at 0.0041, 0.0028 and 0.0014, since those rehearsal draws leave that triple weak at `N = 16`. They were run, fitted and reported, and not judged.
  - **The pairs.** The read passed in sets 2, 3 and 4, where the forward read along M8.20.1's draw had been refused.
  - **The bound.** At `N = 16` (R1) places a ladder, so the bound without a ladder there, 6.04 `b_g`, exercises the path, not (R1)'s test.
- **The failure paths at `N = 16`** (`tools/dev_mirror/failpath.sh`, the two-way read's with the script's name changed, the first kill timed later and a third job added; its record `failpath.txt`; the folders `failpath_gate/` and `failpath_incomplete/`):
  - job 1 killed with SIGKILL during the reproduction, after job 2 has begun set 2's run: job 2 finishes that run, holds it and stops at the gate without fitting it; job 3, started after the kill, finds the gate closed before its first run and runs nothing; the assembly makes no reading;
  - job 4 killed during set 7, after set 6 is written: the reproduction passes, and the assembly makes no reading, the run incomplete;
  - in both, the assembly refused while job 1 runs, with nothing written.

## What it does not do

There is no backward read, no round trip, no ladder, no reversed-order fit and no Jacobian; the design asks for none.
