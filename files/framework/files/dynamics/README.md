<a id="top"></a>
| **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# 🌊 Wave Dynamics

<img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/Unified_Slot_Action.png?raw=true" width="100%" alt="Dynamics">

Dynamics is one problem with two halves: how the wave content moves, and how that motion sources geometry. The first half now stands on a fixed geometry, as an effective theory rather than the framework's matter action: on $`\mathbb{R} \times S^3/2I`$, fields carrying the eight nontrivial representations of $`2I`$, its McKay slots, move under one common action whose self-interaction is the [Surviving Ray](../bedrock/files/surviving-ray.md)'s density interaction. The paper below proves what that action supports, with OpenWave's adjudicated record beside its theorems, and the tracker under it holds the pages that feed the paper its numbers.

---

## 📗 [Standing-Wave Branches](files/standing-wave-branches.md)

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/swb-hero.png?raw=true" width="99%" alt="Three ranges. The eight slots on the affine E8 graph, five rigid whose ground states are the lowest-level family, all spectrally stable, and three soft. At small amplitude, the thirteen critical orbits in R4 and R5, six spectrally stable from the coherent orbit to the hexagon and seven unstable. At finite amplitude, numerical on OpenWave, nine branches born elliptic followed to their slots' gaps: two Elliptic at every sampled amplitude, three with a bracketed change of type, four ending at the instruments' limits"></p>

**The Standing Waves:** Under that action, every slot has an orbitally stable set of ground states at each nonzero charge, and in five of the slots the set is an explicit family whose every member is spectrally stable. In the three soft slots each nondegenerate critical orbit of a reduced quartic carries a branch of standing waves at small amplitude, whose slow spectrum there the quartic gives at first order, the type settled at every critical orbit found. In two of those slots the quartic is an increasing affine function of the Surviving Ray's top multipole, and its two ends differ: the minimum, the coherent orbit, carries the ground states at small charge, and the hexagon, where it attains its maximum, a branch spectrally stable at small amplitude, its orbital stability open. Past small amplitude, OpenWave's numerical continuation classifies two branches elliptic at every sampled amplitude up to their slots' spectral gaps, brackets three changes of type, and ends four with points left unclassified.

