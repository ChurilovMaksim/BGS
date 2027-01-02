# Independent critical physical majority / moving-window audit

**PASS** at root exacts a9a0a290d196a3f6c74ca1881b9dbb4e9343055677d88e12e767cbcfc8fce3e4
and 332595c72b7836fc07c4f4bd04871049e9dafe35c6927886569e384c4bcf7698, on the explicit native
recurrence/QE/short-calculus inputs of the earlier review c5422d07 and exact
773-series generator input, specifically Grothendieck 3c474cef turn-1830 Wick
native_physical_aperture_majority_flip_first_order_cot_generator_identity.md
§§3–4 (77f805ca). No statement that the majority change averages to zero.

* The new moving statement uses just one \(M_*\) of radius \((\log N)^2\),
  whereas the absolute bin sums run only to \(R_0=a^{-B}\) around
  \(|u|\le(\log N)^{1/16}\), strictly inside \(M_*\). Thus they pay
  \(O(\log(1/a))\), not \(\log\log N\). For the far centered shells recenter
  the origin at the prescribed moving \(u\); its angular shift is \(o(1)\)
  and preserves separation. The stated Fourier-sign factor cost
  \(O((1+|u|)D/N)\) stays negligible. The formerly dangling concentration
  citation is replaced with the correct 1627 quantitative QE + cc3466d5 §2.
* On \(p_j\ge a/2\), \(q_j=Pe_j/\sqrt{p_j}\) really is the correct normal
  *within* \(P\mathcal H\); deleting just the \(e_j\) coordinate would
  generally leave \(P\mathcal H\). With the denominator good, the
  constrained Gaussian quadratic estimates are bounded by dropping the
  good-event indicator *after* bounding the denominator by \(2/L_N\).
  Conditional on \((\Theta,J)\), \(q_j,Dq_j\) are deterministic and the
  unnormalized Gaussian has covariance bounded by \(\|g\|_\infty I\).
  This gives the two asserted error numerators without assigning to \(h\) any
  independence from \(\Theta\).
* \(\sum_{p_j\ge a/2}q_jq_j^*/N\le2P/(Na)\). Therefore the truncated cot
  \(D\) yields \(\mathbb E_J\|Dq_J\|^2 1_{\rm good}\le2\operatorname{Tr}(P
  D^2P)/(Na)\). Integrating the periodically truncated cot squared over
  \(\Theta\) gives \(O(N/\delta)\) per diagonal coordinate, before
  multiplying by \(\operatorname{Tr}P=Na\). Putting these together yields
  \(L_N^{-1} O(\sqrt{N/\delta})\), a genuine negative power of \(N\) up to
  aperture factors; do not replace \(\sqrt{N/\delta}\) by a sup norm of
  order \(N/\delta\). Rare aligned poles cost \(O(\delta)=o(a)\), with
  \(\delta=a^3\). On normalized good events \(|c|^2\le1/2\),
  \(|F_h|\le a^{-2}\) suffices. Failure of the latter costs \(O(a^2)+o(a)\):
  a clipped difference larger than \(a^{-2}/2\) saturates the \(a^{-1}\)
  cost, and only the independent \(h_*\) is subject to the Cauchy law here.
  The resulting good-event first-moment bound divided by
  \(b_N=N^{-1/10}\) is still \(o(a)\).
* Conditional on \(\Theta,h,h_*\) the *original* selected label \(J\) is
  uniform; it is not claimed independent of the projected \(h_J\). Discard
  projection-error events first by the unconditional bound. Fresh common
  quantile samples \(J\) from its conditional empirical cot CDF and the
  comparison Cauchy from its continuous one, independently of \(\Theta,h_*\).
  At any threshold measurable before the quantile the two indicators differ
  with conditional probability at most \(O(D_N)\). Poles in the selected
  cot shift cost \(O(a^2)\); elsewhere its threshold drifts by
  \(O(X/(Na^5))\). The width between the pre-quantile fields costs at most
  \(C a\min(a^{-1},|\Delta|+o(1)+b_N)+O(D_N)\). This yields an
  endpoint error \(o(a)\), uniformly on the required growing window, for the
  same coupling. Integration against the ratio derivative and the
  Poisson-phase generator are exactly the cited §3–4, with no stationarity
  premise. Conventions using \(k_N=(\pi/N)\cot\) merely multiply a
  truncated difference by \(\pi\).
* Independently replayed finite complex projection identity, norm and
  orthogonality inside \(P\mathcal H\), qualified frame bound, majority
  threshold decomposition, and failure of ordinary diagonal removal. See
  peer/check_physical_majority.py and peer/physical_majority_peer.json.
  Uniformity is over individual deterministic offsets, **not** a supremum
  over their real cot poles in one realization.
