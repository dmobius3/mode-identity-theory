<a id="top"></a>
| **[`<back`](/files/framework/files/dynamics/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Slot Degree Sectors

**Type:** Result  
**State:** Closed  
**Status (2026-12-08):** Derived. Under the frozen slot action the conserved U(1) charge $`N_\rho`$ takes every real value, and every slot has orbitally stable ground states at half of any proposed unit (§ I). The nowhere-vanishing complex slot fields are classified up to homotopy: one sector in the control and in every slot of complex dimension $`d \ge 3`$; in $`R_1`$ one sector for each degree in $`1 + 120\mathbb{Z}`$, and in $`R_2`$ one for each degree in $`49 + 120\mathbb{Z}`$; the same holds for sections of the projectivized bundles (§ II). The double cover removes the trivial sector: those degrees are odd. Charge conjugation keeps the degree and reverses $`N_\rho`$, so the degree is not the Noether charge. The frozen dynamics does not conserve the degree: in $`R_1`$ a solution of arbitrarily small energy, at zero charge or at small charge of either sign, goes from degree 1 to degree 121 through a zero, and in $`R_2`$, likewise, one goes from 49 to 169 (§ III). The degree mod 120 is fixed by the flat bundle's Chern–Simons invariant, $`cs_\rho \equiv -\deg/120`$ on the Galois Pair's $`+\Sigma`$; and at every nonzero charge each $`R_1`$ and $`R_2`$ sector comes arbitrarily close to the least energy at that charge, which in $`R_1`$ only degree 1 attains (§ IV). The full complex fields of the charged leptons' slots, and of their modes read kinematically, have no nontrivial degree sectors (§ V). Restricted real profiles carry topology defined only within their subspace; that the hexagon profile has no zeros beyond its two is numerical. One mechanism for an integer charge, the degree of the frozen slot field, is closed on the charged leptons' slots; restricted order parameters, singular defects, gauge topology and configurations of several slots are not classified.  
**Summary:** Which topological sectors the frozen slot fields have on $`S^3/2I`$, whether the frozen dynamics or the energy keeps them apart, and how they compare with the Noether charge.  
**Inputs:** `slot-action.md` (§II, §IV items 1 and 10, §V, §VI item 6, §IX note of 2026-10-04), `slot-relation.md` (§II, §VIII(a)), `slot-ground-states.md` (§I, Theorems A and B, Proposition C2), `soft-slot-branches.md` (§I, Lemma G, the $`R_2`$ table), `../../dynamics/files/standing-wave-branches.md` (§ 3.1, Lemma 3.3, Table 4), `../../bedrock/files/galois-pair.md` (§2.4, Proposition 5.2), `s3-2i-oph-dictionary.md` (§III), `/files/spectrum/files/mass-spectrum.md` (§III, §IV.1, §IV.4), OpenWave's OQ5 at `cfc1172d`, `scripts/slot-degree-sectors/`  
**Parent:** `slot-action.md`

---

RESULT, a derivation with no pre-committed pass condition. OpenWave's row 1, charge quantization, asks for an integer topological charge that cannot split into halves. [The slot action](slot-action.md) leaves quantization "a separate choice" (§IV item 10), and its Noether charge is continuous. This page asks the other route: whether the slot fields themselves carry an integer, a degree, and whether the frozen dynamics or the energy keeps it. It changes nothing in the frozen action. Nothing here is a run, and nothing here assigns a charge to a particle.

**Related:** [The Slot Action](slot-action.md), [The Slot Ground States](slot-ground-states.md), [The Slot Relation](slot-relation.md), [The Standing-Wave Branches](../../dynamics/files/standing-wave-branches.md), [The Galois Pair](../../bedrock/files/galois-pair.md), [row 1](/files/tools/files/openwave/row/01/).

## I. The Charge of the Frozen Action

The setting is [the Slot Ground States'](slot-ground-states.md#i-the-setting) § I: for each sector $`\rho`$, sections $`\psi`$ of $`E_\rho = S^3 \times_{2I} V_\rho`$ over $`X = S^3/2I`$, of radius $`R`$ and volume $`V = 2\pi^2R^3/120`$, with $`2I`$ acting on $`S^3`$ by left translation; phase space $`\mathcal{H} = H^1 \times L^2`$; the field equation $`c^{-2}\partial_T^2\psi - \Delta\psi + g\lvert\psi\rvert^2\psi = 0`$ with $`g = g_4 > 0`$; and the conserved energy and charge

```math
E = \int_X dV \left[ \frac{1}{2c^2}\lvert\pi\rvert^2 + \frac{1}{2}\lvert\nabla\psi\rvert^2 + \frac{g}{4}\lvert\psi\rvert^4 \right],
\qquad
N = \frac{1}{c^2}\int_X dV\; \mathrm{Im}\left(\psi^{\dagger}\pi\right).
```

Every solution in $`\mathcal{H}`$ is global, and solutions with data in $`H^2 \times H^1`$ stay there and are continuously differentiable into $`\mathcal{H}`$ (there, § I). For those, $`A\Phi = \Phi' - f(\Phi)`$, with $`A`$ the linear generator and $`f`$ the cubic, is continuous into $`\mathcal{H}`$, so $`\Phi`$ is continuous into $`H^2 \times H^1`$; and $`H^2`$ embeds in the continuous sections. Write $`L = -\Delta`$, with levels $`\lambda_k = k(k+2)/R^2`$, $`k \ge \mathrm{dist}(\rho)`$, and $`\omega_k = c\sqrt{\lambda_k}`$.

**Proposition 1 (the charge is continuous).** *In every sector:*
1. *$`N`$ takes every real value: data $`\psi = \varphi`$, $`\pi = i\alpha\varphi`$ give $`N = \alpha\lVert\varphi\rVert^2/c^2`$.*
2. *For every $`N_* \ne 0`$ there are energy minimizers at charge $`N_*/2`$, standing waves, orbitally stable as a set.*
3. *Charge conjugation, $`\psi \mapsto C\bar\psi`$, is a symmetry of the frozen action and reverses $`N`$. In the quaternionic slots $`R_1, R_2, R_6, R_8`$ it lies in the continuous fibre group $`Sp(1)`$, of which $`N`$ is one of three conserved charges; in the real slots and the control it is a discrete $`\mathbb{Z}_2`$.*

*Proof.* Item 1 is substitution. Item 2 is Theorem A of the Slot Ground States at $`N_0 = N_*/2`$. Item 3 is the slot action's note of 2026-10-04 (§IX).

So $`N`$ cannot be the quantized charge without a selection principle the frozen action does not contain. A half-unit ground state is not a process that splits a unit; item 2 says only that the frozen theory does not exclude stable states at half of whatever unit is proposed. In a conventional quantization representing the common U(1) symmetry as a single-valued unitary action, the normalized charge generator would have integer weights, in every slot alike, $`R_1`$ included; this alone would not distinguish the charged slots. Neither the frozen slot action nor the Mass Spectrum establishes an identification of $`N`$ with the electric charge $`Q`$, which the Mass Spectrum assigns as $`T_3 + Y/2`$ with $`Y`$ adopted (§IV.4).

## II. The Degree Sectors

A section of $`E_\rho`$ is a $`2I`$-equivariant map $`\tilde\psi : S^3 \to V_\rho`$, $`\tilde\psi(gx) = \rho(g)\tilde\psi(x)`$. If it is continuous and vanishes nowhere, $`u = \tilde\psi/\lvert\tilde\psi\rvert`$ is an equivariant map $`S^3 \to S(V_\rho) \cong S^{2d-1}`$, $`d = \dim_{\mathbb{C}} V_\rho`$, and two such fields are in the same **sector** when their maps are equivariantly homotopic, that is, when the fields are joined by a continuous path of nowhere-vanishing sections. The classification is of continuous sections. The energy space is $`H^1`$, which does not embed in the continuous sections on a three-manifold, so a field of finite energy need not have a sector; a field in $`H^2`$ has a continuous representative, and therefore has a sector whenever it vanishes nowhere.

Three facts about $`X`$ are used throughout. $`2I`$ acts freely on $`S^3`$, by orientation-preserving maps. $`2I`$ is perfect, so $`H_1(X;\mathbb{Z}) = 0`$, and by Poincaré duality and universal coefficients $`H^1(X;\mathbb{Z}) = H^2(X;\mathbb{Z}) = 0`$ and $`H^3(X;\mathbb{Z}) = \mathbb{Z}`$. The covering $`S^3 \to X`$ has degree 120.

**Proposition 2 (the control, and dimension at least three).**
1. *In $`R_0`$ the nowhere-vanishing fields form one sector.*
2. *In every slot with $`d \ge 2`$ a continuous field with zeros is uniformly approximated by nowhere-vanishing ones. In every slot with $`d \ge 3`$, that is $`R_3`$ to $`R_8`$, the nowhere-vanishing fields form one sector.*

*Proof.* (1) A nowhere-vanishing function $`X \to \mathbb{C}`$ normalizes to a map $`X \to S^1`$, classified by $`H^1(X;\mathbb{Z}) = 0`$. (2) A continuous section is uniformly approximated by smooth ones, and a smooth section of a real bundle of rank $`2d \ge 4`$ over a three-manifold is, after a small perturbation, transverse to the zero section, which it then misses. Sectors are homotopy classes of sections of the sphere bundle $`S^3 \times_{2I} S^{2d-1}`$ over the three-dimensional $`X`$. For $`d \ge 3`$ its fibre is $`(2d-2)`$-connected, so at least 4-connected, and the obstructions to existence and to homotopy of sections lie in $`H^{i}(X; \pi_{i-1})`$ and $`H^{i}(X;\pi_i)`$ with $`i \le 3`$, all zero.

The rank-two slots carry more. In $`R_1`$ and $`R_2`$, $`S(V_\rho) = S^3`$, and $`2I`$ acts on it freely, through $`Q`$ or its Galois conjugate $`Q'`$, neither of which has eigenvalue 1 on a nontrivial element. Orient the target $`S^3 \subset \mathbb{C}^2`$ as the boundary of the unit ball, with the complex orientation, and the source so that the inclusion $`\iota`$ of the Slot Relation, which "satisfies $`\iota(gx) = g\,\iota(x)`$" (§VIII(a)), has degree $`+1`$.

**Theorem 3 (the rank-two sectors).**
1. *Every nowhere-vanishing $`R_1`$ field has degree in $`1 + 120\mathbb{Z}`$, and every nowhere-vanishing $`R_2`$ field has degree in $`49 + 120\mathbb{Z}`$.*
2. *Every degree in those classes occurs.*
3. *Two nowhere-vanishing fields of the same slot and the same degree lie in the same sector.*

*So the sectors of $`R_1`$ are labelled by $`1 + 120\mathbb{Z}`$, and those of $`R_2`$ by $`49 + 120\mathbb{Z}`$.*

*Proof.* **The congruence.** Let $`s_0, s_1`$ be nowhere-vanishing sections of the same slot. Approximate each uniformly within its least norm by a smooth section; the straight path from each to its approximation vanishes nowhere, so degrees are unchanged. On $`[0,1] \times X`$, the section $`(1-t)s_0 + ts_1`$ of the pulled-back bundle, of real rank 4 over a four-manifold, can be perturbed in the interior, as a section, to be transverse to the zero section. Its zeros are then finitely many points in $`(0,1) \times X`$. Upstairs on $`(0,1) \times S^3`$ each lifts to a free orbit of 120 zeros, and $`g \in 2I`$ carries the zero at $`p`$ to the zero at $`gp`$ by maps orientation-preserving on the source (left translation) and on the fibre ($`\rho(g)`$ is complex-linear), so all 120 have the same index. The difference $`\deg s_1 - \deg s_0`$ is the sum of the indices upstairs, a multiple of 120.

**The base points.** In $`R_1`$ the lowest level consists of $`x \mapsto \pi_1(x)v`$ ([Slot Action](slot-action.md), §VI item 6), which is $`\iota`$ followed by the right translation by a unit quaternion, of degree 1. In $`R_2`$ the OPH dictionary's map $`F`$ is homogeneous and holomorphic of degree 7, equivariant from $`Q`$ to $`Q'`$, and "The two components of $`F`$ share no zero" ([S³/2I and OPH](s3-2i-oph-dictionary.md), §III). A pair of homogeneous polynomials of degree $`m`$ with no common projective zero defines a map $`\mathbb{CP}^1 \to \mathbb{CP}^1`$ of degree $`m`$; a regular value has $`m`$ preimages, and on each preimage's Hopf circle the normalized map winds $`m`$ times, all with the complex orientation. So $`F \circ \iota`$, an $`R_2`$ field at the lowest level, has degree $`7 \cdot 7 = 49`$.

**Realization.** Take a ball $`B \subset X`$ evenly covered by 120 balls $`g\tilde B`$. On $`\tilde B`$, replace the map by one that agrees on $`\partial\tilde B`$ and differs from it by an element $`k \in \pi_3(S^3) = \mathbb{Z}`$, and copy the change to each $`g\tilde B`$ by $`\rho(g)`$. The result is equivariant and its degree has moved by $`120k`$.

**Completeness.** The sectors are homotopy classes of sections of the bundle with fibre $`S^3`$. The fibre is 2-connected, so two sections are homotopic over the 2-skeleton, and the one obstruction to a homotopy over $`X`$ is a difference class in $`H^3(X;\pi_3(S^3))`$. $`\pi_1(X) = 2I`$ acts on $`\pi_3(S^3)`$ through the degrees of $`\rho(g)`$ on $`S^3`$, all $`+1`$, so the coefficients are untwisted and the group is $`H^3(X;\mathbb{Z}) = \mathbb{Z}`$. Pulled back to $`S^3`$, where maps of equal degree are homotopic (Hopf), the difference class becomes $`\deg s_1 - \deg s_0`$, and the pullback $`H^3(X;\mathbb{Z}) \to H^3(S^3;\mathbb{Z})`$ is multiplication by 120, which is injective. So equal degrees give a zero difference class and a homotopy.

**Corollary 3′ (projectivized fields).** *In every slot, the homotopy classes of continuous sections of the projectivized bundle $`P(E_\rho)`$ correspond one to one with the sectors of nowhere-vanishing fields.*

*Proof.* A section of $`P(E_\rho)`$ is a complex line subbundle, which has a nowhere-vanishing section because its first Chern class lies in $`H^2(X;\mathbb{Z}) = 0`$. Two unit lifts differ by a map $`X \to U(1)`$, null-homotopic since $`H^1(X;\mathbb{Z}) = 0`$. A homotopy of projective sections lifts in the same way, since $`H^2(X \times [0,1];\mathbb{Z}) = 0`$.

A restricted projective submanifold, an order parameter confined to part of $`P(V_\rho)`$, is a different question and is not covered.

**Proposition 4 (what the twist does).**
1. *A map $`X \to S^3`$, a nowhere-vanishing section of the trivial rank-two bundle on the same quotient, lifts to a map $`S^3 \to S^3`$ of degree in $`120\mathbb{Z}`$, zero included.*
2. *In $`R_1`$ and $`R_2`$ every degree is odd, so zero is excluded.*

*Proof.* (1) The lift is the map composed with the covering, of degree 120. (2) The central element $`-1 \in 2I`$ acts on $`S^3`$ as the antipodal map and on $`V_{R_1}`$ and $`V_{R_2}`$ as $`-1`$, so an equivariant map is odd, and an odd map $`S^3 \to S^3`$ has odd degree (Borsuk).

For these fields this answers the second half of OpenWave's OQ5, whether "the anti-periodic double-cover condition create[s] sectors flat space lacks": the twist removes the trivial sector and shifts the rest, from $`120\mathbb{Z}`$ to $`1 + 120\mathbb{Z}`$ and $`49 + 120\mathbb{Z}`$. This comparison uses the trivial bundle on the same quotient as the untwisted control; it classifies no boundary conditions in flat space.

**Proposition 5 (charge conjugation keeps the degree).** *In $`R_1`$ and $`R_2`$, $`\psi \mapsto J\psi = C\bar\psi`$ keeps the degree and reverses $`N`$.*

*Proof.* $`J`$ lies in the slot action's fibre group $`Sp(1) = \lbrace a + bJ : \lvert a\rvert^2 + \lvert b\rvert^2 = 1 \rbrace`$ (note of 2026-10-04), and $`J_\theta = \cos\theta + \sin\theta\,J`$, $`0 \le \theta \le \pi/2`$, joins the identity to $`J`$ through equivariant maps that preserve $`\lvert\psi\rvert`$. The reversal of $`N`$ is Proposition 1(3).

So the degree and $`N`$ are different quantities. In $`R_1`$, Theorem B of the Slot Ground States makes every ground state a lowest-level field $`\pi_1(x)v`$: every $`R_1`$ ground state, at every nonzero charge of either sign, has degree 1. In $`R_2`$, members of one lowest level already differ in degree: $`F \circ \iota`$ has degree 49, every lowest-level member within $`\min\lvert F\rvert`$ of it pointwise keeps 49, and a lowest-level member of degree $`-71 = 49 - 120`$ exists (numerical: a signed count of the zeros of a path from $`F`$, run twice, and a volume integral, in `slot_degree_checks.py`, part 3). $`F \circ \iota`$ lies on the weight-7/2 orbit of [the Soft-Slot Branches](soft-slot-branches.md): right translation by $`\mathrm{diag}(e^{i\theta}, e^{-i\theta})`$ multiplies a holomorphic field of degree 7 by $`e^{\pm 7i\theta}`$, so it has an extreme weight; each extreme-weight line is one-dimensional, since $`\mathrm{Hom}_{2I}(V_{7/2}, V_{2'})`$ is (there, § I); and the weights $`\pm 7/2`$ lie in one $`Sp(1)`$ orbit (there, § IV, the $`R_2`$ table). The orbit is connected and its members keep $`\lvert\psi\rvert`$, so all have degree 49. Through it runs a branch at small amplitude, orbitally stable relative to its stationary family (there, Theorem R(c)): Lemma G's $`\varphi_\varepsilon`$, which rescaled is its lowest-level direction plus $`O(\varepsilon)`$ in $`H^2`$, so uniformly; along it the degree stays 49. Lowest-level weight states vanish over symmetry axes: at a point $`x`$ where an element $`g`$ of order 10 satisfies $`gx = xh`$, with $`h`$ diagonal with eigenvalues $`e^{\pm i\pi/5}`$, a weight-$`m`$ section takes a value that $`Q'(g)`$ multiplies by $`e^{2\pi i m/5}`$, while $`Q'(g)`$ has eigenvalues $`e^{\pm 3\pi i/5}`$, so the weights $`\pm 1/2`$ and $`\pm 5/2`$ vanish there; at an element of order 6 the same count makes the weights $`\pm 3/2`$ vanish (part 3 checks one of each).

**Real profiles.** A field confined to a real subspace can carry topology that the complex field does not. In the real slots, charge conjugation fixes a real form $`V_\rho^{\mathbb{R}}`$, and a nowhere-vanishing real field normalizes to an equivariant map into $`S^{d-1}`$. These invariants are defined within the real-profile subspace and do not extend to the complex field, whose sectors Proposition 2 counts.
- **$`R_7`$, the electron's slot.** $`S^4`$ is 3-connected, so the real profiles form one class.
- **$`R_4`$, zonal.** With $`\varphi`$ the golden ratio, let $`v_i`$ run over the six vertex axes $`(0, \pm 1, \varphi)`$, $`(\varphi, 0, \pm 1)`$, $`(\pm 1, \varphi, 0)`$, let $`v_i'`$ be their Galois conjugates, and set $`f(n) = \sum_i (v_i \cdot n)^3\, v_i'`$. A rotation $`g`$ in $`A_5`$ permutes the $`v_i`$ up to sign, and its conjugate $`g'`$ permutes the $`v_i'`$ in the same way with the same signs, so $`f(gn) = g'f(n)`$: $`f`$ is equivariant from the rotations to $`R_4`$. Expanded, $`f`$ is the cubic with first component $`2x(-\varphi x^2 + 3\varphi^2y^2 - 3z^2)`$ and its cyclic permutations. Each component is harmonic, since $`\varphi^2 = \varphi + 1`$, so $`f \circ h`$, with $`h(x) = xzx^{-1}`$ the Hopf map, is a level-6 section invariant under right $`U(1)`$, a weight-0 member; $`R_4`$ occurs once at level 6, so $`f \circ h`$ is the zonal profile $`v_0`$ up to a constant. `slot_degree_exact.py`, part 3, checks the expansion, the harmonicity and the equivariance identically on both generators. $`f`$ has no zero on $`S^2`$: the system in $`(x^2, y^2, z^2)`$ has determinant $`160 + 80\sqrt 5`$, and the cases with a zero coordinate fail by sign. The same case split gives the direction $`(0,0,1)`$ exactly seven preimages, the normalizations of $`(0, 0, -1)`$, $`(0, \pm\sqrt{3\varphi}, -1)`$ and $`(\pm\sqrt A, \pm\sqrt B, 1)`$ with $`A, B = 3/2 \pm 3\sqrt5/10`$, at each of which the Jacobian determinant of $`f`$ is positive; $`f`$ is homogeneous, so these are the signs of the normalized map, and $`\deg f = 7`$. So $`f \circ h`$ has Hopf invariant $`7^2 = 49`$, with the Hopf map's invariant taken as $`+1`$.
- **$`R_4`$, hexagon.** The hexagon's symmetry group $`D_6`$ contains two $`D_3`$ subgroups about its axis. One fixes $`v_3 + v_{-3}`$, and the half-turns of the other reverse it. $`R_4`$ restricted to $`D_3`$ is $`A_2 + E`$, with no invariant vector, so the profile vanishes at the two points of $`X`$ where the fixing $`D_3`$ lines up with a $`D_3`$ of $`A_5`$; at the two points where the other lines up, it does not. The turn by $`\pi/3`$ exchanges the zeros and reverses the index. Both zeros are simple. In the model $`x \mapsto f(R(x)n_0)`$ of $`R_4`$'s level-6 sections, with $`R(x)`$ the rotation of $`x`$, the hexagon profile is $`\mathrm{Re}\,f(R(x)(e_1 + ie_2))`$ up to a constant. Take the three-fold axis $`a = (1,1,1)/\sqrt3`$, the two-fold axis $`b = (1, \varphi - 1, -\varphi)/2`$ and $`c = a \times b`$. Where $`R(x)`$ carries $`(e_1, e_2, e_3)`$ to $`(b, c, a)`$, $`f(b + ic) = \tfrac{8i}{9}(\sqrt{15} + 5\sqrt3)(1,1,1)`$, whose real part vanishes; turned by $`\pi/6`$ about $`a`$ it does not. The derivatives along the rotations about $`a`$, $`b`$ and $`c`$, $`\mathrm{Re}\,df(v \times (b + ic))`$, have squared sizes $`1920 + 640\sqrt5`$, $`120 + 40\sqrt5`$ and $`120 + 40\sqrt5`$, and together have determinant $`6400 + 2560\sqrt5`$ (`slot_degree_exact.py`, part 4). So the derivative is invertible: under the fixing $`D_3`$ it intertwines $`A_2 + E`$ on the tangent space with $`A_2 + E`$ on the fibre, and by Schur's lemma its axial and transverse parts are the two scalars, both nonzero. The numerical projector calculation (`slot_degree_additions.py`, part 5) gives the same squared-size ratio, 16. The indices sum to 0, as they must: the real form of $`E_{R_4}`$ is an oriented bundle of odd rank, so its Euler class is 2-torsion, and $`H^3(X;\mathbb{Z})`$ has none. That the two zeros are the only ones is numerical (`slot_degree_checks.py`, part 6).
- **Along the branches.** The Standing-Wave Branches put "the phase and charge conjugation in $`R_4`$ and $`R_5`$" in the stationary symmetry group (§ 3.1), conjugation fixes $`v_0`$ and $`v_3 + v_{-3}`$ up to sign (`slot_degree_checks.py`, part 5), and by Lemma 3.3 "The isotropy group of $`\varphi_\varepsilon`$ in $`\Gamma`$ is exactly the isotropy group $`\Gamma_u`$ of $`u`$". So both branches stay real up to a global phase. Lemma 3.3's $`\varphi_\varepsilon`$, rescaled, is its lowest-level direction plus $`O(\varepsilon)`$ in $`H^2`$, its proof solving the complementary equation in $`H^2`$, so the convergence is uniform. Along the zonal branch at small amplitude the profile vanishes nowhere and keeps Hopf invariant 49. Along the hexagon branch the symmetry-forced zeros remain, and the total index within each sufficiently small surrounding sphere is preserved. The zonal branch is unstable and the hexagon branch spectrally stable at small amplitude (Standing-Wave Branches, Table 4).

## III. The Degree under the Frozen Dynamics

**Proposition 6 (conservation while nowhere vanishing).** *Let $`\psi`$ be a solution with data in $`H^2 \times H^1`$. On any time interval on which $`\psi`$ vanishes nowhere on $`X`$, its sector is constant.*

*Proof.* By § I, $`\psi \in C([0,T_1]; H^2)`$, and $`H^2`$ embeds in the continuous sections, so $`\psi`$ is continuous on $`[0,T_1] \times X`$. Where it vanishes nowhere, $`\psi/\lvert\psi\rvert`$ is an equivariant homotopy.

The frozen action permits zeros, and the dynamics crosses them. Fix $`R_1`$. Let $`F_1(x) = \pi_1(x)v`$ with $`\lvert F_1\rvert = 1`$, at level 1. Let $`G`$ be the level-11 section $`x \mapsto T\pi_{11}(x)e_0`$, with $`e_0`$ the highest weight vector and $`T`$ the intertwiner of $`\mathrm{Sym}^{11}\mathbb{C}^2`$ onto $`Q`$; scale it so $`\lVert G\rVert^2 = V`$.

**Lemma 7 (the level-11 field).** *$`Q`$ occurs once in $`\mathrm{Sym}^{11}Q`$. $`G`$ vanishes nowhere and has degree $`121`$.*

*Proof.* By the characters, the multiplicity is $`(24 + 24 + 72)/120 = 1`$: 24 from the identity, 24 from the central element, 72 from the four classes of order 5 and 10 together, and 0 from the rest. The components of $`G \circ \iota^{-1}`$ are homogeneous holomorphic polynomials of degree 11, equivariant from $`Q`$ to $`Q`$. A common factor of the two would have its roots, an invariant subset of $`\mathbb{CP}^1`$ under the icosahedral group, in orbits of at least 12 points, but its degree is at most 11; so they share no zero but the origin. The degree is $`11 \cdot 11`$, as for $`F`$ in Theorem 3; `slot_degree_checks.py`, part 2, counts 121 preimages of sign $`+1`$. Up to scale, $`G \circ \iota^{-1} = (\partial_2 P_{12}, -\partial_1 P_{12})`$, with $`P_{12}`$ Klein's invariant form of degree 12, whose roots are the icosahedron's vertices: for $`g \in SL(2)`$, $`g^{T}Jg = J`$ with $`J`$ the rotation by a right angle, so the rotated gradient of an invariant form is equivariant from $`Q`$ to $`Q`$. $`\lvert G\rvert`$ is invariant under $`2I`$ and under right $`U(1)`$, so it is constant on the vertices; at the vertex $`(1, 0)`$ of $`P_{12} = z_1z_2(z_1^{10} + 11z_1^5z_2^5 - z_2^{10})`$ the pair has squared norm 1, against a mean over $`S^3`$ of $`25/7`$, so over a vertex $`\lvert G\rvert^2 = 7/25`$ (`slot_degree_exact.py`, part 2; `slot_degree_additions.py`, part 2, numerically).

**The free solution.** For $`g = 0`$ the data $`\psi = aF_1`$, $`\pi = a(\omega_{11}G + i\beta F_1)`$ give

```math
\psi_{\mathrm{lin}}(T) = a\left[\left(\cos\omega_1T + \frac{i\beta}{\omega_1}\sin\omega_1T\right)F_1 + \sin(\omega_{11}T)\,G\right].
```

Its charge is $`N = a^2\beta V/c^2`$, the cross terms vanishing because the levels are orthogonal. At $`T_* = \pi/(2\omega_1)`$ the cosine is 0 and $`s = \sin(\omega_{11}T_*) = \sin\big(\tfrac{\pi}{2}\sqrt{143/3}\big) = -0.98868\ldots`$, so $`\psi_{\mathrm{lin}}(T_*) = a\,[\,(i\beta/\omega_1)F_1 + sG\,]`$. Let $`\mu = \min_X\lvert G\rvert > 0`$. If $`\lvert\beta\rvert/\omega_1 < \lvert s\rvert\mu`$, the path $`a[\,t(i\beta/\omega_1)F_1 + sG\,]`$, $`0 \le t \le 1`$, vanishes nowhere, and $`sG`$ has the degree of $`G`$: after normalization, multiplication by the nonzero scalar $`s`$ acts through its unit-modulus phase and preserves degree. So the free solution goes from degree 1 at $`T = 0`$ to degree 121 at $`T_*`$.

**Theorem 8 (the degree is not conserved).** *There is $`a_*(\beta) > 0`$, for each $`\lvert\beta\rvert < \lvert s\rvert\mu\,\omega_1`$, such that for $`0 < a < a_*`$ the solution of the frozen field equation with the data above has degree 1 at $`T = 0`$ and degree 121 at $`T_*`$. It vanishes somewhere on $`(0, T_*) \times X`$. Its energy is $`O(a^2)`$ and its charge is $`a^2\beta V/c^2`$, which is zero or of either sign.*

*Proof.* Write $`\psi = a\phi`$. Then $`\phi`$ solves $`c^{-2}\phi_{TT} + L\phi + ga^2\lvert\phi\rvert^2\phi = 0`$, with $`a`$-independent data $`\Phi_0 = (F_1, \omega_{11}G + i\beta F_1)`$. On $`R_1`$ sections $`L \ge \lambda_1 > 0`$. Measure $`\Phi = (\phi, \phi_T)`$, which lies in $`C([0,T_*]; H^2 \times H^1)`$ by § I, by

```math
|||\Phi|||^2 = \lVert L\phi\rVert^2 + c^{-2}\lVert L^{1/2}\phi_T\rVert^2 ,
```

a norm equivalent to that of $`H^2 \times H^1`$, in which the linear group $`U(T)`$ is unitary, each eigenmode rotating in its own plane. Three estimates:
- **The supremum norm.** Right translations by $`SU(2)`$ commute with the left action of $`2I`$, act transitively on $`X`$ and preserve each level, so for an orthonormal basis $`e_i`$ of the level-$`k`$ space, of dimension $`m_k`$, $`\sum_i\lvert e_i(x)\rvert^2 = m_k/V`$ at every $`x`$. By Cauchy–Schwarz on each level and then across levels,

  ```math
  \lVert\phi\rVert_\infty \le \sum_k \sqrt{m_k/V}\,\lVert\phi_k\rVert \le K\,\lVert L\phi\rVert,
  \qquad K^2 = \sum_k \frac{m_k}{V\lambda_k^2}.
  ```

  With $`n_k`$ the multiplicity of $`Q`$ in $`\mathrm{Sym}^kQ`$, $`m_k = (k+1)n_k`$ (the Slot Relation, §II), and $`2n_k \le k+1`$ since $`Q`$ has dimension 2; so $`m_k \le (k+1)^2/2`$ and $`K`$ is finite.
- **The gradient.** $`\lVert\nabla\phi\rVert = \lVert L^{1/2}\phi\rVert \le \lambda_1^{-1/2}\lVert L\phi\rVert`$, and since $`\nabla(\lvert\phi\rvert^2\phi) = 2\,\mathrm{Re}\langle\phi,\nabla\phi\rangle\,\phi + \lvert\phi\rvert^2\nabla\phi`$, pointwise $`\lvert\nabla(\lvert\phi\rvert^2\phi)\rvert \le 3\lvert\phi\rvert^2\lvert\nabla\phi\rvert`$. So $`\lVert L^{1/2}(\lvert\phi\rvert^2\phi)\rVert \le 3K^2\lambda_1^{-1/2}\,|||\Phi|||^3`$.
- **Duhamel.** $`\Phi(T) = U(T)\Phi_0 - \int_0^T U(T-\tau)\,\big(0,\ c^2ga^2\lvert\phi\rvert^2\phi\big)(\tau)\,d\tau`$. With $`M(T) = \sup_{[0,T]}|||\Phi|||`$ and $`B = |||\Phi_0|||`$,

  ```math
  |||\Phi(T) - U(T)\Phi_0||| \;\le\; 3\,c\,g\,a^2K^2\lambda_1^{-1/2}\;T\,M(T)^3 .
  ```

Let $`\Lambda = 3cgK^2\lambda_1^{-1/2}T_*(2B)^3`$. If $`\Lambda a^2 < B`$, then $`M \le 2B`$ on $`[0,T_*]`$: $`M`$ is continuous with $`M(0) = B`$, and at a first time with $`M = 2B`$ the estimate would give $`M \le B + \Lambda a^2 < 2B`$. Then $`|||\Phi(T_*) - U(T_*)\Phi_0||| \le \Lambda a^2`$, and by the first estimate

```math
\lVert\psi(T_*) - \psi_{\mathrm{lin}}(T_*)\rVert_\infty \;\le\; a\,K\,\Lambda\,a^2 .
```

If also $`K\Lambda a^2 < \lvert s\rvert\mu - \lvert\beta\rvert/\omega_1`$, a lower bound for $`\lvert\psi_{\mathrm{lin}}(T_*)\rvert/a`$, then $`\psi(T_*)`$ vanishes nowhere and the straight path to $`\psi_{\mathrm{lin}}(T_*)`$ vanishes nowhere, so $`\psi(T_*)`$ has degree exactly 121. At $`T = 0`$, $`\psi = aF_1`$ has degree 1. By Proposition 6, $`\psi`$ vanishes somewhere in between. So $`a_*^2 = \min\big(B/\Lambda,\ (\lvert s\rvert\mu - \lvert\beta\rvert/\omega_1)/(K\Lambda)\big)`$. The energy of the data is $`a^2E_0`$ plus $`O(a^4)`$, with $`E_0`$ the free energy of $`\Phi_0`$.

The numbers, at $`R = c = g = 1`$ (`slot_degree_persistence.py`), are estimates: $`K \approx 1.1673`$, a numerical sum to level 200 000 with rounded character multiplicities and the tail bounded; $`\mu \approx 0.52915`$, sampled and refined, which is $`\sqrt 7/5`$, the value over a vertex (that the vertices give the minimum is numerical); $`B \approx 58.010`$ at $`\beta = 0`$. They give estimated thresholds $`a_* \approx 3.66 \times 10^{-4}`$ at $`\beta = 0`$ and $`2.59 \times 10^{-4}`$ at $`\beta = \lvert s\rvert\mu\omega_1/2`$. The sampled minimum is not a certified global lower bound, so these thresholds are illustrative. With units restored, $`a_*`$ scales as $`1/(R\sqrt{g})`$. The existence of a positive threshold follows from $`\mu > 0`$ (Lemma 7) and $`K < \infty`$.

**Corollary 8′ (the same in $`R_2`$).** *In $`R_2`$, for small $`a > 0`$ and small $`\lvert\beta\rvert`$, the solution with data $`\psi = aF\circ\iota`$, $`\pi = a(\omega_{13}H + i\beta F\circ\iota)`$, with $`H`$ the holomorphic level-13 section, has degree 49 at $`T = 0`$ and degree 169 at $`T = \pi/(2\omega_7)`$. Its charge is $`a^2\beta\lVert F\circ\iota\rVert^2/c^2`$, zero or of either sign.*

*Proof.* $`Q'`$ occurs once in $`\mathrm{Sym}^{13}Q`$ and not in $`\mathrm{Sym}^1Q`$ (characters). A common factor of $`H`$'s two components would have its roots in orbits of 12, 20, 30 or 60 points, counted with multiplicity, and the only positive sum of those not exceeding 13 is 12, so it would have degree 12 and be $`P_{12}`$, which is invariant, leaving an equivariant linear map from $`Q`$ to $`Q'`$, and there is none. So $`H`$ vanishes nowhere, and its degree is $`13^2 = 169 = 49 + 120`$. At $`T = \pi/(2\omega_7)`$ the free solution is $`a[(i\beta/\omega_7)F\circ\iota + s_{13}H]`$, with $`s_{13} = \sin\omega_{13}T = \sin\big(\tfrac{\pi}{2}\sqrt{65/21}\big) = 0.3691\ldots`$, not 0 because $`\sqrt{65/21}`$ is irrational; it and the straight path to $`s_{13}H`$ vanish nowhere when $`\lvert\beta\rvert\max\lvert F\circ\iota\rvert/\omega_7 < \lvert s_{13}\rvert\min\lvert H\rvert`$. The charge is as in Theorem 8, the cross terms vanishing because the levels are orthogonal. The proof of Theorem 8 applies with $`\lambda_7`$ for $`\lambda_1`$ and $`R_2`$'s levels in $`K`$. `slot_degree_additions.py`, part 4, counts 169 preimages and finds $`H`$'s sampled least norm positive.

**What it shows.** No positive energy threshold protects the $`R_1`$ or $`R_2`$ degree uniformly over charges: degree-changing solutions exist at arbitrarily small energy, with zero charge or with nonzero charge of either sign tending to zero with the amplitude, and each changes the degree by 120. At fixed nonzero charge, Proposition 10 (§ IV) says the same of the energy landscape: every sector comes arbitrarily close to the least energy. Proposition 6 still holds, so the degree is conserved exactly as long as the field vanishes nowhere, and a solution that crosses zeros is not excluded by any conservation law of the frozen action.

## IV. The Flat Bundle and the Energy

Two further facts about the rank-two sectors: what fixes them, and whether energy keeps them apart.

**Proposition 9 (the degree and the Chern–Simons invariant).** *Let $`cs_\rho`$ be the Chern–Simons invariant of the flat $`SU(2)`$ connection of $`E_\rho`$ on $`X`$, $`\rho = R_1, R_2`$, in the convention below and the orientation of § II. Then $`cs_\rho \equiv -\deg u/120 \bmod 1`$ for every nowhere-vanishing field $`u`$: $`cs(Q) \equiv -1/120`$ and $`cs(Q') \equiv -49/120`$.*

*Proof.* Take $`u`$ smooth and normalized, and let $`U(x) \in SU(2)`$ be the matrix with first column $`u(x)`$ and second column $`(-\bar u_2, \bar u_1)`$. Since $`\rho(g) \in SU(2)`$ commutes with that completion, $`U(gx) = \rho(g)U(x)`$: $`U`$ is a global unitary frame of $`E_\rho`$, and in it the flat connection is $`A = U^{-1}dU`$, which is $`2I`$-invariant and descends to $`X`$. From $`dA = -A \wedge A`$,

```math
cs_\rho = \frac{1}{8\pi^2}\int_X \mathrm{tr}\left(A\,dA + \tfrac{2}{3}A^3\right) = -\frac{1}{24\pi^2}\int_X \mathrm{tr}\,A^3 ,
```

which is $`1/120`$ of the integral over $`S^3`$. $`U \mapsto Ue_1 = u`$ identifies $`SU(2)`$ with the first-column sphere, and in its orientation the Maurer–Cartan three-form integrates to $`+24\pi^2`$: on the positively oriented basis $`(i,0)`$, $`(0,1)`$, $`(0,i)`$ at the identity, $`A`$ takes the values $`i\sigma_3`$, $`-i\sigma_2`$, $`i\sigma_1`$, $`\mathrm{tr}\,A^3`$ is 12 there and constant by invariance, and the volume is $`2\pi^2`$ (`slot_degree_exact.py`, part 1). So the integral over $`S^3`$ is $`24\pi^2\deg u`$, and $`cs_\rho \equiv -\deg u/120`$. Another frame changes $`cs`$ by an integer. A continuous nowhere-vanishing field is joined without zeros to a smooth one of the same degree (Theorem 3's proof), so the statement holds for it too.

That orientation is $`+\Sigma`$: the Galois Pair orients $`S^3/2I`$ as the link of $`\mathbb{C}^2/2I`$ (§2.4), and § II orients the source so that $`\iota`$, of degree $`+1`$, carries it to $`S^3 \subset \mathbb{C}^2`$ oriented as the boundary of the ball, which is the link's orientation. The Galois Pair prints no formula for $`cs`$, so its values $`cs(Q) = -1/120`$ and $`cs(Q') = -49/120`$ on $`+\Sigma`$ (Proposition 5.2) are a check on the convention here, and they agree in both representations. `slot_degree_additions.py`, part 3, corroborates the sign numerically: $`(1/24\pi^2)\int_{S^3}\mathrm{tr}(U^{-1}dU)^3`$, in that orientation, for four fields of degree 1, 121, 49 and $`-71`$, gives the degrees themselves. Because $`cs_\rho`$ is an invariant of the flat bundle, Proposition 9 is also a second proof of Theorem 3(1): the degree mod 120 is fixed by $`\rho`$. It does not give realization or completeness, Theorem 3(2) and (3). The degree can change under the dynamics (§ III); the degree mod 120 cannot, being a property of the bundle, not a varying charge.

*Prior art (added 2026-12-12).* The relation is in print in another convention. Helle's Lemma B.14 gives $`cs(\alpha) = \deg(g)/\lvert\Gamma\rvert \bmod \mathbb{Z}`$ for a $`\Gamma`$-equivariant map $`g\colon S^3 \to \mathrm{Sp}(1)^\alpha`$, with $`\Gamma`$ acting on $`S^3`$ by $`x \mapsto x\gamma^*`$; his Example B.15, whose map $`g(x) = x^*`$ has degree $`-1`$, gives $`cs(Q) = -1/\lvert\Gamma\rvert`$, the value Proposition 9 gives here for degree 1. The proof above is independent of his.

**Proposition 10 (no energy separates the sectors).** *In $`R_1`$ and $`R_2`$, fix $`N_0 \ne 0`$. For every degree $`D`$ in the slot's class, the infimum of $`E`$ over the fields with $`N = N_0`$ whose $`\psi`$ is continuous, nowhere vanishing and of degree $`D`$ is $`e(N_0)`$, the least energy at that charge. In $`R_1`$ only degree 1 attains it.*

*Proof.* Let $`(\psi_*, \pi_*)`$ be a minimizer (Slot Ground States, Theorem A). Approximate $`\psi_*`$ in $`H^1`$ by a smooth section, and that by a nowhere-vanishing smooth one (Proposition 2(2), whose perturbation can be taken small in $`C^1`$, so in $`H^1`$); it has some degree $`D_0`$. Near a point $`p`$ of $`X`$, make it constant in a local flat frame on a ball $`B_r`$, by a cutoff on $`B_{2r}`$ that changes it by $`O(r)`$ uniformly with gradient $`O(1)`$, so by $`O(r^{3/2})`$ in $`H^1`$. On $`B_r`$ replace its direction by a map of degree $`k`$, constant on $`\partial B_r`$ and rescaled to the ball, keeping the norm; copy the change to the 120 lifts. The degree becomes $`D_0 + 120k`$. The gradient of the inserted map is of order $`1/r`$ on a volume of order $`r^3`$, so the change in $`\int\lvert\nabla\psi\rvert^2`$ is $`O(r)`$, and the changes in $`\int\lvert\psi\rvert^2`$ and $`\int\lvert\psi\rvert^4`$ are $`O(r^3)`$. With the field changed and $`\pi_*`$ kept, the charge $`N_r`$ tends to $`N_0 \ne 0`$; the momentum $`(N_0/N_r)\pi_*`$ restores $`N = N_0`$ exactly and tends to $`\pi_*`$ in $`L^2`$. $`N`$ and $`E`$ are continuous on $`\mathcal{H}`$, so the energy tends to $`e(N_0)`$ along a diagonal sequence: for each $`k`$, the approximation is chosen first and $`r`$ last, since the cutoff's constants depend on the approximation. Every $`k`$ is reached, so every sector. In $`R_1`$ the minimizers are exactly the lowest-level family (Theorem B), all of degree 1.

**Corollary 10′.** *The degree has no continuous extension to $`H^1`$: in $`R_1`$ and $`R_2`$ there are smooth nowhere-vanishing fields of degree $`D + 120k`$ converging in $`H^1`$ to a field of degree $`D`$, for every $`k`$.* The construction above with the approximation step left out: the inserted map changes the field by $`O(r^{1/2})`$ in $`H^1`$.

## V. What It Earns, and What It Does Not

**The charged leptons' slots.** The electron's slot is $`R_7`$ ("| $`R_7`$ | 5 | 1 | 2 | $`e`$ |", Mass Spectrum § IV.1), the muon's $`R_8`$ and the tau's $`R_4`$, of complex dimension 5, 6 and 3. By Proposition 2 the nowhere-vanishing complex fields of each form one sector. Read kinematically, since the frozen action has no $`\sigma`$, their propagating modes $`\rho \otimes \sigma`$ are $`R_7`$, $`R_7 + R_5 + R_4`$ and $`R_2 + R_6`$ (Mass Spectrum § IV.4), of complex dimension 5, 12 and 6, and the same holds for each. The $`R_2`$ summand of the tau's mode has degree sectors of its own (Theorem 3); they do not classify the full mode. The frozen action has one field per slot and "no term coupling two sectors" (§IV item 1), so it contains no tau mode, confined to that summand or not. On $`R_7`$ the real profiles form one class too. So the degree mechanism gives the electron's slot no integer: **the electron's normalized complex slot field has no nontrivial degree sectors.**

**$`R_2`$ and the top.** The Mass Spectrum puts "the top and bottom on $`R_2`$" (§III). $`R_2`$ admits integer degree sectors on a slot associated with the top and bottom. Neither charge conjugation, which keeps the degree (Proposition 5), nor the variation of degree within its lowest eigenspace (49 and −71) supplies an identification of that degree with electric charge, and the degree is not conserved (Corollary 8′).

**OQ5.** The homotopy sectors of continuous, nowhere-vanishing full complex slot fields are classified by Proposition 2 and Theorem 3, and those of projectivized fields by Corollary 3′. Proposition 4 establishes the effect of twisting relative to the trivial bundle on the same quotient. These results answer a bounded part of OpenWave's OQ5, "Which topological-defect sectors exist at all on S³/2I"; singular defect configurations and restricted order parameters are not classified.

**Line and point defects.** For $`d \ge 2`$ the full normalized complex target $`S^{2d-1}`$ has trivial fundamental group, so a line of zeros carries no protected winding invariant of that target; and $`\pi_2(S^{2d-1}) = 0`$ for every $`d`$, so an isolated zero of the full complex field carries no protected local index in any slot. Restricted real profiles can have such indices, as the $`R_4`$ hexagon shows (§ II). The control admits local integer vortex winding.

**What it does not give.** It does not:
- classify fields confined to an order-parameter submanifold beyond the real profiles above, singular defect configurations, gauge-field topology, or configurations of several slots;
- give the frozen action an integer charge, or exclude one from another action: a vacuum at $`\lvert\psi\rvert = v`$ on the whole fibre leaves the frozen action, and on $`R_7`$ its target $`S^9`$ has one class;
- identify $`N`$, the degree or any other quantity with $`Q`$;
- decide whether the frozen dynamics, from generic data, crosses zeros, only that it can at arbitrarily small energy;
- certify the estimated thresholds of Theorem 8, or prove that the hexagon profile's two zeros are the only ones, which is numerical;
- assign any physical particle state.

It closes one mechanism, the degree of the frozen slot field, on the charged leptons' slots. It does not close OpenWave's row 1, which needs a field process that returns a whole unit of charge on the electron's slot and conserves it, and, for ✅, excludes its split into half units.

## VI. What Stays Open

- Restricted order parameters: a structured vacuum on $`R_7`$'s real form, the symmetric traceless matrices, has target $`\mathbb{RP}^2`$, whose point defects carry integers; it needs a new action and would return an integer its target was declared to carry.
- Whether some invariant of fields in $`H^1`$ that are not continuous survives; by Corollary 10′ it cannot be a continuous extension of the degree.
- The ground states of $`R_2`$ and their degrees. The orbitally stable branch through the weight-7/2 orbit has degree 49 at small amplitude (§ II); whether it carries the ground states is tied to Proposition C2 of the Slot Ground States, open.
- Gauge topology and configurations of several slots.

## References

- K. Borsuk, "Drei Sätze über die $`n`$-dimensionale euklidische Sphäre", *Fund. Math.* **20** (1933) 177–190. An odd map of spheres has odd degree.
- T. Cazenave and A. Haraux, *An Introduction to Semilinear Evolution Equations*, revised edition, translated by Y. Martel, Oxford Lecture Series in Mathematics and its Applications 13, Clarendon Press, Oxford (1998), doi:[10.1093/oso/9780198502777.001.0001](https://doi.org/10.1093/oso/9780198502777.001.0001). The framework of the Slot Ground States, § I, on which § I and Theorem 8 rely.
- G. O. Helle, *Equivariant instanton Floer homology and calculations for the binary polyhedral spaces*, arXiv:[2203.09471](https://arxiv.org/abs/2203.09471) (2022): Lemma B.14 (p. 90) and Example B.15 (p. 91), Proposition 9's relation in his convention.
- F. Klein, *Vorlesungen über das Ikosaeder und die Auflösung der Gleichungen vom fünften Grade*, Teubner, Leipzig (1884). The invariant form of degree 12 whose roots are the icosahedron's vertices.
- OpenWave, OQ5 ([`m8_theory_canonical.md`, line 110](https://github.com/openwave-labs/openwave/blob/cfc1172d5bfe93152c72b2d981ec3b6cf6292c37/openwave/xperiments/m8_mit/research/m8_theory_canonical.md#L110)).

## Files

In [`scripts/slot-degree-sectors/`](scripts/slot-degree-sectors/), with the SHA-256 of every other file in `SHA256SUMS`. The exact-arithmetic script carries the derivations' identities; the three numerical scripts corroborate them and carry what is numerical:
- `slot_degree_checks.py`: written by a reviewing unit for the row 1 recon of 2026-12-08, unchanged. Degrees by signed preimage counts: $`R_1`$ at levels 1 and 11; $`R_2`$'s $`F`$, its members of degree 49 and −71, by a zero count run twice and a volume integral, and its weight states' zeros; the zonal cubic's equivariance, nonvanishing and degree; the real structure; the hexagon's zeros; $`s`$. Four arms. About a minute.
- `slot_degree_checks.out`: its output, seed 1.
- `slot_degree_persistence.py`: Theorem 8's constants, as estimates. $`R_1`$'s levels from the characters; $`K`$; the inequality $`\lVert\phi\rVert_\infty \le K\lVert L\phi\rVert`$ on random sections; $`F_1`$'s constant norm and its orthogonality to $`G`$; $`\mu`$; $`s`$; $`B`$ and $`a_*`$ at two values of $`\beta`$. Four arms. About fifteen seconds.
- `slot_degree_persistence.out`: its output, seed 1.
- `slot_degree_additions.py`: Lemma 7's character sum; $`\lvert G\rvert^2 = 7/25`$ over the vertices; Proposition 9's winding for four fields; Corollary 8′'s degree 169 and its sine; the hexagon's four points, its two zeros, the projector's entries and the derivatives' sizes. Four arms. About two minutes.
- `slot_degree_additions.out`: its output, seed 1.
- `slot_degree_exact.py`: in exact algebraic arithmetic, Proposition 9's sign, $`\lvert G\rvert^2 = 7/25`$ over a vertex, the zonal cubic's form, harmonicity, equivariance on both generators, determinant and seven preimages with their Jacobians, and the hexagon's zero, its derivatives and their determinant, with the projector entry at weight 0 as a cross-check. Four arms. About ten seconds.
- `slot_degree_exact.out`: its output.

The outputs were produced with Python 3.13.13, numpy 2.5.0 and sympy 1.14.0; `slot_degree_checks.out` matches the reviewing unit's own seed-1 output except one residual at round-off.

---

| **[`<back`](/files/framework/files/dynamics/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
