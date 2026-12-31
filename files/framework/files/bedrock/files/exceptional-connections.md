<a id="top"></a>
| **[`<back`](/files/framework/files/bedrock/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# 💎 Exceptional Connections

<img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/exceptional_connections.png?raw=true" width="100%" alt="Exceptional Connections">

Which flat connections on a spherical three-manifold have a large spectral gap? The gap is the least eigenvalue of d<sup>∗</sup>d on coexact one-forms with values in the adjoint bundle, and we allow all compact connected gauge groups with a simple Lie algebra. For curvature 1/⁠<i>R</i><sup>2</sup> the gap is 4/⁠<i>R</i><sup>2</sup>, except in four cases, where it is 36/⁠<i>R</i><sup>2</sup> or 16/⁠<i>R</i><sup>2</sup>. Three of the four live on the Poincaré homology sphere and its quotients. On the round <i>S</i><sup>3</sup> the left- and the right-invariant one-forms share the least eigenvalue, and only these four have neither in their spectrum. This is a fact about finite groups, and two more results rest on it. On quotients of <i>S</i><sup>3</sup> = SU(2) by finite groups Γ of left translations, the gaps of the four are more than 9/⁠4 times as large as all others in every left-invariant metric. And if an anti-self-dual instanton on an asymptotically locally Euclidean end ℂ<sup>2</sup>/⁠Γ approaches one of the four, its curvature is <i>O</i>(|⁠<i>z</i>|⁠<sup>−10</sup>) or <i>O</i>(|⁠<i>z</i>|⁠<sup>−8</sup>), while for every other flat limit the best exponent is at most 6. The exponents 10 and 8 are attained on some of Kronheimer's complete spaces.

---

## 1. Introduction

The Poincaré homology sphere has three flat SU(2) connections, up to gauge equivalence. One is trivial. The other two are twins: each becomes the other when √5 is replaced by −√5. But they are not equally easy to leave. A flat connection has no energy. A small change of it costs some, unless it only changes the gauge, and the least cost is measured by an eigenvalue, the gap of the connection. In the round metric the trivial connection and one of the twins have the same gap. The gap of the other twin is nine times as large.

Is this an accident? We look at all flat connections on all quotients of the round three-sphere, for every compact connected gauge group with a simple Lie algebra. Once the radius is fixed, nearly all of them have the same gap. Up to coverings there are four exceptions, all with a larger gap, and this paper is about them. On the quotients by left translations two more things set them apart. When the sphere is stretched, their gaps stay above all others. And no other flat connection forces an instanton that approaches it to fade so fast. After the theorems we say who needs such numbers.

Let <i>Y</i> be a *spherical three-manifold*, that is, a closed connected three-manifold of constant positive curvature, and let <i>G</i> be a compact connected Lie group whose Lie algebra is simple. We regard <i>π</i><sub>1</sub>(<i>Y</i>) as a group of isometries of the universal covering <i>S</i><sup>3</sup> of <i>Y</i>, and in suitable coordinates it lies in U(2), see §2.1. We identify a flat <i>G</i> connection on <i>Y</i> with its holonomy <i>ρ</i>: <i>π</i><sub>1</sub>(<i>Y</i>) → <i>G</i>. Its *gap* is the least eigenvalue of d<sup>∗</sup>d on the coexact one-forms with values in the adjoint bundle of <i>ρ</i>. To first order, adding an exact one-form to the connection only changes the gauge. Adding a coexact one costs energy, and the gap says how much at least, see §2.3.

Let 2<i>I</i> and 2<i>O</i> in SU(2) be the binary icosahedral and the binary octahedral group, of orders 120 and 48. They are the preimages of the rotation groups of the icosahedron and of the cube. Let <i>Q</i>′ be the Galois conjugate of the inclusion of 2<i>I</i> in SU(2). The Poincaré homology sphere is <i>S</i><sup>3</sup>/⁠2<i>I</i>. As homomorphisms 2<i>I</i> → SU(2), its three flat connections are the trivial one, the inclusion and <i>Q</i>′.

> **Theorem 1.1.** Let <i>Y</i> have curvature 1/⁠<i>R</i><sup>2</sup>. Every flat <i>G</i> connection on <i>Y</i> has the gap 4/⁠<i>R</i><sup>2</sup>, except, up to gauge equivalence, in the four cases of Table 1.

**Table 1.** The four exceptions. In the first three rows <i>k</i> ≥ 1 is prime to 30, in the last it is prime to 6. The group ℤ<sub><i>k</i></sub> consists of scalars, and all four holonomies are trivial on it. In the first two rows the holonomy in SO(3) or PU(3) is the one shown, followed by the projection.

| <i>π</i><sub>1</sub>(<i>Y</i>) | <i>G</i> | holonomy on 2<i>I</i> or 2<i>O</i> | gap |
|:---|:---|:---|:---|
| 2<i>I</i> × ℤ<sub><i>k</i></sub> | SU(2) or SO(3) | <i>Q</i>′ | 36/⁠<i>R</i><sup>2</sup> |
| 2<i>I</i> × ℤ<sub><i>k</i></sub> | SU(3) or PU(3) | Sym<sup>2</sup><i>Q</i>′ | 16/⁠<i>R</i><sup>2</sup> |
| 2<i>I</i> × ℤ<sub><i>k</i></sub> | G<sub>2</sub> | Sym<sup>2</sup><i>Q</i>′ followed by SU(3) ⊂ G<sub>2</sub> | 16/⁠<i>R</i><sup>2</sup> |
| 2<i>O</i> × ℤ<sub><i>k</i></sub> | SO(3) | 2<i>O</i> → <i>S</i><sub>4</sub> → <i>S</i><sub>3</sub> ⊂ O(2) ⊂ SO(3) | 16/⁠<i>R</i><sup>2</sup> |

What do these four have in common? On the round sphere the coexact one-forms with the least eigenvalue come from the constant two-forms on ℝ<sup>4</sup>: we contract such a form with the radial vector field and restrict the result to the sphere. So the gap of <i>ρ</i> is 4/⁠<i>R</i><sup>2</sup> exactly when there is a constant two-form on ℝ<sup>4</sup> with values in the Lie algebra of <i>G</i> that is not zero and that is invariant under <i>π</i><sub>1</sub>(<i>Y</i>). Here <i>π</i><sub>1</sub>(<i>Y</i>) acts on ℝ<sup>4</sup> by isometries and on the Lie algebra through <i>ρ</i>. The four exceptions are the only flat connections for which there is no such form.

For the other theorems we need more than the least eigenvalue. Let Γ = <i>π</i><sub>1</sub>(<i>Y</i>) lie in SU(2). The coexact one-forms on the round sphere come in levels, one for each irreducible representation of SU(2), and we number them 0, 1, 2, …. For a flat connection on <i>S</i><sup>3</sup>/⁠Γ only some of the levels occur. Level <i>m</i> does when the representation of SU(2) of dimension <i>m</i> + 1 and the adjoint representation of <i>ρ</i> have a common constituent, as representations of Γ, see §2.4. The least eigenvalue 4/⁠<i>R</i><sup>2</sup> belongs to level 0 and to level 2, and to no other level. So the four exceptions are the only flat connections for which neither of these two occurs (Proposition 3.2). This one fact is behind our first three theorems. It also explains the numbers in the table: the lowest level that occurs is 6 for <i>Q</i>′ and 4 for the other three, and from level 2 on the least eigenvalue of level <i>m</i> is <i>m</i><sup>2</sup>/⁠<i>R</i><sup>2</sup>.

For the groups SU(<i>N</i>) and PU(<i>N</i>) a picture shows why the exceptions are so rare. Here a flat connection comes from a unitary representation of Γ of rank <i>N</i>. If the representation is reducible, level 0 occurs. If it is irreducible, it is a node of the McKay graph of Γ, an affine Dynkin diagram, and level 2 occurs once less often than this node has neighbours. So the exceptions are the ends of the graph that have rank at least two. Only the graphs of 2<i>O</i> and 2<i>I</i> have such ends, one for 2<i>O</i> and two for 2<i>I</i>, see Figure 1. The exception in G<sub>2</sub> comes from one of these three, because SU(3) is a subgroup of G<sub>2</sub>.

That there are no others, for any <i>G</i>, is the main work of §3. For SO(<i>N</i>) and Sp(<i>N</i>) the graph helps again. For the rest the main tool is a bound of Serre for the traces of inner automorphisms. The representations that avoid the levels 0 and 2 have negative traces at some rotations, so only few copies of them fit into the adjoint representation.

So what we saw on the Poincaré homology sphere is no accident. Three of the four exceptions live there, or on its quotients by the groups ℤ<sub><i>k</i></sub>, and when <i>G</i> is simply connected there are no others.

Theorem 1.1 is about round spheres. What happens to the gaps when we stretch the sphere? The group SU(2) is itself a three-sphere, and a finite subgroup Γ acts on it by left translations. These are isometries of every left-invariant metric on SU(2), and each of these metrics gives one on the quotient <i>S</i><sup>3</sup>/⁠Γ. Which levels occur does not depend on the metric, so the four connections are still the only ones without the levels 0 and 2. But the eigenvalues move, and unless Γ is cyclic, the other connections no longer share one gap. We compare all of them with the inclusion of Γ in SU(2), which is itself a flat connection.

> **Theorem 1.2.** Let a finite subgroup Γ of SU(2) act on <i>S</i><sup>3</sup> = SU(2) by left translations, and give <i>S</i><sup>3</sup>/⁠Γ the metric that comes from a left-invariant metric on <i>S</i><sup>3</sup>. No flat <i>G</i> connection on <i>S</i><sup>3</sup>/⁠Γ has a larger gap than the inclusion of Γ in SU(2), except, up to gauge equivalence, the four of Table 1 with <i>k</i> = 1. The gap of <i>Q</i>′ is more than 4 and at most 9 times that of the inclusion. The gaps of the other three are more than $`\frac94`$ and at most $`\frac98(2+\sqrt3)=4.19\ldots`$ times that of the inclusion. All four constants are best possible.

Figure 2 shows the gaps for one family of these metrics. It matters that the group acts from the left: when a group acts from the right, or from both sides, other connections can stand out on stretched spheres (§§6.1 and 6.2). The four connections stay exceptional in all metrics that are close to a left-invariant one (§6.3). But they are not exceptional in every metric: on <i>S</i><sup>3</sup>/⁠2<i>I</i> and on <i>S</i><sup>3</sup>/⁠2<i>O</i> there are metrics in which the trivial connection has a larger gap than they have (Proposition 6.4).

The four connections also stand out as limits of instantons. Let Γ ⊂ SU(2) be finite, and take the <i>z</i> ∈ ℂ<sup>2</sup> with |⁠<i>z</i>|⁠ &gt; <i>r</i><sub>0</sub>, modulo Γ, with a metric that approaches the flat one at least as fast as some power |⁠<i>z</i>|⁠<sup>−<i>s</i></sup> with <i>s</i> &gt; 0, see §5.1 for the precise condition. Such a metric is called asymptotically locally Euclidean. We call the space an *end* ℂ<sup>2</sup>/⁠Γ. An *instanton* on it, that is, an anti-self-dual <i>G</i> connection of finite energy, approaches a flat <i>G</i> connection on <i>S</i><sup>3</sup>/⁠Γ as |⁠<i>z</i>|⁠ → ∞, its *flat limit*. How fast does its curvature fade?

> **Theorem 1.3.** Let Γ be a finite subgroup of SU(2) and <i>ρ</i> a flat <i>G</i> connection on <i>S</i><sup>3</sup>/⁠Γ. There is a largest number <i>e</i> such that on every end ℂ<sup>2</sup>/⁠Γ all anti-self-dual <i>G</i> connections of finite energy with the flat limit <i>ρ</i> have curvature <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i></sup>). Up to gauge equivalence, it is 10 for <i>Q</i>′, 8 for the other three connections of Table 1 with <i>k</i> = 1, and at most 6 for all others.

These exponents come from the levels, too. Far out the equation for an instanton is nearly linear, and for every level <i>m</i> that occurs for <i>ρ</i> the linear equation has solutions with a curvature of the size |⁠<i>z</i>|⁠<sup>−<i>m</i>−4</sup>. The lowest of these levels sets the exponent. As before it is 6 for <i>Q</i>′ and 4 for the other three exceptions, and for all other connections it is at most 2. Adding 4 gives the numbers in the theorem. The exponent is not the gap in another form, though. Both come from the curl, whose square is d<sup>∗</sup>d on coexact one-forms: the gap belongs to its eigenvalue of least absolute value, and the exponent to its least positive one, see Table 2. For SU(<i>N</i>) and PU(<i>N</i>) we can say more: the exponent is 4 if the unitary representation is reducible and 6 if it is irreducible, except for the three that are ends of McKay graphs (§§3.2 and 5.3).

The theorem only looks at the end. On a complete space all instantons might fade faster. But for Γ ≠ 1 Kronheimer constructed complete Kähler metrics on the minimal resolution of ℂ<sup>2</sup>/⁠Γ, with the end ℂ<sup>2</sup>/⁠Γ [Kronheimer], and there the exponents are attained.

> **Theorem 1.4.** Let Γ ≠ 1 be a finite subgroup of SU(2), and give the minimal resolution of ℂ<sup>2</sup>/⁠Γ one of Kronheimer's Kähler metrics. Let <i>N</i> ≥ 2, and let <i>ρ</i> be a flat SU(<i>N</i>) or PU(<i>N</i>) connection on <i>S</i><sup>3</sup>/⁠Γ. Then there is an anti-self-dual connection of finite energy on the resolution, with the same group and with the flat limit <i>ρ</i>, whose curvature is not <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i>′</sup>) for any <i>e</i>′ larger than the number <i>e</i> of Theorem 1.3.

This covers all four exceptions, because the one in G<sub>2</sub> comes from SU(3). In the notation of §5.4 the spaces are the smooth <i>X</i><sub><i>ζ</i></sub> with <i>ζ</i> = (<i>h</i>, 0, 0). The idea of the proof is to put a small instanton at every point of an orbit of Γ in ℂ<sup>2</sup>. From far away these look like charges. If <i>m</i> is the first level of <i>ρ</i>, their moments cancel up to the order <i>m</i> − 1, and the moment of order <i>m</i> gives the exponent <i>m</i> + 4. On Kronheimer's spaces there are also instantons that one does not have to look for, the tautological connections. They attain the exponents as well, for general parameters of the metric (Proposition 5.3). But their flat limits are the irreducible ones in PU(<i>N</i>) only, and those with the limits <i>Q</i>′ and Sym<sup>2</sup><i>Q</i>′ do not lift to SU(2) and SU(3).

Who needs such numbers? Flat connections are the critical points of the Chern–Simons functional, and the second derivative at such a point is given by the curl. Apart from the directions that only change the gauge, the gap is the square of the eigenvalue that is closest to zero. Instanton Floer homology is built from these critical points and asks that they be nondegenerate, see [Austin, Helle] for the spaces <i>S</i><sup>3</sup>/⁠Γ. The gap says how far they are from being degenerate. For ordinary one-forms Lin [Lin] used monopole Floer homology to bound the same eigenvalue from above in terms of the Ricci curvature, in every metric on a rational homology sphere that is not an L-space. This leaves out the spaces <i>S</i><sup>3</sup>/⁠Γ. The exponents matter where instantons are glued. To put an instanton on one of Kronheimer's spaces into another space, one shrinks it by a factor <i>t</i> and cuts it off at a fixed distance. If its curvature is <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i></sup>), the cut makes an error of the order <i>t</i><sup><i>e</i>−2</sup>. Walpuski [Walpuski] makes instantons on seven-dimensional G<sub>2</sub>-manifolds in this way, with <i>e</i> = 4 for every flat limit. In his estimates another error is larger, but in the sharper ones of Platt [Platt, Corollary 4.58] the whole error is of the order <i>t</i><sup>2</sup>, as large as that of the cut. In all their examples Γ is {±1}, and there 4 is also the best exponent. For noncyclic Γ Theorem 1.3 and its proof give the best <i>e</i> for each flat limit, which helps wherever the cut is the main error.

### Related work

This paper goes back to two earlier ones of the author, both about groups Γ ⊂ SU(2) and the round sphere. In [Shatto27, Theorem 4.2] the gap of any single flat bundle over <i>S</i><sup>3</sup>/⁠Γ is read off from its constituents, and among the irreducible flat SU(2) connections only <i>Q</i>′ stands out [Shatto27, Theorem 1.1]. Among all flat SU(<i>N</i>) connections only <i>Q</i>′ and Sym<sup>2</sup><i>Q</i>′ do [Shatto26, Proposition 7.1]. The end of the graph of 2<i>O</i> that gives the last row of Table 1 is noted there, too, as one that gives no SU(2) connection. This paper asks which connections stand out when <i>G</i> is any group as above and <i>Y</i> any spherical three-manifold, whether they still do when the sphere is not round, and what they mean for instantons.

For forms with values in a flat bundle over the round <i>S</i><sup>3</sup>/⁠Γ, where Γ is 2<i>O</i>, 2<i>I</i> or the binary tetrahedral group, Dowker [Dowker] expresses the spectrum through the spectra for cyclic subgroups of Γ. In principle this also gives the gap of any single connection on these spaces. Behind Theorem 1.1 there is a question about homomorphisms from finite groups to Lie groups. Those from the rotation group of the icosahedron to the simple Lie groups of adjoint type are classified by work of Frey and Lusztig [Lusztig], for G<sub>2</sub> see also [KLO, Theorem 3.2], and those from 2<i>I</i> to E<sub>8</sub> by work of Frey, see [FR]. Our proof does not use these lists. For ordinary one-forms on <i>S</i><sup>3</sup>, Henkel and Lauret [HL] reduced the Hodge Laplacian of every left-invariant metric to one matrix for each level and found its least eigenvalue. For the single levels from 2 on, their paper gives the eigenvalues in the shapes with an additional symmetry. Section 4 uses three of their results. It finds the least eigenvalue on level 2 in every shape, and it compares the higher levels with it.

That the curvature of an instanton is <i>O</i>(|⁠<i>z</i>|⁠<sup>−4</sup>), whatever its flat limit is, can be found in the standard papers on these ends [KN, Nakajima, Walpuski]. For Yang–Mills connections see [GP, Theorem 1.2] and [Vieira, Corollary 2], and the references there for higher dimensions. Cherkis, Larraín-Hubach and Stern remark that on such ends the question is in effect a linear one, once some decay is known [CLS, §1]. For the flat metric the decay in Theorem 1.3 can be read off from Uhlenbeck's theorem, see §5.1. On cylinders it is well known that the flat limit sets the rate. But an end is a cylinder only up to an error, and this error may fade more slowly than the instanton, see §5.2. In the deformation theory of instantons on asymptotically conical spaces of dimension seven and eight, the eigenvalues of a Dirac operator on the link give the critical rates [Driscoll, Ghosh]. On Kronheimer's spaces there are explicit instantons with the exponent 4 for cyclic Γ ≠ 1, see §5.4, and that every flat limit in SU(<i>N</i>) occurs can be read off from a result of Nakajima, see §5.5. Beyond this we did not find Theorems 1.1 to 1.4 in the literature.

### Contents

Section 2 explains the levels. Section 3 finds the four connections, and everything after it builds on this. Sections 4 and 5 can be read in either order: the first stretches the sphere, and the second follows the instantons to infinity. Section 6 asks what is left of Theorem 1.2 when the group acts from the other side, or when the metric has no symmetry. Section 7 lists open questions.

---

## 2. Setting

The gap of a flat connection on a quotient of <i>S</i><sup>3</sup> depends on the shape of the sphere, on the group and on the connection. For groups in SU(2) this section separates the first from the other two. The one-forms on <i>S</i><sup>3</sup> fall into levels, numbered 0, 1, 2, …. The shape gives each level its eigenvalues. The group and the connection only decide which levels occur.

### 2.1 The spaces

Let <i>S</i><sup>3</sup> be the unit sphere in ℂ<sup>2</sup>, and let Γ ⊂ U(2) be a finite group that acts freely on it. This means that no element of Γ but 1 has the eigenvalue 1. Up to scale, every spherical three-manifold is isometric to such a quotient <i>S</i><sup>3</sup>/⁠Γ [Gilkey, Introduction].

We also regard <i>S</i><sup>3</sup> as the group SU(2) of unit quaternions, where (<i>z</i><sub>1</sub>, <i>z</i><sub>2</sub>) is the matrix with the columns (<i>z</i><sub>1</sub>, <i>z</i><sub>2</sub>) and $`(-\bar z_2,\bar z_1)`$. Then SU(2) ⊂ U(2) acts by left translations. A scalar <i>λ</i> ∈ U(2) multiplies the first column by <i>λ</i> and the second by $`\bar\lambda`$, so it acts by the right translation by the diagonal matrix with these two entries.

Every finite subgroup of SU(2) acts freely. Up to conjugation these subgroups are the cyclic groups ℤ<sub><i>n</i></sub>, the binary dihedral groups <i>D</i><sub><i>n</i></sub><sup>∗</sup> of order 4<i>n</i> with <i>n</i> ≥ 2, and the binary tetrahedral, octahedral and icosahedral groups 2<i>T</i>, 2<i>O</i> and 2<i>I</i>, of orders 24, 48 and 120.

### 2.2 Shapes

From here until §3.3 let Γ ⊂ SU(2). Left translations are isometries of every left-invariant metric on <i>S</i><sup>3</sup>, not only of the round one, and each of these metrics gives a metric on <i>S</i><sup>3</sup>/⁠Γ. To describe them, let <i>X</i><sub>1</sub>, <i>X</i><sub>2</sub>, <i>X</i><sub>3</sub> be the left-invariant vector fields that the unit quaternions i, j, k generate. They satisfy [<i>X</i><sub>1</sub>, <i>X</i><sub>2</sub>] = 2<i>X</i><sub>3</sub>, and cyclically. For positive numbers <i>a</i><sub>1</sub>, <i>a</i><sub>2</sub>, <i>a</i><sub>3</sub> there is one metric in which <i>a</i><sub>1</sub><i>X</i><sub>1</sub>, <i>a</i><sub>2</sub><i>X</i><sub>2</sub> and <i>a</i><sub>3</sub><i>X</i><sub>3</sub> are orthonormal. We call (<i>a</i><sub>1</sub>, <i>a</i><sub>2</sub>, <i>a</i><sub>3</sub>) the *shape* of the sphere. The round unit sphere has the shape (1, 1, 1). Every left-invariant metric has a shape after a suitable right translation, because it is diagonal in some rotation of the frame <i>X</i><sub>1</sub>, <i>X</i><sub>2</sub>, <i>X</i><sub>3</sub>, and right translations turn this frame by every rotation. They commute with Γ, so they carry over to <i>S</i><sup>3</sup>/⁠Γ and preserve its flat connections. Up to isometry, the metrics that have a shape are all the homogeneous metrics on <i>S</i><sup>3</sup> [Lauret, §1].

In the shape (<i>a</i>, 1, 1), for example, the circles along <i>X</i><sub>1</sub> have the length 2<i>π</i>/⁠<i>a</i>. They are the fibres of a Hopf fibration. The sphere is stretched along them for <i>a</i> &lt; 1 and squeezed for <i>a</i> &gt; 1.

### 2.3 The gap

As in the introduction, <i>G</i> is a compact connected Lie group whose Lie algebra 𝔤 is simple, and a flat <i>G</i> connection on <i>S</i><sup>3</sup>/⁠Γ is a homomorphism <i>ρ</i>: Γ → <i>G</i>. Two of them are gauge equivalent when they are conjugate in <i>G</i>. Through <i>ρ</i> the group Γ acts on 𝔤. We write ad for this representation, and also for the adjoint bundle of <i>ρ</i>, which is the flat bundle with the fibre 𝔤 that it gives. By the constituents of ad we mean those of its complexification.

Let d be the exterior derivative on forms with values in ad. The coexact one-forms are those in the image of d<sup>∗</sup>, and the gap of <i>ρ</i> is the least eigenvalue of d<sup>∗</sup>d on them. If the connection is changed by a small coexact one-form <i>α</i>, its curvature becomes d<i>α</i>, up to terms of second order, and ‖d<i>α</i>‖<sup>2</sup> is at least the gap times ‖<i>α</i>‖<sup>2</sup>. In this sense the gap says how much energy it costs to move away from the flat connection. It depends on <i>ρ</i> only through ad.

### 2.4 Levels

Left translations are isometries in every shape, and Γ acts by them. So we sort the one-forms on <i>S</i><sup>3</sup> by the way in which left translations act on them. This sorting serves all shapes and all connections at once.

Let <i>V</i><sub><i>m</i></sub> be the irreducible representation of SU(2) of dimension <i>m</i> + 1, for <i>m</i> = 0, 1, 2, …. By the Peter–Weyl theorem the functions on <i>S</i><sup>3</sup> are spanned by the spaces <i>V</i><sub><i>m</i></sub> ⊗ <i>V</i><sub><i>m</i></sub>, where left translations act on the first factor and right translations on the second. The fields <i>X</i><sub><i>j</i></sub> generate right translations, so they act on the second factor.

Let <i>θ</i><sub>1</sub>, <i>θ</i><sub>2</sub>, <i>θ</i><sub>3</sub> be the one-forms dual to <i>X</i><sub>1</sub>, <i>X</i><sub>2</sub>, <i>X</i><sub>3</sub>. They are left-invariant, and in terms of them a one-form on <i>S</i><sup>3</sup> is a triple of functions. The one-forms are therefore spanned by the spaces

```math
V_m\otimes(V_m\otimes ℂ^3),
```

where left translations act on the first factor <i>V</i><sub><i>m</i></sub> alone. We call this space *level* <i>m</i>.

On coexact one-forms d<sup>∗</sup>d is the square of the curl ∗d, and the eigenforms of the curl with nonzero eigenvalues are coexact. So it is enough to know the curl. In every shape it is made of the fields <i>X</i><sub><i>j</i></sub> and of constants. On level <i>m</i> it therefore acts on <i>V</i><sub><i>m</i></sub> ⊗ ℂ<sup>3</sup> alone, and there it is an operator that depends only on <i>m</i> and on the shape. Let <i>M</i>(<i>m</i>) be the least |⁠<i>μ</i>| among its nonzero eigenvalues <i>μ</i>.

Level 0 is the easiest example. It consists of the left-invariant forms. From [<i>X</i><sub>2</sub>, <i>X</i><sub>3</sub>] = 2<i>X</i><sub>1</sub> we get d<i>θ</i><sub>1</sub> = −2 <i>θ</i><sub>2</sub> ∧ <i>θ</i><sub>3</sub>. We fix the orientation in which this gives

```math
\ast\mathrm d\theta_1=\frac{2a_2a_3}{a_1}\,\theta_1,
```

and cyclically. This is the orientation of <i>S</i><sup>3</sup> as the boundary of the unit ball in ℂ<sup>2</sup>. Hence <i>M</i>(0) is the least of the three numbers 2<i>a</i><sub>2</sub><i>a</i><sub>3</sub>/⁠<i>a</i><sub>1</sub>, 2<i>a</i><sub>3</sub><i>a</i><sub>1</sub>/⁠<i>a</i><sub>2</sub> and 2<i>a</i><sub>1</sub><i>a</i><sub>2</sub>/⁠<i>a</i><sub>3</sub>.

Now the connection enters. The one-forms on <i>S</i><sup>3</sup>/⁠Γ with values in ad are the Γ-invariant one-forms on <i>S</i><sup>3</sup> with values in 𝔤. After complexification they are spanned by the spaces

```math
(V_m\otimes\mathrm{ad})^\Gamma\otimes(V_m\otimes ℂ^3).
```

We say that level <i>m</i> *occurs* for <i>ρ</i> if the first factor is not zero. Since <i>V</i><sub><i>m</i></sub> is self-dual, this means that <i>V</i><sub><i>m</i></sub> and ad have a common constituent as representations of Γ. The least level that occurs is the *first level* of <i>ρ</i>.

So on the coexact forms the eigenvalues of d<sup>∗</sup>d are the squares of the nonzero eigenvalues of the curl on the levels that occur. Hence

```math
\text{the gap of }\rho\;=\;\min\,\lbrace\,M(m)^2:\ \text{level }m\text{ occurs for }\rho\,\rbrace. \qquad (1)
```

The shape enters only through the numbers <i>M</i>(<i>m</i>), and the group and the connection only through the list of the levels that occur.

### 2.5 The round sphere

In the shape (1, 1, 1) right translations are isometries too. The curl then commutes with the action of SU(2) on <i>V</i><sub><i>m</i></sub> ⊗ ℂ<sup>3</sup> = <i>V</i><sub><i>m</i>+2</sub> ⊕ <i>V</i><sub><i>m</i></sub> ⊕ <i>V</i><sub><i>m</i>−2</sub>, and it is a number on each summand. In terms of the <i>X</i><sub><i>j</i></sub> it is a quarter of the difference between the Casimir operators of <i>V</i><sub><i>m</i></sub> ⊗ ℂ<sup>3</sup> and of <i>V</i><sub><i>m</i></sub>, so on the summand <i>V</i><sub><i>n</i></sub> it is $`\frac14\bigl(n(n+2)-m(m+2)\bigr)`$. This gives <i>m</i> + 2, 0 and −<i>m</i> on the three summands, in agreement with [Bär, Theorem 5.2], and for the squares with [IT, Theorem 4.2]. For <i>m</i> = 1 the last summand is missing, and for <i>m</i> = 0 the last two are. The numbers <i>M</i>(0), <i>M</i>(1), <i>M</i>(2), … are therefore

