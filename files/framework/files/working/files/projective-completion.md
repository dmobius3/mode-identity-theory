<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Projective Completion: Temporal Phase and Multimode Realization

**Type:** Note
**State:** Open
**Status (2026-12-01):** Parked research direction; no execution authorized. The geometric completion is already part of the adopted projective carrier. Its proposed role as the common surface of a multimode realization, the physical status of its temporal interface, and the connection to the slot dynamics are open. The calculations below are preliminary deductions or established results, with their hypotheses stated. The new deductions have not entered a formal research adjudication. No ruling, frozen term, existing result, or M8 action is amended by this page.
**Summary:** Whether a closed projective vacuum surface with a Möbius temporal interface can carry full spectral realization and collective slot dynamics.
**Inputs:** `projective-carrier.md`, `carrier-decisions.md` (1b, 1c and 1g), `postulate-bridge.md`, `carrier-edge-regimes.md`, `first-positive-transfer.md`, `scaling-law-uniqueness.md`, `self-intersection-width.md`, `../../bedrock/files/first-eigenvalue.md`, `../../bedrock/files/surviving-ray.md`, `../../dynamics/files/standing-wave-branches.md`, `scripts/projective-completion/`.
**Parent:** `projective-carrier.md`
**Related:** [The Postulate Bridge](postulate-bridge.md), [First Eigenvalue](../../bedrock/files/first-eigenvalue.md), [Surviving Ray](../../bedrock/files/surviving-ray.md), [Standing-Wave Branches](../../dynamics/files/standing-wave-branches.md), [The Carrier's Edge Regimes](carrier-edge-regimes.md), [The First-Positive Transfer Run](first-positive-transfer.md), [The Scaling Law as a Separated Measurement Form](scaling-law-uniqueness.md).

## I. The question

This note asks whether one closed geometry can realize the collective content of the universal wave as phase advances, while preserving the postulate that time is the boundary of a non-orientable surface embedded in a closed three-space. The distinguished fundamental mode supplies a reference structure; the full spectrum supplies the diversity of realizable states. The aim is to constrain the modes and their interactions by geometry, not to identify the entire universe with a single eigenstate.

The current carrier already lies in a great projective plane. The question is whether that plane can do more of the geometric work, while the Möbius region continues to carry the temporal boundary. The completed surface would be the candidate minimal vacuum surface; a partition of it would carry the temporal interface and could distinguish a reference mode. The spatial quotient would continue to supply the full spectrum of flat-bundle sections and the interaction-selection rules that the dynamics uses.

The proposal is to investigate **completion, not replacement**:

```math
\begin{gathered}
S^1_t=\partial_{\rm abstract}M,\\
F=M\cup_G M'\cong\mathbb{RP}^2(R),\\
F\hookrightarrow Y=\mathbb{RP}^3(R),\\
S^3(R)\longrightarrow Y\longrightarrow X=S^3(R)/2I .
\end{gathered}
```

Here $`G`$ is the image of the temporal boundary, a graph in the completed surface, not a smooth boundary component of $`F`$. The first line retains the abstract boundary convention of the conic carrier; the last arrow is a covering projection, not an embedding of the plane into $`X`$. The plane embeds in $`Y`$; its image in $`X`$ is immersed and meets itself. The postulate's existing physical/observable layer distinction remains in force.

The question has three independently testable arms:

1. **Geometry and topology:** can a closed area-minimizing surface and a genuine regional temporal boundary coexist, and can the interface be selected without fixing it by hand?
2. **Spectral realization:** how much spatial mode information can the full surface retain, and can a distinguished reference profile coexist with all other modes and both central-parity classes?
3. **Collective dynamics:** can fields in distinct slots and levels evolve together under one temporal phase reference, with geometry filtering their interactions rather than eliminating their states?

The last two arms must distinguish a kinematic representation of a field on the surface from a physical law that realizes the field there. Neither direction of a transfer is a consequence of the nesting alone.

### Objects that must remain distinct

| Object | Mathematical role | Proposed physical role / question |
|---|---|---|
| $`S^1_t`$ and its lifted phase | Abstract two-lap boundary and reference harmonic | Common clock; not a closed timelike curve |
| $`M`$ | Conic Möbius region, with orientation holonomy | Temporal carrier and candidate sampling region |
| $`F`$ | Complete round projective plane | Candidate vacuum surface and full surface data space |
| $`Y`$ | Projective three-space | Embedded physical carrier layer (adopted) |
| $`X`$ | Poincaré homology sphere | Observable spectral domain (adopted) |
| $`E_\rho`$ | Flat bundle for a representation of $`2I`$ | A slot in the present dynamics, not an established particle |
| $`[M_6]`$ | Projective direction of a cubic map modulo radial maps | Interaction selection in the scope of Surviving Ray |
| $`[u]`$ | State ray in a particular representation | A configuration, possibly a branch germ |
| $`\mathcal U`$ | Collection of fields and their evolution data | Candidate collective realized state |
| $`C(\Theta)`$ | Reference intensity profile | Readout to be justified for the relevant observables |

## II. Geometry: complete the vacuum, retain the interface

### II.1. The complementary conic partition (existing geometry)

Fix a great sphere $`\Sigma=S^2(R)`$ in $`S^3(R)`$, and quotient by its antipodal map to obtain $`F`$. Choose two distinct projective lines $`\ell_1,\ell_2`$ through the point $`[p]`$, where $`p`$ is a unit vector in the three-dimensional linear subspace spanning $`\Sigma`$. Their lifts are great circles through $`\pm Rp`$.

Their union $`G=\ell_1\cup\ell_2`$ divides the plane into the two complementary double-lune quotients. In the notation of the [First Eigenvalue](../../bedrock/files/first-eigenvalue.md) paper and carrier Proposition 3.1, one region is $`M(W)`$ and the other is $`M(W')`$, with

```math
0<W<\pi R/2,\qquad W'=\pi R/2-W.
```

Their areas and the total length of the two interface lines are

```math
A_M=4RW,\qquad A_{M'}=4RW',\qquad
A_F=2\pi R^2,\qquad L(G)=2\pi R.
```

Each region is a lune with its two vertices identified, or equivalently the conic model of a Möbius band with a transverse fibre collapsed. Away from the common pinch it is a regular region of the round surface. Its abstract boundary is the circle of the band before collapse, with two boundary points sent to the same vertex of $`G`$. The two regions have the same boundary image but need not have the same abstract boundary parameterization: the pairings of the arcs at the vertex are different. A choice of temporal region and traversal belongs to the data. The completed metric is smooth at $`[p]`$.

This is not the gluing of two smooth Möbius bands along an embedded circle. Such a union has Euler characteristic zero. Instead $`G`$ is a figure-eight graph with $`\chi(G)=-1`$, and the conic regions have $`\chi=0`$ (a disk with two distinct points identified). Inclusion-exclusion gives $`\chi(F)=1`$. For the ordinary disk-removal alternative the decomposition is $`F=M_{\rm smooth}\cup_{S^1}D^2`$.

The two projective lines represent the nonzero mod-two homology class of $`F`$. Two such curves have mod-two intersection number one. Thus a two-loop description retaining both noncontractible laps cannot remove all intersections by a smoothing that preserves the classes of the individual loops. Smoothing the boundary image into a single contractible curve, on the other hand, need not preserve those separately marked laps. This is a conditional topological reason for a crossing, not a derivation of the marking or a general proof that the existing conic defect is necessary.

The width remains a modulus of the partition: $`A_F`$ and $`L(G)`$ are independent of it. In particular, the equal-area partition $`W=W'=\pi R/4`$ is a useful symmetry control, not a selected configuration.

### II.2. Area and stability of the complete surface (classical facts and direct deduction)

In the round $`Y`$, every great $`F`$ is totally geodesic, with $`A_{ij}=0`$, $`K=1/R^2`$ and area $`2\pi R^2`$. Among smooth embedded projective planes in $`Y`$ it is area-minimizing. One proof uses Pu's inequality [Pu]: the inclusion induces a nontrivial map of fundamental groups (otherwise the plane lifts to a closed embedded non-orientable surface in $`S^3`$, which is impossible), so each essential loop has length at least the ambient systole $`\pi R`$. Hence

```math
\operatorname{Area}(F)\ge \frac{2}{\pi}\operatorname{sys}(F)^2\ge 2\pi R^2.
```

The round plane attains both inequalities. The result concerns embedded projective planes at fixed ambient radius, not arbitrary topology, arbitrary metrics of the ambient universe, or the minimum area of an unconstrained band. See also [BBEN].

The round great sphere itself is minimal but unstable under unrestricted normal variations. In the projective quotient the normal line is the orientation line $`\mathcal L`$ of the one-sided plane. On the spherical lift, normal displacements are odd under the antipodal map. The fixed-radius area Hessian on them is

```math
\mathcal J=-\Delta_{\mathcal L}-2/R^2,
\qquad \operatorname{spec}(\mathcal J)=\{[l(l+1)-2]/R^2:l=1,3,5,\ldots\}.
```

The index is zero; the three-dimensional kernel is precisely the infinitesimal rotations changing the plane's pose in $`Y`$. The remaining spectrum is positive. This establishes stability of the closed plane against normal shape variations in the fixed ambient metric, without a fixed edge. It establishes neither stability of a marked interface nor the stability of a gravitationally coupled vacuum. The existing radius restriction and the postulate bridge's bar remain relevant.

For the round two-lap interface, the systole $`\pi R`$ and the temporal length $`L_t=2\pi R`$ give the identity $`A_F=L_t^2/(2\pi)`$. This is the equality case of the geometric comparison for the proposed shortest laps, not a new clock calibration.

### II.3. The interface is an independent selection problem

The two marked loops are individually shortest in their nontrivial homotopy classes when they are projective lines. Their length sum is at least $`2\pi R`$ in the round carrier, and every conic partition above attains it. This is a constrained length minimum; it neither fixes the angle nor proves stability under reconnection, changes of topology, or coupled variations of the plane and graph.

The [Carrier's Edge Regimes](carrier-edge-regimes.md) result remains a binding obstruction: with positive line tension and admissible corner cuts the conic edge can shorten at first order, and neither the free-edge energies considered there nor the fitted support select the carrier and its width. The [Projective Carrier](projective-carrier.md), §IX, proves a different, fixed-edge area result for the conic band. A completion does not upgrade that result to free-edge vacuum stability.

The first task for a marked-interface action is to derive the physical reason, if any, that the two laps are preserved individually. It is not enough to restrict the variation class because the desired configuration minimizes in that class. With no such reason, the corner-cut obstruction for the previously tested line-tension energies stands. A graph energy must say whether the crossing is a junction, two independently marked loops, or a feature of a boundary map only, and which variations it permits. The surface area term alone is constant along partitions of a fixed plane and cannot select the width.

The carrier's decision records already bound these questions ([The Projective Carrier: Decision Records](carrier-decisions.md)). Whether the conic band is the carrier, and if so which laps and width, is the open sub-decision 1b; its ruling of 2026-09-30 notes that a principle independently requiring the temporal edge to be shortest in Proposition 3.1's class would select the conic family under the ruled reading (A) and leave $`W`$ free, and grades that principle MOTIVATED at most. Two related sub-decisions are decided. Under 1g, wherever the conic band is the carrier, time runs on the abstract boundary circle, whose two passes through the pinch are distinct phases needing no vertex rule; an edge equation on the metric image with a derived vertex condition, or an observable effect localized at the passage, would overturn that choice. Under 1c the boundary map is held fixed as modeling data; an independently motivated edge action, support law or boundary Euler-Lagrange condition that makes the edge dynamical, judged without requiring it to preserve $`M(W)`$, or an observable effect that needs the edge's locus to respond, would overturn it. A marked-interface action is a law of the kind 1c names, and one that treats the crossing as a junction is also of the kind 1g names; either is judged on those terms.

### II.4. Smooth-band controls (existing obstructions)

The smooth tube of half-width $`W`$ around a projective line in $`F`$ has

```math
A_{\rm tube}=2\pi R^2\sin(W/R),\qquad
L_{\partial}=2\pi R\cos(W/R).
```

The smooth band has a literal boundary circle, but as it fills the plane its boundary shrinks to a point. The twisted Friedrichs-Neumann bottom is positive and strictly below $`2/R^2`$ at every nonzero proper width (carrier Theorem 2 and Corollary 2.1). The carrier's tabulated shooting values for $`\lambda_{\min}R^2`$ at $`W/R=0.25,0.50,1.00,1.40,1.50`$ are 1.0212, 1.0891, 1.4331, 1.9155, 1.9850; these are existing numerical records, not new computations. The first positive level of the smooth band is its bottom, so it cannot reproduce the conic seed under the same boundary condition.

Gauss-Bonnet gives $`A_M/R^2+\int_{\partial M}k_g ds=0`$ for a smooth round Möbius region. A smooth geodesic edge is therefore impossible at positive area. The conic carrier has corners in the abstract boundary map, balancing the curvature integral. These facts explain why a smooth disk-removal replacement does not supply all the existing data.

Other controls: the unmarked complete plane (no boundary), the ordinary great sphere (no orientation sign and unrestricted area instability), and the cut hemisphere (actual boundary and simple first Dirichlet level $`2/R^2`$, but orientable before the antipodal gluing). The hemisphere boundary is not the boundary of the closed quotient. The Dirichlet height mode vanishes along that boundary, so its trace cannot itself supply the nonzero temporal cosine. None of these is silently identified with the adopted carrier.

## III. Reference geometry: the seed, clock and node

### III.1. The complete spectrum and one reference line (direct deductions)

On the round projective plane the ordinary functions lift to even functions on $`\Sigma`$, and sections of $`\mathcal L`$ lift to odd functions. The eigenvalues and multiplicities of the bare Laplacians are

```math
\lambda_l=l(l+1)/R^2,\quad \dim E_l=2l+1,\quad
l\ \text{even (ordinary)},\quad l\ \text{odd (twisted)}.
```

The first positive levels are $`6/R^2`$ and $`2/R^2`$, respectively. The twisted bottom is positive and has complex multiplicity three for the complexified line bundle. There is no global twisted zero mode. In this section write $`u_p(x)=p\cdot x/R`$ in the lifted frame. It is a twisted degree-one section, with

```math
-\Delta_{\mathcal L}u_p=\frac{2}{R^2}u_p,\qquad
\nabla^2u_p=-\frac{u_p}{R^2}g,\qquad
u_p^2+R^2|\nabla u_p|^2=1.
```

The last identity is independent of the choice of local orientation frame. Both interface lines have zero conormal derivative of $`u_p`$ on their regular arcs: their lifted planes contain $`p`$, and their conormals in $`\Sigma`$ are constant normals $`n_1,n_2`$ to those planes. Among the degree-one functions $`u_a=a\cdot x/R`$, the two conditions are $`a\cdot n_1=a\cdot n_2=0`$, leaving precisely the reference line $`a\parallel p`$. Equivalently, it is the line fixed by the ordinary pullbacks of the two spherical reflections in those planes, with the lift convention just given. It is an exact conditional rank-one selection for a **reference** harmonic, not a reason to impose the conditions on all physical fields. It does not select the interface itself.

The restriction to either conic region is, in the paper's respective local frame, the zonal first-positive mode. In the band coordinates of First Eigenvalue it has intensity $`\sin^2(y/R)`$; in the oriented lune frame it is a signed height. The sign change of frames on the two halves must be retained. The isolated Friedrichs-Neumann lune has a simple first positive at $`2/R^2`$ for its proper width, whereas the global plane has a three-dimensional twisted bottom. These are different operators.

A complete isotropic occupation of the three degree-one directions has constant total intensity, $`\sum_{i=1}^3(x_i/R)^2=1`$. The reference node disappears if all three are averaged equally in that readout. The distinction between reference and collective field is thus essential to the proposed architecture: a reference axis is needed for the present phase profile, but a rank-one physical state restriction is not needed to obtain it. A law selecting that reference is open.

### III.2. The abstract temporal trace (direct deduction, conditional identification)

Take the existing two-lap abstract boundary of $`M`$, starting at a passage through the pinch. In the spherical cover its first lifted lap is a semicircle from $`Rp`$ to $`-Rp`$ and the second from $`-Rp`$ to $`Rp`$, possibly on a different great circle. With arclength $`s`$ on the abstract boundary (not a shortest-path distance in $`G`$), the lifted signed height is $`\cos(s/R)`$ over both laps. Consequently

```math
t=2s/R,\qquad \Psi(t)=u_p(\widetilde\gamma(s))=\cos(t/2),\qquad 0\le t\le 4\pi .
```

The first lap reverses the bundle frame; the two-lap boundary itself has trivial total orientation holonomy. The two visits to $`[p]`$ are distinct on the abstract circle. No discontinuity of the reference section in the completed plane is implied by the opposite signs on its lift. The one-dimensional phase parameter is dimensionless. The boundary map of the conic region and its two-pass description are retained; the completed surface has no boundary. On the ordinary smooth Möbius band the boundary also winds twice around the core, but its metric length is not fixed to $`2\pi R`$ by topology alone.

This is a geometric trace identity, not a derivation of the clock evolution, of the observer's proper time, or of the equivalence between the temporal eigenproblem and the positional eigenproblem. The framework's temporal phase $`t`$ and sampling coordinate $`\Theta`$ remain distinct. If the trace relation is promoted to a physical link, it needs its own law and a check against the Waltz and phase-calibration accounts; their current unresolved dictionary is not closed here.

### III.3. The curvature conversion and black-hole correspondence

On the complete round surface the scalar curvature is $`2/R^2`$ and the twisted seed equals it. The three-dimensional scalar Gauss relation is unchanged, $`{}^{(3)}\mathcal R=6/R^2=3\mathcal R_F`$. The vacuum Hamiltonian constraint on the time-symmetric de Sitter reference slice then supplies $`\Lambda_{\rm ref}=3/R^2`$, with the factor $`3/2`$ relative to the seed. This imports the same GR normalization as the [Λ page](/files/cosmos/files/cosmological-constant.md). It does not determine $`R`$, establish a physical static vacuum, or produce the required static stress tensor.

For the selected reference, $`C=2u_p^2`$ and $`C/2+R^2|\nabla u_p|^2=1`$. Along a meridian parameterized as in the band, $`C(\Theta)=2\sin^2(\pi\Theta)`$ and the signed Jacobi scale factor is $`J=\cos(\pi\Theta)`$. The nodal set on $`F`$ is the projective line $`p^\perp\cap F`$, transverse to the reference gradient. Its mod-two class is dual to $`w_1(\mathcal L)`$; a continuous section of the nontrivial line must vanish somewhere, but topology does not select a particular nodal line or its local order. For this harmonic the node is simple, its slope in surface proper distance has magnitude $`1/R`$, and the intensity vanishes quadratically. The unique projective maximum of $`u_p^2`$ is $`[p]`$, the interface pinch. At that point meridians focus; the completed curvature stays finite.

The existing [Black Holes page](/files/cosmos/files/black-hole.md), §§IV.A, VIII.1, locates the exterior stationary sampling zero at the node, not the cone point. Its exponent argument is retained if its exterior mapping and nonzero proper-distance slope requirement are retained. With $`x=1-r_s/r`$ and exterior radial proper distance $`\ell\sim 2r_s\sqrt{x}`$, the hypothesis $`C/C_0\sim A x^\beta`$ gives $`u\sim\sqrt{AC_0/2}\,x^{\beta/2}`$; the finite nonzero slope condition requires $`\beta=1`$. The slope is proportional to $`1/M_{\rm BH}`$ for a mass-independent leading coefficient $`A`$; the global choice $`C/C_0=x`$, the Hawking normalization and thermality, the area-entropy coefficient, the observer-dependent $`\Omega_\Psi`$ collapse and the joint limit retain their existing grades. Neither the interior nor the classical singularity at $`r=0`$ is modeled. The spectral mirror remains a calculation on $`X`$, not on $`F`$.

The global smooth plane does not reproduce the cone-localized bridging bound state of First Eigenvalue. Retaining independent conic operators retains their defect-extension analysis; removing that defect from the global operator removes that mechanism unless a separate interface law supplies it. The adopted conic extension is Friedrichs, not bridging. A projective completion cannot claim to resolve a black-hole singularity by smoothing a geometric focus. The $`\mathbb{RP}^3`$ geon [LM] is relevant prior art on topology and black-hole quantum fields, not a realization or proof of this proposal.

## IV. Operator architecture and the common readout

There are three candidate architectures. Their distinction is necessary even though their metric surface can be the same.

| Architecture | Form domain | Spectral consequence | Role |
|---|---|---|---|
| A. Independent regions | Direct sum of the adopted regional Friedrichs forms, with their own Neumann edges | The existing conic spectra on each region | Conservative benchmark |
| B. Transparent completion | Global $`H^1(F;E)`$, ordinary trace transmission across the regular arcs | Global round projective spectrum in the specified bundle; no independent regional zero modes in the twisted sector | Smooth mathematical control |
| C. Active interface | A closed semibounded form or action for surface and interface fields, with derived transmission/junction conditions | To be determined | Research target |

In A the two local operators do not enforce smooth global transmission. In B the twisted sections must glue with their bundle transition functions; in a common frame the regular-arc traces agree and the outward conormal fluxes cancel for operator-domain elements. The crossing is an ordinary smooth point in the global problem, not an independent point interaction. The regional parallel trivializers that give Friedrichs zero modes cannot give a global nonzero parallel twisted section. The untwisted global operator keeps the constant zero mode but its first positive becomes $`6/R^2`$. This is the cost of the completion, not an error to be removed by choosing a boundary convention after the calculation.

For C, an admissible starting *test family* is the direct sum of the regional energy forms of A plus an interface jump penalty $`\eta\int_G|f_+-U f_-|^2 ds`$, with $`U`$ the appropriate bundle identification on each regular arc and $`\eta\ge0`$ of inverse-length dimension. An interface kinetic term or a vertex condition would be a further model. The exact domains, corner traces and allowed variations must be specified. The zero-penalty and trace-matching regimes are controls; any convergence to B, including the treatment of the crossing, must be proved in the specified topology and domains. A new coefficient is not grounded merely by setting $`\eta R`$ to a convenient number. This family is not a proposed physical action or a claim that the seed persists for every member.

### IV.1. The parity split is a real obstruction

The current [Scaling Law](scaling-law-uniqueness.md), Step C, relies on first-positive projection, simplicity and one intensity profile in both output classes, conditional on the adopted readout premises. On the conic band the two Friedrichs problems have the same Neumann lune spectrum through the local trivialization, with the same first-positive intensity. The complete plane has the parity split above. Thus B cannot inherit the existing uniformity theorem by relabeling the operator. A bare global first-positive projection in each class gives inequivalent eigenvalues and generally inequivalent intensity profiles.

An ordinary composite can nevertheless encode the same reference intensity. The square of a twisted section is globally ordinary. For the chosen real unit-height section,

```math
P_2(u_p)=\frac{3u_p^2-1}{2},\qquad
C=2u_p^2=\frac23+\frac43 P_2(u_p),\qquad
-\Delta C=\frac{6}{R^2}C-\frac{4}{R^2}.
```

Here $`P_2`$ is an ordinary degree-two eigenfunction, and the constant term is fixed by the square, not fitted. This is the elementary $`l=0\oplus2`$ decomposition of a symmetric degree-one square. It exhibits a possible intensity readout that does not require the ordinary and twisted *linear* spectra to coincide. It does not prove that every ambient observable reads this composite, or that an ordinary slot's own amplitude equals the twisted reference. Using $`|u_p|`$ as an ordinary smooth linear eigenfunction instead fails at the corner on its nodal line.

A candidate observation architecture may therefore use the full field data and a separate reference-dependent measurement map. For a proposed single-position observable, the required target is a derived factorization $`K_b(\Theta)=C(\Theta)A_b`$ for the actual eligible blocks $`b`$ and fixed weights $`A_b`$, not the assertion that the fields themselves occupy one surface mode. Cross-terms, phase-dependent weights and vanishing responses must be counted. The previously adopted first-positive projection and measurement premises remain the current framework's premises until an alternative is established. A different readout law is a new problem.

### IV.2. What the existing negative transfer result says

The [First-Positive Transfer Run](first-positive-transfer.md) is binding for its stated conic samplers and class: none of the eighteen ambient blocks tested is carried entirely into the first-positive eigenspace by either natural sampler, under the registered cone conditions and placements. The lowest blocks give the rank obstruction independently of the numerical runs. That result defeated a proposed derivation of the projection; it did not defeat the adopted measurement premise. The new target is not to redefine leakage as success on that old test. It is to ask what the unprojected full data retain, and then to derive or test a distinct observation law. Leakage from a reference line is potentially useful information for that *different* target.

## V. Spectral realization: how much of space is carried by the surface?

### V.1. The state and bundle spaces

The spatial field is not assumed to be a scalar function on $`X`$. Following Standing-Wave Branches, for each slot $`\rho`$ use the flat bundle $`E_\rho=S^3\times_{2I}V_\rho`$. In the left-deck convention of that paper its sections have equivariant lifts. Write the complex spectral decomposition schematically as

```math
\mathcal H_X=\bigoplus_\rho L^2(X;E_\rho),\qquad
L^2(X;E_\rho)=\widehat\bigoplus_{k\ge0} E_{\rho,k},\qquad
\lambda_k=k(k+2)/R^2.
```

The dimension of a block is $`(k+1)\operatorname{mult}(\rho,\operatorname{Sym}^k\mathbb C^2|_{2I})`$. The free index and multiplicity index can be written in either paper's consistent left/right convention (inversion relates the two conventions). A full classical KG state consists of field and velocity data in the product energy space, not merely a projective field ray. A projective representation of a normalized collective field would require a specified global phase redundancy; the present independent slot action has separate phase symmetries, so a single ray is not automatically the physical state space.

Restrict via the immersion $`i:F\to X`$. The central parity $`\rho(-I)=\epsilon_\rho I`$ determines the pulled-back bundle's sign on the projective plane. On the spherical lift choose a fixed unit normal $`\nu`$ to its spanning three-plane. Its frame changes relative to the deck derivative under the antipodal map. Thus the value trace has parity $`\epsilon_\rho`$, while the transverse trace has parity $`-\epsilon_\rho`$. Intrinsically the two target bundles are $`i^*E_\rho`$ and $`\mathcal L\otimes i^*E_\rho`$. This is the same class switch as in the existing carrier sampler, now retaining both traces. A parity label is not a Lorentz spinor index or a statistics assignment.

### V.2. A paired-trace benchmark (preliminary exact deduction)

For a known ambient degree $`k`$, define on its smooth lifted harmonics

```math
\mathcal T_k f=(f|_\Sigma,R\partial_\nu f|_\Sigma).
```

This pair is injective on the full degree-$`k`$ scalar eigenspace of $`S^3`$, and hence componentwise on each equivariant block. A constructive check uses the standard separation of hyperspherical harmonics. In coordinates $`x=R(\cos\alpha\,q,\sin\alpha)`$, where $`q\in S^2(1)`$ and $`\alpha=0`$ is the equator, a basis is proportional to

```math
(\cos\alpha)^l C_{k-l}^{(l+1)}(\sin\alpha)Y_{lm}(q),
\qquad l=0,\ldots,k,\quad -l\le m\le l.
```

Here $`C_n^{(a)}`$ is a Gegenbauer polynomial. For even $`k-l`$ its value at zero is nonzero and the normal derivative vanishes. For odd $`k-l`$ its value is zero and the derivative at zero is nonzero. The factor $`R`$ converts the normal derivative to $`\partial_\alpha`$ at the equator. Orthogonality of the spherical harmonics therefore recovers all coefficients at fixed $`k`$ from the appropriate trace. The dimension check is $`\sum_{l=0}^k(2l+1)=(k+1)^2`$. Equivalently, vanishing of both traces gives zero Cauchy data for the fixed elliptic eigenproblem and forces the eigenfunction to vanish.

At degree one the three in-plane coordinates appear in the value trace and the normal coordinate in the derivative trace. Neither trace alone sees the entire ambient eigenspace. Equivariance may reduce the allowed trace data; the assertion is injectivity on the restricted domain, not surjectivity onto arbitrary surface sections. Self-intersections of $`i(F)`$ require deck-related compatibility of the traces on the distinct local sheets. Passing to surface intensities alone is a different, generally non-injective map.

This exact benchmark answers a limited realization question: a full surface, with two linear channels and a degree label, can encode every field in a fixed ambient eigenspace. It does not select a single state within that eigenspace. It is classical harmonic analysis applied to the carrier; no novelty claim is made.

### V.3. The obstruction for mixtures at one phase (preliminary exact deduction)

A degree label is additional information. The unlabelled sum of traces at one instant need not separate degrees. On $`S^3`$ the function $`f(x)=(\nu\cdot x/R)^2`$ has both value and first normal derivative zero on $`\Sigma`$, but is nonzero elsewhere. It is a finite mixture of degree zero and degree two. Even on the actual observable quotient there are counterexamples: let $`\mathscr P`$ be the finite set of distinct deck translates of the great three-plane defining $`\Sigma`$, choose a unit normal $`n_P`$ for each, and set

```math
F_*(x)=\prod_{P\in\mathscr P}(n_P\cdot x/R)^2.
```

The product is invariant under $`2I`$, since deck transformations permute the planes and signs disappear. It is a nonzero polynomial restriction with a finite harmonic expansion, vanishes to at least second order on every lifted sheet, and descends to a nonzero scalar on $`X`$. Multiplying a nonzero equivariant harmonic section by $`F_*`$ gives a nonzero finite harmonic mixture in its bundle with the same vanishing traces (choose a section nonzero somewhere outside the planes). Thus even the two-channel observation of every sheet at one instant is insufficient for general mixed-level data. A scalar or equivariant smooth bump supported away from the sheets supplies an infinite-dimensional version of the same obstruction.

The investigation must specify the intended sense of realization before making any injectivity claim:

- **Level-resolved encoding:** the pair $`(\mathcal T_k f_k)_k`$ is injective on spectrally labelled data. The label is information supplied to the encoding, not extracted by an unlabelled instantaneous trace.
- **Time-resolved observation:** for linear free evolution one may try to separate frequencies from traces over an interval and recover field and velocity. The $`k=0`$ control needs its constant/linear time solutions. Frequency resolution, degeneracies, observation time and stability estimates must be proved; a fixed-level uniqueness theorem does not provide a uniform inverse.
- **Nonlinear reconstruction:** a boundary/interface action or evolution constraint may determine additional data. The current KG action on $`X`$ is a bulk initial-value problem and supplies no such reconstruction theorem. An inverse estimate or an explicit nonuniqueness example is the appropriate target.
- **Measurement only:** a non-injective observation can be physically appropriate. It cannot be called a lossless encoding or a derivation of the bulk state.

The target is to distinguish the maximum information the full surface can carry from the smaller information the observer actually reads. For finite cutoffs, compute singular values, ranks, nullspaces and conditioning in normalized bundle norms, separating degrees and both central signs; compare a value-only channel, a derivative-only channel, their pair, and the first-positive projection. Include planted wrong-parity and mixed-degree null controls. For an infinite-space claim, declare the trace Sobolev domains and prove the relevant continuity or observability bound; the derivative trace is not a bounded measurement on arbitrary $`L^2`$ initial data. No surface-to-space direction is supplied merely by transposing an injective finite-dimensional map.

## VI. Phase: a common clock is not a common frequency

The present dynamics is the defocusing cubic KG equation on the fixed product $`\mathbb R\times X`$, with Killing time $`T`$, $`\xi=0`$, no mass, and no metric backreaction. The slot action is independent in each bundle. Its linear frequencies for nonzero levels are

```math
\omega_k=\frac cR\sqrt{k(k+2)}.
```

The ratio $`\omega_2/\omega_1=\sqrt{8/3}`$ is irrational. Even free oscillations in those two slots are not all periodic with one common return in $`T`$. Nonlinear standing-wave frequency shifts add further dependence on slot and amplitude. The conformal alternative $`\xi=1/6`$ has a resonant linear lattice but is not the adopted M8 action and does not guarantee nonlinear recurrence. No action choice should be changed to force commensurability.

The reference phase can return after $`4\pi`$ while the realized state evolves. There are two distinct questions: whether all modes can be evaluated at the same reference phase, and whether their relative phases are locked by dynamics. The first requires a clock dictionary; the second requires a dynamical mechanism. Neither implies the other.

A candidate kinematic description uses the universal cover $`\widetilde S^1_t=\mathbb R`$ of the temporal circle with period $`4\pi`$, and a state $`Z(t)`$ consisting of all occupied fields and momenta. One must specify how the lift, or the state carried over the circle, distinguishes successive traversals. If a phase-periodic evolution law is well posed, one may define its return map $`\mathcal P:Z(t)\mapsto Z(t+4\pi)`$ at a fixed reference phase. The reference returns; a general state need not be a fixed point of $`\mathcal P`$. A mapping-torus or state-bundle formulation is a candidate, not a source of physical time by itself. A nontrivial return map cannot be replaced by an assumption that the field is an ordinary single-valued function of the circle alone.

For comparison with M8, assume provisionally a monotone differentiable relation $`T=T(t)`$ on a regular epoch with $`T'(t)>0`$. Then

```math
\partial_T^2\psi=\frac{1}{T'(t)^2}\partial_t^2\psi
-\frac{T''(t)}{T'(t)^3}\partial_t\psi .
```

Changing the clock without this chain rule changes the equation. A candidate relation must account for dimensions, positivity, the epoch and any degeneracies at nodes or antinodes, and the corresponding energy/charge bookkeeping. A monotone lift with an advance per cycle is one option; a single physical epoch not traversing repeated cycles is another. A periodic reference amplitude alone is not a globally invertible clock. The temporal boundary's orientation sign is a holonomy of a line bundle, not a requirement that every field change sign in time after one lap. The spinorial and integer-spin sectors retain their own central signs. No closed timelike curve, recurrence of the universe, or chronological ordering from a single value of $`\Psi`$ is assumed.

## VII. Collective dynamics: the filter acts on interactions

### VII.1. What the existing M8 results establish

The [Surviving Ray](../../bedrock/files/surviving-ray.md), Theorem 5.1, treats a density-type cubic self-interaction of a **single block in a single sector** at level 6. The four-dimensional space of spin-3 equivariant cubic maps reduces, for that interaction, to $`\operatorname{span}\{M_0,M_6\}`$, with $`M_0`$ radial and the nonradial coefficient nonzero. Modulo the radial direction the selected map is the ray $`[M_6]`$. The theorem follows from the invariant-degree filter (density ranks 0 and 6 survive in that window), multiplicity-free branching and the nonzero coefficient. It does not project the entire state space onto a line. A different invariant quartic gives a different interaction plane. The rank-six density multipole and a critical state ray are different objects; neither is the universal field.

[Standing-Wave Branches](../../dynamics/files/standing-wave-branches.md) supplies the dynamical setting, not a claim that every available branch is physically occupied. Its adopted independent-slot action gives the following lowest levels:

| Slot | Dimension | Lowest degree | Type |
|---|---:|---:|---|
| $`R_0`$ | 1 | 0 | Control |
| $`R_1`$ | 2 | 1 | Rigid |
| $`R_3`$ | 3 | 2 | Rigid |
| $`R_6`$ | 4 | 3 | Rigid |
| $`R_7`$ | 5 | 4 | Rigid |
| $`R_8`$ | 6 | 5 | Rigid |
| $`R_4`$ | 3 | 6 | Soft |
| $`R_5`$ | 4 | 6 | Soft |
| $`R_2`$ | 2 | 7 | Soft |

At every nonzero charge, fixed-charge ground-state sets are orbitally stable in each slot for that action (Theorem 3.5). The five rigid slots have explicit constant-norm lowest-level families with spectral stability (Theorems 3.6 and 3.7). The soft slots have reduced quartics, small-amplitude branches and more varied spectral types. The coherent minimum in $`R_4,R_5`$ carries their small-charge ground states; the hexagon maximum carries a small-amplitude spectrally stable branch with Krein-negative directions, orbital stability open. The paper's finite-amplitude numerical classifications, instrument-limited endpoints and time-persistence observations have the scope of their respective registrations. The current successor time-evolution work is not to be preempted or regraded by this page.

The direct product of the independent slot equations admits simultaneous fields $`\mathcal U(T)=(\psi_\rho(T))_\rho`$, with each evaluated at the same $`T`$. For a finite product of fixed-individual-charge stable ground-state sets, orbital stability as a set follows in the product energy norm from the separate stability statements. This is an exact independent-slot control, not a coupled-universe solution. There is no interslot energy exchange in that product action, and no metric response. Within a slot a nonlinear standing wave can itself contain higher levels: for example Proposition 3.8 excludes an entirely lowest-level ground state in either of $`R_4,R_5`$ at nonzero charge. The full mode content cannot in general be replaced by the leading state ray.

### VII.2. Generalizing the filter, not the conclusion of the theorem

A bundle section's scalar density is deck invariant even for multiple occupied degrees. For a direct sum with the orthogonal invariant fibre metric the total density is $`D(x)=\sum_\rho|\psi_\rho(x)|^2`$. The scalar harmonic degrees that can occur in $`D`$ are those carrying a $`2I`$-invariant; their first entries are 0, 12, 20, 24, 30. The invariant projection is the group average on the relevant lifted tensor space,

```math
\Pi_{\rm inv}=\frac1{120}\sum_{g\in2I}\mathscr D(g).
```

This is a selection rule on tensor contractions, not the deletion of every twisted mode with no scalar invariant. Fields in distinct bundles cannot simply be added as scalars with interference cross-terms; nontrivial cross-sector bilinears live in the appropriate tensor or Hom bundles and require an invariant contraction. Within a slot, mixed degrees can produce cross terms: the Clebsch-Gordan window for $`V_j\otimes\overline{V_{j'}}`$ runs from $`|j-j'|`$ to $`j+j'`$, and each allowed rank must still be checked for right/left deck invariance in the chosen convention. Repeated multiplicities need not scalarize as in the single-block theorem. Above the first invariant window there can be more channels, and off-block outputs can be nonzero.

The universal target is a catalogue of allowed interactions on a declared field space and their dynamics. A single surviving nonradial interaction direction at level 6 is evidence that geometry can constrain a law; it is not a theorem that the full multi-slot nonlinear action is unique. The local, symmetry-invariant, energy-bounded interaction candidates must be specified independently of desired spectra or particle assignments. Distinguish a direct sum of self-interactions, cross-density terms preserving each slot charge, and terms that genuinely transfer charge between slots. Identify the symmetry, conserved quantities and output bundles of each candidate before numerical work.

### VII.3. A complementary-sector control (new preliminary deduction)

The level-six branch pair is particularly useful because it exposes a collective cancellation exactly. In the notation of Surviving Ray, $`V_3|_{2I}=\sigma_3\oplus\sigma_4`$, corresponding to $`R_4,R_5`$, with complementary orthogonal projectors $`P_3+P_4=I_7`$. Use isometric intertwiners in the paper's right-deck convention for this calculation, or invert to the standing-wave convention. For the same free-index coefficient vector $`u`$ in both sectors, the respective densities sum pointwise to $`\|u\|^2`$, by unitarity of $`D^3(g)`$. In particular the rank-six right multipoles of the complementary projectors cancel. Their integrated masses, with geometric volume $`V=\operatorname{Vol}(X)`$, are

```math
m_4=\int_X |\varphi_4|^2=\frac{3V}{7}\|u\|^2,\qquad
m_5=\int_X |\varphi_5|^2=\frac{4V}{7}\|u\|^2 .
```

This does not make either density constant for every $`u`$ individually; it gives a sufficient matching construction for the sum. It does not identify $`R_4`$ and $`R_5`$ as the same physical identity. Relative independent constant phase factors in the two sections leave the densities unchanged.

Consider, **as a separate action to test later**, the common-density defocusing quartic $`g_4 D^2/4`$ with $`D=|\psi_4|^2+|\psi_5|^2`$ and otherwise the same kinetic terms. The equations are

```math
c^{-2}\partial_T^2\psi_i-\Delta_{E_{R_i}}\psi_i+g_4D\psi_i=0,
\qquad i=4,5.
```

With $`\lambda_*=48/R^2`$, the matched pair gives an exact solution of these proposed equations,

```math
\psi_i(T)=e^{i\omega_i T}\varphi_i,\qquad
\omega_i^2/c^2=\lambda_*+g_4\|u\|^2 .
```

The frequency signs are independent; the same-sign choice gives a common frequency and the charge ratio $`N_4:N_5=3:4`$. With opposite signs the corresponding magnitude ratio is still $`3:4`$. The cross-density coupling preserves the individual $`U(1)`$ charges, so it is not a charge-conversion model. This example is a specific nonlinear collective configuration, not proof of arbitrary multimode coexistence under coupling.

**Candidate constrained-ground-state lemma.** For this two-slot model only, with $`g_4>0`$ and both prescribed charges nonzero in magnitude ratio $`3:4`$, the matched construction attains the standard joint fixed-charge energy lower bound. The proof below is a preliminary analytical argument for review, not an adjudicated M8 theorem.

Let $`N_i=c^{-2}\int_X\operatorname{Im}(\psi_i^*\dot\psi_i)`$, $`m_i=\int_X|\psi_i|^2`$, $`m=m_4+m_5`$ and $`Q=|N_4|+|N_5|`$. The kinetic Cauchy-Schwarz bound in each slot, the spectral bound at $`\lambda_*`$ and Jensen for the sum give

```math
\mathcal E\ge \frac{c^2}{2}\sum_{i=4,5}\frac{N_i^2}{m_i}
+\frac{\lambda_*}{2}m+\frac{g_4}{4V}m^2
\ge \frac{c^2Q^2}{2m}+\frac{\lambda_*}{2}m+\frac{g_4}{4V}m^2.
```

The last inequality is equality when $`m_i/m=|N_i|/Q`$. The final expression is strictly convex for $`m>0`$ and has one minimum satisfying $`c^2Q^2/m^2=\lambda_*+g_4m/V`$. Choose $`\|u\|^2=m/V`$ and $`\omega_i=\operatorname{sgn}(N_i)c^2Q/m`$. The complementary pair has the required mass ratio, each field lies in its lowest eigenspace, its combined density is constant, and $`\dot\psi_i=i\omega_i\psi_i`$ saturates the kinetic inequalities and realizes the prescribed charges. All inequalities are equalities. This proves attainment and minimality for the proposed classical action if the stated space and normalizations are used. It also characterizes the equality conditions: lowest-level fields, constant combined density, the specified ratio, and the indicated velocities.

**The equality cases (preliminary deduction, numerically checked).** In the convention of [Standing-Wave Branches](../../dynamics/files/standing-wave-branches.md), §2.4, write the lowest-level fields as $`\varphi_4(x)=P_3D^3(x/R)\,u_4`$ and $`\varphi_5(x)=P_4D^3(x/R)\,u_5`$, with $`u_4,u_5\in V_3`$ free; the matched pair is $`u_4=u_5`$. Under conjugation each projector has spin components only at 0 and 6, with $`(P_3)_6=-(P_4)_6\neq0`$ (that paper's Lemma 3.1 and its proof). The varying part of the combined density is then a matrix coefficient of the irreducible spin-6 representation, so the density is constant exactly when

```math
(u_4u_4^\dagger)_6=(u_5u_5^\dagger)_6 ,
```

that is, when the two spin-6 parts agree. Charge conjugation in one slot is a symmetry of the common-density action; on the free index it acts, up to a phase, as the spin-3 time reversal $`\Theta`$ (conjugation by $`\Theta`$'s matrix undoes the complex conjugate of $`D^3`$, and the slot's linear intertwiner is unique up to phase), and $`\Theta`$ multiplies the spin-$`L`$ part of $`uu^\dagger`$ by $`(-1)^L`$. So it sends the matched pair to $`(u,\Theta u)`$, with the same masses and the slot-5 charge reversed. At the ratio $`3:4`$ a least-squares search (six random $`u_4`$, 40 starts each) found no solution of equal norm other than $`u_4`$ and $`\Theta u_4`$, up to phase (INFERRED). The ratio itself is not forced. In the weight basis of that paper's Table 2, $`(\sqrt{15}\,v_3,v_1)`$ has equal spin-6 parts and masses in the ratio $`45:4`$, and $`(\sqrt3\,v_0,\sqrt{10}\,v_2)`$ has $`9:40`$; exchanging the vectors gives $`1:20`$ and $`5:2`$. Run with any pair of equal spin-6 parts, the argument above attains the bound for charge magnitudes in the ratio $`3\|u_4\|^2:4\|u_5\|^2`$. Since $`\hat r_6(u)=\|(uu^\dagger)_6\|^2/\|u\|^4`$ lies between $`1/924`$ and $`463/924`$ (that paper, §1), every ratio reached this way lies between $`3/(4\sqrt{463})`$ and $`3\sqrt{463}/4`$, about $`1:29`$ and $`16:1`$; these bounds are necessary, and not every ratio between them is shown to be reached. The ratio $`3:4`$ belongs to the matched construction, not to the action. The checks are in [`pair_check.py`](scripts/projective-completion/pair_check.py).

For orbital stability, a separate check must apply the product-space constrained-minimization argument of Standing-Wave Branches (compactness of minimizing sequences, coercivity at the declared charges, well-posed charge-preserving flow and the appropriate stability norm). A stability theorem would be for the entire minimizing set unless a stronger orbit classification is proved. The two-slot equality construction does not establish spectral stability of all perturbations, stability of a particular relative orientation or stability against other slots under a larger action. The decoupled model is the control and the common-density model is the test; neither may be confused with an update to the frozen M8 terms.

This is worth retaining because individually the two soft slots do not have exact lowest-level ground states at nonzero charge for their independent cubic actions. Under a different joint quartic, their combined density can meet the equality condition that neither isolated ground state meets. The contrast is a concrete example of why the collective question cannot be reduced to the single-block question. No physical mass or matter-population interpretation follows from the charge ratio.

## VIII. The role of the icosahedral structure

The candidate geometry is still the projective carrier of the existing framework. Neither the round $`F`$ nor its two-line partition establishes uniqueness of $`2I`$. The proofs of the exceptional coexact gap, the flat-bundle spectrum, torsions and the Surviving Ray stay on their declared domains. The projective carrier and orientation bundle do not turn into a global sign character on the perfect group $`2I`$; their relation is through the pullback to the projective layer, as in the existing postulate bridge.

Carrier Proposition 3.2 supplies a conditional finite interface family: when each marked lap is individually kept by a nonidentity deck transformation of $`Y\to X`$, it is a projective line associated with an icosahedral rotation axis. The 15 twofold, 10 threefold and 6 fivefold axes give 31 axes and 465 unordered distinct-axis pairs before symmetry and complementary-region choices. This is a candidate enumeration, not a selection theorem. There is no single nonidentity deck transformation preserving the whole two-loop edge in that proposition's setting. A further principle must select the marked laps, the choice of angle and any physically relevant pose. The existing [First Self-Intersection Width](self-intersection-width.md) theorem concerns the band image in $`X`$, with a maximal first-self-intersection threshold of approximately $`0.326R`$ at poses set by an adjacent threefold and fivefold pair of axes. This is a maximum of the observation-map threshold over poses, not a cap on the physical carrier width. The complete plane necessarily has self-intersections in $`X`$; the old width theorem does not supply a new extremization law on $`F`$ or resolve its sheet matching.

There is a useful distinction between requiring a single embedded observable surface in $`X`$ and allowing the full immersed plane with compatible bundle data on its sheets. The existing layer ruling permits immersion of the completion. If a future physical principle requires an injective surface image in $`X`$, the full completion fails that requirement. Record the choice before using it. The axis census should follow, not precede, an independently motivated criterion. No favorable angle, width, observed constant or mass match should choose the criterion after the search.

## IX. Work order and acceptance gates

This is a parked research program, not frozen execution terms. Each gate should receive its own scoped terms and controls before any scored computation. The steps can return partial or negative results independently; no gate inherits success from the elegance of the geometric construction.

| Gate | Target and required return | Preliminary position / stopping condition |
|---|---|---|
| PC0: Objects | Specify the completed plane, regional boundary map, bundle frames, marked laps and phase conventions; compare with the adopted postulate. | Geometry known; physical interpretation open. If a literal boundary of the whole closed plane is required, completion fails that version immediately. |
| PC1: Partition | Verify the complementary double lunes, areas, loop lengths, topology and sheet identifications; compare smooth tube and hemisphere. | Existing carrier geometry plus elementary deductions. No new width-selection claim. |
| PC2: Variations | Separate the closed-plane area Hessian from the plane-plus-interface energy. Specify full admissible class, symmetries, null directions and reconnections. | Closed-plane stability is classical; interface stability is open. A protected crossing with no physical ground is not a pass. |
| PC3: Reference | Derive the twisted seed, Hessian and gradient identity, abstract temporal trace and conditional reference-line selection; check alternate reference directions and isotropic occupation. | Exact geometric identities; formal research adjudication pending. No global physical mode projection. |
| PC4: Domains | Compare A, B, C; establish form domains, matching, self-adjointness, boundedness, parity and spectra, including the zero modes and corner/vertex conditions. | Parity split and regional/global distinction known. A new adjustable interface length or forced projector is recorded as an input, not a derived recovery. |
| PC5: Transfer | Establish the paired-trace ranks and inverse at fixed degrees, and chart mixed-degree nullspaces, conditioning, parity and sheet compatibility. Declare whether time histories, labels or observation only are supplied. | Fixed-degree injectivity and instantaneous mixture obstruction are preliminary analytic controls. No claim of general reconstruction without an inverse/observability theorem. |
| PC6: Clock | Specify $`T(t)`$ or a state evolution over lifted phase, its return law and charges; test incommensurate free modes, phase origin and both central signs. | Common phase is not synchronization. Do not alter M8 frequencies to obtain recurrence. |
| PC7: Interaction filter | For predeclared finite slot/level windows and candidate actions, classify invariant contractions, multiplicities, mixed-level terms, and off-block outputs. | Reproduce the single-block Surviving Ray as a control. Extra channels in a larger window are results, not failures to suppress. |
| PC8: Collective states | Establish the independent product baseline; check the complementary-sector equality construction under the separate common-density action, then characterize minimizers and test perturbations in the full declared class. | No coupled dynamics has run. The lower bound's equality cases are characterized at the lowest level (§VII.3); minimizers at charge ratios where the bound is not attained are not. Failure of a candidate action does not revise the frozen single-slot result. |
| PC9: Physical dictionary | Derive or test a full-field measurement map producing the common $`C`$ profile where required; audit the scaling law, temporal assignments, cosmological seed, black-hole mapping, mass/interaction and stress-tensor dependencies. | The existing physical claims retain their current grades. A new dictionary must stand on its own; a reproduced numerical constant alone is insufficient. |

Suggested order when the page is unparked: close the inexpensive exact geometry, domains and trace controls first. Develop the clock and filter arms in parallel only after their inputs are explicit. The paired-sector ground-state lemma is a small standalone mathematical project; it can be reviewed without accepting a projective interface law. Numerical work on a new coupled action must be qualified and registered separately, after the present M8 obligations have been addressed. No scored point of an existing registration is to be used as a development target for this page.

**Global acceptance bar.** A replacement or extension of the adopted physical carrier must preserve the temporal boundary as a regional abstract circle, give a justified variational/interface law rather than an arbitrary marked boundary, and accommodate the full declared physical mode space. It must explain the reference readout rather than conflate it with the universe's state, and it must recover any downstream claims it proposes to retain under their actual hypotheses. If it requires a new unsupported postulate or observable restriction, report that cost. If it cannot meet the bar, keep the mathematical results and retain the existing carrier. A negative answer on any one of the three arms is useful and need not erase the others.

## X. Claims ledger at the parking point

| Statement | Grade |
|---|---|
| Great projective completion and complementary conic regions in the physical layer | DERIVED (existing): carrier §§I, IV and First Eigenvalue Remark 2.1; placement premise adopted |
| Smooth-band Neumann seed obstruction; corner-cut obstruction for the tested line-tension energies | DERIVED (existing): carrier Theorem 2 / Corollary 2.1 and edge regimes, Proposition 1 |
| Round embedded projective-plane minimum, odd normal Hessian | DERIVED (classical inequality and direct deduction in fixed-radius class) |
| Two marked essential laps must intersect; width is not fixed by area/length | DERIVED (preliminary; formal review pending); physical marking OPEN |
| Common zonal harmonic, exact boundary trace and conditional rank-one reference | DERIVED (preliminary; formal review pending); reference selection and clock dictionary OPEN |
| Global parity split, local versus global zero modes | DERIVED (classical spectrum and existing operator consequences) |
| Ordinary degree-zero plus degree-two composite of reference intensity | DERIVED (preliminary; formal review pending); physical common-readout law OPEN |
| Paired trace injective at known degree; finite mixed-degree null example on quotient | DERIVED (preliminary; formal review pending); quantitative transfer and nonlinear realization OPEN |
| Interaction ray versus state ray; current slot branches | DERIVED (existing): Surviving Ray and Standing-Wave Branches, within their declared action and theorem scopes |
| Independent slot coexistence and finite product stability of ground-state sets | DERIVED (preliminary; formal review pending) from the uncoupled action |
| Matched complementary pair, constant density and joint fixed-charge energy minimum | DERIVED (preliminary; formal review pending) under explicitly different common-density action; stability proof and physical role OPEN |
| The common-density bound's equality cases: constant combined density exactly when the spin-6 parts agree; charge ratios other than $`3:4`$ attained | DERIVED (preliminary; formal review pending); at $`3:4`$, no equal-norm solution besides $`u_4`$ and $`\Theta u_4`$ found by a least-squares search over six sampled $`u_4`$: INFERRED (numerical) |
| Multimode phase law, interface action, sector population and collective coupling to gravity | OPEN |
| All prior downstream physical claims | UNCHANGED; no upgraded grades |

## XI. Sources and prior-art starting points

Sources are cited as they stand at MIT commit [`3348af02`](https://github.com/dmobius3/mode-identity-theory/tree/3348af02bd2994b1ec55a841b0bd902a85d74522) (2026-12-01).

| Source | Relevant sections |
|---|---|
| [The Projective Carrier](projective-carrier.md) | §§I, III to V, VII, IX, XI |
| [Carrier Edge Regimes](carrier-edge-regimes.md) | Lemmas 1 to 3, Propositions 1 and 2 |
| [Carrier Decision Records](carrier-decisions.md) | 1b, 1c and 1g |
| [Postulate Bridge](postulate-bridge.md) | Tier 2 ground floor, variational bar and fixed-radius ruling |
| [First Eigenvalue](../../bedrock/files/first-eigenvalue.md) | Remark 2.1, Theorems 1.1 and 1.2, Proposition 4.2, Corollary 6.3, §7 |
| [First-Positive Transfer](first-positive-transfer.md) | §§I to V |
| [Scaling Law](scaling-law-uniqueness.md) | Steps B and C, uniformity theorem and readout premises |
| [Framework](/files/framework/README.md) | One Shape, Surface, Temporal Edge, Waltz clock and phase operator |
| [Cosmological Constant](/files/cosmos/files/cosmological-constant.md) | §§III to V |
| [Black Holes](/files/cosmos/files/black-hole.md) | §§II, IV.A, V, VII, VIII |
| [Surviving Ray](../../bedrock/files/surviving-ray.md) | §§2.4, 5, 8.1 |
| [Standing-Wave Branches](../../dynamics/files/standing-wave-branches.md) | §§1, 2, 3.1, 3.3, 4, 6 |
| [First Self-Intersection Width](self-intersection-width.md) | Theorem 3 and scope |
| [Working Files metadata](/files/framework/files/working/README.md) | Header schema |
| [OpenWave M8 roadmap](https://github.com/openwave-labs/openwave/blob/main/openwave/xperiments/m8_mit/research/m8_roadmap.md) | Context for the independent ongoing dynamics track; no new status assessment made here |

External starting points (bibliographic reconnaissance, not an exhaustive literature search or a novelty claim):

- **[Pu]** P. M. Pu, Some inequalities in certain nonorientable Riemannian manifolds. *Pacific J. Math.* **2** (1952), 55–71. [DOI / journal](https://doi.org/10.2140/pjm.1952.2.55). Sharp systolic inequality for the projective plane.
- **[BBEN]** H. Bray, S. Brendle, M. Eichmair and A. Neves, Area-minimizing projective planes in 3-manifolds. *Comm. Pure Appl. Math.* **63** (2010), 1237–1247; [doi:10.1002/cpa.20319](https://doi.org/10.1002/cpa.20319); [arXiv:0909.1665](https://arxiv.org/abs/0909.1665). Classical area comparison and rigidity context.
- **[LM]** J. Louko and D. Marolf, Inextendible Schwarzschild black hole with a single exterior: How thermal is the Hawking radiation? *Phys. Rev. D* **58** (1998), 024007; [doi:10.1103/PhysRevD.58.024007](https://doi.org/10.1103/PhysRevD.58.024007); [arXiv:gr-qc/9802068](https://arxiv.org/abs/gr-qc/9802068). Projective geon context, separate from the exterior MIT mapping.
- **[CL], [Sha]** Cazenave and Lions' constrained minimization and Shatah's standing-wave stability work, as cited and used in Standing-Wave Branches, §3.3. These are the starting tools for a product-space minimizing-set stability proof, not substitutes for its hypotheses.
- Classical spherical harmonic separation, Gegenbauer parity and the elliptic Cauchy uniqueness argument (§V.2). Before asserting a new theorem, check the restriction/branching literature, inverse boundary and observability theory, elliptic transmission on intersecting interfaces, and constrained graph energies. The analogous multi-component nonlinear wave and condensate literature must be checked before claiming novelty for the joint ground-state construction.

The reconnaissance read the repository arguments cited above and checked the Pu, BBEN and LM records at their sources. One numerical check was run, for §VII.3's equality cases ([`pair_check.py`](scripts/projective-completion/pair_check.py)); no systematic novelty search, full interface-domain proof or physical clock derivation was performed. No execution gate is opened by this page.

---

*One geometry, one universal wave, many realized modes. Keep time as the boundary; investigate the completion behind it without contracting the universe to the reference mode.*

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
