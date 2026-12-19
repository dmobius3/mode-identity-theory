<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Three Vacua at One Loop

**Type:** Result
**State:** Closed
**Status (2026-12-19):** Derived, checked by one script. At one loop, with zeta regularization, pure SU(2) Yang–Mills theory on $`\mathbb{R} \times S^3/2I`$ has vacuum energies $`E_{\mathrm{triv}} R = -349/225`$, $`E_Q R = -221/150`$ and $`E_{Q'} R = 79/150`$ in its three flat vacua (§ V). The trivial vacuum lies lowest, $`Q`$ lies $`7/(90R)`$ above it, and $`Q'`$ lies exactly $`2/R`$ above $`Q`$, at the first oscillator excitation of $`Q`$. The differences do not depend on the scheme (§ VI). The method is in print [DJ89], and the SU(2) values were not located in any text read (§ VIII). Not established: control at the coupling of a physical SU(2), the effect of matter, mixing, and any reading of these energies as generation data (§ VII).
**Summary:** The one-loop vacuum energies of pure SU(2) Yang–Mills theory in the three flat vacua on $`\mathbb{R} \times S^3/2I`$, and what they do not settle.
**Inputs:** `flat-twist-selection.md` (§IV, §VIII, §IX, §X), `slot-relation.md` (§IV, §VI R4, §VIII), `../../bedrock/files/coexact-gap.md` (§3.2, Proposition 3.1; §4.4), `../../../../spectrum/files/yang-mills.md` (§II, §III), `scripts/three-vacua-one-loop/`, `scripts/flat-twist-selection/flat_twist_table.py`.
**Parent:** `flat-twist-selection.md`
**Related:** [Three Generations](../../../README.md#three-generations), [Yang–Mills](../../../../spectrum/files/yang-mills.md), [Coexact Gap](../../bedrock/files/coexact-gap.md), [The Flat Twist and the Selection of 2I](flat-twist-selection.md), [The Slot Relation](slot-relation.md).

## I. The question

The flat SU(2) connections on $`S^3/2I`$ are the trivial connection $`\rho_{\mathrm{triv}}`$, the standard connection $`Q`$ and its Galois conjugate $`Q'`$ ([Yang–Mills](../../../../spectrum/files/yang-mills.md#ii-three-vacua), § II). Every flat connection has zero classical energy, so the three vacua are classically degenerate ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#iv-the-selection-theorem-conditionally), § IV). Their fluctuation spectra differ: the coexact gaps are $`4/R^2`$, $`4/R^2`$ and $`36/R^2`$ ([Yang–Mills](../../../../spectrum/files/yang-mills.md#iii-the-spectral-filter), § III; [Coexact Gap](../../bedrock/files/coexact-gap.md#44-the-ade-table), § 4.4). So their zero-point energies can differ.

Two pages record the computation as not done. The parent page gives the rule that extends its method of images to the SU(2) holonomy sectors, does not carry it out, and lists it as open ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#ix-the-photon-vacuum-free-and-with-charge), § IX and § X, item 5). The slot relation's check R4 records that the $`\mathcal N = 1`$ or non-supersymmetric computation on $`S^3/2I`$ was not located in a search ([The Slot Relation](slot-relation.md#vi-checks-of-a-frozen-relation), § VI). This page does it for the gauge field itself, at one loop.

## II. Setting and reduction

1. **Setting (DEFINITION).** SU(2) Yang–Mills theory on the static spacetime $`\mathbb{R} \times M`$, with $`M = S^3/2I`$ and $`2I`$ acting on the round $`S^3`$ of radius $`R`$ by left translation, in units $`\hbar = c = 1`$. This is the Yang–Mills page's setting ([Yang–Mills](../../../../spectrum/files/yang-mills.md#ii-three-vacua), § II and § III).
2. **The vacua (DERIVED on the Yang–Mills page).** The adjoint bundles are $`\mathrm{ad}\,\rho_{\mathrm{triv}} = 3R_0`$, the trivial bundle of rank 3, $`\mathrm{ad}\,Q = \mathrm{Sym}^2 Q = R_3`$ and $`\mathrm{ad}\,Q' = \mathrm{Sym}^2 Q' = R_4`$. Each has $`H^1(M; \mathrm{ad}\,\rho) = 0`$, so there are no moduli and no fluctuation of zero frequency.
3. **The one-loop energy (DERIVED, standard).** Around a flat connection the quadratic part of the action is the twisted Hodge Laplacian on $`\mathrm{ad}\,\rho`$-valued 1-forms; the curvature term drops out, since $`F = 0`$. The physical oscillators are the coexact 1-forms, of frequency $`m/R`$ on the coexact level of eigenvalue $`m^2/R^2`$:
   - *Gauge and ghost modes cancel.* An exact mode $`d_A\lambda`$ has the frequency of the scalar $`\lambda`$. So in a covariant gauge the time component and the longitudinal modes cancel the two ghosts mode by mode, and temporal gauge with Gauss's law leaves the same oscillators. Dowker treats the Maxwell field the same way, with transverse modes, and notes that the ghost zero mode matters only for determinants ([Dow04], § 10).
   - *Zero modes.* At the trivial connection, $`H^0(M; \mathrm{ad}\,\rho_{\mathrm{triv}}) = \mathfrak{su}(2)`$ gives the constant gauge rotations. These are symmetries, not oscillators, and add nothing. At $`Q`$ and $`Q'`$, $`H^0 = 0`$.
   - *Gauss's law.* At the trivial connection, Gauss's law on the closed $`M`$ also requires physical states to be invariant under the residual constant SU(2). The oscillator vacuum is invariant, so its energy is unchanged; the constraint matters for excited states. For $`Q`$ and $`Q'`$ the residual group is the centre, which acts trivially on ad-valued fields.

So the one-loop energy of the vacuum $`\rho`$ is

```math
E_\rho = \frac{1}{2R} \sum_{m \ge 2} N_\rho(m)\, m,
```

with $`N_\rho(m)`$ the multiplicity of the coexact level $`m`$.

## III. The spectrum

Proposition 3.1 of the Coexact Gap paper, with the twist $`\tau = \mathrm{ad}\,\rho`$, which is real, gives the multiplicity of level $`m`$ ([Coexact Gap](../../bedrock/files/coexact-gap.md#3-the-coexact-spectrum-and-its-descent), § 3.2; DERIVED there):

```math
N_\rho(m) = (m - 1)\,\langle V_m, \mathrm{ad}\,\rho \rangle + (m + 1)\,\langle V_{m-2}, \mathrm{ad}\,\rho \rangle, \qquad \langle A, B \rangle = \frac{1}{120} \sum_{g \in 2I} \chi_A(g)\,\chi_B(g).
```

Here $`V_j`$ is the $`(j+1)`$-dimensional irreducible representation of SU(2), restricted to $`2I`$. The left content of level $`m`$ is $`V_m\vert_{2I} \oplus V_{m-2}\vert_{2I}`$, and the factors $`m - 1`$ and $`m + 1`$ are the dimensions of the right factors $`V_{m-2}`$ and $`V_m`$. The first values (Y1):

| $`m`$ | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| $`N_{\mathrm{triv}}(m)`$ | 9 | 0 | 0 | 0 | 0 | 33 |
| $`N_Q(m)`$ | 1 | 5 | 0 | 0 | 9 | 24 |
| $`N_{Q'}(m)`$ | 0 | 0 | 5 | 9 | 9 | 13 |

The odd levels are empty for all three, since $`-1 \in 2I`$ acts trivially on every adjoint and by $`-1`$ on $`V_j`$ for odd $`j`$ (DERIVED). The first levels are 2, 2 and 6, the gaps of § I.

## IV. The image form

Write $`t = \mathrm{tr}\,g`$ for $`g \in 2I`$, and $`\chi_{\mathrm{ad}}(g) = t_\rho(g)^2 - 1`$, with $`t_\rho(g) = \mathrm{tr}\,\rho(g)`$, for the character of $`\mathrm{ad}\,\rho`$. Substitute the character sums into $`E_\rho`$, and exchange the finite sum over $`g`$ with the regularized sum over $`m`$ (DERIVED):

```math
E_\rho R = \frac{1}{240} \Big[\, 3 \cdot \frac{11}{60} + \sum_{g \neq 1} \chi_{\mathrm{ad}}(g)\, f(t_g) \Big], \qquad f(t) = \frac{1 - t}{(1 - t/2)^2}.
```

- *The identity.* Each of the three components of the adjoint gives the sum on $`S^3`$. Its level-$`m`$ multiplicity is $`2(m^2 - 1)`$, and $`\sum_m 2m(m^2 - 1) = 2\zeta(-3) - 2\zeta(-1) = 11/60`$.
- *The other elements, step 1.* With $`\chi_j(g) = U_j(t/2)`$, the Chebyshev polynomials of the second kind, the generating function is $`G(r) = \sum_j \chi_j(g)\, r^j = 1/(1 - tr + r^2)`$. The sum $`\sum_{m \ge 2} m\,[(m-1)\chi_m(g) + (m+1)\chi_{m-2}(g)]\, r^m`$ equals $`r^2 G''(r) + r\,(r^3 G(r))''`$, which at $`r = 1`$ is $`2G''(1) + 6G'(1) + 6G(1) = 4(1 - t)/(2 - t)^2 = f(t)`$.
- *Step 2.* For $`g \neq 1`$, $`2 - t > 0`$, so $`G`$ is regular at $`r = 1`$. The coefficients $`a_g(m) = (m - 1)\chi_m(g) + (m + 1)\chi_{m-2}(g)`$ are a finite sum of polynomials times mean-zero periodic sequences, so their Dirichlet series is entire, and its value at $`s = -1`$ equals the Abel limit above.
- *Step 3.* Y3 checks the result exactly against the spectrum alone (§ V).

**In print.** For a single untwisted component, the Maxwell field, this is the angle form of [Dow04], eq. (96). With $`t = 2\cos\theta_g`$, where $`e^{\pm i\theta_g}`$ are the eigenvalues of $`g`$, the kernel reads $`f = \csc^2(\theta_g/2) - \tfrac14\csc^4(\theta_g/2)`$. Dowker attributes that form to [DJ89].

## V. The values

The nine classes of $`2I`$, with $`\varphi = (1 + \sqrt5)/2`$. The column for $`Q'`$ is the Galois conjugate of the column for $`Q`$.

| size | $`t`$ | $`f(t)`$ | $`\chi_{\mathrm{ad}}`$, trivial | $`\chi_{\mathrm{ad}}`$, $`Q`$ | $`\chi_{\mathrm{ad}}`$, $`Q'`$ |
|---|---|---|---|---|---|
| 1 | 2 | (the identity) | 3 | 3 | 3 |
| 12 | $`\varphi`$ | $`-4\varphi^3 = -8 - 4\sqrt5`$ | 3 | $`\varphi`$ | $`-1/\varphi`$ |
| 20 | 1 | 0 | 3 | 0 | 0 |
| 12 | $`1/\varphi`$ | $`4/5`$ | 3 | $`-1/\varphi`$ | $`\varphi`$ |
| 30 | 0 | 1 | 3 | $`-1`$ | $`-1`$ |
| 12 | $`-1/\varphi`$ | $`4/\varphi^3 = -8 + 4\sqrt5`$ | 3 | $`-1/\varphi`$ | $`\varphi`$ |
| 20 | $`-1`$ | $`8/9`$ | 3 | 0 | 0 |
| 12 | $`-\varphi`$ | $`4/5`$ | 3 | $`\varphi`$ | $`-1/\varphi`$ |
| 1 | $`-2`$ | $`3/4`$ | 3 | 3 | 3 |

**The values (DERIVED; Y2 and Y3).**

| vacuum | adjoint | first level | $`E R`$ | $`(E - E_{\mathrm{triv}}) R`$ |
|---|---|---|---|---|
| trivial | $`3R_0`$ | 2 | $`-349/225 \approx -1.5511`$ | 0 |
| $`Q`$, standard | $`\mathrm{Sym}^2 Q = R_3`$ | 2 | $`-221/150 \approx -1.4733`$ | $`7/90 \approx 0.0778`$ |
| $`Q'`$, Galois | $`\mathrm{Sym}^2 Q' = R_4`$ | 6 | $`79/150 \approx 0.5267`$ | $`187/90 \approx 2.0778`$ |

By hand:
- **$`E_{Q'} - E_Q = 2/R`$.** Only the classes of orders 5 and 10 tell $`Q`$ from $`Q'`$. On the order-5 classes, $`t = 1/\varphi`$ and $`t = -\varphi`$, $`f = 4/5`$ on both, and the two characters swap, so they cancel. The order-10 classes, $`t = \varphi`$ and $`t = -1/\varphi`$, give $`12\,[(-\sqrt5)(-4\varphi^3) + \sqrt5 \cdot 4\varphi^{-3}] = 48\sqrt5\,(\varphi^3 + \varphi^{-3}) = 48\sqrt5 \cdot 2\sqrt5 = 480`$, and $`480/240 = 2`$.
- **$`E_Q - E_{\mathrm{triv}} = 7/(90R)`$.** Sum $`(\chi_{\mathrm{ad}, Q} - 3)\, f`$ over $`g \neq 1`$, class by class. The class $`t = 0`$ gives $`-120`$, and $`t = -1`$ gives $`-160/3`$. The classes $`t = \pm 2`$ and $`t = 1`$ give 0. The order-10 classes give $`144\varphi + 48`$ at $`t = \varphi`$ and $`192 - 144\varphi`$ at $`t = -1/\varphi`$, and the two order-5 classes together give $`-48`$, so these four give 192. The total is $`56/3`$, and $`(56/3)/240 = 7/90`$.
- **$`E_{\mathrm{triv}} = -349/(225R)`$, three Maxwell fields.** Over $`g \neq 1`$, $`\sum f = -22369/180`$, so one Maxwell field gives $`(1/240)(11/60 - 22369/180) = -349/675`$. That is $`-698/1350`$, Dowker's value for the Maxwell field on the dodecahedral space ([Dow04], eq. (95)), and three times it is $`-349/225`$.
- **$`Q'`$ sits at the first excitation of $`Q`$ (DERIVED).** The lowest level of $`Q`$ is $`m = 2`$, of multiplicity 1, so its first oscillator excitation lies $`2/R`$ above $`E_Q`$: exactly at $`E_{Q'}`$. Whether higher orders split the two, and whether instantons mix them, is OPEN.

## VI. Scheme

- **Absolute values (DERIVED, except where marked).** $`N_\rho`$ is a quadratic quasi-polynomial in $`m`$ of period 60, so the spectral zeta function $`\sum_m N_\rho(m)\, m^{-s}`$ is a finite sum of Hurwitz zeta functions, with poles only at $`s = 3`$, 2 and 1. It is regular at $`s = -1`$, so the zeta value is finite and carries no logarithm. The local counterterms built from the gauge field vanish on a flat connection. Those built from the metric shift every sector's energy by the same amount, since the three adjoint bundles have the same rank (INFERRED, by locality). So the absolute values carry one common, scheme-dependent shift.
- **Differences (DERIVED).** With any common smooth, rapidly decreasing frequency cutoff normalized to unity at zero, the divergent terms come from the poles at $`s = 3`$, 2 and 1. Their coefficients depend only on the average of the quadratics over the 60 residue classes, which is $`(m^2 - 1)/20`$ for all three vacua (Y4). So the differences are finite, and the same in every such scheme.

## VII. What this does not establish

1. **Weak coupling (INFERRED, standard).** One loop is the leading term when the coupling at the scale $`1/R`$ is small. Pure SU(2) Yang–Mills theory is asymptotically free, so perturbative control requires $`R\,\Lambda_{\mathrm{YM}} \ll 1`$, with $`\Lambda_{\mathrm{YM}}`$ the theory's scale. The Yang–Mills page works at the linearized level (the table at the head of [Yang–Mills](../../../../spectrum/files/yang-mills.md)), and these energies share that scope. The pages cited here fix neither that hierarchy nor which SU(2) is meant (OPEN).
2. **Matter (OPEN).** Matter charged under the chosen SU(2) can contribute holonomy-dependent zero-point energies, through the same image sum with its own image term, and the parent page gives the rule ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#ix-the-photon-vacuum-free-and-with-charge), § IX). For the gauge field it reads $`(E_\rho - E_{\mathrm{triv}}) R = -\tfrac{1}{240} \sum_{g \neq 1} (3 - \chi_{\mathrm{ad}}(g))\, f(t_g)`$, which § IV reproduces. So the ordering here is for the gauge field alone.
3. **Mixing (INFERRED).** The parent page's instantons connect the three vacua ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#viii-instantons-between-the-vacua), § VIII). At weak coupling the one-loop splittings are of order $`1/R`$, while tunneling is exponentially small in $`1/g_{\mathrm{YM}}^2`$, with action $`8\pi^2/(120\,g_{\mathrm{YM}}^2) = \pi^2/(15\,g_{\mathrm{YM}}^2)`$ from the trivial vacuum to $`Q`$. The trivial vacuum has the lowest perturbative vacuum energy. The $`Q'`$ vacuum is degenerate with the first oscillator excitation of $`Q`$ at this order. Higher-order splitting and mixing remain open.
4. **Generations (OPEN).** MIT identifies the three vacua with the three generations and leaves open which carries which ([Three Generations](../../../README.md#three-generations)). These are vacuum energies of the gauge field, not particle masses, and the pages cited here give no rule taking a sector's vacuum energy to a generation's mass. So no assignment follows, and none is drawn.
5. **The slot relation.** Holonomy-sector vacuum energies enter that registration only as checks, the checks run only after its relation $`F`$ is frozen, and R4 applies only to energies measured from a zero common to all sectors ([The Slot Relation](slot-relation.md#iv-inputs), § IV and § VI). It was reported OPEN, with no $`F`$ frozen and the checks not run (§ VIII there). This page does not run R4. These values satisfy the common-zero requirement for pure SU(2) Yang–Mills theory, since their absolute values carry one common shift (§ VI, INFERRED there), and they are now known, so a later registration that used them as a check would register with them in hand.

## VIII. Prior work and search report

**The method is in print.**
- **[DJ89].** Dowker and Jadhav analyze gauge symmetry breaking by Wilson loops on space-times whose spatial section is $`\mathbb{R}^d \times S^3/\Gamma`$, for every $`\Gamma`$ that gives a homogeneous space, concentrating on pure SU(3) and SU(5) gauge theory. Their abstract states that symmetry breaking can occur at $`d = 0`$ for every $`\Gamma`$, and that explicit forms for the vacuum energies are given for lens and prism spaces. Dowker later describes the paper as computing the Casimir energy "for various fields, representations and factors" ([Dow09], p. 1). Its body was not read here; it is behind the publisher's paywall, and INSPIRE links no scan. The values on this page are computed by the method of [DJ89]: the image form of § IV, whose untwisted Maxwell case [Dow04], eq. (96), attributes to it.
- **[Dow04]** (body). The untwisted Maxwell values on the homogeneous $`S^3/\Gamma`$ of even order, eq. (95), whose values on $`\mathbb{RP}^3`$ and $`S^3/2I`$ anchor Y5, and the angle form of eq. (96) (§ IV). Twisting by $`\mathrm{Hom}(\Gamma, \mathrm{U}(N))`$ is mentioned in § 12 and not done.
- **[NS88]** (body). The one-loop energies of the Wilson-loop sectors on $`M^4 \times S^3/Z_2`$, a Kaluza–Klein setting, with the bookkeeping of transverse, longitudinal, ghost and scalar parts. [FRB88] (metadata only) posed the question it answers.
- **[Dow09]** (body, § 1, § 2 and § 7). Machinery that reduces any twisted spectral quantity on the tetrahedral, octahedral and icosahedral factors to lens spaces. Applications are deferred.
- **Other related works.** [Hik06]: $`\mathcal N = 4`$ U(N) theory on $`S^3/Z_k`$ with general holonomy, lens spaces only. [Ju24] (body, § 5 and § 6): supersymmetric Casimir energies, with $`2I`$ not computed directly. [Dow06]: tessellations, with the trivial and sign twistings only. [DB78] (abstract): scalars.

**The SU(3) sectors (DERIVED; Y6).** By the same method, the five flat SU(3) connections on $`S^3/2I`$ are the trivial one, $`Q \oplus 1`$, $`Q' \oplus 1`$, $`R_3`$ and $`R_4`$, with adjoints $`8R_0`$, $`R_3 \oplus R_0 \oplus 2Q`$, $`R_4 \oplus R_0 \oplus 2Q'`$, $`R_3 \oplus R_7`$ and $`R_4 \oplus R_7`$. The untwisted energy is $`-2792/(675R)`$, and the untwisted energy minus each twisted one is $`107/120`$, $`-613/120`$, $`-41/15`$ and $`-71/15`$, in units of $`1/R`$. The $`R_3`$ and $`R_4`$ sectors share $`R_7`$, so their difference is $`E_{Q'} - E_Q = 2/R`$: the SU(2) gap is carried by the SU(3) sectors. The $`Q \oplus 1`$ sector lies below the untwisted one, consistent with the abstract's statement that symmetry breaking can occur at $`d = 0`$ for every $`\Gamma`$. [DJ89]'s body was not read, so these values are not compared with it here.

**Search report.** On 2026-12-19: INSPIRE, 44 queries in two passes, by title and then by free text; the 44 records citing [DJ89]; one web search; and the arXiv and Crossref APIs, for metadata. No text read gives the SU(2) values on $`S^3/2I`$. That is a search result, not a proof of novelty. Whether [DJ89]'s body already holds them is not checked.

## IX. What stays open

1. Higher orders: whether they split $`Q'`$ from the first excitation of $`Q`$ (§ V), and at what coupling the one-loop values hold (§ VII, item 1).
2. Mixing: the weight of each instanton path in the quantum theory (§ VII, item 3).
3. Matter: the energies with the matter content included (§ VII, item 2).
4. A rule, if any, taking a sector's vacuum energy to a generation (§ VII, item 4).
5. [DJ89]'s body: whether it already holds these values (§ VIII).

## References

- **[DB78]** J. S. Dowker and R. Banach, "Quantum field theory on Clifford-Klein space-times. The effective Lagrangian and vacuum stress-energy tensor", *J. Phys. A: Math. Gen.* **11** (1978) 2255–2284, doi:[10.1088/0305-4470/11/11/012](https://doi.org/10.1088/0305-4470/11/11/012). Abstract only.
- **[DJ89]** J. S. Dowker and S. Jadhav, "Symmetry breaking by Wilson loops in gauge field theory", *Phys. Rev. D* **39** (1989) 1196–1209, doi:[10.1103/PhysRevD.39.1196](https://doi.org/10.1103/PhysRevD.39.1196). Abstract only.
- **[Dow04]** J. S. Dowker, "Spherical Universe topology and the Casimir effect", *Class. Quantum Grav.* **21** (2004) 4247–4271, doi:[10.1088/0264-9381/21/17/012](https://doi.org/10.1088/0264-9381/21/17/012), arXiv:[hep-th/0404093](https://arxiv.org/abs/hep-th/0404093). Read in the body, in the arXiv version: the introduction, § 4, § 10 with eqs. (90), (95) and (96), and § 12.
- **[Dow06]** J. S. Dowker, "p-form spectra and Casimir energies on spherical tesselations", *Class. Quantum Grav.* **23** (2006) 2771–2802, doi:[10.1088/0264-9381/23/9/002](https://doi.org/10.1088/0264-9381/23/9/002), arXiv:[hep-th/0510248](https://arxiv.org/abs/hep-th/0510248). Read: the abstract and § 4.
- **[Dow09]** J. S. Dowker, "Group theory aspects of spectral problems on spherical factors", arXiv:[0907.1309](https://arxiv.org/abs/0907.1309) (2009). Read in the body: § 1, § 2 and § 7.
- **[FRB88]** F. Freire, J. C. Romão and A. Barroso, "Gauge symmetry breaking in compact multiply connected manifolds", *Phys. Lett. B* **206** (1988) 491–494, doi:[10.1016/0370-2693(88)91615-2](https://doi.org/10.1016/0370-2693(88)91615-2). Metadata only.
- **[Hik06]** Y. Hikida, "Phase transitions of large N orbifold gauge theories", *JHEP* **0612** (2006) 042, doi:[10.1088/1126-6708/2006/12/042](https://doi.org/10.1088/1126-6708/2006/12/042), arXiv:[hep-th/0610119](https://arxiv.org/abs/hep-th/0610119). Read: the abstract and introduction.
- **[Ju24]** C. Ju, "Exact degeneracy of Casimir energy for $`\mathcal N = 4`$ supersymmetric Yang-Mills theory on ADE singularities and S-duality", *JHEP* **08** (2024) 037, doi:[10.1007/JHEP08(2024)037](https://doi.org/10.1007/JHEP08(2024)037), arXiv:[2311.18223](https://arxiv.org/abs/2311.18223). Read in the body: the abstract, § 5 and § 6.
- **[NS88]** A. Nakamula and K. Shiraishi, "Wilson-loop symmetry breaking reexamined", *Phys. Lett. B* **215** (1988) 551, erratum **218** (1989) 508, doi:[10.1016/0370-2693(88)91357-3](https://doi.org/10.1016/0370-2693(88)91357-3), arXiv:[1411.6766](https://arxiv.org/abs/1411.6766) (posted 2014). Read in the body: the setting and eqs. (9) and (10).

## Files

In [`scripts/three-vacua-one-loop/`](scripts/three-vacua-one-loop/), with the SHA-256 of every other file in `SHA256SUMS`. The script runs in about two seconds. Its planted defects (arms), run with `--arms` in about fifteen seconds after the unplanted run is confirmed green, each go red for its named reason:
- `three_vacua_energy.py`: the checks Y1 to Y6. They are the spectrum of § III; the closed form of § V, in exact arithmetic over $`\mathbb{Q}(\sqrt5)`$, with the degeneracy; Hurwitz zeta on the spectrum alone (§ IV); an exponential cutoff, with the class averages (§ VI); the Maxwell anchors on $`S^3`$, $`\mathbb{RP}^3`$ and $`S^3/2I`$ (§ V and § VIII); and the SU(3) sectors (§ VIII). It imports the parent page's [`flat_twist_table.py`](scripts/flat-twist-selection/flat_twist_table.py) for the groups and character tables. Six arms.
- `three_vacua_energy.out` and `three_vacua_energy_arms.out`: its outputs.

The outputs were produced with Python 3.13.13 and numpy 2.5.0.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
