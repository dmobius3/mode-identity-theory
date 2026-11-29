# The time arm's qualification, M8.20: its code

The code that qualifies the time arm, `timearm.py` and `fftcubic.py` one folder up, byte for byte, on M8.16.1's instrument at its pin, under M8.20's terms on OpenWave. The terms merged on OpenWave on 2026-11-23, and this is development code until the freeze: nothing here is registered, and nothing in it earns credit before then. Every run is logged in `DEVLOG.md`, with its script's SHA-256 and each output's; runs made from the review packets on other machines are logged as they were reported (entry 14).

- `readcore.py`: the read that does not touch the instrument. It covers the one-step map fitted at the data's numerical rank, the mode fraction, the slow circle, mode admission, the floor, the Krein test and the ratio of successive differences.
- `loader.py`: M8.16.1's stored records and frozen values, each by its pin, Theorem 4.2's leading order at a point, and the scoring's reference there.
- `member.py`: the member path on the pinned instrument: a slot at a cutoff, a member's linear record, the perturbation's directions with the charges the rotating frame conserves removed, the `±δ` pairs under the time arm, and their read in the member's rotating frame.
- `score.py`: (R1) to (R3), the outcomes and the verdict, as pure functions on records (`DRIVER_PLAN.md`, items 3 and 5).
- `test_verdicts.py`: every verdict path that needs no driver, on synthetic records (the terms' test 4).
- `qcontrols.py`: the controls on this task's states: the prototype's controls 1 to 9 in a context for each part the verdict scores apart, each round-off control on its ceiling, control 6 new and control 9 recomposed, the terms' split held before any rigid family is read, and a failure's dependants skipped or, for the driver, its context ended (`DRIVER_PLAN.md`, item 4).
- `dry.py`: the dry run, every round-off control's floor with the cubic off, the members' charges coverage at each slot and cutoff, and the ceilings from them, each table checked whole (the terms' test 1).
- `DRIVER_PLAN.md`: the plan for the driver, the guard, the freeze and the tests before the freeze, which the code follows.
- `dev/`: the development runs so far, on synthetic systems, on the stored records, and on the rigid families at points the terms leave unregistered. They never run a member the terms read (`DEVLOG.md`, entry 1). They run no point the terms register with the cubic on, but for entry 25's smoke at `‖φ‖² = 1` and `N = 12`, which lay outside the terms' rule (entries 26 and 28).
- `dev/runs/`: each logged run's outputs, under the time it started. Five outputs whose tracebacks name local paths stay out of the repository; `DEVLOG.md` keeps their SHA-256s (entries 4, 6, 18 and 24).
- `dev/entry4_as_run/`: entry 4's two scripts, rebuilt as they ran (`DEVLOG.md`, entry 6).
- `dev/entry10_as_run/`: entry 10's two earlier smoke scripts, rebuilt as they ran (`DEVLOG.md`, entry 12).
- `dev/entry15_as_run/`: entry 15's first script, as it ran, and the two files it names, kept (`DEVLOG.md`, entry 17).
- `dev/entry16_as_run/`: the two files entry 16 names, kept (`DEVLOG.md`, entry 19).
- `dev/entry18_as_run/`: entry 18's first test script and first `loader.py`, as they ran, and the `score.py`, `loader.py` and `test_verdicts.py` it names, kept (`DEVLOG.md`, entries 20 and 21).
- `dev/entry20_as_run/`: entry 20's first `score.py`, rebuilt as it ran, and the `score.py` it names, kept (`DEVLOG.md`, entry 21).
- `dev/entry21_as_run/`: the `score.py` and `test_verdicts.py` entry 21 names, kept (`DEVLOG.md`, entry 22), and its `loader.py`, rebuilt (entry 25).
- `dev/entry25_as_run/`: the `qcontrols.py`, `dry.py` and two smoke scripts entry 25 names, kept (`DEVLOG.md`, entry 26).
- `dev/entry27_as_run/`: the `qcontrols.py`, `dry.py` and two development scripts entry 27 names, kept (`DEVLOG.md`, entry 28).
