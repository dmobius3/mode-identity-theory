# M8.20, the time arm's qualification: development log

Each entry is written by hand, in order, and never edited; a correction is a new entry. Every run names its script's SHA-256 and each output's. Development earns no qualification credit.

## 1. The development boundary (2026-11-22T14:52:35Z)

Development runs before the terms file, under #512's answers of 2026-11-21 ([19803452](https://github.com/openwave-labs/openwave/discussions/512#discussioncomment-19803452)) and of 2026-11-22 ([19812666](https://github.com/openwave-labs/openwave/discussions/512#discussioncomment-19812666)).

**It may run:**
- synthetic linear systems with known eigenvalues, Krein signs and multiplicities, for the read's code, its mode admission and its arms;
- multi-level and single-level states from development seeds, never a registered seed, in `R1` to `R5`;
- the stored records of M8.16.1, read, loaded or refused by the loader, with no evolution;
- the rigid families in `R1` and `R3` at points the terms leave unregistered: `‖φ‖²` = 0.5 and 2, never 1, at any cutoff.

**It may not run:**
- any of the seven members the reading admits, at any amplitude, registered or not (19812666, § 1);
- any point the terms register, at any cutoff; and no point read here is registered afterwards (19812666, § 2).

**Its conditions on the rigid families** (19812666, § 2): development seeds; every run logged here and disclosed before the freeze; no credit; such a run classifies no row, changes no point's reading, no stretch and no ending, is cited to no row of the census, and is no finding on M8.16.1's readings; the census's analytic closing of those rows is not read again. The terms name these readings as known outcomes, with the choices made knowing them, and quote the answer.

Nothing has run in this folder before this entry.

## 2. The read core on synthetic systems (2026-11-22T14:56:30Z)

`readcore.py` `67d7b197417509c3e0d29093bc9b62f6f2c52f5b868dae6f677911ed71107065` holds the read that does not touch the instrument: the one-step map fitted at the data's numerical rank (singular values above 10⁻⁸ of the largest), the mode fraction (10⁻³ of a trajectory's projected data), the slow circle, mode admission, the floor by a refit on nine tenths, the Krein test on a group's read eigenspace and the ratio of successive differences.

`dev/dev_synthetic.py` `bf29b5af54ac2491e45fcbced08bec9edc176a0a349cf5a833633f397972c461`, development seed 7300101, output `dev/dev_synthetic.out` `2bcc745b973e99e8031cc6b114bee14211890254730fddb110455096d11f5158`: 29 of 29 checks pass. Four quadratic Hamiltonians, mixed by a random symplectic map, each with six fast modes outside the slow circle and two weakly excited zero-frequency directions at 2.3 × 10⁻⁵, as DEVLOG entry 11 of the prototype found them. Each is seen through a carrier turning 5.5 × 10⁻⁵ faster than the continuum, with a second-order term the pair must cancel:
- five simple imaginary pairs, Krein +;
- the hexagon's shape, a simple and a double pair, Krein −;
- C3's shape, a real triple;
- P5's shape, a quartet and two pairs, Krein − and +.

Each spectrum is recovered with its multiplicities, the worst relative error 2.1e-07, each floor below a tenth of its tolerance, and each Krein sign definite and right. Every arm is refused: the mode fraction off (the weak directions fail the admission), demodulation at the continuum's rotation, the broken pair, the flipped form, and one direction for a multiple group. No census point and no member ran.

## 3. The loader on M8.16.1's stored records (2026-11-22T14:57:57Z)

`loader.py` `50cdf037fa8405ba8e2368ad88029609dd0c7c9e0129d426404bb673fe984cb9` loads a stored point from M8.16.1's `run/out/`, each record pinned by the SHA-256 its `RECORD.md` lists, and pairs each stored slow group with Theorem 4.2's leading order, `L_g = εκsτ_g` at the point's reached amplitude, from `run/FROZEN.json`, pinned by `run/FROZEN_PIN`. A read refuses a stored point of another case, cutoff, amplitude or pin, before any value is compared.

`dev/dev_loader.py` `7222d6626cb00055efbabbe126ff30381833cd1e1e1ef3e2b57afc941b3642a7`, output `dev/dev_loader.out` `03ddc2fbb20874140ffe085cafbb5d5597349f3baa83de4e10d37e85f914ea8f`: 6 of 6 checks pass, with no evolution.
- Every one of the 41 planned reads loads, and pairs with the frozen spectrum.
- C2a's recorded deviations from leading order are reproduced as `RECORD.md` states them, {1.0: [2.76, 2.86, 2.86], 2.0: [5.4, 5.59, 5.59]} in per cent at `N = 16`, 24 and 32. That holds the leading-order formula and the pairing to M8.16.1's own numbers.
- The arms are refused: `N = 16`'s point for a read at `N = 24`, another amplitude, another member, and a record that is not the pinned one.

## 4. The rigid families' first run, and a defect it found (2026-11-22T16:03:42Z)

`dev/dev_rigid.py` `511d52c4c45c2563c70a376e51c59c08b06cd41602b1b977de8eb1fbcab0824c`, development seed 7300202, with `member.py` `09e53e7101d1f7698a3eef1d7c9d91e1163fc07428922495af7325850d1c150d` and `readcore.py` `4c307afcf78f1d926b2486103d51a7061a1626156fb76ae7fee70ac54a56093c`, ran on 2026-11-22 into `dev/runs/20261122T150542Z/`, its output `rigid.out` `083aacff25849ecc83c722d9f24c60619559b69f027fc654d209c8e767f782eb`. It reads the rigid families at ‖φ‖² = 0.5 and 2, `N = 16` with the six-step ladder and `N = 24` at `h₀`, `T` = 30, the perturbation on `E₀`, held to Theorem 3.7's two frequencies on `E₀`.
- **In `R3`** every read admitted both frequencies with their sizes and Krein signs. The instrument's recomputed record was held to M8.16.1's stored record of C1 at the same amplitude and cutoff: 0.5 at N = 16: True, 0.5 at N = 24: True, 2.0 at N = 16: True, 2.0 at N = 24: True. The ratios of successive differences at `N = 16`: 0.5: [3.995949500497291, 4.00001994286472]; 2.0: [4.0002334234279235, 4.000287480665742].
- **In `R1`** every read failed its admission: two admitted eigenvalues against four, the `±2iω` pair missing.

**The cause, DERIVED.** `charge_free` removed the first-order change of every conserved charge, the two Sp(1) charges among them. Their generators are antilinear, so in the rotating frame they turn at `2ω`; their first-order directions are the `±2iω` modes themselves, and removing them left those modes unexcited. The prototype's control 6 removed only the phase charge. The charges the rotating frame conserves, the phase and right SU(2), have complex-linear generators; an eigenmode with a nonzero eigenvalue carries no first-order change of those, so removing them takes nothing the read reads.

**The fix.** `charge_free` now removes the phase and right-SU(2) charges only. A check at `N = 16`, `h₀` and `h₀/8`, development seed 7300202, admitted both frequencies in `R1` at ‖φ‖² = 0.5 and 2, Krein + and definite, the errors falling about sixty-fourfold from `h₀` to `h₀/8`. The arms did not run, since the first `N = 16` point failed its admission. The run is repeated whole, entry 5. This changes THE READ's step 3 in the terms, a choice made knowing this reading.

## 5. The rigid families, run again whole (2026-11-22T16:56:06Z)

`dev/dev_rigid.py` `33295ccdc67f9f68c46ab429398921958863faeded15b0d9e4993dd8d5cdf044`, development seed 7300202, with `member.py` `4c79049f166cdccc9dd0a886552b5bdae59f04119daa90388143ef410bc45be6` and `readcore.py` `4c307afcf78f1d926b2486103d51a7061a1626156fb76ae7fee70ac54a56093c`, ran on 2026-11-22 into `dev/runs/20261122T160353Z/`, its outputs `rigid.out` `3c5956aa5e2ef8e03534c8dc8eb065669ce2003e7fbfb8faa95673a1e47779d3` and `rigid.json` `4be2177f928b8753ba3a2d73bb03f3bc45498c41b10ff4ee4a3dc33b553ec095`. It repeats entry 4's run after entry 4's fix, at the same points, seed, ladder and `T`. The script changed in one place: the arms run at the first point at `N = 16` whose reads all admitted, so that a failed point no longer stops the run.
- **Every read admitted both frequencies,** in `R1` and `R3` at `‖φ‖²` = 0.5 and 2, at every step of the ladder at `N = 16` and at `h₀` at `N = 24`, each Krein + and definite as the record's groups are. The largest floor is 4.8 × 10⁻³ of its tolerance, where a tenth would leave a group Unresolved.
- **At `N = 16`** the errors fall fourfold per halving: at `h₀` from 2.0 × 10⁻⁵ to 3.8 × 10⁻⁴ relative, and at `h₀/32` from 2.0 × 10⁻⁸ to 3.7 × 10⁻⁷. The ratios of successive differences run from 3.9959 to 4.0003.
- **At `N = 24`,** at `h₀`, the errors run from 8.0 × 10⁻⁶ to 1.3 × 10⁻⁴.
- **In `R3`** the instrument's recomputed record was held to M8.16.1's stored record of C1 at all four points, within 10⁻¹⁰, with the same sizes and Krein counts.
- **The arms,** at `R1`, `‖φ‖²` = 0.5 and `N = 16`: the kick at half its factor, the broken pair and the flipped form each turned its check red.

`dev/dev_synthetic.py` `bf29b5af54ac2491e45fcbced08bec9edc176a0a349cf5a833633f397972c461` and `dev/dev_loader.py` `7222d6626cb00055efbabbe126ff30381833cd1e1e1ef3e2b57afc941b3642a7` ran again on this entry's `readcore.py` and on `loader.py` `50cdf037fa8405ba8e2368ad88029609dd0c7c9e0129d426404bb673fe984cb9`, unchanged since entry 3. Their outputs are `dev/runs/20261122T165550Z/synthetic.out` `2bcc745b973e99e8031cc6b114bee14211890254730fddb110455096d11f5158` and `dev/runs/20261122T165550Z/loader.out` `03ddc2fbb20874140ffe085cafbb5d5597349f3baa83de4e10d37e85f914ea8f`: 29 of 29 and 6 of 6 checks pass, byte for byte the outputs of entries 2 and 3.

These are the readings the terms name as known outcomes. The charge removal is the choice made knowing entry 4.

## 6. Entry 4's record, completed (2026-11-22T17:30:33Z)

**Entry 4's check after the fix** ran from the console and kept no file: a script read from standard input imported entry 4's `dev/dev_rigid.py` in its smoke mode, `T` = 10, with the fixed `member.py`, and read `R1` at `‖φ‖²` = 0.5 and 2, `N = 16`, at `h₀` and `h₀/8`, from development seed 7300202. Entry 4 summarizes its figures; entry 5 read the same points whole, with its outputs kept.

**Entry 4's scripts, as they ran.** No copy of `member.py` was kept before the fix. The file as it ran is rebuilt from today's by the fix's own edit, its earlier `charge_free` restored; nothing else in the file changed between the run and the fix. `dev/dev_rigid.py` is rebuilt the same way, with the arms' guard taken out. Both are kept: `dev/entry4_as_run/member.py` `09e53e7101d1f7698a3eef1d7c9d91e1163fc07428922495af7325850d1c150d` and `dev/entry4_as_run/dev_rigid.py` `511d52c4c45c2563c70a376e51c59c08b06cd41602b1b977de8eb1fbcab0824c`. The second matches the SHA-256 that entry 4 took from the file itself; the first matches the SHA-256 that entry 4 took from the same rebuild.

**A replay from them.** A first attempt, with `dev/dev_entry4_replay.py` `3967d14224ad8b40bc85a628c027602ab8d2a60a5ab7902867ce1602be94afbc`, stopped at its own import check before any read, because today's `dev_rigid.py` came first on the path. Its output, `dev/runs/20261122T172447Z/replay.out` `0af344540c102d363dfd8fa1597c72ec9a95bf2794e77a013845092bf61e855b`, is a traceback that names local paths. The script now loads both files by their paths. `dev/dev_entry4_replay.py` `b154c76ed9998ceb9b280165cf231ef4796524ca45c9c6960899004006bdaeca` read, in entry 4's order and from its seed, `R1` at `‖φ‖²` = 0.5 and 2, `N = 16` and 24, then `R3` at 0.5 and `N = 16`, each at `h₀` alone, into `dev/runs/20261122T172517Z/`, its output `replay.out` `90f1dbbf02a41cf69049e974d306e5505aab92bf8d3981bb128cdb7d48e347c6`. Each read prints as entry 4's run printed it: every `R1` read failed its admission, with two eigenvalues against four, and `R3` read errors of 2.0 × 10⁻⁵ and 4.2 × 10⁻⁵.

**What a reader can check.** Entry 4's `rigid.out` and that first attempt's output name local paths in their tracebacks. They stay out of the repository and of any packet; their SHA-256s are kept here and in entry 4. Everything else these entries name is kept with its SHA-256. The byte-for-byte agreements of entry 5 hold on the machine that ran them, macOS 15.8.2 on arm64, Python 3.13.13 and numpy 2.5.0; elsewhere the printed round-off digits can differ while every check passes.

## 7. What entry 5's directions excited (2026-11-22T17:36:38Z)

`member.py` `55a7d31cc4b8b71e1aa718a2aec48adbdbcf73e57d861507373b2c9cc4c5b2ad` adds one function, `excitation`; without it the file is entry 5's, byte for byte. For a set of directions, `excitation` reports two things. One is each direction's share of its rotating-frame norm in the target eigenspaces, after the charge removal and the normalization. The other is, for each target group, the singular values of the directions' spectral coefficients on its eigenvectors, taken by the left eigenvectors of the linear map at its eigenvalue. The terms' THE READ, step 3, was rewritten to report these before this entry ran.

`dev/dev_excitation.py` rebuilds each of entry 5's points, in its order and from its seed, as `dev/dev_rigid.py` builds them, and checks the rebuild against entry 5's `rigid.json`: the record, the step and the targets at every point, and at `N = 16` the read at `h₀` again, value for value. Its first version, kept as `dev/runs/20261122T173139Z/dev_excitation.py` `b337ae1195fceb13b0cc6ed86d60212015eda239f210a0f41879a855306168c8`, wrote `dev/runs/20261122T173139Z/excitation.out` `10c254edae30eb9b70bf44a310b6a0fc50f98ddb1870719dd45939bf6965a2c9` and `dev/runs/20261122T173139Z/excitation.json` `2df26a7f7cd2ff1c35f4aa6946453e8425d7ee491c897aa43178f63c1cdbbbe2`. `dev/dev_excitation.py` `be12feddb89c8132a083e44721bc4c10c9faac7267c7822ef06d115b9f768a0a` adds, on the lowest level `E₀`, its phase space's dimension and the rank there of the targets with the generalized kernel. It ran into `dev/runs/20261122T173414Z/`, its outputs `excitation.out` `3cc1af9d4f9b5edaa9bb95f3275ea05c8aa78c3e94dbf16b881111205b42d597` and `excitation.json` `9922c27b2f87a630eb6fa01459358924173a6d06db2721055c63dfaa1a39cceb`, with the shares and singular values unchanged. Every rebuild matched entry 5's.
- **The split was not even.** After the removal and the normalization, each direction kept from 0.869 to 1.000 of its norm in the target eigenspaces.
- **The count.** On `E₀` the targets and the generalized kernel span the whole phase space, 8 dimensions in `R1` and 12 in `R3`, at full rank. The part outside them is empty, so `directions` normalized the round-off left there to unit norm. The rest of each direction lay in the kernel, which the read's projection sets apart. The registered members draw that part from the whole space, where it is not empty.
- **Every group was spanned.** The directions' coefficients had full rank on every target group. The smallest singular value, 0.110, is on `R3`'s double group at `2ω`, at `‖φ‖²` = 0.5 and `N = 16`, read with two directions.

These are readings the terms name as known outcomes.

## 8. Entry 7's outside part, and what another machine rebuilds (2026-11-22T21:08:35Z)

`dev/dev_outside.py` `611c8bc18379c7ce0be5868e3975570fb87814305c0b36c60eebae72a41d9b64` rebuilt entry 5's points as `dev/dev_excitation.py` does. Beside it, it drew each direction again from the same draws, by a copy of `directions` that keeps the norm of the part outside the targets and the generalized kernel before and after its projection. Each copy's direction equals `directions`', bit for bit. It ran into `dev/runs/20261122T210740Z/`, its outputs `outside.out` `e42c5bc54101c024d88608915bb5202a6ffe466366408f5278a4c6dc3084d1de` and `outside.json` `06495c1e2d0c21626f44c54f396e165519dff771232e27f0f7a8d10d11aea0fc`.
- **The outside part was round-off.** On `E₀` it kept from 1.8 × 10⁻¹⁶ to 5.7 × 10⁻¹⁶ of its draw's norm after the projection, at every point of entries 5 and 7, and `directions` scaled it to unit norm, as in entry 4. That half of each direction is set by the machine's round-off (DERIVED, from the count of entry 7).
- **What another machine rebuilds.** It rebuilds the record, the step and the targets exactly. The directions come out as its own round-off sets them, and with them the reads and floors past their round-off digits and entry 7's shares and singular values. `dev/dev_excitation.py` checks its rebuild by equality, so that check holds on the machine that ran entry 5, as does the `R3` line of entry 6's replay; the replay's `R1` failures do not depend on it. This corrects entry 6, which said that elsewhere only the printed round-off digits differ.
- **Entry 7's share is of the squared norm,** where an even split is 0.5. `member.py` `4fba01e08d12e38f6a841d4f4235e9b5c919c3127721b1e9ac146f3ec51040e0` says so in `excitation`'s docstring; nothing else in the file changed.
- **The registered members** draw the outside part from the whole space, where it is not round-off.

## 9. A correction to entry 8 (2026-11-22T21:09:03Z)

Entry 8 says another machine rebuilds the record, the step and the targets exactly. They are computed from the member and the instrument, not from the directions, so another machine reproduces them to its own round-off, not bit for bit. That is enough to stop `dev/dev_excitation.py`'s check of its rebuild, which compares by equality. No file changed and nothing ran for this entry.

## 10. Runs that entries 1 to 9 do not name, and `readcore.py` between entries 2 and 4 (2026-11-23T16:35:05Z)

The session's record of the commands run lists these besides the runs entries 2 to 9 name. Each ran from the console and kept no file in this folder. None read a member, or a point the terms register.
- **Before entry 2,** `dev/dev_synthetic.py` once, as entry 2 names it: 29 of 29, as entry 2's run then printed. **Before entry 3,** `dev/dev_loader.py` once, as entry 3 names it: 6 of 6, as entry 3's printed.
- **Before entry 4,** `dev/dev_rigid.py` three times in its smoke mode, `T` = 10, reading `R3` at `‖φ‖²` = 0.5, `N = 16`, at `h₀` alone, with entry 4's `member.py` and `readcore.py`:
  - as first written, SHA-256 `1df78e6054860bbaa8aeeb1a8dfd7130811c315074825ffd303052df8a15b7bf`, it stopped on a syntax error before any read;
  - with the ladder passed as a parameter, SHA-256 `7c62cad6abbe97d81abb553df72d3606c2b790d300495f06ba941672999d8777`, it read both frequencies, with errors of 2.2 × 10⁻⁵ and 4.2 × 10⁻⁵, Krein + and definite, and its comparison with C1's stored record failed, because it compared every group where the store keeps representatives only; the three arms ran, each red;
  - with that comparison fixed, entry 4's script itself, kept in `dev/entry4_as_run/`, it read the same, held the record to C1's, and ran the arms, each red.
- **Checking two review packets,** from their unpacked copies: `dev/dev_synthetic.py` and `dev/dev_loader.py` with each; `dev/dev_rigid.py`'s smoke mode once, reading as the third run above; and `dev/dev_entry4_replay.py` and `dev/dev_excitation.py` once. Each run that a logged run names reproduced its logged output.

**`readcore.py` between entries 2 and 4.** Entry 2 names it `67d7b197…` and entry 4 `4c307afc…`. One edit lies between them. `floor` gained a `radius` argument, passed to its refit's admission, so that the rigid reads' widened circle governs their floor as well. Its default is the slow circle, so the synthetic reads are unchanged, and entry 5's synthetic output is entry 2's byte for byte. Taking the argument out of today's file, in its signature and its call to `admit`, gives entry 2's file back, to its SHA-256.

## 11. Control 6 at the development points, with its floor (2026-11-23T17:07:46Z)

`dev/dev_control6.py` `a60cdfa27c3a1873f63a9d7b44842bba68bf58ec6e471331f99574eb55198793`, development seed 7300303, ran on 2026-11-23 into `dev/runs/20261123T163147Z/`, its outputs `control6.out` `94165aa5b2a47e97863b3c8861e73ea3731db49ad8975a0f499bdeb1f3bba476` and `control6.json` `c4d5563fafab2cd5c8ddfc36064addb0a442820ab37f14316212cecfe9e87043`. It reads Theorem 3.7's two frequencies on `E₀` as the prototype's control 6 reads them, through the prototype's `controls.py`, read only, SHA-256 `86e167e4a9a33db6eea834a3eee071f613d2a28109250d77557269f9fb54805c`, with the prototype's registered parameters for control 6. It reads `R1` and `R3` at `‖φ‖²` = 0.5 and 2, `N = 16`, on the ladder `h₀` to `h₀/32`, and computes each read frequency's floor as the terms' step 8 does. Its copy of the read equals `controls.perturbed_run`'s at `h₀`, value for value. It ran because a review of the filed terms asked how control 6's floor enters (R1)'s rule.
- **Every read admitted both frequencies,** at every step.
- **The errors fell fourfold per halving,** to between 7.4 × 10⁻⁹ and 2.1 × 10⁻⁷ relative at `h₀/32`. The ratios of successive differences ran from 3.9999 to 4.0043.
- **The floors stayed level down the ladder,** within a factor of 5.8 at every frequency, where entry 5's fall about fourfold per halving at those steps, from 3.89 to 4.01.
- **Every ratio is eligible** under each reading of (R1)'s ten floors: the finer read's, the larger of a difference's two reads, and the largest of the three. The least margin is 3.18.
- **Not run:** `N = 24`, whose ladder would take hours, and the registered point, `‖φ‖² = 1`, which lies between the two read here. The run took about 35 minutes on one core.

## 12. Entry 10's two earlier scripts kept, and a docstring (2026-11-23T17:46:33Z)

Entry 10's first two smoke runs used `dev/dev_rigid.py` as first written and with the ladder passed as a parameter. Both are rebuilt from the session's edit record, as entry 10 hashed them, and are now kept: `dev/entry10_as_run/dev_rigid_first.py` `1df78e6054860bbaa8aeeb1a8dfd7130811c315074825ffd303052df8a15b7bf` and `dev/entry10_as_run/dev_rigid_second.py` `7c62cad6abbe97d81abb553df72d3606c2b790d300495f06ba941672999d8777`. The session's edit for the ladder takes the first to the second, and its edit for the comparison with C1 takes the second to entry 4's file, kept in `dev/entry4_as_run/`. `dev/dev_control6.py` calls its log entry 10 in its docstring; it is entry 11, and the file stays as it ran. Nothing ran for this entry.

## 13. A packet check's runs after entry 10 (2026-11-23T18:08:31Z)

The session's record of the commands run lists one run that entries 1 to 12 do not name. Checking the review packet of 2026-11-23, from its unpacked copy, `dev/dev_synthetic.py` and `dev/dev_loader.py` ran once each at 17:11Z, after entry 10 was written, as entry 10's packet checks did. Both scripts were this folder's, at the SHA-256s entries 2 and 3 name, `bf29b5af…` and `7222d662…`. Their outputs, kept outside this folder, are `dev/dev_synthetic.out` and `dev/dev_loader.out` byte for byte, `2bcc745b…` and `03ddc2fb…`: 29 of 29 and 6 of 6. Neither reads a member or a point the terms register. Every other run in the record is named by an entry: each run with a folder in `dev/runs/` by the entry that gives the folder, and the rest by entries 2, 3 and 10. Nothing ran for this entry.

## 14. Runs from the review packets on other machines, and a count in entry 13 (2026-11-23T18:29:51Z)

The review packets carried this folder, and its development scripts were also run from them on other machines, outside this session. Those runs are logged here as they were reported to this session; their outputs are not in this folder. The packets' scripts were at the SHA-256s their entries name; the wrapper and the copy below were written there. None read a member or a point the terms register, and every read of a rigid family was at entry 5's or entry 11's points, from their seeds.
- **From the packets of 2026-11-22, before filing:** `dev/dev_synthetic.py` and `dev/dev_loader.py`, four times each; `dev/dev_entry4_replay.py`, once whole and once in part; the first point of entry 7's report, twice; entry 5's eight points from its seed, by another wrapper and without the arms; and entry 5's directions, rebuilt by a copy of `directions()` that kept the outside part's norm, with the four `N = 16` points read again at `h₀`.
- **From the first packet of 2026-11-23, after filing:** `dev/dev_control6.py` at `R1`, `‖φ‖²` = 0.5, over the whole ladder, and at 2 to `h₀/8`, where it was stopped; and its first read at `R1`, 0.5, once more, against `controls.perturbed_run`.

Entry 13 counts one run where there were two, one per script, from one check. Nothing ran for this entry.

## 15. The scoring, and its verdict paths on synthetic records (2026-11-24T01:41:12Z)

`score.py` `12e06fca8160abad84c88b8bfa70de0b636da13f5b2329e9efdd7278032de34c` is the scoring of `DRIVER_PLAN.md`'s items 3 and 5: (R1) to (R3), the outcomes kept apart, and the verdict with its stops, as pure functions on records. `test_verdicts.py`, the part of the terms' test 4 that needs no driver, ran twice into `dev/runs/`. It read synthetic records only: no instrument, no evolution, and no file but `score.py`, with `readcore.py` imported.
- **First,** into `dev/runs/20261124T014004Z/`, with the script as first written, `61cf410a6bfe55121984ad12f8d57220fdc3720ca39c852ead6d1b6240aaf972`, kept in `dev/entry15_as_run/test_verdicts_first.py`. `test_verdicts.out` `e504fc51f2ac2b454edd50198ea7285fb5cd19e3820ce66fbc98c7c19a819b8a`: 32 of 32. Its line on what stops printed a set, whose order Python draws afresh in each process, so that output would not reproduce byte for byte.
- **Again,** into `dev/runs/20261124T014025Z/`, with that line sorted and nothing else changed, `test_verdicts.py` `3cbd616816ae277c0c8514d5237cbf24c4e979b2e8c3a0a4d2a9ae93dbcf9c48`. `test_verdicts.out` `b3a014574b7a6f8782239ba92a5f06cf3ab7da37340d277c318bd384139ac879`: 32 of 32, every other line as the first run's.
- **The point records, 15:**
  - one passing on a ladder;
  - one for each outcome or edge of the read's scoring: a failed admission at step 1, a run past `C̄`, a missing read, an Unresolved group, two failed values, the window, ten floors, eligibility on the finer read's floors and not the larger's, (R3)'s sign, the double group's form at `h₀`, and (R2) alone;
  - a point without a ladder, inside the factor 2;
  - a real triple, with no sign read.
- **The run records, 9:**
  - every slot QUALIFIED;
  - a common gate failed, and an arm left green, each stopping the run;
  - `R2` failing alone, with `R4` and `R5` QUALIFIED;
  - control 1 at the members failing during the slots, which stops the run;
  - Verlet's cross-check failing and stopping nothing;
  - a slot, and the common gates, not complete;
  - what stops after each failure.
- **The arms, 8,** each a mutation of a temporary copy of `score.py` that turned its case red: the window at 0.5; ten floors of the larger read; the factor 2 at 1; step 8 at its whole bound; one slot failing them all; a slot passing incomplete; a report scored; and (R3) at the scored read alone.
- **Not yet:** the stops and the resume through the driver, which follow with it.

## 16. The scoring's review packet, run elsewhere, and the scoring's second version (2026-11-24T02:04:52Z)

**Runs outside this session.** From the scoring's review packet, on another machine, as reported to this session: `test_verdicts.py` once, 32 of 32, and `score.py` on synthetic records of that review's own, which probed the omission paths and a complex quartet beside an imaginary group. Their outputs are not in this folder. None read a member or a point the terms register.

**What those runs found,** each confirmed here by reading the code:
- an owed item written as a report met its obligation, and an empty obligation list qualified;
- a record with no groups passed;
- a step read twice kept only its last read.

**The second version.** `score.py` `d420d5978fc4bc4b1bcd61ec5e17973f16ac7bf44d724451827d8e49036a13e3`, which entry 15 had at `12e06fca…`, takes these changes:
- A point is held to a frozen inventory passed apart from its record, as `loader.leading` gives it. A record whose groups differ from it in number, class, size, sign or `L_g`, whose ladder differs from (R1)'s placement, whose steps are not (R1)'s or repeat, or whose arrays lack a group, fails its admission before any value is scored.
- An obligation is met only by a scored item that passed, and something must be owed. The obligations are checked before any verdict: exactly the four parts, none empty, none repeated.
- Every read is reported for each group: its error, deviation, stored deviation, floor and sign. So is M8.16.1's two-term residual, `|λ_g − εκs_g − ε²c_g| / (ε|κs_g|)` at the reached amplitude, where M8.16.1 froze a next-order value; and at `N = 24` the next-order floor, the error at `h₀`.

**Its run.** `test_verdicts.py` `69b013a6b4611998a1375772fb9543fba575de8534ed4010728d9aa2b54c498b` ran once into `dev/runs/20261124T020425Z/`. `test_verdicts.out` `e305d94564178f8e86b99f13dc9d63a578b6318a793321b836a69926c0d46546`: 51 of 51.
- **The cases:** entry 15's 24, and 14 more: no groups; a group dropped; a sign and an `L_g` against the frozen ones; a step read twice, the wrong read first; C2b at `ε = 2`, `N = 24`, without its ladder; a class misspelt; a read short of a group; a complex quartet; two groups with only the first off, and with only the second; the reports; an owed control written as a report; and obligations empty, missing or repeated.
- **The arms:** entry 15's 8, and 5 more: a report meeting an obligation; the inventory uncounted; a step read twice allowed; the ladder's placement unchecked; and the frozen sign unread.
- **What it read:** synthetic records only, with no instrument and no evolution.

## 17. Entry 15's two files kept (2026-11-24T02:05:35Z)

Entry 16 changed `score.py` and `test_verdicts.py`, so the files entry 15 names are kept beside its first script in `dev/entry15_as_run/`, rebuilt from the session's record of writes and edits:
- `score.py` `12e06fca8160abad84c88b8bfa70de0b636da13f5b2329e9efdd7278032de34c`, the file as first written;
- `test_verdicts.py` `3cbd616816ae277c0c8514d5237cbf24c4e979b2e8c3a0a4d2a9ae93dbcf9c48`, the first script, `61cf410a…`, with its one edit, the sorted print.

Each equals the SHA-256 entry 15 names for it. Nothing ran for this entry.

## 18. The scoring's second review packet, run elsewhere, and the scoring's third version (2026-11-24T02:26:14Z)

**Runs outside this session.** From the scoring's second review packet, on another machine, as reported to this session: `test_verdicts.py`'s 51 cases, and `score.py` on further synthetic records of that review's own, probing which references a record could bring. Their outputs are not in this folder. None read a member or a point the terms register.

**What those runs found,** each confirmed here by reading the code:
- the scoring took its stored centre, its stored deviation and the allowance at `N = 16` from the record it judged;
- a residual vanished when the record left out its next-order value;
- the inventory had no adapter to the loader, whose key is `L` where the scoring read `lead`.

Another review found the reference's amplitude unstated.

**The third version.**
- **`loader.py`** gains `reference(point)`: the point, the stored reached amplitude, and for each stored slow group, in the stored record's order, which the read's admission holds:
  - its spectrum index, class, size and sign;
  - its stored centre;
  - `L_g` at that amplitude;
  - the stored deviation;
  - M8.16.1's next-order `c_g(N)` where it froze one.

  Every value comes from the pinned record and `FROZEN.json`. To build it, `leading` and `pair_leading` now carry each group's spectrum index and stored place.
