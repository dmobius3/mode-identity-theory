# M8.20: the registered run's record

**The verdict, as the run wrote it** (2026-12-03T01:58:18Z): "The run stopped at a common gate. NOT QUALIFIED in R1 (arm: the broken pair, C3 eps=2 N=16); R2 (arm: the broken pair, C3 eps=2 N=16); R3 (arm: the broken pair, C3 eps=2 N=16); R4 (arm: the broken pair, C3 eps=2 N=16); R5 (arm: the broken pair, C3 eps=2 N=16)." The maintainers' adjudication of this record is pending.

## The run

- **The terms:** `m8_20_task_details.md`, SHA-256 `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, merged on OpenWave in [#767](https://github.com/openwave-labs/openwave/pull/767) at `53c3a48a`, copied in [`terms/`](../terms/) and beside the driver.
- **The go:** [comment 7323430716](https://github.com/openwave-labs/openwave/pull/767#issuecomment-7323430716) on #767.
- **The freeze:** `FROZEN.json`, its pin `bb406f8ed1d6e82184a066c54b94e53adc4879d13cb66397c285a92acd906adc`, written 2026-12-01T19:58:15Z with the registered seed; the manifest pinned at `e110ac2c17a36d2b722d65226fb94d0b2aa5c928e88c2eb08a1efc240b94f568` over 150 files; the freeze block, `4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2`, merged on OpenWave as [#768](https://github.com/openwave-labs/openwave/pull/768) at `d5e5970b`.
- **The launch:** `python3 -I -B -u driver.py --block 4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2 --jobs 4`, from a clone of its own at MIT `f1eb1492`, on mains power with sleep held off. The log's start: 2026-12-01T21:45:31Z.
- **The stop:** 2026-12-03T01:58:18Z, 28 h 12 min later. The driver wrote the gate record and the verdict and exited, with no harness error, interruption or resume.
- **The environment,** as `FROZEN.json` records it and read again after the run, unchanged: Python 3.13.13, NumPy 2.5.0 and SciPy 1.18.0 on macOS 15.8.2, arm64.

## The failing check and point

The common gates include the arms of the registered run (§ MUTATION ARMS), each judged against its unmutated read. The broken pair follows the unmutated read of C3 at `ε = 2` and `N = 16`, in `R4`, which ran from 01:56:04Z to 01:58:18Z:
- **step 1:** held to the stored record, C3 continued through `ε` = 0.25, 0.5, 1 and 2, each accepted;
- **the directions:** three, their shares in the target eigenspaces 0.478 to 0.489;
- **the runs at `h₀` = 0.05814:** six, a `±δ` pair for each direction; control 1 at the point and at the runs' snapshots at most 1.61 × 10⁻¹⁵ against 10⁻¹¹, and control 7 at most 6.75 × 10⁻¹⁵ against 10⁻¹⁰;
- **the admission at `h₀`** refused the read: "match: stored group 0, real of size 3: an eigenvalue 2.64e-06 off the real axis, beyond a tenth of b_g". C3's stored group 0 is a real group of three, at 0.019187. Its tolerance is `b_g = 10⁻³ |L_g|` = 1.988 × 10⁻⁵, with `L_g` = 0.019876, Theorem 4.2's leading order there, so the eigenvalue lay 0.133 `b_g` off the real axis, where the line of the admission's first reading, admitted in [#767's approval](https://github.com/openwave-labs/openwave/pull/767#pullrequestreview-6138656213), is 0.1 `b_g`.

The read then stopped, with no step of its ladder admitted and no run past `C̄`. With its unmutated read incomplete at `h₀`, the arm could not discriminate, so its item failed ([`items/read_C3_eps2_N16_common.json`](items/read_C3_eps2_N16_common.json)), and a common gate failing, the run stopped in every slot, as § THE VERDICT, STOPPING AND OUTCOMES gives.

## Everything else the run did

**Logged and adjudicated:** in the context `gates_c1_c2`, common controls 1 and 2 passed, control 1's worst 4.19 × 10⁻¹⁵; and the broken pair's item failed, as above.

**Logged but not fully adjudicated:**
- control 5's continuum tasks, `R1` and `R3` at `N` = 16 and 24, each at the ladder's six steps: 23 of 24 completed, `R3` at `N = 24` on the finest step still running at the stop. They are control 5's inputs, and no control 5 item was written;
- at C3's read: step 1, control 1 and control 7 at the member returned passing items, recorded as deferred in `R4`; the common-gate stop prevented their slot's scoring.

**Begun but not completed, their partial outputs kept but not logged, and not in the verdict:** the context `gates_R1_R3`, where controls 3, 4, 7 and 8 had passed, their worst 1.7 × 10⁻¹⁶, 2.2 × 10⁻¹⁴, 2.2 × 10⁻¹⁵ and 9.9 × 10⁻¹⁵, and control 9 had begun; and the context `gates_rigid_16`, where control 5 had passed and control 6 had begun, the console reporting a passing subcheck of control 6 in `R1` but the context producing no completed record of control 6.

**Not started:** control 9 on the rigid families at `N = 16`; their whole context at `N = 24`; the arms of the kick at half its factor and of the flipped Krein form; and every slot, `R2`, `R4` and `R5`, with its controls and its members' reads, C3's aside, so no read's ladder, (R1) to (R3), Verlet's cross-check or next-order floor.

## The outcomes, kept apart

As the terms list them: one failed admission, of match, at C3, `ε = 2`, `N = 16`, at `h₀`, the unmutated read of an arm. No failed value, no Unresolved group, no run past `C̄` and no point without an eligible ratio, since no read reached them.

## Read after the run

The record establishes the stop and its point. What follows reads it, and is not part of the verdict.
- **Where the stop came from** (DERIVED from the record): the admission's axis line, a tenth of `b_g`. The map fitted at `h₀` placed an eigenvalue of C3's real triple 2.64 × 10⁻⁶ off the real axis, the largest distance the admission found, 1.4 × 10⁻⁴ of the group's value.
- **Against the development readings** (DERIVED): test 2's synthetic systems split this triple at most 1.9 × 10⁻⁴ `b_g` off the axis (`DEVLOG.md`, entry 49); the registered read split it about 700 times as far.
- **Whether the split decreases under step refinement,** as a time-discretization contribution might: OPEN. The read stopped at `h₀` and supplies no finer-step comparison.
- **How one read's refusal stopped the run** (DERIVED from the frozen code and the pinned plan): `driver.arm_judgment` judges the broken pair on its unmutated read's fit at `h₀`; where that read admits no step, it returns the arm not red, and the mutated fit is not evaluated. The pinned `DRIVER_PLAN.md`, item 6, states the rule: "An arm whose unmutated read did not complete at `h₀` fails its item." The terms' § MUTATION ARMS names the broken pair's check, "its admission fails, or some group lies outside `b_g + 2|e_g(h₀)|` of its stored value", whose second clause rests on `e_g(h₀)`, the unmutated read's error, which a read refused at `h₀` does not give; it does not name the case of an unmutated read that fails its own admission, and the five readings put to the maintainer in #767 do not include it. Under the code's reading the arm cannot discriminate, and the run stops. Under another possible reading, C3's failed admission belongs to `R4`, while the arm stays unevaluated because its baseline did not admit; whether the arm may then be judged on its own admission, and what would show discrimination when the baseline also fails, the terms do not settle. The maintainers' adjudication is sought on that disposition. Under either reading the failure stands as registered (§ THE VERDICT, STOPPING AND OUTCOMES).
- **What the stop leaves untested:** the time arm's frequencies against Theorem 4.2 at every member, since no read reached them.

## The files

`record/` as the driver wrote it, each logged output at the SHA-256 that [`RUNLOG.json`](RUNLOG.json) holds for it; the run's console output, as the run's background task kept it, in [`dev/runs/20261201T214530Z/console.out`](../dev/runs/20261201T214530Z/console.out).

| File | SHA-256 | |
|---|---|---|
| `GATE.json` | `efe221da40f5f45a451c9467da574824ccbebdfc3df2e54fbba90c56fe216b7b` | logged |
| `OWED.json` | `a3d0c9923ef9526694fc342969c3f3e3f0a36457a1dbfad945e0ccaf7709a9a7` | logged |
| `REFERENCES.json` | `7dc710769568a3c8648a84ee048a9209a965f5bedee06b13c74632d4d8a3c94f` | logged |
| `RUNLOG.json` | `aa642bb6979de3e3507c50a208a6ef0e6d55c624b844a0d5d5457a9812752744` | the log itself |
| `SCHEDULE.json` | `7d55e667e4c8369988d21bcbc039f47bce5e06bcc7410dd813f96fe4a2122a29` | logged |
| `VERDICT.json` | `a0be33fbfa8d2b5cbe96188cd1f076ee29b9b65fd8d4aef1c1ced241899c75c4` | logged |
| `contexts/gates_R1_R3/03_c3.json` | `91d4c3608dac71a3053a999d485efbb76e780cc1ff46c88626cadb471d5faca8` | cut short by the stop, not logged |
| `contexts/gates_R1_R3/04_c4.json` | `4ac8ddc3516ea6527db927daf86031cde33916962f469dc2459a2d177ebc9885` | cut short by the stop, not logged |
| `contexts/gates_R1_R3/07_c7.json` | `b80f020e9431d47b938d7b270ad37da160c7fed401c4e95ba447e1a3aa52cc77` | cut short by the stop, not logged |
| `contexts/gates_R1_R3/08_c8.json` | `0e484b5d142285ba0768cace238fd140ba168b4f108fca10f9caba8ff5c51c65` | cut short by the stop, not logged |
| `contexts/gates_R1_R3/run.log` | `1f0cfc7d323b0c2836943e1bc7e564bc6864c254852aba909832e8efc411c7df` | cut short by the stop, not logged |
| `contexts/gates_c1_c2/01_c1.json` | `d3bdb91b35ccbfff4da69d88e2cab77bd7c2383b9a8aa0ac507660cf85d53443` | logged |
| `contexts/gates_c1_c2/02_c2.json` | `3b5f73f212cc244670907df8e7297f98fb9bda91bed36317330fd9c8a54dbf96` | logged |
| `contexts/gates_c1_c2/run.log` | `ca55c52468ff5f8ddeebf468ca06a884d31afe69781dd4679ee2834884ef70ac` | logged |
| `contexts/gates_rigid_16/05_c5.json` | `bb403bff4176a8f4a727a9dd1693a0020a1fb54089475c3fecba7a2da387da47` | cut short by the stop, not logged |
| `contexts/gates_rigid_16/run.log` | `4fb5ad120723e7f4ad5d763f24556b20f534e1ebf1d7d0e1d860be86e588b0f2` | cut short by the stop, not logged |
| `continuum/16/R1_0/continuum.json` | `d16df5ee0c42f6cc5afc0afbc16a94b5da582000bafea0895a279366d3d2596c` | logged |
| `continuum/16/R1_1/continuum.json` | `8ea62c668fc22c357731c5f3f1639016f80ff4d1b2d7ecf70f824eb53d998a0d` | logged |
| `continuum/16/R1_2/continuum.json` | `1e714d02b7e25fcb65149edbe82484bd939d49299b26588b8283dbe1eba9734a` | logged |
| `continuum/16/R1_3/continuum.json` | `01da1928bed2b4e0f670fc76b41495ed08f7f4dda75691393936cd783d7e5682` | logged |
| `continuum/16/R1_4/continuum.json` | `4d1d58e238f3a85b508b78d13555b138799b434e4f4e60e45184b29c5591f8e4` | logged |
| `continuum/16/R1_5/continuum.json` | `757777ddfa651e9437bc15cbcd756c08923f8da93149bd57a75c609e904d0dc4` | logged |
| `continuum/16/R3_0/continuum.json` | `b767c406fcba9010940a10c43452528124693c66cadc2ecd2ada71c7fea150b2` | logged |
| `continuum/16/R3_1/continuum.json` | `6f424f5ef0c89da9e5d11486cf97c013b6d614178fa5ff7e450981f6a6ce030f` | logged |
| `continuum/16/R3_2/continuum.json` | `2bebc61eba0372041a62fea7f40da3adf61d65957587ca1db894c441f2880fa4` | logged |
| `continuum/16/R3_3/continuum.json` | `c40a03e7d0e14dcfb479668c4226ab4ff9112a4bed874ff5148e5653e7172b85` | logged |
| `continuum/16/R3_4/continuum.json` | `eba756c6fa5cefccf5f728d0a0c47a782f3942d6993f52af70ac2525a6ce4dfb` | logged |
| `continuum/16/R3_5/continuum.json` | `54fc8fb12fc7d11e743a4a84c88d0e7ca9fb9248d70279a78d77077aca9ecf23` | logged |
| `continuum/24/R1_0/continuum.json` | `f748fdae73b093b857fb8867ddad4f059d1b1c7bfab697bb12129f8c46208c3b` | logged |
| `continuum/24/R1_1/continuum.json` | `0d18734bb8b562947e150405655714c0fcd53df24a904156cb5551ce474d591d` | logged |
| `continuum/24/R1_2/continuum.json` | `23c30fec4a44e8befd319882e4b7055ac2db6fdb0c515dec8093e0a6fc97813f` | logged |
| `continuum/24/R1_3/continuum.json` | `343f97d620a5be655bfe4f9e346e5c5e364798f5e6f277e657aa18c65ff2cf84` | logged |
| `continuum/24/R1_4/continuum.json` | `88beb91b7a59f6c96ba520c556a2492fecb05aa47fa82a4bc5260e107fef01f1` | logged |
| `continuum/24/R1_5/continuum.json` | `a5d5a7d7b85318cf9516fc911e9df0b1b9aed95afc6a5cebb99810e7207d7d94` | logged |
| `continuum/24/R3_0/continuum.json` | `31a92b9d3802ae566177ada93c859cd181ddc8febf18391fc7654f6f77aafb49` | logged |
| `continuum/24/R3_1/continuum.json` | `ada66bc970a7dd5586a118de7f5048b58ceb34383eca2fbf4b373b47a66c4389` | logged |
| `continuum/24/R3_2/continuum.json` | `316005971600219cfcbf80534be8bbec4aa0a1371e62c190be788e025e3e7e0c` | logged |
| `continuum/24/R3_3/continuum.json` | `b6ec9adf71f3ad059dd34f961261b84c079f6fd647f44e96135994063911bba3` | logged |
| `continuum/24/R3_4/continuum.json` | `d7c2a375bdf1b45d41a19e9a3b9bb8b2d2a3b4a3707f62f8e53e5fed85b131e1` | logged |
| `driver.out` | `e728308e35e99fe974176ae64fc881185874620e7b9debcaa14f4fb47227b876` | logged |
| `items/context_gates_c1_c2_common.json` | `3b44b2390c0184104e83b0584f010745aad3fd1430d6fcc79e68d04b57e591fd` | logged |
| `items/read_C3_eps2_N16_common.json` | `2e17a16b172acc2559b931aaec609aa235c751f219e4c8481447b74145a622c4` | logged |
| `reads/C3_eps2_N16/arm.json` | `ce24d66ed7b71663e427074e475db17ae689953773a4ecd898c15d831404fc66` | logged |
| `reads/C3_eps2_N16/fixed.json` | `16efe4f2d698da88109d710b669b053b7b97d3a46ad7f1ffd5a3c886dc768114` | logged |
| `reads/C3_eps2_N16/point.json` | `69c839b7a99a136cb14d9b104723a480dc6a8cce8428596cbbc7f4bf5b592e5a` | logged |
| `reads/C3_eps2_N16/reports.json` | `f56846975577871313326b9b63bf7cb93a72c00483f0887186889cca34ec1e9d` | logged |
