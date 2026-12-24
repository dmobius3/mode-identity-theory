<a id="top"></a>
| **[`<back`](/files/framework/files/working/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# The Temporal Budget Identity

**Type:** Program

**State:** Active

**Status (2026-12-23):** Established at model level: Model D+Λ fits joint Pantheon+ and DESI DR2 BAO at Δχ² = +0.32 vs flat ΛCDM at equal parameter count. On the radiation-free flat effective distances its D_M/D_H lies above flat ΛCDM's at Ω_m = 1 − Ω_Λ for every s₀ > 0 and z > 0, and a larger Ω_m raises it at fixed s₀ (§XI.A, DERIVED); on DESI DR2 at Ω_Λ = 0.685 it is under 1σ at s₀ = 0.171 (§XI.A, INFERRED). Fitted with either sign and Ω_Λ free, supernovae and BAO put the (1+z)¹ coefficient on the positive side, which the clock excludes: 2.09σ with the supernovae above z = 0.01, 3.63σ with the full file (§XI.B, INFERRED). Deriving the clock exponent from the postulate without GR is the open target. In general relativity's own register, in the matter-only comparison, the clock ratio equals Λ_ref/Ric(ν,ν) in every dimension, and of the seed's three carries off (3, 2) only the normal Ricci curvature gives it on the whole family (§II's note); whether the two 3/2's are one object natively stays open; a common source in the action both bridges wait on is a candidate route (INFERRED).

**Summary:** The temporal budget Ψ²+S²=1 and the Waltz clock as the distance model's engine; the identity whose §VII FORCED clock-exponent line the half-power program targets.

**Gated by:** `gate:clock-exponent-derivation`, `gate:amplitude-stress-tensor-dictionary`

