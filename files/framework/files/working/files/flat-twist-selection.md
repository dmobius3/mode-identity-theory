<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Flat Twist and the Selection of 2I

**Type:** Note

**State:** Open

**Status (2026-12-22):** Research sketch; no ruling, frozen term or existing result is amended by this page. Derived: on a spherical three-manifold, $`H_1 = 0`$, the absence of any flat U(1) twist, has five equivalent faces (§ II), and with a nontrivial fundamental group it holds only on $`S^3/2I`$ (§ IV, classical). Under the ruling of 2026-10-02 the carrier supplies the nontrivial fundamental group, and the existing pages scope the question to the observable domain (§ V). Open: a ground in MIT for either of two candidate requirements equivalent to $`H_1 = 0`$, a connected configuration space for every dynamical gauge field with a connected structure group, a U(1) among them (R1), or the irreducibility of every nontrivial flat SU(2) vacuum (R4, in its broad reading), each MOTIVATED at most (§ VI). Also derived: a finite-action instanton of charge 1/120 joins the trivial vacuum to $`Q`$ and cannot reach $`Q'`$ (§ VIII), and the free photon vacuum is exactly $`\lvert H_1\rvert`$-fold degenerate, while charged matter can split the sectors' vacuum energies at one loop (§ IX). In pure SU(2) theory an exact symmetry relates the trivial vacuum to its twist by a nontrivial real character, and $`S^3/2I`$ has no such character (§ VII). Derived in the literature: instantons also join $`Q`$ to $`Q'`$, at relative charge 2/5 one way and 3/5 the other; and in pure SU(2) theory on $`\mathbb{RP}^3`$, semiclassically at small radius and away from $`\theta = \pi`$, charge-1/2 tunneling events give equal superpositions of the two perturbative vacua (§ VIII).

**Summary:** Whether the absence of flat U(1) twists, $`H_1 = 0`$, can be the framework requirement that selects $`2I`$; what the condition means for gauge fields on the observable domain; and what it leaves to the three flat SU(2) vacua.

**Inputs:** `projective-carrier.md` (§I, §II Lemma 1, §XI), `carrier-decisions.md` (1f), `mobius-ale-bridge.md` (§II), `slot-degree-sectors.md` (§I, §II, Proposition 9), `slot-action.md` (§II, §V), `slot-relation.md` (§VI, R4), `research-roadmap.md` (§1, §3), `propagation-theorem.md` (§I, §IV), `molien-p1-bridge.md` (§III), `molien-step-two.md` (§5), `claim-ledger.md`, `three-vacua-one-loop.md` (§II, §V), `../../bedrock/files/coexact-gap.md` (§4.4), `../../../../spectrum/files/yang-mills.md`, `scripts/flat-twist-selection/`.

**Related:** [Why S³/2I](../../../README.md#why-s32i), [Three Generations](../../../README.md#three-generations), [The Projective Carrier](projective-carrier.md), [The Slot Degree Sectors](slot-degree-sectors.md), [Coexact Gap](../../bedrock/files/coexact-gap.md), [The Galois Pair](../../bedrock/files/galois-pair.md), [Claim Ledger](claim-ledger.md).

## I. The question

The framework README gives two independent grounds for the observable domain $`S^3/2I`$: terminality among the closed exceptional cases, once input-minimization drops the open families, and perfectness ([Why S³/2I](../../../README.md#why-s32i)). It names the theorem folding them into one, framework requirement $`\Rightarrow 2I`$, as open. The claim ledger records the same gap: that these properties physically select the observable quotient is the framework's own open selection rule ([Claim Ledger](claim-ledger.md#shared-rule-level-freedom-behind-the-scaling-law-comparisons), rule 1). This note looks for that requirement.

A first candidate fails. Constant positive curvature, homogeneity and exactly three flat SU(2) connections do not select $`2I`$: $`L(4,1)`$, $`L(5,1)`$, $`S^3/2T`$ and $`S^3/2I`$ each carry exactly three (DERIVED; § III). No MIT page claims that the count selects. The pages state the count on $`S^3/2I`$ ([Why S³/2I](../../../README.md#why-s32i); [Three Generations](../../../README.md#three-generations); [Claim Ledger](claim-ledger.md#executive-read)).

The repair asks that the trivial connection be the only reducible flat SU(2) connection, and that a nontrivial one exist. That holds exactly when $`H_1(M;\mathbb{Z}) = 0`$ and $`\pi_1(M) \neq 1`$ (§ II, item 5), and among spherical three-manifolds that is $`S^3/2I`$ alone (§ IV). The count of three then follows. The README already states the group-theoretic form: $`2I`$ is the unique nontrivial perfect finite subgroup of SU(2).

Physically, $`H_1 = 0`$ says that the space carries no nontrivial flat U(1) connection: no flat twist. The repository already uses $`H_1 = H^1 = H^2 = 0`$ on $`S^3/2I`$ as lemmas ([The Slot Degree Sectors](slot-degree-sectors.md#ii-the-degree-sectors), § II). This note reads the condition as a candidate selection premise and asks what in MIT could ground it. It finds two equivalent candidates and no ground yet (§ VI).

## II. The dictionary

Let $`M = S^3/\Gamma`$ be a closed spherical three-manifold of radius $`R`$, with $`\Gamma \subset \mathrm{SO}(4)`$ finite and acting freely. Then $`H_1(M;\mathbb{Z}) = \Gamma^{\mathrm{ab}}`$ is finite, and $`H^1(M;\mathbb{R}) = H^2(M;\mathbb{R}) = 0`$.

1. **Flat U(1) connections.** Up to gauge they are $`\mathrm{Hom}(H_1, \mathrm{U}(1))`$, which for a finite group is isomorphic to $`H_1`$, noncanonically. There are $`\lvert H_1\rvert`$ of them. (DERIVED)
2. **Line bundles.** They are classified by $`c_1 \in H^2(M;\mathbb{Z}) \cong H_1(M;\mathbb{Z})`$. Since $`H^1(M;\mathbb{R}) = H^2(M;\mathbb{R}) = 0`$, the Bockstein $`H^1(M;\mathrm{U}(1)) \to H^2(M;\mathbb{Z})`$ is an isomorphism. So each line bundle carries exactly one flat connection up to gauge, and distinct flat twists are distinct line bundles. Equivalently, the U(1) configuration space, all connections on all line bundles modulo gauge, has one component per line bundle, since the connections on one bundle form an affine space. Freed, Moore and Segal identify $`H^2(M;\mathbb{Z})`$ as its group of components ([FMS], § 1, at (1.16)). (DERIVED)
3. **Spin<sup>c</sup> structures.** They form an affine space over $`H^2(M;\mathbb{Z})`$, so there are $`\lvert H_1\rvert`$ of them. A charged fermion needs one. (DERIVED, standard; [Tur97])
4. **Spin structures.** They form an affine space over $`H^1(M;Z_2) = \mathrm{Hom}(H_1, Z_2)`$, so their number is the number of real linear characters of $`\Gamma`$. (DERIVED, standard)
5. **SU(2).** Every SU(2) bundle over a three-manifold is trivial. Flat SU(2) connections are $`\mathrm{Hom}(\Gamma, \mathrm{SU}(2))`$ modulo conjugation, all on that one bundle, and they are of two kinds:
   - reducible, $`\chi \oplus \bar\chi`$ for a linear character $`\chi`$, with stabilizer SU(2) when $`\chi`$ is real and U(1) when it is not;
   - two-dimensional irreducible of determinant one, with stabilizer the centre.

   A nontrivial reducible one exists exactly when $`H_1 \neq 0`$. (DERIVED)
6. **Quantum fields on $`\mathbb{R} \times M`$.**
   - *Maxwell theory* [FMS]. The Hilbert space holds every bundle class, $`\mathcal{H} = \bigoplus_b \mathcal{H}_b`$ over $`b \in H^2(M;\mathbb{Z})`$, graded by magnetic flux (1.16). Electric flux comes from the flat connections acting by tensor product, which carries $`\mathcal{H}_b`$ to $`\mathcal{H}_{b + \beta\omega}`$ (1.17, Main Observation 1.18). The magnetic and electric torsion-flux operators commute up to the link pairing (Theorem 1.20), which Poincaré duality makes perfect, and $`\mathcal{H}`$ is the unique irreducible representation, compatible with positive energy, of the full Maxwell Heisenberg group, built from the space of connections and its Pontryagin dual (Definition 1.29). Their worked example is $`\mathbb{RP}^3`$. On a spherical $`M`$ every flux is torsion. The setting is the free theory, as their abstract states.
   - *Charged matter in a flat background* [DRV]. Their Lemma 2.2 attaches a flat connection of rank $`\tau(z)`$, the topological dimension, to every irreducible Aharonov–Bohm superselection sector $`z`$, and their Theorem 2.4 reads such a sector, when its statistical dimension $`d(z)`$ equals $`\tau(z)`$, as a charge moving in that background flat potential. Rank-one sectors of charge one correspond to twisted field nets (Theorem 4.4). Their explicit interacting Dirac field is built from a closed real one-form (Theorems 4.3, 4.5). On a spherical $`M`$ such a form has trivial holonomy, so the construction covers the trivial sector only, which on $`S^3/2I`$ is the only rank-one sector. Their § 5 records that the interacting field needs a topologically trivial twisting bundle. That bundle can be nontrivial in rank one when $`H_1`$ has torsion, and their argument for its triviality fails in higher rank; there the interacting field is work in progress, though the twisted field nets exist. The flat SU(2) vacua supply rank-two flat bundles.

**One condition, five faces (DERIVED, items 1 to 6).** On a spherical $`M`$, $`H_1 = 0`$ is equivalent to each of these:
- no nontrivial flat U(1) connection;
- one line bundle, so a connected U(1) configuration space;
- one spin<sup>c</sup> structure;
- no nontrivial torsion flux sectors;
- every nontrivial flat SU(2) connection irreducible.

One spin structure is weaker: it rules out only 2-torsion in $`H_1`$.

## III. The table

[`flat_twist_table.py`](scripts/flat-twist-selection/flat_twist_table.py) recomputes, from characters computed numerically rather than read from tables, each finite subgroup $`\Gamma \subset \mathrm{SU}(2)`$ acting by left translation: the cyclic groups through order 12, the binary dihedral groups through order 40, and $`2T`$, $`2O`$ and $`2I`$. These are the single-action spherical space forms, in which every holonomy is a Clifford translation, and they are globally homogeneous ([GLLUW], § 4 and § 4.1). That no other spherical space form is homogeneous is a theorem of Wolf, not checked at source here. Selected rows:

| space | $`\lvert\Gamma\rvert`$ | $`\lvert H_1\rvert`$ | spin | reducible | irreducible | total | $`-I \in \Gamma`$ | sign | twisted levels |
|---|---|---|---|---|---|---|---|---|---|
| $`S^3`$ | 1 | 1 | 1 | 1 + 0 | 0 | 1 | no | no | none |
| $`\mathbb{RP}^3 = L(2,1)`$ | 2 | 2 | 2 | 2 + 0 | 0 | 2 | yes | yes | 1 |
| $`L(3,1)`$ | 3 | 3 | 1 | 1 + 1 | 0 | 2 | no | no | 1, 1 |
| $`L(4,1)`$ | 4 | 4 | 2 | 2 + 1 | 0 | 3 | yes | yes | 1, 1, 2 |
| $`L(5,1)`$ | 5 | 5 | 1 | 1 + 2 | 0 | 3 | no | no | 1, 1, 2, 2 |
| prism, order 8 | 8 | 4 | 4 | 4 + 0 | 1 | 5 | yes | no | 2, 2, 2 |
| prism, order 12 | 12 | 4 | 2 | 2 + 1 | 1 | 4 | yes | yes | 2, 3, 3 |
| $`S^3/2T`$ | 24 | 3 | 1 | 1 + 1 | 1 | 3 | yes | no | 4, 4 |
| $`S^3/2O`$ | 48 | 2 | 2 | 2 + 0 | 2 | 4 | yes | no | 6 |
| $`S^3/2I`$ | 120 | 1 | 1 | 1 + 0 | 2 | 3 | yes | no | none |

The columns:
- $`\lvert H_1\rvert`$ also counts the flat U(1) connections, the line bundles and the spin<sup>c</sup> structures (§ II, items 1 to 3). The script sets those from it rather than computing them separately.
- *reducible* counts the flat SU(2) connections $`\chi \oplus \bar\chi`$ as central plus abelian. Central: $`\chi`$ real, stabilizer SU(2), the trivial connection among them. Abelian: $`\chi`$ not real, stabilizer U(1), one per conjugate pair.
- *irreducible* counts the two-dimensional irreducible representations of determinant one.
- *sign* records whether some linear character sends $`-I`$ to $`-1`$.
- *twisted levels* gives, for each nontrivial linear character $`\chi`$, the first $`a`$ with $`\chi`$ inside $`V_a\vert_\Gamma`$, where $`V_a = \mathrm{Sym}^a\mathbb{C}^2`$. A charged scalar in that twisted sector has first eigenvalue $`a(a+2)/R^2`$.

Six statements, each checked by the script on every row:
- **S1.** Exactly three flat SU(2) connections: $`L(4,1)`$, $`L(5,1)`$, $`S^3/2T`$, $`S^3/2I`$.
- **S2.** $`H_1 = 0`$ with $`\Gamma`$ nontrivial: $`S^3/2I`$ alone.
- **S3.** The conditions $`H_1 = 0`$ and "no nontrivial reducible flat SU(2) connection" agree on every row.
- **S4.** One spin structure: $`S^3`$, the odd lens spaces, $`S^3/2T`$, $`S^3/2I`$.
- **S5.** $`-I \in \Gamma`$ with no linear character sending $`-I`$ to $`-1`$: $`S^3/2T`$, $`S^3/2O`$, $`S^3/2I`$, and the prism spaces of order divisible by 8.
- **S6.** S1 and S5 together: $`S^3/2T`$ and $`S^3/2I`$.

Closed forms make S1 complete at every order among the single-action spaces. For $`Z_n`$ the total is $`(n+g)/2`$ with $`g = \gcd(2,n)`$, which is three only for $`n = 4`$ and $`n = 5`$. The binary dihedral group of order $`4m`$ has $`\lfloor m/2\rfloor`$ irreducible flat connections, so its total is $`4 + m/2`$ for even $`m`$ and $`3 + (m-1)/2`$ for odd $`m \geq 3`$, never three. The irreducible column agrees with the coexact-gap paper's count ([Coexact Gap](../../bedrock/files/coexact-gap.md#44-the-ade-table), § 4.4).

## IV. The selection theorem, conditionally

**Theorem (classical).** A spherical three-manifold with nontrivial fundamental group and $`H_1 = 0`$ is isometric to $`S^3/2I`$.

*Proof.* Such a manifold is $`S^3/\Gamma`$ with $`\Gamma \subset \mathrm{SO}(4)`$ finite and acting freely, and $`H_1 = \Gamma^{\mathrm{ab}}`$, so $`\Gamma`$ is a nontrivial perfect group. Gausmann, Lehoucq, Luminet, Uzan and Weeks classify every such $`\Gamma`$ in three families ([GLLUW], § 4.1 to § 4.4). In each, every group but one maps onto a nontrivial cyclic group:
- *single action*, $`\Gamma`$ a finite subgroup of $`S^3`$: a cyclic group is its own quotient, and the binary dihedral groups, $`2T`$ and $`2O`$ have abelianizations of orders 4, 3 and 2, so only $`2I`$ is perfect;
- *double action*, $`\Gamma = R \times L`$ with $`R`$ a finite subgroup of $`S^3`$ and $`L`$ cyclic of order $`n > 1`$ prime to $`\lvert R\rvert`$: $`\Gamma`$ maps onto $`L`$;
- *linked action*: the lens spaces, which are cyclic, and the groups that link $`2T`$ with $`Z_{9n}`$, $`n`$ odd, or a binary dihedral group with $`Z_{8n}`$. Each of these maps onto its cyclic factor, taken modulo $`\pm 1`$ in the second case.

So $`\Gamma`$ is $`2I`$ in single action. For noncyclic groups the realization in SO(4) is unique up to an orthonormal change of basis, so the manifold is unique ([GLLUW], § 4).

**What the carrier supplies.** Under the ruling of 2026-10-02 the carrier's physical domain is $`\mathbb{RP}^3`$, where it embeds, and the observable domain is reached through the covering $`\mathbb{RP}^3 \to S^3/2I`$ ([decision records](carrier-decisions.md#the-sub-decisions-and-the-ledger), 1f). Read with the observable domain $`S^3/\Gamma`$ left open, the ruling needs a covering $`\mathbb{RP}^3 \to S^3/\Gamma`$. That covering exists exactly when $`-I \in \Gamma`$, equivalently when $`\lvert\Gamma\rvert`$ is even (DERIVED). The reason: $`-I`$ is the only isometry of $`S^3`$ of order two without fixed points, since an orthogonal involution of $`\mathbb{R}^4`$ without the eigenvalue 1 is $`-I`$, and a group of even order contains an element of order two. The carrier's core then maps to $`-I`$ ([The Projective Carrier](projective-carrier.md#ii-lemma-1-the-central-sign-restricts-to-the-möbius-holonomy), § II), so $`\pi_1 \neq 1`$. The carrier does not give $`H_1 = 0`$: the even lens spaces, the prism spaces, $`S^3/2T`$ and $`S^3/2O`$ all contain $`-I`$.

**The conditional theorem (DERIVED).** If the observable domain is a spherical three-manifold covered by the carrier's $`\mathbb{RP}^3`$, and $`H_1 = 0`$ there, it is $`S^3/2I`$. The ruling supplies the first hypothesis. Each candidate in § VI is a candidate for the second.

**What does not select (checked).** S1, S4 and S6 are computed over the single-action spaces of § III; beyond them each can only admit more.
- *Three flat SU(2) connections:* four spaces qualify (S1).
- *One spin structure:* $`S^3`$, the odd lens spaces, $`S^3/2T`$ and $`S^3/2I`$ qualify (S4). The README's criterion, extended to every pair of distinct SU(2) vacua, gives exactly this condition (§ VI, F1).
- *A rule built from the Möbius sign alone.* Require that $`-I \in \Gamma`$, so that the carrier's $`\mathbb{RP}^3`$ covers the observable domain, and that no linear character send $`-I`$ to $`-1`$. Among the three-vacuum spaces that leaves $`S^3/2T`$ and $`S^3/2I`$ (S6), because the twist of $`2T`$ has order three and is trivial on $`-I`$. The carrier page records the side of $`2I`$: on its placement the core maps to $`-I`$, and in the spinorial sectors the band's sign is the central element's value ([The Projective Carrier](projective-carrier.md#ii-lemma-1-the-central-sign-restricts-to-the-möbius-holonomy), Route 1).
- *A unique vacuum once charged matter is present* (§ IX).
- *No forced degeneracy at $`\theta = \pi`$.* Take pure SU(2) theory with theta angle $`\theta = \pi`$. Where the symmetry of § VII, item 4, shifts the Chern–Simons invariant by 1/2, it anticommutes with time reversal, and every level is at least doubly degenerate at every radius ([Anb26] for $`\mathbb{RP}^3`$, with the sign on lens spaces and a criterion for closed three-manifolds, cited there to Turaev; the same algebra gives the rest). Among the single-action spaces the shift is 1/2 for some $`\chi`$ on $`L(n,1)`$ with $`n \equiv 2`$ mod 4, on the prism spaces of order $`4n`$ with $`n \equiv 0`$ mod 4, and on $`S^3/2O`$, and on no other (DERIVED; [`flat_twist_instanton.py`](scripts/flat-twist-selection/flat_twist_instanton.py), I6, with closed forms for every $`n`$ in its header). So a rule against that degeneracy keeps all four three-vacuum spaces of S1.
- *Winding sectors of circle-valued fields:* $`[M, S^1] = H^1(M;\mathbb{Z}) = 0`$ on every spherical $`M`$. The slot page's degree sectors of higher-rank fields are a different question.
- *Weight.* Every flat connection has zero classical energy, so the three vacua are classically degenerate. The coexact gaps $`4/R_\Lambda^2`$, $`4/R_\Lambda^2`$ and $`36/R_\Lambda^2`$ ([Three Generations](../../../README.md#three-generations)) are spectral gaps of each vacuum's fluctuations, not vacuum energies. Energetics beyond the classical level, as in Hosotani's mechanism [Hos83, Hos89], can decide which flat sector a state occupies. In pure SU(2) theory the trivial vacuum and its twist by a nontrivial real character have equal perturbative energies at every order, since an exact symmetry relates them (§ VII, item 4). Energetics does not remove a sector from the space, and MIT keeps all three vacua.

## V. Scope: the observable domain

Both candidates fail on $`\mathbb{RP}^3`$, the carrier's physical domain. There $`H^2(\mathbb{RP}^3;\mathbb{Z}) = Z_2`$, so the U(1) configuration space has two components, and the one nontrivial flat SU(2) connection is $`-I`$, central and hence reducible. So each candidate must be stated for the observable domain, with a reason. The existing pages supply both, within three limits.

1. **The two domains.** The carrier's physical domain is $`\mathbb{RP}^3`$, where it embeds, and $`S^3/2I`$ is its observable domain, where the sampler's target bundles live. The observation map is the embedding followed by the sixty-sheeted covering $`\mathbb{RP}^3 \to S^3/2I`$. The ruling is "a framework ruling, adopted, not derived" ([decision records](carrier-decisions.md#the-sub-decisions-and-the-ledger), 1f).
2. **Where a page poses a gauge field and names its domain, the domain is $`S^3/2I`$.**
   - The linearized Yang–Mills gap question is posed on the Poincaré homology sphere ([Yang–Mills](../../../../spectrum/files/yang-mills.md); [The Gauge Gap](../../../README.md#the-gauge-gap)).
   - The Propagation Theorem's domain is $`M = S^3/2I`$, with spacetime $`\mathbb{R} \times M`$. Its note on the Maxwell system counts invariants under the isotropy $`A_5`$ of that domain ([The Propagation Theorem](propagation-theorem.md#i-the-setting), § I and § IV).
   - The three flat vacua are counted on $`S^3/2I`$ ([Three Generations](../../../README.md#three-generations); [The Galois Pair](../../bedrock/files/galois-pair.md)).
   - The slot fields are sections of the flat bundles $`E_\rho`$ over $`S^3/2I`$, with the Möbius edge kept out and the flat connection a fixed background that enters through the covariant derivative ([The Slot Action](slot-action.md#ii-what-the-object-is), § II and § V; [The Slot Degree Sectors](slot-degree-sectors.md#i-the-charge-of-the-frozen-action), § I).
   - The U(1) field is not yet posed. The slot action has no dynamical gauge field, and gauging the slot phase is an open direction. Where a page touches the field, through Gauss's law, it is on closed $`S^3/2I`$ ([The Research Roadmap](research-roadmap.md#1-identification-and-native-dynamics), § 1 and § 3).
   - The photon's 60R grid is a sampling resolution, not a domain. Integer-spin representations factor through the quotient $`I`$ of $`2I`$, and their flat bundles still live over $`S^3/2I`$ ([The Sampling Grids](../../../README.md#the-sampling-grids)).
3. **Light without a posed field.** The cosmology pages treat radiation kinematically on a static domain they name $`S^3`$ ([Redshift and Cooling](redshift-and-cooling.md#ii-cooling-is-redshift-of-the-bath), § II; [Energy as Resolution Amplitude](energy-as-resolution-amplitude.md#iii-the-photon-case), § III), where both candidates hold trivially. The Waltz reads masslessness as edge-only propagation: a reading of the massless sector, not a posed field ([The Waltz](../../../../spectrum/files/the-waltz.md#what-each-structure-does)).
4. **No page poses a gauge field on $`\mathbb{RP}^3`$.** On 2026-12-19 the 223 Markdown pages under `files/` outside its script folders, README files included, were searched without regard to case. 258 lines on 63 pages name a gauge field or the photon (Maxwell, electromagnetic, gauge field, Yang–Mills with any separator, vector potential, U(1) gauge, gauge potential, field strength, photon), and none of them names $`\mathbb{RP}^3`$. Of the 29 pages that name $`\mathbb{RP}^3`$, 8 pair it with "gauge" or "bundle" on 23 lines, and these concern the ruling and its tower, Lemma 1's pullbacks, or the carrier's sign bundle and its extension over the $`A_1`$ resolution.
5. **The reason (DERIVED from the cited pages, except the last step).**
   - The one nontrivial line bundle of $`\mathbb{RP}^3`$ is the carrier's own sign bundle. The band's core generates $`\pi_1(\mathbb{RP}^3)`$, so the bundle restricts to the band's sign bundle, with holonomy $`-1`$ around the core ([The Möbius-to-ALE Bridge](mobius-ale-bridge.md#ii-the-staged-resolution), § II).
   - The one nontrivial vacuum of $`\mathbb{RP}^3`$ is the pullback of $`Q`$ and $`Q'`$. Lemma 1 pulls each spinorial flat bundle of $`S^3/2I`$ back as the sign bundle tensored with a fixed vector space ([The Projective Carrier](projective-carrier.md#ii-lemma-1-the-central-sign-restricts-to-the-möbius-holonomy), § II; [The Möbius-to-ALE Bridge](mobius-ale-bridge.md)). For $`Q`$ and $`Q'`$ that is the central connection $`-I`$, so on $`\mathbb{RP}^3`$ the three vacua become two (§ III, the row of $`\mathbb{RP}^3`$).
   - So the class that lets the carrier embed in $`\mathbb{RP}^3`$ is the class that breaks both candidates there. It dies in the covering to $`S^3/2I`$, where $`H_1 = 0`$, and survives only as the central value $`-I`$ in the spinorial sectors. On the carrier one loop carries both the orientation sign and the central $`-I`$, without deriving spin-statistics ([Surface](../../../README.md#surface)).
   - The candidates' scope is therefore the observable domain, since on $`\mathbb{RP}^3`$ the carrier's own class breaks them (MOTIVATED).
6. **Limits.**
   - *The ruling's status carries over.* The scope is adopted with the ruling. The same decision record names what would overturn it: a derived reason that the physical domain is the quotient, or an observable effect that needs the carrier's image in $`S^3/2I`$ to be embedded.
   - *The U(1) field is not posed* (item 2). When it is, its domain needs stating.
   - *The photon's domain is open in the pages.* The Propagation Theorem poses light on $`S^3/2I`$. The P1 bridge records that taking the quotient as the space the photons cross gives matched circles at MIT's radii, the known miss on Step Two, and it keeps a middle object that drops the identifications ([The P1 Bridge](molien-p1-bridge.md#iii-three-objects-and-where-the-map-is-missing), § III; [Step Two](molien-step-two.md#5-matched-circles), § 5). The cosmology pages name the static domain $`S^3`$ (item 3). R1's U(1) clause selects only for a field on the observable domain; on $`S^3`$, or on a flat effective slice ([Premises](../../../README.md#-premises)), taken contractible here, it holds trivially. If that field is the photon, the clause meets the same open question.

## VI. Candidate routes

Each candidate below is equivalent to $`H_1 = 0`$ on a spherical $`M`$ (DERIVED), and none follows from MIT's existing premises. Three forks come first, since each changes what a candidate can claim.

**F1. The README's criterion: as stated, extended, or broad.** The criterion in [Why S³/2I](../../../README.md#why-s32i) concerns one pair: with no nontrivial character to twist by, $`Q`$ and $`Q'`$ "stay distinct under every twist", "two genuinely different flat vacua rather than one dressed up as another". A twist that keeps an SU(2) vacuum SU(2)-valued has $`\chi^2 = 1`$, since $`\det(\rho \otimes \chi) = \chi^2 \det\rho`$; the coexact-gap paper uses the same identity (§ 4.4).
- *As stated (DERIVED).* Read for the irreducible vacua, the criterion does not reach $`H_1`$. On the prism space of order 20, $`H_1 = Z_4`$, and its one nontrivial real character, the sign character $`\varepsilon_D`$, fixes each of the two irreducible vacua, since their characters vanish where $`\varepsilon_D = -1`$ ([Coexact Gap](../../bedrock/files/coexact-gap.md#44-the-ade-table), § 4.4). So they stay distinct under every twist.
- *Extended to every pair of distinct SU(2) vacua (DERIVED).* The trivial vacuum then counts, and for a nontrivial real $`\chi`$ the vacuum $`\chi \oplus \chi`$ is the trivial vacuum twisted; in pure SU(2) theory that twist is an exact symmetry (§ VII, item 4). So the extension forbids exactly the nontrivial real characters. That is $`\lvert H_1\rvert`$ odd, one spin structure (S4), which does not select. With the carrier, among the single-action spaces it leaves $`S^3/2T`$ and $`S^3/2I`$, the rows of § III with one spin structure and $`-I \in \Gamma`$. Beyond them it leaves more: the double-action quotient by $`2I \times Z_n`$, with $`n > 1`$ prime to 120, has $`H_1 = Z_n`$ of odd order and contains $`-I`$ ([GLLUW], § 4.2). On $`S^3/2T`$ the reducible vacuum $`\omega \oplus \bar\omega`$ is a twist of no other SU(2) vacuum, since $`2T`$ has no nontrivial real character.
- *Broad reading.* Applied to twists by every character, as for a gauge group with a U(1) factor, the criterion forbids every nontrivial $`\chi`$, which is $`H_1 = 0`$. Applied to the U(1) factor itself, it reads "no flat U(1) vacuum is the trivial one twisted", which is this note's question.
- So the criterion as stated grounds neither condition on $`H_1`$. The extension and the broad reading each go beyond it, and the broad reading's ground is OPEN.

**F2. Free or interacting: the photon vacuum.** In free Maxwell theory the photon vacuum is exactly $`\lvert H_1\rvert`$-fold degenerate, so a unique vacuum is $`H_1 = 0`$. With charged matter the sectors' vacuum energies can split at one loop, through the matter's zero-point energy, and the vacuum count then tracks the matter content (§ IX).

**F3. Free or interacting: R1's ground.** Input-minimization drops an external choice the geometry leaves free ([Premises](../../../README.md#-premises); [Why S³/2I](../../../README.md#why-s32i)).
- *Free theory.* In Freed, Moore and Segal's quantization all bundle classes share one Hilbert space, and the electric-flux operators, which commute with the Hamiltonian, move states between them (§ II, item 6). The twist is a quantum number of the state, and a symmetry carries each value to every other, so input-minimization has nothing to drop.
- *Interacting theory.* Gaiotto, Kapustin, Seiberg and Willett show that matter of charge $`n`$ leaves the magnetic one-form symmetry unchanged and breaks the electric one, which shifts the gauge field by a flat connection, explicitly to $`Z_n`$ ([GKSW], § 4.1 and § 5.1). With unit charge it is broken completely. Without monopoles, the bundle class on the spatial slice is still conserved (§ VII, item 4), and the electric one-form symmetry no longer relates the sectors, though charge conjugation still pairs each with its conjugate. The reading of the sector label as an external choice, which input-minimization drops, becomes available. That step is this note's, not either paper's, and it is interpretive. It also assumes that there are no dynamical monopoles. No page here states that premise, though the Standard Model particle content that [the framework](../../../README.md) keeps unchanged has none. Magnetic matter breaks the magnetic symmetry too ([GKSW], § 4.1). A unit monopole created with its partner, carried around a cycle that is nonzero in $`H_1`$ and annihilated changes the bundle class by the cycle's Poincaré dual in $`H^2(M;\mathbb{Z})`$, up to sign, as the 't Hooft loop operator along that cycle does ([FMSh], § 3, (3.39)). With the direct sum over bundle classes retained, all sectors share one Hilbert space, so the label is still a quantum number of the state. In the free theory, 't Hooft loop operators along torsion cycles carry one sector to another, as operators though not as symmetries ([FMSh], § 3, (3.39)); that they persist with dynamical matter is a further assumption. (MOTIVATED at most)

**R1, a connected configuration space.**
- *Statement.* On the observable domain, the configuration space of every dynamical gauge field with a connected Lie structure group is connected, with a U(1) among those fields. It asserts that no other component exists, not that one is chosen.
- *What it gives (DERIVED).* For a connected structure group $`G`$, bundles over a three-manifold are classified by $`H^2(M;\pi_1 G)`$, and the connections on each form an affine space, so R1 asks $`H^2(M;\pi_1 G) = 0`$ for each dynamical $`G`$. That is $`H_1 = 0`$ when $`\pi_1 G`$ is infinite, as for U(1), whose components are the line bundles (§ II, item 2). When $`\pi_1 G`$ is finite it asks only that $`\lvert H_1\rvert`$ be prime to $`\lvert\pi_1 G\rvert`$: for SO(3), $`\lvert H_1\rvert`$ odd. For SU(2) it holds on every three-manifold; the three vacua are untouched. So R1 gives $`H_1 = 0`$ through its U(1). On a homology sphere every abelian label goes at once, since its cohomology with any coefficients is that of $`S^3`$.
- *Why connected groups.* Allowing disconnected groups would exclude every domain with nontrivial fundamental group, which the carrier supplies (§ IV): with the finite group $`\Gamma`$ as structure group, the covering $`S^3 \to S^3/\Gamma`$ is a nontrivial principal bundle.
- *Ground.* OPEN (MOTIVATED at most). In free Maxwell theory input-minimization cannot ground it; in the interacting theory it may, through an interpretive step (F3). Stated on the configuration space, R1 itself needs no vacuum or superselection argument, so neither the quantum objection nor charged matter touches the statement. They bear only on its ground.
- *Free-field corollary.* In free Maxwell theory, R1 is equivalent to a unique photon vacuum (F2, § IX). With charged matter the equivalence fails, so the photon vacuum is not a route of its own.

**R4, in its broad reading.**
- *Statement.* Every nontrivial flat SU(2) vacuum on the observable domain is irreducible. In other words, no nontrivial vacuum is reducible, $`\chi \oplus \bar\chi`$, a flat U(1) connection placed in SU(2). It is equivalent to $`H_1 = 0`$ (§ II, item 5). (MOTIVATED at most)
- *Spectral form, from [@JDRedding](https://github.com/JDRedding) (DERIVED, standard).* On the closed $`M`$, an adjoint scalar that $`D_A^* D_A`$ annihilates is covariantly constant, so at a flat connection the kernel is the stabilizer's Lie algebra. R4 then says that the lowest eigenvalue $`\lambda_0`$ of $`D_A^* D_A`$ is positive at every nontrivial flat SU(2) connection. It is $`0`$ at the trivial vacuum, and on $`S^3/2I`$ it is $`8/R^2`$ at $`Q`$ and $`48/R^2`$ at $`Q'`$ ([Coexact Gap](../../bedrock/files/coexact-gap.md#44-the-ade-table), § 4.4). The coexact gap cannot stand in for it: that gap is $`4/R^2`$ at both the trivial vacuum and $`Q`$.
- *What it means (DERIVED, standard).* For the longitudinal field $`E = -D_A \varphi`$ on the background $`A`$, Gauss's law sets $`D_A^* D_A \varphi`$ equal to the adjoint charge density. The equation has a solution for every density exactly when $`\lambda_0 > 0`$, and each zero mode forces one component of the total charge, the density integrated against that mode, to vanish. So R4 says that no nontrivial vacuum forces a component of the total charge to zero. This restates R4 and does not ground it. The trivial vacuum has three such constraints ([The Three Vacua at One Loop](three-vacua-one-loop.md#ii-setting-and-reduction), § II, item 3), and a U(1) gauge field on any closed, connected space has one.
- *Without an exemption (DERIVED).* The trivial connection exists on every $`M`$, so no condition on the space can remove it, and its $`\lambda_0`$ is $`0`$. Since $`\lambda_0 = 0`$ exactly at the reducible connections, R4 says that exactly one flat SU(2) connection, up to gauge, has $`\lambda_0 = 0`$. That is the fewest any $`M`$ can have, and it is a total of one in § III's *reducible* column. The criterion doesn't change, but the count treats alike the vacua that a symmetry exchanges: for a nontrivial real $`\chi`$, an exact symmetry of pure SU(2) theory carries the trivial vacuum to $`\chi \oplus \chi`$ (§ VII, item 4). Both have $`\lambda_0 = 0`$, so the space fails R4; the *Statement* above reaches the same verdict by exempting one and excluding the other. The ground then has to say what is wrong with a second one.
- *A ground that fails: the vacuum's own charge (DERIVED).* A second vacuum with $`\lambda_0 = 0`$ would break its own constraint if its fermions' ground state carried a net SU(2) charge along a zero mode. For free Weyl fermions in any SU(2) representation it carries none. At $`\chi \oplus \bar\chi`$ the component of weight $`m`$ is twisted by $`\chi^{2m}`$. In three dimensions an antilinear map commutes with the Dirac operator and exchanges the twists $`\chi^{2m}`$ and $`\chi^{-2m}`$. So the weights $`m`$ and $`-m`$ have equal spectra, and their contributions to the charge cancel when both get the same spectral regularization. Positive scalar curvature and a flat twist exclude Dirac zero modes, so that ground state is unique. With a U(1) twisted as well, the map no longer pairs $`m`$ with $`-m`$ inside one field, and the argument does not apply. But an SU(2) holonomy can always be taken with the U(1) untwisted, so at this free level the charge rules out no space.
- *Ground.* The README's criterion, as stated, grounds neither the extension nor the broad reading (F1). The broad reading's ground is OPEN.

**R2 and R3.**
- *R2:* exactly one spin<sup>c</sup> structure exists on the observable domain. That is uniqueness among those available, not the choice of one.
- *R3:* the full topological flux algebra is commutative. Like the photon-vacuum count, it is a statement of free Maxwell theory, where it is R1's algebraic face.

**Catches, for every route.**
1. *Scope.* Settled in § V, within the ruling's adopted status.
2. *Which datum is the label.*
   - For U(1) on a spherical $`M`$, the bundle and the flat potential are one datum. For SU(2) on $`S^3/2I`$, one bundle carries three flat potentials. R1 counts components and R4 counts reducible vacua, so neither depends on the choice.
   - Read as "no nontrivial flat potential" for every gauge group, a rule excludes $`S^3/2I`$ itself, since the inclusion $`\Gamma \subset \mathrm{SU}(2)`$ is flat. (DERIVED)
   - Dappiaggi, Ruzzi and Vasselli support the flat-potential reading as an interpretation (Theorem 2.4), and on a spherical $`M`$ they construct the trivial sector only (§ II, item 6).
   - Read for flat potentials as conserved labels, a rule reaches the SU(2) vacua only where nothing dynamical joins them. Finite-action instantons join the trivial vacuum to $`Q`$ and $`Q`$ to $`Q'`$ (§ VIII); whether they join the vacua in the quantum theory is open.
3. *The vacua as generations.* § VIII's instantons make tunneling among the three vacua possible, but that they mix in the full quantum theory is not established. MIT reads the three vacua as three generations ([Three Generations](../../../README.md#three-generations)). Whether that reading needs them separately stationary, or only as distinct background sectors for the slot fields ([The Slot Degree Sectors](slot-degree-sectors.md#i-the-charge-of-the-frozen-action), § I), is OPEN.

**Ties.** Charge in the framework is assigned, not returned: $`T_3 + Y/2`$, with $`Y`$ the Standard Model's ([OpenWave criteria](/files/tools/files/openwave/README.md#the-criteria), row 1). Row 1 asks for an integer topological charge, which the slot page pursues through field degrees. No route here sets charge values.

**Not routes:**
- a rule built from the Möbius sign alone (§ IV);
- a unique vacuum once charged matter is present (§ IX).

## VII. Light and the twist

1. **Light is neutral.** Fluctuations of a U(1) field around a flat connection are ordinary one-forms, so the Maxwell fluctuation operator does not depend on the twist. Only charged fields see it: on $`S^3/2T`$ both twisted sectors of a charged scalar start at $`a = 4`$, eigenvalue $`24/R^2`$ (§ III). (DERIVED)
2. **The SU(2) field is charged under itself.** Its fluctuations live in the adjoint bundle, which depends on the vacuum; hence the gaps $`4/R_\Lambda^2`$, $`4/R_\Lambda^2`$ and $`36/R_\Lambda^2`$ (§ IV). (DERIVED in the coexact-gap paper)
3. **Topology.** The U(1) twists are distinct line bundles, joined by no path of connections. The three SU(2) vacua sit on one bundle. They are isolated among flat connections, since the first cohomology of each vacuum's adjoint bundle vanishes when $`\pi_1`$ is finite, and non-flat paths join them. (DERIVED)
4. **Dynamics.**
   - *U(1), classically.* Without monopoles, the bundle class on the spatial slice is the same at every time.
   - *U(1), in the free quantum theory.* The twist is a quantum number of the state and is not superselected (F3).
   - *Charged matter.* The electric one-form symmetry no longer relates the sectors (F3), and their one-loop vacuum energies can differ (§ IX).
   - *SU(2).* No topological obstruction separates the three vacua. Their Chern–Simons invariants fix only the fractional part of the instanton number of a path between them. The slot page gives $`cs(Q) \equiv -1/120`$ and $`cs(Q') \equiv -49/120`$ mod 1 ([The Slot Degree Sectors](slot-degree-sectors.md#iv-the-flat-bundle-and-the-energy), Proposition 9). So a path has instanton number $`\equiv 1/120`$ from the trivial vacuum to $`Q`$, $`\equiv 49/120`$ to $`Q'`$, and $`\equiv 2/5`$ from $`Q`$ to $`Q'`$, all mod 1 and up to sign convention.
   - *SU(2), twisted by a real character.* Let $`\chi`$ be a nontrivial real character of $`\Gamma`$. The SU(2) bundle twisted by $`\chi`$ is trivial (§ II, item 5), so there is a map $`h : S^3 \to \mathrm{SU}(2)`$ with $`h(\gamma x) = \chi(\gamma)\,h(x)`$. Transforming the connection by $`h`$ is well defined on $`S^3/\Gamma`$. It is not a gauge transformation of the SU(2) theory, since it multiplies holonomies by $`\chi`$, but it preserves the action and commutes with the Hamiltonian. So in pure SU(2) theory it is an exact symmetry: the electric one-form symmetry, which shifts the gauge field by a flat connection valued in the centre ([GKSW], § 4.2; [Anb26] writes it out on $`\mathbb{RP}^3`$). It carries the trivial vacuum to $`\chi \oplus \chi`$, so perturbation theory gives those two vacua equal energy at every order. Matter in half-integer representations breaks it. $`S^3/2I`$ has no such $`\chi`$. (DERIVED)
5. **The README's "no path through flat connections from one to another"** ([Three Generations](../../../README.md#three-generations)) gives isolation, no continuous moduli and no Goldstone mode as its reasons, and among flat connections it is exact. The qualifier matters: in the full configuration space the connections on the one bundle form an affine space, so a straight line joins any two (item 3), and finite-action instantons join the trivial vacuum to $`Q`$ and $`Q`$ to $`Q'`$ (§ VIII).

## VIII. Instantons between the vacua

The BPST instanton on $`\mathbb{R}^4`$ in regular gauge, $`A = \mathrm{Im}(\bar x\,dx)/(\lvert x\rvert^2 + \rho^2)`$ with $`x`$ a quaternion and $`\rho`$ its scale, is invariant under left multiplication $`x \mapsto qx`$ by every unit quaternion $`q`$, with no gauge transformation, since $`\overline{qx}\,d(qx) = \bar x\,dx`$. (DERIVED; [`flat_twist_instanton.py`](scripts/flat-twist-selection/flat_twist_instanton.py), I1)
- **It descends.** It passes to $`(\mathbb{R}^4 \setminus 0)/2I`$, which is conformal to the cylinder $`\mathbb{R} \times S^3/2I`$ through $`r = R\,e^{\tau/R}`$. There it reads $`A(\tau) = f(\tau)\,g^{-1}dg`$, with $`f = r^2/(r^2 + \rho^2)`$ and $`g = x/r`$, and it has no $`d\tau`$ component. For $`\rho = R`$, $`f = 1/(1 + e^{-2\tau/R})`$.
- **Duality and action (I2, I3).** It is anti-self-dual in the script's orientation; the sign is a convention. Its instanton number is 1 on $`\mathbb{R}^4`$, so 1/120 on the quotient, matching $`cs(Q)`$ mod 1 up to the sign convention, and its action is $`8\pi^2/(120\,g_{\mathrm{YM}}^2)`$.
- **End holonomies (I4).** They are trivial as $`\tau \to -\infty`$ and the standard connection $`Q`$ as $`\tau \to +\infty`$. On the order-10 generator the trace is $`\varphi`$, where $`Q'`$ would give $`1 - \varphi`$.
- **What it does not reach.** $`Q'`$, and no isometry carries it there (DERIVED). An orientation-preserving isometry of $`S^3/2I`$ lifts to $`x \mapsto q_1 x q_2^{-1}`$ with $`q_1`$ normalizing $`2I`$, and $`2I`$ is its own normalizer in SU(2), so the isometry acts on $`\pi_1`$ by an inner automorphism. $`S^3/2I`$ has no orientation-reversing isometry ([Claim Ledger](claim-ledger.md#executive-read)). The Galois automorphism, which exchanges $`Q`$ and $`Q'`$, is outer.
- **The instantons that reach $`Q'`$ are in print.** A path from the trivial vacuum to $`Q'`$ has instanton number $`\equiv \pm 49/120`$ mod 1, and one from $`Q`$ to $`Q'`$ has $`\equiv \pm 2/5`$ (§ VII, item 4), so the construction above, of charge 1/120, cannot reach $`Q'`$. Helle's graph of the flat connections of $`2I`$ joins the trivial vacuum to $`Q`$ and $`Q`$ to $`Q'`$, and not the trivial vacuum to $`Q'`$ ([Hel22], Proposition 4.25, whose $`\alpha`$ and $`\beta`$ are $`Q`$ and $`Q'`$ by Appendix A.5). Between two vacua the graph joins, the moduli space of instantons in the class of smallest positive charge is nonempty: Helle proves this in the proof of Theorem 4.1, attributed there to Kronheimer through Austin, and Proposition 4.16 identifies the equivariant instanton moduli space framed at the north pole with $`\mathbb{R} \times S^3/\Gamma'`$ for a second finite subgroup $`\Gamma' \subset \mathrm{SU}(2)`$. The relative Chern number is $`k/120`$, with $`k`$ the augmentation of the smallest actual solution $`H`$ of $`(2 - Q)H = \rho_1 - \rho_2`$ in the representation ring, with $`\rho_1`$ and $`\rho_2`$ the two ends as representations (Lemma 4.4, Proposition 4.12). From the trivial vacuum to $`Q`$ that gives $`k = 1`$, the construction above, with $`\Gamma' = Z_2`$. Between $`Q`$ and $`Q'`$ it gives $`k = 48`$ one way and $`k = 72`$ the other, relative charge 2/5 and 3/5, with $`\Gamma'`$ the binary dihedral group of order 24 and $`2O`$. (DERIVED in [Hel22]; the values are recomputed by I5, which also reproduces Helle's edge labels.)
- **On the carrier's domain.** Pulled back along the sixty-sheeted covering $`\mathbb{RP}^3 \to S^3/2I`$, the construction above keeps its form, has charge $`60/120 = 1/2`$, and joins the trivial connection to $`-I`$ (DERIVED; I7). Up to orientation it is the tunneling event of [Anb26], eq. (10), whose size and orientations form the cone $`\mathbb{R}^4/Z_2`$, matching $`\Gamma' = Z_2`$ above. In pure SU(2) theory on $`\mathbb{RP}^3`$ the two sectors are degenerate at every order of perturbation theory (§ VII, item 4). Semiclassically, at small radius and away from $`\theta = \pi`$, the dilute gas of such events splits them into their two equal superpositions, by an amount exponentially small in $`1/g_{\mathrm{YM}}^2`$, whose numerical prefactor [Anb26] does not compute. (DERIVED in [Anb26])
- **Why that does not carry over.** The equal mixing rests on the symmetry of § VII, item 4, which needs a nontrivial real character, and $`2I`$ has none. On $`S^3/2I`$ the trivial vacuum and $`Q`$ already differ by $`7/(90R)`$ at one loop ([The Three Vacua at One Loop](three-vacua-one-loop.md#v-the-values), § V), which at asymptotically weak coupling exceeds any tunneling amplitude. (INFERRED)
- **What none of this establishes.** That the vacua of $`S^3/2I`$ mix in the full quantum theory. That needs each path's weight there, its one-loop prefactor and any fermion zero modes, none of which is computed here. It bears on the generations reading (§ VI, catch 3), not on the selection.

## IX. The photon vacuum, free and with charge

**Free Maxwell theory (DERIVED).** Quantize as Freed, Moore and Segal do, with every bundle class in one Hilbert space.
1. The torsion-flux operators commute with the Hamiltonian. The magnetic ones act by a phase on each $`\mathcal{H}_b`$, which the Hamiltonian preserves. The electric ones tensor by a flat connection, which changes neither the curvature nor the electric field.
2. By their Theorem 1.20 these operators generate a finite Heisenberg group over $`H^1(M;\mathrm{U}(1)) \cong H_1`$ with a perfect pairing. Its irreducible representations in which the centre acts by its defining character have dimension $`\lvert H_1\rvert`$ (Stone–von Neumann for finite groups).
3. So every energy level has multiplicity divisible by $`\lvert H_1\rvert`$.
4. Each sector has exactly one vacuum. Its configuration space is the flat point plus the coexact one-forms, since $`H^1(M;\mathbb{R}) = 0`$, and the coexact spectrum is gapped.

So the free photon vacuum is exactly $`\lvert H_1\rvert`$-fold degenerate, and unique exactly when $`H_1 = 0`$. Freed, Moore and Segal do not state this; a text search of their paper found no statement on vacuum degeneracy.

**Charged matter can split the free vacuum energies at one loop (DERIVED; [`flat_twist_casimir.py`](scripts/flat-twist-selection/flat_twist_casimir.py)).** A charge-one field in the sector of a linear character $`\chi`$ is a section of the flat line bundle $`L_\chi`$. Tensoring by a flat line bundle does not carry it to another sector's field, so the electric-flux maps stop being symmetries, and the field's zero-point energy depends on $`\chi`$. The twisted levels of § III already show that its spectrum does. Take $`\Gamma \subset \mathrm{SU}(2)`$ acting by left translation, $`R = 1`$, and $`\theta_\gamma`$ the angle of $`\gamma \neq 1`$, whose eigenvalues are $`e^{\pm i\theta_\gamma}`$. A conformally coupled complex scalar has

```math
E(\chi) - E(1) = \frac{1}{8\lvert\Gamma\rvert} \sum_{\gamma \neq 1} \frac{1 - \mathrm{Re}\,\chi(\gamma)}{\sin^4(\theta_\gamma/2)},
```

which is positive for every nontrivial $`\chi`$: on every such $`S^3/\Gamma`$ the untwisted sector is the unique minimum. For a charged fermion take a massless Dirac field, since a single charged two-component field carries a gauge anomaly. With the spin structure of the left-invariant framing, which $`\Gamma`$ preserves, each of its two-component halves has

```math
E(\chi) - E(1) = -\frac{1}{8\lvert\Gamma\rvert} \sum_{\gamma \neq 1} \frac{(1 - \mathrm{Re}\,\chi(\gamma))\cos^2(\theta_\gamma/2)}{\sin^4(\theta_\gamma/2)}.
```

The Dirac field has twice this. Every twisted sector lies strictly lower, except on $`\mathbb{RP}^3`$, where the only term has $`\theta = \pi`$ and the two sectors tie. So, relative to that spin structure, the fermion's lowest sector is twisted. Across the script's rows it is twofold where a conjugate pair ties (the odd lens spaces, $`S^3/2T`$, the prism spaces of order $`4m`$ with $`m`$ odd), twofold where two real characters tie (the prism spaces of order $`4m`$ with $`m`$ even, from order 16), threefold on the prism space of order 8, twofold on $`\mathbb{RP}^3`$ through the tie, and unique on the even lens spaces from $`L(4,1)`$ and on $`S^3/2O`$.

Both sums depend on $`\chi`$ only through $`\mathrm{Re}\,\chi`$, so $`E(\chi) = E(\bar\chi)`$ exactly, for both fields. The formulas are checked two independent ways on every row of § III's table, by closed-form Abel sums and by Hurwitz zeta, and they reproduce the $`S^3`$ values 1/240 per real scalar and 17/960 per two-component fermion (C1 to C5).

**The general fact is old.** Isham's abstract states that twisted fields' regularized vacuum self-energies differ from the untwisted ones [Ish78]. The slot relation's record cites the $`\mathcal N = 4`$ result that the supersymmetric Casimir energy on $`S^3/\Gamma`$ does not depend on the holonomy, and notes that in general $`\mathcal N = 1`$ theories a nontrivial holonomy costs energy, shown for $`S^3/Z_k`$; the same entry reports that the $`\mathcal N = 1`$ or non-supersymmetric computation on $`S^3/2I`$ was not located ([The Slot Relation](slot-relation.md#vi-checks-of-a-frozen-relation), § VI, R4). The method of images used here extends to the SU(2) holonomy sectors: for a field in a representation $`V`$ of SU(2), with holonomy $`\rho`$, replace the factor $`1 - \mathrm{Re}\,\chi(\gamma)`$ by $`\dim V - \mathrm{Re}\,\chi_V(\rho(\gamma))`$, where $`\chi_V`$ is the character of $`V`$. That computation is not done here; [The Three Vacua at One Loop](three-vacua-one-loop.md) does it for the pure gauge field at one loop.

**Consequence.** With charged matter, at one loop, the vacuum count is fixed by the energetics of the charged content, as in Hosotani's mechanism (§ IV), and no longer tracks $`H_1`$. A unique vacuum then selects nothing: with charged scalars it holds on every single-action $`S^3/\Gamma`$, and with charged fermions it fails on $`S^3/2T`$ and holds on $`S^3/2O`$. "The photon vacuum is unique" survives only as the free-field form of R1 (§ VI).

## X. What stays open

1. A ground in MIT for R1, or for R4 in its broad reading (§ VI). The interacting-theory reading of R1 is the nearest candidate; it is interpretive and assumes no dynamical monopoles (F3). The question is tracked in [Issue #34](https://github.com/dmobius3/mode-identity-theory/issues/34).
2. The ruling's status. The scope inherits an adopted ruling (§ V).
3. The U(1) field and the photon's domain (§ V).
4. The quantum contribution of the instantons connecting the three vacua (§ VIII). It bears on the generations reading, not on the selection.
5. The vacuum energies of the SU(2) holonomy sectors (§ IX), beyond the pure gauge field at one loop, which [The Three Vacua at One Loop](three-vacua-one-loop.md) computes.

## XI. Search report

Searches of INSPIRE, Crossref and the web on 2026-12-18 and 2026-12-19 paired the homology sphere and cosmic topology with gauge fields, flat connections, spin structures and torsion, and looked for Aharonov–Bohm sectors on multiply connected spaces and Maxwell theory on lens spaces. They found these nearest works, none of which requires $`H_1 = 0`$ or selects a topology:
- Freed, Moore and Segal [FMS], and Dappiaggi, Ruzzi and Vasselli [DRV] (§ II, item 6);
- Marcolli, Pierpaoli and Teh [MPT], the spectral action on candidate spherical topologies;
- Isham [Ish78] (§ IX);
- Dowker and Banach [DB78], metadata only;
- Dowker [Dow09], spectral functions for twisted forms on homogeneous Clifford–Klein factors of $`S^3`$, abstract only;
- the nLab page "cosmic electromagnetism" [nLab], a wiki page and not peer reviewed, which treats flat fields with holonomy on tori and lens spaces, with the Freed–Moore–Segal uncertainty as a possible probe, and has no Poincaré sphere and no selection;
- a 2026 preprint on $`S^3/2I`$ [Kee26], which reads particle content from the cohomology of $`S^3`$ and the scalar spectrum of the quotient, takes the space from companion papers, and has no flat connection;
- a 2026 preprint on flat connections and their monodromy as probes of a flat compact topology, worked for the cubic 3-torus [Dav26], read through its Zenodo description, with no spherical space and no selection;
- two further hits, read through their arXiv abstracts: the spinor bundles of the closed homogeneous and isotropic universe [Sha07], and axioms of topological electromagnetism [Del05].

Two later additions, found on 2026-12-22 and not by the searches above:
- [Anb26], a preprint of November 2026 on SU(N) gauge theory on $`\mathbb{RP}^3`$ and the other lens spaces (§ IV, § VII, § VIII). It does not treat $`S^3/2I`$, and it selects no topology.
- [Kee26b], a preprint of June 2026 from the same programme as [Kee26], which builds $`S^3/2I`$ from the icosahedral group. It lists $`H_1 = 0`$ as a property of the space that follows from perfectness, not as a requirement, and it states that, with its frustration conjecture set aside, no link in its chain carries a selection principle.

No peer-reviewed work was located that requires physical space to have $`H_1 = 0`$, or that uses flat U(1) sectors to select a cosmic topology. That is a search result, not a proof of novelty.

## References

- **[Anb26]** M. M. Anber, "Center anomalies without twists: torsion, exact degeneracies, and condensates", arXiv:[2611.21743](https://arxiv.org/abs/2611.21743) (2026), version 1, a preprint. Read whole.
- **[Dav26]** B. R. Davis, "Why the Universe Looks Random (And Isn't): A Topological Phase Transition at the Edge of Observability", Zenodo preprint (2026), doi:[10.5281/zenodo.19038092](https://doi.org/10.5281/zenodo.19038092). Zenodo description only.
- **[Del05]** D. H. Delphenich, "On the axioms of topological electromagnetism", *Annalen Phys.* **14** (2005) 347–377, arXiv:[hep-th/0311256](https://arxiv.org/abs/hep-th/0311256). Abstract only.
- **[DB78]** J. S. Dowker and R. Banach, "Quantum field theory on Clifford-Klein space-times. The effective Lagrangian and vacuum stress-energy tensor", *J. Phys. A: Math. Gen.* **11** (1978) 2255–2284, doi:[10.1088/0305-4470/11/11/012](https://doi.org/10.1088/0305-4470/11/11/012). Metadata only.
- **[Dow09]** J. S. Dowker, "Group theory aspects of spectral problems on spherical factors", arXiv:[0907.1309](https://arxiv.org/abs/0907.1309) (2009). Abstract only.
- **[DRV]** C. Dappiaggi, G. Ruzzi and E. Vasselli, "Aharonov–Bohm superselection sectors", *Lett. Math. Phys.* **110** (2020) 3243–3278, doi:[10.1007/s11005-020-01335-4](https://doi.org/10.1007/s11005-020-01335-4), arXiv:[1912.05297](https://arxiv.org/abs/1912.05297). Read in the body: § 2 with Theorem 2.4, Theorems 4.3 to 4.5, § 4.4, § 5.
- **[FMS]** D. S. Freed, G. W. Moore and G. Segal, "The uncertainty of fluxes", *Commun. Math. Phys.* **271** (2007) 247–274, doi:[10.1007/s00220-006-0181-3](https://doi.org/10.1007/s00220-006-0181-3), arXiv:[hep-th/0605198](https://arxiv.org/abs/hep-th/0605198). Read in the body: § 1, (1.16) to Definition 1.29.
- **[FMSh]** D. S. Freed, G. W. Moore and G. Segal, "Heisenberg groups and noncommutative fluxes", *Ann. Phys.* **322** (2007) 236–285, doi:[10.1016/j.aop.2006.07.014](https://doi.org/10.1016/j.aop.2006.07.014), arXiv:[hep-th/0605200](https://arxiv.org/abs/hep-th/0605200). Read in the body: § 3, (3.37) to (3.41).
- **[GKSW]** D. Gaiotto, A. Kapustin, N. Seiberg and B. Willett, "Generalized global symmetries", *JHEP* **02** (2015) 172, doi:[10.1007/JHEP02(2015)172](https://doi.org/10.1007/JHEP02(2015)172), arXiv:[1412.5148](https://arxiv.org/abs/1412.5148). Read in the body: § 4.1, § 4.2 (first two paragraphs) and § 5.1.
- **[GLLUW]** E. Gausmann, R. Lehoucq, J.-P. Luminet, J.-P. Uzan and J. Weeks, "Topological lensing in spherical spaces", *Class. Quantum Grav.* **18** (2001) 5155–5186, doi:[10.1088/0264-9381/18/23/311](https://doi.org/10.1088/0264-9381/18/23/311), arXiv:[gr-qc/0106033](https://arxiv.org/abs/gr-qc/0106033). Read in the body: § 4.
- **[Hel22]** G. O. Helle, "Equivariant instanton Floer homology and calculations for the binary polyhedral spaces", arXiv:[2203.09471](https://arxiv.org/abs/2203.09471) (2022). Read in the body: § 4, Theorems 4.1, 4.2 and 4.6, Lemmas 4.4 and 4.5, Propositions 4.12, 4.16 and 4.25, Corollary 4.14; Appendix A.5.
- **[Hos83]** Y. Hosotani, "Dynamical mass generation by compact extra dimensions", *Phys. Lett. B* **126** (1983) 309–313, doi:[10.1016/0370-2693(83)90170-3](https://doi.org/10.1016/0370-2693(83)90170-3). Abstract only.
- **[Hos89]** Y. Hosotani, "Dynamics of nonintegrable phases and gauge symmetry breaking", *Ann. Phys.* **190** (1989) 233, doi:[10.1016/0003-4916(89)90015-8](https://doi.org/10.1016/0003-4916(89)90015-8). Abstract only.
- **[Ish78]** C. J. Isham, "Twisted quantum fields in a curved space-time", *Proc. R. Soc. Lond. A* **362** (1978) 383–404, doi:[10.1098/rspa.1978.0140](https://doi.org/10.1098/rspa.1978.0140). Abstract only.
- **[Kee26]** C. Keeble, "Spectral Geometry of the Poincaré Homology Sphere: Particle Structure, Gauge Symmetry, and the Proton–Electron Mass Ratio from S³/2I", Zenodo preprint (2026), version 4.0, doi:[10.5281/zenodo.20682288](https://doi.org/10.5281/zenodo.20682288). Read whole.
- **[Kee26b]** C. Keeble, "Can the Universe Grow Through Self-Reference?", Zenodo preprint (2026), version 3.13, doi:[10.5281/zenodo.20632522](https://doi.org/10.5281/zenodo.20632522). Read in the body: abstract, § 8 to § 10.
- **[MPT]** M. Marcolli, E. Pierpaoli and K. Teh, "The spectral action and cosmic topology", *Commun. Math. Phys.* **304** (2011) 125, doi:[10.1007/s00220-011-1211-3](https://doi.org/10.1007/s00220-011-1211-3). Abstract only.
- **[nLab]** nLab, "cosmic electromagnetism", [ncatlab.org/nlab/show/cosmic+electromagnetism](https://ncatlab.org/nlab/show/cosmic+electromagnetism), revised 2024-06-07. Whole page.
- **[Sha07]** R. Sharipov, "On the spinor structure of the homogeneous and isotropic universe in closed model", arXiv:[0708.1171](https://arxiv.org/abs/0708.1171) (2007). Abstract only.
- **[Tur97]** V. Turaev, "Torsion invariants of Spin<sup>c</sup>-structures on 3-manifolds", *Math. Res. Lett.* **4** (1997) 679–695, doi:[10.4310/MRL.1997.v4.n5.a6](https://doi.org/10.4310/MRL.1997.v4.n5.a6). Metadata only.

## Files

In [`scripts/flat-twist-selection/`](scripts/flat-twist-selection/), with the SHA-256 of every other file in `SHA256SUMS`. Each script runs in under a second, and each carries planted defects (arms), run with `--arms`, every one of which goes red for its named reason:
- `flat_twist_table.py`: § III's table, from characters computed numerically (Burnside–Dixon) and compared with hand predictions on every row, and the six statements S1 to S6. Seven arms.
- `flat_twist_table.out` and `flat_twist_table_arms.out`: its outputs.
- `flat_twist_instanton.py`: checks I1 to I7, for § VIII and for § IV's degeneracy at $`\theta = \pi`$: invariance under both generators of $`2I`$, anti-self-duality, the instanton number, the end holonomies, the smallest solutions of Helle's equation with Helle's edge labels, the Chern–Simons shifts by real characters, and the pullback to $`\mathbb{RP}^3`$. It imports the table script's groups and characters. Seven arms.
- `flat_twist_instanton.out` and `flat_twist_instanton_arms.out`: its outputs.
- `flat_twist_casimir.py`: § IX's checks C1 to C5: closed form against Hurwitz zeta on every row and sector, the scalar's untwisted minimum, the fermion's twisted minimum with the tie on $`\mathbb{RP}^3`$, conjugate pairing, and the $`S^3`$ anchors. It imports the table script's groups and characters. Three arms.
- `flat_twist_casimir.out` and `flat_twist_casimir_arms.out`: its outputs.

The outputs were produced with Python 3.13.13 and numpy 2.5.0.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
