# The critical directed-sector profile of the physical trace

**Claim:** BGS-TRACE-804. **Date:** 16 December 2026.

Use the original zero-character fixed-strength \(U_N\) at \(\tau=10^{-80}\), and \(V_N=U_N^a\) for any fixed nonzero integer \(a\). Write \(\operatorname{tr}_N=\operatorname{Tr}/N\), and normalize the Hilbert--Schmidt norm by \(N^{-1/2}\). Take character projections \(P_i\) of any one fixed-order commuting Weyl torsion group as in [TRACE-803](physical_native_coarse_sector_escape_and_visits.md), or fixed unions of those projections. Put \(r_i=\operatorname{tr}_N P_i\). These ranks are fixed along the allowed dimensions. The arithmetic group law is exact: an order-\(d\) one-direction subgroup requires \(d\mid N\); a subgroup of \((N/d)(\mathbb Z/d)^2\) is allowed when \(d^2\mid N\), with \(d\) odd and fixed. In particular this covers the blocked oldspace resolution \(a=41\) on the \(41\)-power tower.

For a complex matrix of marks \(\alpha=(\alpha_{ij})\), define
\[
 W_{N,m}(\alpha)=\sum_{i,j}e^{\alpha_{ij}/m}P_iV_NP_j,\qquad
 c(\alpha)=\sum_{i,j}r_i r_j\alpha_{ij}.
\]
At **every** growing sequence \(m=m_N\),
\[
 \big\|W_{N,m}(\alpha)^m-e^{c(\alpha)}V_N^m\big\|_{2,N}=o(1),                 \tag{1}
\]
locally uniformly in \(\alpha\). This computes the response of the actual chronological trace to \(1/m\)-scale transition marks, including exact rare clocks. It does not determine the unmarked trace.

## 1. No persistence of a nonidentity classical echo

Use \(F=HLH^{-1}\) and the near-identity structural conjugacy of [FM-001](fixed_model_symmetry_theorem.md). The normalized physical area pulled back by \(H\) is denoted by \(\mu\). For the literal fixed coupling, [the affine-normalizer proof, §1](physical_affine_normalizer_partner_suppression_20261202.md) establishes nonzero Fourier coefficients of \(\mu\) at both coordinate basis frequencies. The only translation preserving \(\mu\) is therefore the identity on the torus.

Suppose that an area-preserving map \(E\) isotopic to the identity commutes with \(F^k\), for some \(k\ne0\). A lift of \(H^{-1}EH\) is \(x+u(x)\) with \(u\) bounded and periodic. The commutation relation gives
\[
 u(L^kx)-L^ku(x)=n
\]
for a constant integer vector \(n\). Subtract \(d=(I-L^k)^{-1}n\). The residual obeys the homogeneous hyperbolic relation, so two-sided boundedness forces it to vanish. Consequently \(H^{-1}EH\) is translation by \(d\). Area preservation of \(E\) implies \(\mu\)-invariance of this translation; hence \(E\) is the identity.

