# A direct unconditional Cartan transport obstruction on the literal \(41^n\) tower

**Companion to BGS-TRACE-1890.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to prospective TRACE-1890.** This section uses the actual protected fixed-time stationary-phase trace and the literal \(\tau=10^{-80}\). It gives unconditional lower bounds for the actual unweighted one-body unfolded spectral transport and a specified Fourier component of every matching flux. It does NOT prove the divergent microscopic transport required by the conditional profile/flux theorem, or settle Sine₂. The large limsup uses the actual fixed reference phase of \(M_N\); if one rotates the whole reference artificially by a free \(N\)-dependent scalar, only the rotation-invariant tiny liminf below is asserted.

A simultaneous common rotation of both spectra multiplies the complex trace difference and flux harmonic by the same unit scalar, leaving their moduli and all transport estimates unchanged. This is different from independently rotating the bare reference; (4)–(5) concern the actual common phase alignment specified by the matrices.

Let \(N=41^n\), \(U=U_N\), \(M=M_N\), all spectra labelled, \(d_i\) their shortest unfolded absolute distances in a mass-preserving matching, and \(W_{1,N}=\inf N^{-1}\sum_i d_i\). For any such matching define signed arc flux \(J_N=-F_N+c\) as in the main profile note. Distributional integration by parts on the period \(N\) yields the EXACT first harmonic
\[
  \frac1N\int_0^N e^{2\pi it/N}J_N(t)\,dt
      =\frac{\operatorname{Tr}U-\operatorname{Tr}M}{2\pi i},\qquad
  W_{1,N}\ge\frac{|\operatorname{Tr}U-\operatorname{Tr}M|}{2\pi}.    \tag{1}
\]
Indeed \(J_N'=\sum_{y\in M}\delta_y-\sum_{x\in U}\delta_x\); test against the character and use \(|J_N|\) bounded by the unsigned number of crossing arcs, whose mean is precisely the matching cost. This is equivalent to the Lipschitz first-harmonic estimate and valid regardless of seam choices, degeneracies and matching permutations.

## 1. Literal protected phase, no normality assumption on \(\pi\)

Use the fixed-time theorem in mathematics/spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md, Theorem 5.1 and §6.1 (the protected input also used in TRACE-510 and the audited native Abel/Blaschke theorem). Write \(v=\pi\tau/125\) and
\[
 A=(4+39212v)^{-1/2}-(4+39188v)^{-1/2}<0,\qquad
 B=(4-48612v)^{-1/2}+(4-49788v)^{-1/2}>1 .
\]
The exact bare \(\operatorname{Tr}M=\zeta_N e^{-i\pi N/2}\) has modulus one. Since \(41^n\equiv1\bmod4\), (5.3) in that theorem gives
\[
 \frac{\operatorname{Tr}U}{\operatorname{Tr}M}
 = B e^{-i(11/10)\tau\,41^n}
     + iA e^{i(9/10)\tau\,41^n}+O(N^{-1}).                    \tag{2}
\]
The independent-of-\(N\) error constant is at fixed \(\tau\); it is not asserted small at a specified finite dimension. The same source proves \(|A|\le3v/2\) and \(B-|A|\ge1+(12297\pi/250)\tau\). Thus by (1)
\[
 \liminf_n W_{1,N}\ge (12297/500)\tau .                       \tag{3}
\]
This particular bound also holds if one freely rotates the whole bare spectrum at each \(N\), by the modulus gap.

Set \(\alpha=11\tau/(20\pi)\), an irrational real. For every integer base \(q\ge2\) and irrational \(\alpha\),
\[
 \limsup_n \|q^n\alpha\|_{\mathbb R/\mathbb Z}\ \ge\ 1/(q+1).
\]
Otherwise for all large \(n\), writing nearest integers \(k_n\), errors \(\epsilon_n=q^n\alpha-k_n\) all have \(|\epsilon_n|<1/(q+1)\), whence the integer \(k_{n+1}-qk_n=q\epsilon_n-\epsilon_{n+1}\) has absolute value \(<1\) and equals zero. The errors would then grow exactly by \(q\) while remaining bounded, forcing them identically zero, contrary to irrationality. This argument uses neither normality of any digits nor equidistribution of geometric dimension phases.

For \(B\ge1\), \(|B e^{-2\pi i x}-1|^2=(B-1)^2+4B\sin^2(\pi x)\ge4\sin^2(\pi x)\). Subtract \(|A|\) and use (1)–(2) with \(q=41\). We obtain the much larger unconditional limsup
\[
 \boxed{\quad \limsup_{n\to\infty}W_{1,N}
       \ge\frac{\sin(\pi/42)}{\pi}-3\tau/500>.0237 .\quad}      \tag{4}
\]
The strict rational margin follows from \(\sin x\ge x-x^3/6\) for \(0<x<1\) and \(\pi<4\). It has a constant independent of the extremely small kick apart from the negligible subtraction, but its onset is not asserted uniform in the kick.

There is also a quantitatively bounded spacing on the **exponent** axis. We invoke only the published Zeilberger–Zudilin irrationality measure bound \(\mu(\pi)<7.11\), arXiv:1912.06345, theorem in the title (Moscow Journal of Combinatorics and Number Theory 9 (2020)). Rational nonzero rescaling and reciprocation preserve this upper exponent: a reduced rational \(p/q\) near the fixed reciprocal rescaling has transformed denominator \(O(q)\), and its approximation error changes by fixed multiplicative factors. Choosing any exponent strictly between 7.11 and \(36/5=7.2\) and absorbing constants, we get \(|\alpha-k/41^n|\ge41^{-7.2n}\) for all integers \(k\) and all sufficiently large \(n\) (unreduced approximants only improve the lower bound). If all indices \(j\) between \(n\) and \(\lceil 7.2n\rceil\) had distance to an integer \(\le1/43\), the same nearest-integer recurrence would give
\[
 |\alpha-k_n/41^n|\le(1/43)41^{-\lceil7.2n\rceil}<41^{-7.2n},
\]
a contradiction. Hence for all sufficiently large \(n\), there is an index \(n\le j\le\lceil7.2n\rceil\) such that at \(N=41^j\),
\[
 W_{1,N}>.0232 ,                                               \tag{5}
\]
by (1)–(2), \(\sin(\pi/43)/\pi-3\tau/500>.0232\), and the fixed-time error vanishing uniformly for \(j\ge n\). This is an existence of indices within proportional exponent blocks, not a positive-density assertion on those indices, and it does not identify a finite first valid \(n\).

## 2. Robustness for actual physical ports, not arbitrary spectrum substitution

The exact fixed-power plane-comb entrywise theorem (mathematics/fixed-map/fixed_power_plane_comb_flatness.md, direct proof dependency of TRACE-433/434) gives \(\max_{x,y}|U_{xy}|\le C/\sqrt N\) at the literal kick for all sufficiently large odd \(N\).

* For any diagonal unitary \(R_N\) editing at most \(k_N=o(\sqrt N)\) native position phases, \(|\operatorname{Tr}(R_NU)-\operatorname{Tr}U|\le2C k_N/\sqrt N=o(1)\), uniformly over all chosen sites and phases. Thus (3)–(5) remain valid with \(R_NU_N\) in place of \(U_N\), including every coordinate rank-one Clark pin or mixture. No per-pin asymptotic movement hypothesis is used.
* For a unitary \(R_N\) supported nontrivially on any coordinate subspace of rank \(k_N=o(N^{1/3})\), the same conclusion follows from \(|\operatorname{Tr}((R_N-I)U)|\le2\|P U P\|_1\le 2\sqrt{k_N}\|PUP\|_{\mathrm{HS}}\le2Ck_N^{3/2}/\sqrt N\).
* For a Haar unit-vector aperture \(e\), whether or not its phase \(a\in\mathbb T\) is chosen depending on \(e\), the trace difference for \((I+(a-1)ee^*)U\) is at most \(2|\langle e,Ue\rangle|\). The elementary complex-sphere moment formula yields
\[
 \mathbb E_e|\langle e,Ue\rangle|^2
       =\frac{N+|\operatorname{Tr}U|^2}{N(N+1)}=O(N^{-1})
\]
by (2). Therefore the trace robustness holds in probability uniformly over phases, and in expectation. Along the certified indices giving (5), the probability (in apertures) of infimum over all phases of unfolded \(W_1\) to \(M_N\) exceeding .023 tends to one. The corresponding expected transport lower limsup holds by the mean trace-error estimate. This conditional probing is auxiliary, not a statement for adversarial spectral-dependent ports. Such adversarial ports need not preserve the first harmonic.

For the literal coordinate opening \(A_e=P_{e^\perp}U|_{e^\perp}\), the exact trace identity \(\operatorname{Tr}A_e=\operatorname{Tr}U-\langle e,Ue\rangle\) shows this protected first-harmonic obstruction also survives in the actual opened exterior, comparing to the same coordinate opening of \(M\), since both returns are \(O(N^{-1/2})\). For the equivalent Clark boundary-field statement use the FULL exterior trace: since the bare coordinate aperture is noncyclic, include the fixed unitary spectator counting measure in addition to the active Poisson density (as in the noncyclic reducing decomposition of TRACE-1877). The first Fourier coefficient of this full unfolded field, multiplied by \(N\) with the matching orientation, is \(\operatorname{Tr}A_e\) and its difference from the bare opening is the protected trace difference from (2) up to \(o(1)\); dropping spectator labels would be incorrect. A fixed first harmonic is not inside the canonical high-frequency filter, so this statement does not estimate its tail.

**Limit of what this advances.** The direct flux harmonic and transport lower bounds (3)–(5) are unconditional and use actual fixed-coupling data. They are much weaker than the conditional full anti-concentration and long-arc-crossing divergence in the main profile theorem. A rare set of very long transports can carry a nonzero first harmonic without forcing every typical point to have diverging crossing multiplicity. There is no claim of an unconditional lower bound on the truncated transport mean at any fixed microscopic cutoff, of W₁ divergence, or of convergence of any local level statistic. The additional sparse dimensions come from an expanding recurrence for an explicit protected action, not an assumed distribution of \(\pi\)'s digits.