- **`score.py`** `5138642abe94f236db7f6d7f67ffcfc778f77d21c5a8b577e87a858857d53cb2`, which entry 16 had at `d420d597…`. Its record carries measurements only, and a record that brings references of its own fails its admission.
  - Every reference comes from `loader.reference`. Without a ladder, the allowance comes from the passed score of the same member and amplitude at `N = 16`, its N = 16 dependency.
  - A record whose floors or bounds are not finite, or below zero, fails its admission.
  - Every item's `passed` must be a Python bool. The obligations' docstring says the driver checks them against the frozen schedule.
  - No `L_g` is compared twice, so no new tolerance enters.

**Its runs,** three, into `dev/runs/`, with `score.py` as above:
- **First, `20261124T022350Z/`:** the test as first written, `e37faf3db4f6e525a51e94a241853f2291ab1a5916a477304010340f6e8607e2`, with `loader.py` as first written, `ca50bff5ad55c42030b21ffce4856107b3448c7af4a55f00a72ec071eddc7908`, both kept in `dev/entry18_as_run/`.
  - It stopped at the loader's case on an `AttributeError`: `reference` parsed M8.16.1's next-order values, written as decimal strings, with the loader's parser for its fractions.
  - Its `test_verdicts.out` `8a8c1310aa569c165917ac7ce9fcc12ad644b16e10b08fbe041c54d6a53b4848` is withheld from the repository, since its traceback names local paths.
- **Second, `20261124T022418Z/`:** with that fixed, `float` on the strings, `loader.py` `44ea3aebb63e48b86df4962a940a61a28b709d847faf971fbc5c8f5546ea93e7`.
  - The loader's case passed. The run stopped at the arm that leaves the arrays uncounted, whose mutated scoring raised an `IndexError` on the short record, which the test did not catch.
  - Its `test_verdicts.out` `d3f07abf227e4ee4bda206c39dd94e8b5805690721800c3d5f07e7e931407983` is withheld likewise.
- **Third, `20261124T022451Z/`:** the test counting an exception under an arm as its case's failure, and a mutation that does not load as the arm's own defect, `test_verdicts.py` `4775f8f1d208971d89306401b1b711955a4625a98702d34f2248780f713fce9c`. Its `test_verdicts.out` `22e5bbba8a91944a2a2736fadc6d36da094715a8f728209d5bfb28884292f19e`: 64 of 64.
  - **The cases, 47:** among them a record with a stored centre of its own; another point's reference; a floor below zero and a bound not finite; the N = 16 dependency missing, failed and another point's; a large error against its true dependency; the residual at a reached amplitude off the nominal one, and none without a next-order value; numpy's bool refused; and the loader's reference on P5 and C2a at `ε = 1`, `N = 16`, with its schema, its next-order values, and a record built on it scored as passing.
  - **The arms, 17:** eleven of entry 16's 13, the other two gone with the comparisons the reference replaced, and six more: the arrays uncounted; a record's own references accepted; a failed dependency accepted; the residual at the nominal amplitude; a floor below zero accepted; and numpy's bool accepted.
- **What they read:** synthetic records, and two pinned stored records through the loader, with no instrument and no evolution.

## 19. Entry 16's two files kept (2026-11-24T02:26:33Z)

Entry 18 changed `score.py` and `test_verdicts.py`, so the files entry 16 names are kept in `dev/entry16_as_run/`, taken from the scoring's second review packet, which carried them byte for byte:
- `score.py` `d420d5978fc4bc4b1bcd61ec5e17973f16ac7bf44d724451827d8e49036a13e3`;
- `test_verdicts.py` `69b013a6b4611998a1375772fb9543fba575de8534ed4010728d9aa2b54c498b`.

Each equals the SHA-256 entry 16 names for it. Nothing ran for this entry.

## 20. Entry 18's `score.py` kept, and a phrase in its docstring fixed (2026-11-27T16:25:56Z)

**Entry 18's `score.py`,** `5138642abe94f236db7f6d7f67ffcfc778f77d21c5a8b577e87a858857d53cb2`, kept in `dev/entry18_as_run/score.py`, copied before the change below.

**The change.** In `score.py`'s account of the N = 16 dependency, "whose error at h0 and h0 give the allowance" now reads "whose error at its own h0, e16, and that h0, h16, give the allowance", and the paragraph is rewrapped. Only the module's docstring changed: the rest of the module parses to the same tree.

**Its runs,** two, into `dev/runs/`, with `test_verdicts.py` and `loader.py` as entry 18 names them:
- **First, `20261124T023436Z/`:** the phrase replaced on its line, which left that line wider than the docstring's others. That `score.py`, rebuilt by the same replacement from entry 18's, is `22f40991cf8ca9506442b43637872d481d6caf9d60ae4f86544c85802eb37831`, kept in `dev/entry20_as_run/score_first.py`. Its `test_verdicts.out` `22e5bbba8a91944a2a2736fadc6d36da094715a8f728209d5bfb28884292f19e`: 64 of 64.
- **Second, `20261124T023500Z/`:** the paragraph rewrapped, `score.py` `935cf1bebbb1d1b9b363042a1acea2718048230114fd926d8b8985bbe8ff7576`. Its `test_verdicts.out` `22e5bbba8a91944a2a2736fadc6d36da094715a8f728209d5bfb28884292f19e`: 64 of 64.

Both outputs are byte for byte the output of entry 18's third run, since the test prints no docstring.

**Entry 18's account of the runs elsewhere, completed.** Those runs also scored an obligation list cut down with its run to one passing item, on which R4 still qualified, and a refit floor below zero, which passed. Entry 18's third version refuses the floor, and the obligations' docstring leaves their check against the frozen schedule to the driver.

## 21. The scoring's third review packet, run elsewhere, and the scoring's fourth version (2026-11-27T17:07:02Z)

**Runs outside this session.** From the scoring's third review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- `test_verdicts.py` twice, one output hashed, which is byte for byte the output of entry 20's second run;
- `score.py` on synthetic records of that review's own: flags held as strings, a centre with three components, a real group carrying a Krein result, a member under another slot, an `h0` not finite, below zero or changed, and a dependency's error changed;
- `loader.reference`, reading P5's and C2a's stored records at `N = 16` and 24, to compare their groups' order across the cutoffs;
- on one of those machines, `loader.reference` at all 41 registered reads, on the full stored records at MIT's `main`: every one built, and none refused.

None evolved a member or read a point in time.

**What those runs found,** each confirmed here by reading the code:
- the point's own `h0` was never checked. Without a ladder, an infinite one passed every group, and one ten times larger widened the allowance from 5.9 × 10⁻⁵ to 3.9 × 10⁻³; with a ladder, one not a number or below zero passed;
- a flag held as a string read as true, as the admission's "false" and a Krein definiteness "False" did;
- a centre with three components was read by its first two, a real group's Krein result was accepted, and a member labelled with another slot passed.

They also found P5's groups stored in different orders at `N = 16` and 24, which the dependency's match by spectrum index absorbs.

**Entry 20's dates.** Its two runs were made on 2026-11-24, at the times their folders name, after entry 19; the entry was written on 2026-11-27.

**Kept before the change,** since it changes the files they name:
- entry 18's `test_verdicts.py`, `4775f8f1d208971d89306401b1b711955a4625a98702d34f2248780f713fce9c`, kept in `dev/entry18_as_run/test_verdicts.py`;
- entry 18's `loader.py`, `44ea3aebb63e48b86df4962a940a61a28b709d847faf971fbc5c8f5546ea93e7`, kept in `dev/entry18_as_run/loader.py`;
- entry 20's `score.py`, `935cf1bebbb1d1b9b363042a1acea2718048230114fd926d8b8985bbe8ff7576`, kept in `dev/entry20_as_run/score.py`.

**The fourth version.**
- **`score.py`** `0ffdc799447c4b3d8d457dfdf9e67c910a0e216854aa4c4a3cb6753c243876d1`:
  - its record's flags must be Python bools, and none is read before the record is found well formed;
  - its `h0` must be finite and positive, and the one the driver fixed before the point's evolution, which `score_point` now takes apart from the record;
  - each centre must be two finite numbers. An imaginary group's Krein result must be one that `readcore.krein` gives, (1, True), (-1, True) or (0, False), and a real group's or a complex quartet's must be None; (R3) reads definiteness as `True` itself;
  - the record's slot must be its reference's;
  - `stops()` checks the items' bools, as the verdict does;
  - the two-term residual takes M8.16.1's frozen `kappa_s` beside its `c_g`, as M8.16.1's `checks.py` computes it;
  - its docstring names what the contract leaves to the driver, each owed an integration test in the driver's piece.
- **`loader.py`** `ea07df90361f9fae306d3c7916ae1d1bac03d3a835615d4307991c7bc42b0179`: `reference` gives the member's slot as M8.16.1 froze it, and each group's `kappa_s` beside its next-order value. It raises a refusal where it asserted, and its docstring says that the per-group stored deviation is its own, M8.16.1's `RECORD.md` reporting each point's largest.

**Its run,** one, into `dev/runs/20261127T170535Z/`, with `test_verdicts.py` `2c560093e37f5f9712b0072c549ee396b312c61fbd27c9d255713f13781edb53`. Its `test_verdicts.out` `71ab3920203b8db05f03a4459af7092d6254ec416d60d8e35262bbeff9558be1`: 82 of 82.
- **The cases, 56:**
  - Nine are new: an `h0` not finite, as fixed, without a ladder; one not a number, below zero or zero, on a ladder; one ten times the one fixed; a flag held as a string; a Krein result out of place; a centre with three components; C2a labelled R2; `stops()` given numpy's bool; and P5's groups at `N = 16` and 24, stored in the orders [2, 1, 0] and [2, 0, 1], each allowance taken by its own spectrum index.
  - The reports' case now reads the residual on M8.16.1's `kappa_s`, and the loader's case the slot and `kappa_s`.
- **The arms, 26:** entry 18's 17, and nine more: the point's `h0` unchecked; the fixed `h0` not compared; the flags untyped; a Krein result out of place accepted; a centre's components uncounted; the slot not compared; the dependency matched by place; `stops()` without the item check; and the residual on `L_g`, not M8.16.1's `kappa_s`.
- **What it read:** synthetic records, and P5's and C2a's pinned stored records through the loader, with no instrument and no evolution.

## 22. The scoring's fourth review packet, run elsewhere, and the scoring's fifth version (2026-11-27T17:27:59Z)

**Runs outside this session.** From the scoring's fourth review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- `test_verdicts.py` once, its output hashed, which is byte for byte entry 21's;
- `loader.load`, `loader.check` and `loader.reference` at all 41 registered reads, on the packet's stored records: 134 group instances and 40 next-order values, each against `FROZEN.json`, with (R1)'s ladder placed at 19 of the reads;
- on another machine, `loader.reference` at all 41 registered reads from the packet's own records, P5's stored orders, and M8.16.1's frozen κs against the loader's `L_g/ε`, which agree to 3.2 × 10⁻¹⁰;
- `score.py` on synthetic records of that review's own: points stopped early, and run items whose flags are out of place.

None evolved a member or read a point in time.

**What those runs found,** each confirmed here by reading the code:
- a point stopped early lost its own outcome. A run past C-bar whose ladder stopped short was recorded as a failed admission for the steps it lacked, a continuation's failure lost its reason to the same, and a record without an `h0` raised a `KeyError`;
- an item's `scored` was read by its truthiness: "false" met an obligation, and None kept a failed item from stopping its slot;
- a bool passed as a number.

**Kept before the change:**
- entry 21's `score.py`, `0ffdc799447c4b3d8d457dfdf9e67c910a0e216854aa4c4a3cb6753c243876d1`, kept in `dev/entry21_as_run/score.py`;
- entry 21's `test_verdicts.py`, `2c560093e37f5f9712b0072c549ee396b312c61fbd27c9d255713f13781edb53`, kept in `dev/entry21_as_run/test_verdicts.py`.

`loader.py` is unchanged.

**The fifth version.** **`score.py`** `086a7edee12537eeec46a57de7257f5c237f31092e9260991d5b7288133b110f`:
- the record is checked in two stages:
  - its header always: its flags, each a Python bool; no references of its own; its point and slot, the reference's; its ladder, (R1)'s placement; and, where its admission failed, the failure named;
  - its measurements only where it claims its admission and no stop: its `h0`, (R1)'s steps, each read's arrays, values and Krein results, and its dependency;
- so a point stopped early is recorded with its own outcome, a failed admission with its reason or a run past C-bar, and the measurements its stop prevented are not asked of it. `score_point` takes `h0` as None where none was fixed;
- an item's `scored`, where written, must be a Python bool;
- a bool is not read as a number.

**Its run,** one, into `dev/runs/20261127T172712Z/`, with `test_verdicts.py` `0d5feada6096ec132cbdb89c7c848373345eba6d9ef44b0591916432b9ac5cd3`. Its `test_verdicts.out` `1f1c0321bf8f8227dc31dc8db2c457e4d4ca9017229e8157fa8e8d918fc71ccd`: 92 of 92.
- **The cases, 61:**
  - Five are new: a continuation's failure before any evolution, with no `h0` or read, keeping its reason; a run past C-bar with its ladder short, recorded as that alone; a failed admission naming no reason; a number held as a bool; and `scored` held as a string or as None, refused at the verdict and at `stops()` beside a legitimate report.
  - `P_missing`, a point that claims its admission and no stop but lacks a read, still fails its admission.
- **The arms, 31:** entry 21's 26, and five more: a stopped point held to its measurements; the measurements never asked; a failed admission's reason unasked; `scored` untyped; and a bool taken for a number.
- **What it read:** synthetic records, and P5's and C2a's pinned stored records through the loader, with no instrument and no evolution.

## 23. The scoring's fifth review packet, run elsewhere, and the contract (2026-11-27T17:58:39Z)

**Runs outside this session.** From the scoring's fifth review packet, on another machine, as reported to this session. Their outputs are not in this folder:
- `test_verdicts.py` once: 92 of 92, its output byte for byte entry 22's, on Linux with Python 3.13.5 and NumPy 2.3.5;
- `score.py` on synthetic records of that review's own: points stopped early, a stopped point's identity and slot, both stop flags at once, a stop flag out of place, and numbers of other types.

None evolved a member or read a point in time.

**What those runs found:** nothing to change. Each stopped record ended with `passed` False, with no group scored.

**The contract.** The scoring's fifth version stands as the contract for the read, the controls and the driver: `score.py` and `test_verdicts.py` as entry 22 names them, and `loader.py` as entry 21 names it, each file unchanged since. Nothing ran here for this entry.

## 24. The durations, and the timing run for the cost (2026-11-27T18:11:46Z)

**A console read first,** which kept no file: through `loader.py` as entry 21 names it, the slow groups of four stored points at `N = 16`, C3 at `ε = 2` and P5, C2a and the hexagon at `ε = 1`, to see how a stored record holds its eigenvalues.

**`loader.py`** `0fa68dbb6d56f4eb074aaf7b67812b85cf7a155111c38ab30b07a4d19e598aaf` gains, for DRIVER_PLAN.md's item 8:
- `MEMBERS`, the terms' § THE MEMBERS, and `reads()`, its 41 reads, in one place for the dry run, the guard and the driver;
- `duration(point)`, THE READ step 7's rule: the larger of one period of the slowest imaginary slow group, 2π over the smallest |Im λ| among the imaginary groups, and three e-foldings of the smallest positive real part, 3 over the smallest |Re λ| among the real groups and the complex quartets, each where it applies.

**The durations,** `dev/dev_durations.py` `f87b23d53a183e50259f95da5b4d4f11c7b5dd94f4c6f8e65718c2c1b3041b55`, into `dev/runs/20261127T180356Z/`, reading the stored records alone. Its `dev_durations.out` `ee2beeb0c95b990772b9a4638c5ec962ee928a0febf8d280a7a612a7ad0ad1f4`: 4 of 4.
- Every one of the 41 reads has a duration. The shortest is C3's at `ε = 2`, 156.4 at `N = 16`, and the longest P5's at `ε = 1`, 6,721.6 at `N = 24`: the terms' "about 160" and "about 6,700".
- At the free-field step, `h₀ = 1.6/√(N(N+2))`, the most steps of any member's run are 2,275,442 at `N = 16` (P5 at `ε = 1`, at `h₀/32`), 132,873 at `N = 24` (C2b at `ε = 2`, at `h₀/32`) and 70,261 at `N = 32` (P5 at `ε = 2`, at `h₀`). The step is smaller at amplitude, so these are lower bounds.
- The arm, the rule with the fastest imaginary group in place of the slowest, turns the longest-duration check red.

**The timing run,** `dev/dev_timing.py` `04ee9fbcd7f5bf7719b77f8e6e019c0b47b3bf78d12d5e1567e8ffbd710a9956`, into `dev/runs/20261127T180557Z/`, its `dev_timing.out` `4495547e413e7b4473c1cce37825bc98171fba00d4f2c2b292dd48782b17e650`.
- **What it measured:** each slot and cutoff the controls and the members use, `R1` to `R5` at `N = 16` and 24 and `R2`, `R4` and `R5` at 32, each in its own process. Its state is a development multi-level state from seed 7300404, and no member was continued or evolved. The rigid slots also gave the step at the rigid point, `κ = 1`, by the design's § 5 formula alone.
- **What it ran on:** the prototype's `controls.py`, `timearm.py` and `fftcubic.py`, at the SHA-256s its `SHA256SUMS` lists.
- **One step of the splitting** with the FFT cubic took 6.3 to 13.6 ms at `N = 16`, 67 to 143 ms at `N = 24` and 93 to 171 ms at `N = 32`; with the cubic off, 10 to 14 µs.
- **The cost it infers:**
  - 176 core-hours for the controls, the splitting alone, 151 of them control 5's ladder with control 9's drift at `N = 24`;
  - 2 for the dry run;
  - 294 for the members' runs at the free-field step, against the terms' COMPUTE of about 205.

  In all about 472 core-hours, about 118 hours at four single-thread jobs.

**A repeat in the foreground,** to tell the process's placement from the step's cost:
- **First, `20261127T180917Z/`:** it stopped at its arguments before any measurement, since the shell passed each slot and cutoff as one argument. Its `dev_timing_foreground.out` `61b621579bcc13a96422b614968cc919de266828821a4ac5ca9ac4beb392ad5d` is withheld from the repository, since its traceback names local paths.
- **Second, `20261127T180944Z/`:** `R4` at `N = 16` and 24, its `dev_timing_foreground.out` `80056d1d298e8ccdd5b62d65c7bf3b7b1223bdef20f884eee08e373ae2f9b712`: 12.2 and 105.7 ms per step, within 7 % of the timing run's. So the placement did not set the cost.

**The conditions.** Low Power Mode was on throughout, and another process held one core during the repeat. On the same Python, numpy, scipy and platform, the prototype's control 10 recorded about half these per-step times, 5.7 and 59.5 ms in `R4` at 16 and 24. Every cost above is measured under these conditions.

## 25. The controls on this task's states and the dry run, at development sizes (2026-11-27T18:38:15Z)

**A console read first,** which kept no file: the instrument's levels in `R1` to `R5` at `N = 8` and 12, by the pinned basis, to see what the development sizes' states hold. At 12, `R2` holds one level, its seventh.

**Entry 21's `loader.py`,** `ea07df90361f9fae306d3c7916ae1d1bac03d3a835615d4307991c7bc42b0179`, kept in `dev/entry21_as_run/loader.py`. It is rebuilt from today's file by removing entry 24's two additions, and equals the SHA-256 entry 21 names.

**`qcontrols.py`** `08cf6dcc489743ee44e222f7bc7c7072048e9f7305a9e7f5fd1b5f4abcb5d786`, DRIVER_PLAN.md's item 4: the prototype's controls 1 to 9 under its `REG` with the terms' changes, in a context over `controls.Ctx` for each part the verdict scores apart.
- Controls 3, 4, 5's matched wave, 7 and 8 are judged on the larger of 10⁻¹⁰ and ten times their floors; controls 1 and 2 keep their tolerances.
- Control 6 is new: on (R1)'s ladder, with each frequency's nine-tenths floor, and its copy of the read held to `controls.perturbed_run` at `h₀`.
- Control 9 is recomposed: the energy order under the window, and the drift on control 5's continuum-started waves.

**`dry.py`** `8a5578cf85db37777e6e6ac1f6a2e9d31bf3ba799a8d87b92f3e772dba1de67b`, the terms' test 1: every round-off control's floor with the cubic off, the plan checked before any run, and the ceiling table with its check.

**The dry run's smoke,** `dev/dev_dry.py` `55d170f8a060f86853a5510822a0e6a2353e27915a2994da771b3142e3a9eb63`, into `dev/runs/20261127T182237Z/`, its `dev_dry.out` `0526ebeee1da9de101a050034649ecc9cbd5664fc390770e0bbc7e5185d142c4`: 5 of 5.
- **Its sizes:** development seed 7300505; `N = 8` and 12; the prototype's development durations.
- **Its floors:** all 117 lie between 0.0e+00 and 5.4e-14, so every ceiling there is 10⁻¹⁰.
- **The arms:** a plan with one run's cubic on is refused before any context is made; ceiling tables missing a multi-level cutoff or a member's cutoff are each refused.
- **Its floors' file,** `dev/runs/20261127T182237Z/out/floors.json` `49dabd0e48b193aaf9b04fc4783701ddea288ae1ce897ae042ba86a72b73c0a9`, is the controls' smoke's input.

**The controls' smoke,** `dev/dev_qcontrols.py` `f8336d1af12eba00bdceba63df5ed0bcd6a84819ccc7119939737959d1f0bc06`, into `dev/runs/20261127T182327Z/`, its `dev_qcontrols.out` `c5b9f263b012e7373ff10dfcdbcb3802494c1b379df5f7f645abf4d14a6f6fba`: 5 of 5.
- **Its sizes:** development seed 7300606, on those floors, at the same sizes.
- **What ran:** every context, each of its controls, with a bool verdict. Each passed but control 9's drift in the rigid families' context.
- **Control 9's drift** failed in `R3`, at 1.07e-02 to 1.14e-02 of the largest oscillation at five of the six steps, over this run's T9 = 100; `R1`'s ran from 9.5e-04 to 2.9e-03. That is the development duration, not the code. Over a tenth of T9, a pure oscillation at the rigid wave's radial frequency, (4ω² + 2κ)^(1/2), moves the two tenths' means apart by at most 4/(ω_r T9/10) of its amplitude. In `R3`, at 6.16, that is 0.065 over 100 but 0.0032 over the registered 2,000; in `R1`, 0.0047 over 2,000, the prototype's reading 8.
- **Control 6's copy** of the read agreed with `controls.perturbed_run` at `h₀`.
- **The arm:** the kick at half its factor at `h₀` in `R1` leaves a frequency outside `b + 2|e(h₀)|` of its exact value.

**What they read:** development states alone, at sizes and durations the terms do not register, and no member or stored record. They ran on the prototype's `controls.py`, `timearm.py` and `fftcubic.py`, at the SHA-256s its `SHA256SUMS` lists.

## 26. Runs that entry 25 does not name, piece 2's review packet run elsewhere, and two corrections to entry 25 (2026-11-27T19:38:41Z)

**A console read that entry 25 does not name,** at 18:19Z on 2026-11-27, which kept no file: the instrument's slot names and its quaternionic slots, `group2i.SLOTS` and `SPINORIAL`. Run without `-B`, it wrote bytecode caches into the prototype's folder and into M8.16.1's `instrument/`. Both were ignored by git and in no packet, and both were removed the same day.

**Runs outside this session.** From piece 2's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- `dev/dev_dry.py` once: 5 of 5, its 117 floors at most 6.0 × 10⁻¹⁴;
- `dev/dev_qcontrols.py` in part, stopped by that review's limit during the common gates' control 9, before the rigid families' context;
- `dev/dev_durations.py` once: 4 of 4;
- `dry.check_ceilings` on synthetic changes to the smoke's ceiling table, each accepted: a free mode's ceiling removed while another level of its slot kept its own; a rigid key renamed; a reversibility ceiling set to NaN; a member's charge ceiling set to 10³⁰;
- on another machine, the 41 durations recomputed from the stored records' JSON, apart from the loader.

None evolved a member or read the rigid families with the cubic on.

**What those reviews found,** each confirmed here by reading the code:
- the charges' floor runs counted steps at the free-field step, took the read with the most steps rather than the longest duration, and kept one slot for each cutoff;
- `check_ceilings` held the table's slots and cutoffs, not its keys or values;
- a control that fails leaves its dependants, controls 7 and 8 on control 4's runs and control 9's drift on control 5's, to run on incomplete records;
- entry 25's controls' smoke read the rigid families at the registered point, as below.

**Entry 25's rigid context, against the split.** Its parameters kept the prototype's `kappa = 1.0`, so its controls' smoke read the rigid families at `‖φ‖² = 1`, the registered point, at `N = 12`. It did so through controls 5 and 6, control 9's drift and the halved-kick arm, with the cubic on.
- **What the terms allow:** their split reads the rigid families in development only at `‖φ‖²` = 0.5 and 2, at `N = 16` and 24, never at 1 at any cutoff. So entry 25's "development states alone" is wrong for that context.
- **Why the seal holds:** `N = 12` is no registered cutoff, and nothing was changed after these readings.
- **What it repeats:** the prototype's registered controls read these families at `‖φ‖² = 1` and `N = 12`. Control 5's continuum errors at t5 there repeat that record in `R1` and `R3`, within about 10⁻⁹ relative at every step it holds, on an `h₀` the same to round-off.
- **What it read beyond that:** control 6 passed in `R1` and `R3`, control 9's drift failed in `R3` at `T9 = 100`, and the halved kick left a frequency outside its bound.
- **Its dry run** took the rigid floors there with the cubic off. Those runs are free waves of a single-level development state, which the split's "single-level states from development seeds" admits.

**Entry 25's reading of control 9's drift, restated.** The failure is consistent with the shorter development duration, and the pure-oscillation estimate there explains its scale. The registered-duration result remains unmeasured, and the criterion stands as the terms fix it.

**Kept before the change,** since piece 2's second version changes the files entry 25 names:
- `qcontrols.py`, `08cf6dcc489743ee44e222f7bc7c7072048e9f7305a9e7f5fd1b5f4abcb5d786`, kept in `dev/entry25_as_run/qcontrols.py`;
- `dry.py`, `8a5578cf85db37777e6e6ac1f6a2e9d31bf3ba799a8d87b92f3e772dba1de67b`, kept in `dev/entry25_as_run/dry.py`;
- `dev/dev_dry.py`, `55d170f8a060f86853a5510822a0e6a2353e27915a2994da771b3142e3a9eb63`, kept in `dev/entry25_as_run/dev_dry.py`;
- `dev/dev_qcontrols.py`, `f8336d1af12eba00bdceba63df5ed0bcd6a84819ccc7119939737959d1f0bc06`, kept in `dev/entry25_as_run/dev_qcontrols.py`.

Nothing ran for this entry.

## 27. Piece 2's second version: the members' coverage, the tables held whole, the failures and the split (2026-11-27T20:44:58Z)

**Three console reads that entry 26 does not name,** each keeping no file:
- at 19:37Z and 19:38Z on 2026-11-27, control 5's rows in the prototype's registered record, `record/05_c5.json`, beside those of entry 25's controls' smoke: their `h₀` and their continuum errors at t5, the comparison entry 26 reports;
- at 19:42Z, the types of `lam` and `eps_reached` at one stored point of P5 at `N = 16`, for `dry.step_bound`.

**`qcontrols.py`** `ef38ccd26993ac4ee8ec254880bed27119945284e37de7c73c062e6efae4bfb3`, its second version:
- **The ceilings:** a floor that is not a finite number at least zero is refused, never passed through `max()`.
- **The split:** controls 5 and 6 hold it before any evolution, by `require_split`. Development reads the rigid families only at `‖φ‖²` = 0.5 and 2, the registered run only at the rigid point, 1, and either only at `N = 16` and 24.
- **The failures:**
  - Controls 7 and 8 run only on control 4's whole runs, and control 9's drift only on control 5's. Otherwise each is skipped and recorded so.
  - `run_context` runs one context, and with `stop_on_failure` ends it at its first failure, as the registered driver will call it. `run` is for development runs alone.

**`dry.py`** `852d8e46eb0ca56a811817cff4cdc6cd22bf4d8369c3a43f943ed33879e14640`, its second version:
- **The members' coverage,** `coverage`: one charges run for each member slot and cutoff, nine in all.
  - Each lasts the longest duration of any read there and steps at the smallest step any read there takes, so it reaches every read's step count there.
  - Each read's step is its `h₀` by `step_bound` over its finest ladder step. `step_bound` is the design's § 5 bound on pinned stationary information.
  - A member's carrier, `(c₀, i√λ c₀)`, has `H(0) = λε − V₄`, at most `λε`, since `V₄ = ¼∫|ψ|⁴` is at least zero and `e c₀ + cubic(c₀) = λc₀` (DERIVED). The bound takes `H(0)` a tenth above that, `COVER_MARGIN`, for the perturbation (INFERRED).
- **The check before a registered evolution,** `check_coverage`, refuses a run longer or finer than its coverage, or a slot and cutoff with none.
- **The members' floors and ceilings** are keyed by slot and cutoff.
- **The tables:** `check_floors` and `check_ceilings` hold their exact keys, every value a finite number at least zero, and each ceiling its own floor's.
- **The docstring** says why the rigid floors lie inside the split.

**The coverage,** `dev/dev_coverage.py` `81f47adb0398b548e75c46cb230af67acbbee6dbaf527c4241a790b8a41cbb06`, into `dev/runs/20261127T194512Z/`, reading the stored records alone, its `dev_coverage.out` `6309f09b75f92a1224564fd693e049dd10266bc31ef0cdfd81cde310d2039ec4`: 6 of 6.
- **The nine runs** last from 266.0 to 6,721.6 time units and take from 11,602 to 6,559,640 steps.
- **Every one of the 41 reads' bounds** lies below its free-field step, at most 0.922 of it.
- **The duration and the step count apart:** at `R2` and `N = 24`, the longest read, C2b at `ε = 0.25`, differs from the read with the most steps, C2b at `ε = 2`, and the coverage reaches both.
- **The check:** `check_coverage` admits a run inside its coverage, and refuses a finer step and a longer duration at `R4` and `N = 24`. It also refuses a slot and cutoff with none, `R3` at 16.
- **The arm,** the coverage at the free-field step, turns the first check red.

**The dry run's smoke,** `dev/dev_dry.py` `a11eddbd6cbc01e317d30a40ffc02b0411422937c75963445d2b1239c1c3c8b7`, into `dev/runs/20261127T194535Z/`, its `dev_dry.out` `bc348940f2249cd6f9ba91b98e36c150e540eaf8371d3d71ec6c633d81458ee8`: 13 of 13.
- **Its sizes:** development seed 7300505, as entry 25's, with the multi-level states and the cubic's floors at `N` = 8 and 12. The rigid floors are at `N = 16`, at `‖φ‖² = 0.5` and again at 2 in a context of their own. The members' charges are in `R2`, `R4` and `R5` at 12, 20,000 steps each, observed every 32.
- **Its floors:** all 155 lie between 0.0e+00 and 6.49e-14, so every ceiling there is 10⁻¹⁰. They pass `check_floors` at both points, and their ceilings pass `check_ceilings`.
- **The arms:** 10 refused:
  - a plan with one run's cubic on, before any context is made;
  - ceiling tables with a multi-level cutoff gone, a member's slot gone, a free mode's ceiling gone while another level of its slot keeps its own, a rigid key renamed, a reversibility ceiling of NaN, or a member's charge ceiling of 10³⁰;
  - a step's rigid floor gone, and an energy ladder holding NaN;
  - `qcontrols.ceiling` on NaN, a negative, a bool and infinity.
- **Its floors' files,** `dev/runs/20261127T194535Z/out/floors.json` `075da4887920d101a8716d83e4d706a015652d4adb1a9e1b1d73c1561ecc56dc` and `dev/runs/20261127T194535Z/out/floors_kappa2.json` `2531a2a92f880a33a2b93ea75b371e14c023358bebc24813f4dfc354a5d0bcb7`, are the controls' smoke's inputs.

