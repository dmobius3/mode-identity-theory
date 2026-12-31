<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# Flat Connections and Their Spectra

**Type:** Result

**State:** Closed

**Status (2026-12-31):** Derived, and checked by one script. The theorems stated here for the round metric are proved in the paper [Flat Bundles](../../bedrock/files/flat-bundles.md): what the spectrum of a flat bundle determines (its Proposition 5.1), the answer to the question of Coexact Gap § 5 (Theorem 1.2), the quotients over which the spectrum determines every flat bundle (Theorem 1.1 and Proposition 5.2), and the adjoint coexact gap for SU($`N`$) (Proposition 7.1). This page keeps what the paper leaves out: how many levels decide (§ III), the binary dihedral family level by level and the reading on the McKay diagram (§ IV), a count of what the spectrum misses, with examples (§ V), the full 1-form gap and, outside the script, the order of the three SU(2) vacua in left-invariant metrics (§ VI), three special cases with known sources (§ VII), what stays open (§ VIII), and the script. No MIT claim rests on this page.

**Summary:** Companion to Flat Bundles: finite cutoffs, the binary dihedral family, closed walks on the McKay diagram, and a count of what the spectrum of a flat bundle on $`S^3/\Gamma`$ misses.

**Inputs:** `../../bedrock/files/flat-bundles.md` (§ 3.2, § 5, § 7), `../../bedrock/files/coexact-gap.md` (§ 3, § 4), `../../bedrock/files/exceptional-connections.md` (Theorems 1.1 and 1.2, § 4), `three-vacua-one-loop.md` (§ VIII, the SU(3) sectors), `eta-gatekeeper.md` (the nine eta invariants on $`S^3/2I`$), `scripts/flat-connection-spectra/`.

**Parent:** `../../bedrock/files/flat-bundles.md`

**Related:** [Flat Bundles](../../bedrock/files/flat-bundles.md), [Coexact Gap](../../bedrock/files/coexact-gap.md), [The Three Vacua at One Loop](three-vacua-one-loop.md), [The Flat Twist and the Selection of 2I](flat-twist-selection.md), [The η-gatekeeper](eta-gatekeeper.md), [Yang–Mills](../../../../spectrum/files/yang-mills.md).

## I. The question

