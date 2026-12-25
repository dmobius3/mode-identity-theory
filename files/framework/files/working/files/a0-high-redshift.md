<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Acceleration Scale Past z = 2

**Type:** Test

**State:** Waiting

**Status (2026-12-25):** Nothing scored. No sample found by this date meets the needs in §2: the rotation curves in print end too close in for the masses now available, near $`z = 2`$ and past $`z = 4`$ alike. What is already public leans against the framework. KMOS3D's own change between $`z = 0.9`$ and 2.3 misses it by 2.5σ to 6.1σ, depending on the errors, and six public analyses of the RC100 survey find no rise in $`a_0`$. All of that rests on data older than the thresholds, so it is recorded in §3 and not scored.

**Summary:** The registered test of $`a_0(z) = a_0(0)\,E(z)`$ on rotating discs past $`z = 2`$: the rule that decides it, what a sample needs before it can tell that law from a constant $`a_0`$, what the data in print already say, and what happens when a sample meets those needs.

**Inputs:** `early-galaxies.md`, `early-galaxies-update1.md`

**Related:** [Early Galaxies](../../../../cosmos/files/early-galaxies.md) (the prediction), [Update 1](../../../../cosmos/files/early-galaxies-update1.md) (the measurements to $`z = 1.44`$ and the tensions near $`z = 2`$), [the Euclid card, Row II](../../../../cosmos/files/euclid-dr1.md#ii-a_0z-evolution) (the same prediction read through lensing, conditionally).

---

## 1. The rule

The form was [deposited on 28 December 2025](https://doi.org/10.5281/zenodo.18073340), with $`z > 2`$ named as the test. [Early Galaxies §V](../../../../cosmos/files/early-galaxies.md#v-falsification) gives the falsifier: from rotation curves, the radial acceleration relation or the baryonic Tully-Fisher relation at $`z > 2`$, a ratio $`a_0(z)/a_0(0) = 1`$, or a trend inconsistent with $`E(z)`$ under matched systematics.

The thresholds are the paper's, [deposited on 5 May 2026](https://doi.org/10.5281/zenodo.20045115) (Table 5.1):

- **Reportable tension:** a matched-systematics discrepancy at $`\geq 2\sigma`$.
- **Formal falsification:** $`\geq 3\sigma`$ in one channel, or mutually consistent failures at $`\geq 2\sigma`$ across independent redshift bins or observables.
- **Matched systematics** (§4.1 of the paper): one instrument, one tracer, and the same correction prescription across the redshift bins.

Two things about the rule matter for what follows.

- **An earlier threshold was lower.** The first releases of the paper's code, on 28 April and 2 May 2026, put falsification at 2σ, for a single redshift and for a trend that is not monotonic under matched systematics. The file with that table, [`tables/table7.csv`](https://github.com/dmobius3/a0z/blob/v1.2.0/tables/table7.csv), was deposited again on 5 May, beside the paper that says 3σ. The paper's 2.9σ tension with KMOS3D was already in the first release, and the rise inside KMOS3D is 2.7σ on its published errors, which the second of those lines would have caught. This page uses the paper's table.
- **Data already public are not scored.** KMOS3D, RC41 and RC100 were published between 2017 and 2023, before the thresholds were written. Here they are retrospective: reported in full, with which way they lean, but not scored. This was decided on 24 December 2026, with the results in §3 known. The [dark energy page](../../../../cosmos/files/dark-energy.md#falsification-criteria) also leaves public data unscored, because its criteria name Euclid's data. The rule here names no data set, so here it is a decision.

New data, meaning discs whose rotation was first published after 5 May 2026, score if they satisfy the rule, whether or not the sample meets the needs in §2.

## 2. What a sample needs

The test counts the ordinary matter in a disc and asks which law leaves room for it. The framework has no force law of its own, so this page borrows the [radial acceleration relation](https://arxiv.org/abs/1609.05917), an assumption. For a measured acceleration $`g`$ at the end of a rotation curve, a constant $`a_0`$ then allows more matter than $`a_0(0)\,E(z)`$ does. The ratio of the two, in dex, is the gap the test has to see. It depends only on the redshift and on $`g/a_0(0)`$: it goes to zero close in, where Newton's law holds, and to $`\log_{10} E(z)`$ far out.

The table gives the largest $`g/a_0(0)`$ at which a sample is expected to reach 3σ, the level the paper sets for one channel. In brackets is where a disc turning at 250 km/s gets there.

| Sample | $`z = 2`$ | $`z = 2.5`$ | $`z = 3`$ | $`z = 4`$ | $`z = 5`$ |
|---|---|---|---|---|---|
| 12 discs, masses to 0.10 dex | never, 2.8σ at most | 0.25 (68 kpc) | 0.65 (26 kpc) | 1.56 (11 kpc) | 2.59 (7 kpc) |
| 40 discs, masses to 0.10 dex | 0.24 (69 kpc) | 0.76 (22 kpc) | 1.34 (13 kpc) | 2.63 (6 kpc) | 4.05 (4 kpc) |
| 12 discs, masses to 0.05 dex | 0.17 (99 kpc) | 0.66 (26 kpc) | 1.21 (14 kpc) | 2.43 (7 kpc) | 3.77 (4 kpc) |

"Masses to 0.10 dex" is the error all the masses in a sample have in common, stars and gas together, relative to the local galaxies that set $`a_0(0)`$. More discs do not reduce it. The table also allows 0.30 dex on each disc's own mass, 5% on each speed, and 0.04 dex shared on the accelerations.

A sample therefore needs four things:

1. **Enough regular discs,** about a dozen or more.
2. **A weak enough acceleration where the curves end.** The further back the discs, the easier this is.
3. **Cold gas.** Turbulent gas adds a correction to the measured speeds, and half of that correction is counted here as uncertain.
4. **Masses good to about 0.10 dex as a group,** not taken from the rotation curves. This is the hardest of the four. The choice between a Salpeter and a Chabrier mix of stars alone moves a stellar mass by 0.23 dex ([Speagle et al. 2014](https://doi.org/10.1088/0067-0049/214/2/15)). Twelve discs at 250 km/s, followed to 11 kpc at $`z = 4.5`$, are expected to give 3.3σ with masses to 0.10 dex and 2.3σ with masses to 0.20 dex.

The Tully-Fisher comparison that Update 1 names, at $`z \approx 2.3`$, meets the same limit. At the radii [KMOS3D](https://arxiv.org/abs/1703.04321) measures, the two laws are 0.20 dex apart at $`z = 2.3`$, and 0.12 dex apart in the change from $`z = 0.9`$. Telling the laws apart at 2σ takes a total error of 0.10 dex on the first or 0.06 dex on the second.

## 3. What is in print

Searched through 24 December 2026, on arXiv, Zenodo and in the journals; the list may not be complete. The strengths are what the sums in §2 expect, with masses to 0.10 dex and each curve taken as flat beyond the disc's half-light radius. No $`a_0`$ was fitted to these samples for this page, and no speed was set against a mass.

| Sample | Redshift | Discs | What is missing |
|---|---|---|---|
| RC41 ([Genzel et al. 2020](https://doi.org/10.3847/1538-4357/abb0ea)), part of RC100 ([Nestor Shachar et al. 2023](https://doi.org/10.3847/1538-4357/aca9cf)) | 2.0 to 2.5 | 17 past $`z = 2`$ | Distance. Eleven have curves to 10 kpc or more, 4 of them with no neighbour listed. They end at 11 to 17 kpc. In two, turbulence would take up all of $`g`$ there or nearly, so the forecast leaves them out. At the medians of the other nine the laws are 0.29 dex apart: 1.4σ, and 1.8σ with endless discs like them |
| ALPAKA ([Rizzo et al. 2023](https://arxiv.org/abs/2303.16227)) | 2.1 to 3.6 | 10 of its 19 | Distance. Only 7 of the 16 discs with Hubble images have curves that reach the half-light radius. Twelve cold discs turning at 300 km/s at $`z = 2.5`$ would need 97 kpc |
| The giant disc of [Wang et al. 2025](https://doi.org/10.1038/s41550-025-02500-2) | 3.25 | 1 | Number. Its speed is measured at 9.6 kpc, unusually far out, and one disc like it gives 0.7σ |
| KMOS Deep Survey ([Turner et al. 2017](https://doi.org/10.1093/mnras/stx1366)) | about 3.5 | 14 dominated by rotation, of 33 isolated | Cold gas. The mean dispersion is 71 km/s |
| CRISTAL ([Lee et al. 2025](https://doi.org/10.1051/0004-6361/202555362)) | 4.4 to 5.7 | 14 | Curve length and cold gas. The curves end at 2.9 to 8.8 kpc, and the correction for turbulence is 50% to 88% of $`g`$: 1.4σ |
| ALPINE-CRISTAL-JWST ([Gómez-Espinoza et al. 2026](https://arxiv.org/abs/2611.07064)) | 4 to 6 | 5 | Cold gas. Rotation is 0.9 to 1.9 times the dispersion, so the correction is 55% to 84% of $`g`$. Its baryonic zero-point is 0.57 ± 0.20 dex below the local relation and 0.30 ± 0.20 below the one at $`z \approx 2.3`$. Both laws ask for a fall, $`H(z)`$ for the larger one. It is newer than the thresholds, but it sets one redshift against other surveys, so it is not matched and not scored |
| [Rizzo et al. 2021](https://arxiv.org/abs/2102.05671) and [Roman-Oliveira et al. 2024](https://arxiv.org/abs/2403.00904) | 4 to 5 | 5 and 4 | Masses, which both take from the curves themselves, and distance. The second set's curves end at 3 to 5 kpc, where twelve cold discs turning at 300 km/s would need 12 kpc. Its four discs are also in TRICEPS |
| TRICEPS ([Lelli et al. 2026](https://arxiv.org/abs/2609.30375)) | 4 to 5 | 16, half in pairs | The rotation curves, which are in a companion paper not found on arXiv |
| CONDOR ([announced](https://arxiv.org/abs/2612.15663)) | about 1 to 3 | 10 | The data, which are not out |

**KMOS alone already fits the paper's definition, as worded.** Two sets of discs do, and neither settles the question.

- **KMOS3D** ([Übler et al. 2017](https://arxiv.org/abs/1703.04321)) has one instrument, Hα throughout and one correction recipe, for 65 discs near $`z = 0.9`$ and 46 near 2.3. Between the two, its Tully-Fisher zero-point rises by 0.17 ± 0.06 dex. At its radii $`H(z)`$ asks for a fall of 0.22 and a constant for a fall of 0.10 ([correction](https://github.com/dmobius3/a0z/blob/main/CORRECTION.md), item 2). The misses are 6.1σ and 4.2σ on the published errors alone. They are 2.5σ and 1.7σ if each bin also carries the 0.10 dex velocity error of the paper's widest budget, independently. One recipe for both bins means that some of that error is shared and cancels, so on velocity error alone the right figures lie in between. A mass error that drifts between the bins would lower them: 0.10 dex of drift takes 6.1σ to 3.3σ. Both laws miss in the same direction, $`H(z)`$ by more, and at 1.7σ a constant is not excluded. Scored, the miss of $`H(z)`$ would be a falsification on the published errors and a reportable tension on the wider ones.
- **RC100's KMOS discs.** KMOS observed 64 of the 100 in Hα, and one correction recipe is used for all. How many past $`z = 2`$ rest on KMOS alone is not published galaxy by galaxy, and 34 of the 100 combine instruments. The number alone would not settle it. At the medians of RC41's longest curves, endless discs reach 1.8σ against local galaxies, and only one of those discs, GS3_24273, is of a kind that would pass 3σ in endless numbers. The definition compares redshift bins within the survey, where the laws lie closer together. The fits also adjust the masses to the curves, which falls short of the fourth need in §2.

The paper examined KMOS3D by name. It called the result a provisional tension and not a falsification, because of mixed velocity definitions and pressure corrections that differ across redshift. The first reason concerns the comparison with local galaxies, and does not apply to the change within KMOS3D. The second concerns the size of the corrections. The recipe is the same in both bins, as the definition asks.

**The public analyses of RC100 lean the same way.** Six notes on Zenodo use its 100 rotation curves, at $`z = 0.6`$ to 2.5, and none finds the rise. The first five fit the scale.

- [Nguyen](https://doi.org/10.5281/zenodo.22718886): the scale at $`z \approx 2.2`$ is 0.81 of its value at $`z \approx 0.8`$, where $`H(z)`$ asks for 2.05. That excludes $`a_0 \propto H(z)`$ at 4.0σ to 4.5σ, statistical errors only.
- [Maggio](https://doi.org/10.5281/zenodo.23444426), preregistered: no model fits the scatter, and among them $`H(z)`$ is disfavoured against a constant by ΔAIC = 37.
- [Sentina](https://doi.org/10.5281/zenodo.23442383): no strong evolution out to $`z \approx 2.5`$.
- [Margetts and Margetts](https://doi.org/10.5281/zenodo.24740378): $`a_0 \propto H(z)`$ disfavoured at 5σ to 9σ at face value.
- [Pedram](https://doi.org/10.5281/zenodo.25430599): disfavoured at about 8σ.
- [Lanciano](https://doi.org/10.5281/zenodo.24408248), by regression at fixed baryonic surface density: a trend of +0.002 ± 0.028, where $`H(z)`$ would give about +0.084.

Two of the notes say what would undo this. In Nguyen's, raising the dark matter fraction by 0.1 at $`z \approx 2.2`$ brings the exclusion down to about 2σ. In Pedram's, masses about 0.2 dex too high at $`z \gtrsim 2`$ would reconcile the two, and Pedram adds that this conflicts with direct gas measurements.

They are not scored. RC100 combines five instruments and two tracers, so as a whole it does not meet the paper's definition, and its data are older than the thresholds. They still count against the model. The earlier tensions near $`z = 2`$, from KMOS3D and from six galaxies that RC41 also holds, are in [Update 1 §5](../../../../cosmos/files/early-galaxies-update1.md#5-the-constraints-bracket-from-both-sides).

## 4. When a sample qualifies

The test is run here on the first sample that meets all three of these. It scores under §1 only if its systematics are matched.

1. [The script](scripts/a0-high-redshift/a0_past_z2.py) expects 3σ or more from its published redshifts, speeds, sizes, dispersions and curve lengths. It never asks for a mass, but it leans. The same disc turns faster if $`a_0`$ follows $`H(z)`$, which lowers the expected strength, so a sample gets in more easily if $`a_0`$ is constant. The disc of §2 at 250 km/s and 11 kpc would turn at 358 km/s instead, and its sample would expect 2.5σ in place of 3.3σ.
2. Its stellar and gas masses do not come from the rotation curves, and the error they share is 0.10 dex or less, with the mix of stars and the gas conversion counted in.
3. Its discs are ones their authors call regular, with no companion above a quarter of their mass.

The plan is then written and frozen on this page before any speed is set against a mass: the discs and how they were chosen, the statistic, the errors and which of them are shared, the relation used, and what each outcome would be called. Before it is used, the whole procedure, the choice of discs included, is tried on made-up samples under both laws. Any bias that the choice of discs brings in is built into the statistic, and its significance is calibrated under both laws.

These conditions and the needs in §2 were set on 24 December 2026, after the thresholds in §1 and after the results in §3 were known. They decide when a test is run here, and not what counts as a failure.

---

**Script:** [a0_past_z2.py](scripts/a0-high-redshift/a0_past_z2.py) and [its output](scripts/a0-high-redshift/a0_past_z2.out) give every number in §§2 and 3 that is not cited to a paper.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