**The controls' smoke,** `dev/dev_qcontrols.py` `44634a3e656564b3ff25fb5b6bcf0fffe61518ab7fadcca5909828607947d511`, into `dev/runs/20261127T194604Z/`, its `dev_qcontrols.out` `e1b40727140900e33250a95d636661765861f75ec24c681925e85ac8b5d8553e`: 9 of 9, in about 52 minutes.
- **Its sizes:** development seed 7300606, on those floors. Every context ran at `‖φ‖² = 0.5`, the rigid families' at `N = 16`; then the rigid context ran again at 2.
- **What ran:** every context, each of its controls, with a bool verdict. Each passed but control 9's drift in the rigid context, at both points. Control 5's matched waves stood at 3.0 × 10⁻¹⁴ to 7.9 × 10⁻¹⁴ against ceilings of 10⁻¹⁰, and control 6 passed in `R1` and `R3` at both.
- **Control 9's drift** failed at 8 of its 24 readings over this run's `T9 = 100`. Its records, `09_c9.json` in each rigid context's folder, give each reading's largest oscillation and floor.
  - **Six sit far above their floors,** more than a thousand floors each, where drift over the largest oscillation is nearly the same at every step: `R1` at `h₀` at 2, 1.13 × 10⁻²; and `R3` at `h₀` to `h₀/16` at 2, 2.49 × 10⁻² to 2.70 × 10⁻².
    Each lies inside its slot's pure-oscillation scale over this duration, `4/(ω_r T9/10)` at the radial frequency `ω_r = (4(λ₀ + κ) + 2κ)^(1/2)`: 0.082 in `R1` and 0.060 in `R3` at 2.
  - **Two sit at the floor,** at `h₀/32`:
    - `R3` at 0.5: a drift of 1.06 floors against an oscillation of 11.7 floors, 9.03 × 10⁻², above that slot's scale of 0.068;
    - `R1` at 2: 0.62 floors against 33, 1.87 × 10⁻².

    Their scale is round-off's, not the duration's.
  - **The rest pass:**
    - at 0.5, `R1` from 1.59 × 10⁻³ to 6.30 × 10⁻³, its `h₀/32` unread at 3.8 floors, and `R3` from 1.50 × 10⁻³ to 2.22 × 10⁻³;
    - at 2, `R1` at `h₀/2` to `h₀/16` from 7.62 × 10⁻³ to 9.61 × 10⁻³, and `R3` at `h₀/32`, 1.72 × 10⁻³.
- **The arms:**
  - the kick at half its factor at `h₀` in `R1` leaves a frequency outside `b + 2|e(h₀)|` of its exact values, 3.741657 and 3.872983, which are `2Ω` and the radial frequency at 0.5;
  - a development rigid context at 1, and one at `N = 12`, are each refused before any evolution, and so is `qcontrols.run` called as the registered run;
  - stand-ins, with no evolution:
    - control 4 run past `C̄` keeps its cause, controls 7 and 8 are skipped and control 9 runs; with the stop, the context ends at control 4;
    - control 5 run past `C̄` leaves control 9's drift skipped; with the stop, the context ends at control 5.

**A console read after the run,** at 20:40Z, keeping no file: control 9's drift rows in the prototype's registered record, `record/09_c9.json`, at `T9 = 2,000`, `κ = 1` and `N = 12`, on its ladder `h₀` to `h₀/16`. Every row passed. At `h₀/16` the splitting's drift was 0.44 and 0.58 floors in `R1` and `R3`, against oscillations of 355 and 137 floors.

**What this leaves open.** In both runs the drift at a step whose oscillation stands within a few hundred floors is about a floor or less. There, `10⁻²` of the largest oscillation is reached only above about a hundred floors, while the drift is read from ten. Whether the registered ladder, to `h₀/32` at `N = 16` and 24 over 2,000, reads a step in that band is not measured (OPEN). The criterion stands as the terms fix it.

**The cost,** `dev/dev_cost.py` `951d1a2aee25334134b6e21d7d08c36a38a76679064c345da103d6b8e19e1f99`, into `dev/runs/20261127T194614Z/`, its `dev_cost.out` `04ebee5ee55c8783a522f2f38deb993ceb2cb6f95b49eada31fc737e01060450`. It evolves nothing: it prices the schedules `qcontrols.py` and `dry.py` now run on the per-step times of entry 24's timing run, under that run's conditions.
- **In all:** 675.1 core-hours: 176.3 for the controls, 18.2 for the dry run and 480.6 for the members' runs, at least 168.8 hours of wall time at four single-thread jobs.
- **The longest single context,** the rigid families' at `N = 24`, takes 157.2 core-hours on one job, as today's code runs it.

INFERRED throughout.

**What they read:** the rigid families only at the split's development points, `‖φ‖²` = 0.5 and 2 at `N = 16`. Otherwise they read development states, and the stored records for the coverage. No member was continued or evolved. They ran on the prototype's `controls.py`, `timearm.py` and `fftcubic.py`, at the SHA-256s its `SHA256SUMS` lists.

## 28. Piece 2's third version: the charges run held to what it ran, the carrier's energy restated, a skip ending its context, and runs elsewhere (2026-11-27T21:33:52Z)

**Runs outside this session.** From piece 2's second review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- `dev/dev_coverage.py` once: 6 of 6;
- `dev/dev_dry.py` once: 13 of 13, its 155 floors at most 5.37 × 10⁻¹⁴;
- `qcontrols.run_context` on four stand-in failures of controls 4 and 5, with no evolution;
- `dry.check_floors` on three synthetic changes to the smoke's charges records, each accepted: a completed step count of zero, a duration of 10³⁰, and a slot changed without its key;
- read-only work:
  - a bound on the perturbation's energy increment at all 41 reads, from pinned stationary information, at most 0.0082 % against `COVER_MARGIN`'s 10 %;
  - the cost rebuilt, 675.1 core-hours;
  - control 9's drift rows read from the saved records;
- on another machine, the 41 reads' `m` and `eps_reached` read from the stored records, and control 9's drift rows in the prototype's registered record and in entry 27's smoke.

None evolved a member or read the rigid families with the cubic on.

**What those reviews found,** each confirmed here by reading the code:
- a charges run's record was held to its floor alone, so a record whose schedule differed from the one `coverage` builds passed `check_floors`, and `check_coverage` trusted whatever schedule it was given;
- the time arm observes only at whole multiples of `every`, so a nominal duration fixes neither a run's final time nor its observations;
- entry 27's carrier energy wrote `ε` where the norm squared belongs. The instrument's `ε` is the continuation parameter, `λ − λ₀` (`branches.continue_to`), and `m = ‖c₀‖²` is stored apart;
- a skipped control named no first failure, so a context that skipped one could return with none named;
- a registered caller could leave `stop_on_failure` off.

**Entry 27's carrier energy, restated.**
- A member's carrier has `H(0) = λm − V₄`, at most `λm`, with `m = ‖c₀‖²` the stored record's, since `Σe|c₀|² = λm − 4V₄` and `V₄` is at least zero (DERIVED).
- `λε` bounds it because `m` lies below `ε` at every registered read, from 0.7364 to 0.9996 of it, by this entry's coverage run.
- `coverage` now refuses a read where it would not.

**Entry 26's note on the split, made plain.** No registered point, `‖φ‖² = 1` at `N = 16` or 24, was evolved. Nevertheless, entry 25's development at `‖φ‖² = 1` and `N = 12` lay outside the answer of 2026-11-22, which admits development at 1 at no cutoff. Its procedural disposition rests with the maintainer.

**Kept before the change,** since piece 2's third version changes the files entry 27 names:
- `qcontrols.py`, `ef38ccd26993ac4ee8ec254880bed27119945284e37de7c73c062e6efae4bfb3`, kept in `dev/entry27_as_run/qcontrols.py`;
- `dry.py`, `852d8e46eb0ca56a811817cff4cdc6cd22bf4d8369c3a43f943ed33879e14640`, kept in `dev/entry27_as_run/dry.py`;
- `dev/dev_coverage.py`, `81f47adb0398b548e75c46cb230af67acbbee6dbaf527c4241a790b8a41cbb06`, kept in `dev/entry27_as_run/dev_coverage.py`;
- `dev/dev_dry.py`, `a11eddbd6cbc01e317d30a40ffc02b0411422937c75963445d2b1239c1c3c8b7`, kept in `dev/entry27_as_run/dev_dry.py`.

**`qcontrols.py`** `d1f76e72cab28d3d28057900120bcd47d3a1182e469b8bf3b81a6ee80f17d8ce`, its third version: `run_context` names the first control that does not pass, a failure or a skip. With `stop_on_failure` it ends the context there, and a registered call without the stop is refused before any context is made.

**`dry.py`** `608a2dba677ff005fa44d7cae9ef26224132d3d13359a5ecec7dffc3178b7ccd`, its third version:
- **The coverage:** each charges run lasts the longest read's duration and one free-field step more.
  - The free-field step bounds every read's `h₀`, so a member's run rounded up to whole steps, or to whole observation blocks of `h₀`, still ends inside it.
  - `coverage` refuses a read whose `m` exceeds its `ε`.
- **The record:** `floor_charges` counts the observations its run completes. `check_floors` holds each charges record to its schedule: field for field and of the same type, its key its own slot and cutoff, and its observations the schedule's.
- **The check before a registered evolution:** `check_coverage` takes the dry run's charges table, with the evolution's actual integer step count and step. It refuses a run that steps finer, or ends later, than the completed run.
- **The rigid floors** keep the energy's drift with the cubic off beside its maximum, a diagnostic no ceiling reads.
- **The docstring** states the carrier's energy with `m`.

**The coverage,** `dev/dev_coverage.py` `5d80657299ed0bf180c93d55723941f2283dd43dfac863cabc1ff9d305ddcfcb`, into `dev/runs/20261127T213115Z/`, reading the stored records alone, its `dev_coverage.out` `0f84df4accc734ebfae8b94edbf88ca114a927929d77a9ee896f4457610b2ff0`: 10 of 10.
- **The nine runs** take from 11,604 to 6,559,702 steps, the margin adding at most 62 to any.
- **Every read's `m`** lies below its `ε`, from 0.7364, the hexagon at `ε = 1` and `N = 16`, to 0.9996, C2a/R5 at `ε = 2` and `N = 32`.
- **`check_coverage`,** on a completed record at `R4` and `N = 24`:
  - it admits the longest read's own run, and that read run at the free-field `h₀` over its finest step, rounded up to a whole observation block, which ends past the longest duration;
  - it refuses a finer step, a run one step past the record's end, and step counts that are not whole numbers;
  - it refuses a slot and cutoff with no record.
- **The arms:** the coverage at the free-field step; a read whose `m` exceeds its `ε`; and a record without the margin, against the observation-aligned run.

**The dry run's smoke,** `dev/dev_dry.py` `9485c00ff08631d51ff43c8b996d5045f90d04fc3fb87e9f9a5b9f94d0d75d63`, into `dev/runs/20261127T213131Z/`, its `dev_dry.out` `7f1318bf392b7fc9572d18c90006b28d006bd9f8a9bee146426863adb37d0d5d`: 18 of 18.
- **Its sizes:** entry 27's, its three charges runs, with no margin, as their own schedule. Each completed its 625 observations.
- **Its floors:** all 179, the 24 rigid drifts among them, lie between 0.0e+00 and 6.49e-14, so every ceiling there is 10⁻¹⁰.
- **Five arms are new,** each refused by `check_floors`:
  - a rigid floor's drift of NaN;
  - charges records with a completed step count of zero, a duration of 10³⁰, a slot that differs from its key's, or one observation short.
- **Its floors' files,** `dev/runs/20261127T213131Z/out/floors.json` `eb39e7725e95adce3be39540a8ac61208b1bbe5ee91f65c6138c517f4195a84a` and `dev/runs/20261127T213131Z/out/floors_kappa2.json` `f6b426d2a97a1a7f0a1b98f521c7345b7c0668b86d130a77d62d3a2454e34c95`.

**The interface,** `dev/dev_interface.py` `53f1f88d1f2c81387c1dc80e76fb748c791b1befb4e8cb20608d37d288a69733`, into `dev/runs/20261127T213157Z/`, on stand-in controls with no evolution, its `dev_interface.out` `67b2d53ea970260d0e14d4fab3213679b7785bda750420ca430e7ffebc490459`: 5 of 5.
- **Control 4 run past `C̄`:** its cause is kept, controls 7 and 8 are skipped and control 9 runs; with the stop, the context ends at control 4.
- **Control 5 run past `C̄`:** control 9's drift is skipped; with the stop, the context ends at control 5.
- **A control 4 that passes with its runs incomplete:** controls 7 and 8 are skipped and the first skip is named; with the stop, the context ends at it.
- **The registered calls:** one without the stop is refused before any context is made, and `qcontrols.run` refuses a registered call.

**The cost,** `dev/dev_cost.py` `951d1a2aee25334134b6e21d7d08c36a38a76679064c345da103d6b8e19e1f99`, unchanged, into `dev/runs/20261127T213208Z/`, its `dev_cost.out` `04ebee5ee55c8783a522f2f38deb993ceb2cb6f95b49eada31fc737e01060450`. On entry 24's timing, it gives 675.1 core-hours, as entry 27's run does; the margin changes no total or context it prints. INFERRED.

**What they read:** development states alone, at sizes and points the terms do not register, and the stored records for the coverage. None read a rigid family with the cubic on, and none continued or evolved a member. They ran on the prototype's `controls.py`, `timearm.py` and `fftcubic.py`, at the SHA-256s its `SHA256SUMS` lists.

## 29. Piece 2's third review: its runs elsewhere, entry 28's sentence said exactly, and the floors' JSON round trip (2026-11-27T22:00:48Z)

**Runs outside this session.** From piece 2's third review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- `dev/dev_coverage.py` once: 10 of 10;
- `dev/dev_dry.py` once: 18 of 18, its 179 floors at most 5.37 × 10⁻¹⁴;
- `dev/dev_interface.py` once: 5 of 5, on stand-ins with no evolution;
- `dev/dev_cost.py` three times: twice stopped at its arguments, a timing file missing or wrong, before any computation; once with an output byte for byte entry 28's;
- read-only work: the time arm's observation semantics, the coverage's validation and the development record;
- on another machine, entry 28's dry smoke's `floors.json` read, its twelve rigid drifts at `N = 16` from 0.02 to 1.00 of their maxima.

None evolved a member or a rigid family. One script, prepared on another machine to try this entry's round trip, was declined there before it ran.

**Entry 28's sentence on its runs elsewhere, said exactly.** Where entry 28 says "None evolved a member or read the rigid families with the cubic on.", it should say: None evolved a member or a rigid family. The drift rows with the cubic on were read from saved records alone.

**The floors' JSON round trip,** `dev/dev_roundtrip.py` `4c473a701655112de59b8e3b746e5f785a9ead2d16ffb3993dcf9ab72089d920`, into `dev/runs/20261127T220018Z/`, with no evolution, its `dev_roundtrip.out` `429890a2a4f3133748322b7a49fd8658af8a0850b5aae77a9c0c4e9a9b414d32`: 4 of 4. `write_guard.py` will read the dry run's floors back from their file, and `check_floors` compares each schedule field's type as well as its value.
- **The registered schedule,** `dry.coverage` at the terms' reads: every field of its nine runs and 41 reads is a plain Python value, and it passes through JSON unchanged, field for field and type for type.
- **Entry 28's development floors,** read back from its `floors.json` and `floors_kappa2.json`: whole at both development points, with their ceilings.
- **The arm:** the development schedule with one step count a numpy integer, which `check_floors` refuses against the read-back record.

It ran on `qcontrols.py`, `dry.py` and `dev/dev_dry.py` as entry 28 names them. It read the stored records for the coverage and entry 28's development floors, and nothing else.

## 30. The timing run on mains power, and the cost on it (2026-11-29T14:15:25Z)

**The conditions.** Mains power, the battery charged, and Low Power Mode off on the adapter, as `pmset` read them at the start and at the end, with no thermal or performance warning recorded. Python 3.13.13, numpy 2.5.0 and scipy 1.18.0 on macOS 15.8.2, the versions the prototype's record lists.

**The timing run again,** `dev/dev_timing.py` `04ee9fbcd7f5bf7719b77f8e6e019c0b47b3bf78d12d5e1567e8ffbd710a9956`, entry 24's, unchanged, into `dev/runs/20261129T141126Z/`, its `dev_timing.out` `33dc826458f0bd1645bcf4e386081406ad5582e65c1fd81c941ded18200ca267`. Launched as entry 24's was, it measured the same 13 slots and cutoffs from development seed 7300404, each in its own process, one after another. It ran on the prototype's `controls.py`, `timearm.py` and `fftcubic.py`, at the SHA-256s its `SHA256SUMS` lists, with `loader.py` as entry 24 names it and `score.py` as entry 22 names it. No member was continued or evolved.
- **One step of the splitting** with the FFT cubic took 3.5 to 7.9 ms at `N = 16`, 40 to 78 ms at `N = 24` and 47 to 96 ms at `N = 32`; with the cubic off, 5 to 8 µs.
- **Against entry 24's run:** each step took 0.49 to 0.60 of its time there, and each diagnostics call 0.43 to 0.72. The steps the design's formula gives are the same at every slot and cutoff.
- **Against the prototype's control 10,** which entry 24 cites at 5.7 and 59.5 ms per step in `R4` at 16 and 24: 6.36 and 57.83 ms. The factor of about two that entry 24 found against that record is gone on mains power.
- **The cost it prints,** by entry 24's count: 101.9 core-hours for the controls, 1.1 for the dry run and 165.3 for the members' runs at the free-field step, 268.3 in all, where entry 24's run printed 472.2.

**The cost on it,** `dev/dev_cost.py` `951d1a2aee25334134b6e21d7d08c36a38a76679064c345da103d6b8e19e1f99`, unchanged, into `dev/runs/20261129T141322Z/`, its `dev_cost.out` `a1b885f3cc51b28dc1ced629dc8d3d9c165b8c976a0532527e30f7faf20144a6`. It evolves nothing: it prices the schedules that `qcontrols.py` and `dry.py`, as entry 28 names them, now run, on this run's per-step times.
- **In all:** 383.0 core-hours: 102.1 for the controls, 11.1 for the dry run and 269.8 for the members' runs, at least 95.7 hours of wall time at four single-thread jobs. On entry 24's timing, entry 28's run gives 675.1: 176.3, 18.2 and 480.6.
- **The longest single context,** the rigid families' at `N = 24`, takes 91.4 core-hours on one job, as today's code runs it, where entry 28's run gives 157.2.

INFERRED throughout.

**Not measured here.** Each measurement ran alone. The dry run and the registered runs put four single-thread jobs on the four performance cores at once, for hours, and a job's per-step time under that load is not measured. The wall times above take it to be a job's time alone.

## 31. The full dry run's launcher, its smoke, and the full dry run started (2026-11-29T15:10:34Z)

**The launcher,** `dev/dev_dry_full.py` `002c2d62f758460fd9b7b7a0331ae04fecde711f4fad371db5bada3708f9bbde`. It runs `dry.py`'s parts as `dry.dry` runs them, in four single-thread jobs instead of one process, and merges them in `dry.dry`'s order:
- **its plan:** `dry.plan`'s specs, held to `dry.check_plan` before any context is made, with the cubic's algebraic floors beside them. Each part goes to one of four jobs, longest first, by entry 30's INFERRED core-hours. The parts, the jobs, the code's SHA-256 and the environment are written once into `plan.json`;
- **each job:** its parts, cheapest first, each by the call `dry.dry` makes for it, in contexts of the job's own, the rigid floors' one for each cutoff, the cache cleared after each part. Each part's floors are written once into `parts/`, with its wall time;
- **its merge:** the parts assembled as `dry.dry` assembles them, written once into `floors.json`, read back and held to `check_floors` and `check_ceilings`; then the ceiling table, written once into `ceilings.json`.

A job or a merge refuses a plan whose parts, jobs or code differ from its own. Each job sets one BLAS thread before numpy loads, as the prototype's `controls.py` does.

**A console read first,** at 15:07Z, keeping no file: the launcher's parts and jobs at both points, through its own functions. It read the stored records for the coverage; it made no context and evolved nothing.

**The smoke,** into `dev/runs/20261129T150751Z/`, its `SHA256SUMS` `9fc02fb30175b87b8d4afc7ff5fc9894189bbce22b055c89dd0307dd23296cca` over its 31 files: the launcher at `dev/dev_dry.py`'s sizes, schedule and development seed 7300505. Its plan, its four jobs and its merge each ran in a process of its own, one after another.
- **Its parts:** 21, over the four jobs. Every job and the merge exited cleanly.
- **Its `floors.json`** `eb39e7725e95adce3be39540a8ac61208b1bbe5ee91f65c6138c517f4195a84a` is byte for byte entry 28's `dev/runs/20261127T213131Z/out/floors.json`, written by `dry.dry` in one process. So the split changed no floor there.
- **Read back,** the merged floors pass `check_floors`, and their ceiling table passes `check_ceilings`: its `ceilings.json` `d7ec6c03d718e9c9854faf466262d92565082305c362b7d6d0b1fedf6f247333`, its `merge.out` `3bdf66cd3383f76b4c65def751742a9cf1864fe53cc59ff03927ef4014215af6`.
- **Its code:** `dry.py`, `qcontrols.py` and `dev/dev_dry.py` as entry 28 names them, `loader.py` as entry 24 names it, `score.py` as entry 22 names it, `readcore.py` as entry 4 names it, and the prototype's `controls.py`, `timearm.py` and `fftcubic.py` at the SHA-256s its `SHA256SUMS` lists.

**The full dry run, test 1,** into `dev/runs/20261129T150829Z/`, its `plan.json` `ba14299ebba40d388f8700416795ebdfa7b3cb9e8fa2fde11a5b5c463bd9177c`, on the same code:
- **Its point:** `qcontrols.QREG`'s sizes, the members' charges by `dry.coverage` at the terms' reads, and development seed 7300808, which no earlier run used. Its rigid floors are `dry.py`'s: free waves with the cubic off, at the steps the rigid point's energy sets, so no rigid family is evolved or read.
- **Its parts:** 39, over four jobs of 2.74, 2.74, 2.74 and 2.97 core-hours by entry 30's estimates (INFERRED). The fourth holds the rigid floors in `R3` at `N = 24` and the members' charges in `R5` at 24.
- **Its start:** the four jobs at 15:08:47Z, each a single-thread process kept awake by `caffeinate` on its own command line, on mains power with Low Power Mode off.

Its results go in a later entry.

## 32. The full dry run's results (2026-11-29T15:16:13Z)

**The run,** `dev/dev_dry_full.py` as entry 31 names it, into `dev/runs/20261129T150829Z/`, its `SHA256SUMS` `a1d1dd06d5f52a409d1f26fcc4fc12bbb4d77511e19804eb990b716066c01d4a` over its 49 files:
- **The four jobs** wrote all 39 parts between 15:08:47Z and 15:13:54Z, each on its first attempt, with no exception: 717.2 core-seconds over 5.1 minutes of wall time. Job 1 took 5.1 minutes, job 2 3.1, job 3 2.5, and job 4 75 seconds.
- **The merge,** its `merge.out` `c67b22dd3aa53c831ce2b62c64cb8e29c1ca041a7aec34675626c70a1b910579`, wrote `floors.json` `8fdc8d24a1f0fdc270e191964a26cb725ae9660b8d9af339e47096bf5b9691f0` and `ceilings.json` `4b70f84f1fa7e9d3aca11854feb585f43fb78176c372b752f1bc406b236a9545`, each once. Read back from its file, the floors pass `check_floors` against `dry.coverage`'s schedule at the terms' reads, and their ceiling table passes `check_ceilings`.

**The floors,** all 287 with the cubic off:
- **the multi-level states,** `R1` to `R5` at `N = 16` and 24: at most 1.64 × 10⁻¹⁴;
- **the rigid floors,** `R1` and `R3` at 16 and 24, at each of the ladder's six steps:
  - the matched wave, from 2.79 × 10⁻¹³ to 1.03 × 10⁻¹²;
  - the continuum-started wave's state error at t5, from 2.66 × 10⁻¹⁵ to 2.57 × 10⁻¹⁴;
  - its energy's largest relative change, from 1.48 × 10⁻¹⁴ to 1.60 × 10⁻¹³, and that change's drift over the run, from 2.77 × 10⁻¹⁶ to 9.52 × 10⁻¹⁴;
- **control 3's free modes,** 52 levels: at most 4.37 × 10⁻¹⁶;
- **the members' charges,** one run at each of the nine member slots and cutoffs, every observation of its schedule completed: from 1.13 × 10⁻¹⁵ to 7.13 × 10⁻¹⁴;
- **the cubic's algebraic floors,** 15: at most 4.53 × 10⁻¹⁵.

**The ceilings,** 95 of them, are every one the base, 10⁻¹⁰: ten times the largest floor, 1.03 × 10⁻¹², lies below it.

**Against entry 30's cost:** the run took 12.0 core-minutes, where that count gave 11.1 core-hours, a factor of about 55. The count priced each observation at one diagnostics call, the energy and the charges with the cubic on, which `dev_cost.py` calls an upper bound for the dry run's charges-only observations. In `R5` at `N = 24`, the charges run took 15.2 s over 151,451 steps, each observed, about 0.1 ms a step with its observation, where entry 30 timed a diagnostics call there at 46 ms. The controls' and the members' runs observe the energy with the cubic on, which that call measures, so their counts are not loosened the same way (INFERRED).

**For the review of these floors,** each rigid slot, cutoff and step keeps the energy's largest change and its drift beside the matched wave's floor, its step and its step count: the cubic-off side of entry 27's question on control 9's drift near the floor.

These floors and ceilings are test 1's values for `FROZEN.json`, to be reviewed before the go.

## 33. Control 9's drift near the floor at the registered sizes, estimated from stored records (2026-11-29T15:44:24Z)

**The table,** `dev/dev_drift_table.py` `7134cdeffcaef1094caf05af0934d926386808eeeb58cbb7e0bbc0b7d90f7a4f`, into `dev/runs/20261129T154224Z/`, its `dev_drift_table.out` `be88959f5c8587515eef0b1cd9610e54c5fd8c28c16e501e1f0c804d2774fd1b`. It evolves nothing. It reads entry 32's `floors.json`, the prototype's registered record `record/09_c9.json` `e4a590cac6968e84e85e536e2894b163e028e66a08ff9e256f5747fdbfd8d4f9`, and control 9's records from entry 27's controls' smoke at `N = 16`, `dev/runs/20261127T194604Z/out/gates_rigid_16/09_c9.json` `0d4d88b6cff1ec3a4c0a7c0e2b6705ddcc9c22287eb15392843f5b991acbfc7a` at `‖φ‖² = 0.5` and `dev/runs/20261127T194604Z/out/kappa2/gates_rigid_16/09_c9.json` `befb29ce84393e71c1f5da6b4532caf5f2502b148397e237a867b3121acaa769` at 2.

For each rigid slot, cutoff and step it gives what control 9's drift reads: the cubic-off floor of the continuum-started wave's energy, `F`; its cubic-off drift, `D₀`; an estimate of its largest oscillation with the cubic on, `A_est`; `A_est/F`, against the ten floors above which control 9 reads a step; and `D₀/(0.01 A_est)`, against the line a read step's drift is held to.

**The estimate (INFERRED):** `A_est = C h⁴`, at the rigid point over 2,000 time units, at the dry run's steps.
- **`C`** is the median of `A/h⁴` over the prototype's five steps at `N = 12`: 2.968 × 10⁻² in `R1` and 2.027 × 10⁻² in `R3`. There the oscillation falls by 15.97 to 16.22 at each halving of the step.
- **It takes `C` as independent of `N`.** No record holds the rigid point at `N = 16` or 24.
- **The check:** at `N = 16`, the smoke's `C` at 0.5 and at 2, over 100 time units, has a geometric mean of 1.026 of the record's `C` at 12 in `R1`, and 1.043 in `R3`. That mean is the value at 1 if `C` goes as a power of `‖φ‖²`: here its 2.45th power in `R1` and its 2.30th in `R3`.

**What it finds:**
- **At `N = 16`,** control 9 reads each slot through `h₀/16`. There the oscillation is about 98 floors in `R1` and 96 in `R3`, and the cubic-off drift is 0.80 and 0.74 of the line.
- **At `N = 24`,** it reads through `h₀/16` at about 13 floors in `R1` and 16 in `R3`, where the cubic-off drift is 8.2 and 4.5 times the line.
- **At `h₀/32`,** neither cutoff is read.

So if the registered run's drift at `N = 24` and `h₀/16` is of the cubic-off drift's scale, control 9 fails there in both slots, and on the rigid families control 9 is a common gate (INFERRED).

**What it does not settle.** The registered run's state has its own direction on `E0`, so its steps differ from the dry run's a little, and its drift is its own. The cubic-off drift stands in for the round-off drift's scale, not for its value.

## 34. The full dry run's review: its runs elsewhere, a console read, and two of entry 32's descriptions said exactly (2026-11-29T21:20:57Z)

**Runs outside this session.** From the full dry run's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the review's check, twice: 19 of 19 each time;
- the launcher's own `read_plan`, then `check_floors` and `check_ceilings`, on the completed records, read-only;
- `dev/dev_drift_table.py` once: its output byte for byte entry 33's;
- `dev/dev_cost.py` once, on entry 30's timing: its output byte for byte entry 30's;
- read-only work: `floors.json`, `ceilings.json` and the three control 9 records read as JSON; the inherited energy statistics, the rigid floors' construction, control 9's criterion and the launcher inspected.

None evolved a member or a rigid family, and no trajectory of the dry run was repeated.

**A console read,** at 21:20Z, keeping no file: the cubic-off drift over its floor, `D₀/F`, at the 24 rigid steps of entry 32's `floors.json` and the 12 of entry 28's, read as JSON alone. 7 of the 36 lie at or below 0.13 of a floor, the same 7 at or below 0.16, 3 lie above 0.96, and the largest is 1.09.

**Entry 32's floors, described exactly.**
- Where entry 32 says "The floors, all 287 with the cubic off:", it should say: The 287 recorded calibration and diagnostic values comprise the cubic-off trajectory measurements, including the rigid energy drifts, and the 30 nonzero-cubic algebraic diagnostics. The latter set no trajectory ceiling.
- Where it says "the continuum-started wave's state error at t5", it should say: the matched wave's state error at t5, used as the round-off reference for the continuum-started convergence test.
  - `floor_B` takes both state errors from the matched wave, as the prototype's `dry` does, and the continuum-started wave gives the energy's largest change and its drift. Control 5 reads the continuum-started wave's convergence at t5 against these floors.
  - `dry.py`'s docstring says what entry 32 says. It stays as the dry run ran it, and the next version of `dry.py` takes the correction.

## 35. The control 9 proposal's review: its runs elsewhere, a console read, and entry 33's sentence on the steps said exactly (2026-11-29T22:01:01Z)

**Runs outside this session.** From the control 9 proposal's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the proposal's check, twice: 18 of 18 each time;
- read-only calculations from the stored records: the cubic-off drifts over their floors, the oscillation's coefficients, the cubic-on readings near the floor, the development smoke's verdicts under the proposed line, and the rigid `h₀` across seeds;
- read-only work: the relevant passages of entries 25 to 34, and the source the proposal cites.

None evolved a member or a rigid family.

**A console read,** at 21:56Z, keeping no file, from the stored records alone:
- the rigid `h₀` at `‖φ‖² = 0.5` and `N = 16`, from seeds 7300505 (entry 28) and 7300606 (entry 27): the same to the last digit in `R1` and in `R3`;
- at the rigid point, the full dry run's `h₀` from seed 7300808 against the timing runs' from seed 7300404: the same at every digit the timing prints, at `N = 16` and 24;
- the cubic-on drifts at steps read below 200 floors: 5, from 0.11 to 1.06 floors;
- entry 27's pure-oscillation scale over 100 time units: 0.082 in `R1` and 0.060 in `R3`.

