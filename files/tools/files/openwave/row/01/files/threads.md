<a id="top"></a>
| **[`<back`](/files/tools/files/openwave/row/01/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# Row 1: Threads

The threads row 1's recon of 2026-12-08 and [The Slot Degree Sectors](/files/framework/files/working/files/slot-degree-sectors.md) left open, each with where it starts. None is worked here. They are kept to be taken up later and read against the other rows' threads, as the [section read of 2026-12-09](/files/tools/files/openwave/row/particle-electron.md) does for rows 1 to 7.

## Open

1. **Restricted order parameters on the electron's slot.** A uniaxial vacuum on $`R_7`$'s real form, the symmetric traceless 3×3 matrices, has target $`\mathbb{RP}^2`$, whose point defects carry integers. It needs a new action, and the integer would come from a target the action declares. A reviewing unit derived that the point indices sum to zero on $`S^3/2I`$, since a line field is orientable away from finitely many points and an oriented rank-3 bundle there has zero Euler number; the other asked for its assumptions to be stated first. Start: the note's § VI; the recon's item E.
2. **Invariants of fields that are not continuous.** The energy space is $`H^1`$, which does not embed in the continuous sections, and by the note's Corollary 10′ the degree has no continuous extension to it. Whether some other invariant of finite-energy fields survives is open. Start: the note's § II and Corollary 10′.
3. **The ground states of $`R_2`$ and their degrees.** The orbitally stable branch through the weight-7/2 orbit has degree 49 at small amplitude (the note's § II). Whether it carries the ground states is tied to [the Slot Ground States](/files/framework/files/working/files/slot-ground-states.md)' Proposition C2, open. [The Soft-Slot Branches](/files/framework/files/working/files/soft-slot-branches.md) list a second orbitally stable $`R_2`$ branch at small amplitude (Theorem R′), whose degree is not computed.
4. **Whether the frozen dynamics crosses zeros from generic data.** The note shows it can, at arbitrarily small energy, from chosen data in $`R_1`$ and $`R_2`$; it does not say how often. Start: the note's Theorem 8 and Corollary 8′.
5. **Gauge topology and configurations of several slots.** The frozen action has one field per slot and no term coupling two. Neither the topology of a gauge field nor that of several slot fields together is classified. Start: the note's § V and § VI; [the Slot Action](/files/framework/files/working/files/slot-action.md), §IV item 1. [Row 20's thread 1](/files/tools/files/openwave/row/20/files/threads.md) (2026-12-11) answers it for a U(1) field on the whole arena: one smooth bundle class and one flat connection up to gauge, so no Dirac quantization from bundle topology there; magnetic defects on punctured domains are not excluded (UB, UA).
6. **Deriving $`Y`$ from $`2I`$.** $`Q = T_3 + Y/2`$ with $`Y`$ adopted ([the Mass Spectrum](/files/spectrum/files/mass-spectrum.md), §IV.4). A research target for the Mass Spectrum; it moves nothing under OpenWave's bar. The $`\mathbb{Z}_3`$ decomposition alone cannot fix the sign of the thirds, since every irrep of $`2I`$ is self-conjugate; other structure in MIT is not excluded. Start: the recon's item C.
7. **What the note leaves numerical.** That the hexagon profile in $`R_4`$ has no zeros beyond its two, and that $`\lvert G\rvert`$ is least over the vertices, so $`\mu = \sqrt7/5`$ and Theorem 8's thresholds are certified. Start: the note's `slot_degree_checks.py`, part 6, and `slot_degree_persistence.py`.

## Rhymes to look at

- **49 twice.** $`R_2`$'s base field $`F \circ \iota`$ has degree $`7 \cdot 7 = 49`$, and $`R_4`$'s zonal profile has Hopf invariant $`7^2 = 49`$. Both come from a map of degree 7, the OPH dictionary's $`F`$ and the zonal cubic. Whether that is one fact is open.
- **Degree mod 120 and the Galois Pair.** The note's Proposition 9 reads the degree classes $`1 + 120\mathbb{Z}`$ and $`49 + 120\mathbb{Z}`$ off the Chern–Simons residues $`-1/120`$ and $`-49/120`$ of [the Galois Pair](/files/framework/files/bedrock/files/galois-pair.md). The same pair of residues appears there as the tautological charges of the $`E_8`$ filling.

## Outside this row

- **The Slot Relation's guard.** [The Slot Relation](/files/framework/files/working/files/slot-relation.md), § V, says no source was located that assigns the Chern–Simons values to $`Q`$ and $`Q'`$. [The η gatekeeper](/files/framework/files/working/files/eta-gatekeeper.md), Appendix A, cites one (Helle, Ex. B.15), and the note's Proposition 9 derives the assignment. The guard sits in frozen text, so it takes a dated note; the note was added on 2026-12-09.
- **Prior art for Proposition 9.** Helle's Lemma B.14 (arXiv:2203.09471, p. 90) gives $`\mathrm{cs}(\alpha) = \deg(g)/\lvert\Gamma\rvert \bmod \mathbb{Z}`$ for a Γ-equivariant map $`g`$, with Γ acting on $`S^3`$ on the right; Proposition 9 states it as $`cs \equiv -\deg u/120`$ in MIT's convention. MIT's proof stands as an independent derivation; Helle is cited at the note's next edit (UA, 2026-12-09). Cited on 2026-12-12, after Proposition 9.
- **Row 12**, fractional charge as partial winding on a quark string: in the complex slot fields of dimension $`d \ge 2`$ a line of zeros carries no protected winding of the full normalized field, since $`\pi_1(S^{2d-1}) = 0`$ (the note's § V; wording corrected by UA on 2026-12-09). Row 12 read it on 2026-12-09, with thread 6 here, in its [recon](/files/tools/files/openwave/row/12/files/recon_2026-12-09.md): under [#783](https://github.com/openwave-labs/openwave/issues/783#issuecomment-7554634690) the string is that test's mechanism, not its reading, so the item bears on the route only. Thread 6 is row 12's thread 1.
- **Rows 7 and 8** can reuse the note's odd-degree result (Proposition 4) and charge conjugation's keeping the degree (Proposition 5). Row 7 read Proposition 4 on 2026-12-09, and it doesn't move that row ([row 7's threads](/files/tools/files/openwave/row/07/files/threads.md)). Row 8 read Proposition 5 on 2026-12-09: a field and its conjugate carry the same degree, so the degree supplies no cancelling ± pair, and it doesn't move that row ([row 8's threads](/files/tools/files/openwave/row/08/files/threads.md)).

## Closed here

- **A vacuum at $`\lvert\psi\rvert = v`$ on the whole fibre.** It leaves the frozen action, and on $`R_7`$ its target $`S^9`$ has one class (the note's § V). The recon's item D.
- **The degree of the frozen slot field as the charge.** Closed on the charged leptons' slots by the note.

---

| **[`<back`](/files/tools/files/openwave/row/01/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
