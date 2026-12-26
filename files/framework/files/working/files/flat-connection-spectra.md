<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# Flat Connections and Their Spectra

**Type:** Result

**State:** Closed

**Status (2026-12-26):** Derived, and checked by one script. Throughout, $`\Gamma \subset \mathrm{SU}(2)`$ is finite and acts on one side, $`S^3/\Gamma`$ carries the round metric, bundles are flat and unitary, and two bundles are compared on the same space. The Coexact Gap paper left open whether finer spectral data tells flat connections with distinct adjoints apart. For irreducible flat connections it does: two of them have the same adjoint spectrum exactly when their adjoint bundles are isomorphic (§ IV). The sign of the curl adds nothing, for any flat bundle, because the unsigned coexact spectrum already fixes the signed one (§ III). In general the spectrum determines every flat bundle exactly when $`\Gamma`$ is trivial, $`\lbrace \pm I \rbrace`$ or $`2I`$ (§ V). The paper's gap theorem extends from SU(2) to SU($`N`$): over all $`N \ge 2`$ and all $`\Gamma`$, exactly two flat SU($`N`$) connections, up to gauge equivalence, have an adjoint coexact gap other than $`4/R^2`$, and both live on $`S^3/2I`$ (§ VI). The full statements were not located in a search. Four special cases have known sources, which § VII credits. No MIT claim rests on this page.

**Summary:** What the spectrum of a flat bundle on $`S^3/\Gamma`$ determines, and the adjoint coexact gap for every flat SU($`N`$) connection.

**Inputs:** `../../bedrock/files/coexact-gap.md` (§ 2, § 3.2 Proposition 3.1, § 4, § 5), `three-vacua-one-loop.md` (§ VIII, the SU(3) sectors), `eta-gatekeeper.md` (the nine eta invariants on $`S^3/2I`$), `scripts/flat-connection-spectra/`.

**Parent:** `../../bedrock/files/coexact-gap.md`

**Related:** [Coexact Gap](../../bedrock/files/coexact-gap.md), [The Three Vacua at One Loop](three-vacua-one-loop.md), [The Flat Twist and the Selection of 2I](flat-twist-selection.md), [The η-gatekeeper](eta-gatekeeper.md), [Yang–Mills](../../../../spectrum/files/yang-mills.md).

## I. The question

Theorem 1.1 of the Coexact Gap paper computes the bottom of the adjoint coexact spectrum at every irreducible flat SU(2) connection on $`S^3/\Gamma`$. It is $`4/R^2`$, with one exception. So the bottom alone tells almost no two connections apart. The paper's conclusion asks whether finer spectral data at the connection distinguishes flat connections with distinct adjoints. It names the binary dihedral family, where every bottom is $`4/R^2`$, as the natural first test, and the eta-invariant methods of [CV25] as one avenue for the sign of the curl eigenvalue ([Coexact Gap](../../bedrock/files/coexact-gap.md#5-conclusion), § 5).

This page answers the question on the paper's spaces, and then asks two more: what the spectrum misses for a general flat bundle, and why Theorem 1.1 has a single exception.

## II. Setting

1. **Spaces and bundles (DEFINITION).** As in the paper: $`\Gamma \subset \mathrm{SU}(2)`$ is finite, acts by left translation on the round $`S^3`$ of radius $`R`$, and $`X = S^3/\Gamma`$. A unitary representation $`\tau`$ of $`\Gamma`$ gives the flat bundle $`E_\tau`$, with character $`\chi_\tau`$. $`V_m`$ is the irreducible representation of SU(2) of dimension $`m + 1`$, with character $`\chi_m`$. A flat U($`N`$) connection is a representation $`\rho : \Gamma \to \mathrm{U}(N)`$, and its adjoint $`\mathrm{ad}\,\rho`$ is the trace-free part of $`\rho \otimes \rho^*`$, so $`\rho \otimes \rho^* = \mathbf{1} \oplus \mathrm{ad}\,\rho`$.
2. **The multiplicity function (DEFINITION).** For $`m \ge 0`$,

```math
F_\tau(m) = \dim \mathrm{Hom}_\Gamma(V_m, \tau) = \frac{1}{\lvert\Gamma\rvert} \sum_{g \in \Gamma} \chi_m(g)\,\chi_\tau(g).
```

3. **The spectra in terms of $`F`$ (DERIVED in the paper, § 3 and § 4.4).** All of them are read off from $`F_\tau`$:
   - functions: eigenvalue $`m(m+2)/R^2`$ with multiplicity $`(m+1)\,F_\tau(m)`$, for $`m \ge 0`$;
   - coexact 1-forms: eigenvalue $`m^2/R^2`$, for $`m \ge 2`$, with multiplicity