```math
2,\ 3,\ 2,\ 3,\ 4,\ 5,\ 6,\ \ldots,
```

with <i>M</i>(<i>m</i>) = <i>m</i> from <i>m</i> = 2 on.

The least of these numbers is 2, and it belongs to the levels 0 and 2 and to no other. Why do two levels share it? Level 0 consists of the left-invariant forms, and on them the curl is 2. The map <i>p</i> ↦ <i>p</i><sup>−1</sup> is an isometry of the round sphere. It exchanges left and right translations and reverses the orientation. So it takes the left-invariant forms to the right-invariant ones, and on these the curl is −2. Left translations turn the right-invariant forms by the representation <i>V</i><sub>2</sub>, so these forms lie on level 2. On a sphere that is not round <i>p</i> ↦ <i>p</i><sup>−1</sup> is no longer an isometry, and in §4.2 we will see how the two levels come apart.

By (1), a flat connection on <i>S</i><sup>3</sup>/⁠Γ has the gap 4 if level 0 or level 2 occurs for it. If neither occurs, the gap is at least 9.

We can also say this without levels. Both kinds of forms come from the constant two-forms on ℝ<sup>4</sup> [Bär, Lemma 5.10]. For such a form <i>ω</i> let <i>ι</i><sub><i>x</i></sub><i>ω</i> be its contraction with the position vector <i>x</i>, so that (<i>ι</i><sub><i>x</i></sub><i>ω</i>)⁠(<i>v</i>) = <i>ω</i>(<i>x</i>, <i>v</i>). Then d(<i>ι</i><sub><i>x</i></sub><i>ω</i>) = 2<i>ω</i>. The restriction of <i>ι</i><sub><i>x</i></sub><i>ω</i> to the sphere is left-invariant if <i>ω</i> is self-dual, for the orientation of ℂ<sup>2</sup>, and right-invariant if <i>ω</i> is anti-self-dual. There are 3 + 3 independent forms on both sides, so we get all coexact forms with the eigenvalue 4. The map <i>ω</i> ↦ <i>ι</i><sub><i>x</i></sub><i>ω</i> commutes with rotations. So for every finite group Γ ⊂ U(2) that acts freely on <i>S</i><sup>3</sup>, and not only for those in SU(2), the gap of <i>ρ</i> on the round <i>S</i><sup>3</sup>/⁠Γ is 4 exactly when there is a constant two-form <i>ω</i> ≠ 0 on ℝ<sup>4</sup> with values in 𝔤 that is invariant under Γ. This has a meaning in gauge theory. Let Γ act on a <i>G</i> bundle over a ball in ℝ<sup>4</sup>, and on the fibre over the origin by <i>ρ</i>. At the origin the curvature of an invariant connection is an invariant constant two-form with values in 𝔤, and every such <i>ω</i> arises in this way, for example from the connection form $`\frac12\,\iota_x\omega`$. So the four exceptions are the only <i>ρ</i> for which the curvature of every invariant connection is zero at the origin. In §5.1 the origin will be the point at infinity of an end.

Level 0 occurs when ad contains the trivial representation <b>1</b>, which means that <i>ρ</i>(Γ) commutes with a one-parameter subgroup of <i>G</i>. Level 2 occurs when ad and <i>V</i><sub>2</sub> have a common constituent. The inclusion of a group Γ in SU(2) is an example, because its adjoint representation is <i>V</i><sub>2</sub> itself.

---

## 3. The four exceptions

For which flat connections does neither level 0 nor level 2 occur? In this section we find them all. There are four, those of Table 1 with <i>k</i> = 1, and the first three theorems of the introduction rest on this fact. Theorem 1.1 needs it for all Γ ⊂ U(2). We begin with a look at the four connections. For the groups SU(<i>N</i>) and PU(<i>N</i>) a picture then explains them: they are ends of McKay graphs. The same picture covers SO(<i>N</i>) and Sp(<i>N</i>). The rest of the section shows that no other group <i>G</i> adds anything but the third row of the table, and deduces Theorem 1.1.

### 3.1 The first levels

The group 2<i>I</i> has two irreducible representations of rank two, the inclusion <i>Q</i> = <i>V</i><sub>1</sub> and its conjugate <i>Q</i>′ under √5 ↦ −√5. The difference can be seen on ℝ<sup>3</sup>: an element that turns space by 2<i>π</i>/⁠5 through <i>Q</i> turns it by 4<i>π</i>/⁠5 through <i>Q</i>′. The nine irreducible representations of 2<i>I</i> are the restrictions of <i>V</i><sub>0</sub>, …, <i>V</i><sub>5</sub> and the three representations <i>Q</i>′, Sym<sup>2</sup><i>Q</i>′ and <i>Q</i> ⊗ <i>Q</i>′. The next restriction is <i>V</i><sub>6</sub> = Sym<sup>2</sup><i>Q</i>′ ⊕ (<i>Q</i> ⊗ <i>Q</i>′). Indeed <i>V</i><sub>1</sub> ⊗ <i>V</i><sub>5</sub> = <i>V</i><sub>4</sub> ⊕ <i>V</i><sub>6</sub>, and the constituents of <i>V</i><sub>1</sub> ⊗ <i>V</i><sub>5</sub> are the neighbours of <i>V</i><sub>5</sub> in the graph of 2<i>I</i> in Figure 1, namely <i>V</i><sub>4</sub>, Sym<sup>2</sup><i>Q</i>′ and <i>Q</i> ⊗ <i>Q</i>′.

For <i>Q</i>′, in the first row of the table, we have ad = Sym<sup>2</sup><i>Q</i>′. This is none of <i>V</i><sub>0</sub>, …, <i>V</i><sub>5</sub> and is contained in <i>V</i><sub>6</sub>, so the first level is 6. For Sym<sup>2</sup><i>Q</i>′ in SU(3) we have

```math
\mathrm{ad}=(\mathrm{Sym}^2Q'\otimes\mathrm{Sym}^2Q')\ominus 𝟏=\mathrm{Sym}^2Q'\oplus V_4,
```

and the first level is 4. For the third row, recall that G<sub>2</sub> acts on ℝ<sup>7</sup> and that SU(3) is the stabilizer of a unit vector. As a real representation of SU(3), the Lie algebra of G<sub>2</sub> is the sum of that of SU(3) and of ℂ<sup>3</sup>, which has the real dimension 6. After complexification ℂ<sup>3</sup> becomes the sum of ℂ<sup>3</sup> and its dual. Since Sym<sup>2</sup><i>Q</i>′ is self-dual, this adds two copies of it to ad, and the first level is still 4.

The connection in the last row lives on <i>S</i><sup>3</sup>/⁠2<i>O</i>. Through its quotient <i>S</i><sub>4</sub> the group 2<i>O</i> turns the cube, and it permutes the three axes through the centres of the faces. This is the map <i>S</i><sub>4</sub> → <i>S</i><sub>3</sub> in the table. The group <i>S</i><sub>3</sub> is the symmetry group of a triangle in the plane, and O(2) lies in SO(3) by <i>A</i> ↦ <i>A</i> ⊕ det <i>A</i>. The adjoint representation of SO(3) is its representation on ℝ<sup>3</sup>. Hence ad = <i>ε</i> ⊕ <i>σ</i><sub>2</sub>, where <i>ε</i> is the sign character of <i>S</i><sub>4</sub> and <i>σ</i><sub>2</sub> is its irreducible representation of rank two. The restrictions of <i>V</i><sub>0</sub>, …, <i>V</i><sub>3</sub> to 2<i>O</i> are irreducible, and none of them is <i>ε</i> or <i>σ</i><sub>2</sub>. The next one is <i>V</i><sub>4</sub> = <i>σ</i><sub>2</sub> ⊕ (<i>ε</i> ⊗ <i>V</i><sub>2</sub>), and the first level is again 4.

By §2.5 the gaps on the round unit sphere are 6<sup>2</sup> = 36 and 4<sup>2</sup> = 16, as the table says.

### 3.2 Ends of McKay graphs

What sets these connections apart? For the unitary groups there is a picture. Let Γ ⊂ SU(2) be finite and not cyclic. The nodes of its McKay graph are the irreducible representations of Γ, and the neighbours of <i>W</i> are the constituents of <i>V</i><sub>1</sub> ⊗ <i>W</i>, each of which occurs once. The graph is an affine Dynkin diagram of type <i>D</i> or <i>E</i> [McKay].

A unitary representation <i>W</i> of Γ of rank <i>N</i> ≥ 2 gives a flat connection in PU(<i>N</i>), and if det <i>W</i> = 1 also one in SU(<i>N</i>). For both, ad is after complexification the trace-free part End<sub>0</sub><i>W</i> of <i>W</i> ⊗ <i>W</i><sup>∗</sup>. If <i>W</i> is reducible, this contains <b>1</b>, and level 0 occurs. If <i>W</i> is irreducible, level 0 does not occur, and from <i>V</i><sub>1</sub> ⊗ <i>V</i><sub>1</sub> = <b>1</b> ⊕ <i>V</i><sub>2</sub> we get for level 2

```math
\dim\,\mathrm{Hom}_\Gamma(V_2,\mathrm{End}_0W)=\dim\,\mathrm{End}_\Gamma(V_1\otimes W)-1=(\text{number of neighbours of }W)-1. \qquad (2)
```

So level 2 occurs as soon as <i>W</i> has two neighbours, and it does not occur when <i>W</i> is an end of the graph. Since Γ acts freely on <i>S</i><sup>3</sup>, every flat connection in SU(<i>N</i>) or PU(<i>N</i>) comes from a unitary representation, see §5.5. So for these groups the exceptions are the ends of rank at least two.

There are only three such ends, see Figure 1. The graphs of <i>D</i><sub><i>n</i></sub><sup>∗</sup> and 2<i>T</i> have none, because all their ends have rank one. The graph of 2<i>O</i> has one, <i>σ</i><sub>2</sub>, and the graph of 2<i>I</i> has two, <i>Q</i>′ and Sym<sup>2</sup><i>Q</i>′. These two have determinant 1, because 2<i>I</i> is perfect. They are the first two rows of Table 1, and the third row comes from the second. The determinant of <i>σ</i><sub>2</sub> is <i>ε</i>. For this reason <i>σ</i><sub>2</sub> gives no flat SU(2) connection, but it gives one in PU(2) = SO(3). Its adjoint representation is End<sub>0</sub><i>σ</i><sub>2</sub> = <i>ε</i> ⊕ <i>σ</i><sub>2</sub>, and it is the last row.

The first levels can be read off the graphs as well. The least <i>m</i> for which <i>V</i><sub><i>m</i></sub> contains a given irreducible representation is the distance of its node from <b>1</b> [Shatto27, Lemma 4.1]. Indeed, the constituents of the <i>m</i>-th tensor power of <i>V</i><sub>1</sub> are the nodes that a walk of <i>m</i> steps from <b>1</b> can reach. This power consists of one copy of <i>V</i><sub><i>m</i></sub> and of copies of <i>V</i><sub><i>m</i>−2</sub>, <i>V</i><sub><i>m</i>−4</sub>, …, which already lie in shorter powers. So a node that can be reached in <i>m</i> steps, and not in fewer, is a constituent of <i>V</i><sub><i>m</i></sub> and of no <i>V</i><sub><i>n</i></sub> with <i>n</i> &lt; <i>m</i>. How often each representation occurs in <i>V</i><sub><i>m</i></sub> was determined by Kostant [Kostant]. For <i>Q</i>′ the only constituent of ad is Sym<sup>2</sup><i>Q</i>′, at distance 6. For Sym<sup>2</sup><i>Q</i>′ and <i>σ</i><sub>2</sub> the nearest constituents of ad are <i>V</i><sub>4</sub> and <i>σ</i><sub>2</sub>, both at distance 4.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/ec-ends.png?raw=true" width="75%" alt="The McKay graphs of Dₙ*, 2T, 2O and 2I, with the first level of the connection at every node of rank at least two. It is 2 at every node with two or more neighbours. The three ends of rank at least two are shaded: σ₂ on 2O with 4, Sym²Q′ on 2I with 4, and Q′ on 2I with 6"></p>

**Figure 1.** The McKay graphs of the finite subgroups of SU(2) that are not cyclic. The number at a node of rank at least two is the first level of its connection. It is 2 when the node has at least two neighbours. The three shaded nodes are the ends of rank at least two, and the four exceptions come from them. The dots are the representations of rank one.

The picture also covers SO(<i>N</i>) and Sp(<i>N</i>). The next lemma leaves only the smallest of these groups.

> **Lemma 3.1.** Let Γ ⊂ SU(2) be finite and not cyclic, and let <i>W</i> be the defining representation of SO(<i>N</i>) or Sp(<i>N</i>), as a representation of Γ through a flat connection with this group.
>
> **(a)** If neither level 0 nor level 2 occurs, then all constituents of <i>W</i> are ends of the graph, and no two of them have the same neighbour.
>
> **(b)** For SO(<i>N</i>) with <i>N</i> ≥ 5 and for Sp(<i>N</i>) with <i>N</i> ≥ 2, level 0 or level 2 occurs.

*Proof.* (a) We begin with SO(<i>N</i>) and count invariants. After complexification ad is Λ<sup>2</sup><i>W</i>. Suppose that it does not contain <b>1</b>. Then the constituents of <i>W</i> are real and pairwise different. Now look at

```math
\Lambda^2(V_1\otimes W)=(V_2\otimes\Lambda^2W)\oplus\mathrm{Sym}^2W .
```

The first summand on the right has an invariant exactly when level 2 occurs, and the second has one for every constituent of <i>W</i>. On the left we count neighbours. The product of <i>V</i><sub>1</sub> with a real constituent is quaternionic and contains each neighbour once. So a neighbour is either quaternionic or one of two complex conjugate ones, and we count such a pair as one neighbour. Then the left side has at least one invariant for every neighbour of every constituent, and more if two constituents have a common neighbour. If level 2 does not occur, there is only one for every constituent. So every constituent has just one neighbour in this count, and no two of them have the same.

Such a constituent is an end of the graph. For <b>1</b> this is clear. For any other one we use that the graph is a tree. Complex conjugation fixes <b>1</b> and the constituent, and hence also the path between them. So the neighbour on this path is self-dual, and there is no room for a second one. For Sp(<i>N</i>) the argument is the same, with Λ<sup>2</sup> and Sym<sup>2</sup> exchanged, and real and quaternionic as well.

(b) For Sp(<i>N</i>) all constituents of <i>W</i> are quaternionic. Of all ends only <i>Q</i>′ is, and it has the rank 2, so <i>N</i> = 1. For SO(<i>N</i>) they are real, and real ends with different neighbours have together at most the rank 4: this is 1 + 1 + 2 for <b>1</b>, <i>ε</i> and <i>σ</i><sub>2</sub> on 2<i>O</i>, and 1 + 3 for <b>1</b> and Sym<sup>2</sup><i>Q</i>′ on 2<i>I</i>, while <i>D</i><sub><i>n</i></sub><sup>∗</sup> and 2<i>T</i> give at most 2. So <i>N</i> ≤ 4. $`\square`$

Since the Lie algebra of SO(4) is not simple, only SO(3) and Sp(1) = SU(2) are left. In Sp(1) we find <i>Q</i>′, and in SO(3) we find Sym<sup>2</sup><i>Q</i>′ and <i>ε</i> ⊕ <i>σ</i><sub>2</sub>, because <b>1</b> ⊕ <i>σ</i><sub>2</sub> has the determinant <i>ε</i>. These are the first and the last row of Table 1 again.

### 3.3 There are no others

Now let <i>G</i> be any compact connected Lie group with a simple Lie algebra, and let Γ ⊂ U(2) be any finite group that acts freely on <i>S</i><sup>3</sup>. Let <i>V</i><sub>2</sub> also denote the representation of Γ on the trace-free complex 2 × 2 matrices by conjugation. For Γ ⊂ SU(2) this is the old <i>V</i><sub>2</sub>.

> **Proposition 3.2.** If ad contains neither <b>1</b> nor a constituent of <i>V</i><sub>2</sub>, then <i>ρ</i> is, up to conjugation, one of the four connections of Table 1.

The proof looks at the scalars in Γ first. They act trivially on <b>1</b> and on <i>V</i><sub>2</sub>, so the hypothesis only concerns the part 𝔥 of 𝔤 that the scalars fix. On this part Γ acts through a finite group of rotations. We show that 𝔥 has the same rank as 𝔤 and that every rotation fixes a nonzero vector in it. For most rotation groups this already forces <b>1</b> or a constituent of <i>V</i><sub>2</sub> into 𝔥. For the rotation groups of the cube and of the icosahedron it does not. But the representations that are left for them have negative traces at some rotations, and many copies of them would push such a trace below a bound of Serre. This keeps 𝔥 small, and few cases remain.

> **Lemma 3.3.** Let <i>C</i> be a central subgroup of Γ, let 𝔥 ⊂ 𝔤 be the subalgebra of the vectors that <i>C</i> fixes, and let <i>H</i> ⊂ <i>G</i> be the connected subgroup with the Lie algebra 𝔥. Then <i>ρ</i>(Γ) lies in <i>H</i>, and <i>ρ</i>(<i>C</i>) lies in the centre of <i>H</i>. Every <i>γ</i> ∈ Γ fixes all vectors of some maximal abelian subalgebra of 𝔤 that is contained in 𝔥.

*Proof.* Let <i>γ</i> ∈ Γ. The group generated by <i>γ</i> and <i>C</i> is abelian, so in a suitable basis of ℂ<sup>2</sup> its elements are diagonal. Each of them is determined by its first diagonal entry, because only 1 has the eigenvalue 1. The group is therefore isomorphic to a finite group of complex numbers, and such a group is cyclic. Its image under <i>ρ</i> is generated by one element of the compact connected group <i>G</i>, and hence lies in a maximal torus <i>S</i> of <i>G</i>. The Lie algebra of <i>S</i> is fixed by <i>γ</i> and by <i>C</i>. It is therefore contained in 𝔥, and <i>S</i> ⊂ <i>H</i>. In particular <i>ρ</i>(<i>γ</i>) ∈ <i>H</i>. The elements of <i>ρ</i>(<i>C</i>) lie in <i>H</i> and act trivially on 𝔥, so they are central in <i>H</i>. $`\square`$

By the lemma 𝔥 has the same rank as 𝔤, and Γ acts on it through the connected group <i>H</i>, that is, by inner automorphisms. These fix the centre of 𝔥 and preserve each of its simple ideals. Hence, if ad does not contain <b>1</b>, then 𝔥 is semisimple, and Γ acts on each simple ideal by inner automorphisms.

*Proof of Proposition 3.2, first part.* If Γ is cyclic, take <i>C</i> = Γ in the lemma. Then Γ fixes 𝔥 ≠ 0, and ad contains <b>1</b>.

Suppose now that Γ is not cyclic. By the last proof an abelian Γ would be cyclic, so Γ is not abelian. It follows that Γ acts irreducibly on ℂ<sup>2</sup>, and by Schur's lemma its centre is the group <i>K</i> of the scalars in Γ. We take <i>C</i> = <i>K</i>. Then Γ acts on 𝔥 and on <i>V</i><sub>2</sub> through <i>P</i> = Γ/⁠<i>K</i>, which is the image of Γ in PU(2) = SO(3). This is a finite group of rotations, and it is not cyclic, because Γ is not abelian. Hence <i>P</i> is a dihedral group or the rotation group of the tetrahedron, the cube or the icosahedron.

*Dihedral groups.* Let <i>x</i> generate the rotations about the main axis, and let <i>y</i> ∈ <i>P</i> be a half-turn about a perpendicular axis. The vectors of 𝔥 that <i>x</i> fixes form a space that <i>y</i> preserves, and by the lemma it is not zero. It contains a vector <i>v</i> ≠ 0 with <i>yv</i> = <i>v</i> or <i>yv</i> = −<i>v</i>. If <i>yv</i> = <i>v</i>, then ad contains <b>1</b>. If <i>yv</i> = −<i>v</i>, then ad contains the character that is 1 on <i>x</i> and −1 on <i>y</i>. This is a constituent of <i>V</i><sub>2</sub>, because <i>y</i> reverses the axis of <i>x</i>.

*The tetrahedron.* The irreducible representations of <i>P</i> = <i>A</i><sub>4</sub> are <b>1</b>, <i>V</i><sub>2</sub> and two characters on which a rotation of order 3 acts nontrivially. By the lemma this rotation fixes a nonzero vector of 𝔥. Hence 𝔥 is not a sum of copies of these two characters, and it contains <b>1</b> or <i>V</i><sub>2</sub>. $`\square`$

For the cube and the icosahedron we also need the bound of Serre, which is proved in [GGR]. An inner automorphism of a simple compact Lie algebra 𝔩 of rank <i>r</i> has trace at least −<i>r</i> [GGR, Theorem 2.1]. For two types we use a better bound. On 𝔰𝔲(<i>n</i>) the trace is at least −1, because conjugation by <i>u</i> ∈ SU(<i>n</i>) has the trace |⁠tr <i>u</i>|⁠<sup>2</sup> − 1. On 𝔢<sub>6</sub> it is at least −3 [GGR, Theorem 2.3 and Table 1]. We write the bound as −<i>s</i>, so that <i>s</i> = 1 for 𝔰𝔲(<i>n</i>), <i>s</i> = 3 for 𝔢<sub>6</sub>, and <i>s</i> = <i>r</i> for all others.

*Proof of Proposition 3.2, second part: the cube.* Let <i>P</i> be the rotation group of the cube, <i>S</i><sub>4</sub>. In the list of the groups Γ by Threlfall and Seifert [TS, p. 565], see also [Ikeda, Theorem 3.2], only 2<i>O</i> × ℤ<sub><i>k</i></sub> with <i>k</i> prime to 6 has this quotient. So Γ is this group, and <i>K</i> = {±1} × ℤ<sub><i>k</i></sub>. Assume that ad contains neither <b>1</b> nor <i>V</i><sub>2</sub>, and let 𝔩 be a simple ideal of 𝔥. The other irreducible representations of <i>S</i><sub>4</sub> are <i>ε</i>, <i>σ</i><sub>2</sub> and <i>ε</i> ⊗ <i>V</i><sub>2</sub>, so

```math
𝔩=n_1\,\varepsilon\oplus n_2\,\sigma_2\oplus n_3\,(\varepsilon\otimes V_2).
```

A rotation of order 4 has the traces −1, 0, −1 on these three, and a rotation of order 3 has the traces 1, −1, 0. The bound gives <i>n</i><sub>1</sub> + <i>n</i><sub>3</sub> ≤ <i>s</i> for the first and <i>n</i><sub>2</sub> ≤ <i>n</i><sub>1</sub> + <i>s</i> for the second. Hence

```math
\dim\,𝔩=n_1+2n_2+3n_3\le3(n_1+n_3)+2s\le5s.
```

Since <i>s</i> ≤ <i>r</i>, this leaves only 𝔰𝔲(2), 𝔰𝔲(3), 𝔰𝔲(4) and 𝔰𝔬(5), which are the simple compact Lie algebras of dimension at most 5<i>r</i>. In the first three <i>s</i> = 1, and only 𝔰𝔲(2) has dimension at most 5.

The inner automorphisms of 𝔰𝔬(5) form the group SO(5). If 𝔩 were 𝔰𝔬(5), then 2<i>O</i> would act on it through SO(5), and 𝔩 would contain <b>1</b> or <i>V</i><sub>2</sub>, by Lemma 3.1. This leaves 𝔩 = 𝔰𝔲(2). Its representation is <i>ε</i> ⊕ <i>σ</i><sub>2</sub>, because the other two candidates, 3<i>ε</i> and <i>ε</i> ⊗ <i>V</i><sub>2</sub>, have the determinant <i>ε</i>, while inner automorphisms have determinant 1.

All simple ideals of 𝔥 are therefore of this kind, and the kernel of <i>S</i><sub>4</sub> → <i>S</i><sub>3</sub> acts trivially on them. Its preimage in 2<i>O</i> is the quaternion group {±1, ±i, ±j, ±k}. Since this group acts trivially on 𝔥, its image under <i>ρ</i> lies in the centre of <i>H</i>. This centre is abelian, and −1 = iji<sup>−1</sup>j<sup>−1</sup>, so <i>ρ</i>(−1) = 1. The centre of <i>H</i> is also a 2-group, because <i>H</i> is a quotient of a product of groups SU(2). It contains <i>ρ</i>(ℤ<sub><i>k</i></sub>), and <i>k</i> is odd, so <i>ρ</i>(ℤ<sub><i>k</i></sub>) = 1. We see that <i>K</i> acts trivially on ad. Hence 𝔤 = 𝔥 is 𝔰𝔲(2) with ad = <i>ε</i> ⊕ <i>σ</i><sub>2</sub>, the group <i>G</i> is SU(2) or SO(3), and <i>ρ</i> is a homomorphism from <i>S</i><sub>4</sub>. In SU(2) a transposition would go to 1 or −1, which act trivially on 𝔤. But a transposition acts on <i>ε</i> as −1. Therefore <i>G</i> = SO(3). Its representation on ℝ<sup>3</sup> is ad = <i>ε</i> ⊕ <i>σ</i><sub>2</sub>, and <i>ρ</i> is the last connection of Table 1. $`\square`$

For the cube the bound left only a few small Lie algebras. For the icosahedron it leaves too many of the classical ones. But these have defining representations, and with them the picture of §3.2 returns.

> **Lemma 3.4.** Let 2<i>I</i> act by inner automorphisms on a simple compact Lie algebra 𝔩 that contains neither <b>1</b> nor <i>V</i><sub>2</sub>. Then 𝔩 is 𝔰𝔲(2), 𝔰𝔲(3) or 𝔤<sub>2</sub>, and the action comes from the holonomy in the first, second or third row of Table 1.

*Proof.* Let <i>L</i> be the simply connected compact group with the Lie algebra 𝔩. The group 2<i>I</i> is perfect, and its Schur multiplier is trivial, because <i>S</i><sup>3</sup>/⁠2<i>I</i> is a homology sphere. The action therefore lifts to a homomorphism 2<i>I</i> → <i>L</i>. The irreducible representations <b>1</b>, <i>V</i><sub>2</sub>, <i>V</i><sub>4</sub>, Sym<sup>2</sup><i>Q</i>′ and <i>Q</i> ⊗ <i>Q</i>′ of 2<i>I</i> are real, and <i>Q</i>, <i>V</i><sub>3</sub>, <i>V</i><sub>5</sub> and <i>Q</i>′ are quaternionic.

*Classical groups.* Let <i>L</i> = SU(<i>N</i>), and let <i>W</i> be its defining representation, as a representation of 2<i>I</i>. The complexification of 𝔩 is End<sub>0</sub><i>W</i>. It does not contain <b>1</b>, so <i>W</i> is irreducible, and by (2) it is an end of the McKay graph of 2<i>I</i>. Its rank is at least two, and so it is <i>Q</i>′ or Sym<sup>2</sup><i>Q</i>′. For <i>L</i> = Sp(<i>N</i>) with <i>N</i> ≥ 2 and for <i>L</i> = Spin(<i>N</i>) with <i>N</i> ≥ 7, which acts on 𝔩 through SO(<i>N</i>), nothing is left, by Lemma 3.1.

*The group G<sub>2</sub>.* Let <i>U</i> be its real representation of dimension 7. As for ad, we count constituents after complexification. We have Λ<sup>2</sup><i>U</i> = 𝔩 ⊕ <i>U</i>. Since 𝔩 does not contain <b>1</b>, the trivial representation occurs in Λ<sup>2</sup><i>U</i> as often as in <i>U</i>, say <i>n</i><sub>0</sub> times. A real irreducible representation that occurs <i>n</i> times in <i>U</i> contributes <i>n</i>(<i>n</i> − 1)/⁠2 to this number. A quaternionic one contributes <i>n</i>(<i>n</i> + 1)/⁠2, and its <i>n</i> is even, so it contributes at least 3. This is impossible, because <i>n</i><sub>0</sub>(<i>n</i><sub>0</sub> − 1)/⁠2 + 3 &gt; <i>n</i><sub>0</sub> for every <i>n</i><sub>0</sub>. Hence all constituents of <i>U</i> are real, and the numbers <i>n</i>(<i>n</i> − 1)/⁠2 add up to <i>n</i><sub>0</sub>. The trivial representation contributes <i>n</i><sub>0</sub>(<i>n</i><sub>0</sub> − 1)/⁠2 itself, so <i>n</i><sub>0</sub> ≤ 3. For <i>n</i><sub>0</sub> = 3 nothing is left for the others, and they are all different. For <i>n</i><sub>0</sub> = 0 they are all different as well. For <i>n</i><sub>0</sub> = 1 and for <i>n</i><sub>0</sub> = 2 exactly one of them occurs twice, and for <i>n</i><sub>0</sub> = 2 there is no room for this in dimension 7. This leaves

```math
3\cdot 𝟏\oplus(Q\otimes Q'),\quad
V_2\oplus(Q\otimes Q'),\quad
\mathrm{Sym}^2Q'\oplus(Q\otimes Q'),\quad
𝟏\oplus2V_2,\quad
𝟏\oplus2\,\mathrm{Sym}^2Q'.
```

