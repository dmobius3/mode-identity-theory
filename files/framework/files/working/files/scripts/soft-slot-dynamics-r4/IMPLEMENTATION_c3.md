# The C3 read: how `c3_read.py` and `c3_jacobian.py` implement DESIGN_c3_v3

**Status (2026-12-14):** the implementation of the final design, `DESIGN_c3_v3.md`. Each choice the design left to the scripts is named here, with what checks it.

## The code it runs

- **Imported read-only** from the MIT checkout at `7a1ef221`. The scripts check that it is the pinned commit, clean in the folders they read, with every module at its git blob.
  - `c3_read.py` imports M8.20.1's `run/member.py`, `readcore.py` and `loader.py`, with the time arm and the FFT cubic they import. It also imports:
    - the run's `driver.py`, for the read's own helpers (`targets_of`, `worst_of`, `charge_changes`, `held_values`, `runs_energy`);
    - `qcontrols.QREG`, for control 1's line;
    - the prototype's `controls.qp`, control 4's measure;
    - `guard.frozen` and `guard.require_record`, for `FROZEN.json` and the stored record.
  - `c3_jacobian.py` imports M8.20.1's `jacobian/jacobian.py`, whose own imports are M8.20's `member`, `readcore` and `loader`, as its `N = 16` run's were. That is why the Jacobian runs in its own process.
- **Threads:** one per process. Four jobs, one per performance core:

  | Job | Contents |
  |---|---|
  | `fwd` | `h₀`, `h₀/2`, `h₀/4` forward |
  | `bwd` | R1, then `−h₀`, `−h₀/2`, `−h₀/4` |
  | `fwd8` | `h₀/8` forward, then the Jacobian |
  | `bwd8` | `−h₀/8` |

  Each job runs step 1 itself.
- **Outputs:** every output is written once, whole, then renamed into place, and its SHA-256 is logged in its job's log. The assembly reads each output held to that SHA-256.
- **Freeze:** both scripts refuse a run unless their SHA-256 stands in `LOG.md` as frozen.

## Choices the design left to the scripts

1. **The setup held to the record.** The starts, `H₀` and `member.step5`'s `h₀`, C-bar and w-bar are held to the record's `fixed.json` within 10⁻¹⁰ relative, and bit-identity is logged. `n₀ = ⌈duration/h₀⌉` must be its 6,256 steps.
2. **A set's exclusion.** A set is excluded from every comparison if:
   - a run stopped past C-bar;
   - fewer than its six runs finished;
   - control 1 or control 7 failed or is not a finite number. Control 1 is judged against `cubic_tol` at each run's first, middle and last observations. Control 7 is judged against `FROZEN.json`'s ceiling for `R4` at `N = 32`.

   An excluded set with trajectories is still fitted and reported.
3. **R0.**
   - **Matching.** The six are matched one to one with the record's at the least largest distance, over all 720 pairings.
   - **Reported only.** The whole spectra are matched by `scipy`'s `linear_sum_assignment`, which minimizes the total distance; its largest pair is reported, not judged.
   - **Gate.** The other jobs wait for R0's file before their first fit. If R0 fails, or is not made, no job fits anything more. The `fwd` job writes R0 as not made if it stops for any reason first.
   - **Order.** The reversed-order fits at `h₀` are made only after R0 passes.
4. **R1** uses control 4's own measure, `controls.qp`: `|(c_back − c₀, v_back − v₀)| / |(c₀, v₀)|`. It runs from the first direction's `+δ` start as `member.pair_runs` builds it, under the guard both ways.
5. **The reversed-order fraction.**
   - `fraction_at` is `readcore.Fit`'s share, lines 35 to 41, with the data's column `col` in place of its first.
   - The reversed fit sets its fraction from the last column before `readcore.admit` runs, so the admission recorded uses it too.
   - **Check:** at the first column, `fraction_at` gives `Fit`'s own fraction bit for bit.
6. **What counts.** A fit counts when exactly six slow eigenvalues pass `Fit.admitted`, three on each side of the imaginary axis.
7. **The table's "any".** In the ladder's column, "any" takes every value, including "neither" and "not judged". **Check:** the table, row by row, and the terms on eleven planted cases.
8. **The Jacobian's frames at `h₀/8`.**
   - The measured rotation there is the mean of the three the forward set at `h₀/8` measured.
   - If that set measured none, because its runs stopped past C-bar, `h₀/8` is linearized without the measured frame.
   - Each frame is resolved or not by `jacobian.step_summary`, applied with that frame in the read frame's place.
9. **The Jacobian's point at `N = 32`.**
   - 4m = 1,264 is checked.
   - The kernel's dimension is not fixed in advance: it is reported, with P's rank and the singular values across the cut.
   - `driver.targets_of` is M8.20's, as `jacobian.member_point` takes it, and the script checks it is that one.
10. **`b_g` in the assembly** is the stored triple's, from the stored record's reference, as `driver.targets_of` forms it. **Check:** it equals the setup's at `N = 32`.

## Development checks

Logs in `tools/dev_c3/`.

**`c3_jacobian.py --dev`** (`jacobian_dev.out`), at `N = 16`:
- Its compute on `jacobian.py`'s own point and stored values reproduces that script's run (`sources/n16_jacobian_spectra.json`) bit for bit: every frame at `h₀` and the one step's and the continuum's at `h₀/8`. This holds with `h₀/8` given as `before_step` at `f = 1`.
- Its stored triple at `N = 16` is `jacobian.stored_values`' in every field.

**`c3_read.py --dev`** (`read_dev.out`):
- The readings table gives every row as written; the terms come out as written on eleven planted cases.
- At `N = 16` on M8.20.1's registered directions:
  - step 1 holds, and `h₀`, C-bar, w-bar and `H₀` are the record's bit for bit;
  - the forward set at `h₀` reproduces the registered read bit for bit: its rotations, and both fits' whole spectra, ranks 192 and 192;
  - `fraction_at` on the first observation is `Fit`'s fraction bit for bit;
  - the reversed fit keeps the last observation's fractions. Its smallest admitted fraction is 0.064, against 0.0002 on the first observation, which the gate would refuse;
  - R1 is 5.9 × 10⁻¹⁵.
- At `N = 32` the setup alone, no evolution: step 1 holds in 948 s, and `h₀`, C-bar, w-bar and `H₀` are the record's bit for bit, with `n₀` = 6,256.

**The rehearsal at `N = 16`** (`rehearsal_n16/`): the run's own path, with `--n16`.
- **Setup.** Four jobs ran at once, plus the Jacobian's `--run` after `fwd8`, then the assembly.
- **Files and gates.**
  - Every output was written once and read back held to its logged SHA-256.
  - The other three jobs read R0 from the `fwd` job's file.
  - All eight sets passed their controls, and every fit counted.
- **Speed.** With four jobs at once, the runs took about 1.2 times their time alone.
- **What the rehearsal's terms show.** This is development output on a point already read, not a reading: the design reads `N = 32`.
  - The forward ladder falls about 100 times from `h₀` to `h₀/8`.
  - The reversed-order fit at `h₀` is "no swap".
  - The backward read at `h₀` is "neither": both halves lie within 0.025 `b_g`, against the forward-decaying half's 1.10.
  - So the table gives no row, and the assembly reports it as it falls.

**The cost at `N = 32`.** Step 1 takes 16 minutes in each job, and again in the Jacobian's process, which runs in its own. The `fwd8` job is then about 8 to 9 hours, as the design estimated, with the Jacobian's 15 minutes and its own step 1 after it (INFERRED).