```math
\mu_\tau(m) = (m-1)\,F_\tau(m) + (m+1)\,F_\tau(m-2);
```

   - the curl on those forms: level $`m`$ splits into the two summands above, and the curl is $`+m/R`$ on one and $`-m/R`$ on the other. With the orientation in which left-invariant forms have curl $`+2/R`$, the eigenvalue $`+m/R`$ has multiplicity $`(m+1)\,F_\tau(m-2)`$ and $`-m/R`$ has $`(m-1)\,F_\tau(m)`$ (H2; the paper's § 3.1 credits the signs to Bär).

By Hodge duality these give every $`p`$-form spectrum of $`E_\tau`$.

## III. What the spectrum determines

**Theorem 1 (DERIVED).** Let $`\tau`$ and $`\tau'`$ be unitary representations of $`\Gamma`$. The following are equivalent:

1. $`E_\tau`$ and $`E_{\tau'}`$ have the same coexact spectrum, with multiplicities;
2. they have the same curl spectrum, with signs and multiplicities;
3. they have the same function spectrum, with multiplicities;
4. $`F_\tau = F_{\tau'}`$;
5. for every real $`t`$, the sums of $`\chi_\tau`$ and of $`\chi_{\tau'}`$ over the elements of $`\Gamma`$ of trace $`t`$ agree.

*Proof.* By § II, (4) implies (1), (2) and (3). (3) implies (4), since distinct $`m`$ give distinct eigenvalues. (2) implies (1), since the coexact eigenvalues are the squares of the curl eigenvalues.

*(1) implies (4).* Put $`D = F_\tau - F_{\tau'}`$ and $`f = \chi_\tau - \chi_{\tau'}`$. Equal multiplicities give, for $`m \ge 2`$,

```math
\frac{D(m)}{m+1} = -\,\frac{D(m-2)}{m-1}.
```

So along each parity of $`m`$, the number $`D(m)/(m+1)`$ keeps its size and alternates in sign. But it also converges along each parity. Indeed

```math
\frac{D(m)}{m+1} = \frac{1}{\lvert\Gamma\rvert} \sum_{g \in \Gamma} f(g)\,\frac{\chi_m(g)}{m+1}.
```

An element $`g \ne \pm I`$ with eigenvalues $`e^{\pm i\theta}`$ has $`\lvert \chi_m(g) \rvert = \lvert \sin((m+1)\theta)/\sin\theta \rvert \le 1/\lvert \sin\theta \rvert`$, so its term tends to zero, while $`\chi_m(\pm I)/(m+1) = (\pm 1)^m`$. A sequence of constant size and alternating sign converges only if it is zero. So $`D = 0`$.

*(4) is equivalent to (5).* The value $`\chi_m(g)`$ is the Chebyshev polynomial $`U_m`$ of the paper's § 4.1 at the trace of $`g`$, and $`U_m`$ is monic of degree $`m`$. Let $`k`$ be the number of distinct traces in $`\Gamma`$. Then $`F_\tau(0), \ldots, F_\tau(k-1)`$ and the $`k`$ trace sums determine each other, by a Vandermonde matrix. $`\square`$

Three consequences (DERIVED):

- **The sign of the curl adds nothing.** Two flat bundles on $`X`$ with the same unsigned coexact spectrum have the same signed curl spectrum. So they have the same eta function of the curl, $`R^s \sum_{m \ge 2} \bigl[(m+1)F_\tau(m-2) - (m-1)F_\tau(m)\bigr]\,m^{-s}`$, and the same eta invariant ([The η-gatekeeper](eta-gatekeeper.md#all-nine-seats-2026-12-15) tabulates it on $`S^3/2I`$ for the nine irreducible bundles). The avenue the paper names, the asymmetry of the connection's own curl, therefore can't separate two bundles that the unsigned spectrum doesn't.
- **Finitely many levels are enough.** For functions, the first $`k`$ levels decide. For coexact 1-forms, let $`e`$ be the exponent of $`\Gamma`$, doubled if it is odd; levels 2 to $`e + 3`$ decide.
  - *Proof for 1-forms.* For $`g \ne \pm I`$, $`\chi_{m+e}(g) = \chi_m(g)`$, so $`D(m+e) - D(m)`$ depends only on the parity $`r`$ of $`m`$. The recursion gives $`D(m) = (-1)^{\lfloor m/2 \rfloor}(m+1)\,c_r`$. Compare $`m = r`$ with $`m = r + 2`$. If 4 divides $`e`$, the two differences are $`e\,c_r`$ and $`-e\,c_r`$. If not, they are $`-(2r+2+e)\,c_r`$ and $`(2r+6+e)\,c_r`$. Either way $`c_r = 0`$, so $`D`$ vanishes on levels 0 to $`e + 3`$. These include the first $`k`$, since $`k \le e/2 + 1`$, so $`D = 0`$. $`\square`$
  - The number of coexact levels needed does exceed $`k`$ in places: on the binary dihedral group of order 36, $`k = 11`$, and levels 2 to 17 leave one direction undecided that level 18 settles (H3).
- **The spectrum fixes the rank,** the trace sum at $`t = 2`$.

The theorem needs $`\Gamma`$ to act on one side. § VIII gives a two-sided quotient on which it fails.

## IV. Irreducible flat connections: the answer

**Theorem 2 (DERIVED).** Let $`\rho`$ and $`\rho'`$ be irreducible flat unitary connections on the same $`X`$, of any ranks. Their adjoint bundles have the same coexact spectrum if and only if $`\mathrm{ad}\,\rho \cong \mathrm{ad}\,\rho'`$ as flat bundles. For SU(2) connections this happens if and only if $`\rho' \cong \rho \otimes \chi`$ for a character $`\chi : \Gamma \to \lbrace \pm 1 \rbrace`$.

*Proof.* The spectrum fixes the rank $`N^2 - 1`$ of the adjoint, so take equal ranks. For $`N = 1`$ both adjoints are zero. For $`N \ge 2`$ the group is nonabelian. Go through the groups.

*Binary dihedral, $`D_n^* = \langle a, b \rangle`$ of order $`4n`$, in the paper's notation.* The irreducible representations of rank 2 are $`\tau_\ell`$, $`1 \le \ell \le n - 1`$, with $`\chi_{\tau_\ell}(a^k) = 2\cos(\pi\ell k/n)`$ and $`\chi_{\tau_\ell} = 0`$ off $`\langle a \rangle`$. There are none of higher rank. Squaring characters gives

```math
\mathrm{ad}\,\tau_\ell = \varepsilon_D \oplus \tau_{2\ell},
```

where $`\tau_j \cong \tau_{2n-j}`$, and $`\tau_n`$ stands for the sum of the two characters with $`a \mapsto -1`$. The summand $`\varepsilon_D`$ is common to all of them. The other summand lies at McKay distance

```math
d(\ell) = \min(2\ell,\, 2n - 2\ell) \ge 2,
```

so by the paper's Theorem 4.2 its lowest coexact level is $`d(\ell)`$. Take away the known spectrum of $`\varepsilon_D`$, and the lowest level left is $`d(\ell)`$. It fixes $`\ell`$ up to $`\ell \leftrightarrow n - \ell`$, and $`\tau_{2(n-\ell)} \cong \tau_{2\ell}`$, so it fixes the adjoint.

*The polyhedral groups.* Representations that differ by a character share their adjoint. That covers the three rank-2 representations of $`2T`$, the pair $`Q`$, $`Q \otimes \varepsilon`$ of $`2O`$ and the two rank-3 representations of $`2O`$. $`2T`$ has one representation of rank 3, and $`2O`$ one of rank 4. The remaining pairs of equal rank are these:
- on $`2O`$, $`Q`$ against $`\sigma_2`$, the lift of the 2-dimensional representation of $`S_4`$: the gaps are $`4/R^2`$ and $`16/R^2`$ (§ VI);
- on $`2I`$, the two of rank 2, with gaps $`4/R^2`$ and $`36/R^2`$, and the two of rank 3, with gaps $`4/R^2`$ and $`16/R^2`$ (§ VI);
- on $`2I`$, the two of rank 4, $`\mathrm{Sym}^3 Q`$ and $`\mathbf{4}' = Q \otimes Q'`$, whose adjoints are the same: both equal $`\mathrm{Sym}^2 Q \oplus \mathrm{Sym}^2 Q' \oplus \mathbf{4}' \oplus \mathbf{5}`$. For the first, $`\mathrm{Sym}^3 Q \otimes \mathrm{Sym}^3 Q = V_0 \oplus V_2 \oplus V_4 \oplus V_6`$, restricted by the paper's branching table (§ 4.4). For the second, $`(Q \otimes Q')^{\otimes 2} = (\mathbf{1} \oplus \mathrm{Sym}^2 Q) \otimes (\mathbf{1} \oplus \mathrm{Sym}^2 Q')`$ and $`\mathrm{Sym}^2 Q \otimes \mathrm{Sym}^2 Q' = \mathbf{4}' \oplus \mathbf{5}`$.

*The last sentence.* If $`\mathrm{ad}\,\rho \cong \mathrm{ad}\,\rho'`$ for SU(2) connections, the two real representations into SO(3) are conjugate in O(3), hence in SO(3), since $`-1 \in \mathrm{O}(3)`$ is central. Conjugating $`\rho'`$, both map to the same homomorphism into $`\mathrm{SO}(3) = \mathrm{SU}(2)/\lbrace \pm I \rbrace`$, so they differ by a character into $`\lbrace \pm 1 \rbrace`$. The converse is immediate. $`\square`$

**The paper's first test.** On $`D_7^*`$ (order 28) the irreducible flat SU(2) connections are $`\tau_1, \tau_3, \tau_5`$, all with gap $`4/R^2`$. The multiplicities $`\mu(m)`$ of $`m^2/R^2`$ are zero at odd $`m`$, and at even $`m`$ (H7):

| connection | $`d(\ell)`$ | $`m = 2`$ | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $`\tau_1`$ | 2 | 2 | 13 | 17 | 25 | 29 | 48 |
| $`\tau_3`$ | 6 | 1 | 5 | 10 | 32 | 49 | 61 |
| $`\tau_5`$ | 4 | 1 | 8 | 17 | 25 | 38 | 61 |

On $`D_n^*`$ the $`\lfloor n/2 \rfloor`$ irreducible flat SU(2) connections have $`(n-1)/2`$ distinct adjoints for $`n`$ odd, and $`\lceil n/4 \rceil`$ for $`n`$ even. For even $`n`$, $`\tau_\ell`$ and $`\tau_{n-\ell}`$ differ by the character $`a \mapsto -1`$, $`b \mapsto 1`$. Two spectra with distinct adjoints first differ at level $`\min(d, d')`$.

**In terms of the McKay diagram (DERIVED).** With $`A`$ the adjacency matrix of the diagram, $`F_{\rho \otimes \rho^*}(m) = U_m(A)_{\rho\rho}`$. So the adjoint spectrum at $`\rho`$ carries the same information as the numbers of closed walks from the node $`\rho`$, and Theorem 2 says which nodes share those numbers. Nodes that a diagram automorphism exchanges always do. Among nodes of rank at least 2 the only other pair is $`\mathrm{Sym}^3 Q`$ and $`\mathbf{4}'`$ on affine $`E_8`$, which has no nontrivial automorphism (H6).

That pair is classical in graph theory. Two vertices are called cospectral when they have the same numbers of closed walks. Affine $`E_8`$ is the smallest tree with two cospectral vertices that no automorphism exchanges, and the only one with at most nine vertices (H6). Schwenk built his proof that almost all trees have a cospectral mate on this tree and this pair ([Sch73], by the account in [WY26], § 7 and Figure 1). The coincidence can be read off by deleting each node, since the closed walks at a node are counted by the characteristic polynomial of what remains, over that of the whole diagram. Deleting $`\mathrm{Sym}^3 Q`$ leaves $`A_3 \cup D_5`$, and deleting $`\mathbf{4}'`$ leaves $`A_1 \cup A_7`$. Both have the eigenvalues $`2\cos(\pi j/8)`$ for $`j = 1, \ldots, 7`$, with $`j = 4`$ twice. What this page adds is the reading: the two vertices are two flat connections on $`S^3/2I`$, and their adjoint bundles are isomorphic.

## V. What the spectrum misses

For a general flat bundle, Theorem 1 locates the loss exactly. Two bundles have the same spectrum if and only if the difference of their characters sums to zero over the elements of each trace. The differences that do so form a lattice of rank

```math
\#\lbrace \text{conjugacy classes of } \Gamma \rbrace - \#\lbrace \text{distinct traces in } \Gamma \rbrace,
```

because $`F`$ takes integer values on differences of characters. Call this the number of unheard directions.

**Proposition (DERIVED).**

(a) The spectrum determines every flat bundle on $`S^3/\Gamma`$ if and only if $`\Gamma`$ is trivial, $`\lbrace \pm I \rbrace`$ or $`2I`$.

(b) The spectrum of $`\mathrm{ad}\,\rho`$ determines $`\mathrm{ad}\,\rho`$ for every flat unitary connection $`\rho`$, reducible or not and of any rank, if and only if $`\Gamma`$ is cyclic, $`D_n^*`$ with $`n`$ odd, $`2T`$ or $`2I`$.

| $`\Gamma`$ | classes | distinct traces | unheard directions | every adjoint determined |
|---|---|---|---|---|
| $`\mathbb{Z}_n`$ | $`n`$ | $`\lfloor n/2 \rfloor + 1`$ | $`\lfloor (n-1)/2 \rfloor`$ | yes |
| $`D_n^*`$, $`n`$ odd | $`n + 3`$ | $`n + 2`$ | 1 | yes |
| $`D_n^*`$, $`n`$ even | $`n + 3`$ | $`n + 1`$ | 2 | no |
| $`2T`$ | 7 | 5 | 2 | yes |
| $`2O`$ | 8 | 7 | 1 | no |
| $`2I`$ | 9 | 9 | 0 | yes |

*Proof.* (a) reads off the table: the count is zero only in the last row and for $`\mathbb{Z}_1`$ and $`\mathbb{Z}_2`$. For (b), $`\mathrm{ad}\,\rho`$ has a real character, which takes equal values at $`g`$ and $`g^{-1}`$. On $`\mathbb{Z}_n`$, on $`D_n^*`$ with $`n`$ odd and on $`2T`$, two elements of the same trace are conjugate up to inversion, so a real character is constant on each trace, and Theorem 1 determines it. For $`2I`$ use (a). On the other two rows adjoints can fail to be determined:
- *Binary dihedral, $`n`$ even.* The characters $`\varepsilon_\pm`$ with $`a \mapsto -1`$, $`b \mapsto \pm 1`$ differ only on the two classes off $`\langle a \rangle`$, which have trace zero and equal size, and they differ there by opposite signs. So $`\mathbf{1} \oplus 2\varepsilon_+`$ and $`\mathbf{1} \oplus 2\varepsilon_-`$, both in SU(3), have the distinct adjoints $`4 \cdot \mathbf{1} \oplus 4\varepsilon_\pm`$ with the same spectrum. An isometry of $`X`$ exchanges these two.
- *Binary octahedral.* The third example below. $`\square`$

Three examples (DERIVED; H5). In each, no isometry relates the two bundles, since one is a sum of irreducible pieces of different ranks from the other's.

1. *The smallest group on which an irreducible bundle and a reducible one share a spectrum* is $`D_4^*`$, of order 16. There the rank-2 bundle $`\tau_2`$ is isospectral to $`\varepsilon_D \oplus \varepsilon_-`$, a sum of two flat line bundles. On smaller groups the unheard directions involve only characters of rank 1.
2. *The binary octahedral space.* On $`S^3/2O`$ there is one unheard direction. Let $`\sigma_3`$ be the lift of the standard 3-dimensional representation of $`S_4 = 2O/\lbrace \pm I \rbrace`$, and $`\varepsilon`$ the sign character. The direction is $`\sigma_3 - \varepsilon - \sigma_2`$. So two flat bundles on $`S^3/2O`$ have the same spectrum exactly when one is obtained from the other by trading copies of $`\sigma_3`$ for copies of $`\varepsilon \oplus \sigma_2`$. That sum is $`\mathrm{ad}\,\sigma_2`$. So the irreducible bundle $`\sigma_3`$ and the reducible bundle $`\mathrm{ad}\,\sigma_2`$ are isospectral, with gap $`16/R^2`$. Their determinants are $`\varepsilon`$ and $`\mathbf{1}`$, so the spectrum doesn't determine whether a flat real bundle is orientable.
   - The direction has a simple source. Let $`A \subset 2O`$ be generated by the square of an element of order 8, and $`B`$ by an element of order 4 that is not such a square. The two are conjugate in SU(2) but not in $`2O`$. So $`S^3/A`$ and $`S^3/B`$ are isometric, and the bundles on $`S^3/2O`$ induced from their trivial representations have the same spectrum. Their difference is $`\mathrm{Ind}_B \mathbf{1} - \mathrm{Ind}_A \mathbf{1} = \sigma_3 - \varepsilon - \sigma_2`$ (H5). An equation of [Dow09] already implies this relation between spectra (§ VII).
3. *A pair of flat SU(9) connections,* also on $`S^3/2O`$. With $`\sigma_3 \otimes \varepsilon = \mathrm{Sym}^2 Q`$, the connections $`3\,\mathrm{Sym}^2 Q`$ and $`2 \cdot \mathbf{1} \oplus 2\sigma_2 \oplus \mathrm{Sym}^2 Q`$ have adjoint characters differing by $`4(\sigma_3 - \varepsilon - \sigma_2)`$, so their adjoints are distinct and isospectral. An exhaustive search over flat U($`N`$) connections on $`S^3/2O`$ finds no such pair for $`N \le 8`$.

Part (a) singles out $`2I`$ among the nonabelian groups. This page doesn't offer that as a selection principle: it says what a spectrum determines, not why a space should be determined by one. The physical selection of $`2I`$ stays where [The Flat Twist and the Selection of 2I](flat-twist-selection.md#x-what-stays-open) leaves it, OPEN.

## VI. The gap for every SU(N)

**Theorem 3 (DERIVED).** Let $`\rho`$ be an irreducible flat unitary connection on $`X`$ of rank $`N \ge 2`$. The multiplicity of $`4/R^2`$ in the coexact spectrum of $`\mathrm{ad}\,\rho`$ is the number of McKay neighbours of $`\rho`$, less one. So the adjoint coexact gap is $`4/R^2`$ unless $`\rho`$ is an end node of the affine diagram, and then it is larger.

*Proof.* $`\Gamma`$ is nonabelian, so its diagram is affine $`D`$ or $`E`$, with no multiple edges. Since $`V_1 \otimes V_1 = \mathbf{1} \oplus V_2`$ and $`V_1`$ is self-dual,

```math
\dim \mathrm{Hom}_\Gamma(V_2, \rho \otimes \rho^*) = \dim \mathrm{End}_\Gamma(V_1 \otimes \rho) - \dim \mathrm{End}_\Gamma(\rho) = \#\lbrace \text{neighbours of } \rho \rbrace - 1.
```

The trivial summand of $`\rho \otimes \rho^*`$ contributes nothing to the left side, since $`V_2`$ restricted to $`\Gamma`$ has no invariant vector: $`\dim \mathrm{Hom}_\Gamma(V_2, \mathbf{1}) = \dim \mathrm{End}_\Gamma(V_1) - 1 = 0`$. So the left side is $`F_{\mathrm{ad}\,\rho}(2)`$. By Schur $`F_{\mathrm{ad}\,\rho}(0) = 0`$, and $`\mu(2) = F(2) + 3F(0)`$. $`\square`$

The end nodes of affine $`D`$ and $`E_6`$ all have rank 1. Affine $`E_7`$ has one end node of higher rank, and affine $`E_8`$ has two. Their adjoints, with the McKay distance of each constituent, are:

| $`\Gamma`$ | $`\rho`$ | rank | $`\det \rho`$ | $`\mathrm{ad}\,\rho`$ | gap |
|---|---|---|---|---|---|
| $`2O`$ | $`\sigma_2`$ | 2 | $`\varepsilon`$ | $`\varepsilon`$ (6) $`\oplus`$ $`\sigma_2`$ (4) | $`16/R^2`$ |
| $`2I`$ | $`Q'`$ | 2 | 1 | $`\mathrm{Sym}^2 Q'`$ (6) | $`36/R^2`$ |
| $`2I`$ | $`\mathrm{Sym}^2 Q'`$ | 3 | 1 | $`\mathrm{Sym}^2 Q'`$ (6) $`\oplus`$ $`\mathbf{5}`$ (4) | $`16/R^2`$ |

**Corollary (DERIVED).** Over all finite $`\Gamma \subset \mathrm{SU}(2)`$ and all $`N \ge 2`$, every flat SU($`N`$) connection on $`S^3/\Gamma`$ has adjoint coexact gap $`4/R^2`$, except two, up to gauge equivalence, on $`S^3/2I`$: $`Q'`$ in SU(2), with gap $`36/R^2`$, and $`\mathrm{Sym}^2 Q'`$ in SU(3), with gap $`16/R^2`$.

*Proof.* If $`\rho`$ is reducible, its commutant has dimension at least 2, so $`\mathrm{ad}\,\rho`$ has a trivial constituent, which enters at level 2. If $`\rho`$ is irreducible, use Theorem 3 and the table; $`\sigma_2`$ is excluded by its determinant. Twisting doesn't bring it back: $`\det(\sigma_2 \otimes \chi) = \chi^2 \varepsilon = \varepsilon`$, since the characters of $`2O`$ are $`\mathbf{1}`$ and $`\varepsilon`$. $`\square`$

This is why Theorem 1.1 has one exception. Among all the affine diagrams, $`Q'`$ is the only end node of rank 2 with determinant one.

Two remarks (DERIVED):

- *The full 1-form gap.* For irreducible $`\rho`$ the coexact gap is also the gap of the full adjoint 1-form Laplacian, as in the paper. All constituents of $`\mathrm{ad}\,\rho`$ lie at even distance $`d \ge 2`$, so the exact 1-forms start at $`d(d+2)/R^2 > d^2/R^2`$. For reducible $`\rho`$ it need not be. The adjoint of $`Q \oplus \mathbf{1}`$ in SU(3) contains $`Q`$, whose functions start at $`3/R^2`$.
- *The three vacua's SU(3) sectors.* The connection $`\mathrm{Sym}^2 Q'`$ is the $`R_4`$ sector of [The Three Vacua at One Loop](three-vacua-one-loop.md#viii-prior-work-and-search-report), § VIII, with adjoint $`R_4 \oplus R_7`$. The corollary changes no value there. It is a statement about a Laplacian at a flat connection, and it carries no reading in terms of the strong force.

## VII. Literature

The search ran on 2026-12-26, over the web and arXiv, for the statements of Theorems 1 to 3 and the Proposition. The full statements were not located. Four special cases have known sources: a criterion equivalent to Theorem 1's for functions and line bundles on $`S^3/\mathbb{Z}_n`$, the $`E_8`$ pair of § IV, the octahedral pair of § V, and the number in Theorem 3 when $`\rho`$ is trivial on $`-I`$. What is near the results:

- **Spectra through the character.** [Dow09] works on these same spaces and notes that spectral quantities of a flat bundle depend only on the character of its twist. He relates them across subgroups by induction. His equation (10) implies the octahedral pair of § V, although he doesn't state it. With his $`3', 1', 2`$ for $`\sigma_3, \varepsilon, \sigma_2`$, it gives $`S(\sigma_3) - S(\varepsilon) - S(\sigma_2) = 2\,S(2; T) - S(2; R)`$ for any additive spectral quantity $`S`$, where the right side refers to twisted lens spaces of orders 8 and 4. That side is zero: $`2\,S(2; T)`$ is the quantity for the character of $`A`$ that takes a generator to $`-1`$, $`S(2; R)`$ is the same for $`B`$, and $`A`$ and $`B`$ are conjugate in SU(2). No converse was found there.
- **Converses for space forms.** [LMR15] prove that for spherical space forms equal $`p`$-spectra imply representation equivalence of the groups for the corresponding type, and credit [Pes96] with a result of this kind when the eigenspaces are irreducible. Their twists are by representations of the isotropy group O($`n`$), so the bundles are homogeneous and not flat, and they compare two groups, not two twists of one group. The step from (1) to (4) in Theorem 1 is of the same kind.
- **Isospectral flat bundles on one space.** The phenomenon is known. On surfaces, by the account in [RR13], [Kuw90] gives inequivalent flat line bundles over one compact Riemann surface with the same spectrum. On lens spaces, Example 4.10 of [Lau16] gives, for every odd $`q`$, two characters of one cyclic group of order $`q`$ whose flat line bundles have the same function spectrum. That group acts with weights $`(1, 2)`$. For $`q \ge 5`$ it is not conjugate into SU(2), so its quotients are not among this page's spaces. His Theorem 4.2 decides, by counting lattice points, when two flat line bundles over cyclic quotients of $`S^3`$ have the same function spectrum, and that covers $`S^3/\mathbb{Z}_n`$. [CP23] show that, under a condition on homology, finitely many twisted Laplacians decide when two Riemannian coverings are equivalent. Nothing was found there, in the parts read, on whether the spectrum of one twist on one manifold fixes the twist.
- **Eta invariants.** [Gil84] shows that eta invariants detect the flat K-theory of odd-dimensional spherical space forms. That uses pairings with many bundles, not the spectrum of one.
- **Twisted Dirac operators.** [Cis01] gives their spectra on these spaces for any twist $`\alpha`$, by the pairing of $`\chi_\alpha`$ with $`\chi_m`$ that defines $`F`$ here. This is by the account in [CMT14], § 2.1.
- **Zeta functions on these spaces.** [MMPR26] treat the untwisted case for finite $`\Gamma \subset \mathrm{SO}(4)`$ acting freely, by character sums of the same kind.
- **Cospectral vertices.** The affine $`E_8`$ pair is Schwenk's ([Sch73], [WY26]; § IV). The reading in terms of flat connections was not located.
- **The McKay graph.** The relation between $`V_1 \otimes \rho`$ and the neighbours of $`\rho`$ is McKay's definition [McK80], and Theorem 3 needs nothing more. When $`\rho`$ is trivial on $`-I`$, the number in Theorem 3 is also the number of loops at $`\rho`$ in the McKay quiver of the image of $`\Gamma`$ in SO(3), whose arrows are counted by $`V_2`$. [NS17], § 3, draws these quivers. In its pictures the only vertices of rank at least 2 without a loop are $`\sigma_2`$ for the octahedral group and $`\mathrm{Sym}^2 Q'`$ for the icosahedral group, which are two of the three rows of § VI's table. The count by neighbours in the affine diagram, and the reading as a multiplicity or a gap, were not located.
- **Flat SU(3) connections.** [BHK05] compute the integer valued SU(3) Casson invariant of Brieskorn spheres, through the cohomology and spectral flow of such connections. No eigenvalue of a twisted Laplacian was found in the parts read.

## VIII. What stays open

1. Space forms that are not homogeneous, $`S^3/\Gamma`$ with $`\Gamma \subset \mathrm{SO}(4)`$ acting on both sides. There the multiplicities pair two traces, and none of the arguments above applies as it stands. What the spectrum determines there is open, but Theorem 1 itself fails (DERIVED; H9).
   - *The example.* Take Lauret's pair ([Lau16], Example 4.10). The cyclic group of odd order $`q`$ acts on $`\mathbb{C}^2`$ with weights $`(1, 2)`$, and the two flat line bundles are those of the characters $`\chi_1`$ and $`\chi_2`$ that send the generator to $`e^{2\pi i/q}`$ and to its square. Their function spectra are the same.
   - *For $`q \ge 7`$ the coexact spectra differ.* The two halves of coexact level 2 carry the characters $`0, \pm 1`$ and $`0, \pm 3`$ modulo $`q`$. So $`4/R^2`$ has multiplicity 1 for $`\chi_1`$ and 0 for $`\chi_2`$.
   - *For $`q = 5`$ the coexact spectra agree and the curl spectra don't.* The map $`(z_1, z_2) \mapsto (z_2, \bar z_1)`$ descends to an isometry that reverses orientation and exchanges the two bundles, up to complex conjugation. So the curl signs are opposite, and at level 2 the one nonzero multiplicity sits on opposite signs.
2. Homogeneous metrics other than the round one, with a flat twist. [HL26] treat the untwisted case, for every left-invariant metric on SU(2) and SO(3).
3. Reducible connections on $`S^3/2O`$ and $`S^3/D_n^*`$ with $`n`$ even: a classification of the pairs of distinct, isospectral adjoints that no isometry relates.

## References

- **[BHK05]** H. U. Boden, C. M. Herald and P. A. Kirk, "The integer valued SU(3) Casson invariant for Brieskorn spheres", *J. Differential Geom.* **71** (2005) 23–83, doi:[10.4310/jdg/1143644312](https://doi.org/10.4310/jdg/1143644312), arXiv:[math/0311173](https://arxiv.org/abs/math/0311173). Read in part, in the arXiv version: the introduction, § 2 and § 3.
- **[Cis01]** J. L. Cisneros-Molina, "The $`\eta`$-invariant of twisted Dirac operators of $`S^3/\Gamma`$", *Geom. Dedicata* **84** (2001) 207–228, doi:[10.1023/A:1010327117086](https://doi.org/10.1023/A:1010327117086). Not read; cited through [CMT14].
- **[CMT14]** B. Ćaćić, M. Marcolli and K. Teh, "Coupling of gravity to matter, spectral action and cosmic topology", *J. Noncommut. Geom.* **8** (2014) 473–504, doi:[10.4171/JNCG/162](https://doi.org/10.4171/JNCG/162), arXiv:[1106.5473](https://arxiv.org/abs/1106.5473). Read in part, in the arXiv version: § 1.5 and § 2.1.
- **[CP23]** G. Cornelissen and N. Peyerimhoff, *Twisted Isospectrality, Homological Wideness, and Isometry: A Sample of Algebraic Methods in Isospectrality*, SpringerBriefs in Mathematics (2023), doi:[10.1007/978-3-031-27704-7](https://doi.org/10.1007/978-3-031-27704-7), arXiv:[2107.00253](https://arxiv.org/abs/2107.00253). Read in part, in the arXiv version: the introduction and § 1 to § 5.2.
- **[CV25]** M. Capoferri and D. Vassiliev, "A microlocal pathway to spectral asymmetry: curl and the eta invariant", arXiv:[2502.18307](https://arxiv.org/abs/2502.18307) (2025). Not read for this page; cited as the paper cites it.
- **[Dow09]** J. S. Dowker, "Group theory aspects of spectral problems on spherical factors", arXiv:[0907.1309](https://arxiv.org/abs/0907.1309) (2009). Read whole.
- **[Gil84]** P. B. Gilkey, "The eta invariant and the K-theory of odd dimensional spherical space forms", *Invent. Math.* **76** (1984) 421–453, doi:[10.1007/BF01388468](https://doi.org/10.1007/BF01388468). Not read; search extract only.
- **[HL26]** J. Henkel and E. A. Lauret, "Hodge Laplacian on 1-forms of homogeneous 3-spheres", arXiv:[2605.05406](https://arxiv.org/abs/2605.05406) (2026). Read whole.
- **[Kuw90]** R. Kuwabara, "Isospectral connections on line bundles", *Math. Z.* **204** (1990) 465–473, doi:[10.1007/BF02570886](https://doi.org/10.1007/BF02570886). Not read; cited through [RR13].
- **[Lau16]** E. A. Lauret, "Spectra of orbifolds with cyclic fundamental groups", *Ann. Global Anal. Geom.* **50** (2016) 1–28, doi:[10.1007/s10455-016-9498-0](https://doi.org/10.1007/s10455-016-9498-0), arXiv:[1510.05948](https://arxiv.org/abs/1510.05948). Read in part, in the arXiv version: § 1.3, § 3.4 through Proposition 3.7, and § 4.1 through Remark 4.11.
- **[LMR15]** E. A. Lauret, R. J. Miatello and J. P. Rossetti, "Representation equivalence and $`p`$-spectrum of constant curvature space forms", *J. Geom. Anal.* **25** (2015) 564–591, doi:[10.1007/s12220-013-9439-0](https://doi.org/10.1007/s12220-013-9439-0), arXiv:[1209.4916](https://arxiv.org/abs/1209.4916). Read in part, in the arXiv version: the introduction, § 2 and § 3.
- **[McK80]** J. McKay, "Graphs, singularities, and finite groups", *Proc. Sympos. Pure Math.* **37** (1980) 183–186, doi:[10.1090/pspum/037/604577](https://doi.org/10.1090/pspum/037/604577). Cited as the paper cites it.
- **[MMPR26]** V. Martin, A. Merino, R. Poddar and S. Roby, "Representation theory and massive spectral zeta functions on spherical space forms", arXiv:[2611.05490](https://arxiv.org/abs/2611.05490) (2026). Read in part: § 1 to § 4, and § 5 to Proposition 5.4.
- **[NS17]** Á. Nolla de Celis and Y. Sekiya, "Flops and mutations for crepant resolutions of polyhedral singularities", *Asian J. Math.* **21** (2017) 1–46, doi:[10.4310/AJM.2017.v21.n1.a1](https://doi.org/10.4310/AJM.2017.v21.n1.a1), arXiv:[1108.2352](https://arxiv.org/abs/1108.2352). Read in part, in the arXiv version: the definition of the quiver in § 3 and the pictures of § 3.2 to § 3.6.
- **[Pes96]** H. Pesce, "Représentations relativement équivalentes et variétés riemanniennes isospectrales", *Comment. Math. Helv.* **71** (1996) 243–268, doi:[10.1007/BF02566419](https://doi.org/10.1007/BF02566419). Not read; cited through [LMR15].
- **[RR13]** S. Srinivas Rau and G. Sudhaamsh Mohan Reddy, "Isospectral flat connexions", *Bol. Soc. Paran. Mat.* **31** (2013) 279–281, doi:[10.5269/bspm.v31i2.16758](https://doi.org/10.5269/bspm.v31i2.16758). Read whole. Only its account of [Kuw90] is used here, not its Proposition 1.1 for rank $`n`$.
- **[Sch73]** A. J. Schwenk, "Almost all trees are cospectral", in *New Directions in the Theory of Graphs*, F. Harary (ed.), Academic Press (1973) 275–307. Not read; cited through [WY26].
- **[WY26]** C. Wang and K. Yeats, "Limbs and cospectral vertices in trees", *J. Comb.* **17** (2026) 35–65, doi:[10.4310/JOC.260210025157](https://doi.org/10.4310/JOC.260210025157), arXiv:[1811.12344](https://arxiv.org/abs/1811.12344). Read in part, in the arXiv version: § 1 to § 1.1, and the opening of § 7 with Figure 1.

## Files

In [`scripts/flat-connection-spectra/`](scripts/flat-connection-spectra/), with the SHA-256 of every other file in `SHA256SUMS`:
- `flat_connection_spectra.py`: the checks H1 to H9. It generates every group from explicit unit quaternions and finds its characters from the class algebra, with no diagram or character table imported.
  - H1: the inputs, on cyclic groups of order up to 24, $`D_n^*`$ for $`n \le 24`$, $`2T`$, $`2O`$ and $`2I`$.
  - H2: the curl's eigenvalues and signs.
  - H3: Theorem 1 and the finite cutoffs, as exact ranks.
  - H4: the Proposition's counts.
  - H5: the three examples of § V, the first two from explicit matrices, the induced bundles behind the second, and the search below $`N = 9`$.
  - H6: Theorem 2 on all 2,073 pairs of irreducible representations of rank at least 2 on these groups, the diagram automorphisms, and every tree with at most nine vertices.
  - H7: the binary dihedral family in integer arithmetic for $`n \le 200`$, and § IV's table.
  - H8: Theorem 3 on all 294 such representations, the determinants, and the corollary's two exceptions.
  - H9: § VIII's two-sided example, in integer arithmetic for odd $`q`$ from 3 to 41 and levels to 40.
- `flat_connection_spectra.out` and `flat_connection_spectra_arms.out`: the outputs. Each of the twelve planted defects (`--arms`) turns the check it names red.

It needs numpy. The checks run in under ten seconds, and with the planted defects in about half a minute, on four cores. The outputs were produced with Python 3.13.13 and numpy 2.5.0.

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
