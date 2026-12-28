<a id="top"></a>
| **[`<back`](/files/framework/files/bedrock/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# 🔔 Flat Bundles

<img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/flat_bundles.png?raw=true" width="100%" alt="Flat Bundles">

When does the spectrum of the Laplacian determine a flat unitary bundle over a spherical space form? We show that it determines every such bundle if and only if the space is a sphere, a real projective space, or a quotient by an action of the binary icosahedral group in which the two irreducible representations of rank two of this group occur unequally often. Over every other spherical space form, two different flat bundles share the spectrum of every natural operator on tensor fields. In dimension three we also treat the Dirac operator, and show that irreducible flat connections on a homogeneous quotient with the same adjoint spectrum have isomorphic adjoint bundles, which settles a question from [an earlier paper](coexact-gap.md).

---

## 1. Introduction

A *flat unitary bundle* $`E`$ over a closed Riemannian manifold $`X`$ is a Hermitian vector bundle with a flat connection that preserves the metric. The connection turns the Laplacian on functions into an operator on the sections of $`E`$. The spectrum of this operator, counted with multiplicities, is the *function spectrum* of $`E`$. Does it determine $`E`$? In general it does not: Kuwabara constructed different flat connections with the same spectrum on one line bundle over a closed surface [Kuwabara, §3], and Rau and Reddy on bundles of higher rank [RR].

We answer the question for spherical space forms $`X=S^d/\Gamma`$ with $`d\ge2`$. Over these a flat unitary bundle is a unitary representation of the finite group $`\Gamma`$, and the multiplicities are averages of characters over $`\Gamma`$. So the question is one about the characters of $`\Gamma`$. We ask it for the function spectrum, and also for the spectra of all *natural operators*, which §2 defines. The Laplacians on functions, differential forms and symmetric tensors are among them, and Dirac operators on spinors are not.

Let $`2I\subset\mathrm{SU}(2)`$ be the binary icosahedral group, of order $`120`$: the preimage of the rotation group of the icosahedron. It has two irreducible representations of rank two, the inclusion $`Q`$ and its Galois conjugate $`Q'`$.

> **Theorem 1.1.** Let $`X=S^d/\Gamma`$ be a spherical space form with $`d\ge2`$. The following are equivalent:
>
> **(i)** two flat unitary bundles over $`X`$ with the same function spectrum are isomorphic;
>
> **(ii)** two flat unitary bundles over $`X`$ with the same spectrum for every natural operator are isomorphic;
>
> **(iii)** two elements of $`\Gamma`$ that are conjugate in $`\mathrm O(d+1)`$ are conjugate in $`\Gamma`$;
>
> **(iv)** $`X`$ is $`S^d`$, $`ℝℙ^d`$, or a quotient $`S^d/2I`$ other than $`S^{8a-1}/2I`$ with $`2I`$ acting by $`a`$ copies of $`Q\oplus Q'`$.
>
> When these conditions fail, there are two flat unitary bundles over $`X`$ with the same spectrum for every natural operator that no isometry of $`X`$, with or without complex conjugation, takes to one another.

Condition (iii) says where the obstruction lies. A natural operator sees an element of $`\Gamma`$ only through its class in $`\mathrm O(d+1)`$, while a flat bundle depends on the classes in $`\Gamma`$. When two elements are conjugate in $`\mathrm O(d+1)`$ but not in $`\Gamma`$, there is a flat line bundle on a lens space that covers $`X`$ in two different ways, and its two push-forwards to $`X`$ are not isomorphic but have the same spectrum for every natural operator. An isometry or complex conjugation may still exchange them. So for the last sentence of the theorem we remove their common constituents, which leaves bundles $`B`$ and $`B'`$, and compare $`B\oplus B`$ with $`B\oplus B'`$. Counted without multiplicity, $`B\oplus B'`$ has more irreducible constituents than $`B\oplus B`$, and isometries and complex conjugation preserve this number.

Condition (iii) is strong. It makes every element of $`\Gamma`$ conjugate to its inverse, and in the end it leaves only the trivial group, $`\lbrace\pm1\rbrace`$ and perfect groups. The only nontrivial perfect group that acts freely on a sphere by isometries is $`2I`$, which is why (iv) names no other group. The actions with equally many copies of $`Q`$ and $`Q'`$ drop out, because there an element of order $`10`$ and its cube have the same eigenvalues and are not conjugate in $`2I`$, see Figure 2.

We say that $`X`$ *hears every flat bundle* when (i) holds. In dimension three the spaces that do are $`S^3`$, $`ℝℙ^3`$ and $`S^3/2I`$, the Poincaré homology sphere. Figure 3 shows them among the quotients by finite subgroups of $`\mathrm{SU}(2)`$. For comparison, the untwisted function spectrum determines every spherical three-manifold up to isometry among all of them [Ikeda, Theorem I]. In higher dimensions it need not determine even the fundamental group [CL26].

The second theorem is about three-manifolds. Let $`\Gamma\subset\mathrm{SU}(2)`$ act on $`S^3`$ by left translation. We call $`S^3/\Gamma`$ a *homogeneous quotient*. We identify a flat unitary connection on $`S^3/\Gamma`$ with its holonomy representation $`\rho\colon\Gamma\to\mathrm U(N)`$. Its *adjoint bundle* is the flat bundle of trace-free skew-Hermitian endomorphisms of the bundle of $`\rho`$. The *coexact spectrum* is that of the Hodge Laplacian on coexact one-forms, and the *signed curl spectrum* is that of $`\ast\mathrm d`$ on the same forms, both with coefficients in the flat bundle. The paper [Shatto] computes the lowest eigenvalue in the coexact spectrum of the adjoint bundle of an irreducible flat $`\mathrm{SU}(2)`$ connection, and asks whether the whole spectrum separates connections with different adjoint bundles.

> **Theorem 1.2.** Let $`\Gamma\subset\mathrm{SU}(2)`$ be finite, and let $`\rho`$ and $`\rho'`$ be irreducible flat unitary connections on $`S^3/\Gamma`$. Their adjoint bundles have the same coexact spectrum if and only if the adjoint bundles are isomorphic. For $`\mathrm{SU}(2)`$ connections this holds if and only if $`\rho'\cong\rho\otimes\chi`$ for a character $`\chi\colon\Gamma\to\lbrace\pm1\rbrace`$. The same is true with the function spectrum, or with the signed curl spectrum, in place of the coexact spectrum.

So the coexact spectrum of the adjoint bundle separates irreducible connections with different adjoint bundles, which answers the question of [Shatto]. This covers the binary dihedral groups, which that paper names as the first test.

In §6 we turn to spinors in dimension three. The Dirac operators of all spin structures determine every flat unitary bundle over $`S^3`$, $`ℝℙ^3`$ and $`S^3/2I`$. They also do so over the quotient by the binary octahedral group and over the quotients by the binary dihedral groups of order divisible by $`8`$, and over no other spherical three-manifold (Proposition 6.1).

In §7 we return to the lowest eigenvalue. On a homogeneous quotient of curvature $`1/R^2`$, the coexact spectrum of the adjoint bundle of a flat $`\mathrm{SU}(N)`$ connection with $`N\ge2`$ begins at $`4/R^2`$, with two exceptions up to gauge equivalence, both on $`S^3/2I`$ (Proposition 7.1).

Theorem 1.1 is about operators that commute with all of $`\mathrm O(d+1)`$. In §8 we add those that use the orientation, such as the curl. When $`d\equiv3\pmod4`$ the list in Theorem 1.1 stays the same, and for every $`d\equiv1\pmod4`$ with $`d\ge5`$ it grows (Proposition 8.1).

### Related work

Pesce [Pesce95, Pesce96] and Lauret, Miatello and Rossetti [LMR15] pass from the spectra of space forms to their groups. If two quotients of $`S^d`$ have the same spectrum for every natural operator, then their groups have equally many elements in each conjugacy class of $`\mathrm O(d+1)`$ [Pesce95], see [LMR16, §2]. These papers compare the quotients by two groups, without a flat twist. Lauret [Lauret, Example 4.10] finds different flat line bundles with the same function spectrum over one lens space. Gilkey [Gilkey, Theorem 3.6] shows that eta invariants with coefficients in flat bundles detect the class of a flat bundle in the reduced $`K`$-theory of a spherical space form of odd dimension. That class is coarser than the flat bundle itself. Sunada [Sunada85] obtains isospectral manifolds from two subgroups of a finite group whose trivial representations induce the same representation. That a flat bundle on a covering has the spectrum of the induced bundle on the base goes back to Ray and Singer, and Dowker notes it for every natural operator [Dowker, §2]. For functions it is [CP, Lemma 3.8.1], which credits it to Sunada [Sunada87, Lemma 1]. On homogeneous quotients of $`S^3`$, Dowker [Dowker] and Dowker and Chang [DC] use it to reduce spectral quantities for every flat twist to those of lens spaces. For the binary octahedral group $`2O`$, the second example of §3.2 follows from [Dowker, equation (10)] and a relation between two of its lens space terms, although it is not stated there.

In negative curvature the answer is different: over a closed negatively curved manifold of dimension at least three with simple length spectrum, the spectrum of the connection Laplacian determines every orthogonal connection on an oriented Euclidean bundle of low enough rank [CL25, Theorem 1.1]. For $`\Gamma\subset\mathrm{SU}(2)`$ the equivalence of (iii) and (iv) was observed by McKay, in the language of affine Dynkin diagrams (§5.5). Beyond that we did not find Theorem 1.1 in the literature.

### Contents

Sections 2 to 4 are about all dimensions: what a natural operator can hear, two bundles that it cannot tell apart, and the proof of Theorem 1.1. Sections 5 to 7 are about dimension three: what the trace of a group element decides, with Theorem 1.2, what spin structures add to it, and the lowest eigenvalue. Section 8 lets the operators use the orientation, and Section 9 lists open questions.

---

## 2. Setting

### 2.1 The space

Let $`S^d`$ be the unit sphere in $`ℝ^{d+1}`$, with $`d\ge2`$, and let $`\Gamma\subset\mathrm O(d+1)`$ be a finite group that acts freely on it. This means that no element of $`\Gamma`$ but $`1`$ has the eigenvalue $`1`$. The quotient $`X=S^d/\Gamma`$ is a spherical space form, and every spherical space form of curvature one arises this way [Wolf]. For $`\gamma\in\mathrm O(d+1)`$ put

```math
p_\gamma(z)=\det(1-z\gamma).
```

The polynomial $`p_\gamma`$ gives the eigenvalues of $`\gamma`$ with their multiplicities. So two elements of $`\mathrm O(d+1)`$ are conjugate there exactly when they have the same $`p`$. For a conjugacy class $`C`$ of $`\Gamma`$ we write $`p_C`$ for the polynomial of its elements.

### 2.2 Flat bundles

A unitary representation $`\tau\colon\Gamma\to\mathrm U(N)`$, with character $`\chi_\tau`$, gives a flat bundle $`E_\tau`$ over $`X`$. Its sections are the maps $`s\colon S^d\to ℂ^N`$ with $`s(\gamma x)=\tau(\gamma)s(x)`$ for all $`\gamma\in\Gamma`$. Since $`S^d`$ is simply connected, every flat unitary bundle over $`X`$ arises this way, and $`E_\tau\cong E_{\tau'}`$ exactly when $`\tau\cong\tau'`$. Throughout, *isomorphic* means isomorphic as flat bundles, by a parallel isomorphism. A flat bundle is irreducible when its representation is.

### 2.3 Natural operators

Let $`W`$ be a Hermitian vector bundle over $`S^d`$ on which $`\mathrm O(d+1)`$ acts, and let $`H`$ be a closed $`\mathrm O(d+1)`$-invariant subspace of its square-integrable sections. A *natural operator* is a self-adjoint operator $`D`$ on $`H`$ that commutes with $`\mathrm O(d+1)`$ and has discrete spectrum with finite multiplicities. Twisted by $`E_\tau`$, it acts on the $`\Gamma`$-invariants of $`H\otimes ℂ^N`$. When $`D`$ is a differential operator, this is the operator on $`X`$ with coefficients in $`E_\tau`$, acting on the sections that correspond to these invariants. The Laplacians on functions, on differential forms and on symmetric tensors are examples.

Pesce [Pesce96, Appendix] takes elliptic differential operators on all sections of $`W`$. For odd $`d`$ that excludes $`\ast\mathrm d`$ on differential forms of degree $`(d-1)/2`$, whose kernel is infinite-dimensional. On the coclosed forms of this degree $`\ast\mathrm d`$ has finite multiplicities, and §8 treats it, with $`\mathrm{SO}(d+1)`$ in place of $`\mathrm O(d+1)`$ because it uses the orientation.

A bundle $`W`$ is given by the representation of the stabilizer $`\mathrm O(d)`$ on a fibre. Every irreducible representation of $`\mathrm O(d)`$ occurs in a tensor power of $`ℂ^d`$, so $`W`$ is always a bundle of tensors. Spinors are not among them. Section 6 treats them in dimension three.

> **Lemma 2.1.** Let $`\lambda`$ be an eigenvalue of a natural operator $`D`$ on $`S^d`$, and let $`\chi_\lambda`$ be the character of $`\mathrm O(d+1)`$ on its eigenspace $`H_\lambda`$. The multiplicity of $`\lambda`$ on $`E_\tau`$, that is, for $`D`$ twisted by $`E_\tau`$, is
>
> ```math
> \frac1{\lvert\Gamma\rvert}\sum_{\gamma\in\Gamma}\chi_\lambda(\gamma)\,\chi_\tau(\gamma).
> ```
>
> For the Laplacian on functions, let $`m_\ell(\tau)`$ be the multiplicity on $`E_\tau`$ of the eigenvalue $`\ell(\ell+d-1)`$, where $`\ell=0,1,2,\ldots`$. Then
>
> ```math
> \sum_{\ell\ge0}m_\ell(\tau)\,z^\ell
> =\frac1{\lvert\Gamma\rvert}\sum_{\gamma\in\Gamma}\chi_\tau(\gamma)\,
> \frac{1-z^2}{p_\gamma(z)}.
> ```

*Proof.* The operator acts on the first factor of $`H\otimes ℂ^N`$, so the eigenspace of $`\lambda`$ in the twisted problem is $`(H_\lambda\otimes ℂ^N)^\Gamma`$. The dimension of the invariants is the average of the character over $`\Gamma`$, which is the first formula. For functions, the eigenspace of $`\ell(\ell+d-1)`$ consists of the harmonic homogeneous polynomials of degree $`\ell`$. The character of $`\gamma`$ on all homogeneous polynomials of degree $`\ell`$ is the coefficient of $`z^\ell`$ in $`1/p_\gamma(z)`$. These polynomials are the sum of the harmonic ones and of $`\lvert x\rvert^2`$ times the homogeneous polynomials of degree $`\ell-2`$. So the character of $`\gamma`$ on the harmonic ones is the coefficient of $`z^\ell`$ in $`(1-z^2)/p_\gamma(z)`$, and the second formula follows from the first. $`\square`$

Without the twist, the second formula is Ikeda's [Ikeda, Theorem 2.2]. In the first formula, $`\chi_\lambda(\gamma)`$ depends only on $`p_\gamma`$. So no natural operator sees more of $`\tau`$ than the sums of $`\chi_\tau`$ over the elements of $`\Gamma`$ that share a polynomial $`p`$.

---

## 3. Two coverings

This section constructs pairs of flat bundles that no natural operator separates. The easiest pair is a flat line bundle $`L`$ over $`X`$ and its conjugate $`\bar L`$. An orthogonal matrix and its inverse have the same eigenvalues, so by Lemma 2.1 no natural operator tells $`L`$ from $`\bar L`$, and the two are isomorphic only when the character of $`L`$ takes its values in $`\lbrace\pm1\rbrace`$. An element and its inverse are one case of two elements of $`\Gamma`$ that are conjugate in $`\mathrm O(d+1)`$. Whenever two such elements lie in different classes of $`\Gamma`$, they give two different bundles that no natural operator separates.

### 3.1 The construction

Let $`g`$ and $`g'`$ be elements of $`\Gamma`$ that are conjugate in $`\mathrm O(d+1)`$ but not in $`\Gamma`$. An element of $`\mathrm O(d+1)`$ that conjugates $`g`$ to $`g'`$ gives an isometry of the lens spaces $`S^d/\langle g\rangle`$ and $`S^d/\langle g'\rangle`$. It matches the flat line bundles whose characters take the same value at $`g`$ and at $`g'`$. Both lens spaces cover $`X`$. This gives one line bundle on one lens space, and two coverings of $`X`$ along which to push it down, as in Figure 1(a). On representations, the push-forward is induction. That a flat bundle on a covering has the spectrum of its push-forward is known, see §1. Here the two coverings come from two elements that are not conjugate in $`\Gamma`$, and the result is two bundles over one space.

> **Lemma 3.1.** Let $`g`$ and $`g'`$ be elements of $`\Gamma`$ that are conjugate in $`\mathrm O(d+1)`$ but not in $`\Gamma`$, and let $`k`$ be their order. For $`s`$ modulo $`k`$ let $`\chi_s`$ be the character of $`\langle g\rangle`$ with $`\chi_s(g)=\mathrm e^{2\pi\mathrm i s/k}`$, and let $`\chi'_s`$ be the character of $`\langle g'\rangle`$ with $`\chi'_s(g')=\mathrm e^{2\pi\mathrm i s/k}`$. Let $`E_s`$ and $`E'_s`$ be the flat bundles over $`X`$ of the representations of $`\Gamma`$ induced from $`\chi_s`$ and $`\chi'_s`$.
>
> **(a)** For every $`s`$, the bundles $`E_s`$ and $`E'_s`$ have the same spectrum for every natural operator. For some $`s`$ they are not isomorphic.
>
> **(b)** There are two flat unitary bundles over $`X`$ with the same spectrum for every natural operator that no isometry of $`X`$, with or without complex conjugation, takes to one another.

*Proof.* (a) Let $`\lambda`$ be an eigenvalue of a natural operator. By Lemma 2.1 and Frobenius reciprocity, its multiplicity on $`E_s`$ is

```math
\dim\bigl(H_\lambda\otimes\mathrm{Ind}\,\chi_s\bigr)^\Gamma
=\dim\bigl(H_\lambda\otimes\chi_s\bigr)^{\langle g\rangle}
=\frac1k\sum_{j=0}^{k-1}\chi_\lambda(g^j)\,\mathrm e^{2\pi\mathrm i sj/k}.
```

An element of $`\mathrm O(d+1)`$ that conjugates $`g`$ to $`g'`$ conjugates $`g^j`$ to $`g'^j`$. So $`\chi_\lambda(g^j)=\chi_\lambda(g'^j)`$, and $`E'_s`$ gives the same number.

Now add the characters of the bundles $`E_s`$ with the weights $`\mathrm e^{-2\pi\mathrm i s/k}`$. The sum is induced from the function $`\sum_s\mathrm e^{-2\pi\mathrm i s/k}\chi_s`$ on $`\langle g\rangle`$, which is $`k`$ at $`g`$ and $`0`$ elsewhere. So it is positive on the conjugacy class of $`g`$ in $`\Gamma`$ and zero off that class. The same sum for the bundles $`E'_s`$ is positive on the class of $`g'`$ and zero off it. These are different classes, so the two sums differ, and $`E_s`$ and $`E'_s`$ are not isomorphic for at least one $`s`$.

(b) Take such an $`s`$ and remove the common constituents: $`E_s\cong A\oplus B`$ and $`E'_s\cong A\oplus B'`$, where no irreducible flat bundle is a constituent of both $`B`$ and $`B'`$. Since $`E_s`$ and $`E'_s`$ have the same rank, so do $`B`$ and $`B'`$, and neither is zero. Multiplicities add over direct sums. So $`B`$ and $`B'`$ have the same spectrum for every natural operator, and so do $`B\oplus B`$ and $`B\oplus B'`$. An isometry of $`X`$ lifts to an isometry of $`S^d`$ that normalizes $`\Gamma`$. So isometries of $`X`$ and complex conjugation permute the irreducible flat bundles over $`X`$, and they preserve the number of different irreducible constituents of a flat bundle. This number is larger for $`B\oplus B'`$ than for $`B\oplus B`$. $`\square`$

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/fb-coverings.png?raw=true" width="70%" alt="Left: the lens spaces of g and g' with their line bundles, matched by an isometry, each covering X; the two push-forwards are E_s and E'_s. Right: on the quotient by the binary octahedral group, E_0 and E'_0 as bars of length 12 with the common part A of rank 9, and what is left, B = sigma_3 and B' = epsilon plus sigma_2, shaded"></p>

**Figure 1.** Two coverings, two bundles. (a) An element of $`\mathrm O(d+1)`$ that conjugates $`g`$ to $`g'`$ gives an isometry of the two lens spaces that matches the two line bundles. The triangle does not commute, because that element is not in $`\Gamma`$. The push-forwards to $`X`$ are $`E_s`$ and $`E'_s`$. (b) The second example of §3.2, on $`S^3/2O`$ with $`s=0`$. The length of each box is the rank of the constituent, and the total rank is $`12`$. The shaded parts $`B`$ and $`B'`$ have the same spectrum for every natural operator.

### 3.2 Three examples of $`B`$ and $`B'`$

First, let $`\Gamma`$ be cyclic of order $`k\ge3`$ with generator $`g`$, and let $`g'=g^{-1}`$. Then $`E_s`$ is a flat line bundle $`L`$ and $`E'_s`$ is its conjugate $`\bar L`$. They are not isomorphic unless $`2s\equiv0`$ modulo $`k`$.

Second, let $`2O\subset\mathrm{SU}(2)`$ be the binary octahedral group, of order $`48`$. The quotient of $`2O`$ by $`\lbrace\pm1\rbrace`$ is $`S_4`$. Let $`\varepsilon`$, $`\sigma_2`$ and $`\sigma_3`$ be the lifts to $`2O`$ of the sign character, of the irreducible representation of rank two and of the standard representation of rank three of $`S_4`$. Take $`g`$ of order $`4`$ over a transposition, $`g'`$ of order $`4`$ over a product of two disjoint transpositions, and $`s=0`$. Both elements square to $`-1`$, so they are conjugate in $`\mathrm O(4)`$. They are not conjugate in $`2O`$, because their images in $`S_4`$ are not. The two induced representations are

```math
\mathbf 1\oplus\sigma_2\oplus2\sigma_3\oplus(\varepsilon\otimes\sigma_3)
\qquad\text{and}\qquad
\mathbf 1\oplus\varepsilon\oplus2\sigma_2\oplus\sigma_3\oplus(\varepsilon\otimes\sigma_3).
```

So $`B`$ and $`B'`$ are the bundles of $`\sigma_3`$ and $`\varepsilon\oplus\sigma_2`$ over $`S^3/2O`$, see Figure 1(b).

Third, let $`2I`$ act on $`S^7`$ by $`Q\oplus Q'`$. Take $`g\in2I`$ with the eigenvalues $`\mathrm e^{\pm\pi\mathrm i/5}`$ on $`Q`$, let $`g'=g^3`$, and let $`s=1`$. Both elements have order $`10`$. On $`Q'`$ the eigenvalues of $`g`$ are $`\mathrm e^{\pm3\pi\mathrm i/5}`$ and those of $`g'`$ are $`\mathrm e^{\pm\pi\mathrm i/5}`$, so $`g`$ and $`g'`$ are conjugate in $`\mathrm O(8)`$, see Figure 2. They are not conjugate in $`2I`$, because $`Q`$ takes different traces on them. The two induced representations are the sums of $`\mathrm{Sym}^3Q\oplus\mathrm{Sym}^5Q`$ with $`Q`$ and with $`Q'`$ [DC, §8]. So $`B`$ and $`B'`$ are the bundles of $`Q`$ and $`Q'`$ over $`S^7/2I`$.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/fb-eigenvalues.png?raw=true" width="49%" alt="Six unit circles with the eigenvalues of g and of g cubed. On Q they are at 36 and at 108 degrees, on Q' at 108 and at 36 degrees, so they differ; on the sum of Q and Q' both elements have the same four eigenvalues"></p>

**Figure 2.** The eigenvalues of $`g`$ and $`g'=g^3`$ in the third example, on the unit circle, filled dots on $`Q`$ and open dots on $`Q'`$. On $`Q`$ alone, and on $`Q'`$ alone, $`g`$ and $`g'`$ have different eigenvalues. On $`Q\oplus Q'`$ they have the same four. So (iii) of Theorem 1.1 fails when $`2I`$ acts by $`a`$ copies of $`Q\oplus Q'`$, and these quotients of $`S^{8a-1}`$ are not on the list in (iv).

### 3.3 Two line bundles

The bundles $`B\oplus B`$ and $`B\oplus B'`$ of Lemma 3.1 are reducible. Two line bundles can also share every spectrum when no isometry and no complex conjugation relates them.

> **Proposition 3.2.** Let $`ℤ_{40}`$ act on $`S^7\subset ℂ^4`$ with the weights $`(1,3,7,11)`$, and let $`L_j`$ be the flat line bundle over $`S^7/ℤ_{40}`$ of the character $`\chi_j`$ that takes the generator to $`\mathrm e^{2\pi\mathrm i j/40}`$. Then $`L_2`$ and $`L_6`$ have the same spectrum for every natural operator, and no isometry of $`S^7/ℤ_{40}`$, with or without complex conjugation, takes one to the other.

*Proof.* We write the elements of $`ℤ_{40}`$ as integers $`k`$ modulo $`40`$. Multiplication by $`11`$ permutes the weights modulo $`40`$ up to sign. So $`k`$ and $`11k`$ share the polynomial $`p`$, and for odd $`k`$ each of $`\chi_2`$ and $`\chi_6`$ takes opposite values on them. Hence both characters sum to zero over the elements that share $`p`$ with an odd $`k`$. Multiplication by $`3`$ permutes the weights modulo $`20`$ up to sign. So for even $`k`$ it permutes the elements that share $`p`$ with $`k`$, and $`\chi_6(k)=\chi_2(3k)`$. Hence both characters have the same sum there. By the first formula of Lemma 2.1 the two bundles have the same spectrum for every natural operator.

An isometry takes the generator to a power that permutes the weights up to sign, which is $`\pm1`$ or $`\pm11`$. So with or without complex conjugation it takes $`L_2`$ to $`L_{\pm2}`$ or $`L_{\pm18}`$. $`\square`$

### 3.4 Generality

Lemma 3.1 and its proof hold for every closed Riemannian manifold with finite fundamental group, with the isometry group of the universal covering in place of $`\mathrm O(d+1)`$ throughout.

---

## 4. Proof of the main theorem

Section 3 shows that (iii) is necessary. It remains to find the spaces that satisfy it, and to show that they hear every flat bundle. Condition (iii) turns every coincidence of $`p`$ into a conjugacy in $`\Gamma`$, and two coincidences are always available: an element and its inverse, and any two elements of order $`4`$. If the Sylow $`2`$-subgroups of $`\Gamma`$ are cyclic, the first coincidence brings $`\Gamma`$ down to $`1`$ or $`\lbrace\pm1\rbrace`$. Otherwise they are generalized quaternion, and the two coincidences together leave $`\Gamma`$ no linear character but the trivial one, so $`\Gamma`$ is perfect. A nontrivial perfect $`\Gamma`$ is isomorphic to $`2I`$, its action is built from $`Q`$ and $`Q'`$, and (iii) excludes the case in which they occur equally often.

Three classical facts are used on the way, the first for the Sylow subgroups and the other two for the perfect groups.

**(F1)** A finite $`2`$-group with only one element of order $`2`$ is cyclic or generalized quaternion [Brown, Chapter IV, Theorem 4.3], [Conrad, Theorem 4.10].

**(F2)** A nontrivial finite perfect group with a faithful representation in which no element but $`1`$ has the eigenvalue $`1`$ is isomorphic to $`2I`$. This is a theorem of Zassenhaus [Zassenhaus], see [Meierfrankenfeld, Theorem B].

**(F3)** $`Q`$ and $`Q'`$ are the only irreducible representations of $`2I`$ in which no element but $`1`$ has the eigenvalue $`1`$.

The character table of $`2I`$ is in [CMT, §2.7]. For (F3), its irreducible representations have the ranks $`1,2,2,3,3,4,4,5,6`$. In the two of rank two, $`2I`$ is embedded in $`\mathrm{SU}(2)`$, where only $`1`$ has the eigenvalue $`1`$. In five of the other seven, those of $`2I/\lbrace\pm1\rbrace`$, the element $`-1`$ acts as $`1`$. The remaining two are $`\mathrm{Sym}^3Q`$, in which an element of order $`3`$ has the eigenvalue $`1`$, and $`\mathrm{Sym}^5Q`$, in which an element of order $`5`$ has.

In the proof, the step from (iii) back to (i) goes through the list in (iv), because the functions $`1/p`$ of different polynomials $`p`$ can be linearly dependent. The example after the proof shows this.

*Proof of Theorem 1.1.* (i) implies (ii), because the Laplacian on functions is natural. (ii) implies (iii) by Lemma 3.1, which also gives the last sentence of the theorem.

(iii) *implies* (iv). Assume (iii).

*Step 1. Two coincidences of $`p`$.* An orthogonal matrix and its inverse have the same $`p`$. So by (iii) every element of $`\Gamma`$ is conjugate in $`\Gamma`$ to its inverse. Hence every linear character of $`\Gamma`$ takes its values in $`\lbrace\pm1\rbrace`$. An element of order $`2`$ in $`\Gamma`$ does not have the eigenvalue $`1`$, so it is $`-1`$. An element of order $`4`$ in $`\Gamma`$ therefore squares to $`-1`$, and its $`p`$ is $`(1+z^2)^{(d+1)/2}`$. Hence all elements of order $`4`$ in $`\Gamma`$ are conjugate in $`\Gamma`$.

*Step 2. If the Sylow $`2`$-subgroups of $`\Gamma`$ are cyclic, then $`\Gamma`$ is $`1`$ or $`\lbrace\pm1\rbrace`$.* Let $`2^r`$ be their order. We first show that the elements of odd order in $`\Gamma`$ form a normal subgroup $`M`$ such that every Sylow $`2`$-subgroup maps isomorphically onto $`\Gamma/M`$. This is clear for $`r=0`$. For $`r\ge1`$, a generator of a Sylow $`2`$-subgroup acts on $`\Gamma`$ by left multiplication as an odd number of cycles of length $`2^r`$, which is an odd permutation. So $`\Gamma`$ has a subgroup of index $`2`$. It contains all elements of odd order, and its Sylow $`2`$-subgroups are cyclic of order $`2^{r-1}`$. By induction on $`r`$ the elements of odd order form a subgroup $`M`$ of index $`2^r`$ in $`\Gamma`$. It is normal, and it meets a Sylow $`2`$-subgroup only in $`1`$.

So $`\Gamma/M`$ is cyclic of order $`2^r`$. By Step 1 every element of this abelian group is its own inverse, so $`2^r\le2`$. If $`r=1`$, then $`-1`$ lies in $`\Gamma`$. It is central and not in $`M`$, so $`\Gamma=M\times\lbrace\pm1\rbrace`$. For $`r=0`$ and for $`r=1`$, Step 1 then gives for every $`m\in M`$ an $`h\in\Gamma`$ with $`hmh^{-1}=m^{-1}`$, and $`h`$ or $`-h`$ lies in $`M`$, so we may take $`h\in M`$. Then $`h^2`$ commutes with $`m`$. Since $`h`$ has odd order, it is a power of $`h^2`$, so $`h`$ commutes with $`m`$ as well. Hence $`m=m^{-1}`$, and $`m=1`$ because its order is odd. So $`M=1`$.

*Step 3. Otherwise $`\Gamma`$ is perfect.* A Sylow $`2`$-subgroup $`P`$ of $`\Gamma`$ is now not cyclic, and $`-1`$ is its only element of order $`2`$. By (F1) it is generalized quaternion. So it is generated by an element $`x`$, whose order is a power of $`2`$ and at least $`4`$, and an element $`y`$ with $`y^2=-1`$ and $`yxy^{-1}=x^{-1}`$. Let $`x_0`$ be a power of $`x`$ of order $`4`$. The elements $`y`$, $`xy`$ and $`x_0`$ have order $`4`$, since $`(xy)^2=x(yxy^{-1})y^2=-1`$. Let $`\varepsilon\colon\Gamma\to\lbrace\pm1\rbrace`$ be a homomorphism. By Step 1 it takes the same value on $`y`$, $`xy`$ and $`x_0`$. So $`\varepsilon(x)=\varepsilon(xy)\varepsilon(y)=1`$, hence $`\varepsilon(x_0)=1`$ and $`\varepsilon(y)=1`$, and $`\varepsilon`$ is trivial on $`P`$. The index of the kernel of $`\varepsilon`$ is then odd and at most $`2`$, so $`\varepsilon`$ is trivial. By Step 1 every linear character of $`\Gamma`$ is such a homomorphism, so $`\Gamma`$ is perfect.

*Step 4. If $`\Gamma`$ is perfect and not trivial, then $`X`$ is one of the quotients by $`2I`$ in* (iv). The representation of $`\Gamma`$ on $`ℂ^{d+1}`$ is faithful, and no element but $`1`$ has the eigenvalue $`1`$ in it. By (F2), $`\Gamma`$ is isomorphic to $`2I`$. By (F3) every irreducible constituent of $`ℂ^{d+1}`$ is $`Q`$ or $`Q'`$. Both are quaternionic, so each occurs an even number of times in $`ℂ^{d+1}`$, which is the complexification of a real representation. Hence $`ℝ^{d+1}`$ is the real space underlying $`aQ\oplus bQ'`$ for some $`a`$ and $`b`$ with $`d+1=4(a+b)`$. Suppose that $`a=b`$, and let $`g\in2I`$ have order $`5`$. The trace of $`Q'`$ at $`g`$ is the trace of $`Q`$ at $`g^2`$, and the trace of $`Q'`$ at $`g^2`$ is the trace of $`Q`$ at $`g`$. So $`g`$ and $`g^2`$ have the same $`p`$. They are not conjugate in $`2I`$, because $`Q`$ takes different traces on them. This contradicts (iii), so $`a\ne b`$.

(iv) *implies* (i). By Lemma 2.1 the function spectrum of $`E_\tau`$ determines the sum

```math
\sum_C\lvert C\rvert\,\chi_\tau(C)\,\frac1{p_C(z)}
```

over the conjugacy classes $`C`$ of $`\Gamma`$. So it determines $`\chi_\tau`$, and with it the bundle, once the functions $`1/p_C`$ are linearly independent. For $`\Gamma=1`$ there is one function. For $`\Gamma=\lbrace\pm1\rbrace`$ they are $`(1-z)^{-d-1}`$ and $`(1+z)^{-d-1}`$, which are independent.

Let $`\Gamma=2I`$ act by $`aQ\oplus bQ'`$ with $`a\ne b`$. Every eigenvalue of an element of order $`n`$ is a primitive $`n`$th root of unity, because otherwise some power of it other than $`1`$ would have the eigenvalue $`1`$. So the functions $`1/p_C`$ that belong to elements of order $`n`$ have their poles at primitive $`n`$th roots of unity. In a linear relation among all the functions, the part that belongs to one order $`n`$ is the negative of the sum of the others, whose poles lie elsewhere. So it has no poles. It vanishes at infinity, so it is zero. Hence the relation splits into one relation for each order. Each of the orders $`1`$, $`2`$, $`3`$, $`4`$ and $`6`$ has one class. The order $`5`$ has two, and their functions are

```math
\frac1{u^{2a}v^{2b}}
\qquad\text{and}\qquad
\frac1{u^{2b}v^{2a}},
```

where $`u=1-2z\cos(2\pi/5)+z^2`$ and $`v=1-2z\cos(4\pi/5)+z^2`$. Since $`u`$ and $`v`$ have no common zero and $`a\ne b`$, the two functions are independent. The two classes of order $`10`$ are the negatives of these, and their functions are the same with $`-z`$ in place of $`z`$. $`\square`$

The group $`H_1(X;ℤ)`$ is the largest abelian quotient of $`\Gamma`$. So by Steps 1 to 3 a space $`X`$ that hears every flat bundle has $`H_1(X;ℤ)=0`$ or is $`ℝℙ^d`$.

The equivalence of (i) and (ii) is about all flat bundles at once. For a single pair of bundles, functions can miss more than other natural operators do. Let $`\zeta=\mathrm e^{2\pi\mathrm i/q}`$ with $`q\ge7`$ odd, let the cyclic group of order $`q`$ act on $`S^3\subset ℂ^2`$ with the generator $`\mathrm{diag}(\zeta,\zeta^2)`$, and let $`\chi_j`$ be its character that sends this generator to $`\zeta^j`$. The flat line bundles of $`\chi_1`$ and $`\chi_2`$ have the same function spectrum [Lauret, Example 4.10]. The coexact one-forms on $`S^3`$ with the lowest eigenvalue, $`4`$, are the contractions of the constant two-forms on $`ℝ^4`$ with the position vector. The group acts on them by the characters $`\chi_j`$ with $`j=0,0,\pm1,\pm3`$. So $`4`$ occurs in the coexact spectrum for $`\chi_1`$ and, since $`q\ge7`$, not for $`\chi_2`$. So no isometry, with or without complex conjugation, takes one bundle to the other. And by Lemma 2.1 the sums of $`\chi_1-\chi_2`$ over the elements that share a polynomial $`p`$ are not all zero, although the function spectra agree. So the functions $`1/p`$ of this group are linearly dependent.

---

## 5. Homogeneous quotients in dimension three

How much of a flat bundle survives when a natural operator sees only the trace of a group element? In this section that is all it sees. Throughout, $`\Gamma\subset\mathrm{SU}(2)`$ is finite and acts by left translation on $`S^3`$, the group of unit quaternions, and $`X=S^3/\Gamma`$. An element of $`\Gamma`$ of trace $`t`$ has $`p(z)=(1-tz+z^2)^2`$, so two elements of $`\Gamma`$ are conjugate in $`\mathrm O(4)`$ exactly when they have the same trace.

Proposition 5.1 shows that the function spectrum, the coexact spectrum and the signed curl spectrum of $`E_\tau`$ carry the same information: the sums of $`\chi_\tau`$ over the elements of each trace. The proof of Theorem 1.2 starts from the classes that share a trace, which §5.2 lists and Figure 3 draws, and shows that these sums separate the adjoint bundles of irreducible connections whenever they are not isomorphic. The rest of the section says in two other ways what sets $`S^3`$, $`ℝℙ^3`$ and $`S^3/2I`$ apart, and what changes for real bundles.

### 5.1 Multiplicities

Let $`V_m`$ be the irreducible representation of $`\mathrm{SU}(2)`$ of dimension $`m+1`$, with character $`\chi_m`$. For a unitary representation $`\tau`$ of $`\Gamma`$ and $`m\ge0`$ put

```math
F_\tau(m)=\dim\mathrm{Hom}_\Gamma(V_m,\tau)
=\frac1{\lvert\Gamma\rvert}\sum_{\gamma\in\Gamma}\chi_m(\gamma)\,\chi_\tau(\gamma).
```

The second equality holds because $`\chi_m`$ is real. Three spectra of $`E_\tau`$ can be read off from $`F_\tau`$. The functions on $`S^3`$ with the eigenvalue $`m(m+2)`$ form $`V_m\otimes V_m`$, and left translation acts on the first factor. So $`m(m+2)`$ has the multiplicity $`(m+1)F_\tau(m)`$ on $`E_\tau`$. The coexact one-forms on $`S^3`$ have the eigenvalues $`m^2`$ with $`m\ge2`$ [IT, Theorem 4.2], and the eigenspace of $`m^2`$ is $`(V_m\otimes V_{m-2})\oplus(V_{m-2}\otimes V_m)`$. So the multiplicity of $`m^2`$ on $`E_\tau`$ is

```math
(m-1)F_\tau(m)+(m+1)F_\tau(m-2) \qquad (1)
```

as in [Shatto, Proposition 3.1]. The two summands come from the two pieces of the eigenspace, which are irreducible under left and right translations. So $`\ast\mathrm d`$ is a scalar on each piece, and its square is $`m^2`$. The isometry $`x\mapsto x^{-1}`$ exchanges the two pieces and reverses the orientation. So $`\ast\mathrm d`$ is $`m`$ on one piece and $`-m`$ on the other, and the multiplicities of $`m`$ and $`-m`$ on $`E_\tau`$ are the two summands of (1), in one order or the other.

### 5.2 Conjugacy classes

Up to conjugation in $`\mathrm{SU}(2)`$, the group $`\Gamma`$ is the cyclic group $`ℤ_n`$ of order $`n`$, the binary dihedral group $`D_n^*`$ of order $`4n`$ with $`n\ge2`$, or the binary tetrahedral, octahedral or icosahedral group $`2T`$, $`2O`$ or $`2I`$, of order $`24`$, $`48`$ or $`120`$. Here $`D_n^*=\langle x,y\rangle`$, where $`x`$ has order $`2n`$ and

```math
y^2=x^n=-1,\qquad yxy^{-1}=x^{-1}.
```

We need to know which elements of $`\Gamma`$ of the same trace are not conjugate in $`\Gamma`$. For $`2T`$, $`2O`$ and $`2I`$ this is read off the character tables, see [CMT, §§2.5 to 2.7].

**(C1)** In $`ℤ_n`$, and in the subgroup $`\langle x\rangle`$ of $`D_n^*`$, two elements of the same trace are equal or inverse to each other.

**(C2)** The elements of $`D_n^*`$ outside $`\langle x\rangle`$ have trace $`0`$. Since $`xyx^{-1}=x^2y`$, they form two classes of $`n`$ elements, that of $`y`$ and that of $`xy`$. If $`n`$ is odd, then $`y^{-1}=x^ny`$ is in the class of $`xy`$, and no element of $`\langle x\rangle`$ has trace $`0`$. If $`n`$ is even, the elements of trace $`0`$ form three classes, those of $`x^{n/2}`$, $`y`$ and $`xy`$.

**(C3)** In $`2T`$ the elements of order $`3`$ form two classes, which inversion exchanges, and so do the elements of order $`6`$. Any two other elements of the same trace are conjugate.

**(C4)** In $`2O`$ the elements of trace $`0`$ form two classes, one inside $`2T`$ and one outside. Any two other elements of the same trace are conjugate.

**(C5)** In $`2I`$ any two elements of the same trace are conjugate.

So in $`ℤ_n`$, in $`D_n^*`$ with $`n`$ odd, in $`2T`$ and in $`2I`$, two elements of the same trace are conjugate up to inversion. Figure 3 shows the classes.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/fb-traces.png?raw=true" width="63%" alt="Rows for the groups 1, plus or minus 1, 2I, Z5, D3*, 2T, D4* and 2O, with a dot for each conjugacy class at its trace from -2 to 2, and three columns of answers. The first three groups have one class at each trace and three times yes; Z5, D3* and 2T have pairs of open dots and no, yes, no; D4* and 2O have several filled dots at trace 0 and no, no, yes"></p>

**Figure 3.** The conjugacy classes of groups $`\Gamma\subset\mathrm{SU}(2)`$, one dot for each class, at its trace. A filled dot is a class that contains the inverses of its elements, and inversion exchanges the two open dots at one trace. The columns say for $`X=S^3/\Gamma`$ whether the function spectrum determines every flat unitary bundle (Theorem 1.1), whether it determines every flat orthogonal bundle (§5.6), and whether the Dirac spectra of all spin structures determine every flat unitary bundle (Proposition 6.1). The first answer is yes exactly when no trace carries more than one dot, the second when none carries more than one filled dot, and the third when no dot is open. The groups $`ℤ_n`$ with $`n\ge3`$ have the same answers as $`ℤ_5`$, the groups $`D_n^*`$ with $`n`$ odd as $`D_3^*`$, and those with $`n`$ even as $`D_4^*`$.

### 5.3 The three spectra

We now have three spectra for each flat bundle. One might expect the curl to know more than its square, because it knows a sign, and one-forms to know more than functions. On these quotients all three know the same.

> **Proposition 5.1.** Let $`\Gamma\subset\mathrm{SU}(2)`$ be finite, and let $`\tau`$ and $`\tau'`$ be unitary representations of $`\Gamma`$. The following are equivalent:
>
> **(a)** $`E_\tau`$ and $`E_{\tau'}`$ have the same function spectrum;
>
> **(b)** $`E_\tau`$ and $`E_{\tau'}`$ have the same coexact spectrum;
>
> **(c)** $`E_\tau`$ and $`E_{\tau'}`$ have the same signed curl spectrum;
>
> **(d)** $`F_\tau=F_{\tau'}`$;
>
> **(e)** for every real $`t`$, the sums of $`\chi_\tau`$ and of $`\chi_{\tau'}`$ over the elements of $`\Gamma`$ of trace $`t`$ agree.

*Proof.* By the formulas above, (d) implies (a), (b) and (c). (a) implies (d), since different $`m`$ give different eigenvalues $`m(m+2)`$. (c) implies (b), since the coexact eigenvalues are the squares of those of $`\ast\mathrm d`$.

*(b) implies (d).* Put $`\delta=F_\tau-F_{\tau'}`$ and $`f=\chi_\tau-\chi_{\tau'}`$. By (1), (b) gives

```math
\frac{\delta(m)}{m+1}=-\frac{\delta(m-2)}{m-1}\qquad\text{for }m\ge2.
```

So along the even $`m`$, and along the odd $`m`$, the numbers $`\delta(m)/(m+1)`$ keep their absolute value and alternate in sign. They also converge along each parity. Indeed

```math
\frac{\delta(m)}{m+1}=\frac1{\lvert\Gamma\rvert}\sum_{\gamma\in\Gamma}f(\gamma)\,
\frac{\chi_m(\gamma)}{m+1}.
```

If $`\gamma\ne\pm1`$ has the eigenvalues $`\mathrm e^{\pm\mathrm i\theta}`$, then $`\lvert\chi_m(\gamma)\rvert=\lvert\sin((m+1)\theta)/\sin\theta\rvert\le1/\lvert\sin\theta\rvert`$, so its term tends to zero. And $`\chi_m(\pm1)/(m+1)=(\pm1)^m`$ is constant along each parity. A convergent sequence that keeps its absolute value and alternates in sign is zero. So $`\delta=0`$.

*(d) and (e) are equivalent.* From $`\chi_0=1`$, $`\chi_1(\gamma)=t`$ and $`\chi_{m+1}=\chi_1\chi_m-\chi_{m-1}`$ it follows that $`\chi_m(\gamma)`$ is a monic polynomial of degree $`m`$ in the trace $`t`$ of $`\gamma`$. So (e) implies (d). Conversely, let $`k`$ be the number of different traces in $`\Gamma`$. The numbers $`F_\tau(0),\ldots,F_\tau(k-1)`$ determine, for $`j<k`$, the sum over $`\Gamma`$ of $`\chi_\tau`$ times the $`j`$th power of the trace. These $`k`$ sums determine the sums of $`\chi_\tau`$ over the elements of each trace, because the Vandermonde matrix of the $`k`$ traces is invertible. $`\square`$

So the sign of the curl adds nothing to its square, for any flat bundle over $`X`$. In particular the eta invariant of the twisted curl, an avenue that [Shatto, §5] names, does not separate two bundles with the same coexact spectrum. The proposition needs $`\Gamma`$ to act from one side: the two line bundles over the quotient by $`\mathrm{diag}(\zeta,\zeta^2)`$ in §4 satisfy (a) and not (b).

*Proof of Theorem 1.2.* Two real representations with the same character are equivalent. So the adjoint bundles of $`\rho`$ and $`\rho'`$ are isomorphic exactly when their characters $`\lvert\chi_\rho\rvert^2-1`$ and $`\lvert\chi_{\rho'}\rvert^2-1`$ agree. Let $`f`$ be the difference of these characters. It is real, and $`f(\gamma^{-1})=f(\gamma)`$. If the adjoint bundles are isomorphic, their spectra agree. Suppose now that one of the three spectra is the same for both. A real flat bundle has the spectra of its complexification, so by Proposition 5.1 $`f`$ sums to zero over the elements of each trace. Only $`1`$ has trace $`2`$, so $`\rho`$ and $`\rho'`$ have the same rank. We show that $`f=0`$.

*$`\Gamma`$ is $`ℤ_n`$, $`D_n^*`$ with $`n`$ odd, $`2T`$ or $`2I`$.* Two elements of the same trace are conjugate up to inversion. So $`f`$ is constant on the elements of each trace, and $`f=0`$.

*$`\Gamma=D_n^*`$ with $`n`$ even.* Let $`\sigma`$ be an irreducible representation, and let $`v`$ be an eigenvector of $`x`$ in it, with the eigenvalue $`\alpha`$. Then $`yv`$ is an eigenvector of $`x`$ with the eigenvalue $`\alpha^{-1}`$, and $`v`$ and $`yv`$ span $`\sigma`$. If $`\sigma`$ has rank $`2`$, then $`\alpha\ne\alpha^{-1}`$, since otherwise $`x`$ would be a scalar and an eigenvector of $`y`$ would span an invariant line. So the elements outside $`\langle x\rangle`$ exchange the two eigenlines of $`x`$, and $`\chi_\sigma`$ is zero on them. Hence, if $`\rho`$ and $`\rho'`$ have rank $`2`$, then $`f`$ is zero outside $`\langle x\rangle`$, and by (C1) it is constant on the elements of each trace in $`\langle x\rangle`$. So $`f=0`$. If they have rank $`1`$, both adjoint bundles are zero.

*$`\Gamma=2O`$.* The irreducible representations have the ranks $`1,1,2,2,2,3,3,4`$. Those of rank $`2`$ are the inclusion $`Q`$ of $`2O`$ in $`\mathrm{SU}(2)`$, $`Q\otimes\varepsilon`$ and $`\sigma_2`$, in the notation of §3. Tensoring with $`\varepsilon`$ exchanges the two of rank $`1`$, the two of rank $`3`$, and $`Q`$ with $`Q\otimes\varepsilon`$, and it does not change $`\lvert\chi\rvert^2`$. So if $`f\ne0`$, then one of $`\rho`$ and $`\rho'`$ is $`\sigma_2`$ and the other is $`Q`$ or $`Q\otimes\varepsilon`$. The elements of trace $`\sqrt2`$ have order $`8`$ and lie over the elements of order $`4`$ in $`S_4`$. The representation $`\sigma_2`$ comes from the quotient $`S_3`$ of $`S_4`$, where these become transpositions, so $`\chi_{\sigma_2}=0`$ on them. But $`\lvert\chi_Q\rvert^2=2`$. So $`f`$ is $`2`$ on all elements of trace $`\sqrt2`$, or $`-2`$ on all of them, and its sum over them is not zero, a contradiction.

It remains to prove the sentence on $`\mathrm{SU}(2)`$ connections. The adjoint of $`\rho\colon\Gamma\to\mathrm{SU}(2)`$ is the composite of $`\rho`$ with the covering $`\mathrm{SU}(2)\to\mathrm{SO}(3)`$. Suppose that the adjoint bundles of $`\rho`$ and $`\rho'`$ are isomorphic. Then the two composites are conjugate in $`\mathrm O(3)`$, hence in $`\mathrm{SO}(3)`$, because $`-1`$ is central in $`\mathrm O(3)`$. After a conjugation of $`\rho'`$ in $`\mathrm{SU}(2)`$ they are equal. So $`\rho'(\gamma)=\chi(\gamma)\rho(\gamma)`$ with $`\chi(\gamma)\in\lbrace\pm1\rbrace`$, and $`\chi`$ is a character because $`\pm1`$ is central. The converse is clear, since $`\rho`$ and $`\rho\otimes\chi`$ have the same adjoint. $`\square`$

Beyond $`\mathrm{SU}(2)`$, connections with isomorphic adjoint bundles need not differ by a linear character: over $`S^3/2I`$ the irreducible connections $`\mathrm{Sym}^3Q`$ and $`Q\otimes Q'`$ of rank $`4`$ both have the adjoint bundle with the constituents $`\mathrm{Sym}^2Q`$, $`\mathrm{Sym}^2Q'`$, $`\mathrm{Sym}^4Q`$ and $`Q\otimes Q'`$, although $`2I`$ has no linear character but the trivial one. These two adjoint bundles are isomorphic as flat bundles, which is the sense of Theorem 1.2, but no parallel isomorphism between them preserves the Lie bracket. Indeed every automorphism of $`\mathfrak{su}(4)`$ is conjugation by a unitary matrix or complex conjugation followed by one. Both connections are isomorphic to their complex conjugates, so such an isomorphism would make them differ by a linear character. The word *irreducible* in Theorem 1.2 is needed. On $`D_n^*`$ with $`n`$ even let $`\varepsilon_+`$ and $`\varepsilon_-`$ be the characters that take $`x`$ to $`-1`$ and $`y`$ to $`1`$ and to $`-1`$. The $`\mathrm{SU}(3)`$ connections $`\mathbf1\oplus2\varepsilon_+`$ and $`\mathbf1\oplus2\varepsilon_-`$ have the different adjoint characters $`4+4\varepsilon_\pm`$. By (C2), these have the same sum over the elements of each trace.

### 5.4 Restriction from $`\mathrm{SU}(2)`$

The next proposition says in terms of representations what separates $`S^3`$, $`ℝℙ^3`$ and $`S^3/2I`$ from the other quotients. Let $`R(G)`$ be the ring of virtual representations of $`G`$.

> **Proposition 5.2.** Let $`\Gamma\subset\mathrm{SU}(2)`$ be finite, let $`X=S^3/\Gamma`$, and let $`\mathrm{Res}\colon R(\mathrm{SU}(2))\to R(\Gamma)`$ be the restriction.
>
> **(a)** $`\mathrm{Res}`$ is onto exactly when $`H_1(X;ℤ)=0`$, that is, for $`\Gamma=1`$ and $`\Gamma=2I`$.
>
> **(b)** $`\mathrm{Res}\otimes ℚ`$ is onto exactly when $`X`$ hears every flat bundle, that is, for $`\Gamma=1`$, $`\Gamma=\lbrace\pm1\rbrace`$ and $`\Gamma=2I`$.

*Proof.* (a) The determinant extends to a homomorphism from the additive group of $`R(\Gamma)`$ to the group of linear characters of $`\Gamma`$, and it takes a linear character to itself. On the image of $`\mathrm{Res}`$ it is trivial, because representations of $`\mathrm{SU}(2)`$ have determinant $`1`$. So if $`\mathrm{Res}`$ is onto, then $`\Gamma`$ has no linear character but the trivial one, which means that $`H_1(X;ℤ)=0`$. If $`H_1(X;ℤ)=0`$, then $`\Gamma`$ is perfect, and by (F2) it is $`1`$ or $`2I`$. For $`\Gamma=1`$ the map is onto. For $`\Gamma=2I`$ the character table and the recurrence for $`\chi_m`$ show that the restrictions of $`V_0,\ldots,V_5`$ are six of the nine irreducible representations, and that the other three are

```math
Q'=V_7-V_5,\qquad\mathrm{Sym}^2Q'=V_4+V_6-V_8,\qquad Q\otimes Q'=V_8-V_{4}.
```

(b) Every element of $`R(\Gamma)`$ is a difference $`\tau-\tau'`$ of two representations. By Proposition 5.1, $`E_\tau`$ and $`E_{\tau'}`$ have the same function spectrum exactly when $`\tau-\tau'`$ is orthogonal to the restriction of every $`V_m`$, for the inner product of characters. So $`X`$ hears every flat bundle exactly when the orthogonal complement of the image of $`\mathrm{Res}\otimes ℚ`$ in $`R(\Gamma)\otimes ℚ`$ is zero, that is, when $`\mathrm{Res}\otimes ℚ`$ is onto. The list is that of Theorem 1.1 for $`\Gamma\subset\mathrm{SU}(2)`$. $`\square`$

### 5.5 The McKay graph

The McKay graph of $`\Gamma\subset\mathrm{SU}(2)`$ has the irreducible representations of $`\Gamma`$ as its nodes, and $`\dim\mathrm{Hom}_\Gamma(\sigma',ℂ^2\otimes\sigma)`$ edges join $`\sigma`$ to $`\sigma'`$, where $`\Gamma`$ acts on $`ℂ^2`$ through $`\mathrm{SU}(2)`$. For $`\Gamma\ne1`$ it is an affine Dynkin diagram of type $`A`$, $`D`$ or $`E`$, and every such diagram occurs [McKay]. Figure 4 shows those of type $`D`$ and $`E`$. The eigenvalues of the McKay graph are the traces of the conjugacy classes of $`\Gamma`$, one for each class [McKay, Proposition 6], see also [AE, Proposition 2.13]. So $`X`$ hears every flat bundle exactly when the McKay graph of $`\Gamma`$ has no repeated eigenvalue. McKay observed that the eigenspaces are all one-dimensional only for the affine diagrams $`A_0`$, $`A_1`$ and $`E_8`$ [McKay, p. 185]. These are the graphs of $`1`$, which is one node with two loops, of $`\lbrace\pm1\rbrace`$ and of $`2I`$, in agreement with Proposition 5.2(b).

### 5.6 Real bundles

The list in Theorem 1.1 depends on allowing unitary bundles. A flat orthogonal bundle is one given by a representation $`\Gamma\to\mathrm O(N)`$. For $`\Gamma\subset\mathrm{SU}(2)`$, the function spectrum determines every flat orthogonal bundle over $`X`$ exactly when $`\Gamma`$ is $`ℤ_n`$, $`D_n^*`$ with $`n`$ odd, $`2T`$ or $`2I`$. Indeed the character of a real representation takes the same value at $`\gamma`$ and at $`\gamma^{-1}`$, so on these groups it is constant on the elements of each trace, and Proposition 5.1 determines it. On the others two real bundles share the function spectrum: those of $`\varepsilon_+`$ and $`\varepsilon_-`$ on $`D_n^*`$ with $`n`$ even, and those of $`\sigma_3`$ and $`\varepsilon\oplus\sigma_2`$ on $`2O`$.

---

## 6. Spin structures in dimension three

The operators so far act on tensors, and they see $`\Gamma`$ only through the orthogonal group. What more can be heard when the action is lifted to the spin group? A spin structure is a choice of such a lift, and two lifts differ by a sign for each element of $`\Gamma`$. On the quotients by $`2O`$ and by $`D_n^*`$ with $`n`$ even, these signs separate the classes that share a trace. They never separate an element from its inverse.

### 6.1 Spin structures as lifts

Let $`X=S^3/\Gamma`$ be a spherical three-manifold. An element of $`\mathrm O(4)`$ of determinant $`-1`$ has the eigenvalue $`1`$, so $`\Gamma\subset\mathrm{SO}(4)`$. The group $`\mathrm{Spin}(4)=\mathrm{SU}(2)\times\mathrm{SU}(2)`$ acts on the unit quaternions by $`(a,b)\cdot x=axb^{-1}`$. The spin structures on $`X`$ correspond to the homomorphisms $`s\colon\Gamma\to\mathrm{Spin}(4)`$ that lift the inclusion [Bär96, §3]. An operator is *natural for* $`\mathrm{Spin}(4)`$ if it is as in §2, with $`\mathrm{Spin}(4)`$ in place of $`\mathrm O(d+1)`$. On $`X`$ with the spin structure $`s`$ and coefficients in $`E_\tau`$ it acts on the $`\Gamma`$-invariants of $`H\otimes ℂ^N`$, where $`\Gamma`$ acts on $`H`$ through $`s`$. The Dirac operator on spinors is an example. As in Lemma 2.1, the multiplicity of an eigenvalue $`\lambda`$ on $`E_\tau`$ is

```math
\frac1{\lvert\Gamma\rvert}\sum_{\gamma\in\Gamma}\chi_\lambda(s(\gamma))\,\chi_\tau(\gamma), \qquad (2)
```

where $`\chi_\lambda`$ is the character of $`\mathrm{Spin}(4)`$ on the eigenspace of $`\lambda`$ on $`S^3`$.

### 6.2 The Dirac spectra

The characters of $`\mathrm{Spin}(4)`$ are real, so by (2) an element and its inverse count alike on every spin structure. An element that is not conjugate to its inverse is therefore an obstruction for all of them at once. The next proposition shows that this is the only obstruction, and that it can be read off $`H_1(X;ℤ)`$.

> **Proposition 6.1.** Let $`X=S^3/\Gamma`$ be a spherical three-manifold. The family of twisted Dirac spectra, indexed by the spin structures on $`X`$, determines every flat unitary bundle over $`X`$ if and only if every flat line bundle over $`X`$ is isomorphic to its conjugate, that is, every element of $`H_1(X;ℤ)`$ has order at most $`2`$. These $`X`$ are $`S^3`$, $`ℝℙ^3`$, $`S^3/D_n^*`$ with $`n`$ even, $`S^3/2O`$ and $`S^3/2I`$. Over every other $`X`$ there is a flat line bundle $`L`$, not isomorphic to $`\bar L`$, that no operator natural for $`\mathrm{Spin}(4)`$, on any spin structure, separates from $`\bar L`$.

The family has to be indexed by the spin structures. Twisting by a character $`\varepsilon\colon\Gamma\to\lbrace\pm1\rbrace`$ permutes them. So $`E`$ and $`E\otimes E_\varepsilon`$ have the same Dirac spectra in another order, and only the index can tell them apart.

*Proof.* *The list.* Flat line bundles over $`X`$ correspond to the linear characters of $`\Gamma`$, and $`H_1(X;ℤ)`$ is the largest abelian quotient of $`\Gamma`$. So the two conditions on $`X`$ agree. By the classification of the groups $`\Gamma`$ [Ikeda, Theorem 3.2], $`\Gamma`$ is cyclic or isomorphic to $`G\times ℤ_q`$, where $`q\ge1`$ is prime to the order of $`G`$ and $`G`$ is $`D_n^*`$, $`2O`$, $`2I`$ or a group with the cyclic quotient $`ℤ_{2^k}`$, $`k\ge3`$, or $`ℤ_{3^k}`$, $`k\ge1`$. The last kind contains $`2T`$. The order of $`G`$ is even, so $`q`$ is odd. The largest abelian quotient of $`D_n^*`$ is $`ℤ_4`$ for odd $`n`$ and $`ℤ_2\times ℤ_2`$ for even $`n`$, that of $`2O`$ is $`ℤ_2`$, and $`2I`$ is perfect. So every element of $`H_1(X;ℤ)`$ has order at most $`2`$ exactly when $`\Gamma`$ is isomorphic to $`1`$, $`\lbrace\pm1\rbrace`$, $`D_n^*`$ with $`n`$ even, $`2O`$ or $`2I`$. The group $`\lbrace\pm1\rbrace`$ acts in one way only. By the same theorem, a $`\Gamma`$ that is not cyclic is determined by its isomorphism class up to conjugation in $`\mathrm O(4)`$. This gives the list.

*On the other $`X`$.* Let $`\chi`$ be a linear character of $`\Gamma`$ of order greater than $`2`$, and let $`L=E_\chi`$. Then $`L`$ is not isomorphic to $`\bar L`$. The characters of $`\mathrm{SU}(2)\times\mathrm{SU}(2)`$ are real. So by (2) the multiplicity of an eigenvalue on $`\bar L`$ is the complex conjugate of the one on $`L`$. Both are integers, so they are equal.

*The Dirac operator on $`S^3`$.* Now let $`X`$ be on the list. Then we may take $`\Gamma\subset\mathrm{SU}(2)`$, acting by left translation. Let $`e_1,e_2,e_3`$ be the unit quaternions $`\mathrm i,\mathrm j,\mathrm k`$, which act on $`ℂ^2`$ through $`\mathrm{SU}(2)`$, and let $`\xi_1,\xi_2,\xi_3`$ be the left-invariant vector fields on $`S^3`$ that they generate. These are orthonormal with $`[\xi_1,\xi_2]=2\xi_3`$ and its cyclic permutations. Trivialize the spinors by left-invariant fields, so that spinors are functions $`u\colon S^3\to ℂ^2`$ and $`(a,b)`$ takes $`u`$ to the function $`x\mapsto b\,u(a^{-1}xb)`$. Choose the orientation for which Clifford multiplication by $`\xi_j`$ is $`-e_j`$. The other one changes the sign of the Dirac operator $`\mathcal D`$. Since $`\nabla_{\xi_1}\xi_2=\xi_3`$ and cyclically, the covariant derivative of spinors along $`\xi_j`$ is $`\xi_j+\frac12e_j`$. So

```math
\mathcal D=-\sum_je_j\Bigl(\xi_j+\frac12e_j\Bigr)=\frac32-\sum_je_j\xi_j.
```

The square-integrable spinors are the sum over $`m\ge0`$ of the spaces $`V_m\otimes(V_m\otimes ℂ^2)`$. The elements $`(a,1)`$ act on the first factor, and the elements $`(1,b)`$ act on $`V_m\otimes ℂ^2=V_{m+1}\oplus V_{m-1}`$, where $`V_{-1}=0`$, with the generators $`\xi_j+e_j`$. On this space $`\sum_j\xi_j^2=-m(m+2)`$ and $`\sum_je_j^2=-3`$, and on its summand $`V_k`$ we have $`\sum_j(\xi_j+e_j)^2=-k(k+2)`$. So on $`V_m\otimes V_k`$

```math
-\sum_je_j\xi_j=\frac12\bigl(k(k+2)-m(m+2)-3\bigr).
```

This is $`m`$ for $`k=m+1`$ and $`-(m+2)`$ for $`k=m-1`$. So $`\mathcal D`$ is $`m+\frac32`$ on $`V_m\otimes V_{m+1}`$ and $`-(m+\frac12)`$ on $`V_m\otimes V_{m-1}`$.

*On the $`X`$ of the list.* Two lifts of the inclusion of $`\Gamma`$ to $`\mathrm{Spin}(4)`$ differ by a character into $`\lbrace\pm1\rbrace`$. So the spin structures are the lifts $`\gamma\mapsto(\varepsilon(\gamma)\gamma,\varepsilon(\gamma))`$, one for each character $`\varepsilon\colon\Gamma\to\lbrace\pm1\rbrace`$. Under the lift of $`\varepsilon`$, $`\gamma`$ takes $`u`$ to $`x\mapsto\varepsilon(\gamma)\,u(\gamma^{-1}x)`$. So the Dirac operator of $`\varepsilon`$ with coefficients in $`E_\tau`$ is that of the trivial character with coefficients in $`E_{\tau\otimes\varepsilon}`$. For $`m\ge0`$ it has the eigenvalue $`m+\frac32`$ with the multiplicity $`(m+2)F_{\tau\otimes\varepsilon}(m)`$, and for $`m\ge1`$ the eigenvalue $`-(m+\frac12)`$ with the multiplicity $`mF_{\tau\otimes\varepsilon}(m)`$. These spectra are due to Cisneros-Molina [Cisneros], see [CMT, Theorem 2.2].

So the positive eigenvalues for $`\varepsilon`$ determine $`F_{\tau\otimes\varepsilon}`$. By Proposition 5.1 they determine, for every real $`t`$, the sum of $`\varepsilon(\gamma)\chi_\tau(\gamma)`$ over the $`\gamma\in\Gamma`$ of trace $`t`$. Let $`\bar\Gamma`$ be the quotient of $`\Gamma`$ by the subgroup that the squares generate. It is a finite abelian group in which every element has order at most $`2`$, and the characters $`\varepsilon`$ are the characters of $`\bar\Gamma`$. By Fourier inversion on $`\bar\Gamma`$, the Dirac spectra determine the sum of $`\chi_\tau`$ over the $`\gamma`$ that have a given trace and a given image in $`\bar\Gamma`$. We show that these $`\gamma`$, when there are any, form a single conjugacy class. Then the Dirac spectra determine $`\chi_\tau`$, and with it the bundle.

For $`\Gamma=1`$, $`\lbrace\pm1\rbrace`$ and $`2I`$ the trace alone determines the class. In $`2O`$, by (C4), only the trace $`0`$ has more than one class. It has two, one inside $`2T`$ and one outside, and $`2T`$ is the kernel of the nontrivial $`\varepsilon`$. In $`D_n^*`$ with $`n`$ even, $`y`$ conjugates every element of $`\langle x\rangle`$ to its inverse. So by (C1) and (C2) only the trace $`0`$ has more than one class. It has three, those of $`x^{n/2}`$, $`y`$ and $`xy`$. The squares generate $`\langle x^2\rangle`$, so $`\bar\Gamma=ℤ_2\times ℤ_2`$ with the images of $`x`$ and $`y`$ as generators, and the three classes have the different images $`(n/2,0)`$, $`(0,1)`$ and $`(1,1)`$. $`\square`$

---

## 7. The adjoint gap

The sections before this one ask what the whole spectrum determines. The paper [Shatto] begins with much less, the lowest coexact eigenvalue of the adjoint bundle of an irreducible flat $`\mathrm{SU}(2)`$ connection on a homogeneous quotient $`S^3/\Gamma`$. Here we find this eigenvalue for every flat $`\mathrm{SU}(N)`$ connection with $`N\ge2`$ on such a quotient. We call it the *adjoint coexact gap*, and we let $`S^3/\Gamma`$ have curvature $`1/R^2`$, which divides the eigenvalues by $`R^2`$.

> **Proposition 7.1.** Let $`\Gamma\subset\mathrm{SU}(2)`$ be finite, let $`X=S^3/\Gamma`$ have curvature $`1/R^2`$, and let $`N\ge2`$. Every flat $`\mathrm{SU}(N)`$ connection on $`X`$ has the adjoint coexact gap $`4/R^2`$, except two, up to gauge equivalence, both on $`S^3/2I`$: $`Q'`$ in $`\mathrm{SU}(2)`$, with the gap $`36/R^2`$, and $`\mathrm{Sym}^2Q'`$ in $`\mathrm{SU}(3)`$, with the gap $`16/R^2`$.

*Proof.* Let $`R=1`$, let $`\rho`$ be the connection, and let $`\tau`$ be the complexification of its adjoint bundle, so $`\rho\otimes\rho^*=\mathbf1\oplus\tau`$. By (1) no eigenvalue is less than $`4`$, and $`4`$ has the multiplicity $`F_\tau(2)+3F_\tau(0)`$. If $`\rho`$ is reducible, then $`\rho\otimes\rho^*`$ contains $`\mathbf1`$ at least twice. So $`F_\tau(0)\ge1`$, and the gap is $`4`$.

Let $`\rho`$ be irreducible. Then $`F_\tau(0)=0`$, and $`\Gamma`$ is not cyclic, because $`N\ge2`$. So $`\Gamma`$ acts irreducibly on $`V_1=ℂ^2`$, and its McKay graph is an affine diagram of type $`D`$ or $`E`$, which has no multiple edges. Since $`V_1\otimes V_1=\mathbf1\oplus V_2`$ and $`V_1`$ is self-dual, every representation $`\sigma`$ of $`\Gamma`$ satisfies

```math
\dim\mathrm{Hom}_\Gamma(V_2,\sigma\otimes\sigma^*)
=\dim\mathrm{End}_\Gamma(V_1\otimes\sigma)-\dim\mathrm{End}_\Gamma(\sigma).
```

For $`\sigma=\mathbf1`$ this is $`0`$. For $`\sigma=\rho`$ it is the number of neighbours of $`\rho`$ in the McKay graph, less one, because $`V_1\otimes\rho`$ is the sum of the neighbours. So $`F_\tau(2)`$ is that number, less one, and the gap is $`4`$ unless $`\rho`$ is an end node of the graph, see Figure 4. The end nodes of affine $`D`$ and affine $`E_6`$ have rank $`1`$. Affine $`E_7`$ has one end node of higher rank, $`\sigma_2`$ on $`2O`$. Its determinant is $`\varepsilon`$, so it is not an $`\mathrm{SU}(2)`$ connection. Affine $`E_8`$ has two, $`Q'`$ and $`\mathrm{Sym}^2Q'`$, and they have determinant $`1`$ because $`2I`$ is perfect. For $`Q'`$ we have $`\tau=\mathrm{Sym}^2Q'`$. By the proof of Proposition 5.2 the restrictions of $`V_0,\ldots,V_5`$ are irreducible and different from $`\mathrm{Sym}^2Q'`$, and $`V_6`$ restricts to $`\mathrm{Sym}^2Q'\oplus(Q\otimes Q')`$. So the least $`m`$ with a multiplicity in (1) is $`6`$, and the gap is $`36`$. For $`\mathrm{Sym}^2Q'`$ we have $`\tau=\mathrm{Sym}^2Q'\oplus\mathrm{Sym}^4Q`$. None of $`V_0,\ldots,V_3`$ has a constituent in common with $`\tau`$, and $`V_4`$ restricts to $`\mathrm{Sym}^4Q`$. So the least $`m`$ with a multiplicity in (1) is $`4`$, and the gap is $`16`$. $`\square`$

For irreducible $`\mathrm{SU}(2)`$ connections this is [Shatto, Theorem 1.1], and the proof shows why the exception there is the only one: among all affine diagrams of type $`D`$ and $`E`$, $`Q'`$ is the only end node of rank $`2`$ with determinant $`1`$.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/fb-mckay.png?raw=true" width="71%" alt="The McKay graphs of D_n*, 2T, 2O and 2I with the rank at each node and the end nodes shaded. The end nodes of rank more than 1 are sigma_2 on 2O, Sym2 Q' on 2I with the gap 16/R^2 and Q' on 2I with the gap 36/R^2"></p>

**Figure 4.** The McKay graphs of the $`\Gamma\subset\mathrm{SU}(2)`$ that are not cyclic, with the rank of each irreducible representation at its node and the end nodes shaded. An irreducible flat $`\mathrm{SU}(N)`$ connection with $`N\ge2`$ has the adjoint coexact gap $`4/R^2`$ unless it is an end node. Three end nodes have rank more than $`1`$. One of them, $`\sigma_2`$, has determinant $`\varepsilon`$, so it is not an $`\mathrm{SU}(2)`$ connection. The other two, $`\mathrm{Sym}^2Q'`$ and $`Q'`$, are the exceptions in Proposition 7.1, and their gaps are $`16/R^2`$ and $`36/R^2`$.

---

## 8. Orientation

We turn to operators that use the orientation. An operator is *natural for* $`\mathrm{SO}(d+1)`$ if it is as in §2, with $`\mathrm{SO}(d+1)`$ in place of $`\mathrm O(d+1)`$. For even $`d`$ every element of $`\Gamma`$ has a real eigenvalue, so its square has the eigenvalue $`1`$ and is $`1`$. Then $`X`$ is $`S^d`$ or $`ℝℙ^d`$, and $`ℝℙ^d`$ is not orientable. For odd $`d`$ an element of $`\mathrm O(d+1)`$ of determinant $`-1`$ has the eigenvalue $`1`$. So $`\Gamma`$ lies in $`\mathrm{SO}(d+1)`$, and these operators descend to $`X`$.

Do they determine more? For $`d\equiv3\pmod4`$ the list of Theorem 1.1 stays the same, and for $`d\equiv1\pmod4`$ it grows. The reason is one determinant. For odd $`d`$ an element of $`\Gamma`$ rotates $`(d+1)/2`$ orthogonal planes, and reflecting each plane in a line conjugates it to its inverse. This map has the determinant $`(-1)^{(d+1)/2}`$. For $`d\equiv3\pmod4`$ that is $`1`$, so an element and its inverse stay conjugate in $`\mathrm{SO}(d+1)`$. So do the other pairs that the proof of Theorem 1.1 uses. For $`d\equiv1\pmod4`$ it is $`-1`$, and the conjugacy can be lost.

> **Proposition 8.1.** **(a)** Let $`d\equiv3\pmod 4`$. Theorem 1.1 stays true, its last sentence included, with $`\mathrm{SO}(d+1)`$ in place of $`\mathrm O(d+1)`$ in (iii) and in the definition of natural operators.
>
> **(b)** For every $`d\equiv1\pmod 4`$ with $`d\ge5`$ this fails. Put $`m=(d+1)/2`$, let $`ℤ_3`$ act on $`S^d\subset ℂ^m`$ by scalars, and let $`L`$ be a nontrivial flat line bundle over $`S^d/ℤ_3`$. No two different elements of $`ℤ_3`$ are conjugate in $`\mathrm{SO}(d+1)`$, although $`S^d/ℤ_3`$ is not on the list in (iv). No natural operator separates $`L`$ from $`\bar L`$. The operator $`\mathrm i\ast\mathrm d`$ on coclosed forms of degree $`m-1`$ is natural for $`\mathrm{SO}(d+1)`$. Its lowest positive eigenvalue on $`S^d`$ is $`m`$, and the multiplicities of $`m`$ on $`L`$ and on $`\bar L`$ differ by $`3^{(d-1)/4}`$. The spectrum of this operator and the function spectrum together determine every flat unitary bundle over $`S^d/ℤ_3`$.
>
> **(c)** Let $`d\equiv1\pmod4`$. The operators natural for $`\mathrm{SO}(d+1)`$ determine every flat unitary bundle over $`X`$ exactly when $`\Gamma`$ is cyclic and no two different elements of $`\Gamma`$ are conjugate in $`\mathrm{SO}(d+1)`$.

An example of an operator in (a) is $`\ast\mathrm d`$ on coclosed forms of degree $`(d-1)/2`$, which is the curl in dimension three.

*Proof.* (a) The first formula of Lemma 2.1 and Lemma 3.1 hold with $`\mathrm{SO}(d+1)`$ in place of $`\mathrm O(d+1)`$, by the same proofs. So in the proof of Theorem 1.1 only the step from (iii) to (iv) has to be looked at again. It used conjugacy in $`\mathrm O(d+1)`$ for three kinds of pairs, and each of them is conjugate in $`\mathrm{SO}(d+1)`$.

*An element $`\gamma`$ of $`\Gamma`$ and its inverse.* Decompose $`ℝ^{d+1}`$ into $`(d+1)/2`$ orthogonal planes that $`\gamma`$ rotates, and reflect each plane in a line. This conjugates $`\gamma`$ to $`\gamma^{-1}`$, and the determinant is $`1`$ because $`(d+1)/2`$ is even. The fact is known [Gongopadhyay, Theorem 3.5].

*The elements $`y`$, $`xy`$ and $`x_0`$ of Step 3 of that proof.* Step 3 used the conjugacy of elements of order $`4`$ only for these. Conjugation by $`y`$, and by $`xy`$, takes $`x_0`$ to $`x_0^{-1}=-x_0`$. So $`x_0`$ anticommutes with $`y`$ and with $`xy`$. Let $`I`$ and $`J`$ be orthogonal matrices with $`I^2=J^2=-1`$ and $`IJ=-JI`$, and put $`K=(I+J)/\sqrt2`$. Then $`K`$ is skew-symmetric with $`K^2=-1`$, so it is orthogonal with determinant $`1`$, and $`KIK^{-1}=J`$. Hence $`x_0`$ is conjugate in $`\mathrm{SO}(d+1)`$ to $`y`$ and to $`xy`$.

*The elements $`g`$ and $`g^2`$ of Step 4 of that proof, when $`a=b`$.* Up to conjugation by unit quaternions in each coordinate, which lies in $`\mathrm{SO}(d+1)`$, $`g`$ acts on $`ℝ^{d+1}=ℍ^a\oplus ℍ^a`$ by left multiplication by $`(q,q^2)`$, where $`q`$ is a unit quaternion of order $`5`$. So $`g^2`$ acts by $`(q^2,q^4)`$. Since $`q^4=q^{-1}`$ is conjugate to $`q`$ among the unit quaternions, $`g^2`$ is conjugate to $`(q^2,q)`$. Exchanging the two copies of $`ℍ^a`$ turns this into $`(q,q^2)`$, and the exchange has determinant $`1`$ because $`ℍ^a`$ has even real dimension.

(b) Let $`g`$ be the generator of $`ℤ_3`$ that multiplies $`ℂ^m`$ by $`\omega=\mathrm e^{2\pi\mathrm i/3}`$. A real linear map $`T`$ with $`TgT^{-1}=g^{-1}`$ is antilinear. So $`T`$ is complex conjugation on $`ℂ^m`$ followed by a complex linear map. The first has determinant $`(-1)^m=-1`$, since $`m`$ is odd, and the second has positive real determinant. So $`g`$ and $`g^{-1}`$ are not conjugate in $`\mathrm{SO}(d+1)`$. They have the same $`p`$, so by Lemma 2.1 no natural operator separates $`L`$ from $`\bar L`$.

For $`d\equiv1\pmod4`$ the operator $`\mathrm i\ast\mathrm d`$ is self-adjoint, and on $`S^d`$ its nonzero eigenvalues are $`\pm(m+k)`$ with $`k=0,1,2,\ldots`$ [Bär19, Theorem 5.2]. We describe the eigenforms for $`\pm m`$. Let $`\star`$ be the Hodge star of $`ℝ^{d+1}`$. Since $`m`$ is odd, $`\star^2=-1`$ on $`m`$-forms. Let $`\Lambda_+`$ and $`\Lambda_-`$ be the eigenspaces of $`\star`$ on $`\Lambda^mℂ^{d+1}`$ for the eigenvalues $`\mathrm i`$ and $`-\mathrm i`$, regarded as spaces of constant $`m`$-forms on $`ℝ^{d+1}`$. For a constant $`m`$-form $`\beta`$ let $`\iota_x\beta`$ be its contraction with the position vector, restricted to $`S^d`$. Then $`\mathrm d(\iota_x\beta)`$ is $`m`$ times the restriction of $`\beta`$, and the star on $`S^d`$ takes the restriction of $`\beta`$ to $`\iota_x(\star\beta)`$, up to a sign that depends only on $`d`$. If $`\iota_x\beta=0`$ for every $`x`$, then $`\beta=0`$. An eigenform of $`\mathrm i\ast\mathrm d`$ for a nonzero eigenvalue is coclosed. So $`\iota_x`$ embeds $`\Lambda_+`$ and $`\Lambda_-`$ in the eigenspaces of $`\mathrm i\ast\mathrm d`$ for $`m`$ and $`-m`$, in one order or the other. Each of $`\Lambda_\pm`$ has dimension $`\frac12\binom{2m}m`$, which is the multiplicity of $`\pm m`$ in [Bär19, Theorem 5.2]. So the embeddings are onto. They commute with $`\mathrm{SO}(d+1)`$. The same map in dimension three is in [Bär19, Lemma 5.10].

We compare the characters of $`\Lambda_+`$ and $`\Lambda_-`$ at $`g`$. In the complexification of the $`j`$th coordinate plane of $`ℂ^m`$ let $`f_j`$ and $`\bar f_j`$ be eigenvectors of $`g`$ with the eigenvalues $`\omega`$ and $`\bar\omega`$. The products over $`j=1,\ldots,m`$ of one of $`1`$, $`f_j`$, $`\bar f_j`$ and $`f_j\wedge\bar f_j`$ form a basis of $`\Lambda ℂ^{d+1}`$ that consists of eigenvectors of $`g`$. Up to signs that depend only on the degrees, $`\star`$ is the product of the stars of the $`m`$ planes. The star of a plane multiplies $`f_j`$ and $`\bar f_j`$ by opposite numbers, and it exchanges $`1`$ and $`f_j\wedge\bar f_j`$ up to factors. So $`\star`$ takes a product to a multiple of the one in which $`1`$ and $`f_j\wedge\bar f_j`$ are exchanged for every $`j`$. Only the $`2^m`$ products with $`f_j`$ or $`\bar f_j`$ for every $`j`$ are eigenvectors of $`\star`$. The eigenvalue is $`\pm\mathrm i(-1)^n`$, where $`n`$ is the number of factors $`\bar f_j`$, and the sign is the same for all $`2^m`$ products. The others do not contribute to the trace of $`\star g`$ on $`\Lambda^mℂ^{d+1}`$. This trace is $`\mathrm i`$ times the difference of the two characters at $`g`$. So the difference is

```math
\pm\sum_{n=0}^m\binom mn(-1)^n\omega^{m-n}\bar\omega^n
=\pm(\omega-\bar\omega)^m=\pm(\mathrm i\sqrt3)^m.
```

Let the characters of $`ℤ_3`$ that take $`g`$ to $`\omega`$ and to $`\bar\omega`$ occur $`n_1`$ and $`n_2`$ times in $`\Lambda_+`$. Since $`\star`$ is real, complex conjugation exchanges $`\Lambda_+`$ and $`\Lambda_-`$, and it exchanges the two characters. So they occur $`n_2`$ and $`n_1`$ times in $`\Lambda_-`$, and the trivial character occurs equally often in both. The difference at $`g`$ is therefore $`(n_1-n_2)(\omega-\bar\omega)=(n_1-n_2)\,\mathrm i\sqrt3`$. This gives

```math
\lvert n_1-n_2\rvert=3^{(m-1)/2}=3^{(d-1)/4}.
```

By the first formula of Lemma 2.1 the multiplicities of $`m`$ on $`L`$ and on $`\bar L`$ are $`n_1`$ and $`n_2`$ in one order or the other.

For the last sentence, let $`E`$ be a flat unitary bundle over $`S^d/ℤ_3`$. The function spectrum gives the rank of $`E`$, by the pole at $`z=1`$ in Lemma 2.1, and the multiplicity of the trivial bundle in $`E`$, which is that of the eigenvalue $`0`$. So it gives the sum of the multiplicities of $`L`$ and $`\bar L`$. The multiplicity of the eigenvalue $`m`$ then gives each of them, because $`n_1\ne n_2`$.

(c) The first formula of Lemma 2.1 and Lemma 3.1 hold with $`\mathrm{SO}(d+1)`$ in place of $`\mathrm O(d+1)`$. So if two elements of $`\Gamma`$ are conjugate in $`\mathrm{SO}(d+1)`$ but not in $`\Gamma`$, then two different flat bundles have the same spectrum for every operator natural for $`\mathrm{SO}(d+1)`$. Suppose that there are no two such elements. Every irreducible representation of $`\mathrm{SO}(d+1)`$ occurs in the sections of some bundle $`W`$, and the identity on one copy of it is natural for $`\mathrm{SO}(d+1)`$. By Lemma 2.1 the multiplicities for $`E_\tau`$ then give the sum of $`\chi\,\chi_\tau`$ over $`\Gamma`$ for every character $`\chi`$ of $`\mathrm{SO}(d+1)`$. The characters separate the conjugacy classes of $`\mathrm{SO}(d+1)`$ and span an algebra, so these sums determine the sum of $`\chi_\tau`$ over the elements of $`\Gamma`$ in each class of $`\mathrm{SO}(d+1)`$. These elements form one class of $`\Gamma`$, so $`\chi_\tau`$ is determined. When $`\Gamma`$ is cyclic, the condition says that no two different elements of $`\Gamma`$ are conjugate in $`\mathrm{SO}(d+1)`$.

It remains to find, when $`\Gamma`$ is not cyclic, two elements that are conjugate in $`\mathrm{SO}(d+1)`$ but not in $`\Gamma`$. Put $`m=(d+1)/2`$, which is odd. The representation of $`\Gamma`$ on $`ℝ^{d+1}`$ is the real space of a unitary representation on $`ℂ^m`$ [Gilkey, Introduction]. Since $`d\equiv1\pmod4`$, the Sylow subgroups of $`\Gamma`$ are cyclic [CL26, §1]. So $`\Gamma`$ is generated by two elements $`A`$ and $`B`$ with

```math
A^a=B^n=1,\qquad BAB^{-1}=A^r,
```

where $`(r-1)n`$ is prime to $`a`$. Let $`e`$ be the order of $`r`$ modulo $`a`$. Then $`e`$ divides $`n`$, and every prime divisor of $`e`$ divides $`q=n/e`$ [CL26, Lemmas 2.1 and 2.2]. We have $`e>1`$, because $`\Gamma`$ is not cyclic. We show that $`B`$ and $`B^{1+q}`$ are such elements.

They are not conjugate in $`\Gamma`$. Since $`r-1`$ is prime to $`a`$, the commutator subgroup of $`\Gamma`$ is $`\langle A\rangle`$, and the quotient is cyclic of order $`n`$, generated by the image of $`B`$. There $`B`$ and $`B^{1+q}`$ have different images, because $`n`$ does not divide $`q`$.

They are conjugate in $`\mathrm U(m)`$, which lies in $`\mathrm{SO}(d+1)`$. The elements $`A`$ and $`B^e`$ commute. Let $`v\in ℂ^m`$ be an eigenvector of both, with $`Av=\alpha v`$ and $`B^ev=\beta v`$. Then $`B^{-j}v`$ is an eigenvector of $`A`$ with the eigenvalue $`\alpha^{r^j}`$. No power of $`A`$ but $`1`$ has the eigenvalue $`1`$, so $`\alpha`$ is a primitive $`a`$th root of unity, and these eigenvalues are different for $`0\le j<e`$. So the vectors $`B^{-j}v`$ with $`0\le j<e`$ span an invariant subspace $`U`$ of rank $`e`$. On $`U`$ we have $`B^e=\beta`$, and $`B`$ permutes $`e`$ independent lines cyclically. So the eigenvalues of $`B`$ on $`U`$ are the $`e`$ different $`e`$th roots of $`\beta`$. In the same way, $`\beta`$ is a primitive $`q`$th root of unity. If $`\mu^e=\beta`$, then $`(\mu^{1+q})^e=\beta^{1+q}=\beta`$. So the map $`\mu\mapsto\mu^{1+q}`$ takes the $`e`$th roots of $`\beta`$ to $`e`$th roots of $`\beta`$. It is injective on them, because they are $`n`$th roots of unity, and $`1+q`$ is prime to $`n`$: every prime divisor of $`n=eq`$ divides $`q`$. Hence $`B`$ and $`B^{1+q}`$ have the same eigenvalues on $`U`$. Since $`ℂ^m`$ is a sum of such subspaces, they are conjugate in $`\mathrm U(m)`$. $`\square`$

For $`d=5`$ the multiplicities of the eigenvalue $`3`$ on $`L`$ and $`\bar L`$ are $`3`$ and $`6`$, in one order or the other. Indeed $`g`$ acts on $`\Lambda^3ℂ^6`$ with the eigenvalues $`1`$, $`\omega`$ and $`\bar\omega`$, of multiplicities $`2`$, $`9`$ and $`9`$, so $`n_1+n_2=9`$.

The condition in (c) depends on more than the group. If $`ℤ_7`$ acts on $`S^5\subset ℂ^3`$ with the weights $`(1,1,1)`$, no two different elements are conjugate in $`\mathrm{SO}(6)`$. With the weights $`(1,2,4)`$, a generator and its square are.

---

## 9. Open questions

A natural operator hears a flat bundle only through sums of its character, over elements that it cannot tell apart. Theorem 1.1 says when nothing is lost in these sums, and the list is short. Spin structures make it longer in dimension three, and orientation does when $`d\equiv1\pmod4`$. Three questions are left.

1. In higher dimensions, over which $`X`$ do the Dirac operators of all spin structures determine every flat unitary bundle?
2. Off the list of Theorem 1.1, which flat bundles do the natural operators still determine? In dimension seven they do not determine a flat line bundle among the flat line bundles, even up to isometries and complex conjugation (Proposition 3.2). Do the natural operators determine an irreducible flat bundle among the irreducible ones, up to isometries and complex conjugation, in dimension three? The function spectrum alone does not. In the example after the proof of Theorem 1.1 it is the same for two flat line bundles that the coexact spectrum separates.
3. Over which spherical space forms does the function spectrum determine every flat orthogonal bundle? Section 5 answers this for $`\Gamma\subset\mathrm{SU}(2)`$.

---

## References

- **[AE]** A. Aizenbud and I. Entova-Aizenbud, McKay trees. *Algebr. Comb.* **6** (2023), 513–531, [doi:10.5802/alco.270](https://doi.org/10.5802/alco.270).
- **[Bär19]** C. Bär, The curl operator on odd-dimensional manifolds. *J. Math. Phys.* **60** (2019), 031501, [doi:10.1063/1.5082528](https://doi.org/10.1063/1.5082528).
- **[Bär96]** C. Bär, The Dirac operator on space forms of positive curvature. *J. Math. Soc. Japan* **48** (1996), 69–83, [doi:10.2969/jmsj/04810069](https://doi.org/10.2969/jmsj/04810069).
- **[Brown]** K. S. Brown, *Cohomology of Groups*. Springer, New York, 1982, [doi:10.1007/978-1-4684-9327-6](https://doi.org/10.1007/978-1-4684-9327-6).
- **[Cisneros]** J. L. Cisneros-Molina, The $`\eta`$-invariant of twisted Dirac operators of $`S^3/\Gamma`$. *Geom. Dedicata* **84** (2001), 207–228, [doi:10.1023/A:1010327117086](https://doi.org/10.1023/A:1010327117086).
- **[CL25]** M. Cekić and T. Lefeuvre, Isospectral connections, ergodicity of frame flows, and polynomial maps between spheres. *Ann. Sci. Éc. Norm. Supér.* **58** (2025), 203–229, [doi:10.24033/asens.2604](https://doi.org/10.24033/asens.2604).
- **[CL26]** M. Colantonio and E. A. Lauret, The fundamental group of a spherical space form is not audible. *Doc. Math.* (2026), [doi:10.4171/DM/1102](https://doi.org/10.4171/DM/1102).
- **[CMT]** B. Ćaćić, M. Marcolli and K. Teh, Coupling of gravity to matter, spectral action and cosmic topology. *J. Noncommut. Geom.* **8** (2014), 473–504, [doi:10.4171/JNCG/162](https://doi.org/10.4171/JNCG/162).
- **[Conrad]** K. Conrad, Generalized quaternions. Lecture notes, [kconrad.math.uconn.edu/blurbs/grouptheory/genquat.pdf](https://kconrad.math.uconn.edu/blurbs/grouptheory/genquat.pdf).
- **[CP]** G. Cornelissen and N. Peyerimhoff, *Twisted Isospectrality, Homological Wideness, and Isometry*. Springer, Cham, 2023, [doi:10.1007/978-3-031-27704-7](https://doi.org/10.1007/978-3-031-27704-7); [arXiv:2107.00253](https://arxiv.org/abs/2107.00253).
- **[DC]** J. S. Dowker and P. Chang, Analytic torsion on spherical factors and tessellations. Preprint (2009), [arXiv:0904.0744](https://arxiv.org/abs/0904.0744).
- **[Dowker]** J. S. Dowker, Group theory aspects of spectral problems on spherical factors. Preprint (2009), [arXiv:0907.1309](https://arxiv.org/abs/0907.1309).
- **[Gilkey]** P. B. Gilkey, The eta invariant and the $`K`$-theory of odd dimensional spherical space forms. *Invent. Math.* **76** (1984), 421–453, [doi:10.1007/BF01388468](https://doi.org/10.1007/BF01388468).
- **[Gongopadhyay]** K. Gongopadhyay, Conjugacy classes in Möbius groups. *Geom. Dedicata* **151** (2011), 245–258, [doi:10.1007/s10711-010-9531-6](https://doi.org/10.1007/s10711-010-9531-6).
- **[Ikeda]** A. Ikeda, On the spectrum of a Riemannian manifold of positive constant curvature. *Osaka J. Math.* **17** (1980), 75–93.
- **[IT]** A. Ikeda and Y. Taniguchi, Spectra and eigenforms of the Laplacian on $`S^n`$ and $`P^n(ℂ)`$. *Osaka J. Math.* **15** (1978), 515–546.
- **[Kuwabara]** R. Kuwabara, Isospectral connections on line bundles. *Math. Z.* **204** (1990), 465–473, [doi:10.1007/BF02570886](https://doi.org/10.1007/BF02570886).
- **[Lauret]** E. A. Lauret, Spectra of orbifolds with cyclic fundamental groups. *Ann. Global Anal. Geom.* **50** (2016), 1–28, [doi:10.1007/s10455-016-9498-0](https://doi.org/10.1007/s10455-016-9498-0).
- **[LMR15]** E. A. Lauret, R. J. Miatello and J. P. Rossetti, Representation equivalence and $`p`$-spectrum of constant curvature space forms. *J. Geom. Anal.* **25** (2015), 564–591, [doi:10.1007/s12220-013-9439-0](https://doi.org/10.1007/s12220-013-9439-0).
- **[LMR16]** E. A. Lauret, R. J. Miatello and J. P. Rossetti, Non-strongly isospectral spherical space forms. In *Mathematical Congress of the Americas*, Contemp. Math. **656**, Amer. Math. Soc., Providence, 2016, 95–118, [doi:10.1090/conm/656/13104](https://doi.org/10.1090/conm/656/13104).
- **[McKay]** J. McKay, Graphs, singularities, and finite groups. *Proc. Sympos. Pure Math.* **37** (1980), 183–186, [doi:10.1090/pspum/037/604577](https://doi.org/10.1090/pspum/037/604577).
- **[Meierfrankenfeld]** U. Meierfrankenfeld, Perfect Frobenius complements. *Arch. Math.* **79** (2002), 19–26, [doi:10.1007/s00013-002-8279-0](https://doi.org/10.1007/s00013-002-8279-0).
- **[Pesce95]** H. Pesce, Variétés hyperboliques et elliptiques fortement isospectrales. *J. Funct. Anal.* **134** (1995), 363–391, [doi:10.1006/jfan.1995.1150](https://doi.org/10.1006/jfan.1995.1150).
- **[Pesce96]** H. Pesce, Représentations relativement équivalentes et variétés riemanniennes isospectrales. *Comment. Math. Helv.* **71** (1996), 243–268, [doi:10.1007/BF02566419](https://doi.org/10.1007/BF02566419).
- **[RR]** S. S. Rau and S. Reddy, Isospectral flat connexions. *Bol. Soc. Parana. Mat.* **31** (2013), 279–281, [doi:10.5269/bspm.v31i2.16758](https://doi.org/10.5269/bspm.v31i2.16758).
- **[Shatto]** B. Shatto, Coexact spectral gaps and McKay distance for flat bundles on homogeneous spherical space forms. *J. Geom. Symmetry Phys.* **79** (2027), 89–105, to appear. Statement numbers cited here are those of [its page](coexact-gap.md).
- **[Sunada85]** T. Sunada, Riemannian coverings and isospectral manifolds. *Ann. of Math.* **121** (1985), 169–186, [doi:10.2307/1971195](https://doi.org/10.2307/1971195).
- **[Sunada87]** T. Sunada, Number theoretic analogues in spectral geometry. In *Differential Geometry and Differential Equations*, C. Gu, M. Berger and R. L. Bryant (eds.), Lecture Notes in Math. **1255**, Springer, Berlin, 1987, 96–108, [doi:10.1007/BFb0077685](https://doi.org/10.1007/BFb0077685).
- **[Wolf]** J. A. Wolf, *Spaces of Constant Curvature*. Sixth edition, AMS Chelsea Publishing, Providence, 2011, [doi:10.1090/chel/372](https://doi.org/10.1090/chel/372).
- **[Zassenhaus]** H. Zassenhaus, Über endliche Fastkörper. *Abh. Math. Sem. Univ. Hamburg* **11** (1935), 187–220, [doi:10.1007/BF02940723](https://doi.org/10.1007/BF02940723).

---

## Citation

```
Shatto, B. (2026).
Hearing Flat Bundles on Spherical Space Forms.
SSRN.
https://ssrn.com/abstract=7870379
```

---

| **[`<back`](/files/framework/files/bedrock/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
