<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Three Vacua at One Loop

**Type:** Result
**State:** Closed
**Status (2026-12-19):** Derived, checked by two scripts. At one loop, with zeta regularization, pure SU(2) Yang–Mills theory on $`\mathbb{R} \times S^3/2I`$ has vacuum energies $`E_{\mathrm{triv}} R = -349/225`$, $`E_Q R = -221/150`$ and $`E_{Q'} R = 79/150`$ in its three flat vacua (§ V). The trivial vacuum lies lowest, $`Q`$ lies $`7/(90R)`$ above it, and $`Q'`$ lies exactly $`2/R`$ above $`Q`$, at the first oscillator excitation of $`Q`$: one quantum along the classical path from $`Q`$ back to the trivial vacuum, with no isometry or residual gauge symmetry protecting the degeneracy (§ V). The differences do not depend on the scheme (§ VI). The method is in print [DJ89], and the SU(2) values were not located in any text read (§ VIII). Not established: control at the coupling of a physical SU(2), the effect of matter, the splitting of $`Q'`$ from that excitation at higher order, mixing, and any reading of these energies as generation data (§ VII).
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
- **$`Q'`$ sits at the first excitation of $`Q`$ (DERIVED).** The lowest level of $`Q`$ is $`m = 2`$, of multiplicity 1, so its first oscillator excitation lies $`2/R`$ above $`E_Q`$: exactly at $`E_{Q'}`$. The pair is taken up next.

