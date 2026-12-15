# The stop in `R4` at C3, read on MIT's side: the record

MIT's own work for Paper 3, outside M8. M8.20.1 qualified the time arm in `R1`, `R2`, `R3` and `R5`. In `R4` the arm stopped at C3, `ε = 2`, `N = 32`, and M8.20.1's method note, § 5.1, leaves the cause OPEN: the shorter window, the step or the dynamics. The two runs recorded here read that stop as the arm reads, with M8.20.1's code imported read-only from MIT at [`7a1ef221`](https://github.com/dmobius3/mode-identity-theory/commit/7a1ef221a7360214f164e5b3a2c2dae87b0c4a3a). The first is a synthetic test and steps no member; the second reads C3 again at that point. Neither scores anything or files anything on OpenWave, and M8.20.1's verdict stands as adjudicated ([#797](https://github.com/openwave-labs/openwave/pull/797)).

| Run | What it asked | The registered outcome |
|---|---|---|
| [The synthetic test](RESULT.md), 2026-12-14 | Whether a linearization that drifts in time, read as the arm reads, makes the pattern the record shows at C3 | **H is not supported: the drift does not make the pattern at the chain's sizes.** P1 and P5 hold; P2, P3 and P4 fail. |
| [The C3 read](RESULT_c3.md), 2026-12-14 to 15 | At C3 itself, with a ladder of steps down to `h₀/8` and a backward read: whether the spread falls with the step, which half carries it, and whether it follows the fit's direction | **No reading, reported as it falls.** The forward ladder falls, 1/78 and 1/132 against the line of 1/8; the reversed-order fit at `h₀` shows no swap, 4,680 and 730; read backward at `h₀`, neither half is spread against the other, 2.3 and 6.5 against the line of 100. No row of the design's table takes that outcome. |

The stop's cause therefore stays OPEN. Each result note's second section, read after its run and labelled so, sets out what the reads show; nothing there changes an outcome.

## 1. Custody

| Run | Folder | Ran | Scripts | Design |
|---|---|---|---|---|
| The synthetic test | [`out/run_20261214T152302Z/`](out/run_20261214T152302Z/) | 2026-12-14, 15:23:02Z to 15:48:20Z | `r4_halves.py` `e8c1fe55` | `DESIGN_v4.md` `8dfbb06c` |
| The C3 read | [`out/run_20261214T184437Z/`](out/run_20261214T184437Z/) | 2026-12-14T18:44:47Z to 2026-12-15T04:01:15Z, the assembly's start | `c3_read.py` `b27c687e`, `c3_jacobian.py` `cbf69914` | `DESIGN_c3_v3.md` `3ef97c1a` |

- **Frozen before each run.** Each design was final, and each script frozen, before its run. Every log the runs wrote opens with the SHA-256 of the scripts and the design, and then the MIT checkout, `7a1ef221`, clean, with every file the scripts read at its pin. Neither design was published before its run; both are published here, after the runs.
- **The C3 read** ran as four jobs at once, forward and backward at each step of the ladder, then the Jacobian, after the forward job at `h₀/8`, and the assembly. Every job ended `done`, and all 24 fits count. Before it, its whole path ran at `N = 16` (`tools/dev_c3/rehearsal_n16/`), development output, not a reading.
- **What is carried.** Every file here but this record, `SHA256SUMS` and `tools/check_record.py` with its outputs is carried byte for byte from the work as it ran, and is not edited. The run scripts still name the checkout by its path on the machine that ran them. `DESIGN_c3_v3.md`'s status line names the records of the reviews of its two earlier versions; those records are not part of this one, and the design states every term it registers without them.
- **Left out:** `out/run_20261214T184437Z/jacobian/before.npz`, 87 MB, the arrays the Jacobian wrote before any eigenvalue, named by its SHA-256 `166c525f` in `jacobian/run.out`. The rehearsal's `jacobian/before.json`, `before.npz` and `spectra.json` are not here; `tools/dev_c3/rehearsal_n16/jacobian/run.out` names them by their SHA-256s. Every other output the C3 read's and the rehearsal's logs name by SHA-256 is here at that SHA-256.
- **The sources.** `sources/` holds the files the scripts and checks read: byte-for-byte copies of files in MIT at `7a1ef221`, from M8.16.1's, M8.20's and M8.20.1's folders, and of M8.20.1's method note in OpenWave at `a0dd58a2`. `sources/pins.json` names each by its SHA-256. Being copies, they are as written for their own folders: the relative links in three of the five Markdown copies resolve at the originals, not here, and the comments of `sources/instrument_linear.py` keep the labels M8.16.1's file gives its review notes.

## 2. Checks

Each check runs from this folder on Python 3's standard library alone; its output is logged beside it, and with `--arms` it plants defects that must turn it red.

| Command | What it checks | Logged |
|---|---|---|
| `python3 -I -B tools/check_design.py . v4` | `DESIGN_v4.md` against its sources | 96 checks, ALL PASS when logged, before `sources/` held the C3 read's files; rerun, the same lines, with the sources in `pins.json`'s present order, and 23 more, one for each source added since, ALL PASS; 29 of 29 arms red |
| `python3 -I -B tools/check_result.py .` | the synthetic run's grading and `RESULT.md` | 34 checks, ALL PASS; 14 of 14 arms red |
| `python3 -I -B tools/check_c3.py .` | `DESIGN_c3_v3.md` against its sources | 46 checks, ALL PASS; 33 of 33 arms red |
| `python3 -I -B tools/check_c3_result.py .` | the C3 read: provenance against every log, the regrade from the slow eigenvalues, R0, `RESULT_c3.md`'s figures and the Jacobian | 97 checks in 7 items, ALL PASS; 13 of 13 arms red |
| `python3 -I -B tools/make_result_c3.py . --force` | writes `RESULT_c3.md` from the outputs | the file as it stands, byte for byte |
| `python3 -I -B tools/check_record.py .` | this record: every file against `SHA256SUMS`, the logs' hashes, every hash, time, tally and figure quoted here, and every command above rerun on a copy of the folder, equal to its logged output | `tools/check_record.out`, `tools/check_record_arms.out` |

## 3. Rerunning the runs

The runs need MIT's checkout at `7a1ef221`, NumPy and SciPy. Each run script names the checkout in its line `MIT = …`; set that line to a checkout of `7a1ef221`, and the logs here still name the bytes that ran. The synthetic test took 25 minutes; the C3 read 9 h 16 min, its four jobs at once.

## 4. The files

| Path | What it is |
|---|---|
| `DESIGN_v4.md`, `IMPLEMENTATION.md` | the synthetic test's design, and how `r4_halves.py` implements it |
| `r4_halves.py`, `RESULT.md` | its script and its result |
| `DESIGN_c3_v3.md`, `IMPLEMENTATION_c3.md` | the C3 read's design, and how its scripts implement it |
| `c3_read.py`, `c3_jacobian.py`, `RESULT_c3.md` | its scripts and its result |
| [`out/`](out/) | the two runs' logs and outputs |
| [`sources/`](sources/) | the files the scripts and checks read, with their pins |
| [`tools/`](tools/) | the checks and their outputs; `make_result_c3.py`; the one-off checks of the code and of the step's time (`code_identity`, `code_unchanged.out`, `loader_check`, `time_step`); the development outputs (`r4_halves_dev.out`, `dev_c3/`) |
| `check_design_v4.out`, `check_design_v4_arms.out` | the synthetic test's design check, logged |