For torsion translations \(b,c\), let
\[
 E^N_{bc}=V_N^*W_b V_N W_c .
\]
This quantizes the analytic, area-preserving, identity-isotopic map \(E_{bc}=F^{-a}t_bF^a t_c\), up to a common reversal of the Egorov convention. The actual [fixed-iterate translation-intertwiner exclusion](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md#5-the-iterated-map-has-no-nontrivial-translation-intertwiner) makes this map nonidentity whenever \((b,c)\ne(0,0)\). By the preceding paragraph it differs from its \(F^{at}\)-conjugate for each fixed \(t\ne0\). Hence
\[
 \left\langle E^N_{bc},V_N^{-t}E^N_{bc}V_N^t\right\rangle_{2,N}\longrightarrow0.
                                                                            \tag{2}
\]
For this step apply the [fixed-graph trace cutoff](physical_uniform_centered_all_clifford_2026-12-04.md) to the product of the adjoint of the first factor and the second. Its canonical map is a nonidentity analytic map. The common zero set of its four sine/cosine position discrepancies has area zero, because at least one of the discrepancies is nonzero analytic. A cutoff near this set has arbitrarily small \(L^2\) norm. On the complement, divide by the sum of the squared discrepancies to express the identity cutoff as their bounded smooth linear combination. Fixed-time Egorov and cyclicity bound the trace against that combination by \(o(1)\). This proves (2); no growing-time Egorov or stationary phase uniform in \(t\) is used.

In particular the normalized squared norm of the mean of \(V_N^{-t}E^N_{bc}V_N^t\), \(0\le t<R\), tends to \(1/R\) for each fixed \(R\) and nonzero pair \((b,c)\). This uses only self-correlations of each echo; no cross-echo separation is needed.

## 2. Bounded critical marks and the signed profile

Uniformly on a compact mark set,
\[
 W_{N,m}(\alpha)
   =V_N[I+m^{-1}A_N(\alpha)+O_{\mathrm{op}}(m^{-2})],\quad
 A_N(\alpha)=\sum_{i,j}\alpha_{ij}V_N^*P_iV_NP_j .
\]
Expanding both projections as finite Fourier sums writes \(A_N\) as a bounded linear combination of the \(E^N_{bc}\); the identity coefficient is \(c(\alpha)\). By (2) and the triangle inequality the normalized Hilbert--Schmidt norm of the fixed \(R\)-slot mean of \(V_N^{-t}(A_N-cI)V_N^t\) has limsup \(O(R^{-1/2})\), uniformly on the compact set. Shifting the block start conjugates the mean unitarily.

Factor \(V_N^m\) out of \(W_{N,m}(\alpha)^m\), and use consecutive blocks of \(R\) interaction factors. The exact ordered product on a block differs from \(e^{R c/m}I\) by at most \(R\eta_{R,N}/m+O(R^2/m^2)\) in normalized Hilbert--Schmidt norm, by first-order expansion. All individual factors have operator norm at most \(1+C/m\). Telescoping the blocks, including the final partial block, gives \(O(\eta_{R,N}+R/m)\) in that norm. First send \(N\to\infty\) at fixed \(R\), then send \(R\to\infty\). This gives (1).

In the cyclic expansion, let \(J_{ij}\) count transitions \(j\to i\), including the closing edge. Taking the normalized trace in (1) is the signed generating function with weight \(\exp(\sum\alpha_{ij}J_{ij}/m)\). Cauchy's formula on compact sets shows that every fixed mixed moment monomial of \(J_{ij}/m\) has signed sum equal to the same monomial at \(r_i r_j\), multiplied by \(\operatorname{tr}_NV_N^m\), plus \(o(1)\). No positivity, total variation bound, or division by that potentially small trace is used. Visit marks are column sums and switch marks are the off-diagonal sum. In particular setting a common switch marker \(z=1-b/m\) with bounded complex \(b\) yields the factor \(\exp(-b(1-\sum_i r_i^2))\). This describes the critical layer left open by the real damping result of TRACE-803; it does not determine its unattenuated value.

## 3. A sufficient averaged estimate for the actual rare scalar

For one fixed sector sum \(P\), write \(f_{N,m}(\theta)=\operatorname{tr}_N[(V_N e^{i\theta P})^m]\) on the real circle and \(r_P=\operatorname{tr}_N P\). By (1),
\[
 f_{N,m}(\xi/m)-e^{i r_P\xi}f_{N,m}(0)\longrightarrow0
\]
uniformly on each fixed compact interval of \(\xi\). It follows that
\[
 \int_0^{2\pi}|f_{N,m}(\theta)|^2\,\frac{d\theta}{2\pi}=O(1/m)                 \tag{3}
\]
would force the *literal unmarked* \(f_{N,m}(0)\to0\) on the same sequence of clocks. Indeed, along a subsequence where \(f_{N,m}(0)\to c_0\), the interval \([-R/m,R/m]\) alone contributes \(R|c_0|^2/\pi+o(1)\) to \(m\) times the integral. The global bound in (3) and arbitrariness of fixed \(R\) imply \(c_0=0\). Parseval identifies (3) with the bound \(O(1/m)\) for the sum of squared moduli of the exact signed visit-count coefficients. No estimate of (3) has been proved here. The ordinary trace bound gives only an integral at most one. The conclusion, if (3) were proved, would concern the unperturbed operator with no twist average in the answer.

The exact finite [directed-marker replay](../../computations/verification/replay_native_critical_directed_markers.py) checks combinatorial and first-order identities. It neither tests the physical echo limit nor establishes the missing estimate.