**The degenerate pair (Y7 to Y12).** What the excitation is, where the 2 comes from, and what would split the pair:
- **The partner mode (DERIVED; Y9).** $`V_2\vert_{2I} = R_3 = \mathrm{ad}\,Q`$ is irreducible, so level 2 of $`Q`$ is one mode, with right factor $`V_0`$ (§ III). In the sector $`Q`$, with $`Q`$ written as the zero connection, the fields are $`\mathfrak{su}(2)`$-valued 1-forms $`B`$ on $`S^3`$ with $`L_\gamma^* B = \mathrm{Ad}_\gamma B`$ for $`\gamma \in 2I`$. The right-invariant Maurer–Cartan form $`\theta_R = dg\,g^{-1}`$ obeys $`L_\gamma^* \theta_R = \gamma\,\theta_R\,\gamma^{-1}`$, is coexact of eigenvalue $`4/R^2`$, and is invariant under the right translations, which act on $`S^3/2I`$ as its isometries. So it is that mode.
- **The path (DERIVED; Y8).** The left-invariant form $`\theta_L = g^{-1}dg`$ descends to $`S^3/2I`$, so $`A_\lambda = \lambda\,\theta_L`$ is a connection on the common trivial SU(2) bundle for every $`\lambda`$. It is flat at $`\lambda = 0`$, the trivial vacuum, and at $`\lambda = 1`$, where it is pure gauge on $`S^3`$. With $`A^h = h^{-1}Ah + h^{-1}dh`$, the gauge transformation $`h = g^{-1}`$, defined on $`S^3`$ but not on $`S^3/2I`$, takes $`A_1`$ to $`0`$ in the sector of the previous item, so $`\lambda = 1`$ is $`Q`$. It takes the tangent $`\theta_L`$ to $`g\,\theta_L\,g^{-1} = \theta_R`$. So the partner mode points from $`Q`$ back toward the trivial vacuum along this path. The parent page's descended instanton runs along it, with $`\lambda = f(\tau)`$ ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#viii-instantons-between-the-vacua), § VIII).
- **Along the path (DERIVED; Y8).** $`F = (\lambda^2 - \lambda)\,\theta_L \wedge \theta_L`$. With $`E = \frac{1}{2g_{\mathrm{YM}}^2} \sum_a \int \lvert F^a \rvert^2`$, the normalization in which an instanton has action $`8\pi^2/g_{\mathrm{YM}}^2`$, the energy on $`S^3/2I`$ is $`E(\lambda) = 2\pi^2 \lambda^2 (1 - \lambda)^2/(5\,g_{\mathrm{YM}}^2 R)`$. The frequency along the path is $`2/R`$ at both ends. At $`\lambda = 1/2`$ the energy along the path is largest, $`\pi^2/(40\,g_{\mathrm{YM}}^2 R)`$, with $`\omega^2 = -2/R^2`$ there. On $`S^3`$ itself, where every energy is 120 times larger, the peak is $`3\pi^2/(g_{\mathrm{YM}}^2 R)`$ with rate $`\sqrt2/R`$. These match the energy and unstable rate that [Smi96] gives for the sphaleron on $`S^3`$ (eqs. (3.18) and (3.20)), which it credits to [Hos84].
- **The tower (DERIVED).** The odd levels are empty in all three sectors (§ III), so every level of a sector lies at its vacuum energy plus a multiple of $`2/R`$. Quanta of $`\theta_R`$ reach every such step above $`E_Q`$. So every level $`E_{Q'} + 2k/R = E_Q + 2(k + 1)/R`$ of $`Q'`$ is also a level of $`Q`$: the whole tower of $`Q'`$ lies on that of $`Q`$, not only its vacuum. The trivial tower is offset from both by $`7/(90R)`$, modulo $`2/R`$. In the sectors $`Q`$ and $`Q'`$ every oscillator state is physical (§ II).
- **Where the 2 comes from (DERIVED; Y12).** The by-hand count above applies to any pair of connections whose adjoint characters agree except on the elements of orders 5 and 10, where, at each trace, they take the values that the class table above gives for $`Q`$ and $`Q'`$. Each element of order 10 contributes 20 on average to the image sum, whose prefactor is $`1/(2\lvert\Gamma\rvert)`$, so $`(E_{Q'} - E_Q) R = 10\,n_{10}/\lvert\Gamma\rvert`$, with $`n_{10}`$ the number of elements of order 10. That is $`10 \cdot 24/120 = 2`$ on $`S^3/2I`$, and 4 on $`S^3/Z_{10}`$, 2 on $`S^3/D^*_{20}`$ and 0 on $`S^3/Z_5`$. The frequency $`2/R`$ has a different source: it is level 2 of the round $`S^3`$. The form $`\theta_R`$ exists on every left quotient, and it is the only mode of its level exactly when $`V_2\vert_\Gamma`$ is irreducible: among the seven groups Y9 checks, for $`2T`$, $`2O`$ and $`2I`$. No mechanism tying the count to the frequency was found (INFERRED).
- **Galois pairs on lens and prism spaces (INFERRED; Y10).** Take the Galois conjugates of the standard connection whose adjoint differs from its own, on $`S^3/Z_n`$ for $`n \le 60`$ and on $`S^3/D^*_{4n}`$ for $`n \le 30`$: 621 pairs. The gap is an integer multiple of $`1/R`$ in 115 of them and equals $`2/R`$ in one, on $`S^3/D^*_{20}`$. There $`D^*_{20}`$ is the binary dihedral subgroup of order 20 of $`2I`$, and the pair is the restriction of $`Q`$ and $`Q'`$. So among these pairs integer gaps are common, and a gap of exactly $`2/R`$ is not. In both cases where the gap is $`2/R`$, $`n_{10}/\lvert\Gamma\rvert = 1/5`$.
- **No protection from isometries or residual gauge symmetry (INFERRED).** An isometry of $`S^3/2I`$ lifts to an isometry of $`S^3`$ that normalizes the left action of $`2I`$. An orientation-reversing isometry, $`x \mapsto a\bar{x}b`$, turns left translations into right ones, so the lift is $`x \mapsto axb`$ with $`a`$ in the normalizer of $`2I`$ in SU(2), which is $`2I`$ itself. So the isometry acts on $`2I`$ by an inner automorphism and fixes each flat connection up to gauge. The Galois automorphism of $`2I`$ is outer, so no isometry maps $`Q`$ to $`Q'`$. The two degenerate states, the vacuum of $`Q'`$ and $`Q`$ with one quantum of $`\theta_R`$, are both invariant under the isometries, which act as right translations, and the centre acts trivially on both. So no selection rule found forbids their mixing.
- **Matter (INFERRED).** With no classical matter background, matter adds its own image term to $`E_{Q'} - E_Q`$ at one loop (§ VII, item 2) and does not change the gauge field's frequencies at this order. So with matter the equality generically fails.
- **What would split the pair (OPEN).** The splitting at order $`g_{\mathrm{YM}}^2`$ is $`\Delta_2 = E^{(2)}_{Q'} - E^{(2)}_Q - \delta\omega_{\theta_R}`$. Here $`E^{(2)}_\rho`$ is the two-loop vacuum energy of the sector $`\rho`$, and $`\delta\omega_{\theta_R}`$ is the shift, at that order, of the energy of one quantum of $`\theta_R`$ above the vacuum of $`Q`$.
  - *Size.* Terms of this kind are generically of order $`g_{\mathrm{YM}}^2/R`$. Tunneling from $`Q`$ to $`Q'`$ needs instanton number at least $`2/5`$ ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#viii-instantons-between-the-vacua), § VIII), so action at least $`16\pi^2/(5\,g_{\mathrm{YM}}^2)`$. At asymptotically weak coupling, any nonzero perturbative splitting dominates exponentially small tunneling. If every perturbative coefficient vanishes, nonperturbative diagonal shifts and mixing must be evaluated.
  - *The path.* Near $`\lambda = 1`$ the path gives the mode's own anharmonic terms, $`E = K(x^2 + 2x^3 + x^4)`$ with $`x = \lambda - 1`$ and $`K = 2\pi^2/(5\,g_{\mathrm{YM}}^2 R)`$. Its couplings to the other modes enter at the same order, so the path alone does not fix $`\Delta_2`$.