**Entry 33's sentence on the steps, said exactly.** Where entry 33 says "The registered run's state has its own direction on `E0`, so its steps differ from the dry run's a little, and its drift is its own.", it should say: The registered run's state has its own direction on `E0`, but its steps are the dry run's: at a given `‖φ‖²` the energy is the same in every direction there, and at 0.5 entries 27 and 28 give the same `h₀` to the last digit from two seeds. Its drift is its own.
- **Why** (DERIVED, on the premise `setup_B` takes, that every direction on `E0` is rigid with `Ω² = λ₀ + κ`): the cubic there is `κφ`, so the quartic's Euler identity fixes `V₄` by `κ` alone, and `H(0)` and `h₀` are the same in every direction.
- **`dev/dev_drift_table.py`'s docstring** says what entry 33 says. It stays as entry 33's run ran it, and this entry corrects it.

## 36. The control 9 proposal's second review: its runs elsewhere, and entry 25's control 9 record read (2026-11-29T22:12:32Z)

**Runs outside this session.** From the control 9 proposal's second review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the proposal's check, twice: 20 of 20 each time;
- read-only work: the adjudication, the diff, the merged terms, `qcontrols.c9_drift`, the saved answer of 2026-11-22, and entries 25 to 35;
- entry 25's stored control 9 record, read from an earlier review packet.

None evolved a member or a rigid family.

**A console read,** at 22:11Z, keeping no file: entry 25's control 9 record, `dev/runs/20261127T182327Z/out/gates_rigid_12/09_c9.json` `f1f6d8996b0db941a243bb70ff45a6d5210d21263ffbccb3ad61f9566bb99e11`, which no entry had named by its SHA-256, at `‖φ‖² = 1` and `N = 12` over 100 time units. The same run's `dev_qcontrols.out` is the one entry 25 names. Of the record's 12 readings, under the line as filed and under the proposed one alike:
- `R3`'s five failures lie at 878 floors and up, with drifts of 1.07 to 1.14 × 10⁻² of the oscillation;
- the two steps read below 200 floors, at 92 floors in `R1` and 43 in `R3`, pass, with drifts of 0.27 and 0.28 floors;
- every other step passes.

No verdict changes.

## 37. The move into the tracker's folder for M8.20 (2026-11-29T22:43:23Z)

**The move.** On 2026-11-29 the qualification, the prototype it qualifies and the time arm's page moved into the tracker's folder for M8.20, `files/tools/files/openwave/files/m8-20/`:
- the qualification's files, from `working/files/scripts/slot-dynamics-time/qualification/` to the folder's root, so that every path an entry names, `dev/runs/` and the code among them, keeps its place beside this log;
- the prototype, from `working/files/scripts/slot-dynamics-time/` to `prototype/`;
- the time arm's page, from `working/files/slot-dynamics-time.md` to `README.md`, now M8.20's page, which takes the qualification's former `README.md` as its section on the files;
- and, new, `terms/`: the terms as merged on OpenWave, byte for byte, with their SHA-256.

**Only paths changed in the code.** Each file's SHA-256, before and after:
- `qcontrols.py` `d1f76e72cab28d3d28057900120bcd47d3a1182e469b8bf3b81a6ee80f17d8ce` to `df6f1e15a31873f1da0c1584029615f2838ed407a9d67cfd12c657ce3f35a241`;
- `member.py` `4fba01e08d12e38f6a841d4f4235e9b5c919c3127721b1e9ac146f3ec51040e0` to `1f13228e6c62cbf9ec379ac79534699e1c421fec5cc35a1aac7d76c1c323e2dc`;
- `loader.py` `0fa68dbb6d56f4eb074aaf7b67812b85cf7a155111c38ab30b07a4d19e598aaf` to `a97384c43de539938460617f00a26679bbe052fc32115aa442624f8ec430470d`;
- `dev/dev_dry_full.py` `002c2d62f758460fd9b7b7a0331ae04fecde711f4fad371db5bada3708f9bbde` to `9e39af2141c0a37ed0fbdac23f9aaaeea7014d040e8122a5f00eb340fc4f01e6`;
- `dev/dev_timing.py` `04ee9fbcd7f5bf7719b77f8e6e019c0b47b3bf78d12d5e1567e8ffbd710a9956` to `ffa23900cfa6a1956d5e59cec8cd31b3dc3601f7d7c09e2903b96ef570527e36`;
- `dev/dev_control6.py` `a60cdfa27c3a1873f63a9d7b44842bba68bf58ec6e471331f99574eb55198793` to `5f4cb1aea351fd294f4974ae2d82cd32063011f17b7bfecf4d1b4e3c7daa0882`;
- `dev/dev_entry4_replay.py` `b154c76ed9998ceb9b280165cf231ef4796524ca45c9c6960899004006bdaeca` to `e225b8c4f33918dfd231d93b29d14d1a68996048792a6a71f027cd291919fa76`.

`qcontrols.py`, `member.py` and the four development scripts reach the prototype in `prototype/`, and `loader.py` reaches M8.16.1's records at their home, which did not move. In the prototype:
- `prototype/pin.py` `46cb835561a2dc095cbe02062f5d792db7c57987f41803b0365435f2e21cd305` to `cebb5b688e15285ca868ce2c2a08184c35a812c6a871fc70ccce11ebb1a1164d`;
- `prototype/fecheck.py` `e58766e20874c57255ddb99d030e452a9604bf34685f82c886d1925b7332cf89` to `824ed3919394211f5d438d9a017bc2e41c4c151cd5101c5be901c90e10609b6a`;
- `prototype/INSTRUMENT.sha256` `25efccd885ee55044da382c2c3276ead5f7a6b8168608736c03e4a5df7f912ed` to `765dc9c1045f7da71b4c6986b9717c5245942d32fb164908510dbcc607f32ada`;
- `prototype/FE.sha256` `c4640be7623211e5834c50b13e2dc51e7facc99b164e43e1ac2e9b8e7dfaff51` to `3f5f91471577ab46f5e7f798368bdf02a3d1d1614d6b05a9ce5c3e5b339ea78f`;
- `prototype/DESIGN.md` `d363b9cc9c15e8f0b99c852b63121d9d7f09c881b4ee426040d203015ca826f7` to `1b322193c7535d81e29cf1bf2620877d4541448d56727f12b48e0ed25dff18a3`;
- `prototype/README.md` `f2808dbc00c0c3b2b838a609cd156f9784e6465da5e79e00f120767c1a7f0faf` to `54c62ca31d69b1dbbdf4c5361c6a9f67cd0042764551608dfc2f4373be2f6e0e`;
- `prototype/SHA256SUMS` `6a21794c6cdbaec4de92bf2515dec95e255d506c00639fed98e56d5215ca89a7` to `9955480b7cde619a1e07891a25c58c3630d53a8f62c0f03a97e96ca59e6c61c2`.

`pin.py` and `INSTRUMENT.sha256` reach M8.16.1's instrument from the new home, and `fecheck.py` and `FE.sha256` M8.15.x's solver; `DESIGN.md` and `README.md` link the page here; `SHA256SUMS` carries the six new hashes. The files as they were, as earlier entries name them, are at commit `98a0269fcc077f124a7a5088d569d077962f77d0` under the old paths. The other development scripts reach the code through their own folder, and they, the copies kept as they ran and every run's outputs are unchanged.

**The checks from the new home,** into `dev/runs/20261129T224116Z/`, its `SHA256SUMS` `26b8d0d58219b24acce44ce3afc9918a10ae4f881fba5fef210003d08735b66d` over its 71 files, with no member or rigid family evolved:
- **the prototype:** its `SHA256SUMS` holds for all 35 files, and its instrument and finite-element pins pass;
- **`dev/dev_dry.py`,** at entry 28's sizes: its `floors.json` and `floors_kappa2.json` byte for byte entry 28's, and its `dev_dry.out` the same line for line but for the elapsed-time stamps its contexts print;
- **`dev/dev_dry_full.py`'s smoke:** its merged `floors.json` byte for byte entry 28's;
- **`test_verdicts.py`:** its output byte for byte entry 22's;
- **`dev/dev_coverage.py`, `dev/dev_roundtrip.py`, `dev/dev_interface.py`, `dev/dev_cost.py` and `dev/dev_drift_table.py`:** each output byte for byte entry 28's, 29's, 28's, 30's and 33's.

Every relative link in the folder's pages, the dynamics index and the tracker resolves.

## 38. The move checked from a clean export of main, and the prototype's manifest corrected (2026-11-29T22:52:07Z)

**The check,** after the move landed as `1d0078277bba1791c0804589ef3457dcf32779ba`, at 22:50Z. This folder, M8.16.1's and M8.15.x's were exported from `main` into a folder outside this checkout, with no git and no untracked file, and run there. Nothing was kept from the export.
- **GitHub** serves the commit's tree exactly: 3,531 files, 407 of them in this folder. The old paths are gone from `main`, and links pinned at earlier commits, the terms' among them, still resolve.
- **The prototype's pins** pass in the export, and the qualification imports and builds its coverage.
- **Entry 37's checks,** rerun in the export: each output byte for byte its earlier run's, and `dev_dry.out` the same but for its stamps.
- **The `SHA256SUMS`** of `terms/` and of entries 31, 32 and 37's run folders hold.

**One defect, corrected here.** The prototype's `SHA256SUMS` failed on its `DEVLOG.md`: entry 37 updated the manifest, and the prototype's entry 15 was appended after it, so the manifest still held the log's earlier hash. Its `DEVLOG.md` line now holds the log's hash with entry 15, and the manifest holds for all 35 files. So `prototype/SHA256SUMS` is now `ce81cd7e60816e427494e6bc6c5577b8051a13e37c9d82be264b44ca8ba725b1`, where entry 37 gives `9955480b…`, and the prototype's entry 15 holds as written.

## 39. The terms amendment's review: its runs elsewhere (2026-11-30T17:15:45Z)

**Runs outside this session.** From the review packet of the amendment to M8.20's terms, on other machines, as reported to this session. Their outputs are not in this folder:
- the amendment's check, twice, offline: 29 of 29 each time;
- read-only work: the amended terms and their diff against the merged terms, the posted proposal, the saved answer of 2026-11-30, entry 30's cost output and entries 15 to 38; word counts of the amended text with proposed changes applied to a copy in memory;
- on GitHub, read-only: commit `4fefc5d7`, its `DEVLOG.md` and `README.md` against the SHA-256s the packet records, its `DEVLOG.md` ending at entry 38, and entries 1 to 14 at `094af7df` a byte prefix of it.

None evolved a member or a rigid family.

## 40. The terms amendment's second review: its runs elsewhere (2026-11-30T17:25:31Z)

**Runs outside this session.** From the review packet of the amendment's second version, on other machines, as reported to this session. Their outputs are not in this folder:
- the amendment's check, twice, offline: 34 of 34 each time;
- read-only work: the adjudication of the first reviews, the diff between the two versions, the amended terms, the posted proposal, the saved answer of 2026-11-30, § 12.2 of OpenWave's review standards, entry 30's cost output, entries 25 and 27's control outputs, `dry.py`, and entry 39; the archive's SHA-256 and the amended text's word count;
- on GitHub, read-only: OpenWave's `main` at `6112a113`, its task document byte for byte the merged terms and its § 12.2 the packet's copy; and on MIT's `main`, this log, 102,904 bytes ending at entry 38, and the prototype's entry 15.

None evolved a member or a rigid family.

## 41. The terms amended on OpenWave, and their copy here (2026-11-30T19:13:37Z)

**The amendment** merged on OpenWave on 2026-11-30 as [#764](https://github.com/openwave-labs/openwave/pull/764), merge commit `21808eb7a060024486086e6885a98a683b580b1b` onto `6112a1137702854cfc87213d30f25e3d95df664d`, under the answer of 2026-11-30 on #512. The maintainer's commit at the merge, `bff2f5d8a6fdb1ecbe7f3548476e64a8dee2f201`, edits only `m8_roadmap.md`. The task document as merged is the amendment's text, SHA-256 `0efc741af4609b456ec707b196c0ec150bf224b25286588c3bf295b55c08a111`.

**The copy in `terms/`** now holds it. Each file's SHA-256, before and after:
- `terms/m8_20_task_details.md` `20316969a76756f1407d6c53d2d5c0d262bc5cf5b6b9fe414d96166e825af00e` to `0efc741af4609b456ec707b196c0ec150bf224b25286588c3bf295b55c08a111`;
- `terms/SHA256SUMS` `5a95992a7a6d7d5f0001cee08ba2894ba2dcc7dfd90f456448fa021c5d09f7c9` to `cceb46707b48ac9a2ee0e55309f18d661b806498d0454c1094b2203d7e228374`;
- `terms/README.md` `5a70c0c860cdfda7597e3a98603b7d471883de983dde4ffdc2aed80e7bd9bddd` to `b3c84226d4e5f0f4e72097dd1e89b481086e3daafa4d55eeb200f832ac198a43`, naming the merge and the filing's.

The terms as filed stay at commit `a0901b0720969c534be01610a235428414872548` under the same paths. M8.20's page records the answer in a dated note of 2026-11-30.

Nothing ran for this entry.

## 42. The amended drift line in code, test 4's three outcomes, and two docstrings (2026-11-30T19:27:40Z)

**Under the terms as amended on 2026-11-30** (entry 41), control 9's drift line enters the controls' code. The files as they were are at commit `b34298b94fe4d22029fd1813292193e53e1419cf`, where entries 37, 22 and 28 name them.
- **`qcontrols.py`** `df6f1e15a31873f1da0c1584029615f2838ed407a9d67cfd12c657ce3f35a241` to `10a856b4640324d474645feda81b4ff8dcd69233ae41633b42dbb2dead37d7cb`:
  - `drift_step` judges one step: it is read where its largest oscillation exceeds ten floors, and passes within the larger of 10⁻² of that oscillation and twice its floor. Both lines are reported, and a step that passes within twice its floor alone is labelled so. A measurement that is not a finite number at least zero fails, where a NaN oscillation had read as a step left unread;
  - `drift_row` judges a slot's ladder and names its steps on the allowance alone, and `c9_drift` builds its rows by it;
  - `QREG` holds the allowance, `drift_allowance`, 2.0.
- **`test_verdicts.py`** `0d5feada6096ec132cbdb89c7c848373345eba6d9ef44b0591916432b9ac5cd3` to `0d4d5a7b9ccff735acb758f2eb0ea6b6c3a29b2581c7e07cf71af3f6750ab547`, the terms' test 4:
  - control 9's three outcomes as the answer of 2026-11-30 words them: a drift within 10⁻² of the oscillation passes, one within twice the floor alone passes and is reported so, and one beyond both fails;
  - beside them, a drift inside both lines, a step left unread, five invalid measurements, two rows and a row short of a step;
  - two verdicts at the common gates: a row beyond both lines stops the run with every slot NOT QUALIFIED, and a row on the allowance leaves every slot QUALIFIED with the allowance reported;
  - seven arms that mutate `qcontrols.py`, as the others mutate `score.py`.
- **`dry.py`** `608a2dba677ff005fa44d7cae9ef26224132d3d13359a5ecec7dffc3178b7ccd` to `0ea61718ee7b2776cf9e94b9398952131cd75330dfe59bcfca2a2ab9fa829fec`, its docstrings alone:
  - the rigid floors' state error is the matched wave's, the prototype's convention (entry 34);
  - the energy floor now sets the drift line's allowance;
  - the free-field step is the design's § 5 step with `C̄` = 0, since the amended terms no longer state its values.
- **`DRIVER_PLAN.md`** `fd9ee26424ba2d5d5a0645422e064dbaf741103f46c9c956d22ca7f564cca641` to `0b150b6b9502ed429b8f073a4f04a27b6bb3c223a37e0f227ac5e131b0c73b9c`, its fourth version: the folder after the move, the amended terms, what is built, control 9's line, test 4's drift outcomes, the cost as entry 30 measured it, and the plumbing pass's rigid reads, a decision for the driver's piece.

**A console run,** at 19:24Z, keeping no file: `drift_step` on five synthetic steps, one each within the line, on the allowance alone, beyond both, unread and not a number.

**The tests,** `test_verdicts.py` as above, into `dev/runs/20261130T192640Z/`, its `test_verdicts.out` `bde12cce797630b246073bab70ba7fd0dbfdccc5abd4eafde81dda44d2c2706a`: 109 of 109. Those are entry 22's 92, and 17 new: 10 cases and 7 arms.

**The stored records re-judged,** `dev/dev_c9_rejudge.py` `acd8735a2d89659b1c9de129feb2b4fb72495b40ff1144cc74f3da5668291c71`, into `dev/runs/20261130T192648Z/`, its `dev_c9_rejudge.out` `fa9c88a95af2d0f30917fa2186a3a9adeabd6cd1f84402b35b92e94804f5ee4f`. It evolves nothing: it reads the prototype's registered control 9 record and entries 25 and 27's, each at the SHA-256 entries 33 and 36 name, and judges every step under both lines.
- **46 steps.** Every recorded verdict is the filed line's, and no step the filed line passes fails the amended one.
- **2 change,** both from a failure to a pass on the allowance alone: entry 27's steps at `h₀/32`, `R3` at 0.5 with a drift of 1.06 floors against an oscillation of 11.7, and `R1` at 2 with 0.625 against 33.3.
- **The rest stand:** the prototype's record passes at every step under both lines, and entry 25's five failures in `R3`, at 878 floors and up, fail under both.

**What they read:** synthetic steps and records, the four stored records above, and in test 4 the loader's two pinned stored records, as before. Nothing was evolved.

## 43. Entry 42's review packet: the files it carries, traced, and its runs from an unpacked copy (2026-11-30T19:32:12Z)

**The trace,** at 19:28Z, keeping no file here: `test_verdicts.py` and `dev/dev_c9_rejudge.py` ran once more each, as entry 42 ran them, under an audit hook listing every file they open, their outputs discarded. They open 32 files of this repository. The packet carries those, in the repository's layout, with the files entry 42 changes.

**The packet,** unpacked into a folder outside this checkout, at 19:31Z, keeping no file here:
- its check, which reads files only: 13 of 13;
- `test_verdicts.py`: its output byte for byte entry 42's;
- `dev/dev_c9_rejudge.py` on the same four records: its output byte for byte entry 42's.

Nothing was evolved.

## 44. Entry 42's review: its runs elsewhere, and what it found taken here (2026-11-30T19:40:46Z)

**Runs outside this session.** From entry 42's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 13 of 13 each time;
- `test_verdicts.py` once: its output byte for byte entry 42's;
- `dev/dev_c9_rejudge.py` once: its output byte for byte entry 42's;
- eight synthetic boundary probes of `drift_step`, and `c9_drift` called on stand-in contexts at `N = 16` and 24, with different floor tables and a NaN oscillation;
- a re-judge of the four stored control 9 records by a script of the review's own, reading their JSON alone: 46 steps, two changing, as entry 42 found;
- read-only on GitHub: OpenWave's `main`, its task document the terms `terms/` copies, and MIT's `main` at `b34298b9`, the files the packet carries unchanged.

None evolved a member or a rigid family.

**Kept before the change,** since the changes below change files entry 42 names, each at the SHA-256 entry 42 gives it: `test_verdicts.py`, `dry.py` and `DRIVER_PLAN.md`, in `dev/entry42_as_run/`.

**What the review found, taken here:**
- **`test_verdicts.py`** `0d4d5a7b9ccff735acb758f2eb0ea6b6c3a29b2581c7e07cf71af3f6750ab547` to `03ad119431e781eeefa4840277c8cae9f92a947abcab1da747466211db89c985`:
  - the case for a drift on the allowance alone tests the row's own label, where it tested the item it built itself, and its name says so;
  - a new case, `C_nan`: a NaN oscillation fails. The arm that lets a NaN pass as unread now turns it red. In entry 42 that arm turned `C_invalid` red on its `None` case's crash (entry 42's output, line 107), not on the NaN.
- **`dry.py`** `0ea61718ee7b2776cf9e94b9398952131cd75330dfe59bcfca2a2ab9fa829fec` to `5ec051e77761a66c6427a78eb32f26dc00cb6eafd357559c1c9dec1bf242aa05`, its docstring alone: the energy floor sets the ten floors above which control 9 reads a step, as well as the allowance.
- **`DRIVER_PLAN.md`** `0b150b6b9502ed429b8f073a4f04a27b6bb3c223a37e0f227ac5e131b0c73b9c` to `c1f39908a7e8a72f94eadf86a6eeee09c2f97949562b6496cc2c0f5adb856576`:
  - the freeze's `FROZEN.json` holds the dry run's floors and ceilings;
  - test 4 owes the driver a seventh integration test: control 9's allowance steps reach its item and the run's record, through a resume, with a row beyond both lines on the same path;
  - test 5 maps FROZEN VALUES' twice the floor to `QREG['drift_allowance']`;
  - the plumbing pass names the split's cutoffs for its rigid reads, and recommends stand-ins there.

**The tests again,** `test_verdicts.py`, into `dev/runs/20261130T194027Z/`, its `test_verdicts.out` `1b0d4bdfbd86a550c21459127bcf1e20907e4c6db47407dec734cab49365dbde`: 110 of 110, entry 42's 109 and `C_nan`. Every other line is as entry 42's.

Nothing was evolved.

## 45. The member path's first stage: a member's state at its point, the read's hooks, and test 3 (2026-11-30T20:03:54Z)

**Under DRIVER_PLAN.md's items 1 and 2 and its test 3,** the member path's first stage. The files as they were are at commit `d12c36cb56c0b8a753a3eed5d671fa2da94ec62d`, where entries 37 (`member.py`), 4 and 5 (`readcore.py`) and 44 (`test_verdicts.py`) name them.
- **`member.py`** `1f13228e6c62cbf9ec379ac79534699e1c421fec5cc35a1aac7d76c1c323e2dc` to `6d5750e3142445d792f9aedb0e10da2b151d22135dde1c753061f21a1f702443`:
  - THE READ's step 1, `member_state`. The stored point is loaded and checked first, so a point of another case, cutoff, amplitude or pin is refused before any call. Then, as M8.16.1's `driver.run_case` builds a case: the slot at the cutoff; the seed, checked against the frozen `Q`, criticality, `k` and `r`; and the continuation through the case's frozen points in order, to the point. At the point comes the linear record as `read_point` builds it, its `λ` and slow groups held to the stored point's within 10⁻¹⁰ relative. A seed off its guards, a continuation that fails, a point not accepted, or a record that misses the stored one is a failed admission of the point, its field named;
  - the seeds come from M8.16.1's `run/seeds.py`, only when the manifest its own `devtools` computes hashes to its `MANIFEST_PIN` and `seeds.py`'s SHA-256 is the manifest's line for it;
  - item 2: `pair_runs` takes the stepper, the splitting or Verlet's cross-check. With a record, it keeps each run's hooks without changing its observations: the largest `‖c‖²` at every state the step bound's guard checks, control 1 at the first, middle and last observations, and control 7's charges at every observation. Beside it, `window_bound` is (R1)'s window with the run's own largest `‖c‖²` in place of `C̄`, and `krein_signs` is (R3)'s Krein test, with the registered arm's switch off by default.
- **`readcore.py`** `4c307afcf78f1d926b2486103d51a7061a1626156fb76ae7fee70ac54a56093c` to `55cc4694e37197dc02bc041fdf8fb08458917c5ec1d9acb956a136a8b3736bac`, its floor's docstring alone: step 8's floor is one value per stored group, in their order, where the docstring had called it the largest change.
- **`test_verdicts.py`** `03ad119431e781eeefa4840277c8cae9f92a947abcab1da747466211db89c985` to `db0d36542b6280a7feb7c41ac360dc8c3812ecab8a2cccf5d6d2315796e18c00`, the terms' test 4, adds twelve cases of step 1 on stand-ins for the instrument, since no member is continued before the registered run. A recording stand-in returns the stored point's own groups, read-only:
  - one case passes, its points solved in order and the record read once, at the point;
  - nine plant one miss each, each a failed admission with its field named: the seed's guards, a continuation failing before the point, a point not accepted, `λ`, an eigenvalue, a class, a Krein count, a size, and a group missing;
  - one supplies a wrong cutoff, a wrong amplitude or another cutoff's stored point, each refused before any call;
  - one loads the seeds through their pin.

  Eight arms mutate a temporary copy of `member.py`.
- **`test_loader.py`**, new, `4b30b29f26b3cd68aa0faae66d6ca3d9d43c0a41c26f44ac36e5e6c550458630`, the terms' test 3: `dev/dev_loader.py`'s check with two additions, each read from the pinned records' JSON apart from the loader. At all 41 reads' points, the groups inside the slow circle are exactly those the loader pairs with the frozen slow spectrum, and every duration is reproduced by step 7's rule. Its four arms are each refused before any value is compared.
- **`dev/dev_read_hooks.py`**, new, `a8f99c6aa276524d7e96757c378267d4e97be94e34096e805f50036b3a55313e`: item 2's additions on a development state, a random unit vector across `R4`'s levels at `N = 8` from development seed 7301010, carried as if it were a standing wave, since only the hooks are tested.

**Console reads,** keeping no file:
- at 19:26Z, one entry 42 did not log: the prototype's registered control 9 record, its rows' parts, a drift row's keys and its floor and drift parameters, and the keys of the prototype's dry-run record;
- at 19:44Z, M8.16.1's stored record for `C2a`: its keys, a point's keys at `N = 16`, and the moduli, classes, sizes and statuses of the first twelve of its 98 groups at the first point;
- at 19:45Z and 19:46Z, M8.16.1's `run/FROZEN.json`: its keys and cases, `C2a`'s case, the allowlist and the manifest's hash, with `run/MANIFEST_PIN`;
- at 19:47Z, M8.16.1's manifest recomputed by its own `devtools`, from its folder: 48 lines, hashing to its `MANIFEST_PIN`, `run/seeds.py` among them;
- at 19:49Z, through the loader: `C2a`'s frozen points and cutoffs, its stored `λ` and slow groups at `N = 16`, `ε = 1`, and `C3`'s at `N = 16`, `ε = 2`.

**Console runs,** keeping no file:
- at 19:48Z, `member.py` imported and the seeds loaded through their pin, `base('C2a')` called;
- at 19:50Z, test 4's twelve step 1 cases alone, on stand-ins: all pass;
- at 19:50Z, `test_loader.py` once: 8 of 8;
- at 19:52Z, `member.py` imported after item 2;
- at 19:53Z, `dev/dev_read_hooks.py` once: 7 of 7;
- at 20:00Z, after the change below, the seeds loaded once more: run as their own module, the import path unchanged.

**The runs,** into `dev/runs/`, on the files as above:
- `20261130T195347Z/`, `test_verdicts.py`, its `test_verdicts.out` `5b05b2c9fabc646db2a0000df3eabd61d8c245adc7832399e3b5d4445eeed4c5`: 130 of 130. Those are entry 44's 110 and 20 new, 12 cases and 8 arms;
- `20261130T195351Z/`, `test_loader.py`, its `test_loader.out` `707c6f5a46d46bdb1f7afe8d03737a37f36305fea6cd570832af825214820a89`: 8 of 8;
- `20261130T195358Z/`, `dev/dev_read_hooks.py`, its `dev_read_hooks.out` `0aecbde587a0aa2c681e89f099c7f5fad7ae20495c1bdb9fe4830a0b7cd5a263`: 7 of 7.

**Kept before the change,** since the change below changes three files these runs used, each at the SHA-256 above: `member.py`, `test_verdicts.py` and `test_loader.py`, in `dev/entry45_as_run/`.

**The change after the runs:**
- **`member.py`** `6d5750e3142445d792f9aedb0e10da2b151d22135dde1c753061f21a1f702443` to `3aec4c4d230d14d045d0e6b5e3eae988d0bf67da320906badbd29c233bde27c9`. Its seeds' loader had put M8.16.1's `run/` folder first on the import path, where that folder's own `test_verdicts.py`, `driver.py` and `checks.py` would answer any later import of those names in a process that had loaded the seeds. It now runs the checked bytes as a module of their own, and restores the import path after them;
- **`test_verdicts.py`** `db0d36542b6280a7feb7c41ac360dc8c3812ecab8a2cccf5d6d2315796e18c00` to `37b76306e690783ea67282a5e644ed173a439ba76e8138c5abef89a17b7375b3`: the seeds' case also requires the import path unchanged and no module named `seeds`, and two arms join it, the seeds checked against another file's line and the import path left changed;
- **`test_loader.py`** `4b30b29f26b3cd68aa0faae66d6ca3d9d43c0a41c26f44ac36e5e6c550458630` to `6b19e338bb10c10dfe14ddd7513407b0dc87132a05b883058da02b0d6b953e72`, its docstring alone, which had named one of its four arms.

**The runs again:**
- `20261130T200022Z/`, `test_verdicts.out` `aef634708c63e3cffca19143059e548a05df9e5fbebae2f8a7a3fb27fc4a901a`: 132 of 132, with the two new arms. Every other line is as at 19:53Z but the seeds' case's detail;
- `20261130T200026Z/`, `test_loader.out`, before its docstring's change, and `20261130T200230Z/`, after it: each byte for byte its run at 19:53Z;
- `20261130T200035Z/`, `dev_read_hooks.out`: byte for byte its run at 19:53Z.

**What they read and evolved:** test 4's member cases run on stand-ins and read the loader's pinned stored records; test 3 reads the 41 reads' stored points; the hooks script evolves a development state in `R4` at `N = 8`, fourteen runs of at most 300 steps each time it runs. No member and no rigid family was continued or evolved.

## 46. The read on synthetic systems in the slots' dimensions, test 2 (2026-11-30T20:53:42Z)

**`test_read.py`**, new, the terms' test 2 and DRIVER_PLAN.md's. It runs member.py's own read, `to_frame`, `omega_complement`, `read` and `krein_signs`, on synthetic linear systems, one for each of the 41 planned reads, from development seed 7301212:
- each carries its read's stored spectrum, every group's eigenvalue, class, size and Krein sign, read from the pinned record apart from the loader. Beside them it carries the record's generalized kernel, as Jordan chains of length 2, all mixed by a random symplectic map;
- its dimension is the slot's `4m` at the cutoff, which the stored groups and the kernel fill exactly, with the two weakly excited zero-frequency directions of the prototype's entry 11 planted beside them at 2.3 × 10⁻⁵: `4(m + 1)`, from 92 to 1,736;
- it is observed every `h₀ = 1.6/√(N(N+2))`, the free-field step entry 24 used, over the read's duration by step 7's rule: from 1,660 to 104,943 observations. A member's step is smaller at amplitude, so its reads hold at least these;
- its `k` directions are drawn as `member.directions` draws them;
- its lab frame turns faster than the continuum by the splitting's turn at `h₀`, 5.5 × 10⁻⁵ at `N = 16` as `dev/dev_synthetic.py` took it, scaled by `h₀²`, with terms of second order in `δ`.

**The checks:** the fit, the floor, the admission and (R3) recover every planted slow group with its multiplicity, its centre within a tenth of `b_g` and its floor below a tenth of `b_g`, and each imaginary group with its Krein sign. **The arms:** the mode fraction off, demodulation at the continuum, the broken pair, the flipped form, one direction for a multiple group at C3 and the hexagon, and, beyond the plan's list, the projection left out. The cutoff 10⁻⁸ and the fraction 10⁻³ are `readcore.py`'s, unchanged.

**Console reads,** keeping no file:
- at 20:05Z, the 41 reads' sizes: each slot's `m` at its cutoff from the instrument's basis, each stored duration, each member's `k`, and the observations at the free-field step;
- at 20:14Z, every stored spectrum at the 41 reads, in two runs: the first stopped after C2b's on a sort of the real groups' empty Krein status, and the second read the rest. A third, at 20:13Z, stopped at its imports before any read. Every fast group is imaginary, the largest real part times the duration is at most 5.32, and no imaginary group mixes Krein signs. The stored groups leave `4m` less their dimensions to the kernel, 4, 6 or 8, each the record's `sdim`.

**Trial runs,** keeping no file here:
- at 20:21Z, `test_read.py` on C2b at `N = 16`, `ε = 2`: 8 of 8;
- from 20:21Z to 20:23Z, on C2a/R5 at `N = 32`, `ε = 2`, the largest read, its output in a folder outside this checkout: 8 of 8, in 83 s, with a peak footprint of 6.8 GB.

