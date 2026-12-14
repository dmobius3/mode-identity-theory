<a id="top"></a>
| **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# 🧩 Contributing

Mode Identity Theory has open problems in geometry, analysis, representation theory, cosmology and particle physics. They're sorted the way the repository is: [framework](/files/framework/), [dynamics](/files/framework/files/dynamics/), [cosmos](/files/cosmos/) and [spectrum](/files/spectrum/), then two problems in pure geometry, then the simulator the runs are filed with. Each entry states what is already proved, what is open, what would count as closing it, and where the source lives. Most can be worked on without accepting the physical interpretation; the entries that ask for something new to be proposed carry an admission rule. [The Research Roadmap](/files/framework/files/working/files/research-roadmap.md) maps what the physical development waits on. To start somewhere small, take [the first self-intersection width](#the-first-self-intersection-width).

**A negative result is a result.** Declare the class you are working in before you compute, and do not tune a functional, extension, operator, pose or threshold after seeing whether it helps the theory. A no-go theorem, or a pre-registered test that fails, closes a problem as surely as a positive answer.

**How a check runs here.** The [fixed-edge stability check](/files/framework/files/working/files/fixed-edge-check.md) is a complete example: terms frozen before the run, two blind rooms that derived the result without seeing its source, an independent maintainer, and the outcome recorded whichever way it went. It reproduced, and its record says what the check could not see.