**Inputs:** the spatial budget $`u_0^2 + J^2 = 1`$, the postulate, Pantheon+ and DESI DR2 BAO (Λcos paper), the flat effective distances ([Dark Energy](../../../../cosmos/files/dark-energy.md#the-static-baseline) §II), `scripts/temporal-budget/ap_floor_check.py`, `scripts/temporal-budget/ap_floor_data.py`

>[![The Phantom Mirage](https://img.youtube.com/vi/23IxzJDo3pM/mqdefault.jpg)](https://www.youtube.com/watch?v=23IxzJDo3pM)
>
>*Video: [The Phantom Mirage; Accounting the Misconception](https://www.youtube.com/watch?v=23IxzJDo3pM)*

Working notes on the temporal budget $`\Psi^2 + S^2 = 1`$, the Waltz clock $`d\tau_H/dt = S^{1/2}`$, and the Pantheon+ distance fit. $`\Omega_m = 0.315`$ is the flat-closure complement $`1 - \Omega_\Lambda`$ of the fixed vacuum anchor, not read off the fit.

Established at model level. With $`S = \sin(t/2)`$ and the Waltz clock, Model D+Λ fits the joint Pantheon+ (1701 SNe Ia) + DESI DR2 BAO (13 data points) dataset at $`\Delta\chi^2 = +0.32`$ relative to flat ΛCDM at equal parameter count (three free parameters: $`s_0`$, $`H_0 r_d`$, $`M_B`$), with $`s_0 < 0.171`$ (95% CL, $`\Omega_\Lambda`$ held at 0.685). The earlier Pantheon+-only fit (two free parameters, $`s_0`$, $`H_0`$) gave $`\Delta\chi^2 = +0.6`$; the joint fit supersedes it as the current constraint (§III). $`\Omega_m = 0.315`$ is inherited from the fixed vacuum anchor through flat closure ($`1 - \Omega_\Lambda`$), not recovered from the fitted $`(1+z)^3`$ coefficient (which reads the budget-dressed 0.371 at $`s_0 = 0.389`$, the Pantheon+-only best fit; see §IV). First-principles derivation of the clock exponent from $`S^1 = \partial(\text{Möbius}) \hookrightarrow S^3`$ without invoking GR remains open.

**Related:** [The Budget Map](budget-map.md), [Friedmann as Output](friedmann-as-output.md) (the attack tracker for the clock exponent), [The Waltz](../../../../spectrum/files/the-waltz.md).

**Update (May 2026, Λcos paper).** The best-fit sits at the ΛCDM boundary ($`s_0 = 0.001`$); the posterior median is 0.067. The Pantheon+-only value $`s_0 = 0.389`$ remains within the Pantheon+ posterior but is disfavored by the BAO data. The prediction ledger (§XI) now carries both values.

The paper also fits standard two-parameter $`w(z)`$ templates (CPL, BA, JBP) to non-phantom Λcos distances with $`\Omega_m`$ held at 0.315, and finds apparent phantom crossings. With $`\Omega_m`$ fitted to the same BAO distances none of them crosses, so the crossing needs the held density ([Dark Energy](../../../../cosmos/files/dark-energy.md#iv-templates-and-the-matter-density) §IV). Clock-exponent selection is empirically validated within the tested integer family: integer alternatives $`n = 0, -1, +1`$ give $`\Delta\chi^2 > 60`$ relative to ΛCDM (Appendix A of the Λcos paper). A growth-level consistency check against DESI DR1 ShapeFit+BAO $`f\sigma_{s8}`$ at six tracer effective redshifts gives $`\Delta\chi^2_\text{RSD} < 0.3`$ relative to flat ΛCDM at the posterior median and the 95% upper limit, with today's $`\sigma_8`$ held at one value in both models; an amplitude set by the CMB can change this (§XI.C).

---

## I. The Budget Identity

The temporal budget identity sits in structural parallel to the spatial budget $`u_0^2 + J^2 = 1`$ derived for the Möbius wavefunction. Its temporal twin:

```math
\Psi^2 + S^2 = 1, \quad \Psi = \cos(t/2), \quad S = \sin(t/2)
```

$`\Psi`$ is the cosmic standing wave. $`S`$ is the **modal realization amplitude**, the bounded fraction of the wave expressed as resolvable modes at phase $`t`$. The sum closes by construction ($`\sin^2 + \cos^2 = 1`$), but its content is physical: the realized-mode content and the standing-wave content exhaust the total at every phase.

**Complex phase form.** The budget admits a single complex exponential:

```math
\Psi + iS = \cos(t/2) + i\sin(t/2) = e^{it/2}
```

This is a bookkeeping representation of the two real budget components, not an additional complex field. The budget identity is $`|e^{it/2}|^2 = 1`$. The temporal evolution of the universe is rotation on the unit circle in the complex plane. $`\Psi`$ (standing wave) is the real part; $`S`$ (modal realization) is the imaginary part. The half-angle $`t/2`$ in the exponent is the Möbius signature: the anti-periodic condition flips the sign once per lap of the strip (one circuit of the core loop), and the temporal edge closes only after two laps, so the sign comes home exactly when the edge closes, giving the $`4\pi`$ period.

Structural milestones read as positions on the unit circle:

| Phase $`t`$ | $`e^{it/2}`$ | Position | Physical epoch |
|---|---|---|---|
| 0 | 1 | Real axis, positive | Pure wave. No realization. Formal hot dense limit. |
| $`\pi`$ | $`i`$ | Imaginary axis | First zero crossing. $`\Psi = 0`$, $`S = 1`$. Full realization. |
| $`2\pi`$ | $`-1`$ | Real axis, negative | Turnaround. $`\Psi = -1`$. |
| $`3\pi`$ | $`-i`$ | Imaginary axis | Second zero crossing. |
| $`4\pi`$ | 1 | Real axis, positive | Full cycle. Return. |

The present epoch sits partway around the first quadrant ($`0 < t_\text{now} < \pi`$), between pure wave and full realization.

**(Pointer added 2026-10-09.)** The D+Λ dictionary of §III does not run around this whole cycle. With $`a_\text{eff} \propto S`$, an exactly constant Λ ends its history at $`t = \pi`$, after a finite time on its clock, and a Λ that varied instead would run against the topology-fixed null channel of §XI.F, unless the variation lay wholly in the future ([Stress-Tensor Bridge](stress-tensor-bridge.md) §VI).

Bounded realization ($`S \leq 1`$) is the key feature. Its fingerprint will appear as a forbidden term (§V).

**What the budget produces alone.** With $`H`$ defined as $`(1/S)(dS/dt)`$ (phase-time derivative), the budget gives $`H^2 = (1-S^2)/(4S^2)`$, which scales as $`(1+z)^2 - \text{const}`$. This is curvature-like, not matter-like. The $`(1+z)^3`$ matter scaling requires the Waltz clock (§II), which converts phase time to the Hubble-clock time $`\tau_H`$ and contributes the additional $`S^{-1}`$ factor that turns $`S^{-2}`$ into $`S^{-3}`$; whether $`\tau_H`$ is observers' proper time is the open placement seam of [Friedmann as Output](friedmann-as-output.md). The budget identity sets the bounded structure; the clock sets the dimensional content.

### I.A Cooling, in budget terms

Cooling and the redshift it follows from have their own note: [Redshift and Cooling](redshift-and-cooling.md). In budget terms the content is that the transfer $`\Psi^2 \to S^2`$ earns the cooling without an exterior: at early phase the weight sits in the standing wave ($`\Psi^2 \approx 1`$), and as the phase advances it moves into the realized modes, photon energies scaling by $`S(t_\text{emit})/S(t_\text{obs}) = 1/(1+z)`$, so a blackbody stays a blackbody at $`T \propto 1/S`$, established in the note as a kinematic equivalence with the FLRW thermal law, its derivation from the postulate open. The distance side is the clock (§II), and the entropy that rides along is a separate reading ([Entropy as Realization Budget](entropy-as-realization-budget.md)).

---

## II. The Waltz Clock

The observable Hubble rate is read on the Hubble clock $`d\tau_H = S^{1/2}\,dt`$ (equivalently $`dt/d\tau_H = S^{-1/2}`$); the registered interface tick measure $`d\mu_{\text{tick}} = S^{3/2}\,dt = a\,d\tau_H`$ is a different measure, not the clock inserted into $`H`$. Together with the budget identity this gives

```math
H = \frac{1}{S}\frac{dS}{d\tau_H} \propto \frac{\Psi}{S^{3/2}} \propto S^{-3/2}.
```

The exponent is not a free parameter in the baseline fit. Its target value is fixed by imposing standard 3D matter dilution and the Friedmann relation (both imported from GR); the tested integer alternatives are then strongly disfavored by the data. A postulate-level derivation remains open.

| Factor | Contribution | Origin |
|---|---|---|
| Matter dilution in 3 spatial dimensions | $`S^{-3}`$ on energy density | three spatial dimensions |
| Friedmann $`H^2 \to H`$ | square root on the rate | the Friedmann square root |

Their ratio is 3/2, appearing as the exponent on $`H`$ and as -1/2 on the clock ($`1 - 3/2 = -1/2`$). It is numerically the same 3/2 that relates $`\Lambda_\text{ref} = (3/2)\Lambda_\text{top}`$, but not yet shown to be the same object: that conversion's 3/2 is (isotropic Ricci trace)/(de Sitter normalization), derived-times-imported ([cosmological constant](../../../../cosmos/files/cosmological-constant.md) §IV), while this one is (matter dilution)/(Friedmann square root). Tying both 3's to the $`Z_3`$ face stabilizer and both 2's to the edge stabilizer is a MOTIVATED correspondence, not a derived identity.

<a id="two-three-halves"></a>
**(Note added 2026-11-17.)** **The two 3/2's in general relativity's own register.** The question this note answers was fixed on 2026-11-17, before the note was written, and its outcomes were known from a recon computation the same day, so the note records a result and scores no test. Write $`D`$ for the dimension of space and $`m`$ for the dimension of the carrier's cover, a totally geodesic great $`S^m(R)`$; the framework's case is $`(D, m) = (3, 2)`$. Both ratios draw on general relativity's Hamiltonian constraint, the scalar Gauss relation of a slice, $`G(u,u) = \tfrac12\left[\mathrm{tr}\,\mathrm{Ric} + (\mathrm{tr}\,K)^2 - \lvert K\rvert^2\right] = \kappa\rho + \Lambda`$. On the round $`S^D(R)`$ taken as the time-symmetric vacuum slice of de Sitter space in $`D + 1`$ dimensions, the reference the [Λ page](../../../../cosmos/files/cosmological-constant.md#iv-the-conversion) converts on, $`K = 0`$ and $`\rho = 0`$ give $`\Lambda_\text{ref} = \tfrac12\,\mathrm{tr}\,\mathrm{Ric} = D(D-1)/(2R^2)`$, and the slice's Ricci curvature is the same in every direction, $`\mathrm{Ric}(\nu,\nu) = (D-1)/R^2`$. On flat effective slices, adopted and not derived, lengths read at phase $`t`$ rescale by $`a`$, with $`a \propto S`$ in the kinematic dictionary. For the matter-only comparison, set $`\Lambda = 0`$ and take a conserved pressureless count, so $`\rho\,a^D`$ is constant; the constraint then gives $`\tfrac12 D(D-1)H^2 = \kappa\rho`$, hence $`H \propto a^{-D/2}`$ and the clock ratio is $`c = -d\ln H/d\ln a = D/2`$, the table's 3/2 at $`D = 3`$. Thus $`c = \Lambda_\text{ref}/\mathrm{Ric}(\nu,\nu)`$ in every dimension in this comparison (DERIVED, in general relativity's register), not for a dust evolution with a constant $`\Lambda`$. Nor is $`c`$ the exact slope of the budget rate $`H \propto \Psi/S^{3/2}`$ above: it is that rate's leading power.

At $`(D, m) = (3, 2)`$ three quantities equal the seed $`\Lambda_\text{top} = 2/R^2`$, and each carries it off $`(3, 2)`$ in its own way:

| Carry of the seed | Read this way on | $`\Lambda_\text{ref}`$ over it | Equal to $`c`$ | What stands against it |
|---|---|---|---|---|
| the tilt eigenvalue, $`m/R^2`$ | [The Projective Carrier](projective-carrier.md#vi-lemma-4-the-2r2-mode-is-the-bands-tilt), Lemma 4: the $`2/R^2`$ mode is the band's rigid tilt | $`D(D-1)/(2m)`$ | exactly when $`m = D - 1`$ | with the carrier kept two-dimensional, as Lemma 4's comparison with the arch continues it, the ratio is $`D(D-1)/4`$, which leaves $`c`$ beyond $`D = 3`$ |
| the normal Ricci curvature, $`(D-1)/R^2`$ | the Λ page's reading of its 3 as the isotropic spatial Ricci trace | $`D/2`$ | in every dimension | off codimension one it belongs to the ambient space, with no operator on the carrier behind it, and with the carrier kept two-dimensional its equality with the seed is the one [the postulate bridge](postulate-bridge.md#what-was-tried-and-why-it-failed) records as a coincidence special to dimension three |
| the cover's scalar curvature, $`m(m-1)/R^2`$ | Stage 1 as the Λ page and [the Waltz](../../../../spectrum/files/the-waltz.md#ii-gravity-as-the-cost-to-dance) write it, a Gauss lift of $`R_\Sigma`$ | $`D(D-1)/(2m(m-1))`$ | where $`D - 1 = m(m-1)`$: at $`(3, 2)`$, $`(7, 3)`$, $`(13, 4)`$ and on, and on the surface branch $`m = 2`$ and the hypersurface branch $`m = D - 1`$ only at $`(3, 2)`$ | it equals the first positive level only on a two-dimensional carrier |

The ratios and where they equal $`c`$ are DERIVED; the second and fifth columns are readings of the pages cited. The three carries agree with one another only at $`(3, 2)`$ (DERIVED): the tilt and the normal Ricci curvature agree on $`m = D - 1`$, the tilt and the cover's curvature on $`m = 2`$, and the normal Ricci curvature and the cover's curvature where $`D - 1 = m(m-1)`$.

Where each factor comes from, with $`K`$ isotropic, its $`D`$ eigenvalues all equal to $`H`$:

| Ratio | Factor | Its source |
|---|---|---|
| $`\Lambda_\text{ref}/\mathrm{Ric}(\nu,\nu)`$ | $`D`$ | the trace in $`\mathrm{tr}\,\mathrm{Ric} = D\,\mathrm{Ric}(\nu,\nu)`$ on the isotropic slice, inside the constraint |
| | 2 | the constraint's coefficient, the $`\tfrac12`$ in $`\Lambda_\text{ref} = \tfrac12\,\mathrm{tr}\,\mathrm{Ric}`$ |
| $`c`$ | $`D`$ | the count's conservation, $`\rho\,a^D`$ constant, where $`\mathrm{tr}\,K = DH`$ is the same trace taken on $`K`$; it does not come from the constraint |
| | 2 | the constraint's degree in $`K`$; its coefficient and its prefactor $`D(D-1)/2`$ reach no exponent |

In the formal algebraic family $`E(b,q) = b\,\mathrm{tr}\,\mathrm{Ric} + e_q(K)`$, with $`e_q`$ the elementary symmetric function of degree $`q`$ of the eigenvalues of $`K`$ and integer $`1 \leq q \leq D`$, the ratios are $`\Lambda_\text{ref}/\mathrm{Ric}(\nu,\nu) = bD`$ and $`c = D/q`$ (DERIVED within this family). This varies the coefficient and degree separately as a bookkeeping test; outside $`b = 1/2,\ q = 2`$, it is not asserted to be general relativity's Hamiltonian constraint. In this factorization, one of several, the conversion's $`D`$ is the trace of $`\mathrm{Ric}`$ in the constraint and the clock's $`D`$ the trace of $`K`$ in the count's conservation, and each 2 can change without moving the other ratio; the table records where the factors sit and rules on neither pair.

Written over planes, the constraint has no $`\tfrac12`$. In an orthonormal frame $`e_i`$ of the slice in which $`K`$ is diagonal, with eigenvalues $`k_i`$, both $`\mathrm{tr}\,\mathrm{Ric}`$ and $`(\mathrm{tr}\,K)^2 - \lvert K\rvert^2`$ are sums over ordered pairs $`i \neq j`$, which count every plane twice, so $`G(u,u) = \sum_{i<j}\left[\mathrm{Sec}(e_i,e_j) + k_i k_j\right]`$. On the round slice every plane has curvature $`1/R^2`$: $`R^2\Lambda_\text{ref}`$ counts the $`D(D-1)/2`$ planes and $`R^2\,\mathrm{Ric}(\nu,\nu)`$ the $`D-1`$ through one direction, and their ratio is $`D/2`$ because each plane has two directions. On the flat slices each plane gives $`k_i k_j = H^2`$, the product of the eigenvalues along its two directions, and the degree of that product is the clock's 2. In this form each 2 counts a plane's two directions (DERIVED, as counting). The count reads the normal Ricci carry's ratio, in general relativity's register and in one factorization among several, so it rules on neither the carry nor whether the coefficient and the degree are one object.

What stays open is the native statement: whether the two are one object in MIT's own objects, an operator-level statement with general relativity absent from which both follow (OPEN). It is held here and on [the Half-Power Clock](friedmann-as-output.md) as a fence, not a gate: neither page needs it to derive the clock exponent. In general relativity, the Hamiltonian constraint used above is the lapse equation of its action. [The variational program](variational-score-to-sample.md#16-parked) has fixed that the lapse equation of the independently motivated action both bridges wait on, $`\delta\mathcal{S}_\text{MIT}/\delta N = 0`$, should return $`N = S^{1/2}`$ without the level being chosen, with the clock as a downstream check rather than the action's target (§16). If that same action also derives the vacuum-reference conversion and identifies the relevant lapse with the Hubble clock, it could provide a native common source for the two ratios (INFERRED). Neither additional step is established; this is a candidate route, not a prerequisite for either page. No ruling is made on which carry is the framework's seed off $`(3, 2)`$, nor on whether a coefficient and a degree are one object, so the note records the three carries, the factor table and the plane count, and no more. Neither 3/2 is tied here to the stabilizer orders above or to the tick measure's exponent. The record is [`three_halves_check.py`](scripts/three-halves-identity/three_halves_check.py), thirteen exact checks, each with a control that comes out the other way, and its output, [`three_halves_check.out`](scripts/three-halves-identity/three_halves_check.out).

Alternative integer-power clocks ($`S^0`$, $`S^{-1}`$, $`S^{+1}`$: Models A, B, C) give $`H \propto (1+z)^1`$, $`(1+z)^2`$, $`(1+z)^0`$ respectively; only $`n = -1/2`$ gives $`H \propto (1+z)^{3/2}`$, i.e. $`H^2 \propto (1+z)^3`$, the matter-era scaling. Data selects it within the tested clock family; the postulate-level mechanism remains open.

**Empirical validation (Λcos paper, 2026).** All three integer alternatives were fitted to the joint Pantheon+ + DESI DR2 BAO dataset. Results:

| Model | $`n`$ | High-<i>z</i> scaling | $`\Delta\chi^2`$ vs ΛCDM |
|---|---|---|---|
| A (proper time) | 0 | $`(1+z)^1`$ | +239.2 |
| B (conformal) | -1 | $`(1+z)^2`$ | +2118.8 |
| C (symmetric) | +1 | $`(1+z)^0`$ | +7938.1 |
| D (Λcos / budget) | -1/2 | $`(1+z)^{3/2}`$ | +0.32 |

Within the tested integer family the selection is decisive: only $`n = -1/2`$ is viable. The continuous measurement leaves the exponent empirically unscored ([The Half-Power Clock](friedmann-as-output.md)).

---

## III. Model D+Λ and Pantheon+

The Hubble parameter of Model D+Λ: the budget identity with the Waltz clock gives its non-vacuum part, and the fixed vacuum-reference Λ enters as its own object, so the whole is a phenomenological $`H(z)`$ rather than the geometric rate under that clock ([Stress-Tensor Bridge](stress-tensor-bridge.md#vi-first-results-the-pinned-target); Λ's physical identification is open, see [cosmological constant](../../../../cosmos/files/cosmological-constant.md) §IV):

```math
H^2(z) = H_0^2\left[\frac{1-\Omega_\Lambda}{1-s_0^2}(1+z)^3 - \frac{(1-\Omega_\Lambda) s_0^2}{1-s_0^2}(1+z) + \Omega_\Lambda\right]
```

In the Pantheon+-only fit, two free parameters: $`s_0 = \sin(t_\text{now}/2)`$ and $`H_0`$; the joint SN+BAO fit frees three ($`s_0`$, $`H_0 r_d`$, $`M_B`$). Each matches ΛCDM's count, with $`\Omega_m`$ in place of $`s_0`$. $`\Omega_\Lambda = 0.685`$ is held fixed as the fiducial vacuum-fraction anchor, not fitted in the baseline model; the topology supplies the reference relation $`\Lambda_\text{ref} = 3/R^2`$, while deriving the dimensionless fraction from structure alone remains open. Here $`\Omega_\Lambda`$ is the vacuum density fraction $`f_\Lambda \approx 0.685`$ (conventional ΛCDM usage), distinct from the MIT hierarchy $`\Omega_\Lambda = (R_\Lambda/\ell_P)^2`$ of the scaling-law pages.

| Quantity | Pantheon+ only | Joint SN+BAO (Λcos paper) | Source |
|---|---|---|---|
| $`s_0`$ (best-fit) | 0.389 | 0.001 (boundary) | Fit |
| $`s_0`$ (posterior median) | — | 0.067 | Fit |
| $`s_0`$ (95% CL) | — | < 0.171 | Flat prior, $`\Omega_\Lambda`$ held at 0.685 |
| $`t_\text{now}`$ (budget phase) | 0.80 rad | < 0.344 rad (95%) | From $`s_0`$ |
| $`\Omega_m`$ (inherited) | 0.315 | 0.315 | $`1 - \Omega_\Lambda`$ (flat closure) |
| $`(1+z)^1`$ coefficient | −0.056 | > −0.0095 (95%) | Budget identity, $`\Omega_\Lambda = 0.685`$ |
| $`H_0 r_d`$ (km/s) | — | 10005 [9970, 10037] | Fit |
| $`\Delta\chi^2`$ vs flat ΛCDM | +0.6 | +0.32 | 1701 SNe + 13 BAO |

The joint fit is driven by BAO data at $`z > 1`$ which constrain the differential Hubble rate, breaking the Pantheon+ distance-integral degeneracy. The Pantheon+-only value $`s_0 = 0.389`$ remains within the SN posterior alone but is pulled toward zero by the BAO sector. The 95% CL is prior-sensitive (ranging from 0.107 to 0.198 across flat, $`s_0^2`$-flat, and log-flat priors) but data-driven in character: all priors yield $`s_0 \ll 1`$. It also depends on the anchor: with $`\Omega_\Lambda`$ free the limit is 0.35 on the same data and 0.42 with the supernovae above $`z = 0.01`$ ([Dark Energy](../../../../cosmos/files/dark-energy.md#robustness) §V).

Pure budget without $`\Lambda`$ gives $`q_0 = +0.5`$ (deceleration). Data requires $`q_0 \approx -0.55`$ (acceleration). A $`\Lambda`$ term is necessary, and $`\Omega_\Lambda`$ is not fitted here: the fit holds $`\Omega_\Lambda = 0.685`$ fixed as its calibration anchor, while the framework supplies the conditional reference relation $`\Lambda_\text{ref} = 3/R^2`$ (§IX). Its value is not independently predicted while $`R`$ is calibration-dependent, and its identification with the observed $`\Lambda`$ is gated on the stress tensor ([Cosmological Constant](../../../../cosmos/files/cosmological-constant.md#vi-test-and-scope) §VI).

**$`\Omega_\Lambda`$ sensitivity (Λcos paper).** With $`\Omega_\Lambda`$ fixed at 0.685, the SN+BAO fit gives $`\Delta\chi^2 = +0.32`$. The constraint varies smoothly across $`\Omega_\Lambda = 0.68-0.715`$, with the best $`\Delta\chi^2`$ near 0.69; at $`\Omega_\Lambda = 0.715`$ held fixed, the preferred deformation shifts to $`s_0 \approx 0.277`$ and the model is mildly disfavored ($`\Delta\chi^2 = +2.32`$). Separately, adding compressed Planck distance priors and freeing $`\Omega_\Lambda`$ moves the preferred $`\Omega_\Lambda`$ to $`\approx 0.696`$ for Λcos and $`\approx 0.691`$ for non-flat ΛCDM, both inside SN+BAO's 68% range for flat ΛCDM. With $`\Omega_\Lambda`$ free, Λcos reaches flat ΛCDM's $`\chi^2`$ and no lower, while non-flat ΛCDM fits better at equal parameter count through a small curvature: $`\Delta\chi^2 = 5.1`$ with the priors derived in base ΛCDM, 1.0 with the priors derived in ΛCDM+$`\Omega_k`$. Holding $`\Omega_\Lambda = 0.685`$ costs $`\Delta\chi^2 \approx +8`$ against flat ΛCDM in that setup, driven by the BAO sector; flat ΛCDM absorbs the shift through $`\Omega_m`$, and the fixed anchor cannot. The fiducial value $`\Omega_\Lambda = 0.685`$ is stable for SN+BAO; the compressed priors are a conditional, background-level check, and the full Planck likelihood is not yet run for the model.

**(Note added 2026-12-20.)** **The corrected BAO input.** The Λcos paper replaced its DESI DR2 BAO covariance with DESI's released likelihood and reran every fit ([v2.1.0](https://github.com/dmobius3/lambda-cos/releases/tag/v2.1.0), commit `41a7ed0`). This page's joint-fit numbers are the corrected ones: $`\Delta\chi^2`$ moved from +0.11 to +0.32, the 95% bound from $`s_0 < 0.19`$ to $`s_0 < 0.171`$, the median from 0.076 to 0.067, and $`t_\text{now}`$ from $`< 0.38`$ to $`< 0.344`$ rad. The figures derived from the bound ($`|\beta|`$, the dressing, $`\Omega_m^\text{effective}`$, the §XI forecasts) are recomputed from the same expressions at the new bound. The registered tests keep their verdicts; their corrected-input reruns are dated notes on their own pages. The deprecated audit trail in §VIII keeps the numbers it was computed with.

---

## IV. $`\Omega_m`$ and Flat Closure

$`\Omega_m = 0.315`$ is not fitted by the SN+BAO likelihood in this construction; it is inherited from the fixed vacuum anchor $`\Omega_\Lambda = 0.685`$ through flat closure. What the budget dressing changes is the effective $`(1+z)^3`$ coefficient, not the underlying matter fraction. Two readings of the same quantity:

```math
\Omega_m^\text{underlying} = 1 - \Omega_\Lambda = 0.315 \quad \text{(flat closure)}
```

```math
\Omega_m^\text{effective} = \frac{1-\Omega_\Lambda}{1-s_0^2} \quad \text{(what the } (1+z)^3 \text{ coefficient reads)}
```

At the Pantheon+-only best fit $`s_0 = 0.389`$, the effective reading is 0.371; the underlying value is 0.315. The Planck value is recovered after removing the budget-identity dressing, consistent with the fixed vacuum anchor; $`\Omega_m = 1 - \Omega_\Lambda`$ is the complement of that anchor, not an independent derivation.

**Note on the joint constraint.** At $`s_0 < 0.171`$ (95% CL from SN+BAO, $`\Omega_\Lambda`$ held at 0.685), the dressing factor $`1/(1-s_0^2)`$ is at most 1.031, so $`\Omega_m^\text{effective} < 0.325`$. The dressing becomes small enough that the effective and underlying readings are nearly identical. This is consistent: the BAO data pull $`s_0`$ toward zero, which is the ΛCDM limit where no dressing exists. The effective-$`\Omega_m`$ reading is structurally intact but observationally marginal at the current joint constraint.

---

## V. The $`(1+z)^1`$ Signature

For $`s_0 > 0`$ a negative $`(1+z)^1`$ term appears in $`H^2(z)`$, below $`0.6\%`$ of $`H^2`$ at $`z = 1`$ under the joint SN+BAO bound ($`\sim 3\%`$ at the earlier Pantheon+-only reading); at $`s_0 = 0`$, which the data still allow, it vanishes. The exponent itself is not unavailable to FLRW: a constant-$`w = -2/3`$ component (an idealized domain-wall network) scales as $`(1+z)^1`$. What is distinctive is the sign:

| Component | Redshift scaling |
|---|---|
| Matter | $`(1+z)^3`$ |
| Radiation | $`(1+z)^4`$ |
| Curvature | $`(1+z)^2`$ |
| Dark energy ($`w=-1`$) | $`(1+z)^0`$ |
| Phantom ($`w<-1`$) | $`(1+z)^n`$, $`n<0`$ |
| Domain walls ($`w=-2/3`$) | $`(1+z)^1`$, positive coefficient |

A positive-energy $`w = -2/3`$ fluid would contribute this term with the opposite, positive sign. The Λcos fingerprint is the *negative* coefficient, tied algebraically to the positive $`(1+z)^3`$ deformation by the single parameter $`s_0`$ ($`-\beta = -(1-\Omega_\Lambda)s_0^2/(1-s_0^2)`$). The tie is structural: at the level of the homogeneous background, with flat closure, a wall model's matter and wall densities reproduce it one to one, so expansion data separate the two only by the sign.

Currently below Pantheon+ detection threshold. Future surveys (Euclid, Roman, LSST) are expected to reach percent-level $`H(z)`$ precision. The sign and approximate magnitude of the term are prediction.

**Updated magnitude.** At $`s_0 = 0.389`$ (Pantheon+-only), $`|\beta| = 0.056`$, contributing $`\sim 3\%`$ of $`H^2`$ at $`z = 1`$. At $`s_0 < 0.171`$ (joint SN+BAO 95% CL, $`\Omega_\Lambda`$ held at 0.685), $`|\beta| < 0.0095`$, contributing $`< 0.6\%`$ of $`H^2`$ at $`z = 1`$. The Λcos paper notes this is below DESI DR2 per-bin precision ($`\sim 2-3\%`$) but potentially within reach of next-generation surveys projected to reach sub-percent per-bin precision (Euclid DR2, DESI full-survey, MegaMapper-class), where the $`(1+z)^1`$ signature approaches per-bin detectability for $`s_0`$ in the upper portion of the data-allowed range; combining bins can improve sensitivity, but the gain depends on their covariance.

---

## VI. The $`\Psi`$ Numerator

The clock rate is:

```math
\frac{dt}{d\tau_H} = S^{-1/2}
```

The $`\Psi`$ factor enters through the phase derivative:

```math
\frac{dS}{dt} = \frac{1}{2}\cos(t/2) = \frac{\Psi}{2}
```

Therefore:

```math
\frac{1}{S}\frac{dS}{d\tau_H} = \frac{\Psi}{2S^{3/2}}
```

and:

```math
H^2 \propto \frac{\Psi^2}{S^3} = \frac{1 - S^2}{S^3}
```

This $`\Psi^2 = 1 - S^2`$ numerator is what produces the negative $`(1+z)^1`$ correction. Without it, the clock gives pure matter scaling. The $`(1+z)^1`$ term is therefore not produced by an extra denominator in the clock; it is produced by the bounded budget factor already present in $`dS/dt`$.

Structural reading: face ($`Z_3`$) contributes to matter dilution, edge ($`Z_2`$) contributes to the Friedmann square root, and the vertex stabilizer ($`Z_5`$) is the candidate source of the $`\Psi`$ numerator's role in the temporal correction. The shape is visible; the derivation is unwalked. If it closes, the vertex's role in the temporal budget becomes the three-stabilizer completion of the 3/2 accounting.

---

## VII. Derivation Chain

```math
\begin{aligned}
\Psi = \cos(t/2) & \quad \text{[AXIOM]}\\
\Psi^2 + S^2 = 1 & \quad \text{[PROPOSED; consistent with data]}\\
S = \sin(t/2) & \quad \text{[FOLLOWS]}\\
dt/d\tau_H = S^{-1/2} & \quad \text{[FORCED by } S^3 \text{ dimensionality + GR; empirically unique in the tested integer family, the alternatives ruled out at } \Delta\chi^2 > 60 \text{]}\\
H^2(z) \text{ from budget} + \Lambda & \quad \text{[PHENOMENOLOGICAL: the budget part model-derived from the imported clock, the vacuum anchor added as its own object]}\\
\text{Fit to Pantheon+} & \quad \text{[ESTABLISHED: } \Delta\chi^2 = +0.6\text{]}\\
\text{Joint fit to SN+BAO} & \quad \text{[ESTABLISHED: } \Delta\chi^2 = +0.32, \; s_0 < 0.171 \text{ (95\% CL) at } \Omega_\Lambda = 0.685 \text{]}\\
\Omega_m = 0.315 \text{ inherited} & \quad \text{[INHERITED: flat-closure complement, not a fit output]}\\
\text{Template bias demonstrated} & \quad \text{[ESTABLISHED for } \Omega_m \text{ held at 0.315: CPL/BA/JBP cross } w = -1 \text{ on non-phantom input; none does with } \Omega_m \text{ fitted]}
\end{aligned}
```

Steps beyond this point remain open:

- Derive the clock exponent -1/2 from the postulate without invoking GR
- Derive $`t_\text{now}`$ (equivalently $`s_0`$) from topology without fitting Pantheon+
- Friedmann as output rather than input
- $`\Omega_m`$ from topology alone

---

## VIII. Two Phase Parameters

Two parameterizations of the same phase on $`S^1`$ are in use:

| Parameter | Definition | Value today |
|---|---|---|
| $`\Phi`$ (engine phase) | $`\Phi = 4\pi T/T_\text{cycle}`$, linear in the Hubble-clock age $`T`$ | $`\Phi_\text{now} = 5.22`$ rad ($`4\pi\,(13.8/33) = 5.26`$, from the observed age; under re-derivation) |
| $`t`$ (budget phase) | Nonlinear in the Hubble-clock age; argument of $`\cos(t/2)`$ | $`t_\text{now} < 0.344`$ rad (joint; 0.80 SN-only) |

**Numbers deprecated pending the clock normalization.** The $`0.79`$ Gyr inversion and the factor of $`\sim`$17 below were computed from the earlier joint bound ($`t_\text{now} < 0.38`$ rad, at $`s_0 < 0.19`$) and on the interface tick measure $`S^{3/2}\,dt`$, not the Hubble clock $`S^{1/2}\,dt`$ the distance model uses. They are kept as the audit trail, but the numerical size of the $`t`$–$`\Phi`$ discrepancy must be recomputed once the clock normalization and full-cycle convention are fixed; only its direction is currently robust. A conversion of the $`4\pi`$ phase period to a duration in Gyr likewise waits on that map.

They refer to the same underlying phase advance, but the two values as stated remain an open discrepancy, and it traces to one substituted number: the age fed into $`\Phi_\text{now}`$. The engine phase is linear in that age, $`\Phi_\text{now} = 4\pi\,(T_\text{now}/33\,\text{Gyr})`$. Inverting the clock from the measured $`t_\text{now} < 0.38`$ rad gives $`T_\text{now} \lesssim 0.79`$ Gyr (the $`\Phi \lesssim 0.3`$ rad below, in age units), an estimate written on the tick step $`S^{3/2}\,dt`$; recomputing it on the Hubble clock $`S^{1/2}\,dt`$ the distance model uses moves the number, not the direction of the discrepancy. But $`\Phi_\text{now} = 5.22`$ used the observed ~13.8 Gyr instead: $`4\pi\,(13.8/33) = 5.26`$, ~0.7% above the stated 5.22, so it drifts even from its own origin. The fold is the same and correctly linear both times; only the age moved, $`\lesssim 0.79`$ against 13.8 Gyr, a factor of ~17. That single borrow has two bad faces: 13.8 Gyr is a ΛCDM number, and ΛCDM has neither a turnaround nor a $`4\pi`$ period, so it imports an age from a model lacking the cyclic structure the engine phase assumes; and it skips inverting the clock from $`t_\text{now}`$. One substitution, two faces, not two errors.

Run through the clock, the two values cannot share one trajectory. Forward, $`t_\text{now} < 0.38`$ rad maps to $`\Phi \lesssim 0.3`$ rad; inverse, $`\Phi = 5.22`$ rad requires $`t \approx 2.8`$ rad, i.e. $`s_0 = \sin(t/2) \approx 0.98`$, far above even the loosest Pantheon+-only $`s_0 = 0.389`$. The direction is forced: $`\Phi`$ is linear in the Hubble-clock age while $`t`$ advances through a clock that accrues it slowly when $`S`$ is small, so the engine fraction stays below the budget fraction, and the clock holds $`\Phi`$ below the 41.5% that 5.22 represents.

This carries a specific quantified discrepancy, and $`\Phi_\text{now} = 5.22`$ is the value to re-derive: the age it folds in has to come from inside the cyclic model, the age obtained by inverting the clock from the measured $`t_\text{now}`$, rather than the observed ΛCDM 13.8 Gyr. The linear fold was always correct; the substituted age is the error. Until then $`t(\Phi)`$ stays open and the two "now" values remain an open discrepancy.

---

## IX. Connection to Other MIT Results

| Connection | Content |
|---|---|
| [Spatial budget](../../../../cosmos/files/black-hole.md#iva-the-geometric-complement) $`u_0^2 + J^2 = 1`$ | The temporal budget is its structural analog (both are $`\sin^2 + \cos^2 = 1`$ budgets). Spatial budget sets $`\Lambda_\text{ref} = (3/2)\Lambda_\text{top}`$; temporal budget sets the Waltz clock. The same numerical 3/2 sits in both; whether it is the same geometric ratio is open ([§II's note](#two-three-halves)). |
| [First positive eigenvalue](../../bedrock/files/first-eigenvalue.md) | Supplies $`\Lambda_\text{top} = 2/R^2`$, read via the Gauss lift and the imported de Sitter normalization as the reference $`\Lambda_\text{ref} = 3/R^2`$. The dimensionless present-day fraction $`\Omega_\Lambda = 0.685`$ remains a fiducial fit anchor, not derived by the eigenvalue (it also needs the cosmological normalization). |
| [Hubble tension](../../../../cosmos/files/hubble-tension.md) | The Waltz-clock fit constrains $`H_0 r_d`$, not $`H_0`$, which enters as the measured Planck edge anchor; the early/late discrete snap that would have carried it to the local value is withdrawn with its trigger. |
| [Energy as Resolution Amplitude](energy-as-resolution-amplitude.md) | Same sampling-operation picture. Redshift as phase ratio + energy as resolution amplitude should unify into a single account. Open. |
| [Λcos paper](https://github.com/dmobius3/lambda-cos/tree/v2.2.0/paper) | The earlier manuscript, from May 2026 with corrections through v2.2.0; this page cites its sections and tables. The current paper is [A Sine-Clock Deformation of ΛCDM and the Sign of Its (1+z) Term](https://ssrn.com/abstract=7859883). Presents Model D+Λ as a standalone phenomenological model ("Λcos") without framework language. Joint SN+BAO constraint: $`s_0 < 0.171`$ (95% CL, $`\Omega_\Lambda`$ held at 0.685). Template bias demonstrated for $`\Omega_m`$ held at 0.315: CPL/BA/JBP cross $`w = -1`$ on non-phantom input; with $`\Omega_m`$ fitted to the same BAO distances none does, which [Dark Energy](../../../../cosmos/files/dark-energy.md#iv-templates-and-the-matter-density) §IV shows. Clock exponent selected within the tested integer family. Linear-growth consistency check against DESI DR1 ShapeFit+BAO at six tracer effective redshifts gives $`\Delta\chi^2_\text{RSD} < 0.3`$ relative to flat ΛCDM with today's $`\sigma_8`$ held at one value (§XI.C). First quantitative constraint on the budget phase parameter, from supernovae and BAO. |

---

## X. Open Questions

| Item | Priority | Notes |
|---|---|---|
| Clock from postulate | High | The exponent -1/2 is forced by consistency with budget + GR + $`S^3`$ dimensionality. Integer alternatives empirically ruled out at $`\Delta\chi^2 > 60`$ (Λcos paper). The tick lemma returns it with GR absent, conditionally on its premise ledger, whose kernel exchange symmetry (P2) is supported by reduction and empirically unscored ([The Half-Power Clock](friedmann-as-output.md)). A derivation from $`S^1 = \partial(\text{Möbius}) \hookrightarrow S^3`$ that does not invoke GR and clears that page's bar would promote this from FORCED (given the GR imports) to DERIVED. |
| $`t_\text{now}`$ from topology | High | The Pantheon+-only fit gives $`t_\text{now} = 0.80`$ rad; the joint SN+BAO constraint gives $`t_\text{now} < 0.344`$ rad (95% CL). The BAO data pull the clock toward zero (the ΛCDM limit). Deriving $`t_\text{now}`$ from topology alone, rather than from data, closes the program, but the empirical value is now uncertain by a factor of $`\sim 2`$ depending on dataset combination. |
| $`\Phi \leftrightarrow t`$ relation | High | The two phase parameters must be reconciled. |
| Vertex-<i>Z<sub>5</sub></i> role in bounded-budget correction | Medium | If the $`(1+z)^1`$ term derives from $`Z_5`$ in the temporal budget, the face/edge/vertex completion of the 3/2 accounting becomes explicit. |
| Redshift mechanism (fully derived) | Medium | Model D+Λ gives the right distances. The phase-ratio picture on $`S^1`$ is understood in outline; the full derivation chain from postulate to observed $`H(z)`$ is partially walked. |
| $`(1+z)^1`$ detection threshold | Medium (promoted) | At $`s_0 < 0.171`$, the bound for $`\Omega_\Lambda`$ held at 0.685, the signature is $`< 0.6\%`$ of $`H^2`$ at $`z = 1`$, with $`\Omega_m`$ held at $`1 - \Omega_\Lambda`$. Below DESI DR2 per-bin precision ($`\sim 2-3\%`$). Discriminating regime requires sub-percent per-bin precision: Euclid DR2, DESI full-survey, MegaMapper-class. Signature approaches per-bin detectability for $`s_0`$ in the upper portion of the data-allowed range; combining bins can improve sensitivity, but the gain depends on their covariance. Refitting $`\Omega_m`$ absorbs most of the separation ([§XI.A](#ap-floor)). |
| SN vs BAO tension on $`s_0`$ | Medium (new) | Pantheon+ alone accommodates $`s_0 \sim 0.4`$; BAO pulls toward zero. Whether this reflects a real tension (different aspects of the $`H(z)`$ trajectory constraining $`s_0`$ differently) or simply the expected tightening from complementary data needs investigation. The $`\Omega_\Lambda`$ sensitivity analysis (Λcos paper V.D) shows the constraint varies smoothly with $`\Omega_\Lambda`$, with the best $`\Delta\chi^2`$ near $`\Omega_\Lambda = 0.69`$. **(Pointer added 2026-11-18.)** The test this asks for ran once, registered before it ran, as [The SN-BAO Consistency Test](sn-bao-consistency.md): Mixed. All 1701 light curves grade MILD TENSION (graded $`p`$ 0.0166); the 1590 with $`z_\text{HD} > 0.01`$ grade CONSISTENT (0.4127), where the supernovae alone prefer $`s_0 = 0.239`$. The pull is sensitive to including the light curves below $`z = 0.01`$; the rows are nested, and their difference is not itself tested. No outcome of the test is a test of $`s_0 > 0`$ or the clock exponent, and the $`s_0 = 0.389`$ this page uses elsewhere stands until a separate ruling. |
| What $`s_0 \to 0`$ would cost | Medium (structural) | At $`s_0 = 0`$ the phase clock reduces to a conventional scale factor and the budget-specific distance-redshift observables (the $`(1+z)^1`$ term, the larger-<i>H(z)</i> prediction) go degenerate with flat ΛCDM at current precision: the budget layer becomes a reinterpretation rather than a distinguishable theory. This is the cost of one layer, not the framework: the topology, the mass formula, the gauge couplings, the three vacua MIT reads as generations, and $`\Lambda_\text{ref} = 3/R^2`$ do not depend on $`s_0`$. Honest framing: MIT's distinctive distance-redshift content is staked on $`s_0 > 0`$; its particle and topology content is not. Data permits but does not require $`s_0 > 0`$; the spectroscopic BAO of the full Euclid DR1, due mid 2027, moves it. |

---

## XI. Euclid DR1 Prediction Ledger

Model D+Λ predictions depend on $`s_0`$, which is now constrained differently by Pantheon+-only ($`s_0 = 0.389`$) and joint SN+BAO ($`s_0 < 0.171`$ at 95% CL, $`\Omega_\Lambda`$ held at 0.685). The ledger carries both values.

ESA now releases DR1 in two stages. DR1-Foundation, November 2026, carries the raw data and calibrated images, catalogues and spectra over about 1900 square degrees, and no cosmology-derived products. The full DR1, mid 2027, adds the higher-level science products for galaxy clustering and weak lensing. Every channel in this ledger reads one of those higher-level products, so the ledger is gated on the full DR1: nothing in the November 2026 release moves $`s_0`$. DR1-Foundation was released on 12 November 2026; ESA calls the full DR1's date tentative.

If the full DR1 BAO confirms the tighter constraint, the model's observable departures from ΛCDM shrink to marginal levels at that precision, and the discriminating test moves to DR2 and next-generation surveys. If Euclid opens room for larger $`s_0`$, the Pantheon+-only predictions remain live.

### A. Hubble rate $`H(z)/H_0`$ from BAO

At $`s_0 = 0.389`$: $`\quad H^2/H_0^2 = 0.371(1+z)^3 - 0.056(1+z) + 0.685`$

At $`s_0 = 0.171`$: $`\quad H^2/H_0^2 = 0.3245(1+z)^3 - 0.0095(1+z) + 0.685`$

| $`z`$ | MIT ($`s_0 = 0.389`$) | MIT ($`s_0 = 0.171`$) | ΛCDM ($`\Omega_m = 0.315`$) | Δ (high) | Δ (low) |
|---|---|---|---|---|---|
| 0.3 | 1.195 | 1.177 | 1.173 | +1.8% | +0.3% |
| 0.5 | 1.361 | 1.329 | 1.322 | +3.0% | +0.5% |
| 0.7 | 1.553 | 1.504 | 1.494 | +4.0% | +0.7% |
| 1.0 | 1.882 | 1.806 | 1.790 | +5.1% | +0.9% |
| 1.5 | 2.519 | 2.394 | 2.368 | +6.4% | +1.1% |
| 2.0 | 3.246 | 3.069 | 3.032 | +7.1% | +1.2% |

**Signed direction.** $`H_\text{MIT}(z) > H_\text{ΛCDM}(z)`$ at all $`z > 0`$ for any $`s_0 > 0`$, with the gap growing monotonically with redshift. The prediction is not "different from ΛCDM": it is **larger than ΛCDM's $`H(z)`$ by a specific, computable amount**. The $`(1+z)^1`$ coefficient is forced negative by the budget identity, not a free sign; the leading driver of the larger-<i>H(z)</i> prediction is the budget-dressed $`(1+z)^3`$ coefficient, with the negative $`(1+z)^1`$ a subleading partial compensation.

<a id="ap-floor"></a>
**The Alcock-Paczyński floor (DERIVED).** Signed direction concerns $`H`$ itself. The ratio $`D_M/D_H`$, which BAO's anisotropy measures free of $`H_0`$ and $`r_d`$, has a signed departure of its own. On the flat effective distances, $`D_M = (c/H_0)\int_0^z dz'/E(z')`$ and $`D_H = c/H`$ with $`E = H/H_0`$, a description adopted rather than derived ([Dark Energy](../../../../cosmos/files/dark-energy.md#the-static-baseline) §II), write $`F_\text{AP}(z) = D_M/D_H = E(z)\int_0^z dz'/E(z')`$ for §III's $`H(z)`$, which carries no radiation term. For $`0 \le \Omega_\Lambda < 1`$ and $`0 \le s_1 < s_2 < 1`$, $`F_\text{AP}(z;\, s_2) > F_\text{AP}(z;\, s_1)`$ at every $`z > 0`$. At $`s_1 = 0`$ this is a floor: for every $`s_0 > 0`$, Model D+Λ's $`D_M/D_H`$ lies above flat ΛCDM's at $`\Omega_m = 1 - \Omega_\Lambda`$, with equality only at $`s_0 = 0`$. With $`u = 1 + z`$:

1. **Factor.** $`E_s^2 = E_0^2\,[1 + k(s)\,g(u)]`$, with $`E_0^2 = (1-\Omega_\Lambda)u^3 + \Omega_\Lambda`$, $`k(s) = s^2/(1-s^2)`$ and $`g = (1-\Omega_\Lambda)(u^3 - u)/E_0^2`$.
2. **$`g`$ rises.** $`g(1) = 0`$ and $`dg/du = (1-\Omega_\Lambda)\,[2(1-\Omega_\Lambda)u^3 + 3\Omega_\Lambda u^2 - \Omega_\Lambda]/E_0^4`$. The bracket is 2 at $`u = 1`$, and its derivative, $`6(1-\Omega_\Lambda)u^2 + 6\Omega_\Lambda u`$, is positive, so $`g`$ rises strictly.
3. **The ratio rises.** $`k`$ rises on $`[0, 1)`$, so $`k_2 = k(s_2) > k_1 = k(s_1)`$. With $`R(g) = (1 + k_2 g)/(1 + k_1 g)`$ and $`g_i = g(u_i)`$ at $`u_2 > u_1`$, $`R(g_2) - R(g_1) = (k_2 - k_1)(g_2 - g_1)/[(1 + k_1 g_1)(1 + k_1 g_2)] > 0`$, so $`q = E_{s_2}/E_{s_1} = \sqrt{R(g)}`$ rises strictly with $`z`$.
4. **The distance ratio.** For any two positive rates whose ratio $`q = E_2/E_1`$ rises strictly on $`[0, z]`$, with $`F_i = E_i\int_0^z dz'/E_i`$, $`F_2(z) - F_1(z) = E_1(z)\int_0^z [q(z)/q(z') - 1]\,dz'/E_1(z') > 0`$.

Step 1 is dark-energy's $`X(z)`$ identity regrouped, $`E_s^2 - E_0^2 = (1-\Omega_\Lambda)\,s^2(u^3 - u)/(1-s^2)`$ ([Dark Energy](../../../../cosmos/files/dark-energy.md) §III), and it gives Signed direction's first clause. Step 3 at $`s_1 = 0`$ proves its gap clause: the ratio $`q = E_s/E_0`$ rises with $`z`$, and so does the difference $`E_0(q - 1)`$, a product of two factors that are positive and rising for $`z > 0`$. The floor needs that rise and not the gap's sign alone: a uniformly larger $`H`$ would leave $`F_\text{AP}`$ unchanged.

**The corollary (DERIVED).** At fixed $`s_0`$, $`F_\text{AP}`$ rises strictly with $`\Omega_m = 1 - \Omega_\Lambda`$. With dark-energy's kernel $`K = (u^3 - s_0^2 u)/(1 - s_0^2)`$ (its §II), $`E^2 = 1 + \Omega_m(K - 1)`$, where $`K(1) = 1`$ and $`dK/du = (3u^2 - s_0^2)/(1 - s_0^2) > 0`$, so steps 3 and 4 apply with $`\Omega_m`$ for $`k`$ and $`K - 1`$ for $`g`$. A larger $`s_0`$ and a larger $`\Omega_m`$ both raise $`D_M/D_H`$, so the floor tests $`s_0`$ at a fixed $`\Omega_\Lambda`$ only: against flat ΛCDM with $`\Omega_m`$ free, the same rise can come from a larger $`\Omega_m`$.

**Exact data separate the two (DERIVED).** Regrouped, §III's $`H(z)`$ reads

```math
E^2(z) = 1 + \alpha\left[(1+z)^3 - 1\right] - \beta z, \qquad \alpha = \frac{1-\Omega_\Lambda}{1-s_0^2}, \qquad \beta = \alpha s_0^2 ,
```

so flat ΛCDM is $`\beta = 0`$ with $`\Omega_m = \alpha`$. Differentiating $`F_\text{AP} = E\int_0^z dz'/E`$ gives $`dF_\text{AP}/dz = 1 + F_\text{AP}\,d\ln E/dz`$, so an exact $`F_\text{AP}`$ on an interval fixes $`E`$ up to a constant factor, which $`E(0) = 1`$ removes, since $`E^2`$ is the cubic $`1 + b_1 z + b_2 z^2 + b_3 z^3`$ with $`b_1 = 3\alpha - \beta`$, $`b_2 = 3\alpha`$ and $`b_3 = \alpha`$. So $`E`$ fixes $`s_0^2 = \beta/\alpha = 3(1 - b_1/b_2)`$ and $`\Omega_\Lambda = 1 - \alpha + \beta`$. The corollary's trade is near, not exact: against flat ΛCDM at $`\Omega_m = \alpha`$, the model's $`E^2`$ differs only by the $`-\beta z`$ term, a fraction $`s_0^2/(u^2 + u + 1) \le s_0^2/3`$ of the matter term $`\alpha(u^3 - 1)`$.

[`ap_floor_check.py`](scripts/temporal-budget/ap_floor_check.py) needs only Python's standard library, and its record [`ap_floor_check.out`](scripts/temporal-budget/ap_floor_check.out) reproduces byte for byte from it. It checks steps 1 to 3, the corollary's form and the exact form's coefficients in rational arithmetic, and the monotonicities, step 4 and the gap clause on a grid in floating point; the theorem rests on the proof above.

**What current data see (INFERRED).** [`ap_floor_data.py`](scripts/temporal-budget/ap_floor_data.py) fits the floor to DESI DR2 at $`\Omega_\Lambda = 0.685`$ in three sets: the six anisotropic $`D_M/D_H`$ ratios, the same with the Lyα forest's full-shape AP point in place of its ratio, and DESI's 13-value BAO likelihood with $`H_0 r_d`$ profiled. Every set's best $`s_0`$ is 0. Noise-free data at $`s_0 = 0`$ would give nominal one-sided 95% limits of $`s_0 < 0.307`$, 0.260 and 0.219; the data give 0.237, 0.253 and 0.132, lower where the fixed $`\Omega_\Lambda`$ already costs $`\chi^2`$ at $`s_0 = 0`$. At the joint SN+BAO bound, $`s_0 = 0.171`$, the sets' errors separate the floor from zero at 0.49σ, 0.70σ and 0.99σ, and at 0.03σ to 0.06σ with $`\Omega_m`$ refitted: the corollary's trade. A different limit convention, a fitted $`\Omega_\Lambda`$ or a correlation between the full-shape point and the other five would move these numbers. The floor bounds $`s_0`$ only as well as $`\Omega_\Lambda`$ is known in MIT's own background: at the Λcos paper's compressed-prior $`\Omega_\Lambda = 0.696`$ (§III) no set gives a lower limit on $`s_0`$, and on a 0.001 grid one first appears at 0.708, on the full-shape set.

**Discriminating bins.** At $`s_0 = 0.389`$, the MIT gap exceeds 5% at $`z > 1`$, comfortably above the per-bin sensitivity expected of the full DR1 clustering products ($`\sim 1-2\%`$). At $`s_0 = 0.171`$, the gap is about 0.9% to 1.2% from $`z = 1`$ to 2, marginal at that precision, requiring correlated multi-bin analysis. The $`z > 1`$ bins carry the most discriminating power in both cases. Both figures hold $`\Omega_m`$ at $`1 - \Omega_\Lambda`$, and refitting it absorbs most of the gap: 13 uncorrelated BAO values at 0.5% each, with $`H_0 r_d`$ profiled, separate $`s_0 = 0.15`$ from zero at 1.78σ with $`\Omega_m`$ fixed and at 0.11σ refitted ([`ap_floor_data.py`](scripts/temporal-budget/ap_floor_data.py)).

**Context.** Pantheon+ constrains $`\int dz/H(z)`$, not $`H(z)`$ directly, so MIT and ΛCDM agree on distance modulus while diverging on the differential Hubble rate. Euclid BAO reads the differential rate. This is where the Pantheon+ degeneracy breaks. The joint SN+BAO fit in the Λcos paper already demonstrates this: BAO data are what pull $`s_0`$ toward zero.

### B. The $`(1+z)^1`$ signature

| Quantity | MIT ($`s_0 = 0.389`$) | MIT ($`s_0 = 0.171`$) | ΛCDM |
|---|---|---|---|
| coefficient of $`(1+z)`$ in $`H^2/H_0^2`$ | −0.056 | −0.0095 | 0 |
| fractional contribution at $`z=1`$ | −3.2% | −0.6% | 0 |

A positive-energy $`w = -2/3`$ component gives the exponent with a positive coefficient; at the background level the sign is what separates the clock from a wall fluid (§V). At the joint 95% CL, the signature is below current per-bin precision. Detection requires $`\sim 0.5\%`$ per-bin BAO measurements (Euclid DR2 / DESI full-survey) or aggregate multi-bin analysis.

**What current data say about the sign.** Fitted with either sign and $`\Omega_\Lambda`$ free, the coefficient comes out positive: +0.175 at 2.09σ with the supernovae above $`z = 0.01`$ and BAO, and +0.306 at 3.63σ with the full Pantheon+ file. With $`\Omega_\Lambda`$ held at 0.685 it is positive at 1.55σ and 0.92σ. With CMB distance priors added it is positive at 0.33σ and 1.62σ if the CMB measures the $`(1+z)^3`$ coefficient, and at 1.98σ and 1.82σ if it measures $`\Omega_m`$; BAO with those priors and no supernovae gives 1.11σ negative and 2.15σ positive on the same two readings. The clock needs it zero or negative, so the supernova and BAO distances lean against it ([Dark Energy](../../../../cosmos/files/dark-energy.md#what-current-data-say-about-the-sign) §VI).

### C. Growth of structure $`f(z)\sigma_8(z)`$ from RSD

Under the phenomenological closure in which ordinary matter obeys the standard GR linear-growth equation $`\delta'' + (2 + H'/H)\delta' - (3/2)\Omega_m(z)\delta = 0`$ ($`x = \ln a`$) and the budget correction affects only the smooth background $`H(z)`$, no separate perturbation-level parameter is introduced. This is a closure, not a derivation: a modified background does not by itself fix the perturbation sector, which would need a covariant source (the open amplitude-to-$`T_{\mu\nu}`$ dictionary). So the result below is a consistency check under that closure, not a derived perturbation theory. The full ODE solve at the SN+BAO best fit is reported in the Λcos paper §VI.C, with $`\sigma_8 = 0.81`$ today in both models.

| Quantity | MIT ($`s_0 = 0.067`$, posterior median) | MIT ($`s_0 = 0.171`$, 95% UL at $`\Omega_\Lambda = 0.685`$) | ΛCDM |
|---|---|---|---|
| $`f\sigma_8(z)`$ deviation from ΛCDM, per bin | $`\leq 0.2\%`$ across $`z \in [0.3, 1.5]`$ | $`\leq 1\%`$ (peak at $`z \approx 1`$) | 0 |
| $`\chi^2_\text{RSD}`$ against DESI DR1 ShapeFit+BAO (6 tracer bins) | 4.67 | 4.85 | 4.64 |
| $`\Delta\chi^2_\text{RSD}`$ vs ΛCDM | +0.03 | +0.21 | 0 |
| $`\Omega_m(z)`$ split at $`z = 2.3`$ (95% UL) | — | -2.5% | 0 |

At current DR1 FS precision (9-23% per bin), the Λcos-vs-ΛCDM gap is buried in the measurement uncertainty: with today's $`\sigma_8`$ the same in both, the data carry no discriminating power between the two models up to $`s_0 = 0.171`$. The earlier leading-order estimate that placed the gap at $`\sim 10\%`$ ($`f(0) \approx 0.58`$ vs 0.53) used the dressed coefficient 0.371 in place of $`\Omega_m(z=0)`$ in the source term; the source term carries the underlying $`\Omega_m = 0.315`$ (same as ΛCDM at $`z = 0`$) and the leading-order f-estimate is identical for both models, with the actual model-to-model difference set by the small $`H(z)`$ deformation that the full ODE solve captures. On that normalization, distinguishing the two in growth observables requires Euclid DR2 / DESI full-survey full-shape analyses at sub-percent per-bin precision, or higher-redshift growth measurements extending past $`z = 1.49`$ (the DR1 FS ceiling) where the $`\Omega_m(z)`$ split is most pronounced.

**With the amplitude set by the CMB.** Holding today's $`\sigma_8`$ at one value hides most of the difference. With the amplitude set at early times instead, $`\Omega_\Lambda`$ free and the supernovae above $`z = 0.01`$, the limit from supernovae, BAO and growth depends on what clusters. If all of the $`(1+z)^3`$ term does, it moves from 0.42 to 0.44. If only $`\Omega_m`$ does, as in the closure above, it falls to $`s_0 < 0.12`$ ([Dark Energy](../../../../cosmos/files/dark-energy.md#robustness) §V).

### D. Early-galaxies acceleration $`a_0(z)`$

$`a_0(z)/a_0(0) = H(z)/H_0`$ (derived, early-galaxies paper).

| $`z`$ | MIT ($`s_0 = 0.389`$) | MIT ($`s_0 = 0.171`$) | ΛCDM | Euclid-adjacent observable |
|---|---|---|---|---|
| 0.5 | $`1.36 \times a_{0,\text{local}}`$ | $`1.33 \times a_{0,\text{local}}`$ | $`1.32 \times a_{0,\text{local}}`$ | Galaxy-galaxy lensing / scaling relations |
| 1.0 | $`1.88 \times a_{0,\text{local}}`$ | $`1.81 \times a_{0,\text{local}}`$ | $`1.79 \times a_{0,\text{local}}`$ | Galaxy-galaxy lensing / scaling relations |
| 2.0 | $`3.25 \times a_{0,\text{local}}`$ | $`3.07 \times a_{0,\text{local}}`$ | $`3.03 \times a_{0,\text{local}}`$ | Galaxy-galaxy lensing / scaling relations |

Direct $`a_0(z)`$ rotation-curve tests require external kinematic follow-up beyond the Euclid survey footprint.

### E. Phantom-crossing channel  *(Λcos paper)*

| Quantity | MIT | ΛCDM |
|---|---|---|
| True $`w_\text{eff}(z) > -1`$ for $`z \geq 0`$ (fiducial split) | yes at any $`s_0 > 0`$ (proven analytically, Λcos paper §III); $`w_\text{eff} = -1`$ at $`s_0 = 0`$ | no ($`w = -1`$) |
| Apparent CPL crossing of $`w = -1`$ | yes with $`\Omega_m`$ held at 0.315 (Λcos paper §IV); no with $`\Omega_m`$ fitted to the same BAO distances | yes if $`\Omega_m`$ is held too low; no if it is fitted |
| Apparent $`w_0`$ from CPL fit at $`s_0 = 0.171`$, $`\Omega_m`$ held at 0.315 | $`\approx -1.02`$, or $`-1.06`$ with $`H_0 r_d`$ fitted | -1 if $`\Omega_m`$ matches; the same $`-1.02`$ and $`-1.06`$ for flat ΛCDM with the same $`\alpha`$ |
| Apparent $`w_a`$ from CPL fit at $`s_0 = 0.171`$, $`\Omega_m`$ held at 0.315 | $`\approx +0.25`$ | 0 if $`\Omega_m`$ matches; $`\approx +0.25`$ for flat ΛCDM with the same $`\alpha`$ |
| $`\Delta\chi^2`$ vs ΛCDM (SN+BAO) | +0.32 | 0 |

The apparent phantom crossing is demonstrated for CPL, BA, and JBP fitted to the non-phantom $`H(z)`$ with $`\Omega_m`$ held at 0.315; the three-parameter polynomial does not produce it (Λcos paper Table II), and with $`\Omega_m`$ fitted to the same BAO distances none of them does. With CMB priors added too, the result depends on which density the CMB is taken to measure ([Dark Energy](../../../../cosmos/files/dark-energy.md#comparison-with-desis-fit) §IV). At $`s_0 = 0.171`$ and $`\Omega_\Lambda = 0.685`$ with $`\Omega_m`$ held, the induced distortion is modest and of opposite sign to DESI's posterior means ($`w_0 \approx -0.75`$, $`w_a \approx -0.86`$). With the input's $`\Omega_\Lambda`$ fitted to the data the sign can turn round. The principal negative result is that the crossing goes away when $`\Omega_m`$ is fitted, as DESI fits it. What is shown is what a mismatched density does to these three templates; it does not explain DESI's crossing.

### F. Null channels (topology-fixed)

| Quantity | MIT | ΛCDM |
|---|---|---|
| Λ(z) variation with redshift | 0 | 0 |
| Lensing mass / clustering mass (hidden DM component) | 1 | 1 with particulate DM |
| Time variation of $`\alpha`$ | 0 | 0 |

### G. CMB–galaxy lensing cross-checks  *(from cosmos papers)*

| Quantity | MIT | ΛCDM |
|---|---|---|
| CMB $`\ell_\text{cut}`$ | $`\approx 24`$ on the coupling route's $`R`$ with $`\alpha`$ read at $`q^2 = 0`$, under the frozen shell rule, and near 190 with $`\alpha`$ read at the $`Z`$ mass (Molien gap; the $`\approx 28`$ of the measured-$`\Lambda`$ back-read is circular) | no cutoff |

*$`C_2/C_3`$ is not forecast: its value waits on the full projection (transfer functions, primordial weighting, observer position; [CMB Anomalies](../../../../cosmos/files/cmb-anomalies.md) §IV). Parity ($`R_{TT}`$) and the $`\ell = 2/3`$ alignment are dropped here, for different reasons. Chirality shuts only the orientation-reversing grading route to parity; parity itself stays open to this topology through the eigenmode covariance, and is not forecast here. For a Gaussian source carried to the sky by a map that preserves the observer's $`A_5`$, the alignment is not this topology's to supply, by the quotient's $`A_5`$ isotropy rather than by its chirality; a non-Gaussian source, or a map that breaks the observer's $`A_5`$, is not covered (see [CMB Anomalies](../../../../cosmos/files/cmb-anomalies.md) §III).*

### H. Clock-setting logic

The prediction set is richly cross-constrained in principle. One fit parameter ($`s_0`$) forecasts $`H(z)`$, $`f\sigma_8(z)`$, $`a_0(z)`$, and, for a held $`\Omega_m`$, the template bias signature simultaneously. These channels are partially correlated: $`H(z)`$, the distances, the template reconstruction, the growth trajectory (under the closure above), and $`a_0(z)`$ are all transformations of the same background relation. So one $`s_0`$ is cross-constrained rather than independently over-determined. Agreement across them tests the consistency of the shared phase-clock relation; disagreement falsifies at least one of its downstream mappings. Either way the clock is set empirically without the postulate-level derivation of $`t_\text{now}`$ having closed.

**Current tension.** Pantheon+ alone accommodates $`s_0 \sim 0.39`$; joint SN+BAO constrains $`s_0 < 0.171`$ (95% CL, $`\Omega_\Lambda`$ held at 0.685). The BAO data are pulling the clock toward zero. The BAO of the full Euclid DR1, due mid 2027, will either confirm the tighter constraint (in which case the model's observable departures from ΛCDM become marginal at that precision and the discriminating test moves to DR2/next-generation) or open room for larger $`s_0`$ (in which case the full prediction ledger remains live). Either outcome is informative. The DR1-Foundation release of November 2026 does not settle this: it ships no cosmology-derived products.

This remains pre-registration at the deepest level: **predict the time, then look**. The Λcos paper has placed the first joint supernova and BAO constraint on the budget phase parameter.

### Status of the two open computations

1. **Closed (Λcos paper §VI.C).** Numerical integration of the linear-growth equation with Model D+Λ $`H(z)`$, compared to DESI DR1 ShapeFit+BAO at six tracer effective redshifts (BGS, LRG1-3, ELG2, QSO; $`z \in [0.30, 1.49]`$). The full $`f\sigma_{s8}(z)`$ trajectory at the SN+BAO posterior median gives $`\chi^2_\text{RSD} = 4.67`$ (vs 4.64 for ΛCDM); at the 95% UL, $`\chi^2_\text{RSD} = 4.85`$. Each holds $`\sigma_8 = 0.81`$ today; with the amplitude set by the CMB the growth data can bind (§XI.C). The $`\Omega_m(z)`$ diagnostic shows a 2.5% split at $`z = 2.3`$ at the upper limit, beyond the redshifts the growth data reach. The earlier leading-order $`f(0)`$ estimate (§XI.C, prior version) overstated the gap and has been replaced.
2. **Partially closed.** The joint SN+BAO MCMC in the Λcos paper computes $`D_M/r_d`$, $`D_H/r_d`$, $`D_V/r_d`$ at the seven DESI DR2 effective redshifts as part of its likelihood. Explicit Euclid-band forecasts of $`D_A(z)`$, $`D_L(z)`$, $`D_V(z)`$ at allowed parameter values remain to be tabulated for the prediction ledger.

---

*The budget balances. The clock keeps time. The waltz continues.*

---

| **[`<back`](/files/framework/files/working/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
