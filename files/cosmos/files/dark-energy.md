<a id="top"></a>
| **[`<back`](/files/cosmos/)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# 👻 Dark Energy

<img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/The_Phantom_in_the_Machine.svg?raw=true" width="100%" alt="The Phantom in the Machine: decoding dark energy's apparent evolution as observer phase-shift on a static three-sphere">

DESI DR2 reports a 2.8–4.2σ preference for dynamical dark energy, with CPL fits favoring an apparent crossing of $`w = -1`$. In Mode Identity Theory the vacuum term does not evolve. What moves is the observer's phase, on a static geometric foundation. This page sets out the distance-redshift relation that follows and tests it on supernovae and baryon acoustic oscillations (BAO), where it is nearly indistinguishable from flat ΛCDM. The relation has one term of its own, and the sign of that term can be tested. Current supernovae and BAO lean toward the sign the relation excludes (§VI).

The cosmos is a finite, static three-sphere $`S^3`$. The standing wave $`\Psi = \cos(t/2)`$ on the temporal edge, with the Waltz clock $`dt/d\tau = S^{-1/2}`$, gives the non-vacuum part of the effective distance-redshift relation; the anchored vacuum term enters as its own object, so the whole is a phenomenological $`H(z)`$ rather than the geometric rate under that clock ([the stress-tensor bridge](../../framework/files/working/files/stress-tensor-bridge.md#vi-first-results-the-pinned-target)):

```math
\frac{H^2(z)}{H_0^2} = \frac{1-\Omega_\Lambda}{1-s_0^2}(1+z)^3 - \frac{(1-\Omega_\Lambda)s_0^2}{1-s_0^2}(1+z) + \Omega_\Lambda,
```

where $`\Omega_\Lambda = 0.685`$ is held fixed as the fiducial vacuum-fraction anchor, matching the ΛCDM/Planck-scale normalization rather than derived from topology here, and $`s_0 = \sin(t_{\text{now}}/2)`$ is the single phase parameter. Here $`\Omega_\Lambda`$ is the vacuum density fraction $`f_\Lambda \approx 0.685`$ in the conventional ΛCDM sense, distinct from the MIT hierarchy $`\Omega_\Lambda = (R_\Lambda/\ell_P)^2`$ used in the scaling-law and mass pages. Under the fixed fiducial-matter split, the diagnostic effective equation of state satisfies $`w_{\text{eff}}(z) > -1`$ for all $`z \geq 0`$ at any $`s_0 > 0`$, and equals $`-1`$ at $`s_0 = 0`$. The stronger, decomposition-independent statement is that the underlying $`H(z)`$ is fixed and introduces no independent phantom fluid; whether the residual reads as phantom depends on what is subtracted as matter (§III).

The standard two-parameter templates (CPL, BA and JBP), fitted to MIT's noise-free BAO distances, show a phantom crossing when the matter density is held at 0.315, the fiducial split's value. When the density is fitted to the same distances, none of them crosses (§IV). DESI fits the density, so the effect does not explain its signal. With the density held, at $`s_0 = 0.171`$ and $`\Omega_\Lambda = 0.685`$, CPL's departure from $`w_0 = -1`$ is a tenth to a quarter of DESI's, and $`w_a`$ has the opposite sign (+0.25 vs −0.86). For an input with $`\Omega_\Lambda`$ fitted to the data the sign can turn round (§IV).

Joint MCMC fits to Pantheon+ (1701 light curves of 1550 supernovae) and DESI DR2 BAO (13 data points) yield $`\Delta\chi^2 = +0.32`$ relative to flat ΛCDM at the same parameter count, with $`s_0 < 0.171`$ (95% CL) for $`\Omega_\Lambda`$ held at 0.685. With $`\Omega_\Lambda`$ free the limit loosens to $`s_0 < 0.35`$, or 0.42 with the supernovae above $`z = 0.01`$ (§V). The model predicts a $`(1+z)^1`$ term in $`H^2(z)`$, absent from the four canonical FLRW components: negative at any $`s_0 > 0`$, and zero in the ΛCDM limit $`s_0 = 0`$, which the data still allow. Fitted with either sign and $`\Omega_\Lambda`$ free, its coefficient comes out positive, at 2.1σ with the supernovae above $`z = 0.01`$ and at 3.6σ with the full Pantheon+ file. With CMB distance priors added the significance falls to between 0.3σ and 2.0σ, depending on the sample and on which density the CMB is taken to measure (§VI). Whether next-generation BAO surveys can detect the predicted term depends on the phase $`s_0`$, and Euclid's DR1 BAO is marginal for it (§VI).

**Pantheon+ & DESI DR2 BAO**

| Quantity | Value |
|---|---|
| $`\Delta\chi^2`$ vs ΛCDM (SN+BAO) | +0.32 (same $`k`$) |
| Phase parameter | $`s_0 < 0.171`$ (95% CL) at $`\Omega_\Lambda = 0.685`$; $`s_0 < 0.35`$ with $`\Omega_\Lambda`$ free (0.42 with the supernovae above $`z = 0.01`$) |
| Phantom crossing | none in $`H(z)`$; $`w_\text{eff}(z) > -1`$ for all $`z \geq 0`$ under the fiducial split for $`s_0 > 0`$ (proven), and $`w_\text{eff} = -1`$ at $`s_0 = 0`$ |
| $`(1+z)^1`$ term in $`H^2(z)`$ | predicted negative for $`s_0 > 0`$; fitted with either sign and $`\Omega_\Lambda`$ free, positive at 2.1σ (supernovae above $`z = 0.01`$) and 3.6σ (full file) |

## I. The Observational Landscape

The DESI DR2 results present the most precise baryon acoustic oscillation measurements to date, drawing from over 14 million galaxies and quasars across 11 billion years of cosmic history. When combined with CMB data and supernova compilations, the results indicate that dark energy's equation of state $`w`$ may not equal -1 as assumed in ΛCDM.

The emerging picture, in DESI's fits to BAO, the CMB and each of three supernova samples: present value $`w_0 \approx -0.84`$ to -0.67 (less negative than $`\Lambda`$), past behavior $`w < -1`$ at higher redshifts (phantom-like), and a "phantom crossing" through $`w = -1`$ near $`z \approx 0.4`$. Single-field models face fundamental difficulties crossing $`w = -1`$; proposed solutions require exotic field content. Cortês and Liddle flag the crossing location at the center of the observable window as a "[substantial and unsettling coincidence](https://arxiv.org/abs/2504.15336)." The [DESI extended analysis](https://doi.org/10.1103/w4c6-1r5j) finds consistent crossings near $`z \approx 0.5`$ in the BA, exponential and logarithmic forms as well as CPL, with JBP the exception, and consistent trends in its non-parametric methods.

It is known that the analysis itself can produce an apparent crossing, in two ways. Quintessence models, which never cross, can be fitted best by a CPL form that does ([Pantazis, Nesseris and Perivolaropoulos](https://doi.org/10.1103/PhysRevD.93.103503); [Shlivko and Steinhardt](https://doi.org/10.1016/j.physletb.2024.138826)). And a wrong matter density makes even a cosmological constant appear to evolve ([Sahni, Shafieloo and Starobinsky](https://doi.org/10.1103/PhysRevD.78.103502); [Lee](https://doi.org/10.1093/mnras/staf1890)). The crossings in §IV need the second effect.

MIT sharpens this question. The Möbius spectral problem has first positive eigenvalue $`2/R^2`$ under its stated geometric conditions. MIT reads this as $`\Lambda_\text{top}`$; the Gauss equation lifts it to $`6/R^2`$, and the imported de Sitter vacuum relation normalizes that to the reference $`\Lambda_\text{ref} = 3/R^2`$. The logarithmic slope $`d\ln C/d\Theta`$ vanishes exactly at the antinode, so $`\Lambda`$ is stationary to first order in the phase position. It is not invariant: the same one-step displacement that moves $`H_0`$ by 8.4% moves $`\Lambda`$ by $`-0.27\%`$, about thirty times less. That differential, not exact protection, is what makes the fixed-$`\Lambda`$ reading hold at the precision this paper works to. What varies is the observer's phase position on the standing wave. The question this paper answers: does a static $`\Lambda`$ viewed from a moving phase produce distances that standard templates misread as dynamical dark energy? An apparent crossing shows up when the matter density is held at the fiducial value, and not when it is fitted to the same distances (§IV).

## II. The Phase-Clock Distance-Redshift Relation

### The Static Baseline

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/de-redshift-phase-ratio.png?raw=true" width="80%" alt="Redshift as a ratio of phase positions: on the wave S = sin(t/2) the observer sits at s0 and light from z = 1 and z = 3 was emitted at s0/2 and s0/4, so 1 + z = s0/S; shown at the 95% bound s0 = 0.171, with an inset of the whole first half-lap"></p>

The cosmos is a finite, static three-sphere; what the data sees is a flat-FLRW cosmology, the spatial curvature a static boundary condition rather than a Friedmann term, so the apparent $`\Omega_K`$ is zero. That flat effective description is adopted, not derived: the projection that would carry the closed static sphere to flat effective slices is an open problem ([the stress-tensor bridge](../../framework/files/working/files/stress-tensor-bridge.md#vi-first-results-the-pinned-target)). Light would see closed, round slices instead if its carrier obeyed a linear, local wave law on the static domain, of order at most five, equivariant under the domain's transitive symmetry and with a real scalar principal symbol, and the effective metric metricized its cone with the domain's symmetry ([the propagation theorem](../../framework/files/working/files/propagation-theorem.md#v-bearing-on-the-bridge)); flat slices therefore need a carrier outside that class, a representative that gives up the symmetry on an open patch, or no such metricization. The sphere's curvature radius enters as the de Sitter scale $`R_\Lambda = \sqrt{3/\Lambda} \approx 5.38`$ Gpc, read back from the observed $`\Lambda`$ and so circular as a derivation. Two routes reach $`R`$ independently of that circle: the coupling ($`\alpha`$) route lands near 6.1 Gpc with $`\alpha`$ read at zero momentum transfer, and the particle mass spectrum gives an order-of-magnitude reading of about 10.5 to 20 Gpc, depending on the assigned pair read, between 1.7 and 3.2 times the coupling-route radius. Closing that gap is the open [R problem](../../framework/files/working/files/r-problem.md). The Möbius surface forces the wave to flip sign halfway around, giving the standing wave $`\Psi = \cos(t/2)`$ with a full phase period of $`4\pi`$ (a duration in Gyr requires the still-open phase-to-clock map). The quantity $`S = \sin(t/2)`$ is the realization amplitude of the model, the bounded fraction of the wave expressed as resolvable modes at phase $`t`$; turning it into a matter density or $`T_{\mu\nu}`$ is an open step. It starts at 0 and grows to 1.

Redshift is a ratio of phase positions:

```math
1 + z = \frac{s_0}{S}, \qquad s_0 = \sin(t_\text{now}/2)
```

This introduces exactly one new degree of freedom: the observer's current phase $`s_0 \in (0, 1)`$. The fiducial flat ΛCDM limit is recovered as $`s_0 \to 0`$, where $`S/s_0`$ reduces to a conventional scale factor. The mechanism behind the ratio, the phase sampling and its thermal corollary cooling, is laid out in [Redshift and Cooling](../../framework/files/working/files/redshift-and-cooling.md); this section is the distance relation it feeds.

### The Waltz Clock

Phase time $`t`$ and Hubble-clock time $`\tau`$, the time the distance fits use, are related by a clock rate; whether $`\tau`$ is also the proper time of observers' clocks is an open question ([Friedmann as Output](../../framework/files/working/files/friedmann-as-output.md)). From $`S = \sin(t/2)`$:

```math
\frac{1}{S}\frac{dS}{d\tau} = \frac{\cos(t/2)}{2\sin(t/2)} \cdot \frac{dt}{d\tau}
```

For a power-law clock $`dt/d\tau = S^n`$, the requirement that the non-vacuum sector reproduce the observed matter-era scaling $`H^2 \propto (1+z)^3`$ at high redshift selects $`n = -1/2`$:

```math
\frac{dt}{d\tau} = S^{-1/2}
```

This is the Waltz clock. At early times $`S \ll 1`$, the clock $`dt/d\tau \propto S^{-1/2}`$ makes $`H \propto S^{-3/2} \propto (1+z)^{3/2}`$, which squares to the familiar matter-density scaling. The exponent is a 3/2, the ratio of matter dilution to the Friedmann square root; identifying that with the face/edge stabilizer ratio of the icosahedral group native to $`S^3`$ ($`|2I| = 120`$) is a conjectured correspondence, not derived. Integer alternatives ($`n = 0, -1, +1`$) make $`H`$ scale as $`(1+z)^1`$, $`(1+z)^2`$, and $`(1+z)^0`$ respectively; all three are ruled out at $`\Delta\chi^2 \geq 239.2`$ against the joint Pantheon+ and DESI DR2 BAO dataset (Appendix A of the companion analysis).

### The Hubble Rate

With the Waltz clock, the exact non-vacuum kernel is:

```math
K(z;\, s_0) = \frac{(1+z)^3 - s_0^2\,(1+z)}{1 - s_0^2}
```

normalized so $`K(0;\, s_0) = 1`$. The cosmological constant, a vacuum energy density independent of the phase evolution, enters as a separate additive component:

```math
\frac{H^2(z)}{H_0^2} = (1 - \Omega_\Lambda)\,K(z;\, s_0) + \Omega_\Lambda
```

with $`\Omega_\Lambda = 0.685`$ held fixed as the fiducial vacuum-fraction anchor. The topology supplies the seed $`\lambda_1 = 2/R^2`$, lifted by the Gauss equation and normalized by the imported de Sitter vacuum relation to the reference $`\Lambda_\text{ref} = 3/R^2`$ (net $`\times 3/2`$: the 3 derived, the $`\tfrac{1}{2}`$ imported), which is dimensionful; the dimensionless fraction $`\Omega_\Lambda = \Lambda c^2/(3H_0^2) \approx 0.685`$ matches the fiducial ΛCDM/Planck-scale normalization and is not derived independently from the topology in this paper. Expanding:

```math
\frac{H^2(z)}{H_0^2} = \frac{1 - \Omega_\Lambda}{1 - s_0^2}(1+z)^3 - \frac{(1 - \Omega_\Lambda)\,s_0^2}{1 - s_0^2}(1+z) + \Omega_\Lambda
```

Defining $`\alpha \equiv (1-\Omega_\Lambda)/(1-s_0^2)`$ and $`\beta \equiv (1-\Omega_\Lambda)\,s_0^2/(1-s_0^2)`$, the expression reads $`H^2/H_0^2 = \alpha(1+z)^3 - \beta(1+z) + \Omega_\Lambda`$, with $`\alpha - \beta + \Omega_\Lambda = 1`$ enforcing $`E(0) = 1`$.

With $`\Omega_\Lambda = 0.685`$ held as the fiducial vacuum-fraction anchor, flat closure gives the matter fraction $`\Omega_m = 1 - \Omega_\Lambda = 0.315`$. The $`(1+z)^3`$ coefficient $`\alpha = \Omega_m/(1 - s_0^2)`$ is a dressed version; at any $`s_0`$, $`\alpha(1 - s_0^2) = \Omega_m = 0.315`$.

### The $`(1+z)^1`$ Term

The negative $`(1+z)^1`$ term is absent from the four canonical FLRW density components:

| Component | Redshift scaling |
|---|---|
| Radiation | $`(1+z)^4`$ |
| Matter | $`(1+z)^3`$ |
| Curvature | $`(1+z)^2`$ |
| Cosmological constant | $`(1+z)^0`$ |
| Phase-clock correction | $`(1+z)^1`$ |

Its coefficient $`-\beta = -(1-\Omega_\Lambda)\,s_0^2/(1-s_0^2)`$ is strictly negative for $`s_0 > 0`$ and vanishes in the ΛCDM limit. This term is the fingerprint of the bounded phase parameterization: the $`1 - S^2`$ factor in the non-vacuum kernel tends to unity at high $`z`$ and generates the correction at low $`z`$. It is the paper's primary falsifiable prediction.

The term has appeared in other work. A network of domain walls ($`w = -2/3`$) contributes it with a positive coefficient, which [An, Han and Zhang](https://doi.org/10.1103/2m4c-1zl5) have fitted to current data, and [Alam et al.](https://doi.org/10.1111/j.1365-2966.2004.08189.x) included it in a polynomial fitted to supernovae. A negative coefficient corresponds to walls of negative energy density ([Nemiroff, Joshi and Patla](https://doi.org/10.1088/1475-7516/2015/06/006)) and arises in an analogue model of freezing lakes ([Niehof et al.](https://doi.org/10.1103/cw4j-q9ch)). The term has also been proposed from a symmetry in conformal time. [Ibison](https://doi.org/10.1063/1.3663718) argued that if the Friedmann equation is at root symmetric under inverting a transformed scale factor, the term should generally be present. [Vázquez et al.](https://doi.org/10.1088/1475-7516/2018/07/062) showed that with matter present the symmetry $`a \to a_\ast^2/a`$, with $`a_\ast`$ a constant, requires it with the positive coefficient $`\Omega_m/a_\ast^2`$, and ties radiation to $`\Lambda`$ as well. Their fit imposes neither condition and finds $`-0.034 \pm 0.075`$, consistent with zero. Other fits that allow either sign include [Zhang et al.](https://doi.org/10.1140/epjc/s10052-015-3531-5) and [Fontanet et al.](https://arxiv.org/abs/2610.36002). Here the sign comes from the clock: $`S`$ is a sine, and that makes the coefficient negative at every $`s_0 > 0`$.

## III. $`w_\text{eff}(z) > -1`$ at All Redshifts (Fiducial Split)

<p align="center"><img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/de-two-splits.png?raw=true" width="65%" alt="One H(z) read two ways at s0 = 0.171: subtracting the fiducial matter term leaves w_eff above -1 and rising, subtracting the dressed matter term leaves it below -1"></p>

To define a diagnostic effective dark energy equation of state, we adopt the fiducial-matter split: deviations from the fiducial matter scaling are assigned to the effective dark-energy sector, using $`\Omega_m = 1 - \Omega_\Lambda = 0.315`$ (the fiducial matter fraction, independent of $`s_0`$).

The effective dark energy density is:

```math
X(z) = E^2(z) - \Omega_m(1+z)^3 = \frac{\Omega_m\,s_0^2}{1 - s_0^2}\bigl[(1+z)^3 - (1+z)\bigr] + \Omega_\Lambda
```

For an effective fluid with density $`X(z)`$ obeying $`d\rho/dz = 3\rho(1+w)/(1+z)`$, the equation of state is:

```math
w_\text{eff}(z) = -1 + \frac{(1+z)}{3X}\frac{dX}{dz}
```

Computing the derivative:

```math
\frac{dX}{dz} = \frac{\Omega_m\,s_0^2}{1 - s_0^2}\bigl[3(1+z)^2 - 1\bigr]
```

The correction to $`w = -1`$ is therefore:

```math
w_\text{eff}(z) + 1 = \frac{\Omega_m\,s_0^2\,(1+z)\bigl[3(1+z)^2 - 1\bigr]}{3(1 - s_0^2)\bigl[\frac{\Omega_m\,s_0^2}{1 - s_0^2}\bigl((1+z)^3 - (1+z)\bigr) + \Omega_\Lambda\bigr]}
```

For $`z \geq 0`$ and $`s_0 \in (0, 1)`$:

- **Numerator:** $`3(1+z)^2 - 1 \geq 2`$ (equality at $`z = 0`$). Strictly positive.
- **Denominator:** $`(1+z)^3 - (1+z) = (1+z)(z)(2+z) \geq 0`$ for $`z \geq 0`$, and the additive $`\Omega_\Lambda > 0`$ ensures $`X(z)`$ is strictly positive at every $`z`$. The denominator is strictly positive at every redshift.

Therefore:

```math
w_\text{eff}(z) > -1
```

for the fiducial-matter diagnostic split, for all $`z \geq 0`$, $`s_0 \in (0, 1)`$.

At $`s_0 = 0`$, $`w_\text{eff} = -1`$ everywhere (the fiducial flat ΛCDM limit). For $`s_0 > 0`$, the correction is positive and begins at order $`s_0^2`$.

Whether you see phantom behavior depends on what you subtract as "matter." The dressed split (subtracting $`\alpha(1+z)^3`$) assigns the correction to the matter sector and yields $`w_\text{eff} < -1`$ wherever its residual, $`\Omega_\Lambda - \beta(1+z)`$, is positive: out to $`z \approx 71`$ at $`s_0 = 0.171`$. Both are valid decompositions of the same distance-redshift relation; neither changes the physical distances or the Hubble rate. This paper adopts the fiducial split because it holds the matter fraction fixed as $`s_0`$ varies, making the diagnostic equation of state a function of the single new parameter alone. The same $`H(z)`$ is diagnosed as phantom or non-phantom depending on the subtraction, and the templates of §IV follow suit: what they report depends on the matter density they are given.

<a id="iv-template-bias-demonstration"></a>

## IV. Templates and the Matter Density

### Method

To see how standard $`w(z)`$ parameterizations read phase-clock distances, we generate noise-free BAO observables (comoving distance $`D_M`$, Hubble distance $`D_H`$, and volume-averaged distance $`D_V`$, all scaled by the sound horizon $`r_d`$) from the MIT $`H(z)`$ at the seven DESI DR2 effective redshifts ($`z = 0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330`$), using $`H_0 = 67.4`$ km/s/Mpc and $`r_d = 147.1`$ Mpc. We fit them with DESI's released covariance, holding $`H_0 r_d`$ at its input value, in two ways: with $`\Omega_m = 0.315`$ held fixed, the fiducial split's value, and with $`\Omega_m`$ fitted. As a control we fit distances from flat ΛCDM with the same $`(1+z)^3`$ coefficient $`\alpha`$, in which dark energy is constant.

The four parameterizations are CPL, Barboza-Alcaniz (BA), Jassal-Bagla-Padmanabhan (JBP), and a three-parameter polynomial in $`(1-a)`$. The first three are standard forms, all used in the DESI extended analysis. The mock exercise uses $`s_0 = 0.389`$ to maximize visibility of the effect; this is the Pantheon+-only value, above the joint SN+BAO constraint $`s_0 < 0.171`$ (§V), so the figure illustrates the effect beyond that bound. The scan below follows the effect down into the data-allowed range.

### Results

The input satisfies $`w_\text{eff} > -1`$ everywhere in the fiducial split (§III). With the density held at the fiducial value, all three two-parameter templates cross $`w = -1`$. With the density fitted, none does:

| Parameterization | $`\Omega_m`$ | Best-fit parameters | $`\chi^2`$ | Crosses $`w = -1`$? |
|---|---|---|---|---|
| CPL: $`w_0 + w_a(1-a)`$ | 0.315 (held) | $`w_0 = -1.046`$, $`w_a = 0.937`$ | 1.31 | Yes, at $`z = 0.05`$ |
| BA: $`w_0 + w_a\frac{1-a}{a^2+(1-a)^2}`$ | 0.315 (held) | $`w_0 = -1.010`$, $`w_a = 0.455`$ | 1.54 | Yes, at $`z = 0.02`$ |
| JBP: $`w_0 + w_a\,a(1-a)`$ | 0.315 (held) | $`w_0 = -1.182`$, $`w_a = 2.323`$ | 7.73 | Yes, at $`z = 0.09`$ |
| Polynomial: $`w_0 + w_1(1-a) + w_2(1-a)^2`$ | 0.315 (held) | $`w_0 = -0.918`$, $`w_1 = -0.214`$, $`w_2 = 1.740`$ | 0.004 | No |
| CPL | 0.370 (fitted) | $`w_0 = -1.027`$, $`w_a = -0.044`$ | < 0.001 | No |
| BA | 0.370 (fitted) | $`w_0 = -1.028`$, $`w_a = -0.021`$ | < 0.001 | No |
| JBP | 0.370 (fitted) | $`w_0 = -1.024`$, $`w_a = -0.067`$ | < 0.001 | No |

<img src="https://github.com/dmobius3/mode-identity-theory/blob/main/files/assets/de-template-bias.png?raw=true" width="100%" alt="Dark-energy equation of state w(z) at the demonstration phase s0 = 0.389, in two panels. Left, matter density held at 0.315: the framework's curve stays above the phantom divide w = -1 at every z, the CPL, BA and JBP templates dip below -1 near z = 0, and the three-parameter polynomial does not. Right, matter density fitted: the three templates stay just below -1 at every z, close to the dressed split, and none crosses.">

*Templates fitted to one set of phase-clock distances, at the demonstration phase $`s_0 = 0.389`$. Left: with $`\Omega_m`$ held at 0.315, CPL, BA and JBP dip below $`-1`$ near $`z = 0`$, while the framework's relation in the fiducial split (solid) and the three-parameter polynomial stay above it. Right: with $`\Omega_m`$ fitted, the three templates stay just below $`-1`$, on the side of the dressed split (solid), and none crosses.*

**What makes the crossing.** Two things together. The density is held at 0.315 while the input's $`(1+z)^3`$ coefficient is $`\alpha = 0.371`$, so $`w`$ has to carry the difference. And the best fits of these two-parameter templates dip below $`-1`$ at low redshift to carry it. Removing either one removes the crossing: fitting the density does, and so does the polynomial's third parameter. The crossing is preferred, not forced: with $`w_0`$ held at $`-1`$, which removes it, $`\chi^2`$ rises by less than 1 at $`s_0 = 0.171`$ (0.07 to 0.25 here, 0.24 to 0.72 with $`H_0 r_d`$ fitted too). All three crossings in the table also lie below $`z = 0.295`$, the lowest BAO redshift.

**How much of it is the phase clock.** At the data's limit, $`s_0 = 0.171`$, the smaller part. Flat ΛCDM with the same $`\alpha`$ and no $`(1+z)^1`$ term crosses in all three templates as well, and gives 79% of the clock's dip below $`-1`$ for CPL, 58% for BA and 92% for JBP. At the demonstration phase the term matters more: it supplies most of CPL's dip, and BA crosses only with it.

**With $`H_0 r_d`$ fitted too.** The same pattern holds at every phase in the scan below: with the density held all three templates cross, now between $`z = 0.22`$ and 0.38, and with it fitted none does. The dips are deeper ($`w_0 = -1.061`$ for CPL at $`s_0 = 0.171`$), and more of each comes from the density: flat ΛCDM with the same $`\alpha`$ gives 91% to 99% of them at $`s_0 = 0.171`$, and crosses in all three templates at both phases. The crossing is an example of the known density effect of §I, and not a signature of the clock.

### Threshold Scan

To follow the effect into the data-allowed range, we repeat the CPL fit across $`s_0 \in [0.01, 0.40]`$, both ways:

| $`s_0`$ | $`w_0`$, density held | $`w_a`$, density held | $`\Omega_m`$, fitted | $`w_0`$, density fitted | $`w_a`$, density fitted |
|---|---|---|---|---|---|
| 0.01 | -1.00008 | +0.001 | 0.315 | -1.00001 | -0.00002 |
| 0.06 | -1.003 | +0.032 | 0.316 | -1.0005 | -0.001 |
| 0.17 | -1.021 | +0.245 | 0.324 | -1.004 | -0.006 |
| 0.39 | -1.046 | +0.940 | 0.370 | -1.027 | -0.044 |
| DESI DR2 (BAO+CMB+SN) | | | 0.319 | -0.75 | -0.86 |

With the density held, CPL, BA and JBP cross at every sampled $`s_0`$ from 0.01 to 0.40. With it fitted, they cross at none.

### Comparison with DESI's Fit

DESI fits the matter density. Fitted that way, the phase clock's BAO distances produce no crossing. DESI also adds the CMB and supernovae. Adding noise-free versions of both, made from the same phase-clock history, can change the result, depending on which density the CMB is taken to measure (§VI). If it is $`\alpha`$, there is still no crossing with supernovae and CMB priors both added; without the supernovae JBP crosses near $`z = 0.15`$, in DESI's direction but with $`w_0`$ only 0.009 above $`-1`$ at $`s_0 = 0.171`$. If it is $`\Omega_m`$, the fitted density at $`s_0 = 0.171`$ falls below $`\alpha`$ and all three templates cross again, the opposite way to DESI's. CPL then gives $`w_0 = -1.09`$ with supernovae and $`-1.31`$ without, the second farther from $`-1`$ than DESI's. At $`s_0 = 0.07`$, the limit in that case (§V), all three still cross and CPL gives $`-1.01`$ and $`-1.07`$. Without supernovae JBP has a second solution, with $`w_0`$ near $`+0.5`$, which fits better from about $`s_0 = 0.18`$ up, well past that limit.

With the density held at 0.315 and $`s_0 = 0.171`$, CPL differs from DESI DR2's posterior means for BAO, the CMB and the DES five-year supernovae ($`w_0 \approx -0.75`$, $`w_a \approx -0.86`$) in both amplitude ($`|w_0 + 1| = 0.02`$, or 0.06 with $`H_0 r_d`$ fitted, vs 0.25) and sign ($`w_a = +0.25`$ vs -0.86). The templates then have $`w`$ below $`-1`$ today and above it in the past, the reverse of DESI's. The direction depends on which side of the input's $`(1+z)^3`$ coefficient the held density falls. In a scan of held densities within 0.048 of that coefficient, with $`H_0 r_d`$ held or fitted, these templates cross in DESI's direction only when the density lies above it. The clock's coefficient is always above its own $`\Omega_m`$, so holding that $`\Omega_m`$ gives the reverse.

Holding 0.315 does not always. If the input's $`\Omega_\Lambda`$ is fitted to the supernovae and BAO instead of held at 0.685, its coefficient can fall below 0.315, and all three templates can then cross in DESI's direction. With $`H_0 r_d`$ fitted, CPL gives $`w_0 = -0.98`$ and $`w_a = -0.12`$ for the full file at $`s_0 = 0.171`$, and $`-0.93`$ and $`-0.31`$ for the supernovae above $`z = 0.01`$ at $`s_0 = 0.153`$. Flat ΛCDM with the same coefficient gives nearly the same numbers, and with the density fitted none of the three crosses. The template exercise shows what a mismatched density does to such fits. It does not explain DESI's signal.

## V. Observational Constraints

### Data

Joint fits use the Pantheon+ supernova compilation (1701 light curves of 1550 SNe Ia with full statistical and systematic covariance) and DESI DR2 BAO measurements (1 isotropic $`D_V/r_d`$ at $`z = 0.295`$ and 6 anisotropic $`D_M/r_d`$, $`D_H/r_d`$ pairs at $`z = 0.51`$–2.33, with DESI's released covariance). The total dataset comprises 1714 observables. Fits marked "above $`z = 0.01`$" use the standard cut of supernova cosmology, which drops 111 light curves; they also put the heliocentric redshift in the luminosity distance's prefactor, a change that moves the full file's $`\Delta\chi^2`$ from +0.32 to +0.29.

### Primary Fit: SN+BAO

MCMC sampling uses an affine-invariant ensemble sampler (32 walkers, 5000 steps, 1000 burn-in). Flat ΛCDM free parameters: $`\Omega_m`$, $`H_0 r_d`$, $`M_B`$ (the standardised peak brightness of Type Ia supernovae). MIT free parameters: $`s_0`$, $`H_0 r_d`$, $`M_B`$. Both models have three free parameters, with $`\Omega_\Lambda = 0.685`$ fixed in the MIT case.

| | Flat ΛCDM | MIT |
|---|---|---|
| Primary parameter (posterior median) | $`\Omega_m = 0.311`$ [0.303, 0.319] | $`s_0 = 0.067`$ [0.021, 0.130] |
| $`H_0 r_d`$ (km/s) | 10050 [9986, 10117] | 10005 [9970, 10037] |
| $`M_B`$ | -19.355 [-19.360, -19.351] | -19.353 [-19.357, -19.350] |
| $`\chi^2_\text{min}`$ | 1772.9 | 1773.2 |
| $`\chi^2_\text{SN}`$ / $`\chi^2_\text{BAO}`$ | 1760.5 / 12.4 | 1759.0 / 14.2 |

The phase-clock best-fit sits at $`s_0 = 0.001`$ (the numerical prior floor; the analytic ΛCDM limit is $`s_0 = 0`$). The 95th percentile gives:

```math
s_0 < 0.171 \quad (95\%\ \text{CL, flat prior})
```

$`\Delta\chi^2 = +0.32`$ at equal parameter count: no preference for either model. The two distance-redshift relations are indistinguishable at current precision.

### Robustness

**What the limit depends on.** The bound holds $`\Omega_\Lambda`$ at 0.685, which fixes $`\Omega_m`$, so what it mostly limits is the $`(1+z)^3`$ coefficient, $`\alpha < 0.325`$. With $`\Omega_\Lambda`$ free, $`s_0`$ and $`\Omega_\Lambda`$ trade against each other at nearly constant $`\alpha`$ and the limit loosens:

| $`\Omega_\Lambda`$ | Data | $`s_0`$ limit (95% CL, flat prior) |
|---|---|---|
| Held at 0.685 | Full Pantheon+ file, BAO | 0.171 |
| Held at 0.685 | Supernovae above $`z = 0.01`$, BAO | 0.153 |
| Free | Full Pantheon+ file, BAO | 0.35 |
| Free | Supernovae above $`z = 0.01`$, BAO | 0.42 |
| Free | Supernovae above $`z = 0.01`$, BAO, CMB distance priors | 0.40, or 0.07 with $`\Omega_m`$ in the shift parameter (§VI) |

The data's lean toward a positive $`(1+z)^1`$ coefficient (§VI) tightens the limits with $`\Omega_\Lambda`$ free: where the supernovae above $`z = 0.01`$ and BAO give 0.42, noise-free flat ΛCDM distances would give 0.58.

**Prior sensitivity.** The 95% upper limit ranges from 0.107 (log-flat prior) to 0.198 (flat in $`s_0^2`$). The constraint is prior-sensitive in detail but data-driven in character: all priors yield $`s_0 \ll 1`$.

**$`\Omega_\Lambda`$ sensitivity.** The qualitative fit conclusion, no preference over ΛCDM, is stable across $`\Omega_\Lambda = 0.68`$–0.715, with the best $`\Delta\chi^2`$ near $`\Omega_\Lambda = 0.69`$. The inferred $`s_0`$, however, is materially correlated with the fixed vacuum anchor: at $`\Omega_\Lambda = 0.715`$ the preferred deformation shifts to $`s_0 \simeq 0.277`$ and the model is mildly disfavored ($`\Delta\chi^2 = +2.32`$). The scan shows smooth dependence on $`\Omega_\Lambda`$, not independence.

**CMB distance priors.** Adding compressed Planck 2018 distance priors (summary constraints on the distance to the CMB, not the full Planck likelihood) and freeing $`\Omega_\Lambda`$ gives a four-parameter fit that reaches flat ΛCDM's $`\chi^2`$ and no lower: $`s_0`$ stays at its floor. Holding $`\Omega_\Lambda = 0.685`$ instead costs $`\Delta\chi^2 \approx +8`$ against flat ΛCDM in that setup, driven by the BAO sector. At the same parameter count non-flat ΛCDM fits better, through a small curvature: by $`\Delta\chi^2 = 5.1`$ with the priors derived in base ΛCDM ($`\Omega_k \approx 0.003`$, close to DESI DR2's DESI+CMB value), and by 1.0 with the priors derived in ΛCDM+$`\Omega_k`$. Compressed priors depend on the model they are derived in, so this is a conditional, background-level check, not a full CMB likelihood.

**Low-redshift supernovae.** The Pantheon+ compilation used here contains 111 light curves at $`z < 0.01`$, a range commonly excluded in supernova cosmology analyses because peculiar-velocity systematics dominate. Applying the same $`z > 0.01`$ cut leaves the result unchanged in character: with 1590 light curves the best fit remains at the ΛCDM limit ($`s_0 = 0.001`$), and compared on the same profile-likelihood estimator the cut tightens the 95% upper limit from $`s_0 < 0.162`$ to $`s_0 < 0.140`$. The very-low-redshift subset was therefore not driving the limit, though it does drive much of the preference for $`w > -1`$ (below). The model remains statistically indistinguishable from ΛCDM under the cut ($`\Delta\chi^2 = +1.85`$ at equal parameter count against flat ΛCDM, within the fixed-$`\Omega_\Lambda`$ sensitivity reported above), and a harsher $`z > 0.1`$ stress cut (960 light curves) gives the same picture ($`\Delta\chi^2 = +2.50`$, best fit again at the ΛCDM limit).

**Growth of structure.** There is no phase-clock perturbation theory yet, so growth can only be tested under an assumption: either all of the $`(1+z)^3`$ term is matter that clusters, or only $`\Omega_m`$ is. We use the standard GR linear-growth equation with the modified $`H(z)`$, DESI DR1's $`f\sigma_{s8}`$ at six tracer effective redshifts, and an amplitude set by the CMB at early times. If all of it clusters, growth hardly bears on the phase: with $`\Omega_\Lambda`$ free and the supernovae above $`z = 0.01`$, the limit moves from 0.42 to 0.44. If only $`\Omega_m`$ clusters, the limit falls to $`s_0 < 0.12`$. An earlier check held today's $`\sigma_8`$ at one value in both models and let only $`\Omega_m`$ cluster; it gave $`\Delta\chi^2_\text{RSD} < 0.3`$ up to $`s_0 = 0.171`$, because fixing the amplitude today hides most of the difference ([temporal-budget §XI.C](../../framework/files/working/files/temporal-budget.md)).

### Context: wCDM

A constant-<i>w</i> model (wCDM, 4 free parameters) fitted to the same SN+BAO dataset yields $`w = -0.854`$ [-0.89, -0.82] with $`\Delta\text{AIC} = -11.6`$ relative to ΛCDM. *The data favour some departure from $`w = -1`$, but do not require a phantom crossing.* Much of the preference comes from the 111 light curves at $`z \leq 0.01`$: without them $`w = -0.911`$ [-0.95, -0.87] and $`\Delta\text{AIC} = -2.6`$. The phase clock does not relieve this tension, because it points the other way. When the matter density is fitted, as it is here, phase-clock distances read as a constant $`w`$ slightly below $`-1`$ (-1.005 at $`s_0 = 0.171`$), while the data prefer $`w`$ above it. The same lean appears in the sign of the $`(1+z)^1`$ coefficient (§VI). Better data will show whether it is a statistical fluctuation, a systematic error or a hint of additional structure.

*Note added 2026-11-28; the fits above are unchanged.* The sixth version of the framework's paper ([Zenodo](https://doi.org/10.5281/zenodo.18729503), p. 15) registered a secondary prediction, "w(z) curvature", falsified if "Linear CPL preferred over cosine modulation" at $`\Delta\text{AIC} > 4`$. Its model, the standing wave's imprint crossing $`w_\text{eff} = -1`$ near $`z \approx 0.66`$ at a phase taken from the ΛCDM age (p. 10), is not carried by the phase clock fitted here. The printed test can still be bounded for the clock as it stands, by nesting on this page's SN+BAO data. CPL contains constant <i>w</i>, so $`\chi^2_\text{CPL} \le \chi^2_\text{wCDM}`$. wCDM's $`\Delta\text{AIC} = -11.0`$ against ΛCDM, with one more parameter, is $`\Delta\chi^2 = -13.0`$, and the clock sits at $`\Delta\chi^2 = +0.11`$ with ΛCDM's three parameters, so with CPL's two more parameters $`\text{AIC}_\text{CPL} - \text{AIC}_\text{clock} \le -13.0 - 0.11 + 4 \approx -9.1`$. The printed condition, CPL preferred by more than 4, is therefore met at face value. This bounds a CPL fit and is not one, and it does not score the sixth version's own model, which is not the clock. It is the tension the [claim ledger](../../framework/files/working/files/claim-ledger.md#null-results-recorded-failures-the-credibility-core) records as a disconfirmation.

*Note added 2026-12-20.* The companion analysis replaced its DESI DR2 BAO covariance, whose within-bin correlations matched no DESI source, with DESI's released likelihood and reran every fit ([Λcos v2.1.0](https://github.com/dmobius3/lambda-cos/releases/tag/v2.1.0), commit `41a7ed0`). The numbers on this page are the corrected ones. The joint fit's $`\Delta\chi^2`$ moved from +0.11 to +0.32 and the 95% bound from $`s_0 < 0.19`$ to $`s_0 < 0.171`$, with the best fit still on the ΛCDM floor. The CMB comparison now uses the sound horizon at last scattering and curvature in all of non-flat ΛCDM's distances, and with them non-flat ΛCDM fits better (above). On the corrected fits the 11-28 note's bound is $`-13.6 - 0.32 + 4 \approx -9.9`$, so its condition is still met.

## VI. Predictions and Falsification

### The $`(1+z)^1`$ Signature

The joint SN+BAO fit constrains $`|\beta| < 0.0095`$ at 95% CL (from $`s_0 < 0.171`$ with $`\Omega_m = 0.315`$). The predicted fractional contribution to $`H^2(z)`$ at $`z = 1`$ is:

```math
\frac{|\beta|(1+z)}{E^2(z)} < 0.6\% \quad (95\%\ \text{CL at}\ z = 1)
```

This is below the precision of current BAO measurements (DESI DR2: ~2–3% per bin in $`D_H/r_d`$) but potentially within reach of the next generation. Euclid spectroscopic BAO ($`z = 0.9`$–1.8, four redshift bins) is forecast at 1–2% per bin, marginal for detection; that measurement is a higher-level science product and arrives with the full DR1 release in mid 2027, not with the November 2026 DR1-Foundation release, which carries raw data, calibrated images, catalogues and spectra but no cosmology-derived products. The discriminating regime is DESI full-survey and Euclid DR2 at ~0.5% per bin. There, at $`s_0 \sim 0.15`$ with $`\Omega_m`$ held at $`1 - \Omega_\Lambda`$ and $`H_0 r_d`$ fixed, the phase-clock $`H(z)`$ departs from flat ΛCDM's by about 1.3σ to 1.8σ per bin across $`z = 0.9`$ to 1.8, mostly through the dressed $`(1+z)^3`$ coefficient; the $`(1+z)^1`$ term alone gives 0.26σ to 0.48σ. Combining bins can improve sensitivity, but the gain depends on their covariance. Refitting $`\Omega_m`$ absorbs most of the departure: 13 uncorrelated BAO values at 0.5% each, with $`H_0 r_d`$ profiled, separate $`s_0 = 0.15`$ from zero at 1.78σ with $`\Omega_m`$ fixed and at 0.11σ refitted ([temporal-budget §XI.A](../../framework/files/working/files/temporal-budget.md#ap-floor)).

A statistically significant detection of a negative $`(1+z)^1`$ component in $`H^2(z)`$ would constitute evidence for a non-standard contribution to the distance-redshift relation. A domain-wall fluid ($`w = -2/3`$) produces the same scaling, and at the level of the homogeneous background the two are algebraically degenerate: with flat closure and the vacuum fraction free, the clock's $`\alpha`$ and $`-\beta`$ map one to one onto a wall model's matter and wall densities, so expansion data separate them only by the coefficient's sign. The tie of $`-\beta(s_0)`$ to the clock is structural, and its nonpositive sign and admitted range constrain the correspondence without establishing a distinct physical origin. A significant positive coefficient would exclude the clock, and flat ΛCDM with it.

**The anisotropy ratio.** BAO's $`D_M/D_H`$, which needs neither $`H_0`$ nor $`r_d`$, departs with a sign of its own: in the flat effective description it lies above flat ΛCDM's at $`\Omega_m = 1 - \Omega_\Lambda`$ for every $`s_0 > 0`$, and a larger $`\Omega_m`$ raises it as well. Its signed floor is a fixed-$`\Omega_\Lambda`$ prediction (proved in [temporal-budget §XI.A](../../framework/files/working/files/temporal-budget.md#ap-floor)); with $`\Omega_\Lambda`$ free, current AP measurements have very little power to distinguish the two parameters. On DESI DR2's anisotropic measurements at the fiducial anchor the best $`s_0`$ is 0, and $`s_0 = 0.171`$ departs from zero by under 1σ, from a fit at fixed $`\Omega_\Lambda`$ in the same section.

### What Current Data Say About the Sign

Flat ΛCDM and the phase clock are both cases of $`E^2 = A(1+z)^3 + B(1+z) + C`$ with $`A + B + C = 1`$: flat ΛCDM has $`B = 0`$, and the clock has $`B \leq 0`$. The fits with CMB priors also include radiation, so there the three add up to $`1 - \Omega_r`$. Fitting $`B`$ with either sign tests both. Brackets give the range of $`B`$ within 1 of the lowest $`\chi^2`$, and the significance is nominal, the square root of the gain in $`\chi^2`$ over $`B = 0`$:

| Data | $`B`$ | $`C`$ | Significance |
|---|---|---|---|
| Supernovae above $`z = 0.01`$, BAO | +0.175 [0.091, 0.261] | 0.53 | 2.09σ, positive |
| Full Pantheon+ file, BAO | +0.306 [0.220, 0.393] | 0.40 | 3.63σ, positive |
| BAO alone | +0.152 [0.002, 0.311] | 0.55 | 1.01σ, positive |
| Supernovae above $`z = 0.01`$, BAO, CMB priors | +0.012 [-0.025, 0.051] | 0.68 | 0.33σ, positive |
| Full Pantheon+ file, BAO, CMB priors | +0.062 [0.023, 0.101] | 0.63 | 1.62σ, positive |
| BAO, CMB priors | -0.054 [-0.101, -0.006] | 0.76 | 1.11σ, negative |
| Supernovae above $`z = 0.01`$, BAO | +0.013 [0.005, 0.022] | 0.685 (held) | 1.55σ, positive |
| Full Pantheon+ file, BAO | +0.008 [-0.001, 0.016] | 0.685 (held) | 0.92σ, positive |

Supernovae and BAO lean toward the positive coefficient that the clock excludes. This is largely the known preference of these data for $`w > -1`$ in another form, and its size depends on the light curves at $`z \leq 0.01`$. [Fontanet et al.](https://arxiv.org/abs/2610.36002) found the lean independently: about 1.9σ with nearly the same data, and about 2.6σ and 3.1σ with two other supernova compilations. With CMB distance priors it falls to 0.33σ above $`z = 0.01`$ and 1.62σ on the full file, and BAO with those priors but no supernovae lean weakly the other way.

Two choices matter. The CMB rows take $`A`$, the coefficient of $`(1+z)^3`$, as the matter density that enters the CMB's shift parameter. Putting $`A + B`$ there instead, which is this page's $`\Omega_m`$ and was the companion code's choice through v2.1.0, gives a small positive coefficient, +0.003 to +0.004, at 1.98σ with the supernovae above $`z = 0.01`$, 1.82σ with the full file and 2.15σ without supernovae. Growth data lower the first row to 1.26σ and the second to 2.64σ if their amplitude comes from the CMB and all of the $`(1+z)^3`$ term clusters; with the amplitude free the first stays at 2.07σ.

These fits share data and cannot be combined. They leave the sign open, with the supernova and BAO distances leaning against the clock. The code and records behind these fits are in the companion repository's [`analysis/`](https://github.com/dmobius3/lambda-cos/tree/v2.3.0/analysis) folder ([Λcos v2.3.0](https://github.com/dmobius3/lambda-cos/releases/tag/v2.3.0), commit `7219663`). Its [`criteria_grid.json`](https://github.com/dmobius3/lambda-cos/blob/v2.3.0/analysis/records/criteria_grid.json) covers all 15 combinations of supernovae, BAO and CMB priors, and holds every significance in the 2026-12-23 note below.

### Falsification Criteria

Both criteria below are registered on Zenodo, as Rows V and III of the [Euclid card](https://doi.org/10.5281/zenodo.20563047). For Euclid's data they were set in advance. The DESI and Pantheon+ data used on this page were already public, so for those they are retrospective. Both read spectroscopic BAO, and Row III also reads photometric weak lensing and the CPL posterior. These are higher-level science products, delivered with the full Euclid DR1 release in mid 2027; ESA notes that release dates remain tentative:

| Observable | MIT prediction | Falsified if |
|---|---|---|
| **$`(1+z)^1`$ coefficient in $`H^2(z)`$** (primary) | Non-positive, magnitude tied to $`s_0`$; inferred from a fit that includes a free $`(1+z)^1`$ term alongside the standard FLRW components | Positive coefficient detected, or magnitude inconsistent with fitted $`s_0`$ |
| Diagnostic $`w_\text{eff}(z)`$ (derived consistency check) | $`> -1`$ under the fiducial split, any $`s_0 > 0`$ | Fiducial split gives $`w_\text{eff} < -1`$ at $`\geq 2\sigma`$ |

*Note added 2026-10-24; the criteria above are unchanged.* The [Euclid card](euclid-dr1.md#v-1z1-coefficient-in-h2z) registers the first row's falsifier with its threshold, a positive coefficient at $`\geq 2\sigma`$, and "detected" above is read at that threshold.

*Note added 2026-12-23; the criteria above are unchanged.* The criteria read Euclid's data, so nothing here scores them. This note records how they read on data already public. With $`\Omega_\Lambda`$ free, the closer match to the fit the first row describes, supernovae and BAO give a positive coefficient past 2σ on both samples: 2.09σ above $`z = 0.01`$ and 3.63σ on the full file. Either of two changes brings both samples below 2σ: holding $`\Omega_\Lambda`$ at 0.685, the fiducial split's value, or adding CMB priors. Making both changes does not, if the CMB measures $`A`$, the coefficient of $`(1+z)^3`$: BAO then gives 3.0σ to 3.5σ, with or without supernovae. Flat ΛCDM with its density fitted does as well there, so those fits count against a density of 0.315 or more and do not single out the $`(1+z)^1`$ term. Parts of the data also pass 2σ. The full file's supernovae without BAO give 2.09σ alone and 2.53σ with CMB priors if the CMB measures $`A`$, but they lean to the negative side at 2.26σ if it measures $`\Omega_m`$, and at 2.48σ alone with $`\Omega_\Lambda`$ held. BAO without supernovae gives 2.15σ with CMB priors if the CMB measures $`\Omega_m`$, and 2.03σ without them if $`\Omega_\Lambda`$ is held. In the two of these with $`\Omega_\Lambda`$ held, flat ΛCDM with its density fitted again does about as well. The second row's reading depends on what is subtracted as matter. Subtracting $`1 - \Omega_\Lambda`$, as §III writes the split, makes it the same test of sign wherever the residual is positive: supernovae and BAO alone do not meet it on either sample with $`\Omega_\Lambda`$ held, and with $`\Omega_\Lambda`$ free they meet it on both at $`z = 0`$, at 2.09σ and 3.63σ. If 0.315 is subtracted whatever density the fit prefers, meeting it takes a positive residual that falls with redshift. With supernovae and BAO alone the evidence that it falls stays below 2σ at every redshift in the data (1.98σ and 1.80σ at the highest, $`z = 2.33`$, where the residual itself is only 1.05σ and 1.80σ from zero) and passes 2σ beyond them. With CMB priors added it passes 2σ in some fits, among them flat ΛCDM's own. Passing on public data would have earned no credit, but a reading past the line still counts against the model, and it is recorded here as that.

### Connection to $`a_0(z)`$

The same phase-clock $`H(z)`$ determines the epoch-dependent acceleration scale. Because $`a_0`$ and $`H`$ are both edge modes on the 120-domain (the discrete phase grid native to $`S^3/2I`$, the quotient of the three-sphere by the binary icosahedral group $`2I`$ with $`|2I| = 120`$), their ratio, given one shared edge normalization, is fixed by Fibonacci wells: $`a_0/cH = 0.184`$. This ratio holds at every epoch, giving $`a_0(z) = a_0(0) \times H(z)/H_0`$. The two cornerstone papers embody the static universe from opposite sides: $`\Lambda`$ stays constant while $`a_0`$ evolves, both measured from the same standing wave.

---

The vacuum reference remains what the framework requires: a boundary condition seeded by the surface mode, not a field that evolves.

*What "evolves" is not Λ, but perspective.*

---

| **[`<back`](/files/cosmos/)** | **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
