# The stop in `R4` at C3, read on MIT's side: the record

MIT's own work for Paper 3, outside M8. M8.20.1 qualified the time arm in `R1`, `R2`, `R3` and `R5`. In `R4` the arm stopped at C3, `ε = 2`, `N = 32`, and M8.20.1's method note, § 5.1, leaves the cause OPEN: the shorter window, the step or the dynamics. The three runs recorded here read that stop as the arm reads, with M8.20.1's code imported read-only from MIT at [`7a1ef221`](https://github.com/dmobius3/mode-identity-theory/commit/7a1ef221a7360214f164e5b3a2c2dae87b0c4a3a). The first is a synthetic test and steps no member; the second reads C3 again at that point; the third reads it along fresh directions, forward and backward together. None scores anything or files anything on OpenWave, and M8.20.1's verdict stands as adjudicated ([#797](https://github.com/openwave-labs/openwave/pull/797)).

| Run | What it asked | The registered outcome |
|---|---|---|
| [The synthetic test](RESULT.md), 2026-12-14 | Whether a linearization that drifts in time, read as the arm reads, makes the pattern the record shows at C3 | **H is not supported: the drift does not make the pattern at the chain's sizes.** P1 and P5 hold; P2, P3 and P4 fail. |
| [The C3 read](RESULT_c3.md), 2026-12-14 to 15 | At C3 itself, with a ladder of steps down to `h₀/8` and a backward read: whether the spread falls with the step, which half carries it, and whether it follows the fit's direction | **No reading, reported as it falls.** The forward ladder falls, 1/78 and 1/132 against the line of 1/8; the reversed-order fit at `h₀` shows no swap, 4,680 and 730; read backward at `h₀`, neither half is spread against the other, 2.3 and 6.5 against the line of 100. No row of the design's table takes that outcome. |
| [The two-way read](RESULT_twoway.md), 2026-12-15 | At C3, along seven fresh sets of directions: whether the forward fit's three slow eigenvalues right of the axis, with the backward fit's three right of it negated, admit the triple in every set, its centre agreeing with the stored one | **The two-way read stops.** It admits the triple, its centre agreeing, in five of the seven fresh sets, 1, 3, 5, 6 and 7; in sets 2 and 4 its six are not formed. There, three of the four fits hold a sixth slow eigenvalue on the forward-decaying side, its fitted fraction at `t = 0` below the gate of 10⁻³. Read alone, the forward read admits in sets 3 and 7. |

The stop's cause therefore stays OPEN. Each result note's second section, read after its run and labelled so, sets out what the reads show; nothing there changes an outcome.

## 1. Custody

| Run | Folder | Ran | Scripts | Design |
|---|---|---|---|---|
| The synthetic test | [`out/run_20261214T152302Z/`](out/run_20261214T152302Z/) | 2026-12-14, 15:23:02Z to 15:48:20Z | `r4_halves.py` `e8c1fe55` | `DESIGN_v4.md` `8dfbb06c` |
| The C3 read | [`out/run_20261214T184437Z/`](out/run_20261214T184437Z/) | 2026-12-14T18:44:47Z to 2026-12-15T04:01:15Z, the assembly's start | `c3_read.py` `b27c687e`, `c3_jacobian.py` `cbf69914` | `DESIGN_c3_v3.md` `3ef97c1a` |
| The two-way read | [`out/twoway_20261215T161409Z/`](out/twoway_20261215T161409Z/) | 2026-12-15, 16:14:09Z to 21:32:34Z, the assembly's start | `twoway_read.py` `eaf386ff`, calling `c3_read.py` unchanged | `DESIGN_twoway_v3.md` `1d8e6c0f` |

- **Frozen before each run.** Each design was final, and each script frozen, before its run. Every log the runs wrote opens with the SHA-256 of the scripts and the design, and then the MIT checkout, clean. For the first two runs it is `7a1ef221`, with every file the scripts read at its pin. For the two-way read it is [`2eb8c823`](https://github.com/dmobius3/mode-identity-theory/commit/2eb8c823a148700d8ca92b05ff6b1e03782fbc16), the commit that landed the first two: its M8.20.1, M8.20 and M8.16.1 folders are `7a1ef221`'s, tree for tree, and it lists `c3_read.py` at the SHA-256 frozen for the C3 read. No design was published before its run; all three are published here, after the runs.
- **The C3 read** ran as four jobs at once, forward and backward at each step of the ladder, then the Jacobian, after the forward job at `h₀/8`, and the assembly. Every job ended `done`, and all 24 fits count. Before it, its whole path ran at `N = 16` (`tools/dev_c3/rehearsal_n16/`), development output, not a reading.
- **The two-way read** ran as four jobs at once, then the assembly. The first job reproduced the C3 read's four fits along the record's directions, bit for bit; the other three fit no fresh set until it had. Every job ended `done`, and all seven fresh sets were judged. Before it, at `N = 16`, its whole path ran (`tools/dev_twoway/rehearsal_n16/`), and so did two failure paths: a job killed before the reproduction, and a job killed during a set (`tools/dev_twoway/failpath_gate/`, `failpath_incomplete/`, recorded by `failpath.sh` in `failpath.txt`). Each made no reading, as built. All of it is development output, not a reading.
- **What is carried.** Every file here but this record, `SHA256SUMS` and `tools/check_record.py` with its outputs is carried byte for byte from the work as it ran, and is not edited. The run scripts still name the checkout by its path on the machine that ran them, and the two-way read's shell scripts their folder. `DESIGN_c3_v3.md`'s and `DESIGN_twoway_v3.md`'s status lines name the records of the reviews of their earlier versions; `IMPLEMENTATION_twoway.md`'s status line, written before the freeze, and `tools/dev_twoway/failpath.sh` name the record of the implementation's review. Those records are not part of this one, and each design states every term it registers without them. The two-way read's design and implementation checks read those records, and are not here; `tools/check_twoway_result.py` is its result's check without the two checks that read them.
- **Left out:** `out/run_20261214T184437Z/jacobian/before.npz`, 87 MB, the arrays the Jacobian wrote before any eigenvalue, named by its SHA-256 `166c525f` in `jacobian/run.out`. The rehearsal's `jacobian/before.json`, `before.npz` and `spectra.json` are not here; `tools/dev_c3/rehearsal_n16/jacobian/run.out` names them by their SHA-256s. Every other output the C3 read's and the rehearsal's logs name by SHA-256 is here at that SHA-256, and so is every output the two-way read's, its rehearsal's and its failure paths' logs name.
- **The sources.** `sources/` holds the files the scripts and checks read: byte-for-byte copies of files in MIT at `7a1ef221`, from M8.16.1's, M8.20's and M8.20.1's folders, and of M8.20.1's method note in OpenWave at `a0dd58a2`. `sources/pins.json` names each by its SHA-256. `sources_twoway/` holds what the two-way read's checks read beyond them: M8.20.1's `run/guard.py`, `run/score.py` and `run/record/scores/C3_eps2_N16.json` at `7a1ef221`, the last as `score_C3_eps2_N16.json`, and this record's `SHA256SUMS` as landed at `2eb8c823`, as `r4_record_SHA256SUMS`. Being copies, they are as written for their own folders: the relative links in three of the five Markdown copies resolve at the originals, not here, and the comments of `sources/instrument_linear.py` keep the labels M8.16.1's file gives its review notes.

## 2. Checks

Each check runs from this folder on Python 3's standard library alone; its output is logged beside it, and with `--arms` it plants defects that must turn it red.

| Command | What it checks | Logged |
|---|---|---|
| `python3 -I -B tools/check_design.py . v4` | `DESIGN_v4.md` against its sources | 96 checks, ALL PASS when logged, before `sources/` held the C3 read's files; rerun, the same lines, with the sources in `pins.json`'s present order, and 23 more, one for each source added since, ALL PASS; 29 of 29 arms red |
| `python3 -I -B tools/check_result.py .` | the synthetic run's grading and `RESULT.md` | 34 checks, ALL PASS; 14 of 14 arms red |
| `python3 -I -B tools/check_c3.py .` | `DESIGN_c3_v3.md` against its sources | 46 checks, ALL PASS; 33 of 33 arms red |
| `python3 -I -B tools/check_c3_result.py .` | the C3 read: provenance against every log, the regrade from the slow eigenvalues, R0, `RESULT_c3.md`'s figures and the Jacobian | 97 checks in 7 items, ALL PASS; 13 of 13 arms red |
| `python3 -I -B tools/make_result_c3.py . --force` | writes `RESULT_c3.md` from the outputs | the file as it stands, byte for byte |
| `python3 -I -B tools/check_twoway_result.py .` | the two-way read: provenance against every log, the regrade from the slow eigenvalues, the reproduction, the round trip and the controls, `RESULT_twoway.md`'s figures | 17 checks in 5 items, ALL PASS; 14 of 14 arms red |
| `python3 -I -B tools/make_result_twoway.py . --force` | writes `RESULT_twoway.md` from the outputs | the file as it stands, byte for byte |
| `python3 -I -B tools/check_record.py .` | this record: every file against `SHA256SUMS`, the logs' hashes, every hash, time, tally and figure quoted here, and every command above rerun on a copy of the folder, equal to its logged output | `tools/check_record.out`, `tools/check_record_arms.out` |

## 3. Rerunning the runs

The runs need a checkout of MIT, NumPy and SciPy: at `7a1ef221` for the first two; for the two-way read, one whose three code folders are `7a1ef221`'s and whose copy of this record lists `c3_read.py` at its SHA-256, as at `2eb8c823`. Each run script names the checkout in its line `MIT = …`, the two-way read through `c3_read.py`'s; set that line to the checkout, and the logs here still name the bytes that ran. The C3 read's and the two-way read's scripts refuse to start unless their SHA-256 stands as frozen in a `LOG.md` beside them, a log not part of this record, and the two-way read also unless `c3_read.py` is at the SHA-256 this record lists; a rerun supplies the one and, if it sets `c3_read.py`'s line, changes the other. The synthetic test took 25 minutes; the C3 read 9 h 16 min, its four jobs at once; the two-way read 5 h 18 min, its four jobs at once.

## 4. The files

| Path | What it is |
|---|---|
| `DESIGN_v4.md`, `IMPLEMENTATION.md` | the synthetic test's design, and how `r4_halves.py` implements it |
| `r4_halves.py`, `RESULT.md` | its script and its result |
| `DESIGN_c3_v3.md`, `IMPLEMENTATION_c3.md` | the C3 read's design, and how its scripts implement it |
| `c3_read.py`, `c3_jacobian.py`, `RESULT_c3.md` | its scripts and its result |
| `DESIGN_twoway_v3.md`, `IMPLEMENTATION_twoway.md` | the two-way read's design, and how its script implements it |
| `twoway_read.py`, `RESULT_twoway.md` | its script and its result |
| [`out/`](out/) | the three runs' logs and outputs, and the two-way read's memory, sampled every ten minutes |
| [`sources/`](sources/), [`sources_twoway/`](sources_twoway/) | the files the scripts and checks read, with their pins |
| [`tools/`](tools/) | the checks and their outputs; `make_result_c3.py`; the one-off checks of the code and of the step's time (`code_identity`, `code_unchanged.out`, `loader_check`, `time_step`); the development outputs (`r4_halves_dev.out`, `dev_c3/`, `dev_twoway/`); `make_result_twoway.py`, and the two-way read's launcher `run_twoway.sh` with its console |
| `check_design_v4.out`, `check_design_v4_arms.out` | the synthetic test's design check, logged |