**The first run,** `test_read.py` `2480560daeba36160862b2c475a86aa76665688d9807bffe89d81cdb4f98d309`, into `dev/runs/20261130T202414Z/`, its `test_read.out` `624969b7c77bd3ac9dcd8808a49c93557b316e871c44ec08bd18902d8e528c46`: 324 of 324, 114 checks and 210 arms, in 470 s, at most 6.8 GB. Its margins were thinnest at the quartet members' smallest groups. C3R/R4 at `N = 16`, `ε = 1` was read within 0.07 `b_g`, its floor 0.08 `b_g`; P5 within 0.06, one weak direction's fraction reaching 6 × 10⁻⁴.

**A console run at 20:33Z,** keeping no file: those two reads again, each with the weak part off, with the kernel unexcited, and with both. With the kernel unexcited, C3R/R4's error fell to 10⁻⁵ `b_g`, and P5's to 0.002, its weak fraction to 2 × 10⁻⁵. The draw had left out what `member.directions` does next: it removes the first-order change of the conserved charges, and with it the Jordan partners whose growth is secular. Left in, those grew for thousands of time units, and what the projection left of them at rounding disturbed the smallest groups.

**Kept before the change,** since the change below changes the file the first run used: `test_read.py`, at the SHA-256 above, in `dev/entry46_as_run/`.

**The change:** `test_read.py` `2480560daeba36160862b2c475a86aa76665688d9807bffe89d81cdb4f98d309` to `72a464e51df4c5a412558ed14805235d6724b95966fe73b44bb75b90f3527c12`. Its directions now remove the first-order change of the kernel's charges by least squares, as `member.charge_free` removes the phase and right-SU(2) charges'. A console run at 20:35Z, keeping no file: the same two reads and C2b's at `N = 16`, `ε = 2`, 24 of 24, C3R/R4 within 10⁻⁵ `b_g`.

**The second run,** into `dev/runs/20261130T203602Z/`, its `test_read.out` `1aa961c36ff7aace352656de6d2960b119498aee312f3dbf304d886e64f08113`: 324 of 324, in 795 s. The thinnest margins are P5's quartet, read within 0.06 `b_g` with a floor of 0.06 `b_g` at `N = 32`, `ε = 2`, and 0.02 and 0.03 at `N = 24`, `ε = 1`; every other read is within 0.007. Every arm of the admission kind fails its admission, and every flipped form is refused by its sign.

**A run from 20:50Z to 20:52Z,** its output in a folder outside this checkout: P5 at `N = 32`, `ε = 2`, its read alone, five ways. The weak part sets the margin: without it the quartet is read within 3 × 10⁻⁴ `b_g`, with a floor of 5 × 10⁻⁴. Without the second-order terms, or with the kernel unexcited, nothing changes. The quartet lies within 10⁻⁴ of the weak directions' unit eigenvalue in the one-step map.

**What they read and evolved:** the 41 reads' pinned stored records and the instrument's basis sizes, and synthetic linear systems alone, their flows in closed form. No member and no rigid family was continued or evolved.

## 47. The plan's fifth version (2026-11-30T20:56:36Z)

**`DRIVER_PLAN.md`** `c1f39908a7e8a72f94eadf86a6eeee09c2f97949562b6496cc2c0f5adb856576` to `7c7620e66d67bfac7d5009c7b952beb6aecee9ff84d54f53299e207211001811`, its fifth version, where entry 44 names the fourth:
- the member path built: items 1 and 2 (entry 45), test 2 (entry 46) and test 3 (entry 45), with item 1's cases on stand-ins in test 4;
- what the built tests add to the plan's lists: test 2's systems are the 41 reads' own stored spectra, its directions remove the kernel's charges, and it has one arm more, the projection left out; test 3 has three arms more.

Nothing was run, and nothing was evolved.

## 48. Entries 45 to 47's review packet: the files it carries, traced, and its runs from an unpacked copy (2026-11-30T21:11:23Z)

**The trace,** from 21:00Z to 21:08Z, keeping no file here: `test_verdicts.py`, `test_loader.py`, `dev/dev_read_hooks.py` and `test_read.py` ran once more each, as entries 45 and 46 ran them, under an audit hook listing every file they open.
- Each output was byte for byte its last run's: 20:00:22Z's, 20:02:30Z's, 20:00:35Z's and 20:36:02Z's, test 2 whole in 7 minutes 44 seconds.
- They open 73 files of this repository. The packet carries those in the repository's layout, with the files this piece changes, the kept versions, the log, the nine outputs and the files its check reads.

**The packet,** unpacked into a folder outside this checkout, from 21:09Z to 21:10Z, keeping no file here:
- its check, which reads files only: 13 of 13, its output byte for byte the one the packet carries;
- `test_verdicts.py`, `test_loader.py` and `dev/dev_read_hooks.py`: each output byte for byte its run at 20:00:22Z, 20:02:30Z and 20:00:35Z;
- `test_read.py` on reads 14, 26, 30 and 31: 32 of 32, each of its 36 lines the second run's.

No member and no rigid family was continued or evolved.

## 49. Entries 45 to 48's review: its runs elsewhere, a reading of a gap in the terms, and what it found taken here (2026-11-30T21:59:33Z)

**Runs outside this session.** From entries 45 to 48's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 13 of 13 each time;
- `test_verdicts.py` once: 132 of 132, its output byte for byte entry 45's;
- `test_loader.py` once: 8 of 8, its output byte for byte entry 45's;
- `dev/dev_read_hooks.py` once: 7 of 7, control 1 at most 5.2 × 10⁻¹⁶ against the recorded 3.8 × 10⁻¹⁶, every other line as recorded;
- `test_read.py` on read 14: 8 of 8, its lines the second run's of entry 46;
- read-only: M8.16.1's manifest recomputed, agreeing with its pin and its freeze record, and `run/seeds.py`'s SHA-256; every unchanged file the packet carries, and all 59 of M8.16.1's, byte for byte this repository's `main` at the commit entry 45 names; and the stored records at the 41 reads, `v0_matches` at 51 points;
- two synthetic counterexamples. The first: the directions' unpivoted QR basis, for two real eigenvectors in eight dimensions, has 4 columns for a span of 2. The second: C3's stored real triple at `ε = 2`, `N = 16`, read as a quartet and a pair 0.1 `b_g` off the real axis, which the admission admitted.

None evolved a member or a rigid family.

**Console reads and runs,** keeping no file:
- at 21:30Z, M8.16.1's stored points up to and at the 41 reads: all 147 accepted;
- at 21:31Z, test 2's systems at C3's nine reads, fitted and admitted, and each triple's six fitted eigenvalues read. At 7 of the 9, rounding splits some into conjugate pairs, up to 1.9 × 10⁻⁴ `b_g` off the real axis; at reads 17 and 25 all six are exactly real;
- at 21:37Z, P5's frozen points and cutoffs, through the loader;
- at 21:41Z, `member.py` imported after the change below; at 21:42Z, the changed admission on C3's triple read as a quartet and a pair: 0.05 and 0.1 `b_g` admitted, 0.2 refused;
- trial runs of the changed tests: at 21:43Z, `test_verdicts.py`, 136 of 136, and `dev/dev_read_hooks.py`, 7 of 7; at 21:44Z and 21:45Z, `test_read.py` on read 14, three times, 17 of 17 each.

**A gap in the terms, and its reading.**
- Mode admission asks for each stored group's `k` read pairs or quartets, and the terms fix no allowance for telling a pair's class at numerical precision.
- The console run at 21:31Z shows rounding splitting a genuine real triple a little off the real axis, so a check with no allowance would fail genuine reads.
- The reading adopted on 2026-11-30 judges the class at the floor's tenth of `b_g` (FROZEN VALUES), the line at which the read resolves a group.

**Kept before the changes,** since they change files entries 45 to 48 name, each at the SHA-256 those entries give it: `member.py`, `readcore.py`, `test_verdicts.py`, `test_read.py` and `dev_read_hooks.py`, in `dev/entry48_as_run/`, and `DRIVER_PLAN.md` as entry 47 names it, in `dev/entry47_as_run/`.

**What the review found, taken here:**
- **`member.py`** `3aec4c4d230d14d045d0e6b5e3eae988d0bf67da320906badbd29c233bde27c9` to `9649fbed31b4edac51e6851d036685d9958614f9fc53b88b1f480e78736c1453`:
  - `target_basis`, exactly the real span of the target eigenvectors: the leading `len(idx)` left singular vectors of their real and imaginary parts, a rank the group inventory sets. The unpivoted QR before it completed redundant columns with directions outside the span. `directions` and `excitation` both use it, and `outside_basis` takes the targets and `V0` the same way;
  - `member_state` refuses a point outside the terms' reads before any call, and checks every point's acceptance before carrying it forward, where it checked the target's alone;
  - `krein_signs` takes the groups and returns None at a real group or a quartet;
  - `to_frame`'s broken pair measures its rotation on the `+δ` run alone.
- **`readcore.py`** `55cc4694e37197dc02bc041fdf8fb08458917c5ec1d9acb956a136a8b3736bac` to `035835cbb293fbdf5964bd46f4a394a9dd2b06133040de74ad9e0cbdb6d208f2`: `pairs`, the reading above. An imaginary group's eigenvalues lie within the floor's tenth of `b_g` of the imaginary axis, a real group's within it of the real axis, and a quartet's beyond it from both, each split evenly by sign. The tenth is read from `score.FLOOR_TENTH`. `admit` applies it after the count, and needs each group's `b`.
- **`test_verdicts.py`** `37b76306e690783ea67282a5e644ed173a439ba76e8138c5abef89a17b7375b3` to `06206aebca8a137ca11c1a112dd81eecc9ee89f11b3489622da93c5c83b5a569`: two cases of step 1, a point before the target not accepted and a frozen point the terms do not read, each with an arm. The arm on the old acceptance line now targets the new one.
- **`test_read.py`** `72a464e51df4c5a412558ed14805235d6724b95966fe73b44bb75b90f3527c12` to `0c3927cdf4015e3d70c7dfae69c71860c015d6ed8df8b8151b0028492cc72bc2`: before the reads, the read's parts on synthetic records.
  - The admission: C3's triple at `ε = 2`, `N = 16`, read as a quartet and a pair 0.05, 0.1 and 0.2 `b_g` off the real axis, and split by rounding at 2 × 10⁻⁴ `b_g`; C2a's first imaginary pair off its axis; and P5's quartet with its four on one side.
  - The target basis, through `member.directions` and `member.excitation`, on a synthetic record with a real group, a conjugate pair and a quartet, and a direction outside.
  - Three arms: the pairs check left out, its line at `b_g`, and the basis by an unpivoted QR.

  Each read's targets carry their `b`, and its (R3) asks for None at every other group. `one_read` takes a step.
- **`dev/dev_read_hooks.py`** `a8f99c6aa276524d7e96757c378267d4e97be94e34096e805f50036b3a55313e` to `31cfe78e36238aeb02b259b014cefd5074d712cc1887f67bbda30998c1501eb4`: its Krein check gains a real group, read as None.
- **`DRIVER_PLAN.md`** `7c7620e66d67bfac7d5009c7b952beb6aecee9ff84d54f53299e207211001811` to `0a2776d52107f5801600a6e8c1b8831d823bc1183c354a6a656c6daad92de707`, its sixth version: the above, the gap and its reading, the free-field step's limit, and five points for the driver.
- **`dev/dev_read_step_bound.py`**, new, `ac437a33378bace93cd0dd2d4958ad4b2360da155ce0f6f21e72f1eafe67d7e3`: test 2's two thinnest reads, P5 at `N = 32`, `ε = 2` and at `N = 24`, `ε = 1`, at the dry run's step bound, a lower bound on the registered step.

**The runs,** into `dev/runs/`:
- `20261130T214538Z/`, `test_verdicts.py`, its `test_verdicts.out` `a3ba807bbdaf6f74c42ef667f92f23a4dd4241c91d093c02dd8953e154eaf86f`: 136 of 136, entry 45's 132 and 4 new;
- `20261130T214541Z/`, `dev/dev_read_hooks.py`, its `dev_read_hooks.out` `affea3ec18ffcd850acd7729a47d56d740c283c047e51c6cb2deb869f7f60cbd`: 7 of 7;
- `20261130T214551Z/`, `test_read.py`, its `test_read.out` `60055249745d76ee47686cf6dab1269e2a7936bf21574bfbe6676217fb551629`: 333 of 333, 213 of them arms, in 491 s, at most 6.8 GB. Every read's line is the second run's of entry 46, but for (R3)'s, which now also asks for None;
- `20261130T215403Z/`, `dev/dev_read_step_bound.py`, its `dev_read_step_bound.out` `76585fa4a8e353510f9ce61f357d613a51d37631a8d2dadd7d6b2737e70e00ed`: 16 of 16, in 250 s, at most 14.2 GB.
  - At the step bound, P5 at `N = 32`, `ε = 2` holds 152,288 observations against 70,263. It is read within 0.05 `b_g` with a floor of 0.03, against 0.06 and 0.06 at the free-field step.
  - At `N = 24`, `ε = 1`: 161,886 observations against 104,943, read within 0.02 with a floor of 0.03, as at the free-field step.

**What they read and evolved:** stored records and synthetic systems alone. No member and no rigid family was continued or evolved.

## 50. Entry 49's review packet: the files it carries, traced, and its runs from an unpacked copy (2026-11-30T22:14:38Z)

**The trace,** from 22:00Z to 22:12Z, keeping no file here: `test_verdicts.py`, `test_loader.py`, `dev/dev_read_hooks.py`, `test_read.py` and `dev/dev_read_step_bound.py` ran once more each, as entries 45 and 49 ran them, under an audit hook listing every file they open.
- Each output was byte for byte its last run's: 21:45:38Z's, 20:02:30Z's, 21:45:41Z's, 21:45:51Z's and 21:54:03Z's.
- They open 75 files of this repository: entry 48's 73, and `dev/dev_read_step_bound.py` and `dry.py`. The packet carries those in the repository's layout, with the files entry 49 changes, the kept versions, the log, the thirteen outputs and the files its check reads.

**The packet,** unpacked into a folder outside this checkout, from 22:12Z to 22:14Z, keeping no file here:
- its check, which reads files only: 13 of 13, its output byte for byte the one the packet carries;
- `test_verdicts.py`, `test_loader.py` and `dev/dev_read_hooks.py`: each output byte for byte its run at 21:45:38Z, 20:02:30Z and 21:45:41Z;
- `test_read.py` on reads 14, 26, 30 and 31: 41 of 41, its parts and the four reads, each of its 45 lines the run's at 21:45:51Z.

No member and no rigid family was continued or evolved.

## 51. Entries 49 and 50's review: its runs elsewhere, a second reading of the gap, and what it found taken here (2026-12-01T03:30:02Z)

**Runs outside this session.** From entries 49 and 50's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 13 of 13 each time;
- `test_verdicts.py` once: 136 of 136, its output byte for byte entry 49's;
- `dev/dev_read_hooks.py` once: 7 of 7, control 1 at most 2.6 × 10⁻¹⁶ against the recorded 3.8 × 10⁻¹⁶;
- `test_read.py` on read 14 once: 17 of 17, with the parts and their arms;
- on a synthetic record built apart, the target projector within 7.9 × 10⁻¹⁴ of the planted target subspace, and the combined target and kernel projector within 9.3 × 10⁻¹⁵ of its own;
- a small numerical test on a 6 × 6 real map: the target basis gave 1 column for a conjugate pair's 2-dimensional plane from the pair's representative alone, and 2 from the closed set;
- C3's stored real triple at `ε = 2`, `N = 16`, read as six real eigenvalues, three at `γ + 100 b_g` and three at `−(γ − 100 b_g)`, which the admission admitted;
- read-only: the archive's files against packet v1 and this repository's `main`, and the stored points up to every read, counted 93 distinct;
- from the first review, and left out of entry 49: entry 5's `rigid.json` and `dev/dev_rigid.py`, read from `main`.

None evolved a member or a rigid family.

**The count in entry 49.** Its console read at 21:30Z counted 147 stored points. They are 93 distinct, 147 counted once for each read that passes through them, and all are accepted.

**Console runs,** keeping no file here:
- from 02:55Z to 02:57Z, test 2's systems at C3's, P5's and C3R's 19 reads, fitted and admitted, its output in a folder outside this checkout. Each real group's and quartet's eigenvalues right of the imaginary axis were matched to their mirror images on the left: within 1.3 × 10⁻³ `b_g` at C3, 4.8 × 10⁻⁴ at C3R, and up to 0.13 `b_g` at P5, at `N = 32`, `ε = 2`;
- at 03:06Z, the changed admission on C3's triple with its two sides 200, 0.5 and 2 `b_g` apart: refused, admitted and refused;
- at 03:07Z, `test_read.py` on read 14, twice, 23 of 23 each time.

**A second reading of the gap,** adopted on 2026-12-01.
- The admission's class and sign checks leave open whether a real group's or a quartet's eigenvalues right of the imaginary axis mirror those on the left. A fitted map need not keep that pairing, and a shift of all a group's real parts keeps the folded centre (R1) reads.
- The reading: each has its own mirror image on the left within `b_g`, the registered tolerance. The run at 02:55Z rules out a line at the floor's tenth, which a genuine P5 read exceeds.
- Both readings go to the maintainer in the request for the go, as implementation clarifications, before anything is frozen.

**Kept before the changes,** since they change files entry 49 names, each at the SHA-256 entry 49 gives it: `member.py`, `readcore.py`, `test_read.py` and `DRIVER_PLAN.md`, in `dev/entry49_as_run/`.

**What the review found, taken here:**
- **`member.py`** `9649fbed31b4edac51e6851d036685d9958614f9fc53b88b1f480e78736c1453` to `83137ad3febddbb895dc0df6702178ec70b111f4acebd1608e413c50abdd38ca`: `target_basis` closes its indices under conjugation first. That is exact for the record's eigenvalues, which come from numpy's eig of a real matrix, so a group's representative cluster, as the rigid read passes it, gives the group's whole plane.
- **`readcore.py`** `035835cbb293fbdf5964bd46f4a394a9dd2b06133040de74ad9e0cbdb6d208f2` to `8133761b39a3e6d92b73f717b9d16fd60780788d0787c9b99620d93e216e632d`: `mirror`, the second reading, which `pairs` applies to real groups and quartets. `pairs`'s docstring now words the tenth as the registered floor's factor, borrowed as the axis allowance.
- **`test_read.py`** `0c3927cdf4015e3d70c7dfae69c71860c015d6ed8df8b8151b0028492cc72bc2` to `c75f098e3f1aecabe5e0c7bb921cfb00d6b9a6e537c2f5eb05c6c91a540dcbee`. The parts gain:
  - C3's triple with its two sides 0.5 and 200 `b_g` apart;
  - P5's quartet with its left pair moved toward the axis by 0.5 and 2 `b_g`;
  - a conjugate pair's representative alone;
  - the share case, on each group's representative cluster;
  - three arms: the mirror left out, its line at a tenth of `b_g`, and the indices not closed under conjugation.
- **`DRIVER_PLAN.md`** `0a2776d52107f5801600a6e8c1b8831d823bc1183c354a6a656c6daad92de707` to `5e87e8b7f6e9f25a7250706c8c49cb17b8321fcda0defeffa51ac0f69c20fa9f`, its seventh version: the closing; the second reading and the disclosure; the class allowance's wording; the memory figure; and the target indices' assumptions, for the driver's tests.

**The runs,** into `dev/runs/`:
- `20261201T030758Z/`, `test_read.py`, its `test_read.out` `d0bb907392cf90cae95ec1eb77a4717e16230f35b71829eb227853b41966e343`: 339 of 339, 216 of them arms, in 817 s, at most 6.8 GB. Every read's line is entry 49's;
- `20261201T032136Z/`, `dev/dev_read_step_bound.py`, its `dev_read_step_bound.out` `76585fa4a8e353510f9ce61f357d613a51d37631a8d2dadd7d6b2737e70e00ed`: 16 of 16, byte for byte entry 49's, in 442 s, at most 14.2 GB.

`test_verdicts.py` and `dev/dev_read_hooks.py` reach none of the changed code, and did not run again.

**What they read and evolved:** stored records and synthetic systems alone. No member and no rigid family was continued or evolved.

## 52. Entry 51's review packet: the files it carries, traced, and its runs from an unpacked copy (2026-12-01T03:35:18Z)

**The trace,** at 03:31Z, keeping no file here: `test_verdicts.py`, `test_loader.py`, `dev/dev_read_hooks.py`, and `test_read.py` on one read of each member, 2, 7, 14, 23, 28, 33 and 38, ran under an audit hook listing every file they open.
- Each output was its last run's: the first three byte for byte their runs at 21:45:38Z, 20:02:30Z and 21:45:41Z, and `test_read.py` 71 of 71, its parts and seven reads line for line the run at 03:07:58Z.
- They open 73 files of this repository, all among entry 50's 75. Entry 51's changes import no file of this repository that entry 50's runs did not, `readcore.py` adding only the standard library's `itertools`, so the packet carries entry 50's 75, in the repository's layout, with the files entry 51 changes, the kept versions, the log, the fifteen outputs and the files its check reads.

**The packet,** unpacked into a folder outside this checkout, from 03:32Z to 03:35Z, keeping no file here:
- its check, which reads files only: 14 of 14, its output byte for byte the one the packet carries;
- `test_verdicts.py`, `test_loader.py` and `dev/dev_read_hooks.py`: each output byte for byte its run at 21:45:38Z, 20:02:30Z and 21:45:41Z;
- `test_read.py` on reads 14, 26, 30 and 31: 47 of 47, its parts and the four reads, each of its 51 lines the run's at 03:07:58Z.

No member and no rigid family was continued or evolved.

## 53. Entries 51 and 52's review: its runs elsewhere, and the member path closed (2026-12-01T03:42:22Z)

**Runs outside this session.** From entries 51 and 52's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 14 of 14 each time;
- `test_verdicts.py` once: 136 of 136, its output byte for byte entry 49's;
- `dev/dev_read_hooks.py` once: 7 of 7, control 1 at most 5.2 × 10⁻¹⁶;
- `test_read.py` on read 14 once: 23 of 23, with the parts and their arms;
- the mirror matching exercised directly. Every one of the 720 orderings of six matchable eigenvalues was admitted. A set where each eigenvalue right of the axis has a near candidate, but no one-to-one matching exists, was refused. A mirror distance of exactly `b_g` was admitted, and one a floating-point step beyond it refused;
- the closing in `target_basis` on a 10 × 10 real map. An imaginary pair's representative gave its whole plane, 2 columns; a real group's gave its 1 dimension; a quartet's first-quadrant member gave its right-half pair, 2 dimensions; and a duplicated index changed nothing;
- read-only: the archive's files against packet v2 and this repository's `main`; the kept versions and the log; the adjudication, the changed code, the plan and entry 51; and the saved outputs of entry 51's two runs, at the SHA-256s entry 51 names.

None evolved a member or a rigid family.

**The member path, closed.** Both reviews of the third packet are GO with no finding, so DRIVER_PLAN.md's items 1 and 2 and its tests 2 and 3 are closed. Both readings of the admission go to the maintainer in the request for the go, as the plan states, before anything is frozen.


## 54. The guard and the freeze: items 7 to 9, `test_guard.py`, and tests 5 and 6 as far as they go without the driver (2026-12-01T04:30:23Z)

**Under DRIVER_PLAN.md's items 7 to 9, its tests 5 and 6 and its `test_guard.py`,** the third piece. Every file is new but the plan.
- **`guard.py`** `874feedd723c6d3eb00eff81c881a2037c6aa3e480998b7ab65c42c15908ce89`, items 7 and 8:
  - `frozen`, as M8.16.1's `devtools.frozen`: `FROZEN.json`'s SHA-256 against `FROZEN_PIN` before anything else is read, its manifest SHA-256 against the running tree's and `MANIFEST_PIN`'s, its terms SHA-256 against the terms beside the driver, and each stored record it names against its SHA-256 there;
  - the manifest: every file of this folder but `record/`, `dev/runs/`, the pins, `FROZEN.json`, `FREEZE_BLOCK.md`, `DEVLOG.md`, `README.md`, caches and `.DS_Store`, with M8.16.1's `run/seeds.py` under `m8-16-1/run/seeds.py`;
  - the terms' four refusals, the seeds' two, `run/seeds.py`'s bytes against their manifest line under the pinned manifest, and `require_debug`, which refuses `python -O`. Each refusal raises `PermissionError`, never an assert;
  - the seeds' scheme, `member_rng`, `numpy.random.default_rng` on `[seed, purpose, slot, N, member, e, draw]`, and its table, `identifiers`.
- **`pin_manifest.py`** `bb71ab24f934fb16021c3be7481e6f1020e0b2605a2ad1b68285e8729ef663b6`: `MANIFEST_PIN` once, by exclusive create, refusing a file git does not track or holds changed since the last commit.
- **`write_guard.py`** `3b4438188bfbc0311f52721c798a4ccaa8a23da4efe779509a6b86476ad06c06`: `FROZEN.json` and `FROZEN_PIN` once, after the go:
  - the frozen values, each from the code that holds it, with the admission's two readings of the gap in the terms;
  - the 41 reads, each duration recomputed from its record's JSON apart from the loader;
  - the records against their pins, and the dry run's floors and ceilings checked at `QREG`;
  - the seed by `secrets.randbits(63)`, and the identifiers' table;
  - the terms', manifest's and floors' SHA-256, the go and the environment.
- **`freeze_block.py`** `b2ee9270ca684099d915d78b293f05adf5fce10677ea577ced69397f24a5c17e`: `FREEZE_BLOCK.md` once, from the tree. Beside what the plan lists, it names the instrument's twelve through `INSTRUMENT.sha256`, since test 6 asks that each file the driver imports be named in the block, and refuses as `pin.py` does unless they are exactly the instrument folder's files, each equal to its pin.
- **`test_guard.py`** `e7927dc1a9403c000f74559b233bd2aeb15329097e389c75185d042cdc42e836`: 42 checks on temporary trees in the repository's layout: `frozen`'s eight refusals; the terms' four and the seeds' two, each beside its green parent, and all of them again under `python -O` in one process; the seeds' scheme across processes and identifiers; the pin's refusals on a synthetic git repository; `write_guard.py`'s seven; and the block's, the instrument's two among them.
- **`test_constants.py`** `16c012a3c51b5c7bcc996aad58c71b82e823309217721b090f7bb510909c1da7`, the terms' test 5: five claims and six arms, its docstring's. Beside the plan's three parts:
  - the scan also covers `guard.py`, `write_guard.py`, `pin_manifest.py` and `freeze_block.py`;
  - `QREG`'s keys are each on a table with their value and kind;
  - `FROZEN.json` holds nothing beside FROZEN VALUES but the admission's readings, each checked against the code that applies it, the reads' own fields and the freeze's record.
- **`test_imports.py`** `17db7274858ca7cf49143a43a914f615e68b3ff2dcda71bd0950575557436532`, the terms' test 6: three claims and three arms, the seeds loaded as the member path loads them.
- **`DRIVER_PLAN.md`** `5e87e8b7f6e9f25a7250706c8c49cb17b8321fcda0defeffa51ac0f69c20fa9f` to `e3b6857e00005b65c0b888877aab684c4da887d3015b93852e18726cb72c7516`, its eighth version: this piece built, with what it adds to the plan under each item and test.

Until `driver.py` is built, tests 5 and 6 name it absent and exit 2, with no failure, since they are incomplete.

**Console reads,** keeping no file here:
- at 03:54Z, the floors files kept in `dev/runs/`, by SHA-256: the full dry run's at the registered sizes is `20261129T150829Z/floors.json`, `8fdc8d24a1f0fdc270e191964a26cb725ae9660b8d9af339e47096bf5b9691f0`;
- at 04:16Z, M8.16.1's `run/FROZEN.json`: its keys, its values' keys and `values.solve`;
- at 04:16Z, this folder's files, for the development seeds already used.

**Console runs,** keeping no file here:
- at 03:53Z, `guard.py` imported: its manifest over this folder, 196 lines, and the identifiers' table; and three normals drawn by `guard.member_rng` at development seed 12345, for `R4`, `N = 16`, C2a and `ε = 1`;
- at 03:54Z, `dry.check_floors` at `QREG`: the smoke run's floors, `20261129T224116Z/out/floors.json`, `eb39e7725e95adce3be39540a8ac61208b1bbe5ee91f65c6138c517f4195a84a`, refused as not whole; the full dry run's whole, and their ceilings theirs;
- at 03:55Z, the freeze on a temporary tree: the manifest pinned, `FROZEN.json` written with development seed 123456789 and a placeholder go, `frozen` and `require_seeds_file` passing on it, and the block built, 2,233 lines. `pin_manifest.unclean` on this folder named 83 files, the new ones and the prototype's untracked development outputs;
- from 04:05Z to 04:09Z, scans of the code's numeric literals, of the prototype's functions the qualification calls, and of `QREG`'s keys with the functions that read them;
- `test_guard.py` at 03:58Z, 36 of 37: the terms changed beside the driver were refused by the manifest first, since it holds them. At 03:59Z, after that case's relabelling and two re-pinned cases more, 39 of 39; at 04:12Z, after the block's table of the instrument, 42 of 42;
- `test_constants.py` at 04:21Z, one failure, `freeze_block.py`'s twelve on no list; at 04:21Z again, after its entry, no failure and incomplete; and at 04:24Z, after the check of what `FROZEN.json` holds beside the items, the same;
- `test_imports.py` at 04:23Z: no failure, incomplete.

**The runs,** into `dev/runs/`, on the files as above:
- `20261201T042738Z/`, `test_guard.py`, its `test_guard.out` `7ddc69714c9c915a8256ecafda1ed2f8dfb1652d3d6948ed696599f6dc9971fe`: 42 of 42, exit 0;
- `20261201T042854Z/`, `test_constants.py`, its `test_constants.out` `a7c01133e01a898c7be7589f030ab308e3c06ea2d8b2c5e740392686b351aa2f`: its five claims pass and its six arms are red, exit 2, `driver.py` absent;
- `20261201T042902Z/`, `test_imports.py`, its `test_imports.out` `9500a9b7bf20303940c8d0507de4267fc8adc8c5d420afee16370fce59362604`: its three claims pass and its three arms are red, exit 2, `driver.py` absent.

**What they read and evolved:** the tests read the seven stored records, M8.16.1's `run/FROZEN.json`, `run/seeds.py` and instrument, and the full dry run's floors, and write `FROZEN.json` only on temporary trees, with development seeds 7301313, 7301414 and 7301515. `test_guard.py` draws normals by `guard.member_rng` at 7301313 and 7301314 for the scheme's tests. No member's direction is drawn, no member or rigid family was continued or evolved, and no registered seed was drawn.


## 55. Entry 54's review packet: the files it carries, traced, and its runs from an unpacked copy (2026-12-01T04:39:39Z)

**The trace,** at 04:33Z, keeping no file here: `test_guard.py`, `test_constants.py` and `test_imports.py` ran under an audit hook listing every file they open.
- Each output was byte for byte its run's in entry 54.
- They open 261 files: 175 the repository holds, the seven new ones, and 79 untracked development outputs of the prototype, in `prototype/dev/`, which the repository does not hold and the manifest takes, since they lie in this folder. The packet carries the first two sets, with the plan, the log, `README.md`, the tracker and the three outputs, in the repository's layout, and leaves the 79 out.

**What the 79 change.** Entry 54's runs took this folder with them, so the two lines that count the manifest count them: the block's line in `test_guard.py`, 2,255 lines and 203 files, and the freeze's line in `test_imports.py`, 203 files. A tree without them gives 2,176, 124 and 124. The pin and the run need such a tree: `pin_manifest.py` refuses a file git does not track, and the guard refuses a run whose manifest differs from its pin.

**The check,** which reads files only, on this checkout at 04:32Z and 04:37Z: 11 of 11.

**The packet,** unpacked into a folder outside this checkout, from 04:37Z to 04:39Z, keeping no file here:
- its check: 11 of 11, its output byte for byte the one the packet carries;
- `test_constants.py`: its output byte for byte its run's;
- `test_guard.py` and `test_imports.py`: each output its run's but for the line that counts the manifest, which reads 2,176 lines and 124 files, and 124 files.