In the first four <i>V</i><sub>2</sub> occurs more often in Λ<sup>2</sup><i>U</i> than in <i>U</i>, namely 1, 2, 2 and 5 times against 0, 1, 0 and 2 times, and so it occurs in 𝔩. This leaves <i>U</i> = <b>1</b> ⊕ 2 Sym<sup>2</sup><i>Q</i>′. The image of 2<i>I</i> fixes a unit vector of <i>U</i>, so it lies in a subgroup SU(3), and SU(3) acts on the orthogonal complement of the vector as on ℂ<sup>3</sup>. Hence ℂ<sup>3</sup> is Sym<sup>2</sup><i>Q</i>′ as a representation of 2<i>I</i>. All these subgroups SU(3) are conjugate, because G<sub>2</sub> acts transitively on the unit sphere of ℝ<sup>7</sup>, and so this is the third row.

*The groups F<sub>4</sub>, E<sub>6</sub>, E<sub>7</sub> and E<sub>8</sub>* do not occur. They have the ranks <i>r</i> = 4, 6, 7, 8 and the dimensions 13<i>r</i>, 13<i>r</i>, 19<i>r</i>, 31<i>r</i>. Suppose first that −1 ∈ 2<i>I</i> acts trivially on 𝔩. Then

```math
𝔩=n_1\,\mathrm{Sym}^2Q'\oplus n_2\,(Q\otimes Q')\oplus n_3\,V_{4}.
```

Put <i>φ</i> = (1 + √5)/⁠2. A rotation of the icosahedron by 2<i>π</i>/⁠5 has the traces −1/⁠<i>φ</i>, −1, 0 on these three, and a rotation of order 3 has the traces 0, 1, −1. The bound gives <i>n</i><sub>1</sub>/⁠<i>φ</i> + <i>n</i><sub>2</sub> ≤ <i>s</i> for the first and <i>n</i><sub>3</sub> ≤ <i>n</i><sub>2</sub> + <i>s</i> for the second. Hence

```math
\dim\,𝔩=3n_1+4n_2+5n_3\le3n_1+9n_2+5s\le14s-\Bigl(\frac9\varphi-3\Bigr)n_1 .
```

The number in brackets is 2.56…, so dim 𝔩 ≤ 14<i>s</i>. This is 42, 98 and 112 for E<sub>6</sub>, E<sub>7</sub> and E<sub>8</sub>, which is too small. For F<sub>4</sub> we have dim 𝔩 = 52 and 14<i>s</i> = 56, so <i>n</i><sub>1</sub> ≤ 1. Then <i>n</i><sub>2</sub> ≤ 4 leaves only (<i>n</i><sub>1</sub>, <i>n</i><sub>2</sub>, <i>n</i><sub>3</sub>) = (0, 3, 8) and (1, 1, 9), and both violate <i>n</i><sub>3</sub> ≤ <i>n</i><sub>2</sub> + 4.

Suppose now that −1 acts nontrivially. We apply Lemma 3.3 to 2<i>I</i> → <i>L</i> and <i>C</i> = {±1}. The subalgebra 𝔥 that −1 fixes has rank <i>r</i> and is semisimple, and 2<i>I</i> acts on its simple ideals by inner automorphisms. On these −1 acts trivially, and they contain neither <b>1</b> nor <i>V</i><sub>2</sub>. By what we have shown, they are 𝔰𝔲(2), 𝔰𝔲(3) or 𝔤<sub>2</sub>. But the roots of 𝔥 are roots of 𝔩, and no two roots of 𝔩 have lengths in the ratio √3, as two roots of 𝔤<sub>2</sub> do. Only 𝔰𝔲(2) and 𝔰𝔲(3) are left, and dim 𝔥 ≤ 4<i>r</i>. The trace of −1 on 𝔩 is 2 dim 𝔥 − dim 𝔩, and by the bound it is at least −<i>r</i>. This gives dim 𝔩 ≤ 9<i>r</i>, which is too small. $`\square`$

*Proof of Proposition 3.2, last part: the icosahedron.* Let <i>P</i> be the rotation group of the icosahedron, <i>A</i><sub>5</sub>. In the same list only 2<i>I</i> × ℤ<sub><i>k</i></sub> with <i>k</i> prime to 30 has this quotient, so Γ is this group. This time we take only <i>C</i> = ℤ<sub><i>k</i></sub> in Lemma 3.3 and leave out −1, because Lemma 3.4 allows it to act nontrivially. If ad contains neither <b>1</b> nor <i>V</i><sub>2</sub>, then 𝔥 is semisimple, and by Lemma 3.4 its simple ideals are among 𝔰𝔲(2), 𝔰𝔲(3) and 𝔤<sub>2</sub>. Hence <i>H</i> is a quotient of a product of groups SU(2), SU(3) and G<sub>2</sub>, and the order of its centre has no prime divisor but 2 and 3. The centre contains <i>ρ</i>(ℤ<sub><i>k</i></sub>), so <i>ρ</i>(ℤ<sub><i>k</i></sub>) = 1. It follows that 𝔤 = 𝔥 is simple, and Lemma 3.4 gives one of the first three rows of Table 1. The homomorphism <i>ρ</i> is determined by the action on 𝔤, because two homomorphisms with the same action differ by a homomorphism from the perfect group 2<i>I</i> to the centre of <i>G</i>. $`\square`$

### 3.4 From levels to gaps

It remains to go from levels back to eigenvalues, for all Γ ⊂ U(2) and not only for those in SU(2).

*Proof of Theorem 1.1.* Let <i>R</i> = 1 and <i>Y</i> = <i>S</i><sup>3</sup>/⁠Γ with Γ ⊂ U(2). The coexact one-forms on the round unit sphere have the eigenvalues <i>m</i><sup>2</sup> with <i>m</i> ≥ 2, and the eigenspace of <i>m</i><sup>2</sup> is

```math
(V_m\otimes V_{m-2})\oplus(V_{m-2}\otimes V_m),
```

the first summand from level <i>m</i> and the second from level <i>m</i> − 2, see §2.5. An element <i>λp</i> of Γ, with <i>p</i> ∈ SU(2) and |⁠<i>λ</i>|⁠ = 1, acts by <i>p</i> on the first factors, and on the second factors by the diagonal matrix with the entries <i>λ</i> and $`\bar\lambda`$. The least eigenvalue is 4. On its eigenspace Γ acts by <i>V</i><sub>2</sub> on the first summand, and the second contains <b>1</b>, because a diagonal matrix fixes a nonzero vector of <i>V</i><sub>2</sub>. Hence the gap is 4 if ad contains <b>1</b> or a constituent of <i>V</i><sub>2</sub>.

Otherwise <i>ρ</i> is one of the four connections, by Proposition 3.2. Then Γ is Γ<sub>0</sub> × ℤ<sub><i>k</i></sub> with Γ<sub>0</sub> = 2<i>I</i> or 2<i>O</i>. Here Γ<sub>0</sub> lies in SU(2), because the faithful representations of 2<i>I</i> and 2<i>O</i> of rank two have determinant 1, and ℤ<sub><i>k</i></sub> consists of scalars and acts trivially on ad. The element −1 of Γ<sub>0</sub> acts trivially on ad, too, so only even <i>m</i> occur. For these the diagonal matrices fix a nonzero vector in <i>V</i><sub><i>m</i></sub> and in <i>V</i><sub><i>m</i>−2</sub>. Hence <i>m</i><sup>2</sup> occurs exactly when ad has a constituent in common with <i>V</i><sub><i>m</i></sub> or <i>V</i><sub><i>m</i>−2</sub> as a representation of Γ<sub>0</sub>. The least such <i>m</i> is the first level of the connection on <i>S</i><sup>3</sup>/⁠Γ<sub>0</sub>, which by §3.1 is 6 for the first connection and 4 for the others. $`\square`$

The first three connections live on trivial bundles, and the last one does not. A <i>G</i> bundle over a closed three-manifold <i>Y</i> is trivial exactly when its class in <i>H</i><sup>2</sup>(<i>Y</i>; <i>π</i><sub>1</sub>(<i>G</i>)) is zero. For a flat bundle over a spherical <i>Y</i> this class is the obstruction to lifting <i>ρ</i> to the simply connected covering group of <i>G</i>. The first three connections lift. The last does not, because in SU(2) it would be a fifth exception. So on trivial bundles, and for simply connected <i>G</i>, only the first three are left, and they all live on the Poincaré homology sphere and its quotients by ℤ<sub><i>k</i></sub>.

---

## 4. Every shape

What becomes of the four exceptions when the sphere is no longer round? In this section Γ is again a finite subgroup of SU(2), and the sphere has any shape (<i>a</i><sub>1</sub>, <i>a</i><sub>2</sub>, <i>a</i><sub>3</sub>). By §2.2 this covers every left-invariant metric. The shape has no influence on which levels occur, as we saw in §2.4, and Proposition 3.2 speaks only of this. So in every shape the same four connections are the only ones for which neither level 0 nor level 2 occurs. But the numbers <i>M</i>(<i>m</i>) do depend on the shape. On the round sphere they are 2, 3, 2, 3, 4, 5, 6, …, and we have to see how they move.

Figure 2 shows the gaps for the shapes (<i>a</i>, 1, 1) when Γ is not cyclic. On the round sphere, at <i>a</i> = 1, the trivial connection and the inclusion have the same gap. In all other shapes the two come apart, and every flat connection has a gap between them, except the four. These stay above. The gap of the inclusion belongs to level 2. So to show the same in every shape, we have to compare the other levels with level 2.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/ec-shapes.png?raw=true" width="68%" alt="The gaps in the shapes (a,1,1) divided by the gap of the inclusion, with a from 1/8 to 8 on a logarithmic scale. The inclusion is the line at 1. The trivial connection lies below it, touches it at a = 1, and all other flat connections lie between the two. The curve of the three exceptions with the first level 4 stays above 9/4 and is highest at a = 1/2. The curve of Q′ stays above 4 and reaches 9 at a = 1"></p>

**Figure 2.** The gaps in the shapes (<i>a</i>, 1, 1), as multiples of the gap of the inclusion. The curve of the trivial connection comes from §2.4, the others come from (9). The scale for <i>a</i> is logarithmic, and the Hopf circles that are stretched or squeezed have the length 2<i>π</i>/⁠<i>a</i>. In these shapes the three exceptions other than <i>Q</i>′ have the same gap. At the corners of a curve two eigenvalues of one level change places. The left corner of the curve of the other three, at $`a=\frac12`$, is their maximum in all shapes (Lemma 4.3). The dashed lines mark the constants $`\frac94`$, 4 and 9 of Theorem 1.2.

### 4.1 How the shape enters

The exterior derivative is the same in every shape, and only the star is different. So the curl of a shape will turn out to be the curl of the round sphere, followed by a diagonal matrix.

We write a one-form as the triple <i>f</i> = (<i>f</i><sub>1</sub>, <i>f</i><sub>2</sub>, <i>f</i><sub>3</sub>) of its coefficients, that is, as <i>f</i><sub>1</sub><i>θ</i><sub>1</sub> + <i>f</i><sub>2</sub><i>θ</i><sub>2</sub> + <i>f</i><sub>3</sub><i>θ</i><sub>3</sub>. Let <i>B</i> be the curl of the round unit sphere. From d<i>θ</i><sub>1</sub> = −2 <i>θ</i><sub>2</sub> ∧ <i>θ</i><sub>3</sub> and the orientation of §2.4 we get

```math
(Bf)_1=2f_1+X_3f_2-X_2f_3, \qquad (3)
```

and cyclically. In another shape the forms <i>θ</i><sub><i>j</i></sub>/⁠<i>a</i><sub><i>j</i></sub> are orthonormal, so ∗(<i>θ</i><sub>2</sub> ∧ <i>θ</i><sub>3</sub>) is multiplied by <i>a</i><sub>2</sub><i>a</i><sub>3</sub>/⁠<i>a</i><sub>1</sub>, and cyclically. Put

```math
d_1=\frac{a_2a_3}{a_1},\qquad d_2=\frac{a_3a_1}{a_2},\qquad d_3=\frac{a_1a_2}{a_3},
```

and let <i>D</i> multiply the three components of <i>f</i> by <i>d</i><sub>1</sub>, <i>d</i><sub>2</sub> and <i>d</i><sub>3</sub>. Then the curl of the shape is <i>DB</i> [HL, Lemma 5.2]. Any three positive numbers <i>d</i><sub>1</sub>, <i>d</i><sub>2</sub>, <i>d</i><sub>3</sub> come from exactly one shape, because <i>a</i><sub>1</sub><sup>2</sup> = <i>d</i><sub>2</sub><i>d</i><sub>3</sub>, and cyclically. On level 0 we have <i>B</i> = 2, and so <i>M</i>(0) is twice the least of the <i>d</i><sub><i>i</i></sub>.

By §2.5 we know the eigenvalues of <i>B</i>. On level <i>m</i> they are among <i>m</i> + 2, 0 and −<i>m</i>. But <i>B</i> and <i>D</i> do not commute, so what does this tell us about <i>DB</i>? We use the inner product on <i>V</i><sub><i>m</i></sub> ⊗ ℂ<sup>3</sup> that is invariant on <i>V</i><sub><i>m</i></sub> and standard on ℂ<sup>3</sup>. The <i>X</i><sub><i>j</i></sub> are skew-adjoint for it, and by (3) <i>B</i> is self-adjoint. So the image of <i>B</i> is orthogonal to the kernel, and on the image <i>B</i> has an inverse <i>B</i><sup>−1</sup>. Now take an eigenvector of the curl, <i>DBf</i> = <i>μf</i> with <i>μ</i> ≠ 0, and put <i>w</i> = <i>Bf</i>. Then <i>w</i> ≠ 0 and <i>f</i> = <i>μ</i><sup>−1</sup><i>Dw</i>. The vectors <i>f</i> and <i>B</i><sup>−1</sup><i>w</i> differ by an element of the kernel, so they have the same inner product with <i>w</i>. This gives

```math
\langle w,Dw\rangle=\mu\,\langle w,B^{-1}w\rangle . \qquad (4)
```

The operator on the left knows the shape, and the one on the right knows only the round sphere.

Formula (4) already shows that level 0 is the lowest level in every shape [HL, Proposition 5.4]. By the list in §2.5 the nonzero eigenvalues of <i>B</i> are at least 2 in absolute value on every level, so the right side is at most |⁠<i>μ</i>|⁠ |⁠<i>w</i>|⁠<sup>2</sup>/⁠2 in absolute value. The left side is at least |⁠<i>w</i>|⁠<sup>2</sup> times the least of the <i>d</i><sub><i>i</i></sub>. Hence |⁠<i>μ</i>|⁠ ≥ <i>M</i>(0). So no flat connection has a smaller gap than the trivial one, which has the gap <i>M</i>(0)<sup>2</sup>. Whenever ad contains <b>1</b>, the gap of <i>ρ</i> is also <i>M</i>(0)<sup>2</sup>.

### 4.2 Level two as a yardstick

No level lies below level 0. But for the four exceptions it is level 2 that matters: we want to know how far the higher levels lie above it. So we begin with <i>M</i>(2).

On the round unit sphere the right-invariant forms lie on level 2 and have the eigenvalue −2, see §2.5. Let <i>e</i><sub>1</sub>, <i>e</i><sub>2</sub>, <i>e</i><sub>3</sub> be the basis of <i>V</i><sub>2</sub> = ℂ<sup>3</sup> in which <i>X</i><sub>1</sub> maps <i>e</i><sub>1</sub>, <i>e</i><sub>2</sub>, <i>e</i><sub>3</sub> to 0, 2<i>e</i><sub>3</sub>, −2<i>e</i><sub>2</sub>, and cyclically. In this basis the right-invariant forms belong to the triple (<i>e</i><sub>1</sub>, <i>e</i><sub>2</sub>, <i>e</i><sub>3</sub>). What becomes of this triple in another shape? We keep the <i>e</i><sub><i>i</i></sub> and change only their weights. So we try <i>f</i><sub><i>i</i></sub> = <i>x</i><sub><i>i</i></sub><i>e</i><sub><i>i</i></sub> with numbers <i>x</i><sub><i>i</i></sub>, scaled such that <i>x</i><sub>1</sub> + <i>x</i><sub>2</sub> + <i>x</i><sub>3</sub> = 2. By (3)

```math
(Bf)_1=2(x_1-x_2-x_3)\,e_1=-4(1-x_1)\,e_1,
```

and cyclically. So <i>DBf</i> = −<i>νf</i> means that 4<i>d</i><sub><i>i</i></sub>(1 − <i>x</i><sub><i>i</i></sub>) = <i>νx</i><sub><i>i</i></sub>, that is, 1 − <i>x</i><sub><i>i</i></sub> = <i>ν</i>/⁠(<i>ν</i> + 4<i>d</i><sub><i>i</i></sub>). The three numbers 1 − <i>x</i><sub><i>i</i></sub> have the sum 1. So our guess works for a number <i>ν</i> &gt; 0 exactly when

```math
\frac{\nu}{\nu+4d_1}+\frac{\nu}{\nu+4d_2}+\frac{\nu}{\nu+4d_3}=1. \qquad (5)
```

There is exactly one such <i>ν</i>, because the left side grows from 0 to 3 with <i>ν</i>. Let <i>c</i><sub>1</sub>, <i>c</i><sub>2</sub> and <i>c</i><sub>3</sub> be the three summands, so that <i>x</i><sub><i>i</i></sub> = 1 − <i>c</i><sub><i>i</i></sub>. They are positive, their sum is 1, and

```math
4d_i=\nu\Bigl(\frac1{c_i}-1\Bigr). \qquad (6)
```

So <i>ν</i> gives the scale of the shape, and (<i>c</i><sub>1</sub>, <i>c</i><sub>2</sub>, <i>c</i><sub>3</sub>) gives its proportions. The round spheres are those with $`c_1=c_2=c_3=\frac13`$, and the unit sphere has <i>ν</i> = 2.

We now know one eigenvalue on level 2, namely −<i>ν</i>. The next lemma says that no nonzero one on this level is smaller in absolute value, and it measures all levels from 1 on against <i>ν</i>.

> **Lemma 4.1.** In every shape <i>M</i>(2) = <i>ν</i>, and $`M(m)\ge\frac{m+2}4\,\nu`$ for all <i>m</i> ≥ 1. For <i>m</i> ≥ 3 the inequality is strict.

*Proof.* As we have just seen, the triple with <i>f</i><sub><i>i</i></sub> = (1 − <i>c</i><sub><i>i</i></sub>)<i>e</i><sub><i>i</i></sub> satisfies <i>DBf</i> = −<i>νf</i>. Hence <i>M</i>(2) ≤ <i>ν</i>.

For the lower bound we estimate the two sides of (4). Let <i>μ</i> ≠ 0 be an eigenvalue on level <i>m</i> ≥ 1, and let <i>w</i> be as there. The nonzero eigenvalues of <i>B</i> are among <i>m</i> + 2 and −<i>m</i>. On its image we therefore have <i>B</i><sup>2</sup> − 2<i>B</i> = <i>m</i>(<i>m</i> + 2), and so <i>B</i><sup>−1</sup> = (<i>B</i> − 2)/⁠(<i>m</i>(<i>m</i> + 2)). By (3) the matrix <i>B</i> − 2 has zeros on the diagonal and the operators ±<i>X</i><sub><i>j</i></sub> elsewhere. On <i>V</i><sub><i>m</i></sub> the eigenvalues of <i>X</i><sub><i>j</i></sub> are <i>m</i>i, (<i>m</i> − 2)i, …, −<i>m</i>i, so |⁠<i>X</i><sub><i>j</i></sub><i>v</i>|⁠ ≤ <i>m</i>|⁠<i>v</i>|. This gives

```math
\lvert\langle w,B^{-1}w\rangle\rvert\le\frac1{m+2}\sum_{i\ne j}\lvert w_i\rvert\lvert w_j\rvert . \qquad (7)
```

Since <i>c</i><sub>1</sub> + <i>c</i><sub>2</sub> + <i>c</i><sub>3</sub> = 1, the Cauchy–Schwarz inequality and (6) give

```math
\sum_{i\ne j}\lvert w_i\rvert\lvert w_j\rvert=\Bigl(\sum_i\lvert w_i\rvert\Bigr)^2-\sum_i\lvert w_i\rvert^2\le\sum_i\Bigl(\frac1{c_i}-1\Bigr)\lvert w_i\rvert^2=\frac4\nu\,\langle w,Dw\rangle . \qquad (8)
```

With (4) this makes $`\langle w,Dw\rangle\le\frac{\lvert\mu\rvert}{m+2}\cdot\frac4\nu\,\langle w,Dw\rangle`$, and so $`\lvert\mu\rvert\ge\frac{m+2}4\,\nu`$. For <i>m</i> = 2 this is <i>M</i>(2) ≥ <i>ν</i>.

Suppose that $`\lvert\mu\rvert=\frac{m+2}4\,\nu`$. Then there is equality in (8). So the numbers |⁠<i>w</i><sub><i>i</i></sub>| are proportional to the <i>c</i><sub><i>i</i></sub>, and no <i>w</i><sub><i>i</i></sub> is zero. There is also equality in (7). There <i>w</i><sub>1</sub> stands next to <i>X</i><sub>2</sub> and to <i>X</i><sub>3</sub>, so this needs |⁠<i>X</i><sub>2</sub><i>w</i><sub>1</sub>|⁠ = |⁠<i>X</i><sub>3</sub><i>w</i><sub>1</sub>|⁠ = <i>m</i>|⁠<i>w</i><sub>1</sub>|. But <i>X</i><sub>1</sub><sup>2</sup> + <i>X</i><sub>2</sub><sup>2</sup> + <i>X</i><sub>3</sub><sup>2</sup> = −<i>m</i>(<i>m</i> + 2) on <i>V</i><sub><i>m</i></sub>, so

```math
\lvert X_1w_1\rvert^2+\lvert X_2w_1\rvert^2+\lvert X_3w_1\rvert^2=m(m+2)\lvert w_1\rvert^2 .
```

Hence 2<i>m</i><sup>2</sup> ≤ <i>m</i>(<i>m</i> + 2), and <i>m</i> ≤ 2. $`\square`$

Multiplied out, (5) says that <i>M</i>(2) is the positive root <i>ν</i> of <i>ν</i><sup>3</sup> + 2(<i>d</i><sub>1</sub> + <i>d</i><sub>2</sub> + <i>d</i><sub>3</sub>)<i>ν</i><sup>2</sup> = 32 <i>d</i><sub>1</sub><i>d</i><sub>2</sub><i>d</i><sub>3</sub>. For the shapes (<i>a</i>, 1, 1) this root is $`(\sqrt{1+8a^2}-1)/a`$. By (6) we have $`M(0)=\frac\nu2(\frac1c-1)`$, where <i>c</i> is the largest of the <i>c</i><sub><i>i</i></sub>. So <i>M</i>(0) = <i>M</i>(2) holds only for the round spheres, where all <i>c</i><sub><i>i</i></sub> are $`\frac13`$.

### 4.3 Level six

The first level of <i>Q</i>′ is 6, and by the lemma <i>M</i>(6) is more than 2<i>ν</i>. How large can it be? On the round sphere it is 3<i>ν</i>, and this is the maximum.

> **Lemma 4.2.** In every shape <i>M</i>(6) ≤ 3<i>ν</i>, with equality only for the round spheres.

*Proof.* For a shape that is not round we need one eigenvalue <i>μ</i> ≠ 0 on level 6 with |⁠<i>μ</i>|⁠ &lt; 3<i>ν</i>. Where should we look for it? On level 2 it was enough to look at the triples with <i>f</i><sub><i>i</i></sub> = <i>x</i><sub><i>i</i></sub><i>e</i><sub><i>i</i></sub>. These are the triples that do not change under the half-turns about the three axes, that is, under the right translations by i, j and k, which act on both factors of <i>V</i><sub>2</sub> ⊗ ℂ<sup>3</sup>. These half-turns are isometries in every shape. So on every level the curl preserves the space of the triples that they fix, and on level 6 this space has only dimension six. We compute the characteristic polynomial of the curl on it. One of its roots is 0. When we divide this root out, the signs at 0 and at ±3<i>ν</i> will give the eigenvalue.

We take <i>V</i><sub>6</sub> as the space of homogeneous cubic polynomials in <i>e</i><sub>1</sub>, <i>e</i><sub>2</sub>, <i>e</i><sub>3</sub> modulo the multiples of <i>e</i><sub>1</sub><sup>2</sup> + <i>e</i><sub>2</sub><sup>2</sup> + <i>e</i><sub>3</sub><sup>2</sup>, on which the <i>X</i><sub><i>j</i></sub> act as derivations. A triple is fixed by the half-turns exactly when <i>f</i><sub><i>i</i></sub> is odd in <i>e</i><sub><i>i</i></sub> and even in the other two variables. We read indices modulo 3. In <i>V</i><sub>6</sub> we have <i>e</i><sub><i>i</i></sub><sup>3</sup> = −<i>e</i><sub><i>i</i></sub>(<i>e</i><sub><i>i</i>+1</sub><sup>2</sup> + <i>e</i><sub><i>i</i>+2</sub><sup>2</sup>), so these are the triples with

```math
f_i=e_i\,(p_i\,e_{i+1}^2+q_i\,e_{i+2}^2),\qquad p_i,q_i\in ℂ.
```

By (3) the coefficients of <i>Bf</i> are

```math
p_1'=2p_1+2p_3+6q_2-2q_3,\qquad q_1'=2q_1+2q_2+6p_3-2p_2,
```

and cyclically. So in the order <i>p</i><sub>1</sub>, <i>q</i><sub>1</sub>, …, <i>p</i><sub>3</sub>, <i>q</i><sub>3</sub> the curl has the matrix

```math
\begin{pmatrix}d_1&&\\&d_2&\\&&d_3\end{pmatrix}\begin{pmatrix}2&S&T\\T&2&S\\S&T&2\end{pmatrix}\qquad\text{with}\quad S=\begin{pmatrix}0&6\\-2&2\end{pmatrix},\quad T=\begin{pmatrix}2&-2\\6&0\end{pmatrix},
```

where every entry of the first two matrices stands for a block of size two. The three derivatives of the function <i>e</i><sub>1</sub><i>e</i><sub>2</sub><i>e</i><sub>3</sub> form such a triple, and the curl takes it to 0. The characteristic polynomial of the matrix is therefore <i>μ</i> <i>χ</i>(<i>μ</i>) with a polynomial <i>χ</i> of degree five. Up to sign, its coefficients are the sums of the principal minors of each order, and such a minor is an integer times the product of the <i>d</i><sub><i>i</i></sub> that belong to its rows. The integer is a minor of the second matrix. We sort these minors by the numbers of their rows in the three blocks and add them up:

```math
\begin{array}{rccccccc}
\text{rows in the blocks}&1,0,0&2,0,0&1,1,0&2,1,0&1,1,1&2,1,1&2,2,1\\[2pt]
\text{sum of the minors}&4&4&-24&-64&-544&256&6144
\end{array}
```

For 2, 2, 0 and 2, 2, 2 the sum is 0. The order of the blocks does not matter: a cyclic exchange leaves the matrix as it is, and if we exchange every <i>p</i><sub><i>i</i></sub> with <i>q</i><sub><i>i</i></sub>, then <i>S</i> and <i>T</i> change places. In terms of the elementary symmetric functions <i>s</i><sub>1</sub>, <i>s</i><sub>2</sub>, <i>s</i><sub>3</sub> of <i>d</i><sub>1</sub>, <i>d</i><sub>2</sub>, <i>d</i><sub>3</sub> we get

```math
\chi(\mu)=\mu^5-4s_1\mu^4+4(s_1^2-8s_2)\mu^3+32(2s_1s_2+11s_3)\mu^2+256s_1s_3\,\mu-6144s_2s_3 .
```

For the round unit sphere this is (<i>μ</i> − 8)<sup>3</sup>(<i>μ</i> + 6)<sup>2</sup>. In every shape <i>χ</i>(0) &lt; 0. So <i>χ</i> has a root between −3<i>ν</i> and 0 if <i>χ</i>(−3<i>ν</i>) &gt; 0, and it has one between 0 and 3<i>ν</i> if <i>χ</i>(3<i>ν</i>) &gt; 0. In both cases <i>M</i>(6) &lt; 3<i>ν</i>. We now show that one of the two numbers is positive in every shape that is not round.

Put <i>x</i> = <i>c</i><sub>1</sub><i>c</i><sub>2</sub> + <i>c</i><sub>2</sub><i>c</i><sub>3</sub> + <i>c</i><sub>3</sub><i>c</i><sub>1</sub> and <i>y</i> = <i>c</i><sub>1</sub><i>c</i><sub>2</sub><i>c</i><sub>3</sub>. By (6)

```math
s_1=\nu\,\frac{x-3y}{4y},\qquad s_2=\nu^2\,\frac{1-2x+3y}{16y},\qquad s_3=\nu^3\,\frac{x-y}{64y},
```

and inserting this we find that <i>χ</i>(−3<i>ν</i>) and <i>χ</i>(3<i>ν</i>) are the products of 3<i>ν</i><sup>5</sup>/⁠(4<i>y</i><sup>2</sup>) with

```math
\begin{aligned}
A_-&=4x+44y-3(7x+9y)(x+y),\\
A_+&=4x-100y+5(x+5y)(x+15y).
\end{aligned}
```