>[![Standing-Wave Branches](https://img.youtube.com/vi/EkHsHrlqi-U/mqdefault.jpg)](https://youtu.be/EkHsHrlqi-U)
>
>*Video: [Standing-Wave Branches](https://youtu.be/EkHsHrlqi-U)*

---

### 📒 [Slot Action](../working/files/slot-action.md)

**The Action:** One action for all eight slot fields, chosen without using any outcome it would be tested against and frozen before the runs that test it: each field moves by the wave equation of its flat bundle, and its self-interaction is the density quartic, the only common quartic built from the fibre metric alone. Its elements are adopted, two of them, the minimal curvature coupling and the density quartic, motivated rather than derived; it is the effective theory the runs use, and it settles the lowest-level branches of five slots without a run.

### 📒 [Slot Ground States](../working/files/slot-ground-states.md)

**The Ground States:** Every slot field has lowest-energy states at each fixed nonzero charge, standing waves whose set is orbitally stable. In the five rigid slots they are exactly the lowest-level family, with the whole linear spectrum about each member on the imaginary axis; in two of the soft slots, at small charge, they form the branch through the coherent orbit.

### 📒 [Soft-Slot Branches](../working/files/soft-slot-branches.md)

**The Branches:** In the soft slots every critical orbit of the reduced quartic that is nondegenerate up to its symmetry continues to a branch of standing waves at small amplitude, and the quartic gives the branch's slow spectrum there at first order and settles its type in four cases: unstable where the slow motion is hyperbolic, stable at a nondegenerate minimum, and spectrally stable at a maximum and, under the page's zero-mode hypothesis (Z), at an elliptic saddle with Krein-definite frequencies. The page classifies the orbits it treats in exact or interval arithmetic, the Surviving Ray's census among them.

### 📒 [Hamiltonian–Krein Identification](../working/files/hamiltonian-krein-identification.md)

**The Count:** Along a branch of standing waves, the number of unstable and Krein-negative eigenvalues is $`n(L) - n(D)`$, the stationary operator's negative index less the energy's on the generalized kernel, and it changes only where eigenvalues of the linearization pass through zero. At a regular transversal crossing the symplectic form sorts the crossing directions three ways, and only one of them, a pair passing between real and imaginary, changes the type.

### 📒 [Slot Dynamics Census](../working/files/slot-dynamics-census.md)

**The Census:** The status of the branches at every certified critical orbit in one place, under a definition of done fixed before its runs; it closed on 2026-11-10. Past small amplitude, the runs from M8.15 to M8.19 followed nine branches born elliptic to their slots' spectral gaps on two instruments: two end elliptic throughout, three change type at located amplitudes, and four end at the instruments' limits, with no type claimed where they could not read. Every persistence test that ran held, as finite-time evidence, and at two orbits persistence stays untested. These are numerical verdicts, so finite amplitude is still open as mathematics. MIT's own computation of the open items is kept beside the record, outside M8.

### 📒 [Slot Dynamics in Time](/files/tools/files/openwave/files/m8-20/README.md)

**The Evolution:** How the branches move in time under the frozen slot action. The first step is an instrument built to keep the continuous symmetry: M8.16.1's Galerkin discretization with a time arm that keeps the phase, right-SU(2) and, in the quaternionic slots, Sp(1) charges exactly in exact arithmetic, and the instrument's cubic computed by FFT once it agrees with the instrument's own. The question it serves is whether the small-amplitude spectral types predict the response to perturbation. The arm's qualification on OpenWave, M8.20, qualified no slot ([#771](https://github.com/openwave-labs/openwave/pull/771)); its successor and the arm's last qualification, [M8.20.1](/files/tools/files/openwave/files/m8-20-1/README.md), qualified it in R₁, R₂, R₃ and R₅ and not in R₄, which is not offered to the arm again ([#797](https://github.com/openwave-labs/openwave/pull/797)). The branches' dynamics are M8.21's, drafted only in those four slots. MIT's own work on the stop in R₄, outside M8, is in [its record](../working/files/scripts/soft-slot-dynamics-r4/RECORD.md): a synthetic linearization that drifts in time does not make the pattern the record shows at C3 at the drift sizes tested; C3 read again at finer steps shows a spread that falls with the step, while read backward neither half is spread against the other; and read along fresh directions, forward and backward together, C3 gives the triple with its centre agreeing in five of seven sets, but in the other two a slow mode is fitted too weakly to count, so that read stops. Read forward again along those seven sets and the record's, each direction paired to excite the forward-decaying triple as well, C3 gives the triple with its centre agreeing in all eight; weak excitation of that triple along M8.20.1's draw is inferred as a contributor to the stop, not separated from the paired draw's normalization.

### 📒 [Slot Degree Sectors](../working/files/slot-degree-sectors.md)

**The Sectors:** Which topological classes the slot fields have on S³/2I. The charged leptons' full complex slot fields have one class each; R₁ has one for each degree in 1 + 120ℤ, and R₂ one for each in 49 + 120ℤ. The frozen dynamics can change the R₁ and R₂ degrees at arbitrarily small energy, so the degree is no conserved charge; and at fixed nonzero charge every degree sector comes arbitrarily close to the same least energy.

### 📒 [Slot Relation](../working/files/slot-relation.md)

**The Energies:** What MIT says the energies of stable states across the eight slots obey, the relation the last row of OpenWave's M8 success ladder asks for. It was registered before any derivation, with three declared routes; none yields a relation, so none is filed, and a dynamics can still aim at the ladder's other rows without it.

---

## 🏄‍♂️ Collaboration on OpenWave

[![OpenWave](/files/assets/openwave-banner-graphite.svg)](/files/tools/files/openwave/)

[OpenWave Tracker:](/files/tools/files/openwave/) The runs these pages cite are filed with OpenWave, an open-source physics simulator: each is pre-registered and frozen before it goes, and the maintainer reproduces or adjudicates the result in public review. The program asks whether any reasonable action on $`S^3/2I`$ carries a common finite-amplitude branch or stability structure across the eight slots.

---

| **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