No member and no rigid family was continued or evolved, and no registered seed was drawn.


## 56. Entries 54 and 55's review: its runs elsewhere, the freeze's provenance, and what it found taken here (2026-12-01T05:06:34Z)

**Runs outside this session.** From entries 54 and 55's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 11 of 11 each time, its six arms each refused, one output byte for byte the packet's;
- `test_guard.py` once: 42 of 42, its block's line at 2,176 lines and 124 files, as entry 55 gives for a tree without the 79 untracked files;
- `test_constants.py` once: its output byte for byte entry 54's;
- `test_imports.py` once: its output entry 54's but for the manifest's count, 124 files;
- probes on temporary trees, with development seeds alone. M8.16.1's `run/FROZEN.json` changed after a test freeze: `frozen` accepted it. Other terms beside the driver, with the manifest pinned over them: the writer froze them and `frozen` accepted them. A floors file with `R1/16/strang`'s `rev` at 1.0: whole by test 1's checks, its control 4 ceiling 10 for 10⁻¹⁰, and accepted. In scratch repositories, twice, an ignored file and a deleted tracked file: the clean check named neither;
- numpy's seeding: a 63-bit seed is taken as two 32-bit words, so `[2⁴⁰ + 5, 1, …]` seeds as `[5, 256, 1, …]`, and with the seed fixed the word list stays one to one with the identifiers; a list one word longer gives other draws;
- read-only: the archive's SHA-256, `old/` against this repository's `main` at `614f3b3d`, entry 54's hashes, and the code.

None evolved a member or a rigid family, and no registered seed was drawn.

**What the review found.** The freeze recorded M8.16.1's `run/FROZEN.json` by SHA-256 and checked it nowhere. The writer took whatever floors and terms it was given that were whole and consistent, and recorded their hashes as their provenance. The clean check missed ignored files and deleted ones. Each input is now held to the one reviewed, by a SHA-256 committed in the manifest, never by hashing the input itself.

**Kept before the changes,** since they change files entry 54 names, each at the SHA-256 entry 54 gives it: `guard.py`, `pin_manifest.py`, `write_guard.py`, `test_guard.py` and `DRIVER_PLAN.md`, in `dev/entry54_as_run/`.

**The changes:**
- **`guard.py`** `874feedd723c6d3eb00eff81c881a2037c6aa3e480998b7ab65c42c15908ce89` to `f7c9abb489f1314519239433611df85bc67bd660d32ec3860c4c84daa0a1d092`:
  - `frozen` also holds M8.16.1's `run/FROZEN.json` and `run/seeds.py` to the SHA-256 `FROZEN.json` records for each;
  - `REVIEWED_FLOORS`, entry 32's `floors.json` by path and SHA-256, computed from the file and held to the one entry 32 logged; and `FILED_TERMS`, the terms' copy in `terms/` and its `SHA256SUMS`;
  - `aside`, the manifest's exclusions as one rule, which `manifest` and the pin's check both use;
  - `member_rng` refuses a seed, `N` or draw that is not a nonnegative integer as given, where `int()` had truncated a fraction;
  - `require_seeds_file`'s docstring: `member.seeds_module` checks the seeds' bytes against M8.16.1's own `MANIFEST_PIN`, so "nothing else checks it" was out of date.
- **`write_guard.py`** `3b4438188bfbc0311f52721c798a4ccaa8a23da4efe779509a6b86476ad06c06` to `4271c1c2efa43b87676d500859e8a01f3809f3f5319912d2fbde1a99cf47e225`, each check before the seed is drawn:
  - the floors file's bytes held to `REVIEWED_FLOORS`, before anything in them is read, and the same bytes parsed and recorded;
  - the terms beside the driver held to their filed copy, byte for byte, and its line in `terms/SHA256SUMS`;
  - M8.16.1's `run/FROZEN.json` held to the loader's pin;
  - its docstring: the go is the maintainer's own authorization for these terms and this manifest, which the code cannot verify, and the freeze block's PR precedes the registered run.
- **`pin_manifest.py`** `bb71ab24f934fb16021c3be7481e6f1020e0b2605a2ad1b68285e8729ef663b6` to `d6e116b3dfe73ea01785f0c9362a072c1684f786c8594678d85be7ac41116af9`: the clean check compares the live manifest with the one HEAD's committed files give, from `git ls-tree` and the blobs' own bytes, both ways. It refuses an untracked or ignored file, a deleted one, a changed one, and a symbolic link.
- **`test_guard.py`** `e7927dc1a9403c000f74559b233bd2aeb15329097e389c75185d042cdc42e836` to `a2335f36ab9e06ad9710708313d8fb4b39ba3e25b975707a70999e9ab93a8bc4`, 14 checks more, 56 in all:
  - `frozen` refuses M8.16.1's `run/FROZEN.json` changed with M8.20's pins untouched, and its `run/seeds.py` changed with the manifest and `FROZEN.json` re-pinned, both again under `python -O`;
  - the writer refuses a floors file that is not the reviewed one, and a whole one with one value changed; the completeness arm keeps its place behind the hash, given its own expected SHA-256;
  - the writer refuses other terms beside the driver with the manifest pinned over them, and the terms and their copy changed alike, and an inherited `run/FROZEN.json` that is not the loader's pin;
  - the reviewed floors are the file and SHA-256 entry 32 logged;
  - the pin refuses an ignored file, a deleted one, the seeds untracked at HEAD, and a committed symbolic link;
  - `member_rng` refuses a fractional draw, a float cutoff and a bool draw, and draws numpy integers as integers.
- **`DRIVER_PLAN.md`** `e3b6857e00005b65c0b888877aab684c4da887d3015b93852e18726cb72c7516` to `2c0ca81e6c813cda6cefbfa4b73fefe0c8b0d9e8e6a787011462e7aa69bcbd91`, its ninth version: the as-built notes of items 7 to 9 and `test_guard.py`; item 7's out-of-date sentence; the plumbing pass's imports, checked after the first imports too; and the review's obligations for the driver, under item 10.

**Console runs,** keeping no file here:
- at 05:01Z, `test_guard.py`: 56 of 56;
- at 05:03Z, `test_constants.py` and `test_imports.py`: no failure, incomplete;
- at 05:03Z, `write_guard.py` imported in a fresh process: of the instrument's twelve, it loads all but `convergence.py`.

**The runs,** into `dev/runs/`, on the files as above:
- `20261201T050355Z/`, `test_guard.py`, its `test_guard.out` `5a4d624e42b1e8ad8c1ad2fc79fbea9ecce406880b50f0af9da8c64078aa7d07`: 56 of 56, exit 0;
- `20261201T050523Z/`, `test_constants.py`, its `test_constants.out` `a7c01133e01a898c7be7589f030ab308e3c06ea2d8b2c5e740392686b351aa2f`: byte for byte entry 54's, exit 2, `driver.py` absent;
- `20261201T050532Z/`, `test_imports.py`, its `test_imports.out` `7b3b1c70974256ba0c829cd21eff5f6c25f8bfc0b2af39cd487d7f598243ebb3`: entry 54's but for its manifest's count, 208 files for 203 with the five kept files, exit 2, `driver.py` absent.

**What they read and evolved:** as entry 54's runs, on the folder with the 79 untracked files still in it. No member's direction is drawn, no member or rigid family was continued or evolved, and no registered seed was drawn.


## 57. Entry 56's review packet: the files it carries, traced, and its runs from an unpacked copy (2026-12-01T05:14:41Z)

**This checkout brought forward** to MIT `main`, `0307ba5d`, whose one commit since `614f3b3d` touches only `files/spectrum/files/the-mirror.md`. The plan, the log, the folder's `README.md` and the tracker are the same at both, as the packet's `old/` holds them.

**The trace,** at 05:09Z, keeping no file here: `test_guard.py`, `test_constants.py` and `test_imports.py` ran under an audit hook listing every file they open.
- Each output was byte for byte its run's in entry 56.
- They open 267 files: entry 55's 261, with this log, whose entry 32 `test_guard.py` now reads, and the five kept versions. The packet carries them but the 79 untracked files, as entry 55's did, with the changed files, the log and the six outputs, in the repository's layout.

**The check,** which reads files only, on this checkout from 05:08Z to 05:09Z, while its second version was written: at last 14 of 14.

**The packet,** unpacked into a folder outside this checkout, from 05:12Z to 05:14Z, keeping no file here:
- its check: 14 of 14, its output byte for byte the one the packet carries;
- `test_constants.py`: its output byte for byte its run's;
- `test_guard.py` and `test_imports.py`: each output its run's but for the line that counts the manifest, which reads 2,181 lines and 129 files, and 129 files.

No member and no rigid family was continued or evolved, and no registered seed was drawn.


## 58. Entries 56 and 57's review: its runs elsewhere, a linked folder, and what it found taken here (2026-12-01T05:32:49Z)

**Runs outside this session.** From entries 56 and 57's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 14 of 14 each time, its nine arms each refused, one output byte for byte the packet's;
- `test_guard.py`, begun once and stopped by the machine's time limit after its first green parent, so its 56 of 56 has no full rerun elsewhere;
- `test_constants.py` once: byte for byte entry 56's, exit 2;
- `test_imports.py` once: entry 56's but for the manifest's count, 129 files, exit 2;
- probes on temporary trees, with development seeds alone. M8.16.1's `run/FROZEN.json` changed with M8.20's pins untouched, and its `run/seeds.py` changed with the manifest and `FROZEN.json` re-pinned: each refused. The floors file with `R1/16/strang`'s `rev` at 1.0, and other terms beside the driver: each refused, the reviewed floors and the filed terms accepted. The reviewed floors' and the filed terms' SHA-256, recomputed: each its record's;
- in scratch repositories: the ignored file and the deleted one, each now named; a folder link to M8.16.1's `run/`, untracked, which the clean check passed; and M8.16.1's `run/seeds.py` deleted, which raised `FileNotFoundError`, not a refusal;
- read-only: the archive's SHA-256; `old/` against `main`, which had moved to `0307ba5d` with one commit touching only `the-mirror.md`; the kept versions; entries 1 to 54 unchanged and entry 56's SHA-256s; the floors file against `main`'s blob; and `main`'s attributes, no `.gitattributes` and only ordinary files in this folder.

None evolved a member or a rigid family, and no registered seed was drawn.

**What the review found, taken here:**
- **A linked folder passed unseen.** `os.walk` does not descend a linked folder, so neither the link nor its contents entered the manifest, while Python could still import through it. `guard.manifest` now refuses a symbolic link in the folders and files it takes, after the exclusions and before it descends or hashes, at the pin and at run time alike. The pin's check of links HEAD holds stays.
- **M8.16.1's `run/seeds.py` absent** raised `FileNotFoundError`. The manifest now refuses it by `PermissionError`, as every refusal here is raised.
- **Test 1's rerun before the go:** the plan now says it is held to `REVIEWED_FLOORS`, in the review's words, and what happens if it differs.
- **The published block:** the driver must hold `FROZEN.json` and both pins to the published freeze block, since a local file of that name establishes nothing by itself. It joins the obligations carried under the plan's item 10.
- **No run-time recheck** of the floors and terms in `frozen`: the review agrees with leaving it out, since the writer binds both before the seed and the block publishes `FROZEN.json` whole.

**Kept before the changes,** since they change files entry 56 names, each at the SHA-256 entry 56 gives it: `guard.py`, `pin_manifest.py`, `test_guard.py` and `DRIVER_PLAN.md`, in `dev/entry56_as_run/`.

**The changes:**
- **`guard.py`** `f7c9abb489f1314519239433611df85bc67bd660d32ec3860c4c84daa0a1d092` to `0bece2c8d1cae946138b0bb00e3caa40aa4667f704bf0f1e863d30fb59b36d62`: `manifest`'s two refusals above.
- **`pin_manifest.py`** `d6e116b3dfe73ea01785f0c9362a072c1684f786c8594678d85be7ac41116af9` to `d0ac56c71991b4a56e4fb94b3ec9cc2aff6b5a8232b293d2c8054b1bfe3b9a18`: its check of live links, which the manifest's own refusal now leaves unreachable, taken out, and its docstring.
- **`test_guard.py`** `a2335f36ab9e06ad9710708313d8fb4b39ba3e25b975707a70999e9ab93a8bc4` to `b6ab30387c96b3f8c7acd8de21a4116483edc974225db4916f710f2240e63b4a`, 4 checks more, 60 in all: `frozen` refuses a folder linked into the tree after the freeze, and M8.16.1's `run/seeds.py` absent, both again under `python -O`; and the pin refuses an untracked folder link and the seeds absent, beside its clean green parent.
- **`DRIVER_PLAN.md`** `2c0ca81e6c813cda6cefbfa4b73fefe0c8b0d9e8e6a787011462e7aa69bcbd91` to `7a0d95a490d129552e06b5e6055a3e98896c3b1e3041f715f198d59e8142a385`, its tenth version: the refusals above under items 9 and the guard's tests, the rerun of test 1, and the published block among the driver's obligations.

**A console run,** keeping no file here: at 05:28Z, `test_guard.py`, 60 of 60.

**The runs,** into `dev/runs/`, on the files as above:
- `20261201T053011Z/`, `test_guard.py`, its `test_guard.out` `2f86830eecc914a9f8623f09ae707852bca9e3373697bb4df943103dc133d7c7`: 60 of 60, exit 0;
- `20261201T053152Z/`, `test_constants.py`, its `test_constants.out` `a7c01133e01a898c7be7589f030ab308e3c06ea2d8b2c5e740392686b351aa2f`: byte for byte entry 56's, exit 2, `driver.py` absent;
- `20261201T053201Z/`, `test_imports.py`, its `test_imports.out` `080605eed80b9456a5db97d1bab2f449f9ae9c33cb05ed25d8fbcf836c3bc4ff`: entry 56's but for its manifest's count, 212 files for 208 with the four kept files, exit 2, `driver.py` absent.

**What they read and evolved:** as entry 56's runs. No member's direction is drawn, no member or rigid family was continued or evolved, and no registered seed was drawn.

**For the driver.** The first round's three findings are closed by the second review, and the second's narrow case and its NITs are taken above; the review that raised the case sees this change before it closes the guard. Both reviews call for the driver, piece 4, to be built against this guard.


## 59. Entry 58's patch review: its runs elsewhere, the guard and the freeze closed, and one obligation for the driver (2026-12-01T05:44:34Z)

**Runs outside this session.** From entry 58's patch, on other machines, as reported to this session. Their outputs are not in this folder:
- the four patched files rebuilt from entry 56's versions by the patch's diffs, each applied without fuzz and each at the SHA-256 the patch gives, and the patch's test output at its SHA-256;
- `test_guard.py`'s pin tests once: 11 of 11;
- on a temporary tree, with the development seed alone: a linked folder, a linked file, the seeds file as a link and the seeds file absent, each refused by `frozen` with `PermissionError`, under Python and again under `python -O`; then the tree restored, its freeze valid again at all 41 reads;
- a stray sourceless `.pyc`, imported by `python3 -I -B` from a folder on the import path where no `.py` of its name is;
- read-only: commit `5fdebb4f` on `main`, its files at the patch's SHA-256s; the diffs from entry 56's versions, line for line; `dev/entry56_as_run/`, byte for byte the second packet's; the three outputs at entry 58's SHA-256s; entries 1 to 56, unchanged; and the log, the plan and both READMEs.

Neither the whole of `test_guard.py` nor tests 5 and 6 was rerun elsewhere. None evolved a member or a rigid family, and no registered seed was drawn.

**One obligation for the driver,** from the review: every module file the run loads from the repository, after its imports and before its first registered read, held to the manifest, the instrument's table or `run/seeds.py`'s row, as test 6 holds the imports. Python can import a sourceless `.pyc` outside `__pycache__`, which `guard.aside` sets aside, and the import path holds M8.16.1's folder, of which the freezes hold only the instrument and the seeds file. Test 6 finds nothing loaded from either now, and a clean clone of `main` holds neither; a check at run time closes the whole kind of gap in one place.
- **`DRIVER_PLAN.md`** `7a0d95a490d129552e06b5e6055a3e98896c3b1e3041f715f198d59e8142a385` to `ce376e7ce9e2ae2c62e4fae424f4838f960d206dd343b824110199b3b47913e8`, its eleventh version: that obligation, under item 10.

Nothing was run here, and nothing was evolved.

**The guard and the freeze, closed.** Both reviews of entry 58's patch are GO, the one NIT taken above, so DRIVER_PLAN.md's items 7 to 9, `test_guard.py`'s tests without the driver, and tests 5 and 6 as far as they go before it are closed. The driver, piece 4, is what remains before the request for the go.

## 60. The driver: items 6 and 10, `test_driver.py`, tests 5 and 6 completed, and the plumbing pass (2026-12-01T11:11:28Z)

**Under DRIVER_PLAN.md's items 6 and 10, its tests 4 to 6 and the guard's tests that need the driver,** the fourth piece.
- **`driver.py`** `b3117bb693304efb5522c8991b23e749cbc8083cb2a2cdcc70b567dbe1ba95d3`, new, after M8.16.1's `run/driver.py` in its outputs, gate record, resume and transcript:
  - **the freeze,** checked before anything runs: `require_debug`; `guard.frozen`; `require_seeds_file`; the freeze block, its SHA-256 the one the operator gives on the command line, and its pins and `FROZEN.json` in full the tree's (`check_block`); and every module file of this repository loaded so far, held to the manifest, the instrument's table or `run/seeds.py`'s row, a sourceless compiled file refused (`check_loaded`). Every task runs through `call`, whose job checks the freeze, the seeds file and its loaded modules before the task and its loaded modules again after it;
  - **the schedule and the obligations,** from the pinned code and `FROZEN.json` at the start, each written once, and every read's reference by `loader.reference`, before any task;
  - **THE RUN's order:** the common gates, among them control 5's continuum runs as tasks of their own, the two unmutated reads and the arms; the gate record, `GATE.json`, written once; then each slot's context and its reads, cheapest first. A read without a ladder is scored once its `N = 16` dependency is, from that score's file held to its logged SHA-256;
  - **the read,** `read_member`: step 1, `member.member_state`, its failure an item of its own; then `read_state`, steps 2 to 8 on the state it is given, with control 1 at the point and the runs, control 7 on the runs, Verlet's cross-check at `N = 16`, and an arm's judgment where one follows;
  - **the arms,** item 6: the broken pair and the flipped form judged in their unmutated read's job, the kick a task of its own after the rigid context at `N = 16`;
  - **the items, the stops and the verdict:** each item routed to its part, `score.stops` read after each task, `score.verdict` at the end with control 9's allowance-only steps kept, and the transcript;
  - **the record:** every output written once and staged with its SHA-256, committed to `RUNLOG.json` in one save with the items and the done-mark it completes; a resume holds every logged output to its SHA-256 and moves a partial one to `interrupted/`; a task's own exception a recorded stop, a job that dies an interruption;
  - **the jobs:** four single-thread jobs by default, each task in a fresh spawned process, reads started within a memory budget;
  - **the development entry,** `run_dev`, on a development seed and floors and no freeze, which may take development tasks of a phase of their own, which the gate record does not wait for and the verdict does not read. A development run's verdict is marked so.
  The version the smoke and the first pass ran, kept as `dev/entry60_as_run/driver.py` `a7e32ac913f677ade994501057dd61f72423d565d73edfb14179409ff27782bb`, differs in `task_context` alone, the fix below.
- **`test_driver.py`** `495717c0a40aa13fc14cd4dd67ad36b00a706d8a9abeb8f96e834b9d88fabce2`, new: 39 checks on stand-ins for the tasks, test 4's stops and resume through the driver, the integration tests, the obligations carried under item 10, and the guard's tests that need the driver. No member is continued or evolved, no rigid family read, and no instrument call made. It drives `run_dev` and `run_registered`, the latter on a frozen temporary tree, rather than `main`, which only reads the block's SHA-256 and the jobs.
- **`test_constants.py`** `16c012a3c51b5c7bcc996aad58c71b82e823309217721b090f7bb510909c1da7` to `04385d965f9afa10065a75718a35fa7960b21ac47f216a76824bbee71c6ac4db`: the driver's literals on its lists, its job layout's under a list of its own, "the driver's job layout, which changes the order and the wall time alone".
- **`dev/dev_plumbing.py`** `58e1d6caac1651bd6975f0b39fb6bcbc17aa49a726019e73bd134aedb43aee7b` to `9e4cd6aec1373a622b863a499e6b9b14af02c025c21fb995d9badc66b598e7d9`, new, the plumbing pass below: as the smoke and the first pass ran it, kept in `dev/entry60_as_run/`, and as the second ran it, which records a stop among its claims and reports a rigid point whose task did not finish.
- **`DRIVER_PLAN.md`** `ce376e7ce9e2ae2c62e4fae424f4838f960d206dd343b824110199b3b47913e8` to `4fcc5bc1939485d1e6f945061d6f2506844e3f46eb3ad5b1b41d2188fe478b83`, its twelfth version: the driver as built under items 6 and 10, its tests, the plumbing pass and the timing run. Entry 59's version is kept in `dev/entry59_as_run/`.

**Console reads,** keeping no file here:
- at 10:02Z, M8.16.1's stored record of C1, `run/out/C1.json`: its keys, its point at `‖φ‖² = 0.5` and `N = 16`, and its pin among the loader's;
- at 10:04Z, this folder's manifest, 213 files; the full dry run's ceilings table, its members' charge ceilings at `R2`, `R4` and `R5` and `N` = 16, 24 and 32; and entry 27's floors, their rigid table at `N = 16` and their members' charges at `N = 12`;
- at 10:06Z, the instrument's real form of a complex vector, its real parts before its imaginary ones.

**Console runs,** keeping no file here:
- `test_driver.py` at 06:03Z, then a smoke of `run_dev` on stand-ins: every slot QUALIFIED but `R4`, whose reads were not complete. A console read of its temporary record at 06:03Z found P5 at `ε = 1` and `N = 24` unscored, its `N = 16` dependency scored after it. At 06:03Z again, with the scoring repeated until no read's score can be made: QUALIFIED in all five;
- `test_driver.py` as the tests: at 06:06Z, stopped by a `TypeError` after five checks, one failing: a read left out of the run left the common gates incomplete, since control 1 at every member was then owed in common. With control 1 at a member owed in its slot, and a failed one a common item as well, at 06:07Z: one check failed on a `KeyError` in the stops' reading after a common failure, which `score.stops` reports with every slot, and the next stopped on that run's missing gate record; a console run of the case at 06:08Z showed where. With the run's stop read first, 30 of 30 at 06:08Z. With the jobs, the registered path and the loaded modules: 34 of 35 at 06:12Z, `guard.frozen` called 42 times for 73 tasks, since the stand-ins took the tasks' places with their checks; with the checks in `call`, around every task, 34 of 35 at 06:15Z, the kick's seed refusal not reached, since its probe ran the stand-in; with the probe on the real task, 35 of 35 at 06:17Z;
- `test_constants.py` at 06:20Z: one failure, the driver's literals on no list; at 06:21Z, after their entries, no failure, exit 0. `test_imports.py` at 06:21Z: no failure, exit 0;
- after `read_state` was split from `read_member`: `test_constants.py` at 10:10Z twice, one failure, claim 3: five literals unlisted and three entries stale, since the read's two lines had moved to `read_state` and the order's line had changed; after the three entries moved, no failure, exit 0. `test_driver.py` at 10:11Z, 38 of 38. `test_imports.py` at 10:13Z, no failure, exit 0; and `test_guard.py`, 60 of 60;
- after the first plumbing pass's fix, below: `test_driver.py` at 10:21Z, 39 of 39; `test_constants.py` and `test_imports.py` at 10:23Z, each no failure, exit 0.

**The tests,** into `dev/runs/`, on the files as above:
- `20261201T103646Z/`, `test_driver.py`, its `test_driver.out` `193d3ff476c4f7a471d3aaf63f1acd995a4595c292c5dc48b20815cb4e15b363`: 39 of 39, exit 0;
- `20261201T103918Z/`, `test_constants.py`, its `test_constants.out` `eed36107b386637b34a143a603eb3d4759ed674c4657df9f42ebb765a696bc82`: its five claims pass and its six arms are red, no failure, exit 0;
- `20261201T103925Z/`, `test_imports.py`, its `test_imports.out` `31d173b5b5a222723e2a6f7b7e1abad85503a0dfcde07f6e3a8274dd4d8af622`: its three claims pass and its three arms are red, no failure, exit 0, the freeze's manifest on the copy 219 files, this folder's untracked development outputs among them (entry 55);
- `20261201T103932Z/`, `test_guard.py`, its `test_guard.out` `9b8d2109da9cb3c434a6ca3637ea4d72ee68ba0e146876cea662f5f4754343d8`: 60 of 60, exit 0.

**The runs,** into `dev/runs/`:
- `20261201T100813Z/`, `dev/dev_plumbing.py`, its `smoke.out` `0854e8f221071af06231537d5bc41aaa99e4723faf6e3a50a30612ae4d956f3a`, in its smoke mode, on the versions kept in `dev/entry60_as_run/`, `dev/dev_plumbing.py` `58e1d6caac1651bd6975f0b39fb6bcbc17aa49a726019e73bd134aedb43aee7b` and `driver.py` `a7e32ac913f677ade994501057dd61f72423d565d73edfb14179409ff27782bb`: two rigid reads alone over 5 time units, `R3` at `‖φ‖² = 0.5` and `N = 16` with the broken pair, and `R1` at 2 and `N = 24`, in 91 and 18 seconds, with no exception. Both frequencies admitted at every step, Krein + and definite; `R3`'s record held to C1's; the broken pair red. Over so short a run `R3`'s ratios were not eligible, a difference within ten floors of its finer read, and Verlet's read at `h₀` failed its admission, an eigenvalue 1.9 × 10⁻³ off the imaginary axis; `R1` at 24 had no `N = 16` score to depend on. Its `console.out` is its `smoke.out`, byte for byte.
- `20261201T101456Z/`, `dev/dev_plumbing.py`, the first plumbing pass, at four jobs, on the same two versions. It stopped at 10:20:07Z on a harness error in the rigid families' context, `KeyError: '16'`: `task_context` took the rigid cutoff's table from the floors, and `qcontrols.run_context` took it again, so the second lookup failed. The gate record was written, the common gates not passed; the verdict, marked a development run's, read every slot NOT QUALIFIED, the common gates not complete; and the record's 43 logged outputs stood at their SHA-256s. The script then stopped on a rigid point the stopped run had not logged, exit 1. Its console output, `console.out` `fcc245b77ca11d08a4073d2763dcc885f2014f2a4c99cad5865125076237c872`, stays out of the repository, since its traceback names local paths; its record's transcript, `record/driver.out` `47b9a99b3c6033714c0ba46f43713273153c034809b0f3b0d03525c25c144acf`, carries the stop. The stand-ins of the common gates' two reads had run; the slots had not begun.
- **The fix:** `task_context` passes the floors whole, as `qcontrols.run` does, and `test_driver.py` checks that it does. The plumbing script now records a stop among its claims, and reports a rigid point whose task did not finish rather than failing on it.
- `20261201T102359Z/`, `dev/dev_plumbing.py`, its `dev_plumbing.out` `fd142d011d2282fb63bed275302764357d0119b64d2bfd6c4c1ff81ac45a5bb8`, the second plumbing pass, at four jobs, with `driver.py` and `dev/dev_plumbing.py` as above, in 23.4 minutes of wall time. Its `console.out` `a8d55b13f82e0ded5ca7fe23dfaafcb5604896c116f30d937889155c15950db9` holds the driver's events and the controls' log, then the summary. It met every claim: no exception and no stop recorded; 341 outputs logged, each at its SHA-256 at the end; the gate record written, the common gates passed; the verdict marked a development run's; and 27 module files held in the script's own process at the end, each job's held before and after its task, 68 tasks in all.
  - **The contexts:** every control of the six passed, 25 in all. Control 5 took its twelve continuum runs from their tasks' outputs. Control 9's drift in `R3` at `h₀/32` passed on the allowance alone: 2.79 × 10⁻¹⁴, 1.82 floors, against an oscillation of 1.55 × 10⁻¹³, 10.1 floors, above the line of 10⁻² of it. That step is kept in control 9's item, the gate record and the verdict, with its slot, cutoff and step. The controls' rigid state is drawn from this run's seed, so it differs from entry 27's, where the same step stood at 1.06 floors.
  - **The arms:** the kick at half its factor, read by `qcontrols.c6`, left both frequencies outside `b + 2|e(h₀)|`: 3.676 and 3.747 against Theorem 3.7's 3.742 and 3.873, the unmutated read 3.74173 and 3.87318. The broken pair and the flipped form in the gates are the stand-ins' own, planted red.
  - **The stand-ins:** the 41 reads, each in its form, each item passing, step 1's naming it a stand-in. The verdict, marked a development run's, reads QUALIFIED in all five slots, which on stand-ins qualifies nothing.
  - **The record:** `record/driver.out` `758f523b4cd9c5991b8dc719121a207114d5992d94eee6c309576e78769086ea`, `record/GATE.json` `dbb919c95fb66bf105c0843ed3bf674488cf216b21bceefc17062af07f90f508` and `record/VERDICT.json` `41e7a85497bf643b1dcb30a34b16a2a70519c3ede7279903c82507291c5cb27a`, with the log, `record/RUNLOG.json`, holding every output's SHA-256.

**The rigid families through the driver's read,** `rigid_readings.json` `3c33f7d676fcad5cbe3dd580004828229dd9d29e3d6cd4a75d6e5b77556c8920`, in `R1` and `R3` at `‖φ‖²` = 0.5 and 2, at `N = 16` with the ladder and at 24 at `h₀`, over 30 time units, their directions on `E₀` and their circle 1.5 times the larger frequency, as entry 5 read them. Each point was scored by `score.score_point` against Theorem 3.7's two values on `E₀`, `b` a thousandth of each, each `N = 24` point against its `N = 16` point's score.
- **At `N = 16`:** both frequencies admitted at every step, Krein + and definite; at `h₀` within 2.3 × 10⁻⁵ to 3.8 × 10⁻⁴ relative, at `h₀/32` within 2.2 × 10⁻⁸ to 3.7 × 10⁻⁷; the ratios of successive differences 4.0001 to 4.0006, every one eligible. Every score passes, its errors at `h₀/32` 1.3 × 10⁻⁷ to 1.8 × 10⁻⁶ against bounds of 3.7 × 10⁻³ to 6.6 × 10⁻³.
- **At `N = 24`,** at `h₀`: within 9.6 × 10⁻⁶ to 1.25 × 10⁻⁴ relative, Krein + and definite. Every score passes, its errors 5.6 × 10⁻⁵ to 6.1 × 10⁻⁴ against bounds of 3.9 × 10⁻³ to 7.7 × 10⁻³.
- **In `R3`** the instrument's record held to M8.16.1's stored record of C1 at all four points, within 10⁻¹⁰, its `λ` and every group.
- **Beside the reads:** the largest floor 2.5 × 10⁻³ of its `b`; control 1 at the points and the runs' snapshots at most 4.9 × 10⁻¹⁵; control 7's drift at most 2.6 × 10⁻¹⁴; the runs' energy errors at most 1.1 × 10⁻⁶; the directions' shares in the target eigenspaces 0.834 to 0.999. Verlet's cross-check at `h₀`, at `N = 16`, admitted at every point, within 8.1 × 10⁻⁴ to 2.6 × 10⁻³ relative, reported and unscored.
- **The two arms at development points,** each red: the broken pair in `R3` at 2, its admission failing; the flipped form in `R1` at 0.5, (R3) refusing it at both groups.
- **Against entry 5,** at the same points and steps: each error between 0.98 and 1.20 times entry 5's. The draws differ, and the driver sets `h₀` from the largest energy of the runs' starting states.

These are development readings at the split's points, for one last update of the terms' known outcomes before the request for the go (the answer of 2026-12-01).