The number 1 − 3<i>x</i> is half the sum of the squares of <i>c</i><sub>1</sub> − <i>c</i><sub>2</sub>, <i>c</i><sub>2</sub> − <i>c</i><sub>3</sub> and <i>c</i><sub>3</sub> − <i>c</i><sub>1</sub>. So we can write 3<i>x</i> = 1 − <i>z</i><sup>2</sup> with 0 ≤ <i>z</i> &lt; 1, and <i>z</i> = 0 only for the round spheres. Near the round sphere <i>A</i><sub>−</sub> is positive and <i>A</i><sub>+</sub> is not. Far from it <i>A</i><sub>−</sub> can be negative, but then <i>A</i><sub>+</sub> is positive. We treat the two regions separately, with two arguments that overlap a little around $`z=\frac3{10}`$.

Let $`z\ge\frac3{10}`$. Then $`x\le\frac{91}{300}`$, and therefore 236<i>x</i> &lt; 72. We take 25<i>A</i><sub>−</sub> + 11<i>A</i><sub>+</sub>, in which the terms 44<i>y</i> and −100<i>y</i> cancel, and get

```math
25A_-+11A_+=2x(72-236x)+2(x^2-50xy+1725y^2)>0,
```

because the last bracket is (<i>x</i> − 25<i>y</i>)<sup>2</sup> + 1100<i>y</i><sup>2</sup>. So <i>A</i><sub>−</sub> or <i>A</i><sub>+</sub> is positive.

Let $`0<z\le\frac3{10}`$, and let $`\frac{1+u}3`$ be the largest of the <i>c</i><sub><i>i</i></sub>, so that <i>u</i> ≥ 0. The <i>c</i><sub><i>i</i></sub> are the roots of <i>t</i><sup>3</sup> − <i>t</i><sup>2</sup> + <i>xt</i> − <i>y</i>. For $`t=\frac{1+u}3`$ this gives

```math
27y=1-3z^2+u^3-3z^2u=(1-2z)(1+z)^2+(u-z)^2(u+2z)\ge(1-2z)(1+z)^2 .
```

For fixed <i>x</i> the number <i>A</i><sub>−</sub> grows with <i>y</i>, because its derivative 44 − 48<i>x</i> − 54<i>y</i> is positive for $`x\le\frac13`$ and $`y\le\frac1{27}`$. So <i>A</i><sub>−</sub> is at least its value for 27<i>y</i> = (1 − 2<i>z</i>)⁠(1 + <i>z</i>)<sup>2</sup>. This value is

```math
\tfrac4{27}\,z^2(1+z)(7+z)(1-3z-z^2),
```

and it is positive for $`0<z\le\frac3{10}`$. $`\square`$

### 4.4 Level four

The first level of the other three exceptions is 4. By Lemma 4.1 <i>M</i>(4) is more than $`\frac32\,\nu`$, and on the round sphere it is 2<i>ν</i>. Is this the maximum again? It is not, and the shapes (<i>a</i>, 1, 1) show it. There we can write the eigenvalues down. Gibbons [Gibbons] was the first to compute the curl in these shapes, see [CV, Appendix D]. From [HL, Theorem 4.1] with <i>k</i> = <i>m</i> and <i>b</i> = 1, see also [CV, Theorem D.1], where <i>a</i> stands for our 1/⁠<i>a</i>, we get for even <i>m</i> ≥ 2

```math
M(m)=\begin{cases}
\min\Bigl\lbrace(m+2)\,a,\ \frac1a\Bigl(\sqrt{1+(6m-4)a^2+(m-2)^2a^4}-1\Bigr)\Bigr\rbrace&\text{for }a\le1,\\[4pt]
\frac1a\Bigl(\sqrt{1+m(m+2)a^2}-1\Bigr)&\text{for }a\ge1.
\end{cases} \qquad (9)
```

For fixed <i>a</i> this grows with <i>m</i>. The element −1 acts trivially on ad for the four exceptions, so only even levels occur for them. Hence in these shapes the gap of each exception is <i>M</i>(<i>m</i>)<sup>2</sup> for its first level <i>m</i>, and the three with the first level 4 have the same gap. Figure 2 shows these gaps, divided by <i>M</i>(2)<sup>2</sup>.

In the shape $`(\frac12,1,1)`$, at the left corner of the curve of the three, both expressions for <i>m</i> = 4 are 3, and <i>ν</i> = <i>M</i>(2) = 2(√3 − 1). So there $`M(4)=\frac34(1+\sqrt3)\,\nu=2.04\ldots\,\nu`$. No shape gives more.

> **Lemma 4.3.** In every shape $`M(4)\le\frac34(1+\sqrt3)\,\nu`$, with equality only for the multiples of $`(\frac12,1,1)`$, $`(1,\frac12,1)`$ and $`(1,1,\frac12)`$.

*Proof.* When we multiply the shape by a number, <i>M</i>(4) and <i>ν</i> are multiplied by it, too. So we may assume that <i>ν</i> = 4. Then $`d_i=\frac1{c_i}-1`$ by (6), and <i>c</i><sub>1</sub> + <i>c</i><sub>2</sub> + <i>c</i><sub>3</sub> = 1 says that

```math
d_1d_2d_3=d_1+d_2+d_3+2 .
```

We number the axes such that <i>d</i><sub>1</sub> is the least of the <i>d</i><sub><i>i</i></sub>, and we write <i>δ</i> = <i>d</i><sub>1</sub> and <i>σ</i> = <i>d</i><sub>2</sub> + <i>d</i><sub>3</sub>. The largest <i>c</i><sub><i>i</i></sub> is at least $`\frac13`$, so 0 &lt; <i>δ</i> ≤ 2. Put $`\xi=\frac12(1+\sqrt3)`$. This is the positive number with 2<i>ξ</i>(<i>ξ</i> − 1) = 1. For <i>κ</i> = 6<i>ξ</i> = 3(1 + √3) we have to show that <i>M</i>(4) ≤ <i>κ</i>.

Again we look for an eigenvalue in a small space, but this time we take the triples that the half-turn about the first axis fixes and that the other two half-turns multiply by −1. Here <i>V</i><sub>4</sub> consists of the homogeneous quadratic polynomials in <i>e</i><sub>1</sub>, <i>e</i><sub>2</sub>, <i>e</i><sub>3</sub> modulo the multiples of <i>e</i><sub>1</sub><sup>2</sup> + <i>e</i><sub>2</sub><sup>2</sup> + <i>e</i><sub>3</sub><sup>2</sup>, and the triples are

```math
f=\bigl(p\,e_2^2+q\,e_3^2,\ r\,e_1e_2,\ s\,e_1e_3\bigr),\qquad p,q,r,s\in ℂ.
```

By (3) the curl acts on the coefficients <i>p</i>, <i>q</i>, <i>r</i>, <i>s</i> by the matrix

```math
\begin{pmatrix}d_1&&&\\&d_1&&\\&&d_2&\\&&&d_3\end{pmatrix}\begin{pmatrix}2&0&4&2\\0&2&2&4\\4&0&2&-2\\0&4&-2&2\end{pmatrix}.
```

It takes the derivatives of the function <i>e</i><sub>2</sub><i>e</i><sub>3</sub> to 0. So its characteristic polynomial is <i>μ</i> <i>χ</i>(<i>μ</i>), and from the principal minors we get

```math
\chi(\mu)=\mu^3-(4d_1+2d_2+2d_3)\,\mu^2+\bigl(4d_1^2-8d_1(d_2+d_3)\bigr)\mu+24d_1^2(d_2+d_3)+96d_1d_2d_3 .
```

For <i>ν</i> = 4 we can replace <i>d</i><sub>1</sub><i>d</i><sub>2</sub><i>d</i><sub>3</sub> by <i>δ</i> + <i>σ</i> + 2, and then

```math
\chi(\mu)=\mu(\mu-2\delta)^2+96(\delta+2)-2\sigma\bigl((\mu+2\delta)^2-16(\delta^2+3)\bigr).
```

Since <i>χ</i>(0) &gt; 0, there is an eigenvalue <i>μ</i> ≠ 0 with |⁠<i>μ</i>|⁠ &lt; <i>κ</i> if <i>χ</i>(<i>κ</i>) &lt; 0 or <i>χ</i>(−<i>κ</i>) &lt; 0. Suppose now that <i>χ</i>(<i>κ</i>) ≥ 0 and <i>χ</i>(−<i>κ</i>) ≥ 0. We show that the shape is then one of those in the lemma. In these shapes there is equality, as we have just seen.

*First we show that <i>δ</i> ≥ <i>ξ</i>.* Put <i>β</i><sub>+</sub> = (<i>κ</i> + 2<i>δ</i>)<sup>2</sup> − 16(<i>δ</i><sup>2</sup> + 3) and <i>β</i><sub>−</sub> = 16(<i>δ</i><sup>2</sup> + 3) − (<i>κ</i> − 2<i>δ</i>)<sup>2</sup>. Then

```math
\chi(\kappa)=\kappa(\kappa-2\delta)^2+96(\delta+2)-2\sigma\beta_+,\qquad
\chi(-\kappa)=-\kappa(\kappa+2\delta)^2+96(\delta+2)+2\sigma\beta_- .
```

As a function of <i>δ</i> the number <i>β</i><sub>+</sub> is concave, and it is positive for <i>δ</i> = 0 and for <i>δ</i> = 2. So it is positive. The number <i>β</i><sub>−</sub> is positive as well, because <i>χ</i>(−<i>κ</i>) ≥ 0 and <i>κ</i>(<i>κ</i> + 2<i>δ</i>)<sup>2</sup> &gt; <i>κ</i><sup>3</sup> + 4<i>κ</i><sup>2</sup><i>δ</i> &gt; 96(<i>δ</i> + 2). We multiply <i>χ</i>(−<i>κ</i>) by <i>β</i><sub>+</sub> and <i>χ</i>(<i>κ</i>) by <i>β</i><sub>−</sub> and add. Then <i>σ</i> cancels, and with <i>κ</i><sup>2</sup> = 36 + 18√3 we get

```math
0\le\beta_+\chi(-\kappa)+\beta_-\chi(\kappa)=96\kappa\Bigl(\delta^4+(6-3\sqrt3)\,\delta^2+16\delta-\tfrac{45}4-9\sqrt3\Bigr).
```

The bracket grows with <i>δ</i>, and it is 0 for <i>δ</i> = <i>ξ</i>. Hence <i>δ</i> ≥ <i>ξ</i>.

*Then <i>σ</i> cannot be large.* Since <i>ν</i> = 4, we have

```math
(\delta d_2-1)(\delta d_3-1)=(\delta+1)^2 .
```

Both factors are at least <i>δ</i><sup>2</sup> − 1, and this is positive. For a given product the sum of the factors is largest when one of them is as small as it can be. So <i>σ</i> ≤ <i>δ</i> + <i>ε</i> with <i>ε</i> = 2/⁠(<i>δ</i> − 1), and there is equality only when <i>d</i><sub>2</sub> or <i>d</i><sub>3</sub> is <i>δ</i>. Since <i>β</i><sub>−</sub> &gt; 0, the number <i>χ</i>(−<i>κ</i>) is at most its value for <i>d</i><sub>2</sub> = <i>δ</i> and <i>d</i><sub>3</sub> = <i>ε</i>. There <i>χ</i>(<i>μ</i>) = (<i>μ</i> − 6<i>δ</i>)⁠(<i>μ</i><sup>2</sup> − 2<i>εμ</i> − 20<i>δε</i> − 4<i>δ</i><sup>2</sup>), and so the value is

```math
-\frac{\kappa+6\delta}{\delta-1}\,U(\delta)\qquad\text{with}\quad U(\delta)=(\kappa^2-4\delta^2)(\delta-1)+4\kappa-40\delta .
```

Between <i>ξ</i> and 2 the function <i>U</i> is concave. It is 0 for <i>δ</i> = <i>ξ</i>, and for <i>δ</i> = 2 it is 30√3 − 48 &gt; 0. So <i>U</i>(<i>δ</i>) is positive for <i>ξ</i> &lt; <i>δ</i> ≤ 2, and since <i>χ</i>(−<i>κ</i>) ≥ 0, only <i>δ</i> = <i>ξ</i> is left, with equality everywhere. Then <i>ε</i> = 2/⁠(<i>ξ</i> − 1) = 4<i>ξ</i>, the <i>d</i><sub><i>i</i></sub> are <i>ξ</i>, <i>ξ</i> and 4<i>ξ</i> in some order, and since <i>a</i><sub>1</sub><sup>2</sup> = <i>d</i><sub>2</sub><i>d</i><sub>3</sub>, and cyclically, the shape is one of those in the lemma. $`\square`$

### 4.5 Comparing the gaps

Now we can put the gaps in order. For a cyclic Γ they are all the same. Otherwise the inclusion has the gap <i>ν</i><sup>2</sup>, and a connection for which level 0 or level 2 occurs has at most this gap. For the exceptions the three lemmas give the bounds of Theorem 1.2. That its constants cannot be improved is seen on the round sphere, in the shape $`(\frac12,1,1)`$, and on spheres that are stretched more and more.

*Proof of Theorem 1.2.* Suppose first that Γ is cyclic. By the first part of the proof of Proposition 3.2, ad then contains <b>1</b> for every flat connection. So by §4.1 all flat connections on <i>S</i><sup>3</sup>/⁠Γ have the same gap <i>M</i>(0)<sup>2</sup>, and the inclusion is one of them.

Suppose now that Γ is not cyclic. We begin with the inclusion, for which ad = <i>V</i><sub>2</sub>. As we saw in §3.3, Γ acts irreducibly on ℂ<sup>2</sup>. By Schur's lemma <i>V</i><sub>1</sub> ⊗ <i>V</i><sub>1</sub> = <b>1</b> ⊕ <i>V</i><sub>2</sub> contains <b>1</b> only once, and level 0 does not occur. By the list in §2.1 the order of Γ is even, so Γ contains −1, the only element of order 2 in SU(2). This element acts trivially on <i>V</i><sub>2</sub> and as (−1)<sup><i>m</i></sup> on <i>V</i><sub><i>m</i></sub>, so no odd level occurs. Level 2 occurs, and by Lemma 4.1 all higher levels have <i>M</i>(<i>m</i>) &gt; <i>ν</i>. The gap of the inclusion is therefore <i>ν</i><sup>2</sup>.

Let <i>ρ</i> be any flat <i>G</i> connection on <i>S</i><sup>3</sup>/⁠Γ. If ad contains <b>1</b> or a constituent of <i>V</i><sub>2</sub>, then level 0 or level 2 occurs, and the gap is at most <i>ν</i><sup>2</sup>, because <i>M</i>(0) ≤ <i>M</i>(2) = <i>ν</i>. Otherwise <i>ρ</i> is one of the four connections of Table 1, by Proposition 3.2, and <i>k</i> = 1, because ±1 are the only scalars in SU(2). By §3.1 the first level is 6 for <i>Q</i>′ and 4 for the other three. From Lemma 4.1 we see that the gap is more than $`(\frac84\,\nu)^2=4\nu^2`$ for <i>Q</i>′ and more than $`(\frac64\,\nu)^2=\frac94\,\nu^2`$ for the other three. For <i>Q</i>′ level 6 occurs, so by Lemma 4.2 the gap is at most 9<i>ν</i><sup>2</sup>. For the other three level 4 occurs, so by Lemma 4.3 the gap is at most $`\frac9{16}(1+\sqrt3)^2\nu^2=\frac98(2+\sqrt3)\,\nu^2`$.

It remains to see that the constants cannot be improved. On the round sphere the gap of <i>Q</i>′ is 9 times that of the inclusion. In the shape $`(\frac12,1,1)`$ the gap of the other three is $`M(4)^2=\frac98(2+\sqrt3)\,\nu^2`$, see §4.4. For the other two constants we stretch the sphere and take the shape (<i>a</i>, 1, 1) with small <i>a</i>. Here <i>d</i><sub>1</sub> = 1/⁠<i>a</i> and <i>d</i><sub>2</sub> = <i>d</i><sub>3</sub> = <i>a</i>. Let <i>v</i> ∈ <i>V</i><sub><i>m</i></sub> be a highest weight vector for <i>X</i><sub>1</sub>, which means that <i>X</i><sub>1</sub><i>v</i> = <i>m</i>i <i>v</i> and <i>X</i><sub>2</sub><i>v</i> = i <i>X</i><sub>3</sub><i>v</i>. By (3) <i>B</i> multiplies the triple (0, <i>v</i>, −i <i>v</i>) by <i>m</i> + 2, and <i>D</i> multiplies it by <i>a</i>. So (<i>m</i> + 2)<i>a</i> is an eigenvalue on level <i>m</i>. For <i>m</i> = 2 this gives <i>ν</i> ≤ 4<i>a</i>. As <i>a</i> → 0, the first summand in (5) then tends to 0. The other two are equal, so they tend to $`\frac12`$, and <i>ν</i>/⁠<i>a</i> tends to 4. The gap of <i>Q</i>′ is at most (8<i>a</i>)<sup>2</sup>, and the gaps of the other three are at most (6<i>a</i>)<sup>2</sup>. Divided by <i>ν</i><sup>2</sup> these bounds tend to 4 and to $`\frac94`$. $`\square`$

---

## 5. Instantons

Far out on ℂ<sup>2</sup>/⁠Γ an instanton of finite energy is almost flat, and it approaches a flat connection on <i>S</i><sup>3</sup>/⁠Γ. How fast does it get there? The four exceptions stand out again: no other flat limit forces an instanton to fade so fast. This is Theorem 1.3, and in this section we prove it, together with Theorem 1.4. We begin with a linear model, which shows where the exponent comes from. A comparison of energies then shows that no instanton decays more slowly than the model. The rest of the section finds instantons that decay no faster. They exist near infinity for every flat limit. On some of the complete spaces that Kronheimer constructed they exist for every flat limit in SU(<i>N</i>) and PU(<i>N</i>), and for all four exceptions. At the end we look at the exponents 10 and 8 once more, in the graph of 2<i>I</i>.

### 5.1 The end and a linear model

Let Γ be a finite subgroup of SU(2). An end ℂ<sup>2</sup>/⁠Γ consists of the <i>z</i> ∈ ℂ<sup>2</sup> with |⁠<i>z</i>|⁠ &gt; <i>r</i><sub>0</sub>, modulo Γ, and of a metric <i>g</i> such that for some <i>s</i> &gt; 0

```math
\nabla^l(g-g_0)=O(\lvert z\rvert^{-s-l})\qquad\text{for all }l\ge0. \qquad (10)
```

Here <i>g</i><sub>0</sub> is the flat metric and ∇ its derivative. The orientation is that of ℂ<sup>2</sup>. Let <i>A</i> be an anti-self-dual <i>G</i> connection on an end, with finite energy $`\int\lvert F_A\rvert^2`$. Then there are a flat connection <i>ρ</i> on <i>S</i><sup>3</sup>/⁠Γ and a gauge in which

```math
A=\rho+a,\qquad\nabla^la=O(\lvert z\rvert^{-3-l})\qquad\text{for all }l\ge0. \qquad (11)
```

We call <i>ρ</i> the *flat limit* of <i>A</i>. It is well defined up to gauge equivalence: since <i>G</i> is compact, the restrictions of <i>A</i> to the spheres |⁠<i>z</i>|⁠ = <i>r</i> have gauge equivalent limits in all gauges in which they converge.

For <i>s</i> = 4 this is [Walpuski, Proposition 5.4], where it is deduced from Uhlenbeck's theorem on removable singularities. Here is an argument for every <i>s</i> &gt; 0. It looks first at the curvature, then at its derivatives, and then at the connection. Far out |⁠<i>z</i>|⁠<sup>2</sup>|⁠<i>F</i><sub><i>A</i></sub>| is small, because the energy is finite [Uhlenbeck, Theorem 3.5]. From this one gets <i>F</i><sub><i>A</i></sub> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−4</sup>), whatever the flat limit is. For <i>s</i> ≥ 2 this is [GP, Theorem 1.2], and for every <i>s</i> &gt; 0 it is [Vieira, Corollary 2]. We apply them to the pull-back of <i>A</i> to the <i>z</i> ∈ ℂ<sup>2</sup> with |⁠<i>z</i>|⁠ &gt; <i>r</i><sub>0</sub>. The metric extends to a complete one on ℂ<sup>2</sup>, as they assume, and the proofs use the connection only for large |⁠<i>z</i>|. For the derivatives we rescale the ball of radius |⁠<i>z</i>|⁠/⁠2 about <i>z</i> to unit size. Then the metric is close to the flat one, and the curvature is <i>O</i>(|⁠<i>z</i>|⁠<sup>−2</sup>). On such a ball there is a gauge in which the connection form is <i>O</i>(|⁠<i>z</i>|⁠<sup>−2</sup>), too, and in which the equation ∗<i>F</i><sub><i>A</i></sub> = −<i>F</i><sub><i>A</i></sub> becomes elliptic [Uhlenbeck]. So on a smaller ball all derivatives are <i>O</i>(|⁠<i>z</i>|⁠<sup>−2</sup>) as well, and before the rescaling this means $`\nabla_A^lF_A=O(\lvert z\rvert^{-4-l})`$. Now take a frame that is parallel along the rays, and let <i>α</i><sub><i>r</i></sub> be the pull-back of the connection form to <i>S</i><sup>3</sup>/⁠Γ under <i>ω</i> ↦ <i>rω</i>. The derivative of <i>α</i><sub><i>r</i></sub> with respect to <i>r</i> is a component of the curvature. It is <i>O</i>(<i>r</i><sup>−3</sup>), and by induction on the order so are its derivatives along <i>S</i><sup>3</sup>/⁠Γ. So <i>α</i><sub><i>r</i></sub> converges for <i>r</i> → ∞, and its distance from the limit is <i>O</i>(<i>r</i><sup>−2</sup>), again with all derivatives. The curvature of <i>α</i><sub><i>r</i></sub> is also <i>O</i>(<i>r</i><sup>−2</sup>), so the limit is a flat connection. This is <i>ρ</i>, and we have (11).

When can the exponent be larger than 4? Near infinity <i>a</i> is small, so we look at the linear equation first, and at the flat metric. Let <i>β</i> be a one-form on <i>S</i><sup>3</sup>/⁠Γ with values in ad and with ∗d<i>β</i> = <i>μβ</i> on the round unit sphere, where <i>μ</i> &gt; 0. We extend it to the end, constant along the rays. Then

```math
\mathrm d\bigl(\lvert z\rvert^{-\mu}\beta\bigr)=\mu\,\lvert z\rvert^{-\mu}\Bigl(\ast\beta-\frac{\mathrm d\lvert z\rvert}{\lvert z\rvert}\wedge\beta\Bigr),
```

where ∗ is the star of <i>S</i><sup>3</sup>. The star of ℂ<sup>2</sup> exchanges the two forms in the brackets, so the right side is anti-self-dual. At <i>z</i> the form <i>β</i> has the size |⁠<i>z</i>|⁠<sup>−1</sup>, and the right side has the size |⁠<i>z</i>|⁠<sup>−<i>μ</i>−2</sup>. So the positive eigenvalues of the curl set the rates, and the least of them gives the slowest decay. By §2.5 the positive eigenvalue on level <i>m</i> is <i>m</i> + 2. If <i>m</i> is the first level of <i>ρ</i>, we expect the exponent <i>m</i> + 4.

For the flat metric there is a quick way to see that the curvature is at least this small. We turn the end inside out, as in §5.3, so that infinity becomes the origin of another ℝ<sup>4</sup> with the coordinate <i>y</i>. By Uhlenbeck's theorem the instanton extends over the origin, and Γ acts on the fibre there by <i>ρ</i>. Now look at the Taylor series of the curvature at the origin, in a radial gauge. The group fixes the constant anti-self-dual forms on the <i>y</i>-space, so the terms of degree <i>j</i> are made of Γ-invariant polynomials of degree <i>j</i> with values in ad. The polynomials of degree <i>j</i> on ℝ<sup>4</sup> are made of the representations <i>V</i><sub><i>j</i></sub>, <i>V</i><sub><i>j</i>−2</sub>, …. So there are no invariant ones unless one of these levels occurs, and all terms of degree less than <i>m</i> vanish. The curvature is <i>O</i>(|⁠<i>y</i>|⁠<sup><i>m</i></sup>), and on the end this is <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>m</i>−4</sup>). For other metrics the added point is in general not a smooth point of the metric, and the Taylor series may stop too early. In §5.2 we therefore argue differently.

This is not the gap in disguise. From level 2 on, the curl also has the eigenvalue −<i>m</i>, which has the smaller absolute value. The gap comes from −<i>m</i>, and the exponent comes from <i>m</i> + 2, see Table 2. The trivial connection and the inclusion have the same gap on the round sphere, but not the same exponent.

**Table 2.** The gap on the round unit sphere and the exponent of the decay. Both come from the nonzero eigenvalues of the curl on the first level.

| flat limit | first level | eigenvalues | gap | exponent |
|:---|:---:|:---:|:---:|:---:|
| the trivial connection | 0 | 2 | 4 | 4 |
| the inclusion, Γ not cyclic | 2 | 4,  −2 | 4 | 6 |
| the exceptions other than <i>Q</i>′ | 4 | 6,  −4 | 16 | 8 |
| <i>Q</i>′ | 6 | 8,  −6 | 36 | 10 |

### 5.2 The rate

> **Proposition 5.1.** Let <i>A</i> be an anti-self-dual <i>G</i> connection of finite energy on an end ℂ<sup>2</sup>/⁠Γ, and let <i>m</i> be the first level of its flat limit. Then <i>F</i><sub><i>A</i></sub> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>m</i>−4</sup>).

On cylinders there is a well-known analogue [MMR]. The review in [DH, §§2A.2 and 2C.2] assumes that the metric approaches the cylinder at least at the rate that the flat limit sets, and it finds the rate of the connection up to an arbitrarily small loss. An end is conformal to a cylinder, with log|⁠<i>z</i>| as the length, up to an error of the size |⁠<i>z</i>|⁠<sup>−<i>s</i></sup>, and on Kronheimer's spaces <i>s</i> is 4. But for the flat limit <i>Q</i>′ the curvature will turn out to be <i>O</i>(|⁠<i>z</i>|⁠<sup>−10</sup>), and measured on this cylinder that is <i>O</i>(|⁠<i>z</i>|⁠<sup>−8</sup>). So on these spaces the connection approaches its limit faster than the metric does. We therefore argue with the energy, as one also does on cylinders [DK, §7.3], [Tsukamoto, §4.3]. For metrics that only approach a cylinder over <i>S</i><sup>3</sup>, Groisser and Parker found the exact exponent in this way [GP, §2]. Let <i>E</i>(<i>r</i>) be the energy of <i>A</i> outside the sphere |⁠<i>z</i>|⁠ = <i>r</i>. By Stokes' theorem it is an integral over this sphere, and there the curl bounds it by the square of the curvature. But the square of the curvature on the sphere is also what <i>E</i> loses when <i>r</i> grows. This gives a differential inequality for <i>E</i>.

*Proof.* We use an invariant inner product on 𝔤. In the gauge of (11) we have $`F_A=\mathrm da+\frac12[a\wedge a]`$, and since <i>A</i> is anti-self-dual,

```math
\lvert F_A\rvert^2\,\mathrm{dvol}=-\langle F_A\wedge F_A\rangle=-\mathrm d\Bigl(\langle a\wedge\mathrm da\rangle+\tfrac13\langle a\wedge[a\wedge a]\rangle\Bigr).
```

The form in the brackets is <i>O</i>(|⁠<i>z</i>|⁠<sup>−7</sup>), so its integral over the sphere |⁠<i>z</i>|⁠ = <i>r</i> tends to 0 as <i>r</i> → ∞. Let <i>α</i> be the pull-back of <i>a</i> to <i>S</i><sup>3</sup>/⁠Γ under <i>ω</i> ↦ <i>rω</i>. Then Stokes' theorem gives

```math
E(r)=\int_{S^3/\Gamma}\langle\alpha\wedge\mathrm d\alpha\rangle+\tfrac13\langle\alpha\wedge[\alpha\wedge\alpha]\rangle , \qquad (12)
```

and <i>α</i> is <i>O</i>(<i>r</i><sup>−2</sup>) together with its derivatives.

The integral does not change under gauge transformations exp <i>ξ</i>. For large <i>r</i> the implicit function theorem gives one with <i>ξ</i> = <i>O</i>(<i>r</i><sup>−2</sup>), orthogonal to the parallel sections, after which <i>α</i> is coclosed, and <i>α</i> is still <i>O</i>(<i>r</i><sup>−2</sup>) together with its derivatives. Since Γ is finite, there are no harmonic one-forms on <i>S</i><sup>3</sup>/⁠Γ with values in ad. Hence <i>α</i> is a sum of eigenforms of the curl with eigenvalues <i>μ</i> ≠ 0. An eigenform <i>α</i><sub><i>μ</i></sub> contributes <i>μ</i>‖<i>α</i><sub><i>μ</i></sub>‖<sup>2</sup> = <i>μ</i><sup>−1</sup>‖d<i>α</i><sub><i>μ</i></sub>‖<sup>2</sup> to the first term of (12). By §2.5 all |⁠<i>μ</i>| are at least 2, and the positive <i>μ</i> are at least <i>m</i> + 2. Therefore

