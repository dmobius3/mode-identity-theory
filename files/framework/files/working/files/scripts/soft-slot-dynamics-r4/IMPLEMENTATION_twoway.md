# The two-way read: how `twoway_read.py` implements DESIGN_twoway_v3

**Status (2026-12-15):** the implementation of the final design, `DESIGN_twoway_v3.md`, reviewed, with the reviews' fixes taken (`ADJUDICATION_twoway_impl.md`). It is not frozen and nothing has run at `N = 32`. Each choice the design left to the script is named here, with what checks it.

## The code it runs

- **The C3 read's functions, unchanged.** `twoway_read.py` imports `c3_read.py` and calls its `setup`, `run_set`, `read_fits`, `cut`, `fraction_at`, `halves`, `against`, `run_r1`, `write_out`, `held_outputs` and `read_held`. It refuses to run unless `c3_read.py`'s SHA-256 stands in `LOG.md` as frozen and in the landed R4 record's `SHA256SUMS` on MIT's checkout.
- **M8.20.1's code, read-only from MIT,** through `c3_read.py`'s imports: `member.py`, `readcore.py`, `loader.py`, `driver.py` and `guard.py`, with what they import. From the same folder, `score.py`, for (R1)'s bound without a ladder (`score.bound`), the dependency's error (`score.dep_error`), the floor line (`score.FLOOR_TENTH`) and where (R1) places a ladder (`score.has_ladder`).
- **The checkout.** `c3_read.py` requires the checkout at the pin, `7a1ef221`. `twoway_read.py` has its own provenance, as the design allows: any commit where the three code folders' trees are the pin's (main's `2eb8c823` is), clean in those folders and in the R4 record's folder, every module at its blob at the pin, `readcore.py` and `member.py` at their pins. `score.py` and the `N = 16` score are held to their blobs at the pin too.
- **Threads:** one per process. Four jobs, one per performance core:

  | Job | Contents |
  |---|---|
  | `1` | the record's set, the round trip, set 1 |
  | `2` | sets 2 and 3 |
  | `3` | sets 4 and 5 |
  | `4` | sets 6 and 7 |

  Each job runs step 1 itself.
- **Outputs:** `set_record.json`, `repro.json`, `r1.json`, `set_1.json` to `set_7.json` and `reading.json`. Each is written once, whole, then renamed into place, its SHA-256 logged in its job's log (`c3_read.write_out`). The assembly reads each output held to that SHA-256.
- **Freeze:** `--start`, `--job` and `--assemble` at `N = 32` are refused unless the script's own SHA-256 stands in `LOG.md` as frozen.

## Choices the design left to the script

1. **The draw.** For set `d`, the seed first passes `guard.require_seed(20261215, False, FROZEN)`. Then `member.directions(S, rec, c0, λ, idx, 3, guard.member_rng(20261215, 'directions', 'R4', 32, 'C3', 2.0, d))`, with `idx` the targets' indices, as `driver.read_member` draws (its lines 493 to 494). The starts, `H₀`, `member.step5`'s `h₀`, C-bar and w-bar, and `n₀ = ⌈duration/h₀⌉` are formed as `driver.read_state` forms them, the duration from `FROZEN.json`'s member row. The excitation is `member.excitation`'s.
2. **The record's set** is `c3_read.setup`'s: the record's `fixed.json` directions, with `H₀`, `h₀`, C-bar and w-bar held to the record within 10⁻¹⁰ and `n₀` its 6,256 steps.
3. **Order within a set.** The forward read runs first, then the backward read. Each read is fitted as soon as fitting is allowed; until then its trajectories are held. So jobs 2 to 4 hold their first set's forward trajectories while its backward read runs, and wait for the reproduction only if it has not yet recorded by then. If the reproduction records a failure, a job runs and fits nothing more.
4. **The fits.** `c3_read.read_fits` at the set's `h₀`, on all the observations and on the first `max(3, int(0.9 n))`, each mode's fraction at `t = 0` as `readcore.Fit` takes it. Each gated eigenvalue's fraction at the last observation comes from `c3_read.fraction_at` on a refit. The refit must give the fit's spectrum bit for bit, or the job stops.
5. **The two-way six.** The count rule reads each fit's gated slow eigenvalues as `c3_read.fit_record` keeps them (`Fit.admitted`): six, three on each side of the axis, or the six are not formed, with why. Otherwise the forward fit's three right of the axis and the backward fit's three right of it, negated, each with its own fit's fraction, go to `readcore.admit` in a stand-in fit, `Six`. Its `admitted` is `readcore.Fit.admitted` itself, and `readcore.admit` reads nothing of a fit but its eigenvalues and `admitted()`. `readcore.measures` is taken on the six.
6. **The centres.** For each read, `readcore.admit` is taken on each fit's gated eigenvalues in the stand-in, and must agree with the fit's own admission. Where both fits admit, the centre test is (R1)'s without a ladder, as `score.score_point` makes it:
   - the value, `|c_all − c_stored| ≤ B`, with `c_stored` the reference's stored centre;
   - the floor, `|c_all − c_floor| ≤ score.FLOOR_TENTH · B`, which is `readcore.floor`'s change of centre;
   - `B = score.bound({ladder: False, h0: the set's h₀}, g, e₁₆, h₁₆)`.

   `e₁₆` is `score.dep_error` on M8.20.1's record, `record/scores/C3_eps2_N16.json`, at the stored group's index, and `h₁₆` is its `h₀`. That score must be passed, C3 at `ε = 2`, `N = 16`, slot `R4`. The test is applied to all three reads and decides only the two-way read's.
7. **The reproduction.**
   - **What it compares.** The record's set's four fits, against the C3 read's `set_fwd_1.json` (`reads.fwd`) and `set_bwd_1.json` (`reads.bwd`). Those are held to their jobs' logged SHA-256s and to the landed record's list.
   - **Matching.** The six are matched one to one at the least largest distance over all 720 pairings, every pair within `c3_read.R0_TOL` `b_g`.
   - **What it requires.** The record's set must be excluded in neither read.
   - **Reported only.** The ranks, and whether each spectrum is the C3 read's bit for bit.
   - **Job 1 writes it.** Job 1 writes `repro.json` after `set_record.json`. If job 1 stops with an error first, it writes the reproduction as not made.
   - **The gate.** The other jobs look for it in the jobs' logs every 30 seconds (`c3_read.WAIT`). While it is not held, each look also asks `ps` whether a Python process runs `twoway_read.py --job 1` on the same folder. Once none does and the reproduction is still not held, job 1 has ended without it, killed or stopped: the gate closes, and the waiting job fits nothing and stops.
8. **The round trip.** Set 1 is drawn before the round trip and reused for set 1. Then `c3_read.run_r1` on its first direction, written as `r1.json`.
9. **Exclusion.** A set is not judged on any of `c3_read.run_set`'s exclusions, in either read:
   - a run stopped past C-bar;
   - fewer than six runs finished;
   - control 1 or 7 failed or is not a finite number.

   An excluded set with trajectories is still fitted and reported. The round trip's failure leaves the sets read and reported, and no reading is made.
10. **The assembly.** It is refused, before it writes anything, while any job's log has no ending line and its process still runs. Each job's ending line, or that it has none, is reported. Any fresh set without its output leaves the run incomplete, and no reading is made: a set is excluded only by what it measured, never by a job that died. For each fresh set:
    - whether it is judged;
    - whether each read admits in both fits;
    - whether the two-way read's centre agrees;
    - whether the forward read holds the record's pattern (`c3_read.halves` and `c3_read.against`, both fits);
    - each refusal's reason, by fit.

    Then the table: the reproduction, the round trip, every fresh set's output and at least five judged sets first, then the two-way and forward reads' holds. Counts over the judged sets, and whether the backward read alone holds, are reported.

## What checks it

- **`--dev`** (`tools/dev_twoway/dev.out`):
  - the readings table, and the terms on eleven planted cases (holds, stops, excluded sets, five judged and two excluded, which reads, five present and two missing, which does not, fewer than five judged, a failed reproduction or round trip);
  - the two-way six on planted fits, including:
    - the six taken from the right fits, with the backward half negated;
    - a seventh gated eigenvalue in one fit, which leaves that fit alone without the six;
    - two and four, not formed;
    - six at ±0.5, admitted with the centre refused;
    - the stand-in's gates;
  - at `N = 16`, variant C redrawn bit for bit against its `directions_C.json`, and `guard.require_seed` refusing the registered seed;
  - at `N = 32`, step 1 and the seven draws with their `H₀`, `h₀`, C-bar, `n₀` and excitation, with no evolution;
  - the two-way read and the centres on the C3 read's own fits, against `tools/twoway_posthoc.out` and § 1: the forward read refused, the backward and two-way reads admitted, the two-way centre 0.539 `b_g` against 1.941.
- **The rehearsal at `N = 16`** (`tools/dev_twoway/rehearsal_n16/`): the whole path, four jobs, the reproduction against the C3 read's own rehearsal at `N = 16` and the assembly. At `N = 16` (R1) places a ladder, so the bound without a ladder is exercised there as a path, not as (R1)'s test.
- **The failure paths at `N = 16`** (`tools/dev_twoway/failpath.sh`, its record `failpath.txt`, the folders `failpath_gate/` and `failpath_incomplete/`):
  - job 1 killed with SIGKILL during the record's set: job 2 stops at the gate, fitting nothing, and the assembly makes no reading;
  - job 4 killed during set 7, after set 6 is written: the reproduction and the round trip pass, and the assembly makes no reading, the run incomplete;
  - in both, the assembly refused while job 1 runs, with nothing written.

## What it does not do

There is no ladder, no reversed-order fit and no Jacobian; the design asks for none.