## VI. Scheme

- **Absolute values (DERIVED, except where marked).** $`N_\rho`$ is a quadratic quasi-polynomial in $`m`$ of period 60, so the spectral zeta function $`\sum_m N_\rho(m)\, m^{-s}`$ is a finite sum of Hurwitz zeta functions, with poles only at $`s = 3`$, 2 and 1. It is regular at $`s = -1`$, so the zeta value is finite and carries no logarithm. The local counterterms built from the gauge field vanish on a flat connection. Those built from the metric shift every sector's energy by the same amount, since the three adjoint bundles have the same rank (INFERRED, by locality). So the absolute values carry one common, scheme-dependent shift.
- **Differences (DERIVED).** With any common smooth, rapidly decreasing frequency cutoff normalized to unity at zero, the divergent terms come from the poles at $`s = 3`$, 2 and 1. Their coefficients depend only on the average of the quadratics over the 60 residue classes, which is $`(m^2 - 1)/20`$ for all three vacua (Y4). So the differences are finite, and the same in every such scheme.

## VII. What this does not establish

1. **Weak coupling (INFERRED, standard).** One loop is the leading term when the coupling at the scale $`1/R`$ is small. Pure SU(2) Yang–Mills theory is asymptotically free, so perturbative control requires $`R\,\Lambda_{\mathrm{YM}} \ll 1`$, with $`\Lambda_{\mathrm{YM}}`$ the theory's scale. The Yang–Mills page works at the linearized level (the table at the head of [Yang–Mills](../../../../spectrum/files/yang-mills.md)), and these energies share that scope. The pages cited here fix neither that hierarchy nor which SU(2) is meant (OPEN).
2. **Matter (OPEN).** Matter charged under the chosen SU(2) can contribute holonomy-dependent zero-point energies, through the same image sum with its own image term, and the parent page gives the rule ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#ix-the-photon-vacuum-free-and-with-charge), § IX). For the gauge field it reads $`(E_\rho - E_{\mathrm{triv}}) R = -\tfrac{1}{240} \sum_{g \neq 1} (3 - \chi_{\mathrm{ad}}(g))\, f(t_g)`$, which § IV reproduces. So the ordering here is for the gauge field alone.
3. **Mixing (INFERRED).** The parent page's instantons connect the three vacua ([The Flat Twist and the Selection of 2I](flat-twist-selection.md#viii-instantons-between-the-vacua), § VIII). At weak coupling the one-loop splittings are of order $`1/R`$, while tunneling is exponentially small in $`1/g_{\mathrm{YM}}^2`$, with action $`8\pi^2/(120\,g_{\mathrm{YM}}^2) = \pi^2/(15\,g_{\mathrm{YM}}^2)`$ from the trivial vacuum to $`Q`$. The trivial vacuum has the lowest perturbative vacuum energy. The $`Q'`$ vacuum is degenerate with the first oscillator excitation of $`Q`$ at this order. No isometry or residual gauge symmetry protects that pair, so its perturbative splitting, open from order $`g_{\mathrm{YM}}^2`$ on, decides it before tunneling does unless it vanishes at every order (§ V).
4. **Generations (OPEN).** MIT identifies the three vacua with the three generations and leaves open which carries which ([Three Generations](../../../README.md#three-generations)). These are vacuum energies of the gauge field, not particle masses, and the pages cited here give no rule taking a sector's vacuum energy to a generation's mass. So no assignment follows, and none is drawn.
5. **The slot relation.** Holonomy-sector vacuum energies enter that registration only as checks, the checks run only after its relation $`F`$ is frozen, and R4 applies only to energies measured from a zero common to all sectors ([The Slot Relation](slot-relation.md#iv-inputs), § IV and § VI). It was reported OPEN, with no $`F`$ frozen and the checks not run (§ VIII there). This page does not run R4. These values satisfy the common-zero requirement for pure SU(2) Yang–Mills theory, since their absolute values carry one common shift (§ VI, INFERRED there), and they are now known, so a later registration that used them as a check would register with them in hand.

## VIII. Prior work and search report

**The method is in print.**
- **[DJ89].** Dowker and Jadhav analyze gauge symmetry breaking by Wilson loops on space-times whose spatial section is $`\mathbb{R}^d \times S^3/\Gamma`$, for every $`\Gamma`$ that gives a homogeneous space, concentrating on pure SU(3) and SU(5) gauge theory. Their abstract states that symmetry breaking can occur at $`d = 0`$ for every $`\Gamma`$, and that explicit forms for the vacuum energies are given for lens and prism spaces. Dowker later describes the paper as computing the Casimir energy "for various fields, representations and factors" ([Dow09], p. 1). Its body was not read here; it is behind the publisher's paywall, and INSPIRE links no scan. The values on this page are computed by the method of [DJ89]: the image form of § IV, whose untwisted Maxwell case [Dow04], eq. (96), attributes to it.
- **[Dow04]** (body). The untwisted Maxwell values on the homogeneous $`S^3/\Gamma`$ of even order, eq. (95), whose values on $`\mathbb{RP}^3`$ and $`S^3/2I`$ anchor Y5, and the angle form of eq. (96) (§ IV). Twisting by $`\mathrm{Hom}(\Gamma, \mathrm{U}(N))`$ is mentioned in § 12 and not done.
- **[NS88]** (body). The one-loop energies of the Wilson-loop sectors on $`M^4 \times S^3/Z_2`$, a Kaluza–Klein setting, with the bookkeeping of transverse, longitudinal, ghost and scalar parts. [FRB88] (metadata only) posed the question it answers.
- **[Dow09]** (body, § 1, § 2 and § 7). Machinery that reduces any twisted spectral quantity on the tetrahedral, octahedral and icosahedral factors to lens spaces. Applications are deferred.
- **[Smi96]** (body, § 1 and § 3). The sphaleron of pure SU(2) Yang–Mills theory on $`S^3`$, written through the Maurer–Cartan forms, with energy $`3\pi^2/(g_{\mathrm{YM}}^2 R)`$ and one unstable mode, of rate $`\sqrt2/R`$. It credits the sphaleron to [Hos84] (metadata only). § V's path reproduces both numbers on $`S^3`$.
- **Other related works.** [Hik06]: $`\mathcal N = 4`$ U(N) theory on $`S^3/Z_k`$ with general holonomy, lens spaces only. [Ju24] (body, § 5 and § 6): supersymmetric Casimir energies, with $`2I`$ not computed directly. [Dow06]: tessellations, with the trivial and sign twistings only. [DB78] (abstract): scalars.

**The SU(3) sectors (DERIVED; Y6).** By the same method, the five flat SU(3) connections on $`S^3/2I`$ are the trivial one, $`Q \oplus 1`$, $`Q' \oplus 1`$, $`R_3`$ and $`R_4`$, with adjoints $`8R_0`$, $`R_3 \oplus R_0 \oplus 2Q`$, $`R_4 \oplus R_0 \oplus 2Q'`$, $`R_3 \oplus R_7`$ and $`R_4 \oplus R_7`$. The untwisted energy is $`-2792/(675R)`$, and the untwisted energy minus each twisted one is $`107/120`$, $`-613/120`$, $`-41/15`$ and $`-71/15`$, in units of $`1/R`$. The $`R_3`$ and $`R_4`$ sectors share $`R_7`$, so their difference is $`E_{Q'} - E_Q = 2/R`$: the SU(2) gap is carried by the SU(3) sectors. The $`Q \oplus 1`$ sector lies below the untwisted one, consistent with the abstract's statement that symmetry breaking can occur at $`d = 0`$ for every $`\Gamma`$. [DJ89]'s body was not read, so these values are not compared with it here.

**Search report.** On 2026-12-19: INSPIRE, 44 queries in two passes, by title and then by free text; the 44 records citing [DJ89]; one web search; and the arXiv and Crossref APIs, for metadata. No text read gives the SU(2) values on $`S^3/2I`$. That is a search result, not a proof of novelty. Whether [DJ89]'s body already holds them is not checked. For § V's pair, INSPIRE free-text searches for the sphaleron on $`S^3`$ located [Smi96]. Whether the identification of the partner mode with the path, or the law $`10\,n_{10}/\lvert\Gamma\rvert`$, is in print was not searched further. Nor was any two-loop vacuum energy of Yang–Mills theory on $`S^3/\Gamma`$ in a nontrivial flat sector.

## IX. What stays open

1. Higher orders: the splitting $`\Delta_2`$ of $`Q'`$ from the first excitation of $`Q`$ at order $`g_{\mathrm{YM}}^2`$ (§ V), and at what coupling the one-loop values hold (§ VII, item 1).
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
- **[Hos84]** Y. Hosotani, "Exact solution to the Einstein-Yang-Mills equation", *Phys. Lett. B* **147** (1984) 44–46, doi:[10.1016/0370-2693(84)90588-4](https://doi.org/10.1016/0370-2693(84)90588-4). Metadata only.
- **[Ju24]** C. Ju, "Exact degeneracy of Casimir energy for $`\mathcal N = 4`$ supersymmetric Yang-Mills theory on ADE singularities and S-duality", *JHEP* **08** (2024) 037, doi:[10.1007/JHEP08(2024)037](https://doi.org/10.1007/JHEP08(2024)037), arXiv:[2311.18223](https://arxiv.org/abs/2311.18223). Read in the body: the abstract, § 5 and § 6.
- **[NS88]** A. Nakamula and K. Shiraishi, "Wilson-loop symmetry breaking reexamined", *Phys. Lett. B* **215** (1988) 551, erratum **218** (1989) 508, doi:[10.1016/0370-2693(88)91357-3](https://doi.org/10.1016/0370-2693(88)91357-3), arXiv:[1411.6766](https://arxiv.org/abs/1411.6766) (posted 2014). Read in the body: the setting and eqs. (9) and (10).
- **[Smi96]** A. V. Smilga, "Sphalerons, instantons, and standing waves on $`S^3 \times R`$", *Nucl. Phys. B* **459** (1996) 263–279, doi:[10.1016/0550-3213(95)00580-3](https://doi.org/10.1016/0550-3213(95)00580-3), arXiv:[hep-th/9504117](https://arxiv.org/abs/hep-th/9504117). Read in the body: § 1 and § 3, and the reference list.

## Files

In [`scripts/three-vacua-one-loop/`](scripts/three-vacua-one-loop/), with the SHA-256 of every other file in `SHA256SUMS`. Each script's planted defects (arms), run with `--arms` after the unplanted run is confirmed green, each go red for their named reason:
- `three_vacua_energy.py`: the checks Y1 to Y6. They are the spectrum of § III; the closed form of § V, in exact arithmetic over $`\mathbb{Q}(\sqrt5)`$, with the degeneracy; Hurwitz zeta on the spectrum alone (§ IV); an exponential cutoff, with the class averages (§ VI); the Maxwell anchors on $`S^3`$, $`\mathbb{RP}^3`$ and $`S^3/2I`$ (§ V and § VIII); and the SU(3) sectors (§ VIII). It imports the parent page's [`flat_twist_table.py`](scripts/flat-twist-selection/flat_twist_table.py) for the groups and character tables. Six arms. It runs in about two seconds, and its arms in about fifteen.
- `three_vacua_degeneracy.py`: the checks Y7 to Y12, on § V's degenerate pair. They are the three energies again, by Hurwitz sums in rational arithmetic and by the image form; the path, its energy and its frequencies, in symbolic arithmetic; the level-2 modes of $`Q`$ on seven groups; the scan of Galois pairs; the agreement of the two routes on every energy; and the law $`10\,n_{10}/\lvert\Gamma\rvert`$. It is self-contained and needs sympy. Four arms. It runs in about six seconds, and its arms in about twenty-five.
- `three_vacua_energy.out`, `three_vacua_degeneracy.out` and their `_arms.out` files: the outputs.

The outputs were produced with Python 3.13.13, numpy 2.5.0 and sympy 1.14.0.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