The [Coexact Gap](../../bedrock/files/coexact-gap.md#5-conclusion) paper computes the bottom of the adjoint coexact spectrum at every irreducible flat SU(2) connection on $`S^3/\Gamma`$. It is $`4/R^2`$, with one exception, so the bottom alone tells almost no two connections apart. Its conclusion asks whether finer spectral data does. [Flat Bundles](../../bedrock/files/flat-bundles.md), called the paper below, shows that for irreducible flat connections the whole spectrum tells distinct adjoints apart. This page supplements it.

## II. Setting

As in § 5 of the paper, $`\Gamma \subset \mathrm{SU}(2)`$ is finite and acts by left translation on the round $`S^3`$, here of radius $`R`$, and $`X = S^3/\Gamma`$. A unitary representation $`\tau`$ of $`\Gamma`$, with character $`\chi_\tau`$, gives the flat bundle $`E_\tau`$, and two bundles are compared on the same $`X`$. $`V_m`$ is the irreducible representation of SU(2) of dimension $`m + 1`$, with character $`\chi_m`$, and $`F_\tau(m) = \dim \mathrm{Hom}_\Gamma(V_m, \tau)`$. The adjoint $`\mathrm{ad}\,\rho`$ of a flat U($`N`$) connection $`\rho`$ is given by $`\rho \otimes \rho^* = \mathbf{1} \oplus \mathrm{ad}\,\rho`$.

The eigenvalue $`m(m+2)/R^2`$ on functions has multiplicity $`(m+1)\,F_\tau(m)`$. The eigenvalue $`m^2/R^2`$ on coexact 1-forms, $`m \ge 2`$, has multiplicity

```math
\mu_\tau(m) = (m-1)\,F_\tau(m) + (m+1)\,F_\tau(m-2).
```

The curl is $`+m/R`$ on one of the two summands and $`-m/R`$ on the other. With the orientation in which left-invariant forms have curl $`+2/R`$, the eigenvalue $`+m/R`$ has multiplicity $`(m+1)\,F_\tau(m-2)`$ and $`-m/R`$ has $`(m-1)\,F_\tau(m)`$ (H2; Coexact Gap § 3.1 credits the signs to Bär).

## III. How many levels decide

**Theorem 1 (the paper's Proposition 5.1).** For unitary representations $`\tau`$ and $`\tau'`$ of $`\Gamma`$, the bundles $`E_\tau`$ and $`E_{\tau'}`$ have the same coexact spectrum exactly when they have the same curl spectrum with signs, exactly when they have the same function spectrum, exactly when $`F_\tau = F_{\tau'}`$, and exactly when $`\chi_\tau`$ and $`\chi_{\tau'}`$ have the same sum over the elements of $`\Gamma`$ of each trace.

Two consequences (DERIVED):

- **The eta function.** Bundles with the same coexact spectrum have the same eta function of the curl, $`R^s \sum_{m \ge 2} \bigl[(m+1)F_\tau(m-2) - (m-1)F_\tau(m)\bigr]\,m^{-s}`$, and the same eta invariant. [The η-gatekeeper](eta-gatekeeper.md#all-nine-seats-2026-12-15) tabulates the invariant on $`S^3/2I`$ for the nine irreducible bundles.
- **Finitely many levels are enough.** Let $`k`$ be the number of distinct traces in $`\Gamma`$. For functions, the first $`k`$ levels decide. For coexact 1-forms, let $`e`$ be the exponent of $`\Gamma`$, doubled if it is odd; levels 2 to $`e + 3`$ decide.
  - *Proof.* For functions this is in the paper's proof, where $`F_\tau(0), \ldots, F_\tau(k-1)`$ determine the $`k`$ trace sums. For 1-forms put $`D = F_\tau - F_{\tau'}`$. Equal multiplicities at level $`m`$ give $`D(m)/(m+1) = -D(m-2)/(m-1)`$. So $`D(m) = (-1)^{\lfloor m/2 \rfloor}(m+1)\,c_r`$ for $`m \le e + 3`$, where $`c_r`$ depends only on the parity $`r`$ of $`m`$. For $`g \ne \pm I`$, $`\chi_{m+e}(g) = \chi_m(g)`$, so $`D(m+e) - D(m)`$ also depends only on $`r`$. Compare $`m = r`$ with $`m = r + 2`$. If 4 divides $`e`$, the two differences are $`e\,c_r`$ and $`-e\,c_r`$. If not, they are $`-(2r+2+e)\,c_r`$ and $`(2r+6+e)\,c_r`$. Either way $`c_r = 0`$, so $`D`$ vanishes on levels 0 to $`e + 3`$. These include the first $`k`$, since $`k \le e/2 + 1`$, so $`D = 0`$. $`\square`$
  - The number of coexact levels needed does exceed $`k`$ in places: on the binary dihedral group of order 36, $`k = 11`$, and levels 2 to 17 leave one direction undecided that level 18 settles (H3).

## IV. Irreducible flat connections

**Theorem 2 (the paper's Theorem 1.2).** Let $`\rho`$ and $`\rho'`$ be irreducible flat unitary connections on the same $`X`$, of any ranks. Their adjoint bundles have the same coexact spectrum if and only if $`\mathrm{ad}\,\rho \cong \mathrm{ad}\,\rho'`$ as flat bundles. For SU(2) connections this happens if and only if $`\rho' \cong \rho \otimes \chi`$ for a character $`\chi : \Gamma \to \lbrace \pm 1 \rbrace`$.

**The binary dihedral family (DERIVED).** This is the first test that Coexact Gap names, where every bottom is $`4/R^2`$. Let $`D_n^* = \langle x, y \rangle`$ have order $`4n`$, in the paper's notation. Its irreducible representations of rank 2 are $`\tau_\ell`$, $`1 \le \ell \le n - 1`$, with $`\chi_{\tau_\ell}(x^k) = 2\cos(\pi\ell k/n)`$ and $`\chi_{\tau_\ell} = 0`$ off $`\langle x \rangle`$. Squaring characters gives

```math
\mathrm{ad}\,\tau_\ell = \varepsilon_D \oplus \tau_{2\ell},
```

where $`\varepsilon_D`$ is the character with $`x \mapsto 1`$ and $`y \mapsto -1`$, $`\tau_j \cong \tau_{2n-j}`$, and $`\tau_n`$ stands for the sum of the two characters with $`x \mapsto -1`$. The summand $`\varepsilon_D`$ is common to all of them. The other lies at McKay distance $`d(\ell) = \min(2\ell,\, 2n - 2\ell)`$, so by Coexact Gap's Theorem 4.2 its lowest coexact level is $`d(\ell)`$. That level fixes $`\ell`$ up to $`\ell \leftrightarrow n - \ell`$, and so it fixes the adjoint. So once the spectrum of $`\varepsilon_D`$ is taken away, the lowest level left decides, and two spectra with distinct adjoints first differ at level $`\min(d, d')`$.

On $`D_7^*`$ (order 28) the irreducible flat SU(2) connections are $`\tau_1, \tau_3, \tau_5`$, all with gap $`4/R^2`$. The multiplicities $`\mu(m)`$ of $`m^2/R^2`$ are zero at odd $`m`$, and at even $`m`$ (H7):

| connection | $`d(\ell)`$ | $`m = 2`$ | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $`\tau_1`$ | 2 | 2 | 13 | 17 | 25 | 29 | 48 |
| $`\tau_3`$ | 6 | 1 | 5 | 10 | 32 | 49 | 61 |
| $`\tau_5`$ | 4 | 1 | 8 | 17 | 25 | 38 | 61 |

On $`D_n^*`$ the $`\lfloor n/2 \rfloor`$ irreducible flat SU(2) connections have $`(n-1)/2`$ distinct adjoints for $`n`$ odd, and $`\lceil n/4 \rceil`$ for $`n`$ even. For even $`n`$, $`\tau_\ell`$ and $`\tau_{n-\ell}`$ differ by the character $`x \mapsto -1`$, $`y \mapsto 1`$.

**In terms of the McKay diagram (DERIVED).** With $`A`$ the adjacency matrix of the diagram and $`U_m`$ the Chebyshev polynomial with $`\chi_m(g) = U_m(\mathrm{tr}\,g)`$, $`F_{\rho \otimes \rho^*}(m) = U_m(A)_{\rho\rho}`$. So the adjoint spectrum at $`\rho`$ carries the same information as the numbers of closed walks from the node $`\rho`$, and Theorem 2 says which nodes share those numbers. Nodes that a diagram automorphism exchanges always do. Among nodes of rank at least 2 the only other pair is $`\mathrm{Sym}^3 Q`$ and $`\mathbf{4}' = Q \otimes Q'`$ on affine $`E_8`$, which has no nontrivial automorphism (H6). The paper shows that these two have the same adjoint (§ 5.3).

That pair is classical in graph theory. Two vertices are called cospectral when they have the same numbers of closed walks. Affine $`E_8`$ is the smallest tree with two cospectral vertices that no automorphism exchanges, and the only one with at most nine vertices (H6). Schwenk built his proof that almost all trees have a cospectral mate on this tree and this pair ([Sch73], by the account in [WY26], § 7 and Figure 1). The coincidence can be read off by deleting each node, since the closed walks at a node are counted by the characteristic polynomial of what remains, over that of the whole diagram. Deleting $`\mathrm{Sym}^3 Q`$ leaves $`A_3 \cup D_5`$, and deleting $`\mathbf{4}'`$ leaves $`A_1 \cup A_7`$. Both have the eigenvalues $`2\cos(\pi j/8)`$ for $`j = 1, \ldots, 7`$, with $`j = 4`$ twice. What this page adds is the reading: the two vertices are two flat connections on $`S^3/2I`$, and their adjoint bundles are isomorphic.

## V. What the spectrum misses

By the paper's Proposition 5.2, the spectrum determines every flat bundle on $`S^3/\Gamma`$ if and only if $`\Gamma`$ is trivial, $`\lbrace \pm I \rbrace`$ or $`2I`$. On the other groups the loss can be counted. By Theorem 1, two bundles have the same spectrum if and only if the difference of their characters sums to zero over the elements of each trace. The differences that do so form a lattice of rank

```math
\#\lbrace \text{conjugacy classes of } \Gamma \rbrace - \#\lbrace \text{distinct traces in } \Gamma \rbrace,
```

because $`F`$ takes integer values on differences of characters. Call this the number of unheard directions.

**Proposition (DERIVED).** The spectrum of $`\mathrm{ad}\,\rho`$ determines $`\mathrm{ad}\,\rho`$ for every flat unitary connection $`\rho`$, reducible or not and of any rank, if and only if $`\Gamma`$ is cyclic, $`D_n^*`$ with $`n`$ odd, $`2T`$ or $`2I`$.

| $`\Gamma`$ | classes | distinct traces | unheard directions | every adjoint determined |
|---|---|---|---|---|
| $`ℤ_n`$ | $`n`$ | $`\lfloor n/2 \rfloor + 1`$ | $`\lfloor (n-1)/2 \rfloor`$ | yes |
| $`D_n^*`$, $`n`$ odd | $`n + 3`$ | $`n + 2`$ | 1 | yes |
| $`D_n^*`$, $`n`$ even | $`n + 3`$ | $`n + 1`$ | 2 | no |
| $`2T`$ | 7 | 5 | 2 | yes |
| $`2O`$ | 8 | 7 | 1 | no |
| $`2I`$ | 9 | 9 | 0 | yes |

*Proof.* The bundle $`\mathrm{ad}\,\rho`$ is real, and on these groups the spectrum determines every real flat bundle (the paper's § 5.6). On $`D_n^*`$ with $`n`$ even let $`\varepsilon_\pm`$ be the characters with $`x \mapsto -1`$, $`y \mapsto \pm 1`$. The SU(3) connections $`\mathbf{1} \oplus 2\varepsilon_+`$ and $`\mathbf{1} \oplus 2\varepsilon_-`$ have distinct adjoints with the same spectrum (the paper's § 5.3), and an isometry of $`X`$ exchanges them. On $`2O`$ the third example below is such a pair. $`\square`$

Three examples (DERIVED; H5). In each, no isometry relates the two bundles, since one is a sum of irreducible pieces of different ranks from the other's.

1. *The smallest group on which an irreducible bundle and a reducible one share a spectrum* is $`D_4^*`$, of order 16. There the rank-2 bundle $`\tau_2`$ is isospectral to $`\varepsilon_D \oplus \varepsilon_-`$, a sum of two flat line bundles. On smaller groups the unheard directions involve only characters of rank 1.
2. *The binary octahedral space.* The paper's § 3.2 gives the pair $`\sigma_3`$ and $`\varepsilon \oplus \sigma_2`$ on $`S^3/2O`$, in its notation. It is the whole loss: $`\sigma_3 - \varepsilon - \sigma_2`$ is the one unheard direction, so two flat bundles on $`S^3/2O`$ have the same spectrum exactly when one is obtained from the other by trading copies of $`\sigma_3`$ for copies of $`\varepsilon \oplus \sigma_2`$. That sum is $`\mathrm{ad}\,\sigma_2`$, and both bundles have gap $`16/R^2`$. Their determinants are $`\varepsilon`$ and $`\mathbf{1}`$, so the spectrum doesn't determine whether a flat real bundle is orientable.
3. *A pair of flat SU(9) connections,* also on $`S^3/2O`$. With $`\sigma_3 \otimes \varepsilon = \mathrm{Sym}^2 Q`$, the connections $`3\,\mathrm{Sym}^2 Q`$ and $`2 \cdot \mathbf{1} \oplus 2\sigma_2 \oplus \mathrm{Sym}^2 Q`$ have adjoint characters differing by $`4(\sigma_3 - \varepsilon - \sigma_2)`$, so their adjoints are distinct and isospectral. An exhaustive search over flat U($`N`$) connections on $`S^3/2O`$ finds no such pair for $`N \le 8`$.

Among the nonabelian groups, only $`2I`$ has no unheard direction. This page doesn't offer that as a selection principle: it says what a spectrum determines, not why a space should be determined by one. The physical selection of $`2I`$ stays where [The Flat Twist and the Selection of 2I](flat-twist-selection.md#x-what-stays-open) leaves it, OPEN.

## VI. The gap for every SU(N)

**Theorem 3 (in the proof of the paper's Proposition 7.1, which uses the determinant only at the end nodes).** Let $`\rho`$ be an irreducible flat unitary connection on $`X`$ of rank $`N \ge 2`$. The multiplicity of $`4/R^2`$ in the coexact spectrum of $`\mathrm{ad}\,\rho`$ is the number of McKay neighbours of $`\rho`$, less one.

**Corollary (the paper's Proposition 7.1).** Every flat SU($`N`$) connection on $`S^3/\Gamma`$, $`N \ge 2`$, has adjoint coexact gap $`4/R^2`$, except two, up to gauge equivalence, on $`S^3/2I`$: $`Q'`$ in SU(2), with gap $`36/R^2`$, and $`\mathrm{Sym}^2 Q'`$ in SU(3), with gap $`16/R^2`$.

Four remarks (DERIVED; the first three H8):

- *The third end node.* The exceptions are the end nodes of rank at least 2 whose determinant is one. The only other end node of rank at least 2 is $`\sigma_2`$ on $`2O`$, a U(2) connection with determinant $`\varepsilon`$. Its adjoint is $`\varepsilon \oplus \sigma_2`$, at McKay distances 6 and 4, so its gap is $`16/R^2`$. As a connection in PU(2) = SO(3) it is one of the four exceptions of [Exceptional Connections](../../bedrock/files/exceptional-connections.md), Theorem 1.1.
- *The full 1-form gap.* For irreducible $`\rho`$ the coexact gap is also the gap of the full adjoint 1-form Laplacian. All constituents of $`\mathrm{ad}\,\rho`$ lie at even distance $`d \ge 2`$, so the exact 1-forms start at $`d(d+2)/R^2 > d^2/R^2`$. For reducible $`\rho`$ it need not be. The adjoint of $`Q \oplus \mathbf{1}`$ in SU(3) contains $`Q`$, whose functions start at $`3/R^2`$.
- *The three vacua's SU(3) sectors.* The connection $`\mathrm{Sym}^2 Q'`$ is the $`R_4`$ sector of [The Three Vacua at One Loop](three-vacua-one-loop.md#viii-prior-work-and-search-report), § VIII, with adjoint $`R_4 \oplus R_7`$. The corollary changes no value there. It is a statement about a Laplacian at a flat connection, and it carries no reading in terms of the strong force.
- *The three SU(2) vacua when the sphere is not round.* Take any metric on $`S^3/2I`$ that comes from a left-invariant one on $`S^3`$. If it is not round, the gap of the trivial connection is less than that of $`Q`$ ([Exceptional Connections](../../bedrock/files/exceptional-connections.md), § 4.2), and the gap of $`Q'`$ is more than 4 and less than 9 times that of $`Q`$ (its Theorem 1.2 and Lemma 4.2). Against the trivial connection the bound goes the other way: the gap of $`Q'`$ is more than 9 times as large. In the round metric both ratios are 9. *Proof of the last bound,* in the notation of § 4 of Exceptional Connections. On level $`m`$ the curl is $`DB`$, where $`B`$ is the curl of the round unit sphere and $`D`$ multiplies the three components by positive numbers $`d_1, d_2, d_3`$, which are equal only for round spheres. Let $`d`$ be the least of them. For an eigenvalue $`\mu \ne 0`$ there is a $`w \ne 0`$ in the image of $`B`$ with $`\langle w, Dw\rangle = \mu\langle w, B^{-1}w\rangle`$ (formula (4) there). For $`m \ge 2`$ the nonzero eigenvalues of $`B`$ are at least $`m`$ in absolute value, so $`d\lvert w\rvert^2 \le \lvert\mu\rvert\lvert w\rvert^2/m`$, that is, $`\lvert\mu\rvert \ge md`$. The trivial connection has the gap $`(2d)^2`$. For $`Q'`$ only levels from 6 on occur, so its gap is at least $`(6d)^2`$. If it is equal to this, then $`m = 6`$, $`Bw = -6w`$ and $`Dw = dw`$. When the metric is not round, some $`d_i`$ is larger than $`d`$, and that component of $`w`$ is zero, say $`w_1`$. Then formula (3) there gives $`X_1w_3 = -8w_2`$ and $`X_1w_2 = 8w_3`$, so $`X_1^2w_2 = -64w_2`$. But on level 6 the eigenvalues of $`X_1^2`$ are $`0, -4, -16`$ and $`-36`$. So $`w = 0`$, a contradiction. $`\square`$

## VII. Literature

The paper's § 1 and § 5.5 give the literature on the theorems. The search ran on 2026-12-26, over the web and arXiv. Three special cases have known sources, and the paper credits the first:

- **The octahedral pair.** Equation (10) of [Dow09] implies that $`\sigma_3`$ and $`\varepsilon \oplus \sigma_2`$ are isospectral on $`S^3/2O`$, although he doesn't state it. With his $`3', 1', 2`$ for $`\sigma_3, \varepsilon, \sigma_2`$, it gives $`S(\sigma_3) - S(\varepsilon) - S(\sigma_2) = 2\,S(2; T) - S(2; R)`$ for any additive spectral quantity $`S`$, where the right side refers to twisted lens spaces of orders 8 and 4. That side is zero: $`2\,S(2; T)`$ is the quantity for the group $`\langle T^2 \rangle`$, of order 4, and its character with $`T^2 \mapsto -1`$, $`S(2; R)`$ is the same for $`\langle R \rangle`$, and the two groups are conjugate in SU(2).
- **Line bundles on $`S^3/ℤ_n`$.** Theorem 4.2 of [Lau16] decides, by counting lattice points, when two flat line bundles over cyclic quotients of $`S^3`$ have the same function spectrum.
- **The number in Theorem 3.** When $`\rho`$ is trivial on $`-I`$, it is also the number of loops at $`\rho`$ in the McKay quiver of the image of $`\Gamma`$ in SO(3), whose arrows are counted by $`V_2`$. [NS17], § 3, draws these quivers. In its pictures the only vertices of rank at least 2 without a loop are $`\sigma_2`$ for the octahedral group and $`\mathrm{Sym}^2 Q'`$ for the icosahedral group, two of the three end nodes of § VI. The count by neighbours in the affine diagram, and the reading as a multiplicity or a gap, were not located.

The $`E_8`$ pair of § IV is Schwenk's ([Sch73], [WY26]); the reading in terms of flat connections was not located. Two papers are near without overlapping: [MMPR26] treat zeta functions in the untwisted case, for finite $`\Gamma \subset \mathrm{SO}(4)`$ acting freely, and [BHK05] compute the integer valued SU(3) Casson invariant of Brieskorn spheres through flat SU(3) connections, with no eigenvalue of a twisted Laplacian in the parts read.

## VIII. What stays open

1. Quotients $`S^3/\Gamma`$ with $`\Gamma \subset \mathrm{SO}(4)`$ acting on both sides. By the paper's Theorem 1.1 the spectrum never determines every flat bundle there. Theorem 1 fails there too: the three spectra can carry different information (DERIVED; H9). What each of them determines is open.
   - *The example.* The cyclic group of odd order $`q`$ acts on $`ℂ^2`$ with weights $`(1, 2)`$, and $`\chi_1`$ and $`\chi_2`$ send the generator to $`e^{2\pi i/q}`$ and to its square. The two flat line bundles have the same function spectrum ([Lau16], Example 4.10). For $`q \ge 7`$ their coexact spectra differ (the paper's § 4).
   - *For $`q = 5`$ the coexact spectra agree and the curl spectra don't.* The map $`(z_1, z_2) \mapsto (z_2, \bar z_1)`$ descends to an isometry that reverses orientation and exchanges the two bundles, up to complex conjugation. So the curl signs are opposite, and at level 2 the one nonzero multiplicity sits on opposite signs.
2. Homogeneous metrics other than the round one, with a flat twist. [HL26] treat the untwisted case, for every left-invariant metric on SU(2) and SO(3). For $`\Gamma`$ acting by left translations, [Exceptional Connections](../../bedrock/files/exceptional-connections.md) (§ 4) compares the adjoint coexact gaps in every such metric, and § VI above has the order of the three SU(2) vacua.
3. Reducible connections on $`S^3/2O`$ and $`S^3/D_n^*`$ with $`n`$ even: a classification of the pairs of distinct, isospectral adjoints that no isometry relates.

## References

- **[BHK05]** H. U. Boden, C. M. Herald and P. A. Kirk, "The integer valued SU(3) Casson invariant for Brieskorn spheres", *J. Differential Geom.* **71** (2005) 23–83, doi:[10.4310/jdg/1143644312](https://doi.org/10.4310/jdg/1143644312), arXiv:[math/0311173](https://arxiv.org/abs/math/0311173). Read in part, in the arXiv version: the introduction, § 2 and § 3.
- **[Dow09]** J. S. Dowker, "Group theory aspects of spectral problems on spherical factors", arXiv:[0907.1309](https://arxiv.org/abs/0907.1309) (2009). Read whole.
- **[HL26]** J. Henkel and E. A. Lauret, "Hodge Laplacian on 1-forms of homogeneous 3-spheres", arXiv:[2605.05406](https://arxiv.org/abs/2605.05406) (2026). Read whole.
- **[Lau16]** E. A. Lauret, "Spectra of orbifolds with cyclic fundamental groups", *Ann. Global Anal. Geom.* **50** (2016) 1–28, doi:[10.1007/s10455-016-9498-0](https://doi.org/10.1007/s10455-016-9498-0), arXiv:[1510.05948](https://arxiv.org/abs/1510.05948). Read in part, in the arXiv version: § 1.3, § 3.4 through Proposition 3.7, and § 4.1 through Remark 4.11.
- **[MMPR26]** V. Martin, A. Merino, R. Poddar and S. Roby, "Representation theory and massive spectral zeta functions on spherical space forms", arXiv:[2611.05490](https://arxiv.org/abs/2611.05490) (2026). Read in part: § 1 to § 4, and § 5 to Proposition 5.4.
- **[NS17]** Á. Nolla de Celis and Y. Sekiya, "Flops and mutations for crepant resolutions of polyhedral singularities", *Asian J. Math.* **21** (2017) 1–46, doi:[10.4310/AJM.2017.v21.n1.a1](https://doi.org/10.4310/AJM.2017.v21.n1.a1), arXiv:[1108.2352](https://arxiv.org/abs/1108.2352). Read in part, in the arXiv version: the definition of the quiver in § 3 and the pictures of § 3.2 to § 3.6.
- **[Sch73]** A. J. Schwenk, "Almost all trees are cospectral", in *New Directions in the Theory of Graphs*, F. Harary (ed.), Academic Press (1973) 275–307. Not read; cited through [WY26].
- **[WY26]** C. Wang and K. Yeats, "Limbs and cospectral vertices in trees", *J. Comb.* **17** (2026) 35–65, doi:[10.4310/JOC.260210025157](https://doi.org/10.4310/JOC.260210025157), arXiv:[1811.12344](https://arxiv.org/abs/1811.12344). Read in part, in the arXiv version: § 1 to § 1.1, and the opening of § 7 with Figure 1.

## Files

In [`scripts/flat-connection-spectra/`](scripts/flat-connection-spectra/), with the SHA-256 of every other file in `SHA256SUMS`:
- `flat_connection_spectra.py`: the checks H1 to H9. It generates every group from explicit unit quaternions and finds its characters from the class algebra, with no diagram or character table imported.
  - H1: the inputs, on cyclic groups of order up to 24, $`D_n^*`$ for $`n \le 24`$, $`2T`$, $`2O`$ and $`2I`$.
  - H2: the curl's eigenvalues and signs.
  - H3: Theorem 1 and the finite cutoffs, as exact ranks.
  - H4: the counts of § V.
  - H5: the three examples of § V, the first two from explicit matrices, the induced bundles behind the second, and the search below $`N = 9`$.
  - H6: Theorem 2 on all 2,073 pairs of irreducible representations of rank at least 2 on these groups, the diagram automorphisms, and every tree with at most nine vertices.
  - H7: the binary dihedral family in integer arithmetic for $`n \le 200`$, and § IV's table.
  - H8: Theorem 3 on all 294 such representations, the determinants, and the corollary's two exceptions.
  - H9: § VIII's two-sided example, in integer arithmetic for odd $`q`$ from 3 to 41 and levels to 40.
- `flat_connection_spectra.out` and `flat_connection_spectra_arms.out`: the outputs. Each of the twelve planted defects (`--arms`) turns the check it names red.

It needs numpy. The checks run in under ten seconds, and with the planted defects in about half a minute, on four cores. The outputs were produced with Python 3.13.13 and numpy 2.5.0.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