```math
\lVert\alpha\rVert\le\tfrac12\,\lVert\mathrm d\alpha\rVert,\qquad\int_{S^3/\Gamma}\langle\alpha\wedge\mathrm d\alpha\rangle\le\frac1{m+2}\,\lVert\mathrm d\alpha\rVert^2 .
```

In this gauge the pull-back of <i>F</i><sub><i>A</i></sub> is $`\Phi=\mathrm d\alpha+\frac12[\alpha\wedge\alpha]`$. Since |⁠<i>α</i>| is <i>O</i>(<i>r</i><sup>−2</sup>) everywhere, the norms of Φ and d<i>α</i> differ only by a factor 1 + <i>O</i>(<i>r</i><sup>−2</sup>), and the cubic term of (12) is <i>O</i>(<i>r</i><sup>−2</sup>) ‖d<i>α</i>‖<sup>2</sup>. We obtain

```math
E(r)\le\frac{1+O(r^{-2})}{m+2}\,\lVert\Phi\rVert^2 .
```

For the flat metric the radial and the tangential part of an anti-self-dual form have the same size, and so −<i>rE</i>′⁠(<i>r</i>) = 2‖Φ‖<sup>2</sup>. For <i>g</i> this is true up to a factor 1 + <i>O</i>(<i>r</i><sup>−<i>s</i></sup>), by (10). Let <i>s</i>′ &gt; 0 be the smaller one of <i>s</i> and 2. Together we get

```math
-rE'(r)\ge(2m+4)\bigl(1-O(r^{-s'})\bigr)E(r).
```

If <i>E</i>(<i>r</i>) = 0 for some <i>r</i>, there is nothing to prove. Otherwise the derivative of log <i>E</i> is at most −(2<i>m</i> + 4)/⁠<i>r</i> + <i>O</i>(<i>r</i><sup>−1−<i>s</i>′</sup>), and <i>E</i>(<i>r</i>) = <i>O</i>(<i>r</i><sup>−2<i>m</i>−4</sup>).

It remains to go from the energy to the curvature at a point <i>z</i>. We rescale the ball of radius |⁠<i>z</i>|⁠/⁠2 about <i>z</i> to unit size. On it <i>F</i><sub><i>A</i></sub> solves the linear elliptic system d<sub><i>A</i></sub><i>F</i><sub><i>A</i></sub> = 0, ∗<i>F</i><sub><i>A</i></sub> = −<i>F</i><sub><i>A</i></sub>, whose coefficients are bounded together with their derivatives, by (10) and (11). The interior estimates for such systems bound |⁠<i>z</i>|⁠<sup>4</sup>|⁠<i>F</i><sub><i>A</i></sub>(<i>z</i>)|⁠<sup>2</sup> by a constant times <i>E</i>(|⁠<i>z</i>|⁠/⁠2), and so |⁠<i>F</i><sub><i>A</i></sub>(<i>z</i>)|⁠<sup>2</sup> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−2<i>m</i>−8</sup>). $`\square`$

All errors in the proof are factors 1 + <i>O</i>(<i>r</i><sup>−<i>s</i>′</sup>) with <i>s</i>′ &gt; 0. This is why nothing is lost in the exponent, however slowly the metric approaches the flat one. For self-dual connections the signs change. The same proof then works with the eigenvalues −<i>m</i> and gives the exponent <i>m</i> + 2, where <i>m</i> is the least level from 2 on that occurs. This is 4 for the inclusion and 8 for <i>Q</i>′, and Proposition 5.2 with the signs changed shows that it is the best exponent.

### 5.3 Instantons near infinity

Proposition 5.1 is a bound. Could all instantons with a given flat limit decay faster? No.

> **Proposition 5.2.** Let <i>ρ</i> be a flat <i>G</i> connection on <i>S</i><sup>3</sup>/⁠Γ with the first level <i>m</i>. On an end ℂ<sup>2</sup>/⁠Γ with the flat metric there is an anti-self-dual <i>G</i> connection <i>A</i> of finite energy with the flat limit <i>ρ</i> for which |⁠<i>z</i>|⁠<sup><i>m</i>+4</sup>|⁠<i>F</i><sub><i>A</i></sub>| does not tend to 0.

For Theorem 1.3 the flat metric is enough, because there one exponent has to serve all ends with the group Γ. On a given end with another metric the best exponent might be larger.

For the proof we move infinity to the origin of another ℝ<sup>4</sup>. There the model of §5.1 is a polynomial, and close to it there is a solution of the full equation.

*Proof.* Let <i>κ</i> be a linear isometry of ℝ<sup>4</sup> = ℂ<sup>2</sup> that reverses the orientation, and put <i>z</i> = <i>κ</i>(<i>y</i>)/⁠|⁠<i>y</i>|⁠<sup>2</sup>. This map preserves angles and the orientation. It therefore takes anti-self-dual forms to anti-self-dual forms, and a two-form of the size |⁠<i>y</i>|⁠<sup><i>k</i></sup> at <i>y</i> has the size |⁠<i>z</i>|⁠<sup>−<i>k</i>−4</sup> at <i>z</i>. The group Γ acts on the <i>y</i>-space by the maps <i>κ</i><sup>−1</sup><i>γκ</i>. Let <i>β</i> ≠ 0 be a form as in §5.1 on level <i>m</i> with the eigenvalue <i>m</i> + 2, and write <i>a</i> = |⁠<i>z</i>|⁠<sup>−<i>m</i>−2</sup><i>β</i> and <i>η</i> = d<i>a</i> in terms of <i>y</i>. The form <i>η</i> is closed and anti-self-dual and has the size |⁠<i>y</i>|⁠<sup><i>m</i></sup>. So its coefficients are harmonic functions that are bounded near 0 and homogeneous of degree <i>m</i>, and hence they are polynomials. By the formula in §5.1 the contraction of <i>η</i> with the radial field of the <i>y</i>-space is (<i>m</i> + 2) <i>a</i>, so the coefficients of <i>a</i> are polynomials, too.

Let <i>U</i> be the unit ball. For a small <i>δ</i> &gt; 0 we look for a one-form <i>b</i> on <i>U</i> with values in 𝔤 such that <i>A</i> = <i>ρ</i> + <i>δa</i> + <i>b</i> is anti-self-dual. This means that

```math
(\mathrm db)^+=-\tfrac12\bigl[(\delta a+b)\wedge(\delta a+b)\bigr]^+, \qquad (13)
```

where + denotes the self-dual part. For a bounded self-dual form <i>ψ</i> on <i>U</i>, extended by zero, let <i>u</i> be its Newton potential, so that ∇<sup>∗</sup>∇<i>u</i> = <i>ψ</i> on <i>U</i>. On self-dual forms $`(\mathrm d\mathrm d^*)^+=\frac12\nabla^*\nabla`$. So <i>b</i> = 2 d<sup>∗</sup><i>u</i> satisfies (d<i>b</i>)<sup>+</sup> = <i>ψ</i>, and |⁠<i>b</i>| is at most a constant times sup|⁠<i>ψ</i>|. If we insert the right side of (13) for <i>ψ</i>, we see that it is enough to find a fixed point <i>b</i> of a quadratic map. For small <i>δ</i> this map is a contraction of the set of the continuous <i>b</i> with |⁠<i>b</i>|⁠ ≤ <i>δ</i>. Its fixed point is <i>O</i>(<i>δ</i><sup>2</sup>), and by elliptic regularity it is smooth, and its derivatives on the ball of radius $`\frac12`$ are <i>O</i>(<i>δ</i><sup>2</sup>) as well. The map commutes with the action of Γ, because taking the Newton potential commutes with rotations, and so its only fixed point is Γ-invariant.

So <i>A</i> is an anti-self-dual connection on an end ℂ<sup>2</sup>/⁠Γ. It has finite energy, because <i>δa</i> + <i>b</i> is smooth at <i>y</i> = 0. Pulled back to the spheres |⁠<i>y</i>|⁠ = <i>s</i>, this form tends to 0 with <i>s</i>, and so the flat limit is <i>ρ</i>. The curvature is <i>δη</i> + <i>O</i>(<i>δ</i><sup>2</sup>) near <i>y</i> = 0, together with its derivatives. For small <i>δ</i> some derivative of order <i>m</i> is therefore not zero at <i>y</i> = 0. Hence |⁠<i>F</i><sub><i>A</i></sub>|⁠/⁠|⁠<i>y</i>|⁠<sup><i>m</i></sup> does not tend to 0 in the <i>y</i>-space, and |⁠<i>z</i>|⁠<sup><i>m</i>+4</sup>|⁠<i>F</i><sub><i>A</i></sub>| does not tend to 0 on the end. $`\square`$

*Proof of Theorem 1.3.* By Propositions 5.1 and 5.2 the largest exponent for <i>ρ</i> is <i>m</i> + 4, where <i>m</i> is the first level of <i>ρ</i>. By §3.1 the first level is 6 for <i>Q</i>′ and 4 for the other three connections of Table 1. For all other <i>ρ</i> it is at most 2, by Proposition 3.2. $`\square`$

### 5.4 Kronheimer's spaces

The instantons of Proposition 5.2 live only near infinity. Are the exponents also attained on complete spaces? For cyclic Γ ≠ 1 there are explicit examples with the exponent 4. They go back to Boutaleb-Joutei, Chakrabarti and Comtet [BCC], see [EH, §2] and [BFRM, §§4.3 and 6.1]. For every Γ ≠ 1 Kronheimer [Kronheimer] constructed a family of hyperkähler spaces <i>X</i><sub><i>ζ</i></sub> with the end ℂ<sup>2</sup>/⁠Γ. The parameter <i>ζ</i> runs through a real vector space, and outside finitely many proper subspaces <i>X</i><sub><i>ζ</i></sub> is smooth and complete. The metric satisfies (10) with <i>s</i> = 4, see [Nakajima, pp. 270–271]. Every irreducible representation <i>W</i> of Γ has a bundle on <i>X</i><sub><i>ζ</i></sub> with a natural connection <i>A</i><sub><i>W</i></sub>, the *tautological connection*. It is anti-self-dual [GN, Theorem 1.3], and it has finite energy and the flat limit <i>W</i> [KN, Proposition 2.2]. If <i>W</i> is irreducible of rank at least two and <i>ζ</i> is general, these connections, taken without their trace, attain the exponents (Proposition 5.3). For the unitary groups two things are then still missing, the reducible <i>W</i> and the group SU(<i>N</i>). In §5.5 we get them with other instantons, for every <i>W</i>, but only for special <i>ζ</i> (Proposition 5.5).

Let Γ be noncyclic and let <i>W</i> have the rank <i>N</i> ≥ 2. We leave the trace aside. The trace-free part of the curvature of <i>A</i><sub><i>W</i></sub> is the curvature of a PU(<i>N</i>) connection. Its flat limit is the PU(<i>N</i>) connection that §3.2 assigns to <i>W</i>, with ad = End<sub>0</sub><i>W</i>. Its first level is the number at the node <i>W</i> in Figure 1.

> **Proposition 5.3.** Let <i>W</i> be an irreducible representation of rank at least two of a noncyclic group Γ, and let <i>m</i> be the first level of its connection. On every smooth <i>X</i><sub><i>ζ</i></sub> the trace-free part of the curvature of <i>A</i><sub><i>W</i></sub> is <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>m</i>−4</sup>). For <i>ζ</i> outside a proper algebraic subset of the parameter space it is not <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i></sup>) for any <i>e</i> &gt; <i>m</i> + 4.

Behind the proposition is a picture of charges on a sphere. We write the elements <i>g</i> ≠ ±1 of Γ as <i>g</i> = cos <i>t</i> + <i>u</i><sub><i>g</i></sub> sin <i>t</i> with 0 &lt; <i>t</i> &lt; <i>π</i> and a unit vector <i>u</i><sub><i>g</i></sub> in the space ℝ<sup>3</sup> of the imaginary quaternions. On <i>V</i><sub>2</sub>, the complexification of this space, <i>g</i> is the rotation about <i>u</i><sub><i>g</i></sub> by the angle 2<i>t</i>. Now take a conjugacy class of such elements, and for each <i>g</i> in it put the trace-free part <i>W</i><sub>0</sub>(<i>g</i>) of the matrix <i>W</i>(<i>g</i>) as a charge at the point <i>u</i><sub><i>g</i></sub> of the unit sphere. From far away one sees the total charge first, then the dipole moment, then the quadrupole moment, and so on. The first level tells us how many of these moments cancel. It is even, because −1 ∈ Γ acts trivially on End<sub>0</sub><i>W</i>.

> **Lemma 5.4.** Let <i>W</i> be as in Proposition 5.3, with the first level 2<i>l</i>. For a conjugacy class 𝒞 of Γ other than {1} and {−1}, for <i>k</i> ≥ 0 and for unit vectors $`n\in ℝ^3`$ let
>
> ```math
> Z_k(n)=\sum_{g\in 𝒞}\langle u_g,n\rangle^k\,W_0(g).
> ```
>
> For <i>k</i> &lt; <i>l</i> the function <i>Z</i><sub><i>k</i></sub> is zero for every class 𝒞. For <i>k</i> = <i>l</i> there is a class 𝒞 for which it is not zero.

*Proof.* For polynomials <i>P</i> of degree at most <i>k</i> on the unit sphere the sum $`\sum_{g\in 𝒞}P(u_g)W_0(g)`$ defines a Γ-map to End<sub>0</sub><i>W</i>. These polynomials form the representation <i>V</i><sub>0</sub> ⊕ <i>V</i><sub>2</sub> ⊕ … ⊕ <i>V</i><sub>2<i>k</i></sub>. For <i>k</i> &lt; <i>l</i> none of these levels occurs, so the map is zero, and <i>Z</i><sub><i>k</i></sub> = 0.

For <i>k</i> = <i>l</i> we have to find a class. If <i>W</i> is not one of the three shaded nodes of Figure 1, then <i>l</i> = 1, and one argument covers all cases. For the three nodes we compute a value of <i>Z</i><sub><i>l</i></sub>.

Let <i>l</i> = 1. Then there is a Γ-map Ψ ≠ 0 from End<sub>0</sub><i>W</i> to <i>V</i><sub>2</sub> = ℂ<sup>3</sup>. Since <i>W</i> is irreducible, the matrices <i>W</i>(<i>g</i>) span End <i>W</i>, and so Ψ(<i>W</i><sub>0</sub>(<i>g</i>)) ≠ 0 for some <i>g</i> ∈ Γ. Here <i>g</i> ≠ ±1, because <i>W</i><sub>0</sub>(±1) = 0. The vector Ψ(<i>W</i><sub>0</sub>(<i>g</i>)) is fixed by the rotation <i>g</i>, so it is <i>λu</i><sub><i>g</i></sub> with <i>λ</i> ≠ 0. Let 𝒞 be the class of <i>g</i>. Then Ψ(<i>W</i><sub>0</sub>(<i>g</i>′)) = <i>λu</i><sub><i>g</i>′</sub> for all <i>g</i>′ ∈ 𝒞. The inner product of Ψ(<i>Z</i><sub>1</sub>(<i>n</i>)) with <i>n</i> is $`\lambda\sum_{g'}\langle u_{g'},n\rangle^2`$, and this is not zero for <i>n</i> = <i>u</i><sub><i>g</i></sub>.

This leaves the three shaded nodes of Figure 1. We take <i>n</i> = <i>u</i><sub><i>g</i></sub> for one <i>g</i> ∈ 𝒞. For <i>σ</i><sub>2</sub> on 2<i>O</i> let 𝒞 be the class of the six elements with <i>t</i> = <i>π</i>/⁠4 and <i>u</i><sub><i>g</i></sub> = ±i, ±j, ±k. They turn the cube by a right angle, and <i>σ</i><sub>2</sub>(<i>g</i>) is one of the three reflections of the triangle, which has trace 0. Here <i>l</i> = 2, and <i>Z</i><sub>2</sub>(<i>u</i><sub><i>g</i></sub>) = 2 <i>σ</i><sub>2</sub>(<i>g</i>).

For <i>Q</i>′ and Sym<sup>2</sup><i>Q</i>′ let 𝒞 be the class of the twelve elements of 2<i>I</i> with <i>t</i> = 2<i>π</i>/⁠5. The points <i>u</i><sub><i>g</i>′</sub> with <i>g</i>′ ∈ 𝒞 are the vertices of an icosahedron. Two of them are ±<i>n</i>, and for the other ten ⟨<i>u</i><sub><i>g</i>′</sub>, <i>n</i>⟩ = ±1/⁠√5. The conjugation √5 ↦ −√5 takes <i>g</i>′ to cos <i>t</i>′ + <i>u</i>′<sub><i>g</i>′</sub> sin <i>t</i>′ with <i>t</i>′ = 4<i>π</i>/⁠5 and a unit vector <i>u</i>′<sub><i>g</i>′</sub>, and this is how <i>g</i>′ acts in <i>Q</i>′. It takes ⟨<i>u</i><sub><i>g</i>′</sub>, <i>u</i><sub><i>g</i></sub>⟩ to ⟨<i>u</i>′<sub><i>g</i>′</sub>, <i>u</i>′<sub><i>g</i></sub>⟩, and hence ±1/⁠√5 to ∓1/⁠√5. For <i>Q</i>′ we have <i>l</i> = 3, and the inner product of <i>Z</i><sub>3</sub>(<i>n</i>) with <i>u</i>′<sub><i>g</i></sub> is

```math
\sin\,t'\Bigl(2-10\cdot\frac1{5\sqrt5}\cdot\frac1{\sqrt5}\Bigr)=\frac85\,\sin\,t'.
```

For <i>Z</i><sub>1</sub> in place of <i>Z</i><sub>3</sub> the bracket is $`2-10\cdot\frac1{\sqrt5}\cdot\frac1{\sqrt5}=0`$, as it has to be. On Sym<sup>2</sup><i>Q</i>′ = ℂ<sup>3</sup> the element <i>g</i>′ is the rotation about <i>u</i>′<sub><i>g</i>′</sub> by the angle 2<i>t</i>′, and so $`\langle v,W_0(g')v\rangle=(1-\cos\,2t')\bigl(\langle u'_{g'},v\rangle^2-\frac13\bigr)`$ for every unit vector $`v\in ℝ^3`$. Here <i>l</i> = 2, and for <i>v</i> = <i>u</i>′<sub><i>g</i></sub> we get

```math
\langle v,Z_2(n)v\rangle=(1-\cos\,2t')\Bigl(2\cdot\frac23+10\cdot\frac15\Bigl(\frac15-\frac13\Bigr)\Bigr)=\frac{16}{15}(1-\cos\,2t').
```

So <i>Z</i><sub><i>l</i></sub> is not zero in any of the three cases. $`\square`$

For <i>Q</i>′ and the class in the proof the charges sit at the vertices of an icosahedron, and the first moment that is left is the octupole moment. How does such a moment get into the curvature on Kronheimer's spaces?

Far out we can expand the trace-free part of the curvature in powers of the parameter <i>ζ</i>, and the term of degree <i>k</i> has the size |⁠<i>z</i>|⁠<sup>−2<i>k</i>−2</sup>. Let <i>m</i> = 2<i>l</i>. By Proposition 5.1 the terms of degree at most <i>l</i> are zero. So the term of degree <i>l</i> + 1 leads. It has the size |⁠<i>z</i>|⁠<sup>−<i>m</i>−4</sup>, and we only have to find one <i>ζ</i> for which it is not zero.

The parameter that we choose is a combination of elements of Γ and has two parts. The first is a number <i>p</i> times the element −1. This element acts on <i>W</i> as a number, so alone it gives no trace-free curvature, and for it alone the equations that define <i>X</i><sub><i>ζ</i></sub> can be solved exactly. The second part has a small factor <i>q</i>, and it puts the charges <i>W</i><sub>0</sub>(<i>g</i>) at the points <i>u</i><sub><i>g</i></sub> of one conjugacy class. To first order in <i>q</i> we can compute the metric of the bundle, apart from a scalar factor. In this computation the coefficient of <i>p</i><sup><i>k</i></sup> weights the charge at <i>u</i><sub><i>g</i></sub>, apart from a power of |⁠<i>z</i>|, by a polynomial of degree <i>k</i> in ⟨<i>u</i><sub><i>g</i></sub>, <i>n</i>⟩, where <i>n</i> is the image of <i>z</i> under a Hopf map. So in the coefficient of <i>p</i><sup><i>l</i></sup><i>q</i> we meet the moment <i>Z</i><sub><i>l</i></sub> and lower ones. By Lemma 5.4 the lower ones are zero, and for a suitable class <i>Z</i><sub><i>l</i></sub> is not. It remains to see that the moment which is left gives a nonzero term in the curvature.

*Proof of Proposition 5.3.* The first statement is Proposition 5.1. For the second we need the construction. Let Γ act by left multiplication on the group algebra ℂΓ, in which the elements of Γ are an orthonormal basis. The linear maps that commute with this action form an algebra 𝒜, which is spanned by the maps <i>R</i><sub><i>g</i></sub>: <i>x</i> ↦ <i>xg</i><sup>−1</sup> with <i>g</i> ∈ Γ. The parameter <i>ζ</i> consists of three self-adjoint elements of the centre of 𝒜 with trace zero. For <i>ζ</i> = (<i>h</i>, 0, 0) the points of <i>X</i><sub><i>ζ</i></sub> are the pairs <i>T</i> = (<i>T</i><sub>1</sub>, <i>T</i><sub>2</sub>) of linear maps of ℂΓ that together form a Γ-map from ℂΓ to ℂ<sup>2</sup> ⊗ ℂΓ and satisfy

```math
[T_1,T_2]=0,\qquad[T_1,T_1^*]+[T_2,T_2^*]=h, \qquad (14)
```

up to conjugation by unitary elements of 𝒜. For <i>h</i> = 0 every <i>z</i> ∈ ℂ<sup>2</sup> gives a solution <i>T</i>(<i>z</i>). Here <i>T</i><sub><i>i</i></sub>(<i>z</i>) multiplies <i>x</i> ∈ Γ by the <i>i</i>-th coordinate of <i>xz</i>. For other <i>h</i> and large |⁠<i>z</i>| there is an invertible <i>J</i> ∈ 𝒜 close to 1 for which <i>JT</i>(<i>z</i>)<i>J</i><sup>−1</sup> is a solution. This gives the coordinate <i>z</i> on the end. The <i>T</i>(<i>z</i>) are holomorphic in <i>z</i>, so they give a holomorphic frame of the bundles. The connection <i>A</i><sub><i>W</i></sub> comes from the orthogonal complements of the orbits under the unitary elements of 𝒜. As for every Kähler quotient, this is the connection of a Hermitian metric <i>H</i><sub><i>W</i></sub>, the one that the bundle inherits from <i>W</i>. A vector with the coordinates <i>w</i> in the holomorphic frame has the coordinates <i>W</i>(<i>J</i>)<i>w</i> in a unitary frame, where <i>W</i>(<i>J</i>) is <i>J</i> with <i>W</i>(<i>g</i>) in place of <i>R</i><sub><i>g</i></sub>. So if $`J^*J=\sum_gH_gR_g`$, then $`H_W=\sum_gH_gW(g)`$, and the curvature is $`\bar\partial(H_W^{-1}\partial H_W)`$. The equations determine <i>J</i> up to a unitary factor, which does not change <i>H</i><sub><i>W</i></sub>, and up to a scalar factor, which only changes the trace.

*It is enough to find one <i>ζ</i>.* If <i>T</i> belongs to <i>ζ</i>, then <i>rT</i> belongs to <i>r</i><sup>2</sup><i>ζ</i> for all <i>r</i> &gt; 0. So near |⁠<i>z</i>|⁠ = <i>r</i> everything looks as it does near |⁠<i>z</i>|⁠ = 1 for the parameter <i>ζ</i>/⁠<i>r</i><sup>2</sup>. There it depends analytically on the parameter, also at <i>ζ</i> = 0. For <i>z</i> ≠ 0 the points <i>xz</i> with <i>x</i> ∈ Γ are distinct, so only the scalars in 𝒜 commute with <i>T</i><sub>1</sub>(<i>z</i>) and <i>T</i><sub>2</sub>(<i>z</i>). The three complex structures take the tangent space of the orbit of <i>T</i>(<i>z</i>) to spaces that are orthogonal to it and to each other. So the three equations of the quotient, one for each component of <i>ζ</i>, are independent at <i>T</i>(<i>z</i>). By the implicit function theorem their solutions near <i>T</i>(<i>z</i>), taken orthogonal to the orbit, depend analytically on the parameter. The same is true for the orthogonal complements of the orbits, which give the connection. The trace-free part of the curvature is therefore a sum of terms <i>F</i><sub><i>k</i></sub>(<i>ζ</i>) with <i>k</i> ≥ 1 that are homogeneous of degree <i>k</i> in <i>ζ</i> and have the size |⁠<i>z</i>|⁠<sup>−2<i>k</i>−2</sup>, compare [KN, p. 269]. The terms depend on the choice of the coordinates and of the frame, but the first one that is not zero always has the same degree. Put <i>l</i> = <i>m</i>/⁠2. By the first statement <i>F</i><sub><i>k</i></sub>(<i>ζ</i>) = 0 for <i>k</i> ≤ <i>l</i>, for the smooth <i>X</i><sub><i>ζ</i></sub> and hence for all <i>ζ</i>. The leading term is <i>F</i><sub><i>l</i>+1</sub>(<i>ζ</i>), and the <i>ζ</i> at which it vanishes form an algebraic subset. So we only have to find one <i>ζ</i> at which it is not zero. We take <i>ζ</i> = (<i>h</i>, 0, 0) with

```math
h=p\,R_{-1}+\sum_{g\in 𝒞}\bigl(q\,R_g+\bar q\,R_{g^{-1}}\bigr),\qquad p\in ℝ,\ q\in ℂ,
```

where 𝒞 is a class with <i>Z</i><sub><i>l</i></sub> ≠ 0. Then <i>F</i><sub><i>l</i>+1</sub>(<i>ζ</i>) is a polynomial in <i>p</i>, <i>q</i> and $`\bar q`$. We compute its coefficient of <i>p</i><sup><i>l</i></sup><i>q</i>, because this is where the moment <i>Z</i><sub><i>l</i></sub> appears.

*To first order in <i>q</i> we can solve the equations.* We take the inner product of ℂ<sup>2</sup> linear in the second factor. For <i>z</i> ≠ 0 there is a unit vector $`n\in ℝ^3`$ with ⟨<i>z</i>, <i>uz</i>⟩ = i|⁠<i>z</i>|⁠<sup>2</sup>⟨<i>u</i>, <i>n</i>⟩ for all $`u\in ℝ^3`$, and <i>z</i> ↦ <i>n</i> is a Hopf map. We put <i>c</i><sub><i>g</i></sub> = ⟨<i>u</i><sub><i>g</i></sub>, <i>n</i>⟩, so that ⟨<i>z</i>, <i>gz</i>⟩ = |⁠<i>z</i>|⁠<sup>2</sup>(cos <i>t</i> + i <i>c</i><sub><i>g</i></sub> sin <i>t</i>). For <i>T</i> = <i>T</i>(<i>z</i>) we have <i>T</i><sub><i>i</i></sub><i>R</i><sub>−1</sub> = −<i>R</i><sub>−1</sub><i>T</i><sub><i>i</i></sub> and

```math
\sum_iT_iT_i^*=\sum_iT_i^*T_i=\lvert z\rvert^2,\qquad\sum_iT_iR_gT_i^*=\langle gz,z\rangle R_g,\qquad\sum_iT_i^*R_gT_i=\langle z,gz\rangle R_g .
```

For <i>q</i> = 0 these rules show that $`J_0=\exp(\frac\tau2R_{-1})`$ gives a solution if 2|⁠<i>z</i>|⁠<sup>2</sup> sinh 2<i>τ</i> = <i>p</i>. It takes <i>T</i><sub><i>i</i></sub> to $`S_i=J_0T_iJ_0^{-1}=\exp(\tau R_{-1})\,T_i`$. We now put <i>J</i> = (1 + <i>X</i>)<i>J</i><sub>0</sub>, where <i>X</i> ∈ 𝒜 is self-adjoint and of first order in <i>q</i>. To this order (14) says that $`ℒ(X)=\sum_{g\in 𝒞}(q\,R_g+\bar q\,R_{g^{-1}})`$ with

```math
ℒ(X)=\sum_i\bigl([[X,S_i],S_i^*]+[[X,S_i^*],S_i]\bigr).
```

To solve this for <i>X</i> we have to know what ℒ does to <i>R</i><sub><i>g</i></sub>, so we multiply out. By the rules $`\sum_i(S_iS_i^*+S_i^*S_i)=2\lvert z\rvert^2\,\cosh\,2\tau`$, and

```math
\sum_iS_iR_gS_i^*=\langle gz,z\rangle\,\exp(2\tau R_{-1})\,R_g,\qquad\sum_iS_i^*R_gS_i=\langle z,gz\rangle\,\exp(-2\tau R_{-1})\,R_g .
```

Together this gives

```math
ℒ(R_g)=4\lvert z\rvert^2\bigl(\cosh\,2\tau\,(1-\cos\,t)\,R_g+\mathrm i\,c_g\,\sinh\,2\tau\,\sin\,t\,R_{-g}\bigr).
```

This holds for all <i>g</i> ≠ ±1. For −<i>g</i> the numbers <i>t</i> and <i>c</i><sub><i>g</i></sub> become <i>π</i> − <i>t</i> and −<i>c</i><sub><i>g</i></sub>. With this one checks that

