# Explicit literal entropy/dimension deficits for every ergodic admissible joining

**Companion to BGS-TRACE-1889.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Separate numerical-analytic corollary, conditional on the independently audited relative-K and exact-dimension arguments. Retain the notation \(H=\log(3+2\sqrt2)\), \(\chi=h_\mu(L)\), \(\delta=H-\chi\), \(s_2=h_{\mu*\mu}(L)\), \(\delta_2=H-s_2\). The actual [collision-pressure result TRACE1307](native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md) proves \(D_2^{\rm coll}=-2\mathcal P_2/H\le2s_2/H\) by its Shannon/Rényi and two-sided Bowen estimate. It also proves \(0<\mathcal P_2+H<10^{-245}\). Thus
\[
  0<\delta_2<10^{-245}.
\]
This does not identify correlation dimension with pointwise dimension: it uses the one-sided inequality already established in TRACE1307. The actual [pressure-jet source, §5](physical_primitive_diagonal_phase_modulus_joint_20261208.md) gives
\[
 V_B=\frac{62677248488}{16000000}\frac{\pi^2}{2},\qquad
 \delta=\tfrac12 V_B\tau^2+e,\quad |e|\le
 0.24\,\frac{(10^{-61})^3}{1-10^{-61}}<2.5\,10^{-184}.
\]
For the last bound, the source supplies \(|p_\tau(t)-(1-t)H|<.06\) on the bidisk \(|t-1|\le1/4,\ |\tau|\le10^{-19}\). Cauchy in \(t\) bounds the analytic defect \(H+p_\tau'(1)\) by .24 on the coupling circle, and Cauchy in \(\tau\) yields the stated tail after its known quadratic coefficient. The physical entropy formula \(h_\mu=-p_\tau'(1)\) follows from the actual pressure-zero equilibrium.

At \(k=r=2\), the canonical joining's linear and physical pointwise dimensions therefore satisfy
\[
 \left| (6-\dim\Xi_{2,2})-\frac{4V_B}{H}\tau^2\right|<2\,10^{-183},
 \qquad
 \left| (6-\dim\nu_{2,2})-\frac{V_B}{H}\tau^2\right|<10^{-183}.
\]
Indeed the respective exact deficits are \((8\delta-2\delta_2)/H\) and \(2(\delta-\delta_2)/(H-\delta)\). Use \(H>1.7\), \(H-\delta>1.7\), \(\delta<10^{-155}\), \(0<\delta_2<10^{-245}\) and \(|e|<2.5\,10^{-184}\) to bound the omitted terms directly, including replacing \(H-\delta\) by \(H\) in the leading coefficient. In particular
\[
 6-\dim\nu_{2,2}\simeq 1.096654090267\cdot10^{-156},
 \quad 6-\dim\Xi_{2,2}\simeq 4.386616361068\cdot10^{-156}.
\]
The displayed rounded decimal values are only descriptive; the rigorous comparisons use the exact symbolic \(V_B/H\) and explicit error bounds above.

Every ergodic invariant balanced joining with the literal product marginals has dimension no greater than the canonical one in either coordinate system, by the entropy bound and same-equal-exponent dimension theorem (TRACE1889). Equality in either dimension is attained only by the canonical joining, by relative K uniqueness. In particular the physical measure dimension of *every* such ergodic joining is at most \(6-10^{-156}\) at literal \(\tau=10^{-80}\). The strict numerical margin uses \(V_B>19331\), \(H<1.8\), rather than numerical evaluation of a difference from six at finite precision. For nonergodic admissible joinings, disintegrate into ergodic components with the same product marginals; the bound then holds componentwise. This is a genuine positive dimension deficit for all such classical limit measures even when they are singular to the canonical law. It is not a finite \(N\) phase-space covering estimate or a bound on the Hausdorff dimension of their full support.
