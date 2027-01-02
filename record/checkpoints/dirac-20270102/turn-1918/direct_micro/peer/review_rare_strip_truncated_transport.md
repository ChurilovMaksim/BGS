# Independent critical rare-strip audit at the original resonance width

Source SHA256 6afbd3cdb2c3c230dc517a2c1f5c4c4474c3a8f2607bc8a15fe660b32aa3e22d.
**PASS, with a precise input-citation correction** below. Relative to turn-1627
§1 quantitative native aperture QE, turn-1854 mixed-interval auxiliary proof,
native finite-cutoff positive-power recurrence, thin margin, short marked trace
and the circle's weak Hilbert transform. No assumption on local count
integrability beyond the exact angular mean, and no assertion of stationarity.

* In the rectangular HS calculation, for small selector \(E\) and large
  selector \(M\), \(\|MDE\|_{HS}^2=\operatorname{Tr}(E D M D)\).
  Replacing \(E\) by a positive majorant \(F\) then \(M\) by \(S\) increases
  the trace since \(D M D,D F D\ge0\). The majorant for \(M\) is around the
  translated small-bin center: any of the stated centers differs from the large
  window by \(O(R/N)\ll a^K\). Even when \(\ell\ll1\), the mean rank of \(E\)
  is exactly \(\ell\), and \(\sup|\alpha|\le C\ell/N\),
  \(\sup|\alpha_q-\alpha_0|\le C(\ell/N)^2|q|\).
  None of the auxiliary frequency tails sums \(\ell^1(\alpha)\) without the
  \(1/N\) gain. The signed two-separated-cluster scalar is
  \(O(a^{2+\eta_0})+O(a^3)\) by the **finite** positive recurrence estimate
  \(\sum_{1\le|d|\le D}|r_d-a^2|=O(a^{1+\eta_0})\), then squared; the
  collision term costs \(O(a^{K-A+2})\) before the common \(\ell\).
  Selecting \(K>A+2+2\eta_0\) gives the claimed strict gain. All short
  Egorov, coefficient and margin errors can beat any fixed power of \(a\).
  The moving-origin transform shifts opposite angle but not the separation
  domain. For \(P-K_T\) the *larger* width enters its op estimate
  \(O(TR/N)\), the *smaller* exact average count \(\ell\) enters its HS
  consequence. The relative QE bound used for \(K_T-aI\) is genuinely
  quantitative, not merely a historical \(o(a)\).

* Explicit citation correction: §4's “(6) of 8860468f” does not exist in those
  exact bytes. The stronger estimate actually follows from turn-1627
  native_physical_aperture_relative_QE_and_crossing_velocity_law.md §1,
  namely \(\|K_T-aI\|_{2,N}/a\le
  C\sqrt{\eta/a}+C\sqrt{(1+\log\log N)/(aT)}+O(N^{-\epsilon}/a)\)
  with \(\eta=(\log N)^{-10},T=c\log N\). These errors beat every fixed
  power of the inverse iterated log \(a\). Equation (4) and the displayed
  derivation in **cc3466d5 §2**, with the above rate and angular discrepancy
  \(O(1/\log N)\), then give \(\mathbb E|\lambda-1|\) smaller than every
  fixed power of \(a\); for the actual norm add \(O((Na^2 c_g)^{-1/2})\).
  This verifies the intended claim at the exact source even before any edit.
  The centering square in an infinite classical recurrence sum must always
  be the true classical mean; for the finite physical cutoff its difference
  is negligible as in my two earlier reports.

* One square-root coupling on \(M\), then disintegration of the missing
  coordinates, is essential. Positive operator functional calculus gives
  \((\sqrt S-I)^2\le(S-I)^2\) including zero eigenvalues. Taking the trace
  against any smaller spectral coordinate selector yields exactly the expected
  squared coupling discrepancy bounded by the rectangular HS norm, not the
  larger-window trace norm. A separate optimal coupling at each bin would not
  add up to a coupled cot transform. Conditional Cauchy–Schwarz then costs
  \(C\ell a^{\eta'}\) in absolute mark discrepancy after origin average.

* A real threshold at a *fixed* offset \(u\) has pole event of probability
  at most \(2\delta\), even at multiple phases, by exact count expectation.
  After clipping at \(a^{-1}\), this costs \(O(\delta/a)\). Outside it the two
  signs of each doubling annulus at distance \(L\) cost
  \(O(L a^{\eta'})/L\), yielding \(O(a^{\eta'}\log(R/\delta))=o(1)\).
  There is no estimate on the expectation of the *unclipped* full pole value.
  Far centered tails use Wick, not an absolute sum of \(1/x\).
  For \(w=u+i\epsilon\) the imaginary Poisson kernel is bounded by the stated
  integrable envelope, and (3) at width \(\epsilon\) gives \(O(a^{\eta'})\).
  The nonpositive sign defect is uniform in \(\epsilon\): for its surviving
  frequencies \(q\le d\le D\), replacing the oscillatory/damping *factor*
  by 1 costs \(O((1+|u|)D/N)\), with complete finite prefactors allowed.
  Positive transform frequencies then obey the real Hilbert weak bound.
  The integral of \(\min(1,Ca^\eta/t)\) up to \(a^{-1}\) is
  \(O(a^\eta(1+\log(1/a)))\). Restoring the real boundary on the good event
  costs \(O(\epsilon/\delta)\), because each radial \(\delta\)-bin has
  expected mark mass \(O(\delta)\) and squared-distance denominator.
  Exact trace normalization uses an \(o(a^M)\) complement, not bare \(o(1)\).
  Conditional product Gaussians for the reference are independent of the
  uniform origin; normalized cot has Cauchy tail by the positive-weight
  Cayley identity. Multiplication by the independent norm factor of mean one
  preserves the weak-\(L^1\) bound.

* Scope: uniform bounds for **individual** offsets in a compact set, not
  an expected supremum over real poles. An extension to much larger moving
  offsets must take a *single* larger Gaussian coupling window. Its absolute
  dyadic error should sum only up to \(R_0=a^{-B}\) around each requested
  offset, using the centered tail after \(R_0\); summing all the way up to a
  polylogarithmic window without control of \(a^{\eta'}\log\log N\) is not
  licensed. No rare-event conditional law can be inferred from this transfer
  unless the threshold/probe dependence is handled in its own argument.

Finite replay in peer/check_rare_strip.py checks singular root comparisons,
asymmetric positive trace majorization, real cot seam bounds, the integrated
weak-type cutoff and the simultaneous-pole adverse; see rare_strip_peer.json.