```math
ℒ\Bigl(\frac{\cosh\,2\tau}{1-\cos\,t}\,R_g-\frac{\mathrm i\,c_g\,\sinh\,2\tau}{\sin\,t}\,R_{-g}\Bigr)=4\lvert z\rvert^2\bigl(\cosh^2\,2\tau-c_g^2\,\sinh^2\,2\tau\bigr)R_g ,
```

and this gives <i>X</i>. On <i>W</i> the element −1 acts as a number, <i>W</i>(−1) = ±1. So up to terms of second order in <i>q</i> the matrix <i>H</i><sub><i>W</i></sub> is a scalar function times 1 + 2<i>X</i><sub><i>W</i></sub>, where <i>X</i><sub><i>W</i></sub> is <i>X</i> with <i>W</i>(<i>g</i>) in place of <i>R</i><sub><i>g</i></sub>. The trace-free part of the curvature is that of $`2\bar\partial\partial X_W`$.

*The power <i>p</i><sup><i>l</i></sup> brings out the moment <i>Z</i><sub><i>l</i></sub>.* Now sinh 2<i>τ</i> = <i>p</i>/⁠(2|⁠<i>z</i>|⁠<sup>2</sup>) and cosh<sup>2</sup> 2<i>τ</i> = 1 + sinh<sup>2</sup> 2<i>τ</i>. So the bracket on the right of the last formula is 1 + (1 − <i>c</i><sub><i>g</i></sub><sup>2</sup>) sinh<sup>2</sup> 2<i>τ</i>, and its inverse is $`\sum_j(c_g^2-1)^j\,\sinh^{2j}\,2\tau`$. We expand in powers of <i>p</i> and see that the coefficient of <i>p</i><sup><i>l</i></sup><i>q</i> in <i>X</i><sub><i>W</i></sub> is

```math
\lvert z\rvert^{-2l-2}\sum_{g\in 𝒞}P(c_g)\,W(g)
```

with a polynomial <i>P</i> of degree <i>l</i>. Its leading coefficient is 2<sup>−<i>l</i>−2</sup> times 1/⁠(1 − cos <i>t</i>) for even <i>l</i>, and 2<sup>−<i>l</i>−2</sup> times −i <i>W</i>(−1)/⁠ sin <i>t</i> for odd <i>l</i>. By Lemma 5.4 the lower powers of <i>c</i><sub><i>g</i></sub> contribute nothing to the trace-free part. So this part is a constant, not 0, times

```math
f(z)=\lvert z\rvert^{-2l-2}\,Z_l(n).
```

It remains to see that $`\bar\partial\partial f\ne0`$. Otherwise the coefficients of ∂<i>f</i> would be holomorphic outside 0, and by Hartogs' theorem on all of ℂ<sup>2</sup>. They tend to 0 at infinity, so they would vanish. In the same way $`\bar\partial f`$ would vanish, and <i>f</i> would be constant. But <i>f</i> tends to 0 at infinity and is not zero. $`\square`$

### 5.5 All flat limits in SU(<i>N</i>)

Is there such an instanton for every flat limit, and with the group SU(<i>N</i>) itself? For the exception on <i>S</i><sup>3</sup>/⁠2<i>O</i> we now have one, because PU(2) = SO(3). For 2<i>I</i> the connections <i>A</i><sub><i>W</i></sub> give flat limits in PU(2) and PU(3), but they do not lift to SU(2) and SU(3). The reason is the first Chern class of the bundle that belongs to <i>W</i>. It has the value 1 on some class in <i>H</i><sub>2</sub>(<i>X</i><sub><i>ζ</i></sub>; ℤ) [KN, p. 306], so it is not divisible by the rank of <i>W</i>. We have to look for other instantons.

There is no shortage of them. Kronheimer and Nakajima describe all unitary instantons on <i>X</i><sub><i>ζ</i></sub> by matrices [KN, Theorem 9.1]. From a later result of Nakajima [Nakajima2, Proposition 3.8] and a theorem on the weights of affine Lie algebras [Kac, Proposition 12.5(a)] one can read off that for <i>ζ</i> = (<i>h</i>, 0, 0) every flat limit <i>W</i> in SU(<i>N</i>) with <i>N</i> ≥ 2 occurs, through the weight <i>N</i>Λ<sub>0</sub> − <i>kδ</i> with large <i>k</i>. But how fast do these instantons fade? For every flat limit there is one that fades no faster than it must.

> **Proposition 5.5.** Let Γ ≠ 1, and let <i>X</i><sub><i>ζ</i></sub> be smooth with <i>ζ</i> = (<i>h</i>, 0, 0). Let <i>W</i> be a unitary representation of Γ of rank <i>N</i> ≥ 2, and let <i>m</i> be the first level of the flat PU(<i>N</i>) connection that it gives. On <i>X</i><sub><i>ζ</i></sub> there is an anti-self-dual PU(<i>N</i>) connection of finite energy with this flat limit whose curvature is not <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i></sup>) for any <i>e</i> &gt; <i>m</i> + 4. If <i>W</i> takes its values in SU(<i>N</i>), there is also an SU(<i>N</i>) connection of this kind with the flat limit <i>W</i>.

*Proof of Theorem 1.4.* For <i>ζ</i> = (<i>h</i>, 0, 0) the smooth spaces <i>X</i><sub><i>ζ</i></sub> are the minimal resolution of ℂ<sup>2</sup>/⁠Γ with Kronheimer's Kähler metrics [Kronheimer, Proposition 3.10], and by the proof of Theorem 1.3 the number <i>e</i> is <i>m</i> + 4. So the theorem follows from the proposition if every homomorphism Γ → PU(<i>N</i>) comes from a unitary representation <i>W</i>. The obstruction to this lies in <i>H</i><sup>2</sup>(Γ; U(1)) = <i>H</i><sup>3</sup>(Γ; ℤ). This group is finite. It is also contained in <i>H</i><sup>3</sup>(<i>S</i><sup>3</sup>/⁠Γ; ℤ) = ℤ, because a classifying space of Γ is made from <i>S</i><sup>3</sup>/⁠Γ by attaching cells of dimension four and higher. So it is zero. $`\square`$

The theorem also covers the exception in G<sub>2</sub>: the inclusion SU(3) ⊂ G<sub>2</sub> takes the connection with the flat limit Sym<sup>2</sup><i>Q</i>′ to one with the same curvature, and its flat limit is this exception.

Behind the proposition there is again a picture of charges. This time they sit at the points of an orbit in ℂ<sup>2</sup>. We take a point <i>p</i> ≠ 0 and put a small instanton at every point of its orbit Γ<i>p</i>. From far away a small instanton looks like a point charge. The charge is not a number but a matrix with trace 0, and when we go from one point of the orbit to another, <i>W</i> turns this matrix. The curvature of a single charge falls off like |⁠<i>z</i>|⁠<sup>−4</sup>. But we see all the charges together, first their sum, then their dipole moment, and so on. The moments of order <i>n</i> form a Γ-map from the homogeneous harmonic polynomials of degree <i>n</i> on ℝ<sup>4</sup> to End<sub>0</sub><i>W</i>. These polynomials are <i>n</i> + 1 copies of <i>V</i><sub><i>n</i></sub>, so the moments vanish for <i>n</i> &lt; <i>m</i>. Every order that is missing gives the curvature one more factor |⁠<i>z</i>|⁠<sup>−1</sup>, and what is left falls off like |⁠<i>z</i>|⁠<sup>−<i>m</i>−4</sup>.

To make a proof of this we do not need the small instantons themselves. We build a holomorphic bundle on ℂ<sup>2</sup> from matrices, as in the construction of Atiyah, Drinfeld, Hitchin and Manin [DK, §3.3], but of their two equations we only need one. Near the origin the bundle looks like <i>W</i>. So we can take the origin out and glue in the bundle of <i>A</i><sub><i>W</i></sub>, and then a known theorem gives the metric.

> **Lemma 5.6.** Let Γ, <i>W</i> and <i>m</i> be as in Proposition 5.5. There is a holomorphic vector bundle <i>E</i> on ℂ<sup>2</sup> on which Γ acts, over its action on ℂ<sup>2</sup>, with the following properties.
>
> **(a)** On the fibre over 0 the group acts by <i>W</i>.
>
> **(b)** There are holomorphic frames <i>τ</i><sub>1</sub> for large |⁠<i>z</i><sub>1</sub>| and <i>τ</i><sub>2</sub> for large |⁠<i>z</i><sub>2</sub>|, which identify the fibres of <i>E</i> with <i>W</i>. Where both are defined, <i>τ</i><sub>2</sub> = <i>τ</i><sub>1</sub>(1 − <i>φ</i>) with
>
> ```math
> \varphi(z)=\sum_{k,l\ge0}z_1^{-k-1}z_2^{-l-1}\varphi_{kl},\qquad\varphi_{kl}\in\mathrm{End}\,W .
> ```
>
> All <i>φ</i><sub><i>kl</i></sub> with <i>k</i> + <i>l</i> &lt; <i>m</i> are zero. Those with <i>k</i> + <i>l</i> = <i>m</i> have trace 0, and not all of them are zero.
>
> **(c)** There is a Γ-invariant Hermitian metric <i>H</i><sub>0</sub> on <i>E</i>. For large |⁠<i>z</i>| it is 1 + <i>O</i>(|⁠<i>z</i>|⁠<sup>−2</sup>) in the frame <i>τ</i><sub>1</sub> where |⁠<i>z</i><sub>1</sub>|⁠ ≥ |⁠<i>z</i>|⁠/⁠3, and in the frame <i>τ</i><sub>2</sub> where |⁠<i>z</i><sub>2</sub>|⁠ ≥ |⁠<i>z</i>|⁠/⁠3. In these frames <i>γ</i> ∈ Γ acts as <i>W</i>(<i>γ</i>) + <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>). Each derivative of the errors gains a factor |⁠<i>z</i>|⁠<sup>−1</sup>.

*Proof.* *An orbit can carry a moment of order <i>m</i>.* We take a point <i>p</i> ∈ ℂ<sup>2</sup> other than 0, a vector <i>η</i> ∈ <i>W</i> and a linear form <i>ξ</i> on <i>W</i> with <i>ξ</i>(<i>η</i>) = 0. Then <i>ηξ</i>, the map <i>w</i> ↦ <i>ξ</i>(<i>w</i>) <i>η</i>, has trace 0. It is the charge at <i>p</i>, and the moments are

```math
\Phi(P)=\sum_{x\in\Gamma}P(xp)\,W(x)\,\eta\xi\,W(x)^{-1}
```

for polynomials <i>P</i> in <i>z</i><sub>1</sub> and <i>z</i><sub>2</sub>. The homogeneous ones of degree <i>m</i> form <i>V</i><sub><i>m</i></sub>, and on them this is a Γ-map to End<sub>0</sub><i>W</i>. We choose <i>p</i>, <i>η</i> and <i>ξ</i> such that it is not zero. This is possible: the maps <i>P</i> ↦ <i>P</i>(<i>p</i>) <i>ηξ</i> span all linear maps from these polynomials to End<sub>0</sub><i>W</i>, so the maps Φ that we get by summing over the group span all Γ-maps. One of these is not zero, because level <i>m</i> occurs.

*There are matrices for these charges.* As in the last proof, Γ acts on <i>V</i> = ℂΓ by left multiplication, 𝒜 is the algebra of the linear maps that commute with this action, and <i>T</i><sub><i>i</i></sub>(<i>p</i>) multiplies <i>x</i> ∈ Γ by the <i>i</i>-th coordinate of <i>xp</i>. For <i>t</i> &gt; 0 let

```math
Cw=t\sum_{x\in\Gamma}\xi\bigl(W(x)^{-1}w\bigr)\,x,\qquad Dx=t\,W(x)\,\eta .
```

These are Γ-maps <i>C</i>: <i>W</i> → <i>V</i> and <i>D</i>: <i>V</i> → <i>W</i>, and the trace of <i>CD</i> is <i>t</i><sup>2</sup>|⁠Γ|⁠ <i>ξ</i>(<i>η</i>) = 0. For small <i>t</i> there is a Γ-map <i>B</i> = (<i>B</i><sub>1</sub>, <i>B</i><sub>2</sub>): <i>V</i> → ℂ<sup>2</sup> ⊗ <i>V</i> with

```math
[B_1,B_2]+CD=0,\qquad B=T(p)+O(t^2).
```

To see this, we look at the derivative of the commutator at <i>T</i>(<i>p</i>). It takes a Γ-map (<i>b</i><sub>1</sub>, <i>b</i><sub>2</sub>) to [<i>T</i><sub>1</sub>(<i>p</i>), <i>b</i><sub>2</sub>] + [<i>b</i><sub>1</sub>, <i>T</i><sub>2</sub>(<i>p</i>)], which is an element of 𝒜 with trace 0. All such elements are reached. For if the trace of <i>Y</i>([<i>T</i><sub>1</sub>(<i>p</i>), <i>b</i><sub>2</sub>] + [<i>b</i><sub>1</sub>, <i>T</i><sub>2</sub>(<i>p</i>)]) is zero for some <i>Y</i> ∈ 𝒜 and all Γ-maps (<i>b</i><sub>1</sub>, <i>b</i><sub>2</sub>), then it is zero for all pairs of linear maps, because averaging a pair over Γ does not change this trace. Hence <i>Y</i> commutes with <i>T</i><sub>1</sub>(<i>p</i>) and <i>T</i><sub>2</sub>(<i>p</i>), and as in the last proof <i>Y</i> is a scalar. So the implicit function theorem gives <i>B</i>.

*The matrices give a bundle with <i>W</i> at the origin.* The fibre over a point <i>z</i> ∈ ℂ<sup>2</sup> will be the middle cohomology of two maps, which we make from the matrices:

```math
V\xrightarrow{\;\alpha_z\;}V\oplus V\oplus W\xrightarrow{\;\beta_z\;}V,\qquad
\begin{aligned}
\alpha_zv&=\bigl((B_1-z_1)v,\,(B_2-z_2)v,\,Dv\bigr),\\
\beta_z(x,y,w)&=(B_1-z_1)y-(B_2-z_2)x+Cw .
\end{aligned}
```

Then <i>β</i><sub><i>z</i></sub><i>α</i><sub><i>z</i></sub> = 0. If <i>t</i> is small enough, <i>α</i><sub><i>z</i></sub> is injective for all <i>z</i>. Otherwise there are a sequence of numbers <i>t</i> → 0, points <i>z</i> and unit vectors <i>v</i> with <i>α</i><sub><i>z</i></sub><i>v</i> = 0. Then <i>v</i> is a common eigenvector of <i>B</i><sub>1</sub> and <i>B</i><sub>2</sub>, and the points <i>z</i> are bounded. After passing to a subsequence, <i>v</i> converges to a common eigenvector of <i>T</i><sub>1</sub>(<i>p</i>) and <i>T</i><sub>2</sub>(<i>p</i>). Since the points <i>xp</i> are distinct, this is a multiple of some <i>x</i> ∈ Γ. But then <i>t</i><sup>−1</sup><i>Dv</i> converges to the same multiple of <i>W</i>(<i>x</i>)<i>η</i>, which is not 0, although <i>Dv</i> = 0. The same argument for the dual maps, with <i>ξ</i> in place of <i>η</i>, shows that <i>β</i><sub><i>z</i></sub> is surjective. Hence the spaces <i>E</i><sub><i>z</i></sub> = ker <i>β</i><sub><i>z</i></sub>/⁠ im <i>α</i><sub><i>z</i></sub> form a holomorphic bundle <i>E</i> of rank <i>N</i>, on which Γ acts. As a representation, <i>E</i><sub>0</sub> is ℂ<sup>2</sup> ⊗ <i>V</i> + <i>W</i> − 2<i>V</i>. This is <i>W</i>, because ℂ<sup>2</sup> ⊗ ℂΓ is twice the regular representation, and (a) is proved.

*The moments appear in the transition function.* For large |⁠<i>z</i><sub>1</sub>| and for large |⁠<i>z</i><sub>2</sub>| we put

```math
\tau_1w=\bigl(0,\,-(B_1-z_1)^{-1}Cw,\,w\bigr),\qquad \tau_2w=\bigl((B_2-z_2)^{-1}Cw,\,0,\,w\bigr).
```

Both vectors lie in ker <i>β</i><sub><i>z</i></sub>. If we subtract <i>α</i><sub><i>z</i></sub><i>v</i> with <i>v</i> = (<i>B</i><sub>1</sub> − <i>z</i><sub>1</sub>)<sup>−1</sup>(<i>B</i><sub>2</sub> − <i>z</i><sub>2</sub>)<sup>−1</sup><i>Cw</i> from the second, its first entry becomes 0 and its last entry becomes <i>w</i> − <i>Dv</i>. So <i>τ</i><sub>2</sub> = <i>τ</i><sub>1</sub>(1 − <i>φ</i>) in <i>E</i>, with <i>φ</i> = <i>D</i>(<i>B</i><sub>1</sub> − <i>z</i><sub>1</sub>)<sup>−1</sup>(<i>B</i><sub>2</sub> − <i>z</i><sub>2</sub>)<sup>−1</sup><i>C</i> and $`\varphi_{kl}=DB_1^kB_2^lC`$. Since <i>B</i> = <i>T</i>(<i>p</i>) + <i>O</i>(<i>t</i><sup>2</sup>), this means

```math
\varphi_{kl}=t^2\,\Phi(z_1^kz_2^l)+O(t^4).
```

*They begin with order <i>m</i>.* For <i>k</i> + <i>l</i> = <i>m</i> and small <i>t</i> the <i>φ</i><sub><i>kl</i></sub> are not all zero, by the choice of the charge. It remains to show that they are zero for <i>k</i> + <i>l</i> &lt; <i>m</i> and have trace 0 for <i>k</i> + <i>l</i> = <i>m</i>. Let <i>n</i> be the least number for which some product $`DB_{k_1}\cdots B_{k_n}C`$ is not zero, so <i>n</i> ≤ <i>m</i>. In a product of this length the order of the $`B_{k_i}`$ does not matter. If we exchange two neighbours, the difference contains [<i>B</i><sub>1</sub>, <i>B</i><sub>2</sub>] = −<i>CD</i>, so it is a product of two shorter ones, and it is zero. So all products of this length are among the <i>φ</i><sub><i>kl</i></sub> with <i>k</i> + <i>l</i> = <i>n</i>, and these form a Γ-map from the homogeneous polynomials of degree <i>n</i> to End <i>W</i>. They have trace 0. For the trace of $`B_2^l[B_1^{k+1},B_2]`$ is zero, and if we write the commutator as $`-\sum_jB_1^jCDB_1^{k-j}`$, each of the <i>k</i> + 1 terms contributes −tr <i>φ</i><sub><i>kl</i></sub>. So level <i>n</i> occurs, and <i>n</i> ≥ <i>m</i>. Hence <i>n</i> = <i>m</i>, and (b) is proved.

*Far out the bundle is nearly flat.* We take Γ-invariant inner products on <i>V</i> and <i>W</i>, and we give each element of <i>E</i><sub><i>z</i></sub> the length of its shortest representative in ker <i>β</i><sub><i>z</i></sub>. Where |⁠<i>z</i><sub>1</sub>|⁠ ≥ |⁠<i>z</i>|⁠/⁠3, the vector <i>τ</i><sub>1</sub><i>w</i> is (0, 0, <i>w</i>) + <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>). The length of <i>α</i><sub><i>z</i></sub><i>v</i> is at least a constant times |⁠<i>z</i>|⁠|⁠<i>v</i>|, and its inner product with <i>τ</i><sub>1</sub><i>w</i> is <i>O</i>(|⁠<i>v</i>|⁠). So the shortest representative of <i>τ</i><sub>1</sub><i>w</i> differs from it by <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>), and the square of its length is |⁠<i>w</i>|⁠<sup>2</sup> + <i>O</i>(|⁠<i>z</i>|⁠<sup>−2</sup>). The same holds for <i>τ</i><sub>2</sub>. An element <i>γ</i> ∈ Γ takes it to (0, 0, <i>W</i>(<i>γ</i>)<i>w</i>) + <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>). All errors have expansions in homogeneous functions of <i>z</i>, which gives the statement about their derivatives. $`\square`$

*Proof of Proposition 5.5.* Let <i>E</i> be the bundle of the lemma. We glue it into <i>X</i><sub><i>ζ</i></sub> and find an instanton on the result. By (b) the terms of <i>φ</i> begin with order <i>m</i>, and this will keep the curvature from fading faster than it must.

*<i>E</i> and the bundle of <i>A</i><sub><i>W</i></sub> can be glued.* With <i>ζ</i> = (<i>h</i>, 0, 0) the space <i>X</i><sub><i>ζ</i></sub> is a complex surface. For each of its points the maps <i>T</i><sub>1</sub> and <i>T</i><sub>2</sub> commute, and their joint eigenvalues form an orbit of Γ. This gives a map <i>X</i><sub><i>ζ</i></sub> → ℂ<sup>2</sup>/⁠Γ. On the end it is the coordinate <i>z</i>, because there <i>T</i> = <i>JT</i>(<i>z</i>)<i>J</i><sup>−1</sup>, and through it <i>X</i><sub><i>ζ</i></sub> is the minimal resolution of ℂ<sup>2</sup>/⁠Γ [Kronheimer, Proposition 3.10], see also [KN, p. 306]. Let <i>S</i> ⊂ <i>X</i><sub><i>ζ</i></sub> be the preimage of 0. Outside <i>S</i> every pair (<i>T</i><sub>1</sub>, <i>T</i><sub>2</sub>) is <i>JT</i>(<i>z</i>)<i>J</i><sup>−1</sup> with a point <i>z</i> ≠ 0 and an invertible <i>J</i> ∈ 𝒜, and the <i>T</i>(<i>z</i>) give a holomorphic frame. So the holomorphic bundle of <i>A</i><sub><i>W</i></sub> is there the quotient of the trivial bundle with the fibre <i>W</i> on ℂ<sup>2</sup> ∖ 0. If <i>W</i> is reducible, we take the sum over its constituents. Now look at <i>E</i> near the origin. There it is a trivial bundle with the fibre <i>W</i>, also as a bundle with an action of Γ, because a trivialization can be averaged over the group. So over a small punctured ball its quotient is the bundle of <i>A</i><sub><i>W</i></sub>, and there we can glue the two. We get a holomorphic bundle $`\hat E`$ on <i>X</i><sub><i>ζ</i></sub> that is the quotient of <i>E</i> outside a neighbourhood of <i>S</i>.

*For SU(<i>N</i>) we can reach <i>c</i><sub>1</sub> = 0.* If <i>W</i> takes its values in SU(<i>N</i>), we also want $`c_1(\hat E)=0`$. We reach this by changing $`\hat E`$ along <i>S</i>. Outside <i>S</i> the bundle $`\hat E`$ is topologically the flat bundle of <i>W</i>, and since det <i>W</i> = 1, its first Chern class is zero there. So $`c_1(\hat E)`$ is a combination, with integer coefficients, of the classes [<i>C</i>] that are dual to the curves <i>C</i> in <i>S</i>. The restriction of $`\hat E`$ to such a curve <i>C</i> maps onto some line bundle on <i>C</i>. The sections of $`\hat E`$ that go to 0 under this map are the sections of another bundle, which is $`\hat E`$ outside <i>C</i>. Near a point of <i>C</i> it has the frame <i>fe</i><sub>1</sub>, <i>e</i><sub>2</sub>, …, <i>e</i><sub><i>N</i></sub>, if <i>f</i> = 0 is the equation of <i>C</i> and the frame <i>e</i><sub>1</sub>, …, <i>e</i><sub><i>N</i></sub> of $`\hat E`$ is chosen such that <i>e</i><sub>2</sub>, …, <i>e</i><sub><i>N</i></sub> go to 0 on <i>C</i>. So its first Chern class is $`c_1(\hat E)-[C]`$. If instead we allow the sections of $`\hat E`$ to have simple poles along <i>C</i>, we get a bundle with the class $`c_1(\hat E)+N[C]`$. With these two steps we can reach 0.

*A known theorem gives the instanton.* We extend <i>H</i><sub>0</sub> from the end to a Hermitian metric on $`\hat E`$. By (c) its curvature is <i>O</i>(|⁠<i>z</i>|⁠<sup>−4</sup>). Let Λ be the contraction with the Kähler form of <i>X</i><sub><i>ζ</i></sub>. Then there is a metric <i>H</i> = <i>H</i><sub>0</sub>e<sup><i>s</i></sup> with tr <i>s</i> = 0 and <i>s</i> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>) for which the trace-free part of Λ<i>F</i><sub><i>H</i></sub> is zero [Zhang, Theorem 6.1 and the first example after it, with <i>ε</i> = 1]. The proof solves a boundary value problem of Donaldson [Donaldson] on larger and larger domains, and on a space like <i>X</i><sub><i>ζ</i></sub> it needs no stability condition, see also [Bando]. On a complex surface a form of type (1, 1) with Λ<i>F</i> = 0 is anti-self-dual. So the trace-free part of <i>F</i><sub><i>H</i></sub> is the curvature of an anti-self-dual PU(<i>N</i>) connection <i>A</i>. On ℂ<sup>2</sup> we rescale the ball of radius |⁠<i>z</i>|⁠/⁠2 about <i>z</i> to unit size. Then the metric is close to the flat one, the curvature of <i>H</i><sub>0</sub> and its derivatives are <i>O</i>(|⁠<i>z</i>|⁠<sup>−2</sup>), and <i>s</i> is <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>). By the interior estimates of Bando and Siu, see [Zhang, Theorem 3.11], the derivatives of <i>s</i> are <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>), too, and before the rescaling this means ∇<sup><i>l</i></sup><i>s</i> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−1−<i>l</i></sup>). Hence <i>F</i><sub><i>A</i></sub> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−3</sup>), and <i>A</i> has finite energy. By (c) its flat limit is the one that <i>W</i> gives.

If <i>W</i> takes its values in SU(<i>N</i>), then $`c_1(\hat E)=0`$, and <i>A</i> lifts to SU(<i>N</i>). The flat limit of the lift is <i>W</i> itself: every map from <i>S</i><sup>3</sup>/⁠Γ to U(1) is homotopic to a constant, so we can trivialize $`\det\,\hat E`$ in such a way that near infinity we get the trivialization that comes from det <i>W</i> = 1.

*If the curvature faded faster, the first terms of <i>φ</i> would vanish.* Suppose that <i>F</i><sub><i>A</i></sub> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i></sup>) with <i>e</i> &gt; <i>m</i> + 4. We show that <i>φ</i><sub><i>kl</i></sub> = 0 whenever <i>k</i> + <i>l</i> = <i>m</i>, and this contradicts (b). For this we measure <i>φ</i><sub><i>kl</i></sub> from far away, by an integral over the sphere |⁠<i>z</i>|⁠ = <i>r</i> for large <i>r</i>. In a frame made of <i>τ</i><sub>1</sub> and <i>τ</i><sub>2</sub> the residue theorem shows that the integral tends to <i>φ</i><sub><i>kl</i></sub>, up to a constant factor other than 0. A comparison with a unitary frame, in which the connection form is small because the curvature is, shows that the limit is 0.

We work on ℂ<sup>2</sup>, for large |⁠<i>z</i>|. The unitary frame comes from the curvature. If we integrate it along the rays, starting at infinity, we find a unitary frame of <i>E</i>, up to a scalar function, in which the connection form of <i>A</i> is <i>O</i>(|⁠<i>z</i>|⁠<sup>1−<i>e</i></sup>). Let <i>a</i>′ be its part of type (0, 1).

The other frame comes from the lemma. Since <i>τ</i><sub>1</sub> is defined only for large |⁠<i>z</i><sub>1</sub>| and <i>τ</i><sub>2</sub> only for large |⁠<i>z</i><sub>2</sub>|, we have to pass from one to the other, and this is where <i>φ</i> enters. Let <i>χ</i> be a smooth function on ℂ<sup>2</sup> ∖ 0 that is constant along the rays, with <i>χ</i> = 0 where |⁠<i>z</i><sub>2</sub>|⁠ ≤ |⁠<i>z</i>|⁠/⁠3 and <i>χ</i> = 1 where |⁠<i>z</i><sub>1</sub>|⁠ ≤ |⁠<i>z</i>|⁠/⁠3. We put <i>τ</i> = <i>τ</i><sub>1</sub>(1 − <i>χφ</i>). This is <i>τ</i><sub>1</sub> on the first set and <i>τ</i><sub>2</sub> on the second, so it is a smooth frame for all large |⁠<i>z</i>|, and

```math
\bar\partial\tau=\tau\psi,\qquad\psi=-\varphi\,\bar\partial\chi+O(\lvert z\rvert^{-2m-5}) .
```

Let $`f=z_1^kz_2^l`$ with <i>k</i> + <i>l</i> = <i>m</i>. Where <i>χ</i> is not constant, <i>fφ</i> is holomorphic. By Stokes' theorem and the residue theorem the integral of $`f\varphi\,\bar\partial\chi\wedge\mathrm dz_1\wedge\mathrm dz_2`$ over the sphere |⁠<i>z</i>|⁠ = <i>r</i> is therefore, up to sign, that of <i>fφ</i> d<i>z</i><sub>1</sub> ∧ d<i>z</i><sub>2</sub> over the torus on which also |⁠<i>z</i><sub>1</sub>|⁠ = <i>r</i>/⁠3, and this is (2<i>π</i>i)<sup>2</sup><i>φ</i><sub><i>kl</i></sub>. Hence