**What they read and evolved:** no member was continued or evolved, stand-ins taking the members' places. The two passes evolved the development multi-level states at `N` = 8 and 12 and the controls' rigid states at `‖φ‖² = 0.5` and `N = 16`, and with the smoke, the rigid families above, all from development seed 7301818. They read the seven stored records, which the stand-ins take their form from, M8.16.1's stored record of C1, entry 27's floors and the full dry run's ceilings. The tests read the seven stored records, M8.16.1's `run/FROZEN.json`, `run/seeds.py` and instrument, and the full dry run's floors, write `FROZEN.json` only on temporary trees, and evolve nothing, with development seeds 7301313 to 7301717. No registered seed was drawn.

## 61. The timing run at four jobs at once, and the cost's wall time on it (2026-12-01T11:11:28Z)

**A first start,** `20261201T104810Z/`, at 10:48Z, on the script as first written, rebuilt as it ran and kept, `dev/entry61_as_run/dev_timing_jobs.py` `5bfa7f47eb0cf6d0fa102b1b2fdba9fd7b545b2c594047279cb541ea0ef8e56c`, was stopped at 10:49Z before any measurement ended: its line of the machine's other load named every busy process, applications among them, which a public log should not. Its console output, `console.out` `94671aeaa7bce7da1817edb77748d4849b0634badf6a58608a3f418ffcf77e03`, stays out of the repository. The script now names system processes alone and sums the rest.

**Under DRIVER_PLAN.md's cost,** whose wall times took a job's time at four jobs to be its time alone (entry 30). **`dev/dev_timing_jobs.py`** `d00f0b86f297fbf274ad981bec560e7597e5c2c1f45af622f94a879e718c8683`, new, development seed 7301919, ran into `dev/runs/`: `20261201T105002Z/`, `dev/dev_timing_jobs.py`, its `dev_timing_jobs.out` `8bda2ff7dd67dcd694fe2900fe101b2e8ca8689c10bc6acb2801e51c34c1528d`, with `dev_timing_jobs.json` `befe00a9f40406d79deea580c5ce9c7b8ce339116ec72dff845d8f375bf54581` and its `console.out` `8bda2ff7dd67dcd694fe2900fe101b2e8ca8689c10bc6acb2801e51c34c1528d`, on mains power with Low Power Mode off, as `pmset` read them at its start and end. The machine's other load, as `ps` read it: at the start, Spotlight's indexer, `mds_stores`, at 48 per cent of a core, the media analysis daemon, `mediaanalysisd`, at 82, and other processes at 46 together; at the end, those two at 50 and 92, three more system processes at 14 to 38, and the others at 13. Its `console.out` is its `dev_timing_jobs.out`, byte for byte. On the prototype's `controls.py`, read only, each job measured as entry 30's `dev_timing.py` measured: the step of the splitting with the FFT cubic, in chunks of 20 steps, and the diagnostics call, five after each chunk, on a development multi-level state at the design's § 5 step, continuously for 90 seconds alone and 300 together, each job a single-thread process.
- **`R2`, `R3`, `R4` and `R5` at `N = 24`,** each alone, then the four at once, one job each: a job's step took 1.27 to 1.31 times its time alone, and a diagnostics call 1.17 to 1.31: per step, `R2` 37.27 ms alone and 48.54 together, `R3` 56.65 and 74.41, `R4` 57.25 and 74.99, `R5` 77.23 and 98.15.
- **`R4` at `N = 16`,** alone, then four jobs of it at once: 1.10 to 1.12 for a step and 1.13 to 1.15 for a diagnostics call, 6.46 ms per step alone and 7.13 to 7.22 together.
- **Over the 300 seconds together,** the steps' first and last thirds: at `N = 24` each job's step slowed by 4 to 7 per cent from the first third to the last, `R4`'s from 1.23 to 1.32 times its time alone; at `N = 16`, by at most 2 per cent. `R4` at `N = 24`, alone again at the end, took 1.00 of its first time alone, so the machine's other load held between.

**The cost on it** (INFERRED): most of the registered run's work is at `N = 24`, where the factor is about 1.3 and still rose over five minutes; at `N = 16` it is about 1.1. As built, the driver spreads control 5's continuum runs over the jobs, and the slots wait for the gate record. On entry 30's per-step times, the gates then take about 30 hours of wall time, the longest continuum run, `R3`'s at `h₀/32` and `N = 24`, about 26 core-hours, with control 6 at that cutoff after it, and the slots about 68 hours after them: about 98 hours at a job's time alone. At about 1.3, some 125 hours, a little over five days. A job's time over hours of sustained load is not measured.

**What it read and evolved:** development multi-level states in `R2` to `R5`, from development seed 7301919. No member or rigid family was continued or evolved, and no registered seed was drawn.

## 62. Entries 60 and 61's review packet: the files it carries, traced, and its check from an unpacked copy (2026-12-01T11:13:45Z)

**The trace,** from 10:37Z to 10:42Z, keeping no file here: `test_constants.py`, `test_imports.py`, `test_guard.py` and `test_driver.py`, and `dev/dev_plumbing.py` in its smoke mode with its outputs in a temporary folder, ran under an audit hook listing every file they open.
- Tests 5 and 6 and the guard's tests gave their formal runs' outputs, byte for byte. `test_driver.py` gave its formal run's but for one line, which names the time a planted stop was recorded. The smoke read as entry 60's smoke, and evolved the rigid families at its two development points again, from development seed 7301818.
- They open 279 files, and the passes read entry 27's floors besides: 280 in all. The packet carries the 201 of them the repository holds or this piece adds, with the new and changed files, the kept versions, the log and every run folder entries 60 and 61 name, in the repository's layout, and leaves out the prototype's 79 untracked development outputs and the two console outputs entries 60 and 61 keep out.

**The check,** which reads files only, on this checkout: at 10:53Z its checks of the code alone, which failed twice on errors of the check's own, reading the job context's `'dev'` key as the phase and a keyword for its value, then passed; at 11:11Z, whole, 6 of 14, its test of the rigid scores looking for words entry 60 does not use; held to entry 60's own words, 14 of 14 at 11:12Z, twice, the second its saved output.

**The packet,** unpacked into a folder outside this checkout at 11:12Z, keeping no file here: its check, 14 of 14, its output byte for byte the one the packet carries.

No member was continued or evolved, and no registered seed was drawn.

## 63. Entries 60 to 62's review: its runs elsewhere, two readings of the terms, and what it found taken here (2026-12-01T14:59:43Z)

**Runs outside this session.** From entries 60 to 62's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 14 of 14 each time, its eight arms each refused, one output byte for byte the packet's;
- `test_constants.py` once: its output byte for byte entry 60's;
- `test_imports.py` once: entry 60's but for its manifest's count, 141 files for 219;
- `test_driver.py`, begun once and stopped by the machine's time limit after its first twelve checks, each passing;
- on the packet's stand-ins, with development seeds alone:
  - a run interrupted right after the save that held a failed control 4 at the common gates, before its stop was recorded: the resume was accepted and started another context, though its verdict at the end was NOT QUALIFIED;
  - a run with every read passing, interrupted after its last read's save and before that read's score: the resume left 39 of 41 reads scored and gave `R4` NOT QUALIFIED, its reads not complete;
  - the harness error at C3, `ε = 1`, `N = 16`, after the common gates passed: QUALIFIED in `R1` and `R3`;
  - a finished run started again: refused, `VERDICT.json` written once;
  - a development read with `member.member_state` replaced by a sentinel that refuses: the sentinel reached, before any continuation;
- the obligations and references recomputed: 16 common, 33 in `R2`, 121 in `R4` and 25 in `R5`, 195 in all, and every read's reference built before the first task;
- `driver.read_cost` at the 41 reads: the largest estimates 15.69 GB, C2a in `R5` at `ε = 2` and `N = 32`, then P5 and C3R there at 15.40 and 12.44;
- in a temporary folder of the unpacked packet: a module compiled, its source changed at the same size and time, imported under `python3 -I -B`: the stale cache ran, and `check_loaded` accepted it; the probe and its cache then removed;
- read-only: the archive's SHA-256; `old/` against `main` at `5fdebb4f`; the SHA-256s of entries 60 and 61; the second plumbing pass's 341 logged outputs, and `test_driver.py`'s output, at their SHA-256s; `dev/entry60_as_run/driver.py` against `driver.py`, differing in `task_context`'s call alone; and the code.

Neither the whole of `test_driver.py`, the plumbing pass nor the timing run was rerun elsewhere. None evolved a member or a rigid family, no registered seed was drawn, and no freeze was written but on temporary trees.

**What the review found, taken here:**
- **The freeze in every job.** Each job held the freeze it found on disk, which a `FROZEN.json` rewritten and re-pinned between tasks would pass, and a resume compared the log's manifest but not its block. Each job now holds the tree, `FROZEN.json` and both pins to the published block the run started on, and to the manifest its log records, at its start and again at its end, before its outputs are taken (`held_freeze`); a resume compares the log's block as well.
- **A failed common item and its stop** were two saves, so an interruption between them let a resume run past the failure. The stops are now put into the log before the save that holds the items that show them, a score's as well, and a start reads them from the items as well as the log.
- **A resume with nothing left to run** concluded before scoring the reads done and not scored. Each round of the scheduler now scores them before it starts a task, and the verdict lists any read never scored, with why.
- **A harness stop** left `R1` and `R3` QUALIFIED, since the scorer did not see it. At a harness stop every slot is NOT QUALIFIED, as the terms give a stop of the whole run, the error its own outcome with its task.
- **A registered start on a record without its log** was taken for a fresh one. It is refused unless `record/` holds only what a first start leaves before its first save.
- **A finished run started again** was refused on its verdict. It now returns the verdict as recorded and writes nothing. A run stopped, or with its verdict written, is finalized with no task run, and the transcript is the log's events, every start's.
- **The read saved no normalized direction,** which THE READ's step 3 asks for. `fixed.json` now holds each, before any evolution. Verlet's runs' diagnostics were computed and dropped; they are kept (the reading below).
- **A value of control 1 or control 7 that is not a number** could vanish in a maximum. Each value is held finite and nonnegative before the largest is taken, and one that is not fails its control, its place named. Control 1 at the point is read first, and where it fails, nothing is evolved.
- **A development run given no stand-in** reached `member.member_state`. It is refused before it, and a development seed is held against a freeze where one exists.
- **A stale compiled cache** ran in its source's place under `-B`, while `check_loaded` hashed the source. The driver now points `sys.pycache_prefix` at an empty folder before this repository's first import, so every module runs from its source, and `check_loaded` refuses a cache beside a loaded source or at its `__cached__`.
- **Four jobs were a default, not a limit.** `run_registered` refuses any count but one to four, an int as given, the terms' run format.
- **The memory budget** held a read beside others, but no other task beside a read, and no task alone. It now holds every task, and one estimated beyond the budget alone is refused before any task starts. It is an estimate, not a measured bound.
- **A task out of memory or disk,** which the layout can cause, was a harness error. It is now an interruption, which a resume takes up again.
- **For the request for the go:** control 1 at a member, owed in its slot, scopes a common gate's obligation by slot, so it goes to the maintainer with the admission's two readings; and entry 61's 98 to 125 hours overtake the terms' COMPUTE, about 93, for the same last update of the terms.

**Two readings of the terms, adopted on 2026-12-01,** which go to the maintainer with the admission's two:
- **Verlet's runs under controls 1 and 7.** Control 1 is owed "at three snapshots of every run of every member", control 7 "along every member's runs", and Verlet's cross-check "is reported and stops nothing". The reading: control 1 checks the FFT cubic at the states a run reaches, so Verlet's three snapshots join control 1 at the member, a common gate. Verlet's frequencies, its charges' drift and its energy errors are reported with its cross-check, unscored, since only a failure by the splitting stops a slot.
- **The kick's read incomplete.** The kick's named check is "some frequency outside `b_g + 2|e_g(h₀)|`"; the broken pair's names its admission's failure as well, and the kick's does not. The reading: a kick read that does not read every exact frequency does not reach that check, so the arm is not red; its item fails, and the run stops as at an arm left green.

**Not repeated:** the plumbing pass and the timing run. The changes are to the driver's orchestration, which the tests drive on stand-ins, and to `read_state`'s record and reductions, which a test drives on fakes of `member.py`'s calls; the read's numbers are unchanged.

**Kept before the changes,** since they change files entry 60 names, each at the SHA-256 entry 60 gives it, the versions entry 62's packet carried: `driver.py`, `test_driver.py`, `test_constants.py` and `DRIVER_PLAN.md`, in `dev/entry62_as_run/`.

**The changes:**
- **`driver.py`** `b3117bb693304efb5522c8991b23e749cbc8083cb2a2cdcc70b567dbe1ba95d3` to `3e82c76a451c951503377c74e4c202b15e4374e7dc57d07f278f009a5eef4a2e`, each finding in the function its place names: `held_freeze`, which `job_start` and `job_end` call, and the job context's block and manifest; `Run.open`, with the record's states and its refusal of a record without its log, and `drive`, which takes them; `read_stops`, which no longer saves, and the saves of `complete_task`, `score_task` and `gate_step` that carry its stops; `execute`, which refuses a start past a recorded stop and a task beyond the budget alone, scores first in each round (`score_ready`), and holds every task to the budget; `conclude`, with the harness verdict, the reads never scored (`unscored_reads`) and the transcript from the log; `read_state`, with the saved directions, control 1 first, Verlet's hooks and `worst_of`, and `charge_changes` in `charge_drift`'s place; `kick_judgment`; `task_read`'s refusal and `dev_seed`; `require_jobs`; `exhausted`; and `stale_caches` with the cache folder. `BrokenProcessPool` is imported by name, since Python loads `concurrent.futures.process` only once a pool is made, and a poll before one failed on the name (below).
- **`test_driver.py`** `495717c0a40aa13fc14cd4dd67ad36b00a706d8a9abeb8f96e834b9d88fabce2` to `eb77ac7131208ff8845f293adf9dc3cb96b7475f9d7eb9ee3a85fb4fe69a3139`: 30 checks more, 69 in all, each boundary above driven, as DRIVER_PLAN.md's tests list them, and `read_state` on fakes of `member.py`'s calls; the harness test reads all five slots, and a start on its stopped run writes nothing.
- **`test_constants.py`** `04385d965f9afa10065a75718a35fa7960b21ac47f216a76824bbee71c6ac4db` to `4eb3803a4a771c6adc5e409da558a5c12e7929a7218bd764fdd882636ff2c9c4`: the budget's reason, the running tasks by their estimates.
- **`DRIVER_PLAN.md`** `4fcc5bc1939485d1e6f945061d6f2506844e3f46eb3ad5b1b41d2188fe478b83` to `0340f0fa6469ad4aac564ac268d047016f4903cf49920216bba784782df3ef35`, its thirteenth version: the two readings under items 2 and 6, and control 1 at a member owed in its slot among what goes to the maintainer; item 10's notes as built; the tests; the cost, against the terms' COMPUTE, with the budget an estimate; the plumbing pass not repeated; and the next review.
- **`README.md`:** the driver's and its tests' lines, and `dev/entry62_as_run/`. **The tracker's `README.md`:** its line on the request for the go names the code's readings of the terms.

**Console runs,** keeping no file here:
- at 14:36Z, `test_constants.py`, on the driver as first changed: no failure, exit 0;
- at 14:42Z, `test_driver.py`: 43 checks passed and one failed, the test's own, which took another read's control 7 item for the planted one; then it stopped on an `AttributeError` in `Jobs.poll`, called before any pool was made. The driver now imports `BrokenProcessPool` by name, and the test selects the planted read;
- at 14:45Z, `test_driver.py`: 69 of 69, in 4.9 minutes;
- at 14:49Z, while it ran, the imports a job makes, once each way: 1.35 seconds from their sources, as the cache folder makes them, against 0.53 from caches, about 0.8 seconds more for each of the registered run's tasks.

**The tests,** into `dev/runs/`, on the files as above:
- `20261201T145059Z/`, `test_driver.py`, its `test_driver.out` `d85d85bdbb62d23bcee09110e01f36a1d2718bf4b3fb83ee4fe701fa901e9f47`: 69 of 69, exit 0;
- `20261201T145550Z/`, `test_constants.py`, its `test_constants.out` `efb49232fe61facc821e5395d25483ab797aaf1e885052c5bef214ea23111ab1`: its five claims pass and its six arms are red, no failure, exit 0;
- `20261201T145603Z/`, `test_imports.py`, its `test_imports.out` `9ccfb9fffb61adb3edabff0e8abe00822cac24a9af99ff8bbd16c29ca85adf63`: its three claims pass and its three arms are red, no failure, exit 0, the freeze's manifest on the copy 224 files, entry 60's 219 with entry 61's kept script and the four kept here;
- `20261201T145614Z/`, `test_guard.py`, its `test_guard.out` `5175d884da83b202018138e07027e7f562a3ecb7c4ea695e7224ad26aae43876`: 60 of 60, exit 0.

**What they read and evolved:** as entry 60's tests: the seven stored records, M8.16.1's `run/FROZEN.json`, `run/seeds.py` and instrument, and the full dry run's floors. They write `FROZEN.json` only on temporary trees, run a module of their own in a temporary folder, and evolve nothing, with the development seeds entry 60 names. No member is continued or evolved, no rigid family read, and no registered seed was drawn.

## 64. Entry 63's review packet: the files it carries, traced, and its check from an unpacked copy (2026-12-01T15:08:56Z)

**The trace,** from 15:00Z to 15:07Z, keeping no file here: `test_constants.py`, `test_imports.py`, `test_guard.py` and `test_driver.py` ran under an audit hook listing every file they open.
- Tests 5 and 6 and the guard's tests gave their formal runs' outputs, byte for byte. `test_driver.py` gave its formal run's but for three lines: two name the time a stop was recorded, and one counts the tasks its two spawned jobs started beside another, 37 here and 41 in the formal run, which turns on which job finishes first.
- They open 283 files. The packet carries the 204 of them the repository holds or this piece adds, with the two `README.md` files and entry 63's four outputs, 210 in the repository's layout, and leaves out the prototype's 79 untracked development outputs. The plumbing pass's and the timing run's folders, which entry 62's packet carried, are not carried again.

**The check,** which reads files only, on this checkout: at 14:59Z, 14 of 14, its seven arms each red on its own check alone; at 15:07Z again, its saved output.

**The packet,** unpacked into a folder outside this checkout at 15:08Z, keeping no file here: its check, 14 of 14, its output byte for byte the one the packet carries.

No member was continued or evolved, and no registered seed was drawn.

## 65. Entries 63 and 64's review: its runs elsewhere, a freeze that changes in a job, and what it found taken here (2026-12-01T15:54:34Z)

**Runs outside this session.** From entries 63 and 64's review packet, on other machines, as reported to this session. Their outputs are not in this folder:
- the packet's check, twice: 14 of 14 each time, its seven arms each refused, one output byte for byte the packet's; and once with `--help`, which stopped on its two required arguments before any check ran;
- `test_constants.py` once: its output byte for byte entry 63's;
- `test_imports.py` once: entry 63's but for its manifest's count, 145 files for 224, the prototype's 79 untracked outputs the packet leaves out;
- of `test_driver.py`'s functions, `test_stop_commit`, `test_score_resume`, `test_finalize` and `test_harness`: 11 of 11; `test_read_state`: 5 of 5; and `test_caches`: 2 of 2;
- on `test_driver.py`'s fakes of `member.py`'s calls, two probes: a run that finished with a value of control 1 at 10⁻⁸ before another in the same call crossed `C̄`, after which control 1 read 10⁻¹⁵, the failure lost; and a charge that was not a number at a first step before a later step crossed `C̄`, after which control 7 read nothing;
- read-only: the archive's SHA-256; `old/` against the first packet's files with entry 62 added; `dev/entry62_as_run/` against the first packet's files; the files changed since; entry 63's SHA-256s; the archived outputs of `test_driver.py` and `test_guard.py` at their SHA-256s; and the code, the terms, the plan and entry 63.

Neither the whole of `test_driver.py` or `test_guard.py`, the plumbing pass nor the timing run was rerun elsewhere. None evolved a member or a rigid family, and no registered seed was drawn.

**What the review found, taken here:**
- **A run past `C̄` lost what had been measured before it.** `member.pair_runs` leaves each finished run's hooks as it goes, and `read_state`, at `C̄`, broke off before reading them. A failing value of control 1 on a finished run could vanish, and with it a common gate's stop, the point failing in its slot alone; and control 7's values from earlier steps were cleared. Now every finished run's values of controls 1 and 7 are kept, at `C̄` too, each record marked complete or not (`control_item`): a failure among them stands, control 1's a common gate's, and a control that did not fail, its runs not all finished, is not asked, so it is no pass. Verlet past `C̄` leaves control 1's coverage whole, the splitting's runs being finished, and is reported.
- **Control 7's reduction** now goes as it reads, keeping the largest change and the places of any that are not a number (`charge_changes`, `merged`), where it held a labelled list of every observation's changes. On the driver's own cost estimate that list reached about 0.87 GB at P5 at `N = 16` and `ε = 1`, which the memory budget does not count. The runs' starting states are named once, for `H(0)` and the charges' norms alike, as `pair_runs` builds them, so that the runs of a step cut short at `C̄` are normalized as the others.
- **A freeze that no longer holds in a job,** the question entry 63's packet put: the review answered it two ways, a harness stop or an interruption; decided on 2026-12-01, an interruption. The job returns a marker rather than raise, since an exception class of the driver's own, raised in a spawned job of the registered run, would come back as `__mp_main__`'s, which the run could not unpickle. The run logs the event, takes none of the task's outputs, and is interrupted. Nothing computed under a changed tree is taken, every resume holds the whole freeze again, and the tasks are deterministic in the seed, so a rerun cannot change an outcome. The registered run is to run in a clone of its own, never the working checkout.
- **The interpreter's flags:** the registered run refuses an interpreter without `-I` and `-B` (`require_flags`). Without `-B`, Python writes each cache into the empty prefix folder, which `check_loaded` then refuses, naming a path outside the repository; without `-I`, `PYTHONPATH` or the user's site can put a module ahead of numpy, where `check_loaded` does not look.
- **The Verlet reading's wording,** in the plan: a failure of control 1 at Verlet's snapshots stops the whole run, though the cross-check itself stops nothing, the consequence the maintainer rules on.
- **A smoke of the read** on real rigid states, since `read_state` had met only fakes since its change: below.

**Kept before the changes,** since they change files entry 63 names, each at the SHA-256 entry 63 gives it, in `dev/entry63_as_run/`: `DRIVER_PLAN.md`; and `driver.py`, `test_driver.py` and `test_constants.py`, which had been changed here before they were kept, restored byte for byte from entry 64's packet.

**The changes:**
- **`driver.py`** `3e82c76a451c951503377c74e4c202b15e4374e7dc57d07f278f009a5eef4a2e` to `efaf83c93bc7a64ff4e9d0d8f62c692c49a9409a95f2415743b02f7292d26548`: `read_state`, the runs' starting states and every finished run's values at `C̄`; `charge_changes` reduced as it reads, and `merged`; `control_item`, which `read_items` now asks of both controls; `call`, its marker; `execute`, the interruption it gives; `require_flags`, which `run_registered` calls after `require_debug`; and the docstrings.
- **`test_driver.py`** `eb77ac7131208ff8845f293adf9dc3cb96b7475f9d7eb9ee3a85fb4fe69a3139` to `86e44f1402a48812712dec72040e0a05bfcfd359f6bb5017d785150a54660a9d`: 6 checks more, 75 in all. The fakes cross `C̄` partway through a step, and give a failing value of control 1 or a charge that is not a number at a run of their choosing: a run that finished before a later one crossed, its failing value a common gate's; an earlier step's charge kept beside a later step's `C̄`; the same with every value passing, neither control asked; and Verlet past `C̄`, stopping nothing. A source changed during a task now interrupts the run, and on the restored tree a resume runs the task again and qualifies; a job whose freeze no longer holds returns the marker; and the interpreter's flags are held.
- **`test_constants.py`** `4eb3803a4a771c6adc5e409da558a5c12e7929a7218bd764fdd882636ff2c9c4` to `803a4a2c37c3cf952b171f0b07eba100b791093788b9fcd7fe84598a39332595`: the imaginary unit's anchor, the line of the runs' starting states.
- **`DRIVER_PLAN.md`** `0340f0fa6469ad4aac564ac268d047016f4903cf49920216bba784782df3ef35` to `3b2151de613d6d7c93fb2d4fcac657ac00d65f27124dab6b7aa82f5fe3241839`, its fourteenth version: the Verlet reading's wording; controls 1 and 7 at `C̄`; the freeze in every job, its interruption, the interpreter's flags and the clone the run is to run in; the tests; and the next review, a focused patch.
- **`README.md`:** `dev/entry63_as_run/`.

**Console runs,** keeping no file here:
- at 15:42Z, `test_constants.py`, its anchor moved: no failure, exit 0;
- at 15:44Z, `test_driver.py`: 75 of 75, in 3.0 minutes;
- at 15:48Z, the size of control 7's labelled list at the 41 reads, from `driver.read_cost`'s observations and six charges each: about 0.87 GB at P5 at `N = 16` and `ε = 1`, 0.70 at C3R in `R4` there, 0.62 at C2a in `R5`, 176 bytes a value, an upper estimate, since the step bound is a lower one.

**The tests,** into `dev/runs/`, on the files as above:
- `20261201T154725Z/`, `test_driver.py`, its `test_driver.out` `47da9afcb62f9f5a45488eb6d3cd0c25481ce4594c38dc8f8cda996afe282636`: 75 of 75, exit 0;
- `20261201T155027Z/`, `test_constants.py`, its `test_constants.out` `7e570fffeed191fb1cb2837e3221869c3fcf35eabe45ebcda0875b14a405abbc`: its five claims pass and its six arms are red, no failure, exit 0, its output entry 63's but for the moved anchor's line;
- `20261201T155034Z/`, `test_imports.py`, its `test_imports.out` `2e483ea4e5f9dde24fe6d35a518bf35af57232cf5932537df848675d521b46f9`: its three claims pass and its three arms are red, no failure, exit 0, the freeze's manifest on the copy 228 files, entry 63's 224 with the four kept here;
- `20261201T155040Z/`, `test_guard.py`, its `test_guard.out` `c1e83df675fa72c2fb5a411ddd432d20a14d6ed4d67541732c9b27dc3943d16a`: 60 of 60, exit 0.

**The smoke,** into `dev/runs/`: `20261201T155147Z/`, `dev/dev_plumbing.py`, its `smoke.out` `c1f9112d2aeaa22771ee5982c9d73c001c9be19eb46d5fd6fbf37d42aa4a37f5`, in its smoke mode, `dev/dev_plumbing.py` `9e4cd6aec1373a622b863a499e6b9b14af02c025c21fb995d9badc66b598e7d9` as entry 60 gives it and `driver.py` as above, development seed 7301818: two rigid reads alone over 5 time units, `R3` at `‖φ‖² = 0.5` and `N = 16` with the broken pair, and `R1` at 2 and `N = 24`, in 90 and 18 seconds, with no exception. Its output is entry 60's smoke's but for one line, the first read's time, 90 seconds for 91: every reading the same. Its record holds what this version adds: in `R3`, both normalized directions in `fixed.json`, 42 coefficients each as [real, imaginary], control 1's 61 values with their places, Verlet's 12 among them, and Verlet's charges' drift and energy errors reported beside its failed admission; in `R1`, its one direction, 94 coefficients. Its `console.out` is its `smoke.out`, byte for byte.

**What they read and evolved:** the tests as entry 63's. The smoke evolved the rigid families at its two development points again, as entry 60's smoke did, and read M8.16.1's stored record of C1. No member was continued or evolved, and no registered seed was drawn.

## 66. Entry 65's patch: its diffs from entry 63's versions, checked on the second packet (2026-12-01T15:57:03Z)

**The patch,** `PATCH_v3.md`, one file, built from this checkout at 15:56Z: the changes and their regressions; every changed file and new output by SHA-256; the six files' diffs from entry 63's versions, which entry 64's packet carries; `test_driver.py`'s output and the smoke's in full; and the other three tests' outputs as their diffs from entry 63's.

**Checked,** on copies of entry 64's packet unpacked outside this checkout, keeping no file here: at 15:56Z, each of the six diffs applied without fuzz or offset and each output's diff applied to entry 63's output, every result at the SHA-256 the patch gives, with the two outputs given in full: 11 of 11. Two earlier builds, at 15:55Z and 15:56Z, were checked the same way and replaced before any went out: the first gave the three tests' outputs by their claims and last lines, the second counted its new checks loosely.

No member was continued or evolved, and no registered seed was drawn.

## 67. Entry 66's patch review: its runs elsewhere, two wordings taken, and the driver closed (2026-12-01T16:13:42Z)

**Runs outside this session.** From entry 66's patch, on other machines, as reported to this session. Their outputs are not in this folder:
- the six changed files rebuilt from entry 64's packet by the patch's diffs, twice, each applied without fuzz and each at the SHA-256 the patch gives; the two outputs it gives in full at theirs; and the other three rebuilt from entry 63's outputs by their diffs, each at its SHA-256;
- of `test_driver.py`'s functions, `test_read_state`: 9 of 9; and `test_held_freeze`, stopped by the machine's time limit after its first two checks, each passing;
- `driver.require_flags` probed: refused without `-I`, refused without `-B`, taken with both;
- under `python3 -I -B` on Python 3.13, `subprocess._args_from_interpreter_flags()` read: `['-B', '-I']`, so the spawned jobs inherit both flags;
- read-only: the runs' starting states against `member.pair_runs`, in their order, scale, positions and velocities; the smoke's output against entry 60's, one line apart; test 6's count, 224 files and the four kept; the changed text, for dashes and the names it must not carry; and the code.

Neither the whole of `test_driver.py` or `test_guard.py` nor the smoke was rerun elsewhere, and `dev/entry63_as_run/`, which the patch does not carry, was taken as entry 65 states it. None evolved a member or a rigid family, and no registered seed was drawn.

**What the review found, taken here:**
- **The Verlet reading** now says, in the text the maintainer rules on, what the plan said only in its notes on the driver: a Verlet run cut short at `C̄` leaves no snapshot, so control 1 holds Verlet's finished runs alone, and the cross-check is reported.
- **Entry 65 said more than a seed gives:** "the tasks are deterministic in the seed, so a rerun cannot change an outcome". A fixed seed fixes the run's draws and choices, not its floating-point results bit for bit in every execution: a resumed task uses the same frozen inputs and seed, with no new draw or numerical choice. The plan says so now.
- **The interruption policy,** a freeze that no longer holds in a job, goes to the maintainer with the readings, as the review advised.

**Kept before the change,** since it changes a file entry 65 names, at the SHA-256 entry 65 gives it: `DRIVER_PLAN.md`, in `dev/entry65_as_run/`.

**The changes:**
- **`DRIVER_PLAN.md`** `3b2151de613d6d7c93fb2d4fcac657ac00d65f27124dab6b7aa82f5fe3241839` to `015d3fe405ceb48645aea983796c5054304c9b723c9bf18ef4a15fe8e12be70b`, its fifteenth version: the two wordings and the disclosure above, and its title.
- **`README.md`:** `dev/entry65_as_run/`.

Nothing was run here, and nothing was evolved. No code changed, so the tests' runs of entry 65 stand.

**The driver, closed.** Both reviews of entry 66's patch are GO, their two wordings taken above, so DRIVER_PLAN.md's items 6 and 10, the driver's tests and tests 5 and 6 are closed, and with them the build's four pieces. Before the freeze come the request for the go, with the terms' last update of their known outcomes, the development pass's rigid readings and the cost among them, and the five readings and the interruption policy for the maintainer; then test 1's rerun, the pin and the go.

## 68. The terms sent for the go, copied in and beside the driver, the request's review, and the folder made clean for the pin (2026-12-01T17:58:50Z)

**The terms' last update before the go,** sent to OpenWave with the request for the go: `m8_20_task_details.md` `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, 7,999 words by the filing's count, the filed text's 7,998. Under the answer of 2026-11-22, which has every development run disclosed before the freeze, it names entries 46 to 65 as known outcomes: test 2 on synthetic systems; the driver's two development passes, the first stopped on a harness error at its rigid context, the second passing every control and every rigid score, with the kick and both rigid arms red; and the three smokes of entries 60, 62 and 65, which scored nothing complete. It names the choices made knowing them, gives COMPUTE with entry 61's four jobs at once, cites this log, entries 1 to 67, at `3348af02`, and takes the room the cap needs from asides, two explanations and filing-time text. The sections that carry the rules are the filed text's, byte for byte.

