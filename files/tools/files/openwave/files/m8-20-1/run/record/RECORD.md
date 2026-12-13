# M8.20.1: the registered run's record

**The verdict, as the run wrote it** (2026-12-13T16:44:00Z): "QUALIFIED in R1, R2, R3, R5. NOT QUALIFIED in R4 (read, C3 eps=2 N=32)." The maintainers' adjudication of this record is pending.

## The run

- **The terms:** M8.20.1's, `m8_20_1_task_details.md`, SHA-256 `f590716603c4ba6ff80aaf2b02220f6a7b00f85fd40caf7109300e1307338fa1`, merged on OpenWave in [#786](https://github.com/openwave-labs/openwave/pull/786) at `009add40`; and M8.20's, `m8_20_task_details.md`, SHA-256 `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, merged in [#767](https://github.com/openwave-labs/openwave/pull/767) at `53c3a48a`, in every rule M8.20.1's do not change; both copied in [`terms/`](../terms/) and beside the driver.
- **The go:** [comment 7588736026](https://github.com/openwave-labs/openwave/pull/786#issuecomment-7588736026) on #786.
- **The freeze:** `FROZEN.json`, its pin `b94ba12b7fdc092caba93b08bf5cedf7ffc8f45bfba44b0252937a994de94db4`, written 2026-12-10T16:20:49Z with the registered seed; the manifest pinned at `822d910f513b9a50f0f6d4f3e4c8b1fcbfa6eaf980e9d968e46fb531a2d863ba` over 80 files; the freeze block, `a420db756317a11badb4e7f134cbf07061cd25ca545fcc829a3b5bbf5048fbcb`, merged on OpenWave as [#788](https://github.com/openwave-labs/openwave/pull/788) at `0a805d98`.
- **The launch:** `python3 -I -B -u driver.py --block a420db756317a11badb4e7f134cbf07061cd25ca545fcc829a3b5bbf5048fbcb --jobs 4`, from a clone of its own at MIT `dfca3565`, on mains power with sleep held off. The log's start: 2026-12-10T18:20:05Z.
- **The end:** 2026-12-13T16:44:00Z, 70 h 24 min later. The driver wrote the verdict and exited, with no harness error, interruption or resume.
- **The environment,** as `FROZEN.json` records it and read again after the run, unchanged: Python 3.13.13, NumPy 2.5.0 and SciPy 1.18.0 on macOS 15.8.2, arm64.

## The verdict, slot by slot

- **`R1` and `R3`: QUALIFIED,** with the common gates, which passed (2026-12-12T13:18:15Z, [`GATE.json`](GATE.json)): "The rigid slots, `R1` and `R3`, qualify with the common gates."
- **`R2`: QUALIFIED.** Its controls 3, 4, 7, 8 and 9 passed on its own states, and every read of its member, C2b, seven in all, passed, each item reading "every group passes"; on its four ladders each ratio was eligible and in [3.5, 4.5], from 3.9968 to 4.0021.
- **`R5`: QUALIFIED.** Its controls passed on its own states, and every read of C2a/R5, five in all, passed in the same words, its two ladders' ratios from 4.0008 to 4.0012.
- **`R4`: NOT QUALIFIED,** at C3, `ε = 2`, `N = 32`: a failed admission, of match (below). Its controls passed on its own states, and so did the three other reads it scored: C3 at `ε = 2`, `N = 16`, and the hexagon at `ε = 1`, `N` = 16 and 24. M8.20.1 is the arm's last qualification: a slot it does not qualify is not offered to the arm again.

## The common gates

Written at 2026-12-12T13:18:15Z, sixteen items, each passed:
- **`gates_c1_c2`:** controls 1 and 2, control 1's worst 3.1e-15.
- **`gates_rigid_16` and `gates_rigid_24`:** controls 5, 6 and 9 on the rigid families at `N` = 16 and 24, control 9 in `R3` on its allowance at step 4 at both cutoffs.
- **`gates_R1_R3`:** controls 3, 4, 7, 8 and 9, their worst 1.74e-16, 1.36e-14, 2.47e-15 and 1.87e-14 for 3, 4, 7 and 8.
- **The arm of the kick at half its factor,** at `R1` at `N = 16`: red, "frequencies [0, 1] lie outside b + 2|e(h0)|".
- **The arm of the broken pair,** at C3 at `ε = 2`, `N = 16`: red, "its admission fails: rank: 8 admitted slow eigenvalues against 6 for the stored groups".
- **The arm of the Krein form flipped,** at T3/R4 at `ε = 1`, `N = 16`: red, "(R3) refuses the flipped form at groups [0, 1]".

## The failing check and point

C3 at `ε = 2` and `N = 32`, in `R4`, read at `h₀` alone, with no ladder there, from 14:19:35Z on 2026-12-12 to 15:47:42Z:
- **step 1:** held to the stored record; control 1 at the member 1.02e-15 against 1e-11, and control 7 1.07e-14 against 1e-10;
- **the full fit at `h₀` = 0.02512** admitted: C3's stored group 0, a real group of three at 0.019090, identified, its split 0.230 `b_g`, spread 0.664 `b_g` and mirror 0.478 `b_g`;
- **the floor's refit,** the fit on the first nine tenths of the observations that step 8 makes, refused it: "match: stored group 0, real of size 3: its eigenvalues right of the imaginary axis not mirrored on the left within b_g, 2.77e-05 off". Its spread was 1.468 `b_g` and its mirror 1.395 `b_g`, with `b_g = 10⁻³ |L_g|` = 1.988e-05 and `L_g` = 0.019876, Theorem 4.2's leading order there.

Step 8 states that "a refit that fails its admission fails the point's", so the point failed its admission, of match, and the read's slot item failed ([`items/score_read_C3_eps2_N32_R4.json`](items/score_read_C3_eps2_N32_R4.json)). `R4` stopped at 15:47:42Z, as § STOPPING gives: its 22 reads not yet started did not run, and three of those it ran stay unscored, as the verdict lists them: C3 at `ε = 1`, `N = 24`, and the hexagon at `ε = 2`, `N` = 24 and 32, each waiting on its `N = 16` read, which the stop left unrun.

## Everything else the run did

**Control 5's continuum,** `R1` and `R3` at `N` = 16 and 24, each at the ladder's six steps: all 24 tasks completed.

**The slots' own controls,** 3, 4, 7, 8 and 9 on each slot's states, all passed: worst of 3, 4, 7 and 8 `R2` 1.74e-16, 4.39e-15, 6.85e-16 and 3.91e-15; `R4` 2.04e-16, 5.6e-15, 4.17e-16 and 4.6e-15; `R5` 2.04e-16, 5.19e-15, 2.48e-16 and 4.1e-15.

**The reads that ran,** nineteen, each with step 1, control 1 and control 7 at its member passing:

| Slot | Point | Steps | Groups | Largest error over bound | Ratios | Scored |
|---|---|---|---|---|---|---|
| `R5` | C2a/R5 at `ε = 1`, `N = 16` | `h₀` to `h₀/32` | 5 imaginary | 0.00208 | 4.0011 to 4.0012 | passed |
| `R5` | C2a/R5 at `ε = 1`, `N = 24` | `h₀` | 5 imaginary | 0.346 | none, no ladder | passed |
| `R5` | C2a/R5 at `ε = 2`, `N = 16` | `h₀` to `h₀/32` | 5 imaginary | 0.00265 | 4.0008 to 4.0010 | passed |
| `R5` | C2a/R5 at `ε = 2`, `N = 24` | `h₀` | 5 imaginary | 0.369 | none, no ladder | passed |
| `R5` | C2a/R5 at `ε = 2`, `N = 32` | `h₀` | 5 imaginary | 0.26 | none, no ladder | passed |
| `R2` | C2b at `ε = 0.25`, `N = 16` | `h₀` to `h₀/32` | 5 imaginary | 0.000833 | 4.0019 to 4.0021 | passed |
| `R2` | C2b at `ε = 0.25`, `N = 24` | `h₀` | 5 imaginary | 0.25 | none, no ladder | passed |
| `R2` | C2b at `ε = 1`, `N = 16` | `h₀` to `h₀/32` | 5 imaginary | 0.0023 | 4.0015 to 4.0018 | passed |
| `R2` | C2b at `ε = 1`, `N = 24` | `h₀` | 5 imaginary | 0.371 | none, no ladder | passed |
| `R2` | C2b at `ε = 2`, `N = 16` | `h₀` to `h₀/32` | 5 imaginary | 0.0032 | 3.9987 to 4.0011 | passed |
| `R2` | C2b at `ε = 2`, `N = 24` | `h₀` to `h₀/32` | 5 imaginary | 0.00122 | 3.9968 to 4.0017 | passed |
| `R2` | C2b at `ε = 2`, `N = 32` | `h₀` | 5 imaginary | 0.288 | none, no ladder | passed |
| `R4` | C3 at `ε = 1`, `N = 24` | `h₀` | | | | unscored: its slot stopped |
| `R4` | C3 at `ε = 2`, `N = 16` | `h₀` to `h₀/32` | 1 real | 0.00231 | 3.9956 | passed |
| `R4` | C3 at `ε = 2`, `N = 32` | `h₀` | 1 real | none: refused | none, no ladder | failed admission |
| `R4` | T3/R4 at `ε = 1`, `N = 16` | `h₀` to `h₀/32` | 2 imaginary | 0.00136 | 3.9956 to 4.0047 | passed |
| `R4` | T3/R4 at `ε = 1`, `N = 24` | `h₀` | 2 imaginary | 0.366 | none, no ladder | passed |
| `R4` | T3/R4 at `ε = 2`, `N = 24` | `h₀` | | | | unscored: its slot stopped |
| `R4` | T3/R4 at `ε = 2`, `N = 32` | `h₀` | | | | unscored: its slot stopped |

The bound is the group's tolerance on a ladder, at `h₀/32`, and without one the tolerance plus twice the step error the `N = 16` ladder measured, scaled to the step (§ THE READ).

**Not run,** `R4`'s reads not yet started at its stop, 22: C2a at `ε = 1`, `N` = 16 and 24, `ε = 2`, `N` = 16, 24 and 32; C3 at `ε = 0.25`, `N` = 16 and 24, `ε = 0.5`, `N` = 16 and 24, `ε = 1`, `N = 16`, `ε = 2`, `N = 24`; P5 at `ε = 1`, `N` = 16 and 24, `ε = 2`, `N` = 16, 24 and 32; C3R/R4 at `ε = 1`, `N` = 16 and 24, `ε = 2`, `N` = 16, 24 and 32; T3/R4 at `ε = 2`, `N = 16`.

**Verlet's cross-check,** run at `h₀` at the seven points at `N = 16`, has no pass line and scores nothing; its items are marked passed and unscored, and read "reported, unscored". Its full fit admitted at C2a/R5's two points and the hexagon's, and failed its admission at C2b's three, of rank, 11 admitted slow eigenvalues against 10, and at C3, `ε = 2`, of match, 0.000352 off the mirror.

## The outcomes, kept apart

For the splitting, the scored scheme, as the terms list them: one failed admission, of match, at C3, `ε = 2`, `N = 32`, at `h₀`, in the floor's refit. No failed value, no Unresolved group, no run past `C̄` and no point without an eligible ratio.

## The splits, spreads and mirrors, reported unscored

Every fit file keeps, for each stored group, the eigenvalues nearest it, whether it was identified, and its split, spread and mirror, each absolute and in units of `b_g`, or its absence with the reason. At `h₀`, the largest of each in units of `b_g`, the full fit beside the floor's refit:

| Point | Class | Split | Spread | Mirror |
|---|---|---|---|---|
| C2a/R5 at `ε = 1`, `N = 16` | imaginary | 0.000875 / 0.0018 | 0 / 0 | none, by class |
| C2a/R5 at `ε = 1`, `N = 24` | imaginary | 0.00225 / 0.000671 | 0 / 0 | none, by class |
| C2a/R5 at `ε = 2`, `N = 16` | imaginary | 0.0138 / 0.00946 | 0 / 0 | none, by class |
| C2a/R5 at `ε = 2`, `N = 24` | imaginary | 0.0012 / 0.00107 | 0 / 0 | none, by class |
| C2a/R5 at `ε = 2`, `N = 32` | imaginary | 0.000397 / 0.000129 | 0 / 0 | none, by class |
| C2b at `ε = 0.25`, `N = 16` | imaginary | 0.00141 / 0.00837 | 0 / 0 | none, by class |
| C2b at `ε = 0.25`, `N = 24` | imaginary | 0.000235 / 0.000207 | 0 / 0 | none, by class |
| C2b at `ε = 1`, `N = 16` | imaginary | 0.00392 / 0.0148 | 0 / 0 | none, by class |
| C2b at `ε = 1`, `N = 24` | imaginary | 0.000422 / 0.0024 | 0 / 0 | none, by class |
| C2b at `ε = 2`, `N = 16` | imaginary | 0.0323 / 0.0313 | 0 / 0 | none, by class |
| C2b at `ε = 2`, `N = 24` | imaginary | 0.00117 / 0.00599 | 0 / 0 | none, by class |
| C2b at `ε = 2`, `N = 32` | imaginary | 0.000184 / 0.00015 | 0 / 0 | none, by class |
| C3 at `ε = 1`, `N = 24` | real | 0.024 / 0.00724 | 0.0509 / 0.0372 | 0.057 / 0.0456 |
| C3 at `ε = 2`, `N = 16` | real | 0.395 / 0.467 | 1.1 / 0.606 | 0.852 / 0.538 |
| C3 at `ε = 2`, `N = 32` | real | 0.23 / 0 | 0.664 / 1.47 | 0.478 / 1.4 |
| T3/R4 at `ε = 1`, `N = 16` | imaginary | 0.00321 / 0.00384 | 0.000523 / 0.00223 | none, by class |
| T3/R4 at `ε = 1`, `N = 24` | imaginary | 0.0017 / 0.000744 | 0.00161 / 0.00142 | none, by class |
| T3/R4 at `ε = 2`, `N = 24` | imaginary | 0.00125 / 0.000834 | 0.00317 / 0.00435 | none, by class |
| T3/R4 at `ε = 2`, `N = 32` | imaginary | 0.00122 / 0.000815 | 0.00039 / 0.000275 | none, by class |

On the ladders, at `h₀/8` to `h₀/32`, every measure was at most 0.0107 `b_g`. The fits of Verlet's cross-check keep theirs too, scoring nothing: the largest, C3's mirror at `ε = 2`, `N = 16`, 17.7 `b_g`; and at C2b's three points at `N = 16` three of its five groups are not identified in Verlet's fit, the reason recorded.

## Read after the run

The record establishes the verdict and its point. What follows reads it, and is not part of the verdict.
- **Where `R4`'s stop came from** (DERIVED from the record): in the floor's refit, the triple's three eigenvalues right of the imaginary axis agree within 3.1e-09, while the three on the left spread 2.92e-05, one 2.77e-05 from the mirror image of its partner, 1.40 `b_g`. On all the observations the largest mirror distance was 9.5e-06, 0.48 `b_g`.
- **Whether that spread belongs to the shorter window, the step or the dynamics:** OPEN. The point has no ladder, so the record has no finer step there.
- **C3 at `ε = 2`, `N = 16`, where M8.20 stopped** (DERIVED): admitted at `h₀` along this task's fresh directions, its triple 0.395 `b_g` off the real axis, inside the line at `b_g`; its ladder's ratio 3.9956; and the broken pair's arm red on it.
- **What the stop leaves untested:** in `R4`, the members C2a, P5 and C3R, never continued or evolved, C3 at six points and the hexagon at one; and the scores of the three reads it ran but did not score.

## The files

`record/` as the driver wrote it, each logged output at the SHA-256 that [`RUNLOG.json`](RUNLOG.json) holds for it; the run's console output, as the run's background task kept it, in [`dev/runs/20261210T182005Z/console.out`](../dev/runs/20261210T182005Z/console.out).

| File | SHA-256 | |
|---|---|---|
| `GATE.json` | `970a9b4b6f2f21de02831c25b89e275c659aa8081a8431457e65aeaac0c4b311` | logged |
| `OWED.json` | `a3d0c9923ef9526694fc342969c3f3e3f0a36457a1dbfad945e0ccaf7709a9a7` | logged |
| `REFERENCES.json` | `7dc710769568a3c8648a84ee048a9209a965f5bedee06b13c74632d4d8a3c94f` | logged |
| `RUNLOG.json` | `a9ea3357975f8df39f054139ee9945aadd538e5fd4a5544b184483eedd193797` | the log itself |
| `SCHEDULE.json` | `7d55e667e4c8369988d21bcbc039f47bce5e06bcc7410dd813f96fe4a2122a29` | logged |
| `VERDICT.json` | `e80063bed1d35322153421d754504475b32a7ee0ddc8d979f6bdcd74d34fca7b` | logged |
| `arms/kick/06_c6_R1_fits_1.json` | `29f777882434d2c4279dd53a633b0599edeff2808ba0e4fd4d2e6b9c0ec76350` | logged |
| `arms/kick/kick.json` | `7e20bc640ab61c1f149efa07619d14cde6abf33cec1985adc6106d531f9a7835` | logged |
| `arms/kick/run.log` | `9965db7ab993022de07df01f9095cc1c942031d0a8a58d6de27ba743bffe0754` | not logged |
| `contexts/R2/03_c3.json` | `2999b8652230675d19802d23887922a017b494b418cbd106ba7626066a23d78d` | logged |
| `contexts/R2/04_c4.json` | `55100dc76f793c2933e467e8759bb65730d9c5af1064f57fd3e666c6da71baef` | logged |
| `contexts/R2/07_c7.json` | `62147052b5a9e969fc372bba4e7367087f13fa1bcfd258b0d4792d5bd9da8970` | logged |
| `contexts/R2/08_c8.json` | `cf68c9f95dddcb237e1fa0532afb62a7001279ef4284a1bc490506248f8c5e0d` | logged |
| `contexts/R2/09_c9.json` | `750367bd1e413edd432ce795f36b2925fd75e5524638313631afc9e4897e17ca` | logged |
| `contexts/R2/run.log` | `995a79f0380eb03b6bfcb909a8850bfa2d87fa175091c3f5d3053582eddb9d98` | logged |
| `contexts/R4/03_c3.json` | `73e60b72a1eeabe9c5598f76ddd5f4cc49d09792e3024a6ed2d3c4d7ed74ea48` | logged |
| `contexts/R4/04_c4.json` | `353170c9c6ae9b338304bb38e40133be04336c377b94b1506dd0568830da25c0` | logged |
| `contexts/R4/07_c7.json` | `1c967d486a1a4f70ae9ffb147bb64b3f8505cced3d6d7e9138625e34d7820944` | logged |
| `contexts/R4/08_c8.json` | `40abcdaceedb54d6892bd4cd5abbc3319b93a463809ad7aa10d3e2f53d175563` | logged |
| `contexts/R4/09_c9.json` | `9a31380ab6a2c594501e450be1fdf27707e38a6a1bad1609164c365f1805d665` | logged |
| `contexts/R4/run.log` | `14b038c0536d9ccf3d2af12bac7ab85481207665deaab05dff22f4899a5baa20` | logged |
| `contexts/R5/03_c3.json` | `daef61dc73479e4c1ec7a413db661fbc7adef803ea03cb5c858315368f95046e` | logged |
| `contexts/R5/04_c4.json` | `2b1339e7d15272873b2a68f9f17811da4a4208595667251ba011b03f2adc8093` | logged |
| `contexts/R5/07_c7.json` | `5cbb4e5164f3136d966d796d20ea70228bba574f81f0d168a6d54cc0cf4e607b` | logged |
| `contexts/R5/08_c8.json` | `93ae738d994c8dae66f3d16ef98fdd425b2e5c19c8e703885903c4b9be0da1e7` | logged |
| `contexts/R5/09_c9.json` | `b6f974a46ec50efba08a55d7a8f6b428c0e4fbde748ace664a32cd3eed3f59d3` | logged |
| `contexts/R5/run.log` | `456d3495749b69551621d27a6437267a67349aaa811dbc2da7599fcb00fb07de` | logged |
| `contexts/gates_R1_R3/03_c3.json` | `1819b589dd52acc2e27cc9f283ab2fbd8f06bcd7ac23c70234859428936c959e` | logged |
| `contexts/gates_R1_R3/04_c4.json` | `a804e5a417049ca80965109f493b5d47f12b6a96dfac897e72bcf98da6806d37` | logged |
| `contexts/gates_R1_R3/07_c7.json` | `ea7a411466021481182fc130b1583a62963fe8b6ffecbeff23a2444bd6e71e38` | logged |
| `contexts/gates_R1_R3/08_c8.json` | `2f3030da1fd9b222494c624402ea5cba39b2c9e531dfaa20d4cb46764a0da557` | logged |
| `contexts/gates_R1_R3/09_c9.json` | `21cb2a337c6470b84ac6488c5ba723e19b3ac81b371fccc1244edbb25a4ea42e` | logged |
| `contexts/gates_R1_R3/run.log` | `71103eae6a11edafac61ee2796be3047b2e60b174730239f516df2a69a1e2b2e` | logged |
| `contexts/gates_c1_c2/01_c1.json` | `bc8ec5880b101c958fc385ec9947b2c004a213b80e4ad8fc2861054bc7c6b111` | logged |
| `contexts/gates_c1_c2/02_c2.json` | `67f8ee9b632d4df5ed2aa80863889ddcccd851bf1e7355c51ff0165bedbe9144` | logged |
| `contexts/gates_c1_c2/run.log` | `5c9fd3b49170a62b7976b7c9bff4d2356523a8663725e1a7a6b387744326d8cd` | logged |
| `contexts/gates_rigid_16/05_c5.json` | `04307cb1adbb973b19f8f1a8773b58a75898b4f1114a874cefe7aa3f5abfbb11` | logged |
| `contexts/gates_rigid_16/06_c6.json` | `a6946a4438ca9d288a635eb88bd28c462a23d552a877310a433b142d1478bc33` | logged |
| `contexts/gates_rigid_16/06_c6_R1_fits_1.json` | `beebc2582610a469ef1736bfef9623937bb2e0e89904672af88e06e5e636bf9d` | logged |
| `contexts/gates_rigid_16/06_c6_R1_fits_16.json` | `7692ad4c52dce0a717043d319370e85176d6dc1a0dc4763e019c1b191899b9ae` | logged |
| `contexts/gates_rigid_16/06_c6_R1_fits_32.json` | `cf2c2f2562348e650fbcc82431934e0e75403851e999060a80444dc048cf0207` | logged |
| `contexts/gates_rigid_16/06_c6_R1_fits_8.json` | `d4c017b9b0c2489ea5f826021c322cb9e44f434a3e1c502a337fbefaf11d20c7` | logged |
| `contexts/gates_rigid_16/06_c6_R1_reference.json` | `cc6338d48f451e421923fe426f3abc905934a97b0ad81d4001b926e275634689` | logged |
| `contexts/gates_rigid_16/06_c6_R3_fits_1.json` | `3019a257f3acaaceac7d11a93d1e80c307c636f4eafc17ba7671b7270cad9aac` | logged |
| `contexts/gates_rigid_16/06_c6_R3_fits_16.json` | `0eb572600dca34df39256f3938ad3ac0f71862979641b23ae6bb1462a2b64c43` | logged |
| `contexts/gates_rigid_16/06_c6_R3_fits_32.json` | `4c960cebd2f15f9e7ea5317888377eedd8b6b98c8ff35e1556cddfa20ea53ec5` | logged |
| `contexts/gates_rigid_16/06_c6_R3_fits_8.json` | `5607745f8152062b1b6150594bcb1859a85057a168898fe756862358002f3e1a` | logged |
| `contexts/gates_rigid_16/06_c6_R3_reference.json` | `07af6b3f7ce6f7bc063eae68b43a4d9e37a029d535b70dcd53e1132a596d2e38` | logged |
| `contexts/gates_rigid_16/09_c9.json` | `89759afdd83e323c2708c588de749872268251f4ffcf0b399613602116e7fb78` | logged |
| `contexts/gates_rigid_16/run.log` | `bb6779e5c578e3e163ee3d59b09ac7d27f23a9b77464b3cb140768e95c3637b5` | logged |
| `contexts/gates_rigid_24/05_c5.json` | `689f988fb92629991474fd8f2b0ba4a86fcae095d29d5ce2d6710c5a8a8494e2` | logged |
| `contexts/gates_rigid_24/06_c6.json` | `6313160c3177326d244e3599cde3d56fe27d5015f7b6944609b3b7678db24162` | logged |
| `contexts/gates_rigid_24/06_c6_R1_fits_1.json` | `02042c03bee018648b593249114e2908efcd6e7ca314d4c5d4a80092b1381bcc` | logged |
| `contexts/gates_rigid_24/06_c6_R1_fits_16.json` | `90638a0d80cfc7a19f7eacc37619122b4ec04d59f50be11cdc8fd9385e0b6e39` | logged |
| `contexts/gates_rigid_24/06_c6_R1_fits_32.json` | `e88faea62eef007443f0234f7a5fc554dcd22999fe107ed702a208661aea4fba` | logged |
| `contexts/gates_rigid_24/06_c6_R1_fits_8.json` | `ca4573a00e6df5138a9271d841e82016c6177c0bd2088f80bbb79da1251c321d` | logged |
| `contexts/gates_rigid_24/06_c6_R1_reference.json` | `bc06e457a006df9bcccb6b8e4c28a677ca464fa82638a1ce890724be8ec49c72` | logged |
| `contexts/gates_rigid_24/06_c6_R3_fits_1.json` | `c09546c3e8e30fe88dc02b8345e6c1a047a20c27eff9e5fec74b3315a136f42a` | logged |
| `contexts/gates_rigid_24/06_c6_R3_fits_16.json` | `1de5bc06edf7950d86014d087964a08c9c8c9ac75bb9901f6efa4cd075b93dfb` | logged |
| `contexts/gates_rigid_24/06_c6_R3_fits_32.json` | `b4dba6984ec30e947ab1079b44815f409bae9981d4589456b5bcc0096904106f` | logged |
| `contexts/gates_rigid_24/06_c6_R3_fits_8.json` | `cea5650df02b5fff7a04f8340acbef2bab74dd8c8b19b7acca554eaf50ecb8b3` | logged |
| `contexts/gates_rigid_24/06_c6_R3_reference.json` | `72eec2bd645a1ce391df76ea52f87154a6f0732fa122da74a9501ffb3029a140` | logged |
| `contexts/gates_rigid_24/09_c9.json` | `22e7a3d56bf100ee1847d4d74e4559e90cd2567d803a5e97630ffb60176a1740` | logged |
| `contexts/gates_rigid_24/run.log` | `4c39fe5547ae5fc43d0600e5160482d0eeb78b2068ddc0e9b384b093d99df4bb` | logged |
| `continuum/16/R1_0/continuum.json` | `317dc50b8ea1b85c32b4baf87b4fba7e7aaf1f89b38b620837a2de358722f3e3` | logged |
| `continuum/16/R1_1/continuum.json` | `dd9194aed8a6bec8925813aeadbc42f5e731cf59aaed8dafda98fdf2e9d9b8ca` | logged |
| `continuum/16/R1_2/continuum.json` | `15b8c3e080c154bca98e2edf47f0e462a47b76f2a892bda5ea28be1494f03887` | logged |
| `continuum/16/R1_3/continuum.json` | `66e4fc6724d1c842bccead9704ce27c9745c61c48a03b8da3eb17b28a346e0fc` | logged |
| `continuum/16/R1_4/continuum.json` | `992a3031d0f7990a5921ec3b5cd895a2ccba1f7512b8cc3e727afd17758f4a72` | logged |
| `continuum/16/R1_5/continuum.json` | `55b243e6299cfc0682aabc44b7097ac594abe1b697ae2a0a98efaee01f499eb7` | logged |
| `continuum/16/R3_0/continuum.json` | `e7e17d4369274989f747c917ae710b727173c1829159e5526d7a0b4596639fa2` | logged |
| `continuum/16/R3_1/continuum.json` | `62b646f959ea0cf26fd2ee7a1c15259189fc7fa3758d92c070feae56edf73d56` | logged |
| `continuum/16/R3_2/continuum.json` | `10ff6c447427dbfcb54016807588ca0a05e27b6b86c8957bdca662368e2abd9a` | logged |
| `continuum/16/R3_3/continuum.json` | `dbe9e31118b4afe430bc5a6b40e1a6c99ae43f34d971d2978eb3e02da7aac292` | logged |
| `continuum/16/R3_4/continuum.json` | `abbb42530d33699b2f5a6db0b9da915ca435344b743bb2f9bbd8334516964779` | logged |
| `continuum/16/R3_5/continuum.json` | `bc483d6807f5e0d1136acd52f3367b0765c9547c0076810f38febc9ac4f8e8a1` | logged |
| `continuum/24/R1_0/continuum.json` | `711c31bf693ada9ed05b7ade9adbbd21e01d6d0981862ee29adafb717f398801` | logged |
| `continuum/24/R1_1/continuum.json` | `983e625ce9c8fcfb30bd2c2ecbabb92b1ebe36168511b4cfdda5c9391eeb8734` | logged |
| `continuum/24/R1_2/continuum.json` | `f87400172733e5afc27cfe355a257313241e7d1771c2922eaf473423b67ce649` | logged |
| `continuum/24/R1_3/continuum.json` | `a60e9d09fcb3022408ac7f87f1c3bd9614a4e63c92860c9b0c0683a0de0ae7b6` | logged |
| `continuum/24/R1_4/continuum.json` | `c6fef1cdb6838ab02396d89a06529eb88e0b3014fa690b0dc65cbeb5670ba175` | logged |
| `continuum/24/R1_5/continuum.json` | `8b56d5b2ce894e9cf4714d631977c6f0425a76be2d6e0c05ddac6fe77b9d6bea` | logged |
| `continuum/24/R3_0/continuum.json` | `a5665fe3392e54596b614eab3b5231dffa568b3812aae4800d2cfe2046e8c46f` | logged |
| `continuum/24/R3_1/continuum.json` | `b3da2529b094c1706c6d3b2736c2d39e96aa3953fd4eab4291f5fa6b31b9ffc7` | logged |
| `continuum/24/R3_2/continuum.json` | `609fa48cb4c60f7848717d00c1d1895c2bab06ef66409e847d74f7b714170c79` | logged |
| `continuum/24/R3_3/continuum.json` | `241f94045332e8717e657402cc6602d01ef01323d63e147cf2b326750980e211` | logged |
| `continuum/24/R3_4/continuum.json` | `4716425abf5e23705b49b3ce95e7caa6b5f749c59d8b124e0c9b54157b430f2b` | logged |
| `continuum/24/R3_5/continuum.json` | `12a42945cbeba3dfa95dc44d15dd42fa4141c17444745643130b69b2b83ab5df` | logged |
| `driver.out` | `0438abccd389276e73d88f0f03a3bd0b0d7de3fac5cd7f1f35afd34fcbe4a4c2` | logged |
| `items/arm_kick_common.json` | `9aa806bd97ba3b5fc694c3b77645663de1cbaa68927693c9b02eb6cabbce8e1c` | logged |
| `items/context_R2_R2.json` | `5acee2bee4d82cd0e0f064f63b1044124282fa5aeef01db30dbde3a684804168` | logged |
| `items/context_R4_R4.json` | `2f09df6727e750b715d684c2f4a28d04efe1bd1494c2eb782cbeea541880ae65` | logged |
| `items/context_R5_R5.json` | `15b15427f61368958364f903ce926989e28ebd4702033390f496692eff58c4af` | logged |
| `items/context_gates_R1_R3_common.json` | `2083bdc29f16435849799a75e58a710fd6daeee87a33c0dd6e831e91a24fc211` | logged |
| `items/context_gates_c1_c2_common.json` | `3b44b2390c0184104e83b0584f010745aad3fd1430d6fcc79e68d04b57e591fd` | logged |
| `items/context_gates_rigid_16_common.json` | `060f3ef9932cdc6dfff07149fc86ccb823df8068fade4d1e55d0c8a83a744223` | logged |
| `items/context_gates_rigid_24_common.json` | `fd2e813b03c56501818149c772e3a34110b9c99f13367540114402c7b376acde` | logged |
| `items/read_C2a_R5_eps1_N16_R5.json` | `b822ccd64308a69496e379e8762fe5243cd32c00474a2f4ac38792c59170eba6` | logged |
| `items/read_C2a_R5_eps1_N24_R5.json` | `491309d52b57b8b231317f3c5b819c0b57aab1e3560f31ee2d03efdf6457a15b` | logged |
| `items/read_C2a_R5_eps2_N16_R5.json` | `128d56e10b9dc2bdeffc4401ab2e9e3f82f02704239794b96c091d77e317b48a` | logged |
| `items/read_C2a_R5_eps2_N24_R5.json` | `6e8718b7c489f3d4442a1c6d0e7adbfb33f739716b761fcf3b82bf6187442b07` | logged |
| `items/read_C2a_R5_eps2_N32_R5.json` | `8506bd4aaf121cfe80da785863b5a413b67fd1ebedff7f12f370734841aa2722` | logged |
| `items/read_C2b_eps0.25_N16_R2.json` | `dd382abacd249154a3c8e305435db750a6a4ae23645a6cc0ace497c43a7aa727` | logged |
| `items/read_C2b_eps0.25_N24_R2.json` | `01364caad73045c20ffcf8470d6e03ffe5a41431290896409ca2e43d344cd57f` | logged |
| `items/read_C2b_eps1_N16_R2.json` | `f409ef5b899497baaa6c3832d871b4facd6882492ddfe663be7d1610024e956a` | logged |
| `items/read_C2b_eps1_N24_R2.json` | `c6a118382aec7ca629a39e2fdb7d346a5777050ae0ddd1856714226e5f0b8093` | logged |
| `items/read_C2b_eps2_N16_R2.json` | `a04a0b320cb02a8f0256d73a04ae86575740a22a04a52c85ae499fe76c350db8` | logged |
| `items/read_C2b_eps2_N24_R2.json` | `cb229be6958f2d979c59e99f61752b3da09075e43008894ee387d4d124f1afbc` | logged |
| `items/read_C2b_eps2_N32_R2.json` | `24feedd32e5b83a0a9f61fa991cdfedfeedc3457e42124204a64a1005e96ff0e` | logged |
| `items/read_C3_eps1_N24_R4.json` | `b9325ae54f84acbc81d5e75a4f94e5216cb659f771225e56edd5ae29e7b4fd42` | logged |
| `items/read_C3_eps2_N16_common.json` | `77a955a2a9bd63fda9aa7de3b92f8f39502000680ac229f61830042789198835` | logged |
| `items/read_C3_eps2_N16_slot_R4.json` | `cec076439730e185ac27e83d1bec1987dcc6196b467743acb7b6dbc6d5a1b32f` | logged |
| `items/read_C3_eps2_N32_R4.json` | `b3ef2714c9c38650f30b9bab5c1bdaf8d350f628565da750b26bf24b48e1c45a` | logged |
| `items/read_T3_R4_eps1_N16_common.json` | `b9aa830a738e34789ec03fef8feeab43a3be504cd40436c3794d71108da40c42` | logged |
| `items/read_T3_R4_eps1_N16_slot_R4.json` | `04959bd82c4ebe63e1c6add4cd1947f415688ca300408662054b546463c1f26d` | logged |
| `items/read_T3_R4_eps1_N24_R4.json` | `37113f39966d5d2a75a62ca5db34be7b91a9cbaa28bdcbc1912740362e7df808` | logged |
| `items/read_T3_R4_eps2_N24_R4.json` | `639254bcf3f59338c4e0608327fe3a776f31a4223d341cf450233ba019003728` | logged |
| `items/read_T3_R4_eps2_N32_R4.json` | `dcc157eca8ee49f2948ae5e267b4cc4d3c05f66c970733b135e86c55ac5111ba` | logged |
| `items/score_read_C2a_R5_eps1_N16_R5.json` | `4878744f1b58f00fda7edf58476c2e6639d85e08609f7df62df1d051ff4743ff` | logged |
| `items/score_read_C2a_R5_eps1_N24_R5.json` | `7468366fde7870b4d77a126ef2585da648d2c9861fd3b2a0e9dc76605eb6b403` | logged |
| `items/score_read_C2a_R5_eps2_N16_R5.json` | `acdff878c9e4704cd148fe3e0f62709090aabb7c0c46b90f82d2118e3e584bbe` | logged |
| `items/score_read_C2a_R5_eps2_N24_R5.json` | `dc5c6a2b101336ad96634e0df5fa1368325a66d35edb94eaa9fb44a8df6f0f4e` | logged |
| `items/score_read_C2a_R5_eps2_N32_R5.json` | `55528d133beaacd25d6ad327d6b6cfcf7006658ca21b3207e7b51c7cab726c7d` | logged |
| `items/score_read_C2b_eps0.25_N16_R2.json` | `776cac9ad5ed5ca6c8bae99d1eec4447f1070105b010062034e514dfdc370bdc` | logged |
| `items/score_read_C2b_eps0.25_N24_R2.json` | `7e2fd1a93e3a18bbc2cf8345a5c9b688c4593a67c144c2741bee1e479e6435ed` | logged |
| `items/score_read_C2b_eps1_N16_R2.json` | `e7cbdda1a164de83c2d729fcaf612c9f7d974695b9c47b2626a52560c7a9efb7` | logged |
| `items/score_read_C2b_eps1_N24_R2.json` | `12bdbea67435488c188d936d69978022d386e89eb07955512847b97108d7b04c` | logged |
| `items/score_read_C2b_eps2_N16_R2.json` | `9b1220ac644e6c73d2cd3531b87caef4670f58136b6a98ba2eed12710ba415a9` | logged |
| `items/score_read_C2b_eps2_N24_R2.json` | `fd98f7c49f9870acb1cf597bbfadf9895ebc25c67a28d71fcff9ca81d9d357e0` | logged |
| `items/score_read_C2b_eps2_N32_R2.json` | `3ad49441f9a7b9232d9d444a2f6d899bc1f10359200b456315d743be968035ca` | logged |
| `items/score_read_C3_eps2_N16_R4.json` | `ca1d897f4177b29a7d22b1959daf4ef929932643b88b84e34eb46fbfdbbc9995` | logged |
| `items/score_read_C3_eps2_N32_R4.json` | `5617726952d7b3a8cfcdb81ab74cb434b82f79b2d70aa339ac4b06be725f355a` | logged |
| `items/score_read_T3_R4_eps1_N16_R4.json` | `f284480dde1fc2c7378be5f99f2b86e08f08e1127ee4bbb35260f1a875c1b1fe` | logged |
| `items/score_read_T3_R4_eps1_N24_R4.json` | `2a14a382378e3d47e31ef10b007ac7032fdeac24f3e54a48a92e01e478f41c9d` | logged |
| `reads/C2a_R5_eps1_N16/fits_1.json` | `3bf2d382045ccadcdb4bf883f24cecca0568ae8b75bdd41efc2629d9cd5cd86e` | logged |
| `reads/C2a_R5_eps1_N16/fits_16.json` | `d5eb151d7fbaf57b2a00509d164ef28f6003436ac2166b27392cb2607912201b` | logged |
| `reads/C2a_R5_eps1_N16/fits_32.json` | `8d4e7e62656e084af5fa4f09f52fdcd38461dc45d761075af96e7537d51bd6a7` | logged |
| `reads/C2a_R5_eps1_N16/fits_8.json` | `1dda9d3649733a550fd8cd00d07a18b664ee8b07df0efa80037fcb2949514542` | logged |
| `reads/C2a_R5_eps1_N16/fits_verlet.json` | `eb457fdf6847565603f4403d14a77c3a171bf11cd956f604dd849144ee7af726` | logged |
| `reads/C2a_R5_eps1_N16/fixed.json` | `43fe3d3d4c82e7adf4c0101b8eae1bf5e46c7c1fb7346a4cbdc9ef0e3dc6706b` | logged |
| `reads/C2a_R5_eps1_N16/point.json` | `af0a8ede490411b0ae8658e851c2414c376b2b13f8424994a5d075657a357368` | logged |
| `reads/C2a_R5_eps1_N16/reports.json` | `445441ee4a6354f81e6d7838ddf4a32cc10a214815f2584db52aa885aa7484e3` | logged |
| `reads/C2a_R5_eps1_N16/spectra.json` | `6c62eb843e4582ac573268e09bdc99345c9eb9cf4ccc7fd3436a5f930a9820c2` | logged |
| `reads/C2a_R5_eps1_N24/fits_1.json` | `156095de9d6921c0138307da6fe67a35490a08b81642ff144514d8f1b035b44c` | logged |
| `reads/C2a_R5_eps1_N24/fixed.json` | `1fcbc07145475b3dec2b65fa125988e65b1c177ad678a4fca3314e050b7cf6e8` | logged |
| `reads/C2a_R5_eps1_N24/point.json` | `502ea8b308cd77bce2f761835f2a4842a9353c85f30e0a8fdfea3de407019ca7` | logged |
| `reads/C2a_R5_eps1_N24/reports.json` | `1da9282197d855629fc397ecbeef37ab749b195419e8685d5411e0dacd1df0e3` | logged |
| `reads/C2a_R5_eps1_N24/spectra.json` | `f4e61d063824bac528259d6f119bf156a127eea56d33c7502707748e0cdb77fa` | logged |
| `reads/C2a_R5_eps2_N16/fits_1.json` | `4330447892222788b653efd319b0b2758538be30cd806d2dbdcc937b9517fe03` | logged |
| `reads/C2a_R5_eps2_N16/fits_16.json` | `114f48bb1e83117ba43618c75fbd948e04a3d7e24d7a4f1a806031b1c062b03c` | logged |
| `reads/C2a_R5_eps2_N16/fits_32.json` | `02893af9c4db72ac5b1abba9553aff1bec57c60a4e2a699d57e872dd5b42263f` | logged |
| `reads/C2a_R5_eps2_N16/fits_8.json` | `30a78bd836b3099ec0f12865c5f9e27bcf17543f609b223eedbfe36bc7d4d727` | logged |
| `reads/C2a_R5_eps2_N16/fits_verlet.json` | `a61c4776fbd131a057d7df4d95de024ce20eae1b492b2cdc4de97fcf5c4b627b` | logged |
| `reads/C2a_R5_eps2_N16/fixed.json` | `1da8beb08fe12d6f95eb5364d5b843efadfcc2a5b4fd09b8d76fb90ac14f923f` | logged |
| `reads/C2a_R5_eps2_N16/point.json` | `c9c656f52f5261487c001e981c71134979d695f4796d960ab8fd8834afa7f30b` | logged |
| `reads/C2a_R5_eps2_N16/reports.json` | `996412d06f102dc5554f1a8ea15e2886716885bdb89eb690db6bf6eae7630bea` | logged |
| `reads/C2a_R5_eps2_N16/spectra.json` | `e4cfaffdd71bcf5262190f325a1e6a3c95a01abbd53917cc0712479a8f473714` | logged |
| `reads/C2a_R5_eps2_N24/fits_1.json` | `6b6bd35b8aebd71f70275f1f5f91fcdf45f94fd71cfe3807f77dae9c05c89706` | logged |
| `reads/C2a_R5_eps2_N24/fixed.json` | `4fb3b6ff378d63998777eb47e175eac865a53e5884bb8eeb46097f9f677915e7` | logged |
| `reads/C2a_R5_eps2_N24/point.json` | `d24867f713f1894c88214dffbe233b32c7f68cb8df4793e18c570e17ed543fa2` | logged |
| `reads/C2a_R5_eps2_N24/reports.json` | `473e4db65a6d2e5c2efbf7920c9ebf48b835c92a58c1fdeacab342a41a3237cd` | logged |
| `reads/C2a_R5_eps2_N24/spectra.json` | `fda1264577088fed60c8eb0f1e50a329300ac1dd802ca41a307a617288692aee` | logged |
| `reads/C2a_R5_eps2_N32/fits_1.json` | `980b7fc14f620306746bb27cb79b2cec75b76d7d2ab6c79ac4cf3cdb72cc8cac` | logged |
| `reads/C2a_R5_eps2_N32/fixed.json` | `7d122cec91b8a0e5172dda5d5e1a59198d415aa5506438e01e8d8db4e56de784` | logged |
| `reads/C2a_R5_eps2_N32/point.json` | `287c205a1b97735ecd9069e5263a45892edc1d8b3e31d8e19de5741a730c6377` | logged |
| `reads/C2a_R5_eps2_N32/reports.json` | `f742e1b2dcd78f436e648c9f3b8bdf1e256322acda348bfada3e5f16fffe55fd` | logged |
| `reads/C2a_R5_eps2_N32/spectra.json` | `f7168687099b706eb825819d6cb33a7e3f74fe862d28567b103f3fa606ec8552` | logged |
| `reads/C2b_eps0.25_N16/fits_1.json` | `420a93b85d3526f7fe141551f6dee304731ab82b2318a820e6ecd93aa200215c` | logged |
| `reads/C2b_eps0.25_N16/fits_16.json` | `7b8a0675ef54cc3e373929323e091fed6d4886a9a32d255f55bb0c044c22fe5e` | logged |
| `reads/C2b_eps0.25_N16/fits_32.json` | `6c6419a0e6c7b5b2c68e93266a201d1acdd529c3d2fc4d569e655b5d1bf6be17` | logged |
| `reads/C2b_eps0.25_N16/fits_8.json` | `56c2bc3081341ddd84ce62b3833c5554caf5f7f77332836546e3884f4cb3897a` | logged |
| `reads/C2b_eps0.25_N16/fits_verlet.json` | `1f54277fb934cc75878250b7f6d049d13b3572c44a934f8ed271fb28543c169d` | logged |
| `reads/C2b_eps0.25_N16/fixed.json` | `dbf8c25960ead2efb9cbbc02a7727b00fded2da5191e3054b9e44c953b573fe2` | logged |
| `reads/C2b_eps0.25_N16/point.json` | `c32979264a634dff13ed1624d414467140f6f0cbc55fb730ba05d08cb15735f8` | logged |
| `reads/C2b_eps0.25_N16/reports.json` | `9043887c0de6bea88f3638326385b474b800e8e5624d941abc5cfe0be9c8934e` | logged |
| `reads/C2b_eps0.25_N16/spectra.json` | `0e58191f3e0f17d28270e3165ff7f379c101ff5eaae94462acf71ee16ae66d76` | logged |
| `reads/C2b_eps0.25_N24/fits_1.json` | `1e25d717a2d7e04270bd8bb9b5586943703f84ba93d090d31c822625a1571de9` | logged |
| `reads/C2b_eps0.25_N24/fixed.json` | `b408270015568cc32bde493210af1996133297703657b6bea8e2be138761ce0e` | logged |
| `reads/C2b_eps0.25_N24/point.json` | `ca05d92de93b58d9b86d36df454f023a34fa38f1779a10289bfb0f2a9919601b` | logged |
| `reads/C2b_eps0.25_N24/reports.json` | `fcdb8a8336282d7d855f988366efc8e42e2e051938a40d046c9676f3d9fb649a` | logged |
| `reads/C2b_eps0.25_N24/spectra.json` | `be4d804c81b899888f3d8f9c4b662fb21c8807506f64246c095d1a4434272ec4` | logged |
| `reads/C2b_eps1_N16/fits_1.json` | `297a26de7865c4fbe32edbedf459ec6f32b3d2b07d69f0ca8c31133e82b9775d` | logged |
| `reads/C2b_eps1_N16/fits_16.json` | `bc9169e5c9515455a410ba6e682220c3d446be2140093c77a7d80b455bd4fb99` | logged |
| `reads/C2b_eps1_N16/fits_32.json` | `c8585bc85d878f6019ba5833295bf3ca47c6783e8ec744ad22935e4adbaa9220` | logged |
| `reads/C2b_eps1_N16/fits_8.json` | `9ce79585b1206fb28ccdd0f9efc937590ae7b0eb61b1b515e19b2e08abacf9da` | logged |
| `reads/C2b_eps1_N16/fits_verlet.json` | `42c58a72005fb39a663eff494e68fa337086e1be52924d5e33aaf7cd14ef0d14` | logged |
| `reads/C2b_eps1_N16/fixed.json` | `8b5438bec9884afe34d3395d2be1e83b21afb2b5e4b61ce76dda90216629e728` | logged |
| `reads/C2b_eps1_N16/point.json` | `b466b0c55532abff744dbac34b961a9112d8a9863e1b7030f811d9e8e970f71b` | logged |
| `reads/C2b_eps1_N16/reports.json` | `3471e37890e008491ef54a1041aa675fb12078b3f6eb6659b3c216834cc30737` | logged |
| `reads/C2b_eps1_N16/spectra.json` | `abfd5936a67360a2128853e6ab885c272fe7b344ac51900907f81f3e62a266af` | logged |
| `reads/C2b_eps1_N24/fits_1.json` | `6d466d2535ae98ecda05e5bed5bb3ac5367c3dd968abad5def06f0e299f21588` | logged |
| `reads/C2b_eps1_N24/fixed.json` | `9a81b70e3da883d4a8dae374c07c96b2f67236e84f34ddc10d6629c0bbbb273b` | logged |
| `reads/C2b_eps1_N24/point.json` | `66ec71b6db4af9ac1c522858b650e5f780bd7494c8ad72eb08830f67510000da` | logged |
| `reads/C2b_eps1_N24/reports.json` | `60b97219ce683de82f7d5aff534ef2e5c6844b8fc58ab852b0d9e736bd9472b9` | logged |
| `reads/C2b_eps1_N24/spectra.json` | `b9aa3218decaa6954efd8297a96bda1e7ffbb93d0cbc803c3d406b07f565a976` | logged |
| `reads/C2b_eps2_N16/fits_1.json` | `215e29612f387315be4c3e91bcf8c88b49363ae0e94ccd70571c91e60199b832` | logged |
| `reads/C2b_eps2_N16/fits_16.json` | `f68a51772a96175e9c586895d0bb818d2c71fb100d3843efdc8d0b7695896c8d` | logged |
| `reads/C2b_eps2_N16/fits_32.json` | `4e45db78446efa120c441bb7118ddf7c4819d3b8ba62d1a6e20b8568a0f789a9` | logged |
| `reads/C2b_eps2_N16/fits_8.json` | `5872d2d540ab26c086c1a25fba47372149b8f69d48b44530e3f5300db87b70f4` | logged |
| `reads/C2b_eps2_N16/fits_verlet.json` | `07b56c147cacb43a44ce33b98f3b22f9545a30a9405d46571fe0a62429e55b60` | logged |
| `reads/C2b_eps2_N16/fixed.json` | `12f329e9165bcdc1c84289591cfd92c7aac73c6124236439439de6530b04d699` | logged |
| `reads/C2b_eps2_N16/point.json` | `3c0e835860d82b3533d1aaf70bbdcc0344e219d7986e9bfa8e70164a9ea70743` | logged |
| `reads/C2b_eps2_N16/reports.json` | `58f972f3c98bc6b3406dce9f0bb57ae869339a152870009fbeacae9ace3fa1b7` | logged |
| `reads/C2b_eps2_N16/spectra.json` | `867128202aa07134e47779d6dcad0d18b6e1d4123aa13657abe408b5930d8a1d` | logged |
| `reads/C2b_eps2_N24/fits_1.json` | `624172f53ecd707318fdc203602004c1cc773245d563c074e2a189dcf6855f3e` | logged |
| `reads/C2b_eps2_N24/fits_16.json` | `a407ab78dfd7ea9fd15a5a0aced855ee915766d4d250c07ec43003a8016e03c4` | logged |
| `reads/C2b_eps2_N24/fits_32.json` | `2547b3b8d0d0219cb8afdf79405293a0e0166ff2e738338bc060d1f8497ccfef` | logged |
| `reads/C2b_eps2_N24/fits_8.json` | `635575119a2f65c1e413a0a1ba7f632d4d021fc601c1a2ba0d09609e0d82d144` | logged |
| `reads/C2b_eps2_N24/fixed.json` | `5dfd543ac15249a75d7fbd1cbb89b7e8e9f405e97997517ac5104f48f7941ae6` | logged |
| `reads/C2b_eps2_N24/point.json` | `30b5805d8b3d8554f7522db621419f256d38c645b94d833ea5205af8857b3a8d` | logged |
| `reads/C2b_eps2_N24/reports.json` | `841e794c280273864dba4df3b9d55a962879bf904ccd92ef5194bc2e66cd5070` | logged |
| `reads/C2b_eps2_N24/spectra.json` | `a5e9d88403009554f9e5df7967ae6d89b21a9422ef984b472d6473834b132a55` | logged |
| `reads/C2b_eps2_N32/fits_1.json` | `7991c56528d24d3fcad97df862ea4ecbe75d3821964e69a3c8746b7c1cfd538b` | logged |
| `reads/C2b_eps2_N32/fixed.json` | `30674c82207830588bb25feee2a1a2e87b5b58d23feab81e5357e221320f561b` | logged |
| `reads/C2b_eps2_N32/point.json` | `2f24333b3960cfa86d705304d2cb0037fa0c54b88e2e818976b9e91b3ed0dab0` | logged |
| `reads/C2b_eps2_N32/reports.json` | `172ee285b57482786b85fba06d1edef354d56d05e9c08b58a0392cc4cd23eb45` | logged |
| `reads/C2b_eps2_N32/spectra.json` | `478dd1871d33d805abdda8616635b557dac4cc06dea5cb8be53ad7a9fe9b4119` | logged |
| `reads/C3_eps1_N24/fits_1.json` | `1b55237df8f923ba3513670d17636b6fe6141b2500d7fea09e9f24f35e963679` | logged |
| `reads/C3_eps1_N24/fixed.json` | `a724ffffd88e74fc30e8e8024c121f9a7277c9aca4677adacf6ab4c105e845fa` | logged |
| `reads/C3_eps1_N24/point.json` | `510f393a296b6ef26deda32267eb83ae6f5a5c604146930085bdf2152e46c10c` | logged |
| `reads/C3_eps1_N24/reports.json` | `ed4fce06df99a3d2e6a3ec18770e32ea04881231ccda88d46b4b0697c2acb6ed` | logged |
| `reads/C3_eps1_N24/spectra.json` | `2183b25e4023e5acbc763e4d3e6598a7418219b81a5f3da27154444b284977e4` | logged |
| `reads/C3_eps2_N16/arm.json` | `5ab9d81327de59eedfda0729d55831ba04cdddb8371169e93227b57a97d4bac9` | logged |
| `reads/C3_eps2_N16/fits_1.json` | `8c35b864b56bba113a495da9fc16b6e865038171c043157602d41c18ae2f29d5` | logged |
| `reads/C3_eps2_N16/fits_16.json` | `4e5461f4142fbd45cda1844d5d3b5de638df5a7b60a7561e14564d0f1b4752ee` | logged |
| `reads/C3_eps2_N16/fits_32.json` | `4be8e365f45299849491126b85b67d4aa2b5a3fb0ed0095c7aed891e5500cc95` | logged |
| `reads/C3_eps2_N16/fits_8.json` | `389b351e5f3b18118f8399841d0ae9654234c367c9a3fe84a24a027307e7abab` | logged |
| `reads/C3_eps2_N16/fits_verlet.json` | `72e477f1386a0704113a86c52fbc068e99b5149c153c83296ac4f6a4c58c873f` | logged |
| `reads/C3_eps2_N16/fixed.json` | `c96ab5ce12ac538fd7853fc26ebdc91da36366666000a051d9a63133afb9dfe2` | logged |
| `reads/C3_eps2_N16/point.json` | `3bab02cb13a8dcbe812724f4af43b8b2839d0a6a14ff429e29703e48dab536a8` | logged |
| `reads/C3_eps2_N16/reports.json` | `55e0017cbca0e7e0f852f978476ce2ff48ec0fd44ee5005093eb896de9da9140` | logged |
| `reads/C3_eps2_N16/spectra.json` | `3fd20516603d379d0a51cfca20c3175d794fae77ccf51e08c62f096fea16f9b0` | logged |
| `reads/C3_eps2_N32/fits_1.json` | `88a5562900a51e5df286714c64483b892e35d8d6e8b4e24d7ff441418809dd3f` | logged |
| `reads/C3_eps2_N32/fixed.json` | `7d64b6ec24aed75735a04246343dcacfef054e8f5b15130deee1bbc4cadf49ff` | logged |
| `reads/C3_eps2_N32/point.json` | `6190d2ac3ea680f674745a341b59b4fdcc3bc1dd405f2d4c78a84b995aacd291` | logged |
| `reads/C3_eps2_N32/reports.json` | `beffe0c3b117b0ddbd95786e1a60d702754d6956c748bc0b9fe6f07f6b3e6bd8` | logged |
| `reads/C3_eps2_N32/spectra.json` | `f32516c35cbc6d33588db9bc50e8cbe12ed585f3b10ce55d454fb7df42724494` | logged |
| `reads/T3_R4_eps1_N16/arm.json` | `2eefcb903a9fd84abf35ccd3f7bf02ee1467159b8d6b6a86e63ff1b0efa48a5f` | logged |
| `reads/T3_R4_eps1_N16/fits_1.json` | `4852d22a5b186250ba3dcfac452ee30cdf959fdd3ca6106581221a294a78a82c` | logged |
| `reads/T3_R4_eps1_N16/fits_16.json` | `1c714c8d55e7b98fdcffa49d2cf68073ff6df506e9afbd29dcd687881ffc9fed` | logged |
| `reads/T3_R4_eps1_N16/fits_32.json` | `81f51fd5300e3927a8f902b6fa677e0abca636347e7b5c7dd17ccbead5d160a6` | logged |
| `reads/T3_R4_eps1_N16/fits_8.json` | `fd3740e1f4500c7126459a83528310c27f5c201801f4f9f62cb81914c6de8bdd` | logged |
| `reads/T3_R4_eps1_N16/fits_verlet.json` | `255365f1be1e3628f481ce1c269f752bf7e4e30548dfe762642ab97f8de05be4` | logged |
| `reads/T3_R4_eps1_N16/fixed.json` | `551a697d6b40e17fe0cd35dfac5e171fe8cd6cfa172ac91fbfeb79c4d8b305fb` | logged |
| `reads/T3_R4_eps1_N16/point.json` | `ab842d780f2ca7db52c8fa5d7666ac471d8e021b63047ecd28d4cfcaef1564ac` | logged |
| `reads/T3_R4_eps1_N16/reports.json` | `139d4c4d6583cb22db0b409a838a5dfa4ad00eafda22f77eaffca754e83edabb` | logged |
| `reads/T3_R4_eps1_N16/spectra.json` | `ef0077bbf5398e039177865ba0ee35d85d9089cad8bf723cc8d5f1b660bdb073` | logged |
| `reads/T3_R4_eps1_N24/fits_1.json` | `dd9b2b6be3acdcf5568eac380851c6838ee4b17c69d481c25e480b7ecfca2f01` | logged |
| `reads/T3_R4_eps1_N24/fixed.json` | `d5df0ab95815633720e5c541996a2f780604cfe5d7f52877be83e0048fb6c8ce` | logged |
| `reads/T3_R4_eps1_N24/point.json` | `ae32a10f7234907295ee9b203365f54617becce7c37b104c2313734d4958033b` | logged |
| `reads/T3_R4_eps1_N24/reports.json` | `f2db7059b0b65ec29e1f8509050940a678a7cf8ccb909887bd6609e7532839f4` | logged |
| `reads/T3_R4_eps1_N24/spectra.json` | `8aa95e5fcc8848026b10cb33563a83245c656a166d4e094e8dbce5fd5944abf8` | logged |
| `reads/T3_R4_eps2_N24/fits_1.json` | `d96324e9dfd0de20a4be7e73bb7d523e6a91bd9d25cad037e9f35ae2f5027471` | logged |
| `reads/T3_R4_eps2_N24/fixed.json` | `8b7b2d1bd18bded4cc8f0e3918f420ffc98b11d23d1dc667d7321e55fcb82b3a` | logged |
| `reads/T3_R4_eps2_N24/point.json` | `aafc14dc4df6fb876024ee2949c5b5447ed930ac6f94ef32802ec98dc7efad5e` | logged |
| `reads/T3_R4_eps2_N24/reports.json` | `e56928cb3405d5948bb3b8a22cdde42b5bf4807d7a4796c2baeadec365d8248b` | logged |
| `reads/T3_R4_eps2_N24/spectra.json` | `2f48ef05f164ff4b563454ca5f9d5fbaa1afbc235728d3f094d02aa6ec3add8c` | logged |
| `reads/T3_R4_eps2_N32/fits_1.json` | `00f2e2601945501425404c4dd98678f4dc28b0dfd736edbe25187d7ddba2ddbb` | logged |
| `reads/T3_R4_eps2_N32/fixed.json` | `01e2650531e050ece73848749ef81bd4acfc5747554cc89338f35415aeb4dcd2` | logged |
| `reads/T3_R4_eps2_N32/point.json` | `03d7be060571dc5c1cdb305d7f8a557562e0a8297bfcaa490f262cb37cf3a16b` | logged |
| `reads/T3_R4_eps2_N32/reports.json` | `bc0fc15ffe3a20ddb3ea5972e8c2c78e878ba8bef56f448957afc747f483a4aa` | logged |
| `reads/T3_R4_eps2_N32/spectra.json` | `65b5ebc1600c6de8eb22b278459e113a6dd692f692407a7f7da8c1d722ce1b1d` | logged |
| `scores/C2a_R5_eps1_N16.json` | `3d8720675d342de584e0dd338e34b9cd9894e27fbb1272f4de784ff74fa50855` | logged |
| `scores/C2a_R5_eps1_N24.json` | `d9531f719320bc99e33ee04a56f3758d4947a4fa5d133bcb4ffb2ba4089769bf` | logged |
| `scores/C2a_R5_eps2_N16.json` | `abf40f13aee6aa954a5c6367ae704f20b4db7f7639aeb40d825c2cbb0461d354` | logged |
| `scores/C2a_R5_eps2_N24.json` | `c2cbe13d2553cad1f2038acca2b98f799579aa4e7f2030c38648fc5f8184a129` | logged |
| `scores/C2a_R5_eps2_N32.json` | `7b85a4aecc878346cf3ba6b9b0e9b8b2d58a864cfc5235783b99d64135be6632` | logged |
| `scores/C2b_eps0.25_N16.json` | `39a11bffa6c68463b3da575abca91dde8e3e12e5ab95d94e71f83a41c89c6160` | logged |
| `scores/C2b_eps0.25_N24.json` | `5ed8ca918c69b19c4cf17e9f49de72c0dd46c279d6dd1ff9ae40fec1e5c8d027` | logged |
| `scores/C2b_eps1_N16.json` | `f331d7e15f52a21ae86ecd7a5148e5032267f243a4d51a7e53d5735adfd89ca3` | logged |
| `scores/C2b_eps1_N24.json` | `dfb5c1251a1a9708ee1dcc8f29b31c003dc18a69c28584711364c6c856363eb7` | logged |
| `scores/C2b_eps2_N16.json` | `ef394dbe4a16cf7fde92010957826c59efebdaaa2878b865603e8b578dc8877d` | logged |
| `scores/C2b_eps2_N24.json` | `3cdcc75d7ece5bbad1ccd692f3d66623397ab741b887ff933321c3dcda31b81f` | logged |
| `scores/C2b_eps2_N32.json` | `ffa3a662dcdb06f7b29a48eb6ca391093f20b68514109a7aa0c5d0844b1b3e7f` | logged |
| `scores/C3_eps2_N16.json` | `016605d6149f608218ec158f6f8da5a828d2204f6b21e15d950920ff8a9e0ca7` | logged |
| `scores/C3_eps2_N32.json` | `e6e90d4e2a37f83f119bc1fa9a0946e071bdac97b57b81cc5b559b6b84fa018f` | logged |
| `scores/T3_R4_eps1_N16.json` | `7fb4cddb38657ad9f73d3331395661d5ba594b5db3c4c2488b4258cb01b79d77` | logged |
| `scores/T3_R4_eps1_N24.json` | `614154370af05af15459519293bb53af5e2ffc60d86656c676b51246c014984f` | logged |