```math
\int_{\lvert z\rvert=r}f\psi\wedge\mathrm dz_1\wedge\mathrm dz_2\;\to\;\pm(2\pi\mathrm i)^2\varphi_{kl}\qquad\text{as }r\to\infty .
```

Now we compare. Up to a scalar function the unitary frame is <i>τu</i> with a matrix function <i>u</i> of determinant 1, and $`\bar\partial u=ua'-\psi_0u`$, where <i>ψ</i><sub>0</sub> is the trace-free part of <i>ψ</i>. In the frame <i>τ</i> the metric <i>H</i> is 1 + <i>O</i>(|⁠<i>z</i>|⁠<sup>−1</sup>), so <i>u</i> and <i>u</i><sup>−1</sup> are bounded. The integral of the exact form d(<i>fu</i> d<i>z</i><sub>1</sub> ∧ d<i>z</i><sub>2</sub>) over a sphere is zero, and so

```math
\int_{\lvert z\rvert=r}f\psi_0u\wedge\mathrm dz_1\wedge\mathrm dz_2=\int_{\lvert z\rvert=r}fua'\wedge\mathrm dz_1\wedge\mathrm dz_2=O(r^{m+4-e})\;\to\;0 .
```

The functions <i>u</i><sub><i>r</i></sub>(<i>z</i>) = <i>u</i>(<i>rz</i>) are uniformly bounded. Their $`\bar\partial`$ at <i>z</i> is <i>r</i> times that of <i>u</i> at <i>rz</i>. Since <i>a</i>′ = <i>O</i>(|⁠<i>z</i>|⁠<sup>1−<i>e</i></sup>) and <i>ψ</i><sub>0</sub> = <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>m</i>−3</sup>), it is <i>O</i>(<i>r</i><sup>2−<i>e</i></sup>) + <i>O</i>(<i>r</i><sup>−<i>m</i>−2</sup>) on every compact subset of ℂ<sup>2</sup> ∖ 0, and it tends to 0 as <i>r</i> → ∞. On a compact set the interior estimates for $`\bar\partial`$ bound the Hölder norms of <i>u</i><sub><i>r</i></sub>, for every exponent less than 1, by the suprema of |⁠<i>u</i><sub><i>r</i></sub>| and $`\lvert\bar\partial u_r\rvert`$ on a slightly larger one. So the <i>u</i><sub><i>r</i></sub> are equicontinuous there. For some sequence of radii they converge, locally uniformly on ℂ<sup>2</sup> ∖ 0, to a bounded function whose $`\bar\partial`$ is zero, that is, to a holomorphic one. By the theorems of Hartogs and Liouville it is a constant matrix <i>u</i><sub>∞</sub>, again of determinant 1. Since <i>fψ</i><sub>0</sub> is <i>O</i>(<i>r</i><sup>−3</sup>) on the sphere and <i>φ</i><sub><i>kl</i></sub> has trace 0, the two limits give <i>φ</i><sub><i>kl</i></sub><i>u</i><sub>∞</sub> = 0. Hence <i>φ</i><sub><i>kl</i></sub> = 0 whenever <i>k</i> + <i>l</i> = <i>m</i>, and this contradicts (b).

So the curvature of <i>A</i> is not <i>O</i>(|⁠<i>z</i>|⁠<sup>−<i>e</i></sup>) for any <i>e</i> &gt; <i>m</i> + 4, and the same is true for its lift to SU(<i>N</i>). $`\square`$

The proposition also holds when the three components of <i>ζ</i> are multiples of one <i>h</i>. A rotation of the three complex structures of <i>X</i><sub><i>ζ</i></sub> brings such a <i>ζ</i> to the form (<i>h</i>, 0, 0), and it changes neither the metric nor the orientation.

### 5.6 Smaller groups in the McKay graph

So far the exponents 10 and 8 of <i>Q</i>′ and Sym<sup>2</sup><i>Q</i>′ came from the levels. The graph of 2<i>I</i> shows them in another way, through two smaller groups. This is an observation on the side, and nothing later depends on it.

We cut off the nodes <b>1</b> and <i>Q</i> and join a new node ∞ to <i>Q</i>′. What we get is the graph of 2<i>O</i>, with ∞ in the place of <b>1</b>. This cut is a case of [Helle, Proposition 4.12], which refines [Austin, Lemma 4.6]. If we cut off <i>V</i><sub>2</sub> as well and join ∞ to Sym<sup>2</sup><i>Q</i>′, we get the graph of 2<i>T</i>, see Figure 3. The first invariant polynomial of 2<i>O</i> has the degree 8, and that of 2<i>T</i> has the degree 6. Their zeros on the sphere ℂℙ<sup>1</sup> are the corners of a cube and of an octahedron. These degrees are the numbers <i>m</i> + 2 for <i>m</i> = 6 and <i>m</i> = 4, the eigenvalues of the curl in Table 2 that set the rate.

This is no coincidence. Let <i>W</i> be <i>Q</i>′ or Sym<sup>2</sup><i>Q</i>′. The graph alone tells how often each node occurs in the product of <i>V</i><sub><i>n</i></sub> with a given node: because <i>V</i><sub>1</sub> ⊗ <i>V</i><sub><i>n</i></sub> = <i>V</i><sub><i>n</i>+1</sub> ⊕ <i>V</i><sub><i>n</i>−1</sub>, the number for <i>n</i> + 1 is the sum of the numbers for <i>n</i> at the neighbours, minus the number for <i>n</i> − 1. We compare two such counts. The first starts at <i>W</i> on the graph of 2<i>I</i> and gives the constituents of <i>V</i><sub><i>n</i></sub> ⊗ <i>W</i>. The second starts at ∞ on the smaller graph and gives those of <i>V</i><sub><i>n</i></sub>, and ∞ is among them as often as there are independent invariant polynomials of degree <i>n</i>. Since ∞ is joined to <i>W</i> alone, the second count finds only <i>W</i> for <i>n</i> = 1. From there on the two counts follow the same rule, the second one step later. They part only when the first meets a node that has been cut off, or when the second comes back to ∞. The nearest node that has been cut off is <i>m</i> steps away from <i>W</i>. And the first count comes back to <i>W</i> for <i>n</i> = <i>m</i> but not before, because level <i>m</i> is the first one that occurs, and it finds one copy. So the second count finds one copy of <i>W</i> for <i>n</i> = <i>m</i> + 1 and one of ∞ for <i>n</i> = <i>m</i> + 2. This is the first invariant polynomial of the smaller group.

For SU(2) the group 2<i>O</i> itself appears as well. The 2<i>I</i>-invariant instantons on ℂ<sup>2</sup> with the flat limit <i>Q</i>′, with <i>Q</i> at the origin and with the least energy correspond to the orbits of 2<i>O</i> on ℂ<sup>2</sup> ∖ 0. This is in a paper of Austin [Austin, Proposition 4.1] and originally due to Kronheimer. Proofs are in [Helle, Propositions 4.15 and 4.16]. They rest on Proposition 4.12 there, which one checks case by case. Our case can be read off the left graph of Figure 3: with 0 at the two pale nodes and without ∞, twice the number at a node minus the sum of the numbers at its neighbours is 1 at <i>Q</i>′, −1 at <i>Q</i>, and 0 at all other nodes.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/ec-cut.png?raw=true" width="72%" alt="Two smaller groups in the McKay graph of 2I. Left: without the nodes 1 and Q, and with a new node ∞ joined to Q′, it is the graph of 2O. Right: without 1, Q and V₂, and with ∞ joined to Sym²Q′, it is the graph of 2T. The nodes carry the ranks of the representations of the smaller group"></p>

**Figure 3.** Two smaller groups in the graph of 2<i>I</i>. Without the pale nodes, and with the new node ∞ joined to the shaded one, it becomes the graph of 2<i>O</i> or of 2<i>T</i>. The numbers are the ranks of the representations of the smaller group.

---

## 6. Other actions and other metrics

Theorem 1.2 makes two assumptions: the group acts by left translations, and the metric is left-invariant. Are they needed? We change the side first. A group can also act from the right, or from both sides, and on the spheres that are stretched along the Hopf circles other connections then stand out. For the binary dihedral groups, acting from the right, there are more and more of them as the group grows. On the squeezed spheres this does not happen. Then we change the metric. The four exceptions survive every small change, whether or not any symmetry is left. But they do not survive every large one: there are metrics on <i>S</i><sup>3</sup>/⁠2<i>I</i> and on <i>S</i><sup>3</sup>/⁠2<i>O</i> in which the trivial connection has a much larger gap than they have.

### 6.1 The other side

On the round sphere it does not matter from which side a group acts, because <i>p</i> ↦ <i>p</i><sup>−1</sup> is an isometry and exchanges left and right translations. In other shapes it matters: the right translation <i>p</i> ↦ <i>ph</i><sup>−1</sup> turns the frame <i>X</i><sub>1</sub>, <i>X</i><sub>2</sub>, <i>X</i><sub>3</sub> by the rotation of ℝ<sup>3</sup> that belongs to <i>h</i>, so it is an isometry exactly when this rotation preserves the shape. If the sphere is not round, every isometry is one of these followed by a left translation [LSS, Proposition 2.29]. The rotations that belong to 2<i>T</i>, 2<i>O</i> and 2<i>I</i> preserve only the shapes (<i>a</i>, <i>a</i>, <i>a</i>), so these groups give nothing new on this side. But the shape (<i>a</i>, 1, 1) is preserved by all rotations about the first axis and by the half-turns about the axes perpendicular to it. So on a sphere of this shape <i>D</i><sub><i>n</i></sub><sup>∗</sup>, with the generators <i>x</i> = e<sup><i>π</i>i/⁠<i>n</i></sup> and <i>y</i> = j, acts from the right by isometries.

What changes? In §2.4 the group acted on the first factor of <i>V</i><sub><i>m</i></sub> ⊗ (<i>V</i><sub><i>m</i></sub> ⊗ ℂ<sup>3</sup>) and the curl on the second. Now both act on the second. There the group acts by <i>V</i><sub><i>m</i></sub> ⊗ <i>V</i><sub>2</sub>, because it also turns the frame. So the group and the connection no longer decide only which levels occur. On every level they also choose among the eigenvalues: an eigenvalue occurs for <i>ρ</i> exactly when its eigenspace in <i>V</i><sub><i>m</i></sub> ⊗ ℂ<sup>3</sup> has a constituent in common with ad. For a cyclic group ad always contains <b>1</b>, by the first part of the proof of Proposition 3.2. Then every eigenvalue that occurs for the trivial connection occurs for <i>ρ</i> too, and so no flat connection has a larger gap than the trivial one.

Level 0 shows what this does. Its forms <i>θ</i><sub>1</sub>, <i>θ</i><sub>2</sub>, <i>θ</i><sub>3</sub> are invariant from the left. From the right they are turned, and they span the representation <i>V</i><sub>2</sub>, which is ad for the inclusion. For <i>D</i><sub><i>n</i></sub><sup>∗</sup> it splits. Let <i>η</i> be the character with <i>η</i>(<i>x</i>) = 1 and <i>η</i>(<i>y</i>) = −1. For an integer <i>l</i> let <i>W</i><sub><i>l</i></sub> be the representation with a basis <i>u</i><sub>+</sub>, <i>u</i><sub>−</sub> in which <i>x</i> multiplies <i>u</i><sub>±</sub> by e<sup>±<i>π</i>i<i>l</i>/⁠<i>n</i></sup>, and <i>y</i> takes <i>u</i><sub>+</sub> to <i>u</i><sub>−</sub> and <i>u</i><sub>−</sub> to (−1)<sup><i>l</i></sup><i>u</i><sub>+</sub>. Then <i>V</i><sub>2</sub> = <i>η</i> ⊕ <i>W</i><sub>2</sub>. Here <i>θ</i><sub>1</sub> spans <i>η</i> and has the eigenvalue 2/⁠<i>a</i>, while <i>θ</i><sub>2</sub> and <i>θ</i><sub>3</sub> span <i>W</i><sub>2</sub> and have the eigenvalue 2<i>a</i>. When the sphere is stretched, 2<i>a</i> becomes small and 2/⁠<i>a</i> becomes large. So a connection whose ad contains <i>η</i>, but not <i>W</i><sub>2</sub>, has nothing low on level 0 any more.

The representations <i>W</i><sub><i>l</i></sub> with odd <i>l</i> and 0 &lt; <i>l</i> &lt; <i>n</i> are irreducible and have determinant 1. Up to gauge equivalence they are all the irreducible flat SU(2) connections, and <i>W</i><sub>1</sub> is the inclusion.

> **Proposition 6.1.** Let <i>D</i><sub><i>n</i></sub><sup>∗</sup> act by right translations on <i>S</i><sup>3</sup> with the shape (<i>a</i>, 1, 1), and consider the flat connections on the quotient.
>
> **(a)** The trivial connection has the gap <i>M</i>(2)<sup>2</sup>, and the inclusion has the gap <i>M</i>(0)<sup>2</sup>.
>
> **(b)** For <i>a</i> ≥ 1 no flat <i>G</i> connection has a larger gap than the trivial one.
>
> **(c)** For <i>a</i> &lt; 1 the flat SU(2) connections with a larger gap than the trivial one are, up to gauge equivalence, the <i>W</i><sub><i>l</i></sub> with odd <i>l</i> and 1 &lt; <i>l</i> &lt; <i>n</i> − 1.

From the left it is the other way round: there the trivial connection has the gap <i>M</i>(0)<sup>2</sup> and the inclusion has the gap <i>M</i>(2)<sup>2</sup>. The list in (c) has ⌊(<i>n</i> − 3)/⁠2⌋ members for <i>n</i> ≥ 3. It begins with <i>W</i><sub>3</sub> for <i>n</i> = 5. In the shape $`(\frac12,1,1)`$, for example, the inclusion, the trivial connection and <i>W</i><sub>3</sub> then have the gaps 1, 16 − 8√3 ≈ 2.14 and 4. In the McKay graph of <i>D</i><sub><i>n</i></sub><sup>∗</sup> the members of the list are nodes with exactly two neighbours, while the exceptions of §3.2 are ends of their graphs.

*Proof.* As in §4.2 let <i>ν</i> = <i>M</i>(2), and let <i>c</i><sub>1</sub>, <i>c</i><sub>2</sub>, <i>c</i><sub>3</sub> be the numbers in (6). Here <i>c</i><sub>2</sub> = <i>c</i><sub>3</sub>. The element −1 acts on <i>V</i><sub><i>m</i></sub> ⊗ <i>V</i><sub>2</sub> as (−1)<sup><i>m</i></sup>. It acts trivially on ad for the trivial connection, and also whenever <i>G</i> = SU(2), because there only ±1 have the square 1. So for the connections in (a) and (c) only even levels occur.

(a) Since <i>V</i><sub>2</sub> = <i>η</i> ⊕ <i>W</i><sub>2</sub> does not contain <b>1</b>, nothing on level 0 occurs for the trivial connection. On level 2 the proof of Lemma 4.1 gives the eigenform $`\sum_i(1-c_i)\,e_i\theta_i`$ for −<i>ν</i>. The group turns the <i>e</i><sub><i>i</i></sub> and the <i>θ</i><sub><i>i</i></sub> by the same rotations, and these preserve the first axis. Since <i>c</i><sub>2</sub> = <i>c</i><sub>3</sub>, the form is invariant, and −<i>ν</i> occurs. By the lemma the higher even levels have $`M(m)\ge\frac32\,\nu`$. So the gap is <i>ν</i><sup>2</sup>. For the inclusion ad = <i>V</i><sub>2</sub> is all of level 0. So <i>M</i>(0) occurs, and by §4.1 no level has a smaller eigenvalue.

(b) If ad contains <b>1</b>, then −<i>ν</i> occurs, as in (a). Otherwise ad contains <i>η</i>, by the dihedral case in the proof of Proposition 3.2, and 2/⁠<i>a</i> occurs. For <i>a</i> ≥ 1 this is <i>M</i>(0), which is at most <i>ν</i>. So in both cases the gap is at most <i>ν</i><sup>2</sup>.

(c) Let <i>a</i> &lt; 1. Then <i>d</i><sub>1</sub> &gt; <i>d</i><sub>2</sub> = <i>d</i><sub>3</sub>, and so $`c_1<\frac13<c_2<\frac12`$. By (6) we get 2/⁠<i>a</i> = 2<i>d</i><sub>1</sub> &gt; <i>ν</i> and 4<i>a</i> = 4<i>d</i><sub>2</sub> &gt; <i>ν</i>.

If a flat SU(2) connection is reducible, then ad contains <b>1</b>, and the gap is at most <i>ν</i><sup>2</sup>. For <i>W</i><sub><i>l</i></sub> we have ad = <i>η</i> ⊕ <i>W</i><sub>2<i>l</i></sub>. If <i>l</i> = 1 or <i>l</i> = <i>n</i> − 1, then <i>W</i><sub>2<i>l</i></sub> = <i>W</i><sub>2</sub>, and the gap is <i>M</i>(0)<sup>2</sup> &lt; <i>ν</i><sup>2</sup>. Now let 1 &lt; <i>l</i> &lt; <i>n</i> − 1. Then e<sup>2<i>π</i>i<i>l</i>/⁠<i>n</i></sup> is neither 1 nor e<sup>±2<i>π</i>i/⁠<i>n</i></sup>, so ad has no constituent in common with <b>1</b> ⊕ <i>W</i><sub>2</sub>. Hence on level 0 only 2/⁠<i>a</i> occurs. Level 2 is

```math
V_2\otimes V_2=(\eta\oplus W_2)\otimes(\eta\oplus W_2)=2\cdot 𝟏\oplus\eta\oplus2\,W_2\oplus W_4 .
```

The derivatives of the functions on this level form a copy of <i>V</i><sub>2</sub> = <i>η</i> ⊕ <i>W</i><sub>2</sub> in the kernel of the curl, and <i>η</i> occurs only once on level 2. So <i>η</i> belongs to the eigenvalue 0 there, and to no other. The part <i>W</i><sub>4</sub> is spanned by the triple (0, <i>v</i>, −i <i>v</i>) from the end of the proof of Theorem 1.2 and by its image under <i>y</i>. On it the curl is 4<i>a</i>. So on level 2 only 4<i>a</i> can occur. On the higher levels we have $`M(m)\ge\frac32\,\nu`$. All eigenvalues that occur are therefore larger than <i>ν</i> in absolute value. $`\square`$

### 6.2 Both sides

What about the groups Γ ⊂ U(2) that are not contained in SU(2)? They act from both sides at once. By §2.1 an element <i>λp</i> of Γ, with <i>p</i> ∈ SU(2) and |⁠<i>λ</i>|⁠ = 1, acts by <i>p</i> from the left, and from the right by the diagonal matrix with the entries <i>λ</i> and $`\bar\lambda`$. The diagonal matrices turn the frame about the first axis, so on the shapes (<i>a</i>, 1, 1) all of this happens by isometries. If Γ is cyclic, then ad always contains <b>1</b>, and as in §6.1 no flat connection has a larger gap than the trivial one. If Γ is not cyclic, the projection Γ → PU(2) takes the place of the inclusion. It is a flat connection with ad = <i>V</i><sub>2</sub>.

> **Proposition 6.2.** Let Γ ⊂ U(2) be a finite group that acts freely on <i>S</i><sup>3</sup> and is neither cyclic nor contained in SU(2). Give <i>S</i><sup>3</sup> the shape (<i>a</i>, 1, 1), and consider the flat connections on the quotient.
>
> **(a)** The projection Γ → PU(2) has the gap <i>M</i>(2)<sup>2</sup>.
>
> **(b)** For <i>a</i> ≥ 1 no flat <i>G</i> connection outside Table 1 has a larger gap than the projection.
>
> **(c)** For <i>a</i> &lt; 1 the trivial connection has a larger gap than the projection, and no flat <i>G</i> connection outside Table 1 has a larger gap than the trivial one.

For the connections of Table 1 only levels from 4 on occur, so by Lemma 4.1 their gaps are always larger than that of the projection. On the squeezed spheres they are therefore the only exceptions again. On the stretched ones the trivial connection passes the projection as well, and it can even pass <i>Q</i>′. On <i>S</i><sup>3</sup>/⁠(2<i>I</i> × ℤ<sub>7</sub>) with the shape $`(\frac25,1,1)`$, for example, the trivial connection has the gap 25, and <i>Q</i>′ has only 23.67….

*Proof.* The right translations by diagonal matrices commute with the curl. So the eigenforms can be sorted by weights: a form has the weight <i>w</i> if the diagonal matrix with the entries <i>λ</i> and $`\bar\lambda`$ multiplies it by <i>λ</i><sup><i>w</i></sup>. On level <i>m</i> the weights are <i>m</i> + 2, <i>m</i>, …, −<i>m</i> − 2. On the forms of weight <i>w</i> there, an element <i>λp</i> of Γ acts as <i>p</i> acts on <i>V</i><sub><i>m</i></sub>, times <i>λ</i><sup><i>w</i></sup>. For <i>w</i> = ±2 this factor is the determinant of <i>λp</i> or its inverse.

Two eigenforms of weight 0 decide everything. One is <i>θ</i><sub>1</sub> on level 0, with the eigenvalue 2/⁠<i>a</i>. The other is the eigenform for −<i>ν</i> on level 2 from the proof of Lemma 4.1, where <i>ν</i> = <i>M</i>(2). It has weight 0 because <i>c</i><sub>2</sub> = <i>c</i><sub>3</sub>. So 2/⁠<i>a</i> occurs if ad contains <b>1</b>, and −<i>ν</i> occurs if ad contains a constituent of <i>V</i><sub>2</sub>.

We also have to know what does not occur. The group Γ contains −1. For its image in PU(2) is a noncyclic group of rotations, as in the proof of Proposition 3.2. So Γ has even order and contains an element of order 2, and this can only be −1, because no element but 1 has the eigenvalue 1. If −1 acts trivially on ad, then no odd level occurs. Next, <i>V</i><sub>2</sub> does not contain <b>1</b>, because Γ acts irreducibly on ℂ<sup>2</sup>. It does not contain the determinant either, by which Γ acts on the forms of weight 2 on level 0. Suppose that <i>γvγ</i><sup>−1</sup> = det(<i>γ</i>) <i>v</i> for some <i>v</i> ≠ 0 in <i>V</i><sub>2</sub> and all <i>γ</i> ∈ Γ. Then Γ preserves the kernel of the matrix <i>v</i>. So <i>v</i> is invertible, and taking determinants we get det(<i>γ</i>)<sup>2</sup> = 1 for all <i>γ</i>. Since Γ is not contained in SU(2), some <i>γ</i> has the determinant −1. It satisfies <i>v</i><sup>−1</sup><i>γv</i> = −<i>γ</i>, so its trace is 0. But then <i>γ</i> has the eigenvalues 1 and −1, which is impossible. Since <i>V</i><sub>2</sub> is self-dual, this also excludes the inverse of the determinant.

(a) For the projection ad is <i>V</i><sub>2</sub>. On level 0 the weights 0, 2 and −2 belong to <b>1</b>, to the determinant and to its inverse, and <i>V</i><sub>2</sub> contains none of them. So nothing on level 0 occurs, and nothing on the odd levels, because −1 acts trivially on <i>V</i><sub>2</sub>. On level 2 the eigenvalue −<i>ν</i> occurs, and by the lemma no higher level has a smaller one.

(b) For a connection outside Table 1 ad contains <b>1</b> or a constituent of <i>V</i><sub>2</sub>, by Proposition 3.2. So 2/⁠<i>a</i> or −<i>ν</i> occurs. For <i>a</i> ≥ 1 we have 2/⁠<i>a</i> = <i>M</i>(0) ≤ <i>ν</i>, and in both cases the gap is at most <i>ν</i><sup>2</sup>.

(c) Let <i>a</i> &lt; 1. Then 2/⁠<i>a</i> and 4<i>a</i> are larger than <i>ν</i>, as in the proof of Proposition 6.1. We begin with the trivial connection, for which no odd level occurs. On level 0 only the weight 0 occurs, because the determinant is not trivial on Γ, and it has the eigenvalue 2/⁠<i>a</i>. On level 2 the weights 0 and ±2 do not occur, because <i>V</i><sub>2</sub> contains neither <b>1</b> nor the determinant nor its inverse, and the weights ±4 belong to the eigenvalue 4<i>a</i>. On the higher even levels we have $`M(m)\ge\frac32\,\nu`$. So the gap of the trivial connection is larger than <i>ν</i><sup>2</sup>. Now take any connection outside the table. If ad contains <b>1</b>, then every eigenvalue that occurs for the trivial connection occurs for it too. Otherwise −<i>ν</i> occurs. In both cases its gap is at most that of the trivial connection. $`\square`$

The groups in the proposition have mirror images, which have the noncyclic part on the right. On a sphere that is not round this part has to be dihedral, as in §6.1. Then (a) and (b) of Proposition 6.1 remain true, with the projection in place of the inclusion. The proof is the same, because the cyclic part, which now acts from the left, fixes a vector in the first factor <i>V</i><sub>2</sub> of level 2.

### 6.3 Without symmetry

The gap is defined for every metric on <i>S</i><sup>3</sup>/⁠Γ. Without symmetry there are no levels to compute it from, but we can compare it with the gap in a metric that we know. This idea is due to Cheeger and Dodziuk [Dodziuk, Propositions 3.1 and 3.3]. In dimension three a short formula for the gap also gives the best exponent.

Let <i>β</i> be a one-form with values in the adjoint bundle of a flat <i>G</i> connection on a closed oriented three-manifold. The integral $`\int\langle\beta\wedge\mathrm d\beta\rangle`$ needs no metric, and by Stokes' theorem it does not change when we add a closed form to <i>β</i>. Now choose a metric. After adding a closed form we may assume that <i>β</i> is coexact, and so it is a sum of eigenforms <i>β</i><sub><i>μ</i></sub> of the curl with eigenvalues <i>μ</i> ≠ 0. Then the integral is $`\sum\mu\,\lVert\beta_\mu\rVert^2`$, and $`\lVert\mathrm d\beta\rVert^2=\sum\mu^2\lVert\beta_\mu\rVert^2`$. Hence

```math
\sqrt{\text{gap}}\;=\;\min\,\frac{\lVert\mathrm d\beta\rVert^2}{\bigl\lvert\int\langle\beta\wedge\mathrm d\beta\rangle\bigr\rvert} \qquad (15)
```

over all <i>β</i> for which the integral is not zero. For ordinary one-forms this is Arnold's inequality between energy and helicity [AK, Chapter III]. The metric enters only through the numerator.

> **Proposition 6.3.** Let <i>g</i> and <i>g</i>′ be metrics on a closed oriented three-manifold, and let <i>c</i> ≥ 1 be a number with <i>c</i><sup>−1</sup>|⁠<i>v</i>|⁠<sub><i>g</i></sub> ≤ |⁠<i>v</i>|⁠<sub><i>g</i>′</sub> ≤ <i>c</i> |⁠<i>v</i>|⁠<sub><i>g</i></sub> for all tangent vectors <i>v</i>. Then the gaps of a flat <i>G</i> connection in the two metrics differ at most by the factor <i>c</i><sup>6</sup>.

*Proof.* At a point let <i>v</i><sub>1</sub>, <i>v</i><sub>2</sub>, <i>v</i><sub>3</sub> be a basis of the tangent space that is orthonormal for <i>g</i> and orthogonal for <i>g</i>′, and let <i>t</i><sub>1</sub>, <i>t</i><sub>2</sub>, <i>t</i><sub>3</sub> be the lengths of its vectors in <i>g</i>′. When we pass from <i>g</i> to <i>g</i>′, the volume is multiplied by <i>t</i><sub>1</sub><i>t</i><sub>2</sub><i>t</i><sub>3</sub>, and the lengths of the dual one-forms are divided by <i>t</i><sub>1</sub>, <i>t</i><sub>2</sub> and <i>t</i><sub>3</sub>. So the three parts of |⁠d<i>β</i>|⁠<sup>2</sup> dvol are multiplied by <i>t</i><sub>1</sub>/⁠(<i>t</i><sub>2</sub><i>t</i><sub>3</sub>), and cyclically. Since the <i>t</i><sub><i>i</i></sub> lie between <i>c</i><sup>−1</sup> and <i>c</i>, these factors lie between <i>c</i><sup>−3</sup> and <i>c</i><sup>3</sup>. By (15) the square root of the gap changes at most by the factor <i>c</i><sup>3</sup>. $`\square`$

The exponent cannot be lowered. The lengths in the shape $`(c,\frac1c,\frac1c)`$ differ from those on the round unit sphere at most by the factor <i>c</i>, and in this shape the trivial connection on <i>S</i><sup>3</sup> has the gap <i>M</i>(0)<sup>2</sup> = 4<i>c</i><sup>−6</sup> instead of 4.