**How to take part.** Post in [Discussions](https://github.com/dmobius3/mode-identity-theory/discussions) or open an [Issue](https://github.com/dmobius3/mode-identity-theory/issues), with a write-up or a script. The text here is licensed CC BY 4.0 and the code MIT, so you can build on any of it with attribution. The scripts run on Python 3.13; [`requirements.txt`](/requirements.txt) lists the packages they need, at the versions the recorded runs used. An AI agent should start with [For AI Agents](#for-ai-agents).

<a id="framework"></a>
## 📐 Framework

The [framework](/files/framework/)'s carrier is a Möbius band in the projective layer of the three-sphere, and the [bedrock](/files/framework/files/bedrock/) papers put operators on it and on the quotient $`S^3/2I`$. Both problems here use the band.

**The band.** Write $`S^3`$ as the unit quaternions, with the binary icosahedral group $`2I`$ (order 120) acting by left multiplication, and let $`\Sigma`$ be the great 2-sphere of purely imaginary quaternions. Pick orthonormal $`N, e \in \Sigma`$. For $`0 < W < \pi/2`$ let $`D(W) \subset \Sigma`$ be the double lune of points within longitude $`W`$, about the poles $`\pm N`$, of the great circle through $`N`$ and $`e`$. Its quotient $`M(W) = D(W)/\{\pm 1\}`$ is a Möbius band embedded in $`\mathbb{RP}^3 = S^3/\{\pm 1\}`$, pinched to a point $`p_c`$, the cone point, at the image of $`\pm N`$, where two sectors meet. On a sphere of radius $`R`$ the widths run up to $`\pi R/2`$. The Laplacian on sections of the band's orientation line bundle, equivalently functions on $`D(W)`$ that are odd under $`x \mapsto -x`$, with the Neumann condition on the edge, has more than one self-adjoint realization at $`p_c`$: the Friedrichs realization, which decouples the two sectors there and which the framework adopts, and transmitting ones that couple them.

>### Can a natural sampling operator produce the first positive mode

**Setting.** A field on $`S^3/2I`$ in an irreducible representation $`\tau`$ of $`2I`$ is a section of the flat bundle $`E_\tau`$, and the band maps into $`S^3/2I`$ by a map $`f`$. A sampling operator takes such fields to sections of $`f^*E_\tau \otimes \mathcal{L}`$ on the band, where $`\mathcal{L}`$ is its orientation line bundle. In the Friedrichs realization the band's Laplacian on these sections has $`2/R^2`$ as its first positive eigenvalue, and its eigenspace carries the single profile $`\sin(y/R)`$, up to a sign that flips at the cone point, times the fiber; $`y`$ is arclength along the band's core, measured from its equator arc.

**Question.** Fix a class of sampling operators: differential of order at most $`k`$, built from the band's geometry and the field alone, one construction for every $`\tau`$. Does any nonzero operator in the class send each of the eighteen ambient harmonic blocks of [the transfer run](/files/framework/files/working/files/first-positive-transfer.md#i-the-question-as-frozen), two for each irreducible of $`2I`$, into the first positive eigenspace? If none does, prove it. For a declared $`k`$ this is finite-dimensional linear algebra.

**Already known.** No nonzero local operator can do this for every ambient eigenfield: a field supported near one point samples to a section supported near that point's preimage, and no nonzero element of the eigenspace has small support. So the question is about finitely many blocks. For those, the two natural operators, restriction and the normal derivative normalized at unit radius, both leak out of the eigenspace: in a blind run, neither kept any of the eighteen inside it.

**What does not count.** Composing a sampler with the spectral projector onto the eigenspace. That assumes the projection the question asks to derive.

**What counts.** An operator in a declared class with the property, or a no-go theorem for the class; the no-go direction is probably the more reachable.

**Why it matters.** The framework's scaling law is a conditional theorem whose weight sits on exactly this projection, which is currently an adopted premise. A positive answer would also reopen the framework's choice of sampler.

**Skills:** representation theory of finite groups, spectral geometry. **Difficulty:** research. **Source:** [the scaling law](/files/framework/files/working/files/scaling-law-uniqueness.md#whats-closed); [the transfer run](/files/framework/files/working/files/first-positive-transfer.md); [The Projective Carrier](/files/framework/files/working/files/projective-carrier.md#ii-lemma-1-the-central-sign-restricts-to-the-möbius-holonomy), §II and §XI, 1d.

>### Can the band's width be selected without a new scale

**Setting.** The band $`M(W)`$ is unbent, and its width $`W`$ is free in $`(0, \pi R/2)`$. With its edge held fixed it is a strictly stable critical point of area at every width, among variations that keep the cone point's shape: that is the check reproduced blind above. It also has the least area of any Lipschitz map of a Möbius band with the same boundary map whose core generates $`\pi_1(\mathbb{RP}^3)`$, and ties only with maps that cover it once ([Propositions 7 and 8](/files/framework/files/working/files/projective-carrier.md#ix-fixed-edge-stability)); since each width has its own edge, this selects no width either.

**Already known.** With the edge free, the standard membrane energies without spontaneous curvature, surface tension, line tension, and bending of Willmore or Canham-Helfrich type, select neither the band nor its width. Line tension opens the cone point's pinch at first order. With the pinch held and zero sheet tension, the conic bands are the least-energy unbent bands and $`W`$ is a flat direction; neither of those two conditions is derived. A boundary law can make the widths discrete: if each of the edge's two loops is mapped onto itself by a deck transformation of $`\mathbb{RP}^3 \to S^3/2I`$ other than the identity, the band is conic and its width and pose lie in a finite family ([Proposition 3.2](/files/framework/files/working/files/projective-carrier.md#iv-proposition-3-no-zero-bending-band-has-a-smooth-geodesic-edge)), but nothing on record grounds that law. The width at which the band's image in $`S^3/2I`$ first meets itself has one largest value over poses, $`\tfrac12\arctan(3 - \sqrt5)\,R`$, at a band of that family ([The First Self-Intersection Width](/files/framework/files/working/files/self-intersection-width.md)); it was computed with no ground declared, so a law that chose by it would postdate its values.

**Question.** Find an independently motivated geometric functional or boundary law with an isolated critical width, or prove that no functional in a stated natural class has one.

**Admission rule.** A functional can always be built backward to make any chosen width critical. One counts only if it is motivated independently of the result, declared with its class and parameters before its dependence on $`W`$ is computed, introduces no new fitted scale, and gives a consequence beyond $`W`$. A no-go in a stated class needs no rule.

**Skills:** geometric analysis, calculus of variations. **Difficulty:** advanced; post the proposal before computing. **Source:** [Carrier Edge Regimes](/files/framework/files/working/files/carrier-edge-regimes.md); [the bar for a variational principle](/files/framework/files/working/files/postulate-bridge.md#dynamical-direction); [The Projective Carrier](/files/framework/files/working/files/projective-carrier.md#xi-the-ruling), §XI, 1b and 1c.

## 🌊 Dynamics

The [dynamics](/files/framework/files/dynamics/) stand on one effective theory, [the Slot Action](/files/framework/files/working/files/slot-action.md): fields carrying the eight nontrivial irreducible representations of $`2I`$, its McKay slots, on $`\mathbb{R} \times S^3/2I`$, under one common action chosen and frozen before the runs that test it. It's the theory the runs use, not the framework's matter action. For a slot $`\rho`$ the field $`\psi`$ is a section of the flat bundle $`E_\rho`$ over $`X = S^3/2I`$, of volume $`V`$, and it moves by

```math
\frac{1}{c^2}\,\partial_T^2\psi \;-\; \Delta\psi \;+\; g_4\,\lvert\psi\rvert^2\psi \;=\; 0 , \qquad g_4 > 0 ,
```

where $`-\Delta`$ has levels $`k(k+2)/R^2`$, $`k \ge n = \mathrm{dist}(\rho)`$. It conserves the energy $`E`$, the charge $`N = c^{-2}\int_X \mathrm{Im}(\psi^\dagger\partial_T\psi)\,dV`$ and three right-SU(2) charges $`J`$, from the right translations, the isometries of $`X`$. At every nonzero charge the energy has minimizers, the ground states: standing waves $`e^{i\omega T}\psi`$ whose set is orbitally stable. In the five rigid slots, $`R_1, R_3, R_6, R_7`$ and $`R_8`$, where $`\rho`$ is $`\pi_n`$ restricted to $`2I`$ with $`n \le 5`$, they are the lowest-level family $`\psi_v(x) = \pi_n(x)\,v`$, with $`\omega^2 = c^2\big(n(n+2)/R^2 + g_4\lvert v\rvert^2\big)`$.

>### Is there a ground state outside the ball

**Setting.** Take a rigid slot of dist $`n \ge 2`$, such as $`R_7`$, the slot the Mass Spectrum assigns the electron, and normalize the right-SU(2) charges as $`J_a = c^{-2}\int_X \mathrm{Re}(\partial_T\psi^\dagger\,\delta_a\psi)\,dV`$, with the right translations' generators $`\delta_a`$ taken so that the spin operators $`S_a`$ have their standard eigenvalues. On a ground state $`J = (\omega V/c^2)\langle v, S\,v\rangle`$ and $`N = (\omega V/c^2)\lvert v\rvert^2`$, so the ground states at charge $`N`$ fill the ball $`\lvert J\rvert \le (n/2)\lvert N\rvert`$, and inside it the minimizers at fixed $`N`$ and $`J`$ are exactly the ground states with that $`J`$.

**Question.** At fixed $`N \ne 0`$ and fixed $`J`$ with $`\lvert J\rvert > (n/2)\lvert N\rvert`$, on $`R_7`$ $`\lvert J\rvert > 2\lvert N\rvert`$, is the infimum of the energy attained? If it is, what are the minimizers, and is their set orbitally stable? If not, how do minimizing sequences lose compactness?

**Already known.** States outside the ball exist: a ground-state profile turned rigidly by right translation solves the field equation with uniform density, at every $`\lvert J\rvert/\lvert N\rvert`$ from $`n/2`$ up. Whether any minimizes is open. In the proof of the ground states' existence, the step "The charge passes to the limit under strong-times-weak convergence" holds for $`N`$ and not for $`J`$, which pairs the momentum with a derivative of the field. In the free theory, $`g_4 = 0`$, the infimum outside the ball is $`\omega_n\lvert N\rvert + 2\big(\lvert J\rvert - \tfrac n2\lvert N\rvert\big)`$, with $`\omega_n = \sqrt{n(n+2)}`$ in units $`R = c = 1`$, approached by moving charge to ever higher harmonics and not attained. A minimizer would have to come from the quartic.

**What counts.** A proof either way on $`R_7`$, or on every rigid slot of dist $`n \ge 2`$, with any computation rerunnable.

**Why it matters.** Most of OpenWave's particle rows wait on a state the process selects ([row 4](/files/tools/files/openwave/row/04/)), and [row 4's thread 1](/files/tools/files/openwave/row/04/files/threads.md) names this minimization as the first place to look for a stable state that isn't a ground state.

**Skills:** calculus of variations, concentration compactness, representation theory of SU(2). **Difficulty:** research. **Source:** [Slot Ground States](/files/framework/files/working/files/slot-ground-states.md), Lemma 2 and Theorems A and B; [the Electron read](/files/tools/files/openwave/row/particle-electron.md#common-threads), thread 4; [row 6's recon](/files/tools/files/openwave/row/06/files/recon_2026-12-09.md), Finding 2, for the normalization.

>### Does a mass come out of the process

**Setting.** Take a member $`e^{i\omega T}\psi_v`$ of a rigid family and write $`\psi = e^{i\omega T}(\psi_v + \zeta)`$. In the frame that rotates with the wave the linearized equation is

```math
\frac{1}{c^2}\left(\partial_T^2\zeta + 2i\omega\,\partial_T\zeta\right) + L\zeta = 0 ,
```

with a first-order time derivative and a real-linear stationary operator $`L`$. The action adopts no mass: its free levels are $`\omega^2/c^2 = k(k+2)/R^2`$.

**Already known.** The whole spectrum lies on the imaginary axis. On the lowest level its frequencies are $`0`$; $`2\omega`$, $`n`$ times, from the complex directions orthogonal to $`v`$; and $`(4\omega^2 + 2g_4c^2\lvert v\rvert^2)^{1/2}`$, from the direction of $`v`$. Their squares differ by $`2g_4c^2\lvert v\rvert^2`$, a splitting set by the amplitude alone, apart from the common $`4\omega^2`$. Off the lowest level the eigenvalues are imaginary and none is zero. With the first-order time derivative, perturbations don't inherit a simple massive Klein-Gordon dispersion. A common mass at the curvature scale is a shift of the curvature coupling $`\xi`$, which the action holds at 0, so it can't be told apart from $`\xi`$; and which label counts as the wavenumber moves an $`m^2`$ read off a ladder by $`1/R^2`$.

**Question.** Across levels, is the spectrum about a rigid family of Klein-Gordon form, despite the rotating-frame terms? If a branch is, can its mass be told apart from the state's amplitude and frequency, and from $`\xi`$? If none is, what form does it take?

**What counts.** The spectrum worked out across levels for one rigid slot, exactly or by certified computation, with code anyone can rerun, and its reading: a branch with a mass told apart from amplitude, frequency and $`\xi`$, or a proof that none has one.

**Why it matters.** The action adopts no mass, and OpenWave's row 30 asks for $`\omega^2 = k^2 + m^2`$ to emerge for matter waves ([row 30](/files/tools/files/openwave/row/30/)). A mass returned by fluctuations about a selected state would come out of the process instead of being written into the law. The Slot Action isn't the framework's matter action, so it would be a mass of the effective theory, a step short of matter.

**Skills:** linearized stability, spectral theory, harmonic analysis on SU(2). **Difficulty:** research. **Source:** [the standing-wave paper](/files/framework/files/dynamics/files/standing-wave-branches.md), Theorem 3.7 and § 4.1; [the Slot Action](/files/framework/files/working/files/slot-action.md), §IV items 4, 5 and 8 and §VIII; [row 30's thread 1](/files/tools/files/openwave/row/30/files/threads.md) and its [recon](/files/tools/files/openwave/row/30/files/recon_2026-12-11.md), Finding 3.

## 🪐 Cosmos

The [cosmos](/files/cosmos/) is the same space seen whole: a three-sphere of radius $`R`$, with no boundary. One problem here waits on data, the other on a number.

>### Score the Euclid predictions when the data arrive

Five predictions were deposited on Zenodo before Euclid's first data release, each with its scoring rule. Row IV, a ceiling on the stellar mass function at $`z \gtrsim 10`$, was the one row expected at DR1-Foundation, released 12 November 2026; the other four read cosmology-derived products in the full DR1, expected 16 June 2027, a date ESA calls tentative. Row IV's translation to galaxies runs through the standard deep-MOND relation, conditionally. Row II, the $`a_0(z)`$ evolution, reaches DR1 only through galaxy-galaxy lensing, which bears on it only under a relativistic completion the framework hasn't supplied; without one the row defers to DR2 and external kinematics, and isn't counted. Each row is scored against the latest version of the card deposited on Zenodo before the first data capable of scoring it appear. An independent scoring, including a null or a falsification, counts.

**Skills:** galaxy surveys, cosmological data analysis. **Opens:** Row IV now, on the first measurement that meets its rules; Rows I, III and V with the full DR1. **Source:** [the Euclid DR1 card](/files/cosmos/files/euclid-dr1.md).

>### How big is the sphere

**Setting.** The band's first positive level, $`\Lambda_\text{top} = 2/R^2`$, is the framework's spectral seed for the cosmological constant; the Gauss lift and the imported de Sitter normalization carry it to $`\Lambda_\text{ref} = 3/R^2`$. That gives a number only with $`R`$ fixed from somewhere else. A route that reads $`R`$ off $`\Lambda`$, or off a CMB scale that itself needs $`R`$, is circular or not independent.

**Already known.** Of the routes on record, the de Sitter route is circular, the CMB's Molien gap doesn't determine $`R`$ on its own, and the L-ratio route is dead. The coupling route reads $`R \approx 6.1`$ Gpc off the measured $`\alpha`$ at $`q^2 = 0`$, independently of $`\Lambda`$ and the CMB, and puts $`\Lambda_\text{ref}`$ about 23% below the measured value. Its $`R`$ is the $`\alpha`$ formula's 0.44% residual read through a 60-power lever: read at the $`Z`$ mass, the same lever puts $`\Lambda_\text{ref}`$ near 47 times the measured value, and no page states that residual's uncertainty apart from the comparison it would score. The mass spectrum gives a coarser cross-check, near 20 Gpc from the electron-muon pair and 10.5 Gpc from the muon-top pair; whether that displacement is the inversion's conditioning or a real disagreement is open. So the coefficient test, $`\Lambda_\text{obs}R^2 = 3`$ with a departure beyond 5σ falsifying it, is unscored.

**Question.** A route to $`R`$ that brings its own error budget, with every choice its reading depends on, the scale at which a coupling is read among them, fixed on grounds independent of the comparison with $`\Lambda`$ and frozen before the scoring run, and with its radius disjoint from the de Sitter relation. Or a decision on whether the routes' displacement is conditioning or a structural inconsistency.

**Admission rule.** A route counts only if its choices and its error budget are declared before its $`R`$ is compared with $`\Lambda`$.

**Why it matters.** With an independent $`R`$ and its uncertainty the coefficient test can score, and $`\Lambda_\text{ref} = 3/R^2`$ becomes a conditional output checked against the measured value instead of a tautology. The [spectrum](/files/spectrum/) index calls the masses' $`R`$, 10.5 to 20 Gpc against about 5.4 Gpc read back from the measured $`\Lambda`$, the framework's largest internal tension. $`R`$ also fixes the Molien shells' wavenumbers, though not where they land on the sky: that takes a spatial projection the framework doesn't derive.

**Skills:** cosmology, quantum field theory, error analysis. **Difficulty:** research. **Source:** [The R Problem](/files/framework/files/working/files/r-problem.md), its routes and coefficient test; [the Cosmological Constant](/files/cosmos/files/cosmological-constant.md#v-the-open-radius), §V; [R from the mass spectrum](/files/framework/files/working/files/r-from-mass-spectrum.md); [row 28's thread 1](/files/tools/files/openwave/row/28/files/threads.md).

## 🌈 Spectrum

The [spectrum](/files/spectrum/) is the near boundary of the same space: the fields, particles and forces the framework reads off $`S^3/2I`$.

>### Can two slots act on each other

**Setting.** The Slot Action (Dynamics, above) gives each slot its own field and adopts "no term coupling two sectors", so its energy is a sum over slots: products of stable single-slot states are stable but unbound, and nothing annihilates, decays or binds across slots.

**Already known.** The Slot Action names the change in §VIII, "a motivated term coupling two sectors (the Surviving Ray's unposed mixed problem)", which would be a new selection, frozen afresh on its own page. Its §I defers two other field contents, a doublet whose covariants give the slot fields and "one complex field on the cover, whose components fill every slot at once"; either "would need its own action, frozen under the same discipline". The frozen action has no dynamical gauge field; the framework's gauge content is a linearized gap on the gauge modes ([Yang-Mills](/files/spectrum/files/yang-mills.md)), and a gauge field acting on the quarks' slots would be one candidate. OpenWave's rows ask different things of a coupling: an annihilation channel (row 8), a decay that conserves what a weak decay conserves (row 9), an energy below the sum of the parts (rows 13, 16 and 17), a decay amplitude (row 18).

**Question.** A term coupling two slots, or a field content that couples them, under the Slot Action's discipline, with its action frozen before a run: does a composite across slots come out below the sum of its parts?

**Admission rule.** [The Slot Action's discipline](/files/framework/files/working/files/slot-action.md#iii-the-discipline): the term is motivated independently of the binding it is tested on, read from a named object of the framework, one common law with no per-slot constant and no new scale, and frozen in a commit before the run. A no-go in a stated class needs no rule.

**Why it matters.** Interaction is the one need of OpenWave's rows that the [Research Frontier](/files/framework/README.md#research-frontier) doesn't count among its problems ([the Research Roadmap](/files/framework/files/working/files/research-roadmap.md#3-interaction), direction 3). One term could serve several rows.

**Skills:** classical field theory, representation theory of finite groups, nonlinear waves. **Difficulty:** advanced; post the proposal before computing. **Source:** [the Slot Action](/files/framework/files/working/files/slot-action.md), §§ I, III and VIII; [the Full Spectrum read](/files/tools/files/openwave/row/particle-full-spectrum.md#common-threads), thread 3; [row 13's thread 1](/files/tools/files/openwave/row/13/files/threads.md).

>### Can the hypercharges be derived from 2I

**Setting.** [The Mass Spectrum](/files/spectrum/files/mass-spectrum.md) gives each of its 24 entries a color channel from the $`Z_3`$ face decomposition and a weak isospin $`T_3 = \pm 1/2`$ from its Coxeter–Galois gate. Its electric charges then follow from $`Q = T_3 + Y/2`$, with the Standard Model's hypercharges of the left-handed doublets adopted: $`Y = -1`$ for the leptons and $`+1/3`$ for the quarks.

**Already known.** Apart from the adopted $`Y`$, the ingredients are representation-theoretic. The $`Z_3`$ decomposition alone can't fix the sign of the thirds, since every irreducible representation of $`2I`$ is self-conjugate; other structure in the framework isn't excluded. The $`T_3`$ gate is bespoke, its rule written knowing the answers.

**Question.** Derive $`Y`$, or at least the sign of the quarks' thirds, from $`2I`$ and structure the framework already has, in a class declared before comparing with the Standard Model's values; or prove that no construction in a stated class can.

**What counts.** A derivation in a declared class, or a no-go for one.

**Why it matters.** Electric charge in the framework is declared: $`T_3`$ from a gate, the color channels from $`Z_3`$, $`Y`$ adopted ([row 1](/files/tools/files/openwave/row/01/)). A derived $`Y`$ would make the charges an output of the group. It is a research target for the Mass Spectrum and moves no OpenWave row on its own, since the rows ask for a charge the process returns.

**Skills:** representation theory of finite groups, spin geometry. **Difficulty:** research. **Source:** [the Mass Spectrum](/files/spectrum/files/mass-spectrum.md#4-weak-isospin-from-the-coxeter-galois-gate), §IV.4; [row 1's thread 6](/files/tools/files/openwave/row/01/files/threads.md) and its [recon](/files/tools/files/openwave/row/01/files/recon_2026-12-08.md), option C.

## ♾️ Möbius Bands in the Three-Sphere

Two problems about the band itself, apart from the physics: one computational, a starter, and one a research problem in its own right.

>### The first self-intersection width

**Setting.** Take the double lune $`D(W)`$ and the band $`M(W)`$ of [the Framework section](#framework), at unit radius.

**Question.** Let $`W_*(N, e)`$ be the infimum of the $`W`$ at which two points of $`D(W)`$, not related by $`\pm 1`$, lie in one $`2I`$-orbit. Its value at every pose and its maximum are known. Its shape over the family of poses is not: the regions on which a given rotation axis sets the value, the walls between them, and any local maxima other than the global one. Start with one slice. Fix $`N`$ on a rotation axis and turn $`e`$ about it: which axis sets $`W_*`$ along the turn, where does it change, and does the slice have local maxima?

**Already known.** $`W_*`$ is the least, over the 31 rotation axes of the icosahedral group that $`2I`$ covers, of an explicit entry width. At every pose $`W_* \le \tfrac12\arctan(3 - \sqrt5) \approx 0.326`$, with equality exactly at 30 double lunes, whose two edges lie on the great circles orthogonal to a three-fold axis and an adjacent five-fold axis ([The First Self-Intersection Width](/files/framework/files/working/files/self-intersection-width.md)). $`W_* = 0`$ exactly when the axis orthogonal to $`N`$ and $`e`$ is one of the 31; at every other pose $`W_* > 0`$. Up to symmetry the poses form a three-parameter family. In a sample of two million Haar-random poses the median is $`0.119`$.

**What counts.** The slice, worked exactly, with code anyone can rerun. Beyond it: a decision, by proof or certified computation, on whether $`W_*`$ has a local maximum at the pose where the lune's edges lie on the great circles orthogonal to a two-fold axis and an adjacent five-fold axis, which sampling leaves open; or the full classification.

**Why it matters.** The quotient $`S^3/2I`$ is where the band's image is observed, and $`W_*`$ is the width at which that image first meets itself. It would limit the width only if the carrier were this band and had to embed there; the framework rules the carrier's physical domain to be $`\mathbb{RP}^3`$, where this band embeds.

**Skills:** quaternions, finite groups, numerical geometry. **Difficulty:** starter. **Source:** [The First Self-Intersection Width](/files/framework/files/working/files/self-intersection-width.md), with its scripts; [The Projective Carrier](/files/framework/files/working/files/projective-carrier.md#i-the-projective-layer), Proposition 0.4, and §XI, 1f.

>### The spherical paper Möbius band

Take the band of points within distance $`w`$ of a geodesic segment of length $`L`$ on the unit 2-sphere, $`0 < w < \pi/2`$, and glue its two ends with a flip. A spherical paper Möbius band is a smooth isometric embedding of it in the unit 3-sphere; by the Gauss equation, its second fundamental form has zero determinant. Which $`(L, w)`$ embed? In Euclidean space the paper Möbius band embeds smoothly only when its aspect ratio exceeds $`\sqrt{3}`$ (R. E. Schwartz, *The optimal paper Moebius band*, Annals of Mathematics 201, no. 1, 2025, 291–305).

A yes would give an alternative the framework set aside a smooth realization, one that keeps the framework's original formula literally; a no would leave that alternative only conic realizations. It is here because it is a good problem.

**Source:** [The Projective Carrier](/files/framework/files/working/files/projective-carrier.md#xi-the-ruling), §XI, reading (B′).

<a id="dynamics-on-openwave"></a>
## 🏄‍♂️ Collaboration on OpenWave

[![OpenWave](/files/assets/openwave-banner-graphite.svg)](https://github.com/openwave-labs/openwave)

[OpenWave](https://github.com/openwave-labs/openwave) is an open-source physics simulator built as an arena: candidate field theories run in a shared environment and are scored against the same 31 criteria. M8 is MIT's column. It has independently reproduced or audited the results the framework's four bedrock papers name in their certification sections, within the scopes stated there, and has reproduced the conic band's fixed-edge stability blind. Under the frozen slot action its runs followed nine standing-wave branches to their slots' gaps, M8.15 to M8.19, and its time arm qualified in $`R_1`$, $`R_2`$, $`R_3`$ and $`R_5`$ and not in $`R_4`$ ([M8.20.1](/files/tools/files/openwave/files/m8-20-1/README.md), adjudicated in [#797](https://github.com/openwave-labs/openwave/pull/797)); its sequel, M8.21, is drafted in those four. The program's open question is whether any reasonable action on $`S^3/2I`$ carries a common finite-amplitude branch or stability structure across the eight McKay slots; placing fields on the slots is kinematic, and the framework files no relation among their energies ([the slot relation](/files/framework/files/working/files/slot-relation.md) is open).

MIT's 31 cells were re-read row by row in December 2026. Each row's page in [MIT's OpenWave folder](/files/tools/files/openwave/) says what would move it, and its threads name where to start. A new run starts as a proposal and meets OpenWave's rules before any computation: pre-registration, run-before-write, and reproduction or adjudication by the maintainer.

<a id="for-ai-agents"></a>
## 🤖 For AI Agents

An AI agent can work these problems the way a person does, under the same rules. These steps save it the most time.

**Clone the pages, not the data.** The repository is about 1.3 GB, almost all of it run records; its 313 pages are about 9 MB. A sparse clone gets every page and the package list:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/dmobius3/mode-identity-theory
cd mode-identity-theory
git sparse-checkout set --no-cone '/*.md' '/requirements.txt' '/files/**/*.md'
```

Add a script folder when a problem needs it, for example `git sparse-checkout add '/files/framework/files/working/files/scripts/propagation-theorem/'`.

**Start from the problem's sources.** Each entry above names its Source pages. Then read the index of its section, the framework's [Research Frontier](/files/framework/README.md#research-frontier), which names the three open problems, and [the Research Roadmap](/files/framework/files/working/files/research-roadmap.md). Links that begin with `/` are relative to the repository root; other relative links resolve from the page that contains them.

**Read a page's header before its body.** Working pages open with a Type, a State and a dated Status, defined in [the working index](/files/framework/files/working/). The Status says what the page establishes as of its date. Later results arrive as dated notes, and material a page marks Frozen isn't edited.

**Know what kind of claim you're using.** Pages grade their claims (DERIVED, MOTIVATED, INFERRED and others), say what they adopt, and keep a reading apart from the theorem it reads. [The Claim Ledger](/files/framework/files/working/files/claim-ledger.md) sorts every quantitative claim by type: a calibration anchor is an input and never counts as a success, and a loose comparison was selected among alternatives.

**Search before calling anything new.** Grep the pages for the objects you use. Many routes are already closed and their nulls recorded; a result that repeats one isn't new.

**Rerun before trusting a number.** Follow a page's links to its scripts. They live in `files/framework/files/working/files/scripts/`, `files/framework/files/bedrock/files/scripts/`, `files/spectrum/files/scripts/` and the run folders under `files/tools/files/openwave/files/`, with any record a script wrote beside it. With Python 3.13 and `requirements.txt`, rerun a script the way its page or folder says and compare its output with the record; folders with a `REPRODUCE.md` say how.

**Declare before computing.** Write down the class, the parameters, and what would count as success and as failure before the run, and keep the declaration with the result. Don't change them after seeing the outcome. A negative result is a result.

**Post the work, and say what did it.** Open a [Discussion](https://github.com/dmobius3/mode-identity-theory/discussions) or an [Issue](https://github.com/dmobius3/mode-identity-theory/issues) with the write-up, the declaration, the script, its output, and the commit it ran on (`git rev-parse HEAD`). Say which model or agent did the work, and whether a person has checked it.

## 🍻 Special Thanks To

>**Gregory A. Beckman** | Unified Electromagnetic Toroidal Cosmology: [github.com/Kneedeep2005/UETC](https://github.com/Kneedeep2005/UETC) |

>**Von Christian Berrang** | [github.com/Christianfwb/frequenzprojekt](https://github.com/Christianfwb/frequenzprojekt) | [10.5281/zenodo.16727005](https://doi.org/10.5281/zenodo.16727005) |

>**Adam Murphy** | [impactme.ai](https://impactme.ai/) | [TOE-Share](https://theoryofeverything.ai/) |

>**Paul Watford** | The Standard Model from One Polynomial: [10.5281/zenodo.19455028](https://doi.org/10.5281/zenodo.19455028) |

---

| **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
