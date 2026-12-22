<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Research Roadmap: What the Physical Development Waits On

**Type:** Map  
**State:** Active  
**Status (2026-12-13):** First version, built from OpenWave's re-read of M8's 31 rows and its four section reads (2026-12-08 to 2026-12-11), with the cells as landed in [#792](https://github.com/openwave-labs/openwave/pull/792) and [#796](https://github.com/openwave-labs/openwave/pull/796). Six directions, each with its assets, restrictions, candidates and a next test. The time arm's successor, M8.20.1, was adjudicated QUALIFIED in R1, R2, R3 and R5 and NOT QUALIFIED in R4 on 2026-12-14 (UTC), in [#797](https://github.com/openwave-labs/openwave/pull/797).  
**Summary:** What MIT's physical development waits on, by dependency rather than by OpenWave's row order: six research directions, each with the assets it starts from, the restrictions on record, the candidate mechanisms and a next test, pointing to the pages and threads that own the work.  
**Inputs:** `../../../README.md` (Research Frontier), `../README.md` (Research Gates), `../../../../tools/files/openwave/row/particle-electron.md`, `../../../../tools/files/openwave/row/particle-full-spectrum.md`, `../../../../tools/files/openwave/row/forces.md`, `../../../../tools/files/openwave/row/waves-quantum-emergence.md`, `slot-action.md`, `stress-tensor-bridge.md`, `mobius-ale-bridge.md` §VIII, `r-problem.md`

---

The [Research Frontier](/files/framework/README.md#research-frontier) names three problems: Dynamics, Selection and Calibration closure. Reading M8's 31 OpenWave rows one at a time met all three, row by row, and one need the Frontier doesn't count among its problems: something acting between charges. A second, a projection from the static quotient to the space light crosses, sits inside Dynamics, in the stress-tensor bridge's effective propagation, its route R7. This page sorts what the rows wait on into six directions. They are dependencies, not a sequence, and several can go forward at once.

Each direction lists four things:
- **Assets:** the mathematics on record that it starts from.
- **Restrictions:** what is already shown to fail or to be fixed.
- **Candidates:** the mechanisms named on record, none of them adopted.
- **Next test:** one concrete step, named where the work lives.

The bar is OpenWave's, and it is the same in every direction. A property "fixed by what the model declares before any run (an assigned integer, a calibrated value, a symmetry of the declared field or cell) is recorded in the cell's text and earns no icon" ([`MODELS.md`](https://github.com/openwave-labs/openwave/blob/3c431667124010b99bb89fbd5f43a24be6d3a091/MODELS.md#simplest-test-per-criterion)). The Electron read's thread 3 names it *declared, not returned* ([Particle: Electron](/files/tools/files/openwave/row/particle-electron.md#common-threads)): a candidate counts when the process returns what the test asks for, not when the law writes it in.

| Direction | Frontier problem, gate | Rows waiting |
|---|---|---|
| [1. Identification and native dynamics](#1-identification-and-native-dynamics) | Dynamics, the fields' motion | 1, 29, 30, 31 |
| [2. Selection: states and sectors](#2-selection-states-and-sectors) | Selection; `gate:selection-rule` | 2 to 21, 23 to 26, 30, 31 |
| [3. Interaction](#3-interaction) | none registered | 1, 8 to 10, 13, 16 to 18, 20 to 25, 29, 31 |
| [4. Physical normalization](#4-physical-normalization) | Calibration closure | 2, 3, 6, 15 to 18, 20, 22 to 24, 26, 28 to 31 |
| [5. Gravitational sourcing](#5-gravitational-sourcing) | Dynamics, the stress-tensor bridge; `gate:amplitude-stress-tensor-dictionary`; for row 19, `gate:galactic-curvature-sourcing` | 19, 26, 27, 28 |
| [6. Substrate to effective space](#6-substrate-to-effective-space) | Dynamics, the stress-tensor bridge's route R7; the sky projection under Forward tests | 29, for its identification with propagating light; the sky-facing pages |

The rows' lists come from the section reads' "What Every Row Waits On". Row 1's threads 2 and 5 add row 1, and row 10's thread 1 adds row 10 to direction 2. Row 22's colour charges wait only if no static charges are supplied as probes, so row 22 isn't listed under direction 2. Two further needs are the platform's, not the theory's: the arena, [row 30](/files/tools/files/openwave/row/30/), for anything read in-platform, and a time evolution that qualifies, for the `dynamic` rows. M8.20 qualified no slot ([#771](https://github.com/openwave-labs/openwave/pull/771)); its successor qualifies four of its five slots ([M8.20.1](/files/tools/files/openwave/files/m8-20-1/README.md), adjudicated in #797).

---

## 1. Identification and native dynamics

What MIT's fields physically are, and the dynamics of its own matter and light. Row 30's cell calls supplying a field equation on S³/2I the M8 program's central goal.

**Assets.**
- The frozen [Slot Action](slot-action.md): one complex field per nontrivial slot under one common action, with ground states at every nonzero charge, orbitally stable ([Slot Ground States](slot-ground-states.md)), and branches of standing waves in the soft slots ([Dynamics](/files/framework/files/dynamics/README.md)).
- About a rigid standing wave, Theorem 3.7's linearized frequencies on the lowest level, 2ω and (4ω² + 2g₄c²|v|²)^{1/2}: a nonlinear spectral splitting set by the wave's amplitude, corroborated in time outside M8 ([row 30's thread 1](/files/tools/files/openwave/row/30/files/threads.md); the [Waves read](/files/tools/files/openwave/row/waves-quantum-emergence.md#common-threads)'s thread 3).
- M8.1.1's untwisted coexact gap 4/R², in-platform, blind and audited ([row 29](/files/tools/files/openwave/row/29/)), and the [Yang-Mills](/files/spectrum/files/yang-mills.md) page's linearized SU(2).
- The signed curl spectrum: S³/2I has no orientation-reversing isometry, and at curl ±2/R one sign has multiplicity 3 and the other 0 ([CMB Anomalies](/files/cosmos/files/cmb-anomalies.md) §III, a statement about the operator).

**Restrictions.**
- The Slot Action is "the effective slot-amplitude theory an OpenWave M8 run would use, not MIT's physical matter action" (§I).
- A physical matter action's fields have to leave the native class. [The Stress-Tensor Bridge](stress-tensor-bridge.md)'s C11: "native single-valued fields on the quotient, read geometrically, carry none of the eight nontrivial McKay slots, so a candidate's matter fields must leave that class; on the quotient the demonstrated realization is through twisted bundles".
- Its flat connection enters only through the covariant derivative (§V), so the action has no dynamical gauge field, and its charge is a global phase charge with no potential to source ([Forces read](/files/tools/files/openwave/row/forces.md#common-threads), thread 3).
- On closed S³/2I, Gauss's law makes the total charge zero, while a slot's ground states carry any nonzero charge ([Particle: Electron](/files/tools/files/openwave/row/particle-electron.md#common-threads), thread 5).
- A common mass at the curvature scale is a shift of ξ, so it can't be told from the curvature coupling (row 30's thread 1; the Waves read's thread 4).
- About a rigid standing wave, the perturbation equation in the frame rotating with the wave has a first-order time derivative, so perturbations don't inherit a simple massive Klein-Gordon dispersion (row 30's thread 1).
- The charge problem. The full complex fields of the charged leptons' slots have no nontrivial degree sectors; in R₁ and R₂ the frozen dynamics doesn't conserve the degree; charge conjugation keeps the degree and reverses the Noether charge; and the degree has no continuous extension to the energy space ([Slot Degree Sectors](slot-degree-sectors.md) §§ II to V, with Proposition 5 and Corollary 10′; [row 1's thread 2](/files/tools/files/openwave/row/01/files/threads.md)).
- What the frozen action measures is blind to a global phase and to the central sign, so a phase or sign needs an observable that sees it (the Electron read's thread 2).

**Candidates.**
- Gauging the slot phase, with the field's dynamics not written in ([row 20's thread 1](/files/tools/files/openwave/row/20/files/threads.md), [row 29's thread 1](/files/tools/files/openwave/row/29/files/threads.md)).
- The two field contents the Slot Action's scope defers (§I): "one doublet whose covariants give the slot fields", and "one complex field on the cover, whose components fill every slot at once".

**Next test.** [Row 30's thread 1](/files/tools/files/openwave/row/30/files/threads.md): whether the long-wavelength spectrum about a ground-state family is of Klein-Gordon form despite the rotating-frame terms, and whether its effective mass can be told apart from the state's amplitude and frequency and from ξ, carrying Theorem 3.7 across amplitudes and levels. The question is tracked in [Issue #27](https://github.com/dmobius3/mode-identity-theory/issues/27). On the light side, row 29's thread 1 asks what would give a gauged slot field dynamics not written in. [Row 31's thread 1](/files/tools/files/openwave/row/31/files/threads.md), a 1/r potential well below R that binds another slot's wave, follows from the two.

---

## 2. Selection: states and sectors

Two questions of one kind: which state the process selects, and which sector is realized. The second is the Frontier's Selection problem.

### A state the process selects

Most rows wait on [row 4](/files/tools/files/openwave/row/04/), two links deep for many: rows 14 to 17 wait on row 13's nucleons, and row 13 on row 12's quarks ([Particle: Full Spectrum](/files/tools/files/openwave/row/particle-full-spectrum.md#what-every-row-waits-on)).

**Assets.**
- In the rigid slots of dist n ≥ 2, the ground states at charge N have right-SU(2) charges filling the ball |J| ≤ (n/2)|N|. In every rigid slot, a ground-state profile turned rigidly reaches every |J|/|N| from n/2 up (the Electron read's thread 4, derived there).

**Restrictions.**
- Addresses are not states: M8.3's 24 entries are single modes, and where they have an identity it is assigned ([Particle: Full Spectrum](/files/tools/files/openwave/row/particle-full-spectrum.md#common-threads), thread 1). The pre-registered null, p_A = 0.690, leaves the ×3 count uninformative about the slots.
- The isospin gate fixes the doublet component, not whether an entry is a lepton or a quark (the Full Spectrum read's thread 2).
- Inside the ball, the constrained minimizers are exactly the ground states, uniform in density. Lemma 2's limit step holds for N and not for J (the Electron read's thread 4).
- In the free theory, g = 0, the energy's infimum outside the ball is approached by moving charge to ever higher harmonics and isn't attained (the Electron read's thread 4).
- In flat three-space a localized stationary state of the frozen law vanishes, so at scales much smaller than R "no localized lump is expected here (INFERRED)" (Slot Action §VI item 7). [Row 4's thread 2](/files/tools/files/openwave/row/04/files/threads.md) asks for the bound on S³/2I that would make it a statement.

**Candidates.**
- A minimizer at fixed N and fixed J outside the ball ([row 4's thread 1](/files/tools/files/openwave/row/04/files/threads.md)).
- A particle at the level of the slot rather than a localized state (row 4's thread 3).

**Next test.** Whether a minimizer exists at fixed N and J with |J| > (n/2)|N|, on R₇ |J| > 2|N|: Theorem A's compactness argument, unchecked, where Lemma 2's limit step holds for N and not for J. Since the free theory attains nothing there, a minimizer would come from the quartic (row 4's thread 1; the Electron read's thread 4). The question is tracked in [Issue #26](https://github.com/dmobius3/mode-identity-theory/issues/26).

### Which sector is realized

**Assets.**
- The three flat connections, a theorem. Reading them as generations is an interpretation, kept apart from the theorem (the Full Spectrum read's thread 5).
- [The Möbius-to-ALE Bridge](mobius-ale-bridge.md): the carrier's sector reaches Galois Pair's bundles for Q and Q′ through a modification along the A₁ sphere.
- The degree classes 1 + 120ℤ and 49 + 120ℤ read off the Chern–Simons residues −1/120 and −49/120, the same pair the E₈ filling carries as tautological charges (row 1's "Degree mod 120 and the Galois Pair", [row 1's threads](/files/tools/files/openwave/row/01/files/threads.md)).

**Restrictions.**
- `gate:selection-rule`: why the realized wells, grids and exponents are selected rather than adopted ([Research Gates](../README.md)).
- The bridge doesn't select its modification: "Why $`\mathcal C`$ rather than $`\mathcal C'`$ or $`\mathcal C''`$, and what in the carrier would make the modification of §V" (§VIII).
- The carrier's realization is free: the conic band is the leading realization, not shown unique, and its width below the critical one and its pose relative to 2I stay free (the Research Frontier, Selection).
- Which vacuum carries which generation: "which vacuum carries which is still open" ([the framework](/files/framework/README.md#three-generations); [row 10's thread 1](/files/tools/files/openwave/row/10/files/threads.md)).

**Candidates.** None is named for the modification. Row 10's thread 1 lists what a pairing of vacua and generations would have to survive.

**Next test.** The bridge's §VIII parks its items with no next action named; the one it calls finite and not run is the band's Hopf projection: which special points of E the band's image covers at a given pose and u. A point s ≠ −u has a single preimage, "so the test is finite. Not run." It would say which special points the band's image reaches at a given pose and u; which pose and which modification are realized stays the selection question.

---

## 3. Interaction

Something acting between charges and slots: binding, decay, annihilation and a force. The rows ask one thing from several sides ([Particle: Full Spectrum](/files/tools/files/openwave/row/particle-full-spectrum.md#common-threads), threads 3 and 4; the [Forces read](/files/tools/files/openwave/row/forces.md#common-threads), thread 3).

**Assets.**
- The Yang-Mills page's SU(2), in linearized classical fluctuations.
- The Slot Action names the change in §VIII: "a motivated term coupling two sectors (the Surviving Ray's unposed mixed problem)".

**Restrictions.**
- The frozen action adopts "no term coupling two sectors", so its energy is a sum over slots, and products of stable single-slot states are stable but unbound (row 13).
- The weak sector is a coupling value read at 17/120 with the Standard Model's charged current, and the frozen action has no weak charged current ([row 10's thread 3](/files/tools/files/openwave/row/10/files/threads.md)).
- Charges are assigned: with Y adopted, the neutrinos' 0 and the quarks' thirds come by assignment (the Full Spectrum read's thread 6; row 1's thread 6, "Deriving $`Y`$ from $`2I`$").
- For colour, a global constraint would have to come through the non-Abelian Gauss law (the Forces read's thread 6).
- At the standard and Galois vacua no U(1) inside the Yang-Mills SU(2) commutes with the holonomy: "no U(1) is left unbroken there" (row 20's thread 1; the Forces read's thread 3).

**Candidates.**
- A term coupling slots. Each row asks something different of it: an annihilation channel (8), a decay that conserves what a weak decay conserves (9), an energy below the sum of the parts (13, 16, 17), a decay amplitude (18).
- Gauging the slot phase (direction 1), with a gauge kinetic term induced by charged slots, as vacuum polarization induces one, which would need a quantization and a charge unit (row 29's thread 1; direction 4).
- The topology of a gauge field, or of several slot fields together, neither of them classified (row 1's thread 5).
- One field on the cover (direction 1), or a field acting on the quarks' slots, an SU(3) the face stabilizer would have to supply ([row 22's thread 1](/files/tools/files/openwave/row/22/files/threads.md)).

**Next test.** [Row 13's thread 1](/files/tools/files/openwave/row/13/files/threads.md): a coupling motivated under the frozen action's discipline, with its own action frozen before a run, tested on whether a composite across slots comes out below the sum of its parts. The question is tracked in [Issue #30](https://github.com/dmobius3/mode-identity-theory/issues/30).

---

## 4. Physical normalization

Absolute scales, the map from mode to energy, and the routes to them ([Forces read](/files/tools/files/openwave/row/forces.md#common-threads), threads 5 and 7; the Waves read's thread 5).

**Assets.**
- One measured anchor per sector, with the topology supplying exponents, wells and ratios ([Calibration Structure](calibration-structure.md)).
- Along the ground states de/dN = ω, where e(N) is differentiable, the slot action's form of what M5 and M7 hold partly on ([row 3's thread 1](/files/tools/files/openwave/row/03/files/threads.md)).

**Restrictions.**
- The frozen action is classical: "Quantization is a separate choice" (Slot Action §IV item 10). Its one coupling is scaled out, and absolute energies "would make g₄ physical again and need a separately motivated value" (item 8).
- Of the unit constants, "None is predicted by MIT" ([the framework](/files/framework/README.md#inputs-and-calibration)).
- Quantization gives integers by construction, so it establishes none of them as a charge, a spin or a statistics (the Electron read's thread 3).
- Calibration closure: the two non-circular readings of the surface hierarchy disagree ([Research Frontier](/files/framework/README.md#research-frontier)).
- A common scale-dependent hierarchy can't give α and α_s opposite running: it fixes α/α_s² and α_s/α_W ([row 23's thread 1](/files/tools/files/openwave/row/23/files/threads.md), derived there).
- Under conventional quantization the slots' one quartic coefficient would run at rates set by their dimensions, the one-loop factor going from 10 on R₀ to 20 on R₈, so the common coefficient wouldn't survive it (row 23's thread 3).

**Candidates.**
- Conventional quantization, one route and not a universal prerequisite.
- Dimensional transmutation for a hadronic scale ([row 22's thread 2](/files/tools/files/openwave/row/22/files/threads.md)).
- An R not read off the measured Λ ([row 26's thread 1](/files/tools/files/openwave/row/26/files/threads.md), [row 28's thread 1](/files/tools/files/openwave/row/28/files/threads.md)).

**Next test.** Two, and neither waits on the other. On the particle side, row 3's thread 1: de/dN = ω measured on a state the dynamics returns. Reading it as a rest energy needs a quantization, and [row 30's thread 2](/files/tools/files/openwave/row/30/files/threads.md) asks whether it carries over to a mass once one is chosen. On the cosmological side, row 28's thread 1: an R with its own error budget, on which Λ's coefficient test waits; [The R Problem](r-problem.md) tracks the routes, and row 23's thread 2 asks for one evaluation scale chosen on grounds other than the comparison, which bears on the α route.

---

## 5. Gravitational sourcing

A source for the metric: the stress tensor, the metric's response, and Λ as physical ([Forces read](/files/tools/files/openwave/row/forces.md#common-threads), threads 1, 4 and 6).

**Assets.**
- The static-domain equation, (3 − k²)Ψ/R² = 4πG δρ, is invertible on the quotient: at n = 0 it reads 3Ψ/R² = 4πG δρ, and the quotient admits no level between 0 and 12 ([row 26's thread 2](/files/tools/files/openwave/row/26/files/threads.md)). Holding the radius fixed separately removes the homogeneous density perturbation, under [Static-Domain Stability](static-domain-stability.md) §IV's assumptions (the same thread).

**Restrictions.**
- [The Stress-Tensor Bridge](stress-tensor-bridge.md) has "no bridge leg derived (no X→g_eff, no X→T_eff, no action)", and the slot action's stress tensor "is not fed back to the metric" (Slot Action).
- On MIT's static domain a fluid gives ΛR² = 3 − 2/(1 + w). On the bridge's branches (a) and (c), with Einstein's equations on the static metric and the potential's zero fixed with the class, the bridge bounds a whole source of its scalar class at 3/2, below de Sitter's 3, and the frozen slot fields alone would give 3/2 (the Forces read's thread 4).
- No barotropic perfect fluid with ρ₀ + p₀ > 0 passed the fixed-radius check as the static source (the Frontier's recorded nulls).
- `gate:galactic-curvature-sourcing`, for row 19's galaxies: what sources the curvature K_g at galactic scale ([Research Gates](../README.md)).
- Einstein's equations are imported, so the Newton limit and the post-Newtonian parameters are inherited, and "Newton's constant stays measured" ([the spectrum index](/files/spectrum/README.md)).
- A second-order operator on symmetric 2-tensors that keeps the domain's symmetry can meet one invariant full rotations don't allow, which splits the eigenvalues of its transverse-traceless symbol by direction; a candidate built with a further homogeneous tensor of $`A_5`$'s symmetry declares whether it carries it ([the Propagation Theorem's note of 2026-12-13](propagation-theorem.md#iv-what-it-does-not-close)).

**Candidates.** The bridge's variational route, R6, preferred for the construction step and gated by `gate:variational-independence-bar`.

**Next test.** On R6, a candidate action motivated apart from its target, tested on whether its metric variation supplies an admissible source: on static placements, one that meets the fixed-radius condition at second order, outside the barotropic class excluded so far. The completion is the Frontier's: a map from the realized budget state to a stress tensor with a declared metric placement, its three legs (a static source, an effective propagation and an effective source) each derived. `gate:amplitude-stress-tensor-dictionary` is open, its construction parked since 2026-09-24.

---

## 6. Substrate to effective space

From the static quotient to the space light crosses ([Waves read](/files/tools/files/openwave/row/waves-quantum-emergence.md#common-threads), thread 6). It gates cosmological propagation and effective-space realization, branch (b) of the bridge among them, which needs an effective propagation that admits a metric. It doesn't gate the local particle tests: each row's own test is local, and an orbit at n = 1000 sits some 30 orders of magnitude inside πR/10.

**Assets.**
- The [Propagation Theorem](propagation-theorem.md): a carrier inside its class, metricized with the domain's symmetry, has round slices.
- [Step Two](molien-step-two.md)'s prescription P1, each Molien shell on the sky as an isotropic flat-space field.
- The signed curl spectrum (direction 1), as mathematics.

**Restrictions.**
- "Flat slices therefore need a carrier outside that class, a representative that gives up the symmetry on an open patch, or no such metricization" ([CMB Anomalies](/files/cosmos/files/cmb-anomalies.md#v-the-curvature-scale) §V).
- P2, light crossing S³/2I itself, would make the sky repeat under 2I, which the circle search rules out (Step Two).
- The projection is "a spatial projection from the static quotient to fields on flat effective space, which MIT does not derive and whose search through the existing geometry is closed" ([The R Problem](r-problem.md)).
- The first-order Maxwell system with a local linear constitutive law that keeps the domain's symmetry, which the Waves read's thread 6 places in the Propagation Theorem's "named open case", has only round sheets: for a 1-form field the case closes by counting ([the theorem's note of 2026-12-13](propagation-theorem.md#iv-what-it-does-not-close)).

**Candidates.** The bridge's route for the spatial projection, R7, beside R6 and not gated by it, with every candidate declaring the fluctuation map it induces ([The Stress-Tensor Bridge](stress-tensor-bridge.md)).

**Next test.** On R7, a spatial projection with the fluctuation map it induces, including whether it carries the signed curl information [row 29's thread 3](/files/tools/files/openwave/row/29/files/threads.md) asks about.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
