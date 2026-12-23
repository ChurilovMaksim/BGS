# Absolute suppression of same-colour microscopic square energy

**Claim:** `BGS-TRACE-1119`.

## 1. Exact block trace and positivity

This companion uses the independently derived [full-log Weyl bound](native_relative_leaf_contact_growing_conductor.md), not individual comb flatness. Let d be an isotropic depth, \(k=p^{2d}\), \(P_\chi\) its equal-rank colors, \(\Pi\) the orthogonal projection in matrix Hilbert space onto its block-diagonal algebra \(\bigoplus_\chi\operatorname{End}(P_\chi\mathcal H)\). Exact Weyl covariance says this is also the span of Weyl labels in the annihilator \(p^dG_N\) of the stabilizer group \(K_{d,N}=p^{n-d}G_N\); its ordinary matrix-space dimension is \(D_{\mathrm{alg}}=N^2/k\). No commutativity of the Weyl basis of this algebra is assumed (e.g. at odd maximal depth). For every integer m,
\[
 D_m:=\sum_\chi|\operatorname{Tr}(P_\chi U^m)|^2
     =\operatorname{Tr}_{\rm HS}(\Pi\operatorname{Ad}(U)^m)
     =\sum_{b\in p^dG_N}\mathrm{tr}_N(W_b^*U^mW_bU^{-m}).
\tag{9}
\]
The middle trace is ordinary on Hilbert–Schmidt space. The first equality follows by taking a basis of matrix units within each block: the compression to its endomorphisms acts as \(X\mapsto(P_\chi U^mP_\chi)X(P_\chi U^mP_\chi)^*\), whose trace as an operator on that block is the squared trace of the compressed matrix. This equality is a trace identity, not a Markov iteration. The last equality uses the normalized physical Weyl orthonormal basis. In particular \(D_m\ge0\), and as a scalar function of integer m it is also positive definite: its positive measure is \(\operatorname{Tr}_{\rm HS}(\Pi E_{\operatorname{Ad} U}(d\theta))\).

For any depth with \(d/n\ge\delta_0>0\), every nonzero b in this annihilator has physical shift length at least \(p^d/N\ge N^{-1+\delta_0}\), covered by the squeezed estimate with one fixed \(\epsilon<1\). Thus with \(H\asymp\log N\),
\[
 D_0=D_{\mathrm{alg}},\qquad
 |D_j-1|\le C D_{\mathrm{alg}} N^{-\gamma}
       \quad(0<|j|<H).
\]
The identity term corresponds to b=0 in (9). The shifted triangular average of \(D_m\) at any integer center is bounded by the centered triangular average, since its measure is positive and the Fejér kernel nonnegative (the shift introduces only a unit phase). The centered bound is \(D_{\mathrm{alg}}/H+1+C D_{\mathrm{alg}}N^{-\gamma}\le C D_{\mathrm{alg}}/H\), as \(D_{\mathrm{alg}}\ge N\). By pointwise \(D_m\ge0\), the ordinary average on any H-consecutive interval is at most twice this, taking its integer midpoint and triangular weight at least \(1/(2H)\). Smaller intervals may use the same local total bound; longer windows split into H-blocks. In particular, the same-color contribution to any fixed bounded positive-weight \(m/N\) band, in \(N^{-2}\) normalization, is \(O(N/(kH))\).

Define normalized microscopic Poisson intensities at radial distance \(a/N\) for any fixed \(a>0\):
\[
 f_\chi(\theta)=N^{-1}\sum_j\langle\psi_j,P_\chi\psi_j\rangle
         \mathcal P_{e^{-a/N}}(\theta-\theta_j),\qquad
 f=\sum_\chi f_\chi,\quad X_d=\sum_{\chi\ne\psi} f_\chi f_\psi ,
\]
where \(\mathcal P_\rho\) is the standard positive circle Poisson kernel of normalized mean one. Parseval with normalized circle measure and (9) gives
\[
 \sum_\chi\int f_\chi^2
 = 1/k+2N^{-2}\sum_{m\ge1}e^{-2am/N}D_m
 \le 1/k+C_a\,N/(kH).
\tag{10}
\]
Indeed each H-block total is \(O(D_{\mathrm{alg}})\); summing the exponential block majorants costs \(O_a(N/H)\). This proves absolute vanishing of the same-color square whenever \(k\gg N/\log N\), in particular \(O((\log N)^{-1})\) at maximal isotropic depth. Thus \(f^2-X_d=\sum_\chi f_\chi^2\to0\) in \(L^1\), and the sequences \(f^2\) and \(X_d\) are uniformly integrable simultaneously at this depth. On any set where some single color carries a fixed fraction \(\eta'>0\) of the full intensity, \(f^2\le(\eta')^{-2}\sum_\chi f_\chi^2\) pointwise, so its full square mass is \(o(1)\). This is an averaged statement at every fixed radial parameter, independent of eigenstate purity.

For equal maximal blocks, the individual bound of [TRACE-1118](native_maximal_comb_flatness_individual_entropy.md) also gives \(X_d\ge(1-o(1))f^2\) pointwise: the positive Poisson weight of any color is at most \(\sup_{j,\chi}\langle\psi_j,P_\chi\psi_j\rangle\,f\). The high-depth observable \(X_d\) excludes \(p^dG_N\) from the full gap trace. It includes all of the lower primitive sectors that are absent from the **depth-1** \(X_1\) observable; no UI of \(X_d\) is established by these estimates. Thus no full fixed-map microscopic UI, signed canonical form factor, or Pell conclusion follows.
