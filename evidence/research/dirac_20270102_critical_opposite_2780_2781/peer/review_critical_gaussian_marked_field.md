# Independent scoped review: critical opposite Gaussian marks and gauge-free meromorphic field

Reviewed source SHA256 cc3466d5c2ec4d64317dffcc30b0d3ad2c20d576efb83df257c5673eacfe38a9,
with Grothendieck 3c474cef0bd51aa9bbb3f6750729ad2e92430aa2 turn-1854
Cross f65dfa0667c72beb374e94b86e1c5ee06dcffaf86278a33861c606ef0c9f5d08 and Wick
175fbe96d43d5b4ab252792323092f1e8a52ac2b729a454b7e7af8159a1ef8ff (exact bytes
separately fetched). **PASS**, relative to the stated actual relative-QE,
shrinking-aperture recurrence, short Egorov, thin-margin and discrepancy inputs.
I did not re-prove those earlier inputs or an unmarked microscopic point law.

* **Centered double compression.** Cross's zero-net word really equals
  \(\operatorname{Ad}(U)^q(CU^dCU^{-d})(U^{-e}CU^e C)\), no sign or reversal
  mismatch. Mesoscopic Schwartz cutoff is on \(d,e\), never on \(q\).
  The centered normalized symbols have absolute correlations \(O(J)\) up to
  \(H=c\log N\): the growing symbol norm costs \(\exp(O(D))\log^{O(1)}N\)
  and geometric mixing starts paying beyond \(O(D+\log\log N)\). A bounded mass
  positive spectral measure has each \(1/H\)-cell mass \(O(J/H)\) by the
  normalized Fejér peak. Cauchy on spectral projections dominates the total
  variation of the cross measure. Translated length-\(N\) squared Fourier sums
  are bounded after triangle by integration of
  \(C(1+N\,\mathrm{dist})^{-2}\) against the two absolute measures; its cell sum
  converges uniformly. This gives \(O(J/H)\), adequate at any fixed power of
  the inverse iterated log aperture. The remaining scalar term uses a *finite*
  \(d\) Green–Kubo cutoff, the exact square of a smooth periodized profile,
  and \(\sum_{d\ne0}\beta_d e^{-i\omega d}=-\beta_0\) uniformly when separated.
  Hard-P trace approximation after angular averaging costs \(O(\eta_N)\), not
  an unverified small raw operator norm. A sharp inner interval follows from
  positivity in either \(M\) factor of \(\operatorname{Tr}(M D M D)\) for
  Hermitian \(D\). This verifies the inherited (1) at \(s=a\) given its named
  earlier geometric hypotheses. Wick's proof instead interposes a wider-than-
  microscopic positive window of width \(b=a^K\); the \(|j|\le 2D_0+L\)
  sector bound \(O(b(D_0+L)a^2)\) really is \(o(a^4)\). In writing an infinite
  unweighted GK sum use the exact square of the *classical* area mean, not a
  merely close hard quantum trace fraction; with \(d,e\) truncated or
  \(\beta\)-weighted their negligible difference is harmless. Cross (8) uses the
  truncated version and is sufficient independently.
* **From relative QE to local identity.** On \(M\), \(U^t\) differs from its
  center phase by \(O_R(t/N)\), so passing \(P\) to \(K\) costs \(O_R(T/N)\)
  times the rank. The uniform-origin identity for \(M\) is exact even at
  multiplicities: \(\mathbb E M=(2R/N)I\). Thus
  \(\mathbb E\|M(K-aI)M\|_{HS}^2\le2R\operatorname{tr}_N(K-aI)^2\).
  The trace-norm step uses \(\mathbb E\mathrm{rank}\,M\), not a second count moment.
* **Gaussian normalization and coupling.** \(P^2=P\) is needed in
  \(\operatorname{Tr}(P E P)=\sum p_j q_j\); a soft aperture with \(C^2\ne C\)
  would have another normalization. Integration of \(q_j\) is exactly \(a c_g\).
  The global quadratic norm variance given \(\Theta\) is \(\operatorname{Tr}B^2
  \le\|g\|_\infty\operatorname{Tr}B\), valid without a lower spectral gap.
  Conditional local centered proper Gaussian is characterized by its covariance,
  including singular laws. Coupling \(S^{1/2}G\) with \(G\) first, extending
  by the conditional law of outside coordinates (finite-dimensional regular
  disintegration), recovers the *original* full covariance. The independent
  reference extension has the product law for every \(\Theta\). All
  normalizations use \(L_N=N a^2 c_g\); no unit variance has been silently
  assigned to an individual actual eigenvector. The pointwise square-root
  inequality and trace norm suffice with no conditioning estimate, and reciprocal
  norm concentration is used only in probability on \(\|\xi\|^2/L_N\ge1/2\).
* **Far tails and the limit.** For a moving unit-bin shift \(u\) with
  \(|2\pi u/N|\le\delta\), recenter \(\Theta\) by this exact angle and replace
  \(\omega\) by \(\omega-2\pi u/N\). It stays in a compact separated set.
  Hence (3) bounds all such unnormalized unit-bin expected masses by one
  constant. The remaining far bins use only total expected mass \(N\) and
  weight \(O(N^{-2})\); they do not need an opposite window when it approaches
  zero. In the truncated compact-domain comparison, compact off-real \(K\)
  has a positive distance to poles. The cot difference removes the \(1/x\)
  real tail uniformly even at \(|x|=N/2\): the two sine denominators are
  bounded below by \(c|x|/N\). Choose \(R_N\to\infty\) sufficiently slowly
  for the coupled local error and exhaust compacts. Normalize after tail
  bounds on the good global norm event. This proves coupled probability
  convergence, not convergence in \(L^1\) of normalized full tails.
* **Adverse controls.** Pairing microscopic blocks a half-circle apart leaves
  local Gaussian reference covariance unchanged while global trace norm is
  extensive. Unsubtracted real kotangent tails are only \(O(1/x)\); uniform
  mean mass alone cannot sum them. Neither the CUE/RMT nature of the original
  point law nor sufficiency for majority-generator stationarity follows.
  Independent finite checks: 108 signed word/correlation orientations, 24
  short compressions, 200 square-root couplings (including singular),
  200 rank-to-trace bounds, 2300 cot-kernel samples, 98 local/global adverse
  tests; \(-OO\) fails closed as expected. Floating checks are not asymptotic
  proofs. See peer/check_critical_marked_independent.py and critical_peer.json.