Now let Γ ⊂ SU(2) act by left translations again, and compare two flat connections. If in the metric <i>g</i> the gap of the first is more than <i>q</i> times that of the second, then in <i>g</i>′ it is still larger as long as <i>c</i><sup>12</sup> ≤ <i>q</i>. By Theorem 1.2 we can use this with $`q=\frac94`$ around every left-invariant metric. So if the lengths in a metric on <i>S</i><sup>3</sup>/⁠Γ differ from those in a left-invariant one at most by the factor <i>c</i> = 1.06, then the four connections of Table 1 with <i>k</i> = 1 still have larger gaps than all flat <i>G</i> connections outside the table. Near the round sphere there is more room. There the gap of <i>Q</i>′ is nine times that of the connections outside the table, and it stays larger for <i>c</i> = 1.2.

### 6.4 Far from the left-invariant metrics

So the four exceptions survive small changes of the metric. Do they survive all changes? They do not.

> **Proposition 6.4.** Let Γ be 2<i>I</i> or 2<i>O</i>. For every number <i>q</i> ≥ 1 there is a metric on <i>S</i><sup>3</sup>/⁠Γ in which the gap of the trivial connection is more than <i>q</i> times the gap of every flat <i>G</i> connection whose ad does not contain <b>1</b>.

The four exceptions are among these connections. In a left-invariant metric no flat connection has a smaller gap than the trivial one, by §4.1. In the metrics of the proposition none has a larger one, because if ad contains <b>1</b>, then the gap is at most that of the trivial connection in every metric.

Here is the idea. We take a tube around a Hopf circle and shrink everything else. Colin de Verdière did this for functions, and there only the part that keeps its size counts in the limit [CdV, Theorem III.1]. Jammes extended it to <i>p</i>-forms in dimension at least 2<i>p</i> + 3, and he points out that it fails for one-forms in dimension three [Jammes, pp. 973–974]. There the rest still has a say: it decides which periods a closed form can have on the torus between the two parts. Ordinary forms obey one rule and forms with values in ad another, and in a short tube this makes a large difference.

*Proof.* We give the proof for 2<i>I</i> and say at the end what changes for 2<i>O</i>.

*The tube.* Let <i>Y</i> = <i>S</i><sup>3</sup>/⁠2<i>I</i>. The group 2<i>I</i> permutes the Hopf circles of <i>S</i><sup>3</sup>. Take one that is mapped to itself only by ±1, let <i>C</i> be its image in <i>Y</i>, and let <i>U</i> be a thin tube around <i>C</i> that is made of Hopf circles. Let <i>T</i> be the boundary of <i>U</i> and <i>Y</i><sub>0</sub> the closure of <i>Y</i> ∖ <i>U</i>. Since <i>Y</i> is a homology sphere, some curve on the torus <i>T</i> runs once along <i>C</i> and bounds in <i>Y</i><sub>0</sub>. So we can write $`U=𝔻\times ℝ/Lℤ`$, with polar coordinates <i>r</i>, <i>φ</i> on the unit disc 𝔻 and a coordinate <i>z</i> along the tube, in such a way that the circles along <i>z</i> on <i>T</i> bound in <i>Y</i><sub>0</sub>. How does a Hopf circle on <i>T</i> run? Once along <i>z</i>, and as often along <i>φ</i> as its linking number with <i>C</i> says. In <i>S</i><sup>3</sup> any two Hopf circles have the linking number 1. Above each of the two circles in <i>Y</i> there are 60 of them, and above every point where one circle meets a surface bounded by the other there are 120. So the linking number in <i>Y</i> is 60 · 60/⁠120 = 30, if we choose the direction of <i>φ</i> suitably, see Figure 4.

*Two rules.* Which periods can a closed one-form on <i>Y</i><sub>0</sub> have on <i>T</i>? Let <i>P</i> be the period along <i>z</i> and <i>P</i>′ the one along <i>φ</i>. For ordinary forms <i>P</i> = 0, because the circles along <i>z</i> bound in <i>Y</i><sub>0</sub>. Now let <i>ρ</i> be a flat <i>G</i> connection whose ad does not contain <b>1</b>, and let <i>E</i> ⊂ ad be the part on which −1 ∈ 2<i>I</i> acts trivially. It is not zero, because <i>ρ</i>(−1) lies in a maximal torus of <i>G</i>. A Hopf circle in <i>U</i> is covered twice by one in <i>S</i><sup>3</sup>, and as a loop in <i>Y</i> it belongs to −1. So on <i>U</i> and on <i>T</i> the bundle <i>E</i> is trivial, and forms with values in <i>E</i> have periods in the vector space <i>E</i>. Take a closed one-form on <i>Y</i><sub>0</sub> with values in <i>E</i>, and at every point of <i>Y</i><sub>0</sub> its period along the Hopf circle through this point. Three Hopf circles in <i>Y</i> are shorter than the others, because more elements of 2<i>I</i> map the circles above them to themselves. They belong to elements whose square, cube or fifth power is −1. There we go around twice, three times or five times, and the loop belongs to −1 again. When the circle moves, its period does not change, because the form is closed. So the periods form a parallel section of <i>E</i>. The loops in <i>Y</i><sub>0</sub> give all elements of 2<i>I</i>, and <i>E</i> does not contain <b>1</b>. So the section is zero, and on <i>T</i> this means <i>P</i> + 30<i>P</i>′ = 0.

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/ec-torus.png?raw=true" width="69%" alt="The torus T cut open to a rectangle, with z along the bottom and φ along the left side. A Hopf circle appears as 30 slanted lines: it runs once along z and 30 times along φ. The circle along z has the period P and bounds in Y₀, the circle along φ has the period P′ and bounds in U, and a Hopf circle has the period P + 30P′"></p>

**Figure 4.** The torus <i>T</i>, cut open. A Hopf circle runs once along <i>z</i> and 30 times along <i>φ</i>. For a closed form on <i>Y</i><sub>0</sub> there are two rules: <i>P</i> = 0 if it is an ordinary form, and <i>P</i> + 30<i>P</i>′ = 0 if it has values in <i>E</i>.

There is no other condition: <i>P</i>′ can be every vector of <i>E</i>. For <i>H</i><sup>2</sup>(<i>Y</i>; <i>E</i>) = 0, because <i>S</i><sup>3</sup> has no second cohomology. So by the Mayer–Vietoris sequence every closed one-form on <i>T</i> with values in <i>E</i> is a sum of three: one that extends to a closed form on <i>Y</i><sub>0</sub>, one that extends to a closed form on <i>U</i>, and an exact one. The last two have <i>P</i>′ = 0, because the circles along <i>φ</i> bound in <i>U</i>.

*The metrics.* Let <i>L</i> ≤ 2<i>π</i>. We choose a metric on <i>Y</i> that is d<i>r</i><sup>2</sup> + <i>r</i><sup>2</sup>d<i>φ</i><sup>2</sup> + d<i>z</i><sup>2</sup> on <i>U</i>, and smooth functions <i>f</i><sub><i>n</i></sub> on <i>Y</i> with 0 &lt; <i>f</i><sub><i>n</i></sub> ≤ 1 that are 1 on <i>U</i> and tend to 0 uniformly on every compact subset of <i>Y</i> ∖ <i>U</i>. We multiply the metric by <i>f</i><sub><i>n</i></sub><sup>2</sup>. In the new metric the numerator of (15) is $`\int f_n^{-1}\lvert\mathrm d\beta\rvert^2\,\mathrm{dvol}`$, where the length and the volume are still those of the old one.

*The gap of <i>ρ</i>.* Let <i>v</i> ∈ <i>E</i> be a unit vector. On <i>U</i> we take

```math
\beta=v\,\Bigl(\mathrm dz-\frac L{60\pi}\,r^2\,\mathrm d\varphi\Bigr).
```

On <i>T</i> it is closed and has the periods <i>P</i> = <i>Lv</i> and $`P'=-\frac L{30}\,v`$. So by the second rule we can extend it to <i>Y</i> with d<i>β</i> = 0 on <i>Y</i><sub>0</sub>. We can choose the extension continuous. Then d<i>β</i> jumps at <i>T</i>, but it is square-integrable, and (15) needs no more than this. On <i>U</i> the derivative $`\mathrm d\beta=-\frac L{30\pi}\,v\,r\,\mathrm dr\wedge\mathrm d\varphi`$ has the length $`\frac L{30\pi}`$ everywhere, and ⟨<i>β</i> ∧ d<i>β</i>⟩ is $`\frac L{30\pi}`$ times the volume form, up to a sign. So the quotient in (15) is $`\frac L{30\pi}`$, and for every <i>n</i> the gap of <i>ρ</i> is at most $`(\frac L{30\pi})^2`$.

*The gap of the trivial connection.* We show that it is more than $`\frac12`$ for large <i>n</i>. Then it is more than $`\frac12\,(\frac{30\pi}L)^2`$ times the gap of <i>ρ</i>, and for small <i>L</i> this is more than <i>q</i>. For <i>L</i> = 1 it is already more than 4000.

Suppose that the gap is at most $`\frac12`$ for infinitely many <i>n</i>. By (15) there are ordinary one-forms <i>β</i><sub><i>n</i></sub> for these <i>n</i> with $`\int f_n^{-1}\lvert\mathrm d\beta_n\rvert^2\,\mathrm{dvol}=1`$ and $`\lvert\int\beta_n\wedge\mathrm d\beta_n\rvert\ge\sqrt2`$. Then $`\int\lvert\mathrm d\beta_n\rvert^2\,\mathrm{dvol}\le1`$, and for a subsequence the forms d<i>β</i><sub><i>n</i></sub> converge weakly in <i>L</i><sup>2</sup>. The limit is again exact, say d<i>β</i> with a coexact <i>β</i>, and $`\int\lvert\mathrm d\beta\rvert^2\,\mathrm{dvol}\le1`$. Since <i>f</i><sub><i>n</i></sub> tends to 0 outside <i>U</i>, the limit is zero there. The integral $`\int\beta_n\wedge\mathrm d\beta_n`$ depends only on d<i>β</i><sub><i>n</i></sub>, through the inverse of the curl. This is a compact operator, so the integrals converge, and $`\lvert\int\beta\wedge\mathrm d\beta\rvert\ge\sqrt2`$. We now show that this integral is at most $`\int\lvert\mathrm d\beta\rvert^2\,\mathrm{dvol}`$, which is a contradiction. Both integrals depend continuously on d<i>β</i> in <i>L</i><sup>2</sup>. So we may push d<i>β</i> a little into <i>U</i> and then smooth it. It stays closed, and hence exact, because <i>H</i><sup>2</sup>(<i>Y</i>; ℝ) = 0. In other words, we may assume that <i>β</i> is smooth and that d<i>β</i> = 0 near <i>Y</i><sub>0</sub>.

On <i>U</i> we write <i>β</i> = <i>u</i> d<i>z</i> + <i>α</i>, where <i>α</i> is a one-form on the disc that depends on <i>z</i>. If we add the derivative of a function to <i>β</i>, neither d<i>β</i> nor the integral changes. In this way we can make <i>u</i> independent of <i>z</i>. On <i>T</i> we have <i>Lu</i> = <i>P</i> = 0 by the first rule. Let d′ be the derivative along the disc. Then d<i>β</i> = d<i>z</i> ∧ (∂<sub><i>z</i></sub><i>α</i> − d′<i>u</i>) + d′<i>α</i>, and integration by parts gives

```math
\int_Y\beta\wedge\mathrm d\beta=\int_U\mathrm dz\wedge\bigl(2u\,\mathrm d'\alpha-\alpha\wedge\partial_z\alpha\bigr).
```

The mean of ∂<sub><i>z</i></sub><i>α</i> over <i>z</i> is zero, so ∂<sub><i>z</i></sub><i>α</i> is orthogonal to d′<i>u</i>, and

```math
\lVert\mathrm d\beta\rVert^2=\lVert\mathrm d'u\rVert^2+\lVert\mathrm d'\alpha\rVert^2+\lVert\partial_z\alpha\rVert^2 .
```

The function <i>u</i> vanishes on the unit circle, and for such functions the least eigenvalue of the Laplacian on the disc is 5.78…, so ‖<i>u</i>‖ ≤ ‖d′<i>u</i>‖. In the term <i>α</i> ∧ ∂<sub><i>z</i></sub><i>α</i> we may subtract from <i>α</i> its mean over <i>z</i>, and what is left has at most the norm ‖∂<sub><i>z</i></sub><i>α</i>‖, because <i>L</i> ≤ 2<i>π</i>. Hence the integral is at most

```math
2\,\lVert\mathrm d'u\rVert\,\lVert\mathrm d'\alpha\rVert+\lVert\partial_z\alpha\rVert^2\le\lVert\mathrm d\beta\rVert^2
```

in absolute value.

*The group 2<i>O</i>.* Let <i>Y</i> = <i>S</i><sup>3</sup>/⁠2<i>O</i>. This is not a homology sphere, but <i>C</i> belongs to −1, and −1 is the commutator of i and j in 2<i>O</i>. So <i>C</i> still bounds a surface, and the curve on <i>T</i> exists. The linking number is now 24 · 24/⁠48 = 12, and the shorter circles belong to elements whose square, cube or fourth power is −1. The rest of the proof is the same, with 12 in place of 30. $`\square`$

---

## 7. Open questions

The four exceptions stand out for one reason: neither level 0 nor level 2 occurs for them. This is a statement about finite groups and their representations, and no metric enters it. But it gives them large gaps in every left-invariant metric, and it makes the instantons that approach them fade fast. Three questions are left.

1. In which metrics on <i>S</i><sup>3</sup>/⁠2<i>I</i> does no flat <i>G</i> connection have a larger gap than <i>Q</i>′? All left-invariant metrics are of this kind. For the connections outside Table 1 this is Theorem 1.2. The other two exceptions on this space have no larger gap in any metric, because their ad contains Sym<sup>2</sup><i>Q</i>′, which is ad for <i>Q</i>′. By §6.3 the metrics near the left-invariant ones are of this kind, too, and by Proposition 6.4 not all metrics are. Are all metrics of positive Ricci curvature?
2. On which complete spaces with ℂ<sup>2</sup>/⁠Γ as their only end are the exponents of Theorem 1.3 attained? For SU(<i>N</i>) and PU(<i>N</i>) Kronheimer's spaces with <i>ζ</i> = (<i>h</i>, 0, 0) are examples for every flat limit, by Theorem 1.4. Is the condition on <i>ζ</i> needed? For irreducible PU(<i>N</i>) connections general parameters will do, by Proposition 5.3. And is there an example for every flat limit in the other groups <i>G</i>? The picture of small instantons at the points of an orbit makes sense for all of them, because every <i>G</i> contains a copy of SU(2) or SO(3). A gluing theorem of Nakajima, which holds for every compact <i>G</i>, can bring Γ-invariant instantons from ℂ<sup>2</sup> to Kronheimer's spaces [Nakajima, Theorem 4.1]. But it needs an instanton on <i>X</i><sub><i>ζ</i></sub> to start with, whose flat limit is the action of Γ on the fibre over the origin. In this picture that is already the given flat limit. And it would remain to see that the exponent survives.
3. What takes the place of the McKay graph when <i>G</i> is G<sub>2</sub>, F<sub>4</sub>, E<sub>6</sub>, E<sub>7</sub> or E<sub>8</sub>? For Γ ⊂ SU(2) and <i>G</i> = SU(<i>N</i>), SO(<i>N</i>) or Sp(<i>N</i>) the graph explains Proposition 3.2, see §3.2. For the five groups above we only count, and one connection is left. It lies in G<sub>2</sub> and comes from SU(3).

---

## References

- **[AK]** V. I. Arnold and B. A. Khesin, *Topological Methods in Hydrodynamics*, 2nd ed. Springer, 2021, [doi:10.1007/978-3-030-74278-2](https://doi.org/10.1007/978-3-030-74278-2).
- **[Austin]** D. M. Austin, Equivariant Floer groups for binary polyhedral spaces. *Math. Ann.* **302** (1995), 295–322, [doi:10.1007/BF01444497](https://doi.org/10.1007/BF01444497).
- **[Bando]** S. Bando, Einstein–Hermitian metrics on non-compact Kähler manifolds. In: *Einstein Metrics and Yang–Mills Connections* (Sanda, 1990), Lecture Notes in Pure and Appl. Math. **145**, Dekker, 1993, 27–33, [doi:10.1201/9781003071891-2](https://doi.org/10.1201/9781003071891-2).
- **[Bär]** C. Bär, The curl operator on odd-dimensional manifolds. *J. Math. Phys.* **60** (2019), 031501, [doi:10.1063/1.5082528](https://doi.org/10.1063/1.5082528).
- **[BCC]** H. Boutaleb-Joutei, A. Chakrabarti and A. Comtet, Gauge field configurations in curved space-times. III–V. *Phys. Rev. D* **21** (1980), 979–983, 2280–2284 and 2285–2290, [doi:10.1103/PhysRevD.21.979](https://doi.org/10.1103/PhysRevD.21.979), [doi:10.1103/PhysRevD.21.2280](https://doi.org/10.1103/PhysRevD.21.2280), [doi:10.1103/PhysRevD.21.2285](https://doi.org/10.1103/PhysRevD.21.2285).
- **[BFRM]** M. Bianchi, F. Fucito, G. Rossi and M. Martellini, Explicit construction of Yang–Mills instantons on ALE spaces. *Nuclear Phys. B* **473** (1996), 367–404, [doi:10.1016/0550-3213(96)00240-4](https://doi.org/10.1016/0550-3213(96)00240-4).
- **[CdV]** Y. Colin de Verdière, Sur la multiplicité de la première valeur propre non nulle du laplacien. *Comment. Math. Helv.* **61** (1986), 254–270, [doi:10.1007/BF02621914](https://doi.org/10.1007/BF02621914).
- **[CLS]** S. A. Cherkis, A. Larraín-Hubach and M. Stern, Instantons on multi-Taub-NUT spaces I: Asymptotic form and index theorem. *J. Differential Geom.* **119** (2021), 1–72, [doi:10.4310/jdg/1631124166](https://doi.org/10.4310/jdg/1631124166).
- **[CV]** M. Capoferri and D. Vassiliev, Beyond the Hodge theorem: curl and asymmetric pseudodifferential projections. *J. Lond. Math. Soc.* **113** (2026), e70431, [doi:10.1112/jlms.70431](https://doi.org/10.1112/jlms.70431).
- **[DH]** D. L. Duncan and I. Hambleton, Existence of mASD connections on 4-manifolds with cylindrical ends. *Comm. Anal. Geom.* **32** (2024), 2187–2269, [doi:10.4310/CAG.241212010432](https://doi.org/10.4310/CAG.241212010432).
- **[DK]** S. K. Donaldson and P. B. Kronheimer, *The Geometry of Four-Manifolds*. Oxford University Press, 1990, [doi:10.1093/oso/9780198535539.001.0001](https://doi.org/10.1093/oso/9780198535539.001.0001).
- **[Dodziuk]** J. Dodziuk, Eigenvalues of the Laplacian on forms. *Proc. Amer. Math. Soc.* **85** (1982), 437–443, [doi:10.1090/S0002-9939-1982-0656119-2](https://doi.org/10.1090/S0002-9939-1982-0656119-2).
- **[Donaldson]** S. K. Donaldson, Boundary value problems for Yang–Mills fields. *J. Geom. Phys.* **8** (1992), 89–122, [doi:10.1016/0393-0440(92)90044-2](https://doi.org/10.1016/0393-0440(92)90044-2).
- **[Dowker]** J. S. Dowker, Group theory aspects of spectral problems on spherical factors. Preprint (2009), [arXiv:0907.1309](https://arxiv.org/abs/0907.1309).
- **[Driscoll]** J. Driscoll, Deformations of asymptotically conical G<sub>2</sub>-instantons. Preprint (2019), [arXiv:1911.01991](https://arxiv.org/abs/1911.01991).
- **[EH]** G. Etesi and T. Hausel, On Yang–Mills instantons over multi-centered gravitational instantons. *Comm. Math. Phys.* **235** (2003), 275–288, [doi:10.1007/s00220-003-0806-8](https://doi.org/10.1007/s00220-003-0806-8).
- **[FR]** D. D. Frey and T. Rudelius, 6D SCFTs and the classification of homomorphisms Γ<sub><i>ADE</i></sub> → <i>E</i><sub>8</sub>. *Adv. Theor. Math. Phys.* **24** (2020), 709–756, [doi:10.4310/ATMP.2020.v24.n3.a4](https://doi.org/10.4310/ATMP.2020.v24.n3.a4).
- **[GGR]** S. Garibaldi, R. M. Guralnick and E. M. Rains, Invariant derivations and trace bounds. *J. Éc. polytech. Math.* **12** (2025), 1229–1287, [doi:10.5802/jep.310](https://doi.org/10.5802/jep.310).
- **[Ghosh]** T. Ghosh, Deformation theory of asymptotically conical Spin(7)-instantons. *J. Geom. Phys.* **197** (2024), 105101, [doi:10.1016/j.geomphys.2024.105101](https://doi.org/10.1016/j.geomphys.2024.105101).
- **[Gibbons]** G. W. Gibbons, Spectral asymmetry and quantum field theory in curved spacetime. *Ann. Physics* **125** (1980), 98–116, [doi:10.1016/0003-4916(80)90120-7](https://doi.org/10.1016/0003-4916(80)90120-7).
- **[Gilkey]** P. B. Gilkey, The eta invariant and the <i>K</i>-theory of odd dimensional spherical space forms. *Invent. Math.* **76** (1984), 421–453, [doi:10.1007/BF01388468](https://doi.org/10.1007/BF01388468).
- **[GN]** T. Gocho and H. Nakajima, Einstein–Hermitian connections on hyper-Kähler quotients. *J. Math. Soc. Japan* **44** (1992), 43–51, [doi:10.2969/jmsj/04410043](https://doi.org/10.2969/jmsj/04410043).
- **[GP]** D. Groisser and T. H. Parker, Sharp decay estimates for Yang–Mills fields. *Comm. Anal. Geom.* **5** (1997), 439–474, [doi:10.4310/CAG.1997.v5.n3.a3](https://doi.org/10.4310/CAG.1997.v5.n3.a3).
- **[Helle]** G. O. Helle, Equivariant instanton Floer homology and calculations for the binary polyhedral spaces. Preprint (2022), [arXiv:2203.09471](https://arxiv.org/abs/2203.09471).
- **[HL]** J. Henkel and E. A. Lauret, Hodge Laplacian on 1-forms of homogeneous 3-spheres. Preprint (2026), [arXiv:2605.05406](https://arxiv.org/abs/2605.05406).
- **[Ikeda]** A. Ikeda, On the spectrum of a Riemannian manifold of positive constant curvature. *Osaka J. Math.* **17** (1980), 75–93, [doi:10.18910/5171](https://doi.org/10.18910/5171).
- **[IT]** A. Ikeda and Y. Taniguchi, Spectra and eigenforms of the Laplacian on <i>S</i><sup><i>n</i></sup> and <i>P</i><sup><i>n</i></sup>(ℂ). *Osaka J. Math.* **15** (1978), 515–546, [doi:10.18910/6956](https://doi.org/10.18910/6956).
- **[Jammes]** P. Jammes, Prescription de la multiplicité des valeurs propres du laplacien de Hodge–de Rham. *Comment. Math. Helv.* **86** (2011), 967–984, [doi:10.4171/CMH/245](https://doi.org/10.4171/CMH/245).
- **[Kac]** V. G. Kac, *Infinite Dimensional Lie Algebras*, 3rd ed. Cambridge University Press, 1990, [doi:10.1017/CBO9780511626234](https://doi.org/10.1017/CBO9780511626234).
- **[KLO]** V. Knibbeler, S. Lombardo and C. Oelen, Polyhedral groups in G<sub>2</sub>(ℂ). *Glasg. Math. J.* **65** (2023), S123–S128, [doi:10.1017/S0017089522000283](https://doi.org/10.1017/S0017089522000283).
- **[KN]** P. B. Kronheimer and H. Nakajima, Yang–Mills instantons on ALE gravitational instantons. *Math. Ann.* **288** (1990), 263–307, [doi:10.1007/BF01444534](https://doi.org/10.1007/BF01444534).
- **[Kostant]** B. Kostant, On finite subgroups of SU(2), simple Lie algebras, and the McKay correspondence. *Proc. Nat. Acad. Sci. U.S.A.* **81** (1984), 5275–5277, [doi:10.1073/pnas.81.16.5275](https://doi.org/10.1073/pnas.81.16.5275).
- **[Kronheimer]** P. B. Kronheimer, The construction of ALE spaces as hyper-Kähler quotients. *J. Differential Geom.* **29** (1989), 665–683, [doi:10.4310/jdg/1214443066](https://doi.org/10.4310/jdg/1214443066).
- **[Lauret]** E. A. Lauret, The smallest Laplace eigenvalue of homogeneous 3-spheres. *Bull. Lond. Math. Soc.* **51** (2019), 49–69, [doi:10.1112/blms.12213](https://doi.org/10.1112/blms.12213).
- **[Lin]** F. Lin, Monopole Floer homology and the spectral geometry of three-manifolds. *Comm. Anal. Geom.* **28** (2020), 1211–1219, [doi:10.4310/CAG.2020.v28.n5.a2](https://doi.org/10.4310/CAG.2020.v28.n5.a2).
- **[LSS]** S. Lin, B. Schmidt and C. Sutton, Geometric structures and the Laplace spectrum, Part II. *Trans. Amer. Math. Soc.* **374** (2021), 8483–8530, [doi:10.1090/tran/8417](https://doi.org/10.1090/tran/8417). We use the numbering of [arXiv:1910.14118v1](https://arxiv.org/abs/1910.14118v1).
- **[Lusztig]** G. Lusztig, Homomorphisms of the alternating group 𝒜<sub>5</sub> into reductive groups. *J. Algebra* **260** (2003), 298–322, [doi:10.1016/S0021-8693(02)00660-9](https://doi.org/10.1016/S0021-8693(02)00660-9).
- **[McKay]** J. McKay, Graphs, singularities, and finite groups. *Proc. Sympos. Pure Math.* **37** (1980), 183–186, [doi:10.1090/pspum/037/604577](https://doi.org/10.1090/pspum/037/604577).
- **[MMR]** J. W. Morgan, T. Mrowka and D. Ruberman, *The <i>L</i><sup>2</sup>-Moduli Space and a Vanishing Theorem for Donaldson Polynomial Invariants*. Monographs in Geometry and Topology 2, International Press, 1994.
- **[Nakajima]** H. Nakajima, Moduli spaces of anti-self-dual connections on ALE gravitational instantons. *Invent. Math.* **102** (1990), 267–303, [doi:10.1007/BF01233429](https://doi.org/10.1007/BF01233429).
- **[Nakajima2]** H. Nakajima, Quiver varieties and branching. *SIGMA* **5** (2009), 003, [doi:10.3842/SIGMA.2009.003](https://doi.org/10.3842/SIGMA.2009.003).
- **[Platt]** D. Platt, G<sub>2</sub>-instantons on resolutions of G<sub>2</sub>-orbifolds. *Comm. Math. Phys.* **405** (2024), 81, [doi:10.1007/s00220-024-04947-2](https://doi.org/10.1007/s00220-024-04947-2).
- **[Shatto26]** B. Shatto, Hearing flat bundles on spherical space forms. Preprint (2026), [ssrn.com/abstract=7870379](https://ssrn.com/abstract=7870379), and [its page](flat-bundles.md).
- **[Shatto27]** B. Shatto, Coexact spectral gaps and McKay distance for flat bundles on homogeneous spherical space forms. *J. Geom. Symmetry Phys.* **79** (2027), 89–105, to appear. Statement numbers cited here are those of [its page](coexact-gap.md).
- **[TS]** W. Threlfall and H. Seifert, Topologische Untersuchung der Diskontinuitätsbereiche endlicher Bewegungsgruppen des dreidimensionalen sphärischen Raumes (Schluß). *Math. Ann.* **107** (1933), 543–586, [doi:10.1007/BF01448910](https://doi.org/10.1007/BF01448910).
- **[Tsukamoto]** M. Tsukamoto, An open 4-manifold having no instanton. *Ann. Global Anal. Geom.* **40** (2011), 251–286, [doi:10.1007/s10455-011-9256-2](https://doi.org/10.1007/s10455-011-9256-2).
- **[Uhlenbeck]** K. K. Uhlenbeck, Removable singularities in Yang–Mills fields. *Comm. Math. Phys.* **83** (1982), 11–29, [doi:10.1007/BF01947068](https://doi.org/10.1007/BF01947068).
- **[Vieira]** M. Vieira, Decay estimates for Yang–Mills connections and Yang–Mills–Higgs pairs in higher dimensions. Preprint (2026), [arXiv:2609.16655](https://arxiv.org/abs/2609.16655).
- **[Walpuski]** T. Walpuski, G<sub>2</sub>-instantons on generalised Kummer constructions. *Geom. Topol.* **17** (2013), 2345–2388, [doi:10.2140/gt.2013.17.2345](https://doi.org/10.2140/gt.2013.17.2345).
- **[Zhang]** J. Zhang, Hermitian–Yang–Mills connections on some complete non-compact Kähler manifolds. *Math. Ann.* **390** (2024), 4535–4575, [doi:10.1007/s00208-024-02849-1](https://doi.org/10.1007/s00208-024-02849-1). We use the numbering of [arXiv:2206.13579v1](https://arxiv.org/abs/2206.13579v1).

---

## Citation

```
Shatto, B. (2026).
Exceptional Flat Connections and the Decay of Instantons.
SSRN.
https://ssrn.com/abstract=7890538
```

---

| **[`<back`](/files/framework/files/bedrock/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