**The request's review, runs outside this session.** From two review files of the update and the request, on other machines, as reported to this session. Their outputs are not in this folder:
- of the first: the update rebuilt from its fourteen changes on the filed text without fuzz, at the SHA-256 of the text sent then, `2d530020…`, its words counted two ways; entry 34 reopened from an earlier packet; the reviewed floors' and ceilings' SHA-256s recomputed and the 95 ceilings counted, each 10⁻¹⁰; the 41 durations recomputed from M8.16.1's stored records by a script written for the review, each as `write_guard.members` gives it; and the excerpts and the filed copy checked at `3348af02`;
- of the second: the two copies of the file compared; the update rebuilt again with its three changed parts, at `ea42bab2…`, and its words counted; the ten sections that carry the rules compared with the filed text; the 21 figures of the request's check found in the entries they cite; the 41 durations compared row by row; `ceilings.json` and the third smoke's `R3` record hashed, and control 1's 61 values there parsed, Verlet's twelve at most 3.644 × 10⁻¹⁵ against the line of 10⁻¹¹; and, read only, the check's source, `readcore.mirror` and the request's text.

The request's check, which reads files outside this folder, was not rerun elsewhere. None of these runs evolved a member or a rigid family, and no registered seed was drawn.

**What the review found, taken in the request:** the known outcomes count two passes and three smokes, each run's outcome told apart; the dry run's floors are described as entry 34 corrected them; reading 2 says what `readcore.mirror` does, a one-to-one matching at the least largest distance; the request's last line asks for every correction in review, not at merge, so that the text that merges is the text pinned and tested; and the order is this commit, then the tests on it, then the pin, with `terms/README.md` and the plan's opening naming the text sent for the go.

**Console reads,** keeping no file here:
- at 16:37Z and 17:07Z, `write_guard.members`: the 41 durations by step 7's rule, for the request's table;
- at about 17:25Z, `dev/runs/20261201T155147Z/`, its `smoke.out` and its `R3` `reports.json`: control 1's 61 values, Verlet's twelve at most 3.644 × 10⁻¹⁵.

**The changes:**
- **`terms/m8_20_task_details.md`** `0efc741af4609b456ec707b196c0ec150bf224b25286588c3bf295b55c08a111` to `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`: the text sent for the go;
- **`terms/SHA256SUMS`:** its line;
- **`m8_20_task_details.md`,** new, the same bytes beside the driver, where the freeze holds them to the copy in `terms/` and its line (`DRIVER_PLAN.md`, item 9). The manifest holds it, so it is committed before the pin;
- **`terms/README.md`** `b3c84226d4e5f0f4e72097dd1e89b481086e3daafa4d55eeb200f832ac198a43` to `a01e5175b62a4d773ed441f84017db03efd15dd7b4bbcb1c067afcc562da8514`: the copy named by its SHA-256 as the text sent with the request for the go, in words that stay true if it merges unedited. Its merge commit goes into this log alone, which the manifest sets aside;
- **`DRIVER_PLAN.md`** `015d3fe405ceb48645aea983796c5054304c9b723c9bf18ef4a15fe8e12be70b` to `66d33ca47d409fce25ef255c3bf03cc3499747da93fcd2d0647c2caaf6b48959`, its sixteenth version: its opening names that text, and its title;
- **`README.md`:** the terms' lines, and the copy beside the driver.

Git holds each version these replace, at `3348af02`.

**Moved out of this checkout,** kept outside the repository with their SHA-256s, each untracked: the prototype's 79 development outputs in `prototype/dev/`, since the pin's clean check refuses them; and the seven outputs in `dev/runs/` that stay out of the repository (entries 4, 6, 18, 24, 60 and 61), which the manifest sets aside but which stay out all the same.

**Next,** on this commit: tests 1 to 6, the guard's tests and the driver's, test 1 first, its floors held to `guard.REVIEWED_FLOORS`; then the pin.

No member was continued or evolved, and no registered seed was drawn.

## 69. The tests before the freeze on the terms sent for the go: test 1 confirms the reviewed floors, and the guard's tests take the terms from `terms/` alone (2026-12-01T18:21:57Z)

**Test 1, a first attempt,** at 17:59:59Z: `dev/dev_dry_full.py` refused its plan into `dev/runs/20261201T175959Z/`, a folder the command line had made first, since the launcher makes its own and writes a plan once. Its `plan.out` `abe9f7083ad59d9e58c0bef1311de644747e85e2a9d40137c8f4dd90acd0e704` holds the refusal. Nothing ran.

**Test 1, the full dry run,** `dev/dev_dry_full.py` `9e39af2141c0a37ed0fbdac23f9aaaeea7014d040e8122a5f00eb340fc4f01e6`, entry 37's, at its registered point and development seed 7300808, on entry 68's commit, into `dev/runs/20261201T180029Z/`, its `SHA256SUMS` `ab154c3219f8aa86dbd9d36b20df20aa4886cc8504d02579f859055664e25e28` over its 49 files, the same 49 names as entry 32's:
- **the four jobs** wrote all 39 parts between 18:00:32Z and 18:05:37Z, each on its first attempt, with no exception: job 1 took 5.1 minutes, job 2 3.0, job 3 2.3 and job 4 79 seconds. Each job was kept awake, on mains power with Low Power Mode off;
- **the merge,** its `merge.out` `a814d7342f5c9cfbaaf5363525cba26206ac7d2a8bed0a2766e9cc7f017a25b2`, wrote `floors.json` `8fdc8d24a1f0fdc270e191964a26cb725ae9660b8d9af339e47096bf5b9691f0` and `ceilings.json` `4b70f84f1fa7e9d3aca11854feb585f43fb78176c372b752f1bc406b236a9545`, each byte for byte entry 32's: "the merged floors.json: byte for byte the reference's". Read back, the floors pass `check_floors`, and their ceiling table `check_ceilings`.

Its `plan.json` `928b83e26b0f30a3f79193a198c76d5981c849c591c04fc966aceccc9b10c420` records the code it ran, changed since entry 32 by the move of entry 37 and the pieces since, and an environment that differs from entry 32's only in the commit and the code's own hashes. So test 1's rerun confirms `guard.REVIEWED_FLOORS`: the floors and ceilings the request puts before the maintainer stand.

**The other tests, on entry 68's commit,** into `dev/runs/`:
- `20261201T180606Z/`, `test_read.py`, its `test_read.out` `d0bb907392cf90cae95ec1eb77a4717e16230f35b71829eb227853b41966e343`: 339 of 339, byte for byte entry 51's, in 500 s, at most 6.8 GB;
- `20261201T181425Z/`, `test_loader.py`, its `test_loader.out` `707c6f5a46d46bdb1f7afe8d03737a37f36305fea6cd570832af825214820a89`: 8 of 8, byte for byte entry 45's;
- `20261201T181430Z/`, `test_verdicts.py`, its `test_verdicts.out` `a3ba807bbdaf6f74c42ef667f92f23a4dd4241c91d093c02dd8953e154eaf86f`: 136 of 136, byte for byte entry 49's;
- `20261201T181432Z/`, `test_constants.py`, its `test_constants.out` `3bed92ee1b1e2bef06d50c6db8532a6006b8fb7c2a3c51b506d48ac9abc26794`: its five claims pass and its six arms are red, no failure, exit 0, its output entry 65's but for the line that gives the terms' SHA-256 and their line in `terms/SHA256SUMS`, now each the text sent for the go;
- `20261201T181437Z/`, `test_imports.py`, its `test_imports.out` `529aefe7dbe3f997214ed2499e1b6e832453c01a972083cb396349c0938ba689`: its three claims pass and its three arms are red, no failure, exit 0, the freeze's manifest on the copy 150 files: entry 65's 228, less the prototype's 79 outputs moved out of this checkout (entry 68), with the terms beside the driver;
- `20261201T181442Z/`, `test_guard.py`, its `test_guard.out` `6c5afd450d3e4caff401d7199c7499769a71b468d9b24c5f8a0c7d82a25d2657`: 59 of 60, exit 1. The case "write_guard refuses: the terms not beside the driver" proceeded: its tree copies this folder, which holds the terms beside the driver since entry 68, and the case only left out the copy the tree adds from `terms/`. Its tree held the terms, so the writer had nothing to refuse. The other 59 are entry 65's, the block's green parent now over 150 files;
- `20261201T181540Z/`, `test_driver.py`, its `test_driver.out` `301c6b7de6b83ec20e0a5f9aca4de83524c16c09191dacc9e4b200e7071a6ff8`: 75 of 75, exit 0, its output entry 65's but for the two lines that give the times of planted stops.

Each test was timed by the system's own timer, its figures kept outside this folder.

**The fix:** `test_guard.py` `b6ab30387c96b3f8c7acd8de21a4116483edc974225db4916f710f2240e63b4a` to `2b0ded501753671dbfe9e48363dbfea8d4c0585d467f8b05772b52da8b8658ae`: its tree no longer copies the terms beside the driver from this folder, and adds the copy in `terms/` only when the case asks for it, so that a tree without them lacks them whether or not this folder holds them. A console run at 18:19:55Z, keeping no file here: 60 of 60, exit 0, the case refused, "the filed terms are not beside the driver". Git holds the version replaced, at entry 68's commit.

**Next,** on this commit: every test again, test 1 first, then the pin.

No member was continued or evolved, and no registered seed was drawn.

## 70. Every test before the freeze on entry 69's commit, and the manifest pinned (2026-12-01T18:41:39Z)

**On entry 69's commit,** `6e215b0bcc0b42c69d4917d2e64093429d043690`, the tree to be pinned, into `dev/runs/`, the machine kept awake on mains power:
- `20261201T182228Z/`, test 1, `dev/dev_dry_full.py` as entry 69 gives it, its `SHA256SUMS` `ad7d7478c757227b035013898256ab325ebd37ef7035abfbb64cde509bbf68ff` over its 49 files: the four jobs wrote all 39 parts between 18:22:31Z and 18:27:29Z, each on its first attempt, with no exception, and the merge, its `merge.out` `22f714ef676b71d83cb34ea7704bb9ab6aade546bdb29c844514f0a24cda9637`, wrote `floors.json` and `ceilings.json` at entry 32's SHA-256s again, "byte for byte the reference's";
- `20261201T182733Z/`, `test_read.py`, its `test_read.out` `d0bb907392cf90cae95ec1eb77a4717e16230f35b71829eb227853b41966e343`: 339 of 339, byte for byte entry 69's and entry 51's, in 510 s, at most 6.8 GB;
- `20261201T183603Z/`, `test_loader.py`, its `test_loader.out` `707c6f5a46d46bdb1f7afe8d03737a37f36305fea6cd570832af825214820a89`: 8 of 8;
- `20261201T183608Z/`, `test_verdicts.py`, its `test_verdicts.out` `a3ba807bbdaf6f74c42ef667f92f23a4dd4241c91d093c02dd8953e154eaf86f`: 136 of 136;
- `20261201T183614Z/`, `test_constants.py`, its `test_constants.out` `3bed92ee1b1e2bef06d50c6db8532a6006b8fb7c2a3c51b506d48ac9abc26794`, and `20261201T183620Z/`, `test_imports.py`, its `test_imports.out` `529aefe7dbe3f997214ed2499e1b6e832453c01a972083cb396349c0938ba689`: each claim passing and each arm red, no failure, exit 0. These four outputs are byte for byte entry 69's;
- `20261201T183625Z/`, `test_guard.py`, its `test_guard.out` `2f0c61fb8dd95349e7fdb104302860a00cf27b8e1823a908b460ab6cc6ebe274`: 60 of 60, exit 0, its output entry 65's but for the block's green parent, now over 150 files;
- `20261201T183727Z/`, `test_driver.py`, its `test_driver.out` `7e0c414103b8ebd1189e44ea83173433aeb551c6e955f94f246798663f060b44`: 75 of 75, exit 0, its output entry 69's but for the two lines that give the times of planted stops.

**The pin,** `pin_manifest.py` at 18:40:59Z on this checkout of entry 69's commit, clean, its output, the manifest's table and the pin, in `dev/runs/20261201T184059Z/pin_manifest.out` `1c7f64b2d5cc87b9d4a175031d00c13b238fc268806b5adb12049ba629152c4b`: `MANIFEST_PIN` `e110ac2c17a36d2b722d65226fb94d0b2aa5c928e88c2eb08a1efc240b94f568`, the manifest's SHA-256 over its 150 files. Among them are M8.16.1's `run/seeds.py`, `test_guard.py` as entry 69 fixed it, and the terms sent for the go, `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, beside the driver and in `terms/`. A console read after it, keeping no file here: `guard.manifest` gives the pin again over 150 files, and the table printed is its text.

**Next:** the request for the go, its three placeholders filled from entries 68 to 70, which the author opens on OpenWave once this lands on `main`; then the maintainer's go, `write_guard.py` and the freeze block, and the run.

No member was continued or evolved, and no registered seed was drawn.

## 71. The terms sent for the go merged on OpenWave unedited, and the readings admitted (2026-12-01T19:46:09Z)

**The merge.** The terms' last update before the go merged on OpenWave on 2026-12-01 as [#767](https://github.com/openwave-labs/openwave/pull/767), merge commit `53c3a48a775a00e4da7ce7a072686cd78bd070aa` onto `3f0cb95ed0a8ac3a227e0b34fa17a5a44418bdd7`, at 19:39:20Z, with no edit at the merge and no other commit. The task document on OpenWave's `main` is the text sent for the go, `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, the bytes of both copies here since entry 68. So the pin of entry 70, `e110ac2c17a36d2b722d65226fb94d0b2aa5c928e88c2eb08a1efc240b94f568`, stands, and `terms/` stays as it is: its `README.md` names the text by its SHA-256, in words that stay true now that it has merged unedited.

**The approval,** [review 6138656213](https://github.com/openwave-labs/openwave/pull/767#pullrequestreview-6138656213), 2026-12-01T19:39:23Z, kept verbatim outside this repository, body SHA-256 `45ae67a2bd8f7ee921ff15ea25fb157686265a5b47bce1d242d0ad45504b6de1`. It records its own checks: of the pinned text, the pin's 150 lines against their files and the three commits' order; of the values for review, the floors and ceilings by their hashes and the 41 durations recomputed from M8.16.1's stored records; and of the request's figures against this log at `5f7f45d7`. It admits the five readings of the terms and the driver's interruption policy as written, restating each, and names what it did not check: the code beyond the lines it names, the tests of entries 69 and 70, and the floors one by one. The roadmap needs no edit. The go, and the review of `FROZEN.json` in the freeze block's pull request, it calls separate acts.

**Next:** the maintainer's go, its own act. Then `write_guard.py`, given the reviewed floors and the go, writes `FROZEN.json` and its pin; the freeze block's pull request carries `FROZEN.json` for review; then the run.

Nothing ran for this entry, and no registered seed was drawn.

## 72. The maintainer's go, and the read before the freeze (2026-12-01T19:55:26Z)

**The go,** [comment 7323430716](https://github.com/openwave-labs/openwave/pull/767#issuecomment-7323430716) on #767, posted by the maintainer at 2026-12-01T19:47:16Z and unedited, kept verbatim outside this repository, body SHA-256 `81d13a877663ad5b7656fe361af8f7c64a15b532fe2f8f97a4911b2128105111`. It covers the terms, `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`, as merged in `53c3a48a` and held beside the driver and in `terms/` at `5f7f45d7`; the folder at `5f7f45d7`, its manifest over 150 files pinned by `MANIFEST_PIN` `e110ac2c17a36d2b722d65226fb94d0b2aa5c928e88c2eb08a1efc240b94f568`, M8.16.1's `run/seeds.py` among them; and the dry run's floors and ceilings, `floors.json` `8fdc8d24a1f0fdc270e191964a26cb725ae9660b8d9af339e47096bf5b9691f0` and `ceilings.json` `4b70f84f1fa7e9d3aca11854feb585f43fb78176c372b752f1bc406b236a9545`, with the 41 durations the request lists. Its order is the request's: the go; `write_guard.py` writing `FROZEN.json` once, with the seed drawn then, the manifest's SHA-256 and the link to the comment as the go; the freeze block, in a pull request, where `FROZEN.json` is reviewed; then the run, from a clone of its own, on mains power, at most four jobs at once. It names three conditions that no code checks: the run from a clone of its own, on mains power with sleep off, and the go `write_guard.py` records being the comment's link.

**The read before the freeze,** a console run at 19:54Z on `main` at `c625acd4`, keeping no file here and writing nothing: no `FROZEN.json`, `FROZEN_PIN`, `FREEZE_BLOCK.md` or `record/`; the manifest equal to `MANIFEST_PIN`; the terms beside the driver held to their copy in `terms/` and its line; M8.16.1's `run/FROZEN.json` the loader's pin; the seven stored records and the 41 reads, as `write_guard.py` reads them; the floors held to `guard.REVIEWED_FLOORS`; and the environment, equal to that of entry 70's test 1 but for the commit: Python 3.13.13, NumPy 2.5.0 and SciPy 1.18.0 on macOS 15.8.2, arm64. No seed was drawn.

**The machine,** read then: on mains power, charged, Low Power Mode off; no thermal or performance warning; 293 GiB free; 24 GB of memory, 68% of it free; no other run. Two system updates are on offer, and they stay uninstalled until the record is written, since the numerical libraries ship with the system and an update restarts the machine.

**Next, each on the author's word:** the freeze, then the freeze block and its pull request; then the run.

No member was continued or evolved, and no registered seed was drawn.

## 73. The freeze, written after the go (2026-12-01T19:59:35Z)

**On the author's word,** after entry 72's read, on `main` at `c625acd4`, with the manifest equal to `MANIFEST_PIN` again, no freeze in the tree, and the floors file held to `guard.REVIEWED_FLOORS`.

**The write,** `write_guard.py dev/runs/20261129T150829Z/floors.json` with the go's link, in this folder, its output in `dev/runs/20261201T195812Z/write_guard.out` `333f93a24ff346654e395d56550b9a18f1f5de93f5d91cc72e315f8d067e0d3e`. It wrote by exclusive create:
- **`FROZEN.json`** `bb406f8ed1d6e82184a066c54b94e53adc4879d13cb66397c285a92acd906adc`, written 2026-12-01T19:58:15Z: the 15 frozen values with the admission's two readings; the 41 reads, each with its member, slot, cutoff, amplitude, duration and directions' count; the seven stored records and M8.16.1's two files by SHA-256; the dry run's floors and ceilings, with the floors file's SHA-256 `8fdc8d24a1f0fdc270e191964a26cb725ae9660b8d9af339e47096bf5b9691f0`; the registered seed, drawn then, and the identifiers every member's draw is made by; the terms' SHA-256 `ea42bab2dedcb522bafc8b1f9cad90ac9d76acb75c4b769e149406c09b825114`; the manifest's `e110ac2c17a36d2b722d65226fb94d0b2aa5c928e88c2eb08a1efc240b94f568`; the go, the comment's link; and the environment;
- **`FROZEN_PIN`,** its SHA-256, `bb406f8ed1d6e82184a066c54b94e53adc4879d13cb66397c285a92acd906adc`.

**Read back,** a console run keeping no file here: the pin is the file's SHA-256; the go is the comment's link; the terms', the manifest's and the floors' SHA-256 are those the go names; and `guard.frozen` holds.

## 74. The freeze block (2026-12-01T19:59:35Z)

**The block,** `freeze_block.py`, its output in `dev/runs/20261201T195828Z/freeze_block.out` `e6221ea413c3763bc4542403b65e87bf4e849ef15bcdf58594bf160a87bdac6c`: `FREEZE_BLOCK.md` `4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2`, 2,202 lines, written once. Checked against its sources, a console run keeping no file here:
- the terms' SHA-256, the go, the time `FROZEN.json` was written, and its pin;
- the manifest's 150 rows, each pair equal to the manifest's, with its SHA-256 and `MANIFEST_PIN`, M8.16.1's `run/seeds.py` among them;
- the instrument's twelve, each with its SHA-256, as `prototype/INSTRUMENT.sha256` pins them;
- the environment as `FROZEN.json` records it and read again, with no difference;
- the registered seed and its identifiers, the seven stored records and M8.16.1's two files, as `FROZEN.json` names them;
- `FROZEN.json` in full, byte for byte.

**To OpenWave:** the block goes as `research/m8_20/freeze_block.md`, byte for byte, in a pull request the author opens, where `FROZEN.json` is reviewed, as the go asks. The run takes the published block's SHA-256 from that pull request.

**Next, on the author's word:** the run, from a clone of its own, on mains power with sleep off, with at most four jobs at once.

No member was continued or evolved. The registered seed was drawn in entry 73's freeze, and nothing registered has run.

## 75. The freeze block merged on OpenWave unedited, and `FROZEN.json` reviewed (2026-12-01T21:21:49Z)

**The pull request,** [#768](https://github.com/openwave-labs/openwave/pull/768), opened by the author at 2026-12-01T20:07:36Z from the branch entry 74 names, its one commit `5ab7aac73f101975569a25ac53c29f79960259d3`, merged by the maintainer at 20:45:08Z as `d5e5970b8e3040355be670b9e52bdcb5bfd1bdda` onto `53c3a48a775a00e4da7ce7a072686cd78bd070aa`, with no edit at the merge and no other commit. The block it published, `research/m8_20/freeze_block.md`, is `FREEZE_BLOCK.md` here byte for byte, SHA-256 `4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2`: the SHA-256 the run's `--block` takes.

**The approval,** [review 6139846114](https://github.com/openwave-labs/openwave/pull/768#pullrequestreview-6139846114), 2026-12-01T20:45:12Z, kept verbatim outside this repository, body SHA-256 `080b284721f97741a3b7cdfd92f04e4b0880c84c293980cd1bf5c2a659926924`, restates the block's SHA-256 where it cannot be edited. It records its own checks, each armed with a change that turns it red: `FROZEN.json` against its pin and in the block in full, its go the comment's link and its time after the go; the terms', the manifest's and the floors' SHA-256, the manifest's 150 rows recomputed; the floors and the 95 ceilings; the frozen values item by item, the admission's two readings among them; the 41 reads recomputed from the stored records; the records, M8.16.1's two files and the instrument's twelve, each against its pin; and the seed, a nonnegative 63-bit integer. It did not check that the pinned writers wrote these files, the seed's randomness, or the run's conditions that no code checks. It records one commitment: the block stays as merged, byte for byte, with no edit at the merge or after.

**Next, on the author's word:** the run, from a clone of its own, on mains power with sleep off, at four jobs, with `--block 4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2`.

No member was continued or evolved, and nothing registered has run.

## 76. The registered run, launched on the author's word (2026-12-01T21:46:13Z)

**The word:** the author's own, with the freeze block merged as #768 (entry 75).

**The read before the launch,** keeping no file here, on a clone of its own made at 21:44:47Z from MIT `main` at `f1eb149201b77be05fa062e1c72135aaf943d0a6`, equal to GitHub's `main`, clean, outside this checkout: the manifest equal to `MANIFEST_PIN`, `e110ac2c17a36d2b722d65226fb94d0b2aa5c928e88c2eb08a1efc240b94f568`; `guard.frozen` holding, `FROZEN_PIN` `bb406f8ed1d6e82184a066c54b94e53adc4879d13cb66397c285a92acd906adc`; `FREEZE_BLOCK.md` the block published on OpenWave's `main`, read again there, `4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2`; the go the comment's link; no `record/`; and M8.16.1's folder in the clone. The machine: on mains power, charged, Low Power Mode off; no thermal or performance warning; 90% of memory free; 318 GiB free; macOS 15.8.2; no other run.

**The launch:**
- **The command:** `python3 -I -B -u driver.py --block 4e9e9a831603a4e6804039d80c88c6beabab25751bec226f90ee9dd91ff604e2 --jobs 4`, from the clone's copy of this folder, as a background task whose output shows live, with a keep-awake assertion against system and idle sleep held on its own shell for as long as the run lasts.
- **Started** at 2026-12-01T21:45:30Z: "registered run started: 7 contexts, 41 reads, 4 jobs". The driver wrote the schedule, the obligations and the references into the clone's `record/`, which it writes only once its checks of the freeze have passed, and started control 5's four continuum runs, in `R1` and `R3` at `N` = 16 and 24, one in each job.
- **The cost** (INFERRED, entry 61): about 98 hours at a job's time alone, and about 125 at the slowdown four jobs at once showed.

The run's record of itself is its `record/RUNLOG.json`, in the clone. The run's end, or a stop, gets its own entry here, and the record lands on MIT `main` as the terms' § DEFINITION OF DONE states. If the run is interrupted, the same command resumes it, holding the whole freeze again before anything runs.

## 77. The registered run: stopped at a common gate, NOT QUALIFIED in every slot, and its record (2026-12-03T03:35:37Z)

**The run's end,** 2026-12-03T01:58:18Z, 28 h 12 min after its start: the driver wrote the gate record and the verdict and exited, and its background task with it. The verdict, registered: "The run stopped at a common gate. NOT QUALIFIED in R1 (arm: the broken pair, C3 eps=2 N=16); R2 (arm: the broken pair, C3 eps=2 N=16); R3 (arm: the broken pair, C3 eps=2 N=16); R4 (arm: the broken pair, C3 eps=2 N=16); R5 (arm: the broken pair, C3 eps=2 N=16)." The stop: "arm: the broken pair at C3 eps=2 N=16: the unmutated read did not complete at h0". That read's admission at `h₀` refused it: an eigenvalue of C3's real triple 2.64 × 10⁻⁶ off the real axis, 0.133 `b_g`, against the line of 0.1 `b_g`. [`record/RECORD.md`](record/RECORD.md) gives the run, the failing check and point, everything else the run did, the outcomes kept apart, a reading after the run, and the files.

**The record,** copied from the run's clone into `record/`, 46 files byte for byte: the 38 outputs the run logged, each at the SHA-256 its log holds; the log itself; and seven partial outputs of the two contexts the stop cut short, not logged and not in the verdict. The run's console output, as its background task kept it, is `dev/runs/20261201T214530Z/console.out` `3ed2af10cafa0126a98a25ca19bee2440c226772a288a17d869060407fbda7ba`, 118 lines. `record/RECORD.md` `86c9e500165d453739fde5e80d26e38e43d19000eee0813b76eb839a3c646aff` is new.

**Read after the run,** keeping no file here: the environment, unchanged from `FROZEN.json`'s; and no process of the run left.

**Next:** the record's method note to OpenWave, for the maintainers' adjudication; after the adjudication, the dated note on this page.

The registered run continued one member, C3 at `ε = 2` and `N = 16`. No other member was continued or evolved.

## 78. The record's review: its runs elsewhere, and the changes taken (2026-12-03T04:04:32Z)

**Runs outside this session.** From the review file of the record and its method note, on other machines, as reported to this session. Their outputs are not in this folder:
- the two copies of the file compared; the governing terms rebuilt from earlier review files at their SHA-256, 7,999 words; and the SHA-256 of the draft `RECORD.md` and of `VERDICT.json`, `GATE.json`, C3's `point.json` and `arm.json` and its failed item, each as stated;
- on MIT's `main` at `f1eb1492`, by a script written for the review: the manifest recomputed from the git blobs at `5f7f45d7` and at `f1eb1492`, 150 files at `e110ac2c…` both; `FROZEN_PIN`, `FREEZE_BLOCK.md`, `FROZEN.json`'s time, go and environment, and both copies of the terms, each as stated; and entries 71, 72 and 75 read;
- the frozen code read: `readcore.pairs` and `driver.arm_judgment` word for word at `5f7f45d7`, the read's loop traced to the refusal and the arm's first line, and the broken pair's data built from the completed runs;
- recomputed: the run's 28 h 12 min 47 s, its 25 tasks, 23 of them continuum runs, `b_g` and the split's ratios, the directions' shares and the worst values of the cut-short outputs.

Neither read the 46 files themselves, the console output or the environment after the run. None evolved a member or a rigid family, and no registered seed was drawn.

**What the review found, taken in the record and the method note:**
- the adjudicated, the completed and the deferred are told apart, and work begun from work never started: the continuum tasks are control 5's inputs, no control 5 item having been written, C3's three passing items are deferred to `R4`, and control 9 in `R1` and `R3` and control 6 on the rigid families at `N = 16` had begun;
- the finding on the arm now gives the pinned `DRIVER_PLAN.md`'s rule, item 6, and the check's second clause, which rests on the unmutated read's error; it states the other reading without granting it discrimination; and it says that under either reading the failure stands as registered;
- the method note's code map names the fit, `readcore.Fit`, through `member.read`, and its ladder is the terms', `h₀/8` to `h₀/32`;
- wordings: the eigenvalue off the axis as the largest distance the admission found; the split's dependence on the step left OPEN without naming a cause; the source of test 2's split, entry 49; and the run's words in quotation marks.

**The changes,** none to a file the run wrote:
- **`record/RECORD.md`,** from the version reviewed, `c4ebe51512f6954499e2f5f3336517a249d9904bdec58209a829f0b042cc29ab`, kept in the review file outside this repository, to `86c9e500165d453739fde5e80d26e38e43d19000eee0813b76eb839a3c646aff`;
- **entry 77's next step:** the dated note after the adjudication;
- **M8.20's page and the tracker:** the admission refused at `h₀`; and in the tracker, the one member the run continued, the other six sealed.

The method note for OpenWave changed likewise.

## 79. #771 merged: M8.20 adjudicated NOT QUALIFIED in every slot, and the after-verdict note (2026-12-03T14:53:36Z)

**The merge.** The record's method note merged on OpenWave on 2026-12-03 as [#771](https://github.com/openwave-labs/openwave/pull/771), merge commit `db4c95967aa789395f4f2b08ef2489311895a37d` onto `f08908e375eae6a8cf11414a4c535c69c62a7cd1`, at 14:06:57Z. The maintainer's commit at the merge, `c7763229f5a569da6492443c9ace3a843d5352bc`, links each function in the note's equation-to-code map to its lines at MIT `5f7f45d7`, as M8.18's and M8.19's maps do; no wording changed. M8.20's roadmap row points to the adjudication.

**The adjudication,** [review 6171353043](https://github.com/openwave-labs/openwave/pull/771#pullrequestreview-6171353043), 2026-12-03T14:06:50Z, kept verbatim outside this repository, body SHA-256 `e41eb9afed74892c7e44ee451f1c869a714b49a9e5d90ed055b16be19349fa76`. The record stands as filed.
- **The verdict:** NOT QUALIFIED in `R1`, `R2`, `R3`, `R4` and `R5`, the failing check the broken pair's arm at C3, `ε = 2`, `N = 16`, its cause C3's failed admission at `h₀`. `R1` and `R3` qualify only with the common gates, which did not all pass; `R2`, `R4` and `R5` were not scored, and C3's failed admission would fail `R4` on its own.
- **The question of the note's § 5.2,** an arm whose unmutated read did not admit at `h₀`: the arm is not red, its item fails, and the run stops as at a common gate, as `DRIVER_PLAN.md` item 6 states and `driver.arm_judgment` applies. Where the unmutated read already fails the check, the mutated read failing it too shows nothing about the check, and the check's second clause needs the error of an unmutated read that admitted. The verdict does not turn on this reading, only whether the run stopped or went on to the remaining gates, and no defect of frozen text is ratified.
- **Noted, with no ruling needed:** the findings after the run score nothing and are taken as findings; whether C3's split shrinks with the step stays open; the partial outputs enter no verdict; no `MODELS.md` cell moves, and M8.7's gate is unchanged.
- **Checked by the maintainer:** the terms' SHA-256; the frozen folder unchanged from `5f7f45d7` to `9ad1ccc1`; the 38 logged outputs and the 46 rows of `RECORD.md`'s table; the numbers; the code's path to the stop; and the times. Not checked: the fitted eigenvalues, which the record does not keep; one thread per job, mains power and sleep; the partial outputs beyond their hashes.

**After the verdict,** as the terms' Definition of Done gives it: the dated note on this page, with this entry; the Done row and the status rows on OpenWave's roadmap follow there.

No member was continued or evolved after the run, and nothing was rerun.
