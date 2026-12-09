# M8.20.1's run code: what it changes from M8.20's

This folder is M8.20.1's run code: M8.20's, as its manifest pin `e110ac2c…` covers it at MIT `5f7f45d7`, with the changes M8.20.1's terms make and no other (§ THE INSTRUMENT AND THE ARM: WHAT CHANGES). Each change below names the section of M8.20.1's terms it carries out. Where the terms leave a choice to the code, it is listed under [Choices the terms leave to the code](#choices-the-terms-leave-to-the-code).

**The governing texts.** M8.20.1's terms, as merged on OpenWave at `dd9ee037`, and M8.20's, as merged at `53c3a48a`, which they inherit wherever they do not change them, are beside the driver, `m8_20_1_task_details.md` and `m8_20_task_details.md`, and in `terms/`, byte for byte (its [README](terms/README.md)). The manifest holds all four.

**Unchanged.** `dry.py`, `dev/dev_dry.py`, `test_loader.py` and `test_verdicts.py` are M8.20's, byte for byte. The arm, M8.20's `prototype/` at MIT `d14d06be`, is not copied: the run imports it in place from M8.20's folder, `../../m8-20/prototype/`, which is left unchanged.

## § THE INSTRUMENT AND THE ARM: WHAT CHANGES

- **The arm in place.** `guard.py` puts the arm, `ARM_REL`, on the import path ahead of this folder, as M8.20's folder put its own `prototype/`, and `guard.arm` gives the arm's folder in a tree. The manifest takes each of the arm's 36 files under the label `m8-20/prototype/<file>` (`ARM_LABEL`), sets aside its caches, compiled files and `.DS_Store` as M8.20's manifest set them aside there (`guard.arm_aside`), and refuses the arm's folder absent or a symbolic link, and a symbolic link within it.
- **At the pin.** `pin_manifest.py` hashes the arm's files of HEAD under the same labels, so an arm file changed or untracked refuses the pin.
- **The instrument's pin.** `freeze_block.py` reads the instrument's twelve through the arm's `INSTRUMENT.sha256`.
- **The arm's path** in `driver.py`, `member.py`, `qcontrols.py` and `dev/dev_dry_full.py`; `driver.py` names the arm's loaded files under the manifest's labels.
- **One folder deeper.** This folder sits at `m8-20-1/run/`, one level below M8.20's folder, so `guard.py`, `loader.py` and `driver.py` reach M8.16.1's folder and the repository's root through one more `..`.

## § THE READ: WHAT CHANGES

- **The class line.** `readcore.CLASS_LINE = 1.0` is the factor on `b_g` at which `readcore.pairs` classes each fitted eigenvalue by its axis: a real group's within `b_g` of the real axis, an imaginary group's within `b_g` of the imaginary axis, a quartet's more than `b_g` off both. `readcore.pairs` no longer imports `score`; step 8's tenth stays `score.FLOOR_TENTH`, unchanged, and the admission no longer reads it. The refusals say "beyond `b_g`" and "within `b_g`", where M8.20's said "a tenth of `b_g`".
- **The mirror** is M8.20's, unchanged: each eigenvalue of a real group or a quartet right of the imaginary axis matched one to one with one on the left within `b_g` of its mirror image, at the least largest distance (`readcore.mirror`).
- **`FROZEN.json`** records the admission as `class_line` and `mirror` (`write_guard.frozen_values`), where M8.20's recorded `axis`, the tenth, and `mirror`.

## § THE VERDICT, STOPPING AND OUTCOMES: WHAT CHANGES

No code changes. The replaced sentence governs what follows a verdict, and the driver's verdict text states neither it nor M8.20's.

## § MUTATION ARMS: WHAT IS ADDED

No code changes. `driver.arm_judgment`, M8.20's, leaves an arm not red where its unmutated read did not complete at `h₀`, so its item fails and the run stops as at a common gate, as #771 ruled. Test 4 now covers the case (below).

## § STATED LIMITS: WHAT IS ADDED; § DEFINITION OF DONE: WHAT IS ADDED

- **Each fit kept where it is fitted.** `readcore.admit_kept` runs the admission on a fit and keeps the fit's spectrum with the admission's result, or with its failure before the failure is raised again; `readcore.floor` keeps its refit's the same way. `member.read` keeps the full fit's and then the floor's refit's. No fit is repeated: a refused fit's spectrum is the fit's own.
- **A fit's spectrum** (`readcore.spectrum`): its rank; every fitted eigenvalue, [real, imaginary], in the fit's order, with its mode's fraction; the indices admitted; and for each stored group the admitted eigenvalues nearest it, assigned as the admission assigns them, with the group's measures.
- **The measures** (`readcore.measures`), reported unscored, each absolute and in `b_g`, or absent with the reason. A group is identified where its nearest eigenvalues number its pairs' or quartets'; a group not identified has no measure. **Split**, how far its eigenvalues lie off its axis: the largest |Im| at a real group, the largest |Re| at an imaginary one; a quartet has none. **Spread**, how far apart they lie on each side: the larger peak to peak of the real parts right and left of the imaginary axis at a real group, of the imaginary parts above and below the real axis at an imaginary group, and the largest distance between two in one quadrant at a quartet. **Mirror**, at a real group or a quartet: the mirror pairing's least largest distance, as `readcore.mirror` measures it.
- **The record.** `driver.read_state` writes `spectra.json` at every point, beside `point.json` and `reports.json`: every fit the read made at every ladder step and at Verlet's cross-check, each with its admission or failure, and each fit not made, with why (`driver.kept_fits`). A failed step 1, or control 1 failing at the point, writes it with no fit and why. The broken pair's arm keeps its own read's fits in `arm.json`; the flipped form fits nothing of its own. Control 6's read, the kick arm's among them, keeps every fitted eigenvalue of each fit (`qcontrols.py`).

## § FROZEN VALUES: WHAT IS NEW; § THE FREEZE, THE GUARD AND THE RUN: WHAT CHANGES

- **Both governing texts held.** `guard.TERMS` names them, and `guard.FILED_TERMS` their filed copies' folder and its `SHA256SUMS`. `write_guard.filed_terms` refuses the freeze unless each text beside the driver is its filed copy, byte for byte, at its line. `FROZEN.json`'s `terms_sha256` holds each text's SHA-256 by its name, and `guard.frozen` holds each to its copy beside the driver before a run or a resume. The freeze block gives one line to each.
- **The registered seed.** `write_guard.write` draws it as M8.20's did, a nonnegative 63-bit integer from the operating system's randomness, and refuses it if it is M8.20's registered seed, read from M8.20's `FROZEN.json` held to its `FROZEN_PIN` first.
- **The reviewed floors.** `guard.REVIEWED_FLOORS` names this folder's test 1, `dev/runs/20261208T183350Z/floors.json`, byte for byte the floors M8.20's `DEVLOG.md` entry 32 logged and entry 34 reviewed, at the SHA-256 they give. M8.20's FROZEN VALUES are unchanged, with the floors, ceilings, durations and seeds fixed at this task's freeze by M8.20's rules.

## § THE TESTS BEFORE THE FREEZE: WHAT CHANGES

- **Test 2** (`test_read.py`). Its checks of the class line, `LINE_IN` and `LINE_OUT`: C3's stored triple at `N = 16`, at `ε` = 2 and 0.25, read as a quartet and a pair 0.5 `b_g` off the real axis, admitted, and 2 `b_g` off it, refused by the line; C2a's first imaginary pair at `ε = 1`, `N = 16`, the same off its axis; and their arm, the line at a tenth of `b_g`, M8.20's, red on exactly the three 0.5 `b_g` cases. The three results they reverse, M8.20's refusals 0.2 `b_g` off the axis and its arm with the line at `b_g`, are not in this folder's test 2 and stay on file as M8.20's, in its `DEVLOG.md` entry 49 and its `test_read.py`; its other checks stand. The record: on planted fits, a refused fit kept with its spectrum and failure, an admitted one with its admission, and each group's measures or their absence with the reason, with two arms, each red on exactly the cases it breaks, a refused fit's spectrum not kept and a real group's split measured off the imaginary axis; and at every read, both fits kept, each admitted, every group identified with the read's own members and measured as its class defines.
- **Test 4** (`test_driver.py`). Every verdict path, the arms rule among them: an unmutated read refused at `h₀` by its admission leaves the broken pair's arm not red, its item failed and the run stopped as at a common gate. The record at each of `driver.read_state`'s paths, every fit kept, a read refused at `h₀/8`, control 1 failing at the point, and C-bar passed on the ladder and at Verlet's; and the arms' record, `driver.arm_judgment` on a fake of `member.read`.
- **Test 5** (`test_constants.py`). Both governing texts' FROZEN VALUES: M8.20's section with its items, and M8.20.1's with four. The class line is held apart from the floor's tenth, each against the check that applies it: the line in `readcore.pairs`, which reads no `score.FLOOR_TENTH`; the tenth on step 8's Resolved line in `score.py`, which reads no class line. Test 2's checks of the line are a value a registered test holds, `test_read.LINE_IN` and `LINE_OUT` with their arm, each case it must turn red green unmutated. Its coverage takes a whole number after `#`, `step` or `test` as a reference. Two arms are added: the class line read from step 8's tenth, and test 2's admitted case moved to 0.4 `b_g`.
- **The guard's tests and test 6** (`test_guard.py`, `test_imports.py`) run on temporary trees in the repository's layout, both governing texts beside the driver and the arm in M8.20's folder. The guard's tests add: each governing text held by the manifest and by its SHA-256 in `FROZEN.json`, and that SHA-256 given as one string, as M8.20's was, refused; the arm changed, added to, absent, a symbolic link or holding one, each refused at run time, and changed or untracked, at the pin; M8.20's registered seed refused at the freeze, and M8.20's `FROZEN.json` off its pin refused before its seed is read; and the freeze block naming both texts and the arm's files. Test 6 names the arm's loaded files under `m8-20/prototype/`.
- **Test 1** (`dev/dev_dry_full.py`) changes the arm's path alone.

## Choices the terms leave to the code

1. **The arm in place,** not copied: the terms keep the arm M8.20's at MIT `d14d06be` and M8.20's folder unchanged, and one copy, held file by file by this folder's manifest, meets both.
2. **The class line's home,** `readcore.CLASS_LINE`, beside the read's other values and apart from step 8's tenth in `score.py`, so that neither check reads the other's factor.
3. **Test 2's checks as frozen values:** `test_read.py` holds them and the manifest holds `test_read.py`; test 5 reads them there.
4. **The seed's refusal by value:** the freeze refuses M8.20's registered seed by value and draws its own afresh. It does not refuse a development seed by value, since the tests give the freeze their own; a registered run takes the registered seed alone (`guard.require_seed`), as in M8.20.
5. **The measures' definitions,** above: the terms name split, spread and mirror, and the code defines each by class.
6. **The record's files:** `spectra.json` at each point, the arm's fits in its `arm.json`, and control 6's eigenvalues in its own output.
7. **The task's name** in the docstrings, the freeze block's heading and the driver's bytecode folder.
8. **The reviewed floors:** this folder's test 1 file, byte for byte M8.20's reviewed one, so that the freeze reads floors this folder's code made.

## What the inherited text cites

The docstrings and comments this folder inherits cite "the terms", `DRIVER_PLAN.md` and `DEVLOG.md` entries as M8.20's: its terms, beside the driver here, and its plan and log in `../../m8-20/`.
