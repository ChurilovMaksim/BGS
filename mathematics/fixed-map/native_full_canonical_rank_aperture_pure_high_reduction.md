# Full canonical rank-aperture stability and native all-innovation pure-high reduction

**Stable claim:** BGS-TRACE-1211

**Scope.** Original literal \(U_N\), \(\tau=10^{-80}\), \(N=41^n\), zero characteristic, exact arithmetic split basis of TRACE-1168. Put \(Q=\operatorname{Ad}U_N\) on normalized-HS matrix space, \(w_m=16(1-4|m/N-3/2|)_+^2\), and \(V_N=N^{-2}\sum_m w_m\operatorname{Tr}Q^m\). For every fixed \(0<\beta<1/2\), let \(P\) project onto all physical centered Weyl labels of norm \(<N^\beta\), including the scalar, and \(R=I-P\), \(C=RQR|_{\operatorname{ran}R}\). Then:

1. The **complete** canonical statistic is unchanged by inserting the pure-high compression at every clock:
\[
 V_N=N^{-2}\sum_m w_m\operatorname{Tr} C^m+O(N^{2\beta-1}).
\]
This is a global signed rank-stability statement including all paths that visit the omitted modes, not a deletion of selected masks.
2. In the compressed trace expansion, the once-counted signed union of polynomial-density repeated innovations at lag one is exponentially small **for every innovation**, including the previously problematic low colors and zero. More generally take arbitrary date-dependent disjoint bins of innovation labels (any bin contains at most \(\lceil N^\delta\rceil\) labels). There are fixed \(\delta,\eta>0\) such that the complete signed union of events “some bin label occurs at \(\ge h=\lceil mN^{-\eta}\rceil\) dates” has absolute value \(O(e^{-cN^{1-\eta}\log N})\), uniformly \(m\asymp N\) and all such partitions. The scalar is already absent. Thus global reduction leaves a pure-high diffuse innovation complement without the original low-innovation obstruction.

There is no claim evaluating that final diffuse contribution or the pinned limit. Compressed masked paths need not be identical to original masked state-unit paths; only the unrestricted full canonical comparison is asserted. For higher fixed lags, see the separate exceptional-set estimate in §4, not a claim of identical all-lag norm contraction.

## 1. Weighted rank stability from exact Schur log-determinant

This part applies to any finite unitary \(Q\) and any orthogonal projection \(P\) of rank \(r\), with \(C=(I-P)Q(I-P)\) restricted to the complementary space. Write
\[
 H(z)=P(I-zQ)^{-1}P|_{\operatorname{ran}P},\quad
 \mathcal L(z)=\log\det H(z),\quad |z|<1
\]
with analytic branch \(\mathcal L(0)=0\). The exact identity (TRACE-1183)
\[
 \mathcal L(z)=\log\det(I-z C)-\log\det(I-z Q)
\]
follows by Schur complementation, since \(I-zC\) is invertible. Directly,
\[
 \Re (I-zQ)^{-1}-\tfrac12 I
 =\tfrac12(1-|z|^2)(I-zQ)^{-*}(I-zQ)^{-1}>0 .
\]
Thus \(\Re H>I/2\), every eigenvalue of \(H\) lies in the open right half-plane, and its principal matrix logarithm has trace with imaginary part of magnitude \(\le\pi r/2\). The trace logarithm is the normalized analytic \(\mathcal L\), so this bound is uniform throughout the disk. Power series at zero give \(m[z^m]\mathcal L=\operatorname{Tr}Q^m-\operatorname{Tr}C^m\).

Let \(K_N(\theta)=\sum_m m w_m e^{-im\theta}\). Positive Fourier coefficients of \(\Im \mathcal L(\rho e^{i\theta})\), \(0<\rho<1\), are \(\rho^m[z^m]\mathcal L/(2i)\). Orthogonality, the uniform argument bound, and then \(\rho\uparrow1\) in the finite sum imply
\[
 \left|\sum_m w_m(\operatorname{Tr} Q^m-\operatorname{Tr} C^m)\right|
 \le \pi r \int_0^{2\pi}|K_N(\theta)|\,\frac{d\theta}{2\pi}.
\]
For \(g(t)=t\,16(1-4|t-3/2|)_+^2\), compactly supported and continuous piecewise polynomial, \(g'\) has bounded total variation. The coefficients \(m w_m=N g(m/N)\) have \(\ell^1\)-norm \(O(N^2)\) and second discrete difference \(\ell^1\)-norm \(O(1)\). The latter follows by writing each second difference as \(N\int_{m/N}^{(m+1)/N}[g'(t+1/N)-g'(t)]\,dt\) and using the total-variation translation bound, including the finitely many derivative jumps. Two summations by parts give \(|K_N|\le C|1-e^{i\theta}|^{-2}\). Together with \(|K_N|\le CN^2\), integrating the smaller bound (distance from zero \(<1/N\) and its complement) gives \(\|K_N\|_{L^1(d\theta/2\pi)}\le CN\). Consequently
\[
 \left|V_N(Q)-V_N(C)\right|\le C r/N .
\]
For the chosen physical Weyl aperture, \(r=O(N^{2\beta})=o(N)\), proving assertion 1. The orthonormal Weyl basis has no alias multiplicity in this low ball. Explicitly, if one first removes the scalar invariant \(I_N\), it contributes exactly \(N^{-2}\sum_m w_m=O(N^{-1})\); including it in \(P\) already accounts for this, without any extra assumption.

## 2. All innovation graph masks in the exact compressed trace

In the exact split basis, \(P_s\) denotes the displacement color \(x-y=s\bmod N\). In physical Weyl coordinates these are affine coset projections, diagonal in the orthonormal Weyl basis. Hence every \(P_s\) commutes with \(P\) and \(R\). Put \(R_s=RP_s\), an orthogonal decomposition of \(\operatorname{ran}R\), and let \(\mu_N\) be the actual bare split displacement multiplier, a unit mod \(N\). Define
\[
 C_b=\sum_{s\bmod N} R_{\mu_N s+b}\, Q\, R_s,\qquad b\in\mathbb Z/N.
\]
All low modes \(|u|<N^\beta\) are absent in each input coset. The uniform high-input theorem TRACE-1188(A), with the fixed \(\beta\), bounds each summand in operator norm by \(C_\beta N^{-\kappa_\beta}\), independent of \(s\) and \(b\). Because the input blocks \(R_s\) are orthogonal and the output blocks \(R_{\mu_N s+b}\) are orthogonal (unit multiplier), the same bound holds for the entire \(C_b\), for **every** \(b\). No assumption that the affine innovation is itself high was made. For sufficiently large \(N\) write \(\kappa=\kappa_\beta/2>0\) and use \(\|C_b\|\le N^{-\kappa}\). The exact decomposition \(\sum_b C_b=C\) holds, and \(C\) is a contraction.

Insertion of \(\sum_s R_s=I_{\operatorname{ran}R}\) at every date is a finite exact cyclic trace expansion indexed by color words \(d_j\), with complex signed trace weights. A date-\(j\) constraint \(d_{j+1}-\mu_N d_j=b\) is exactly insertion of \(C_b\) at that step, while an unconstrained step uses \(C\). For a bin \(B\) use \(C_B=\sum_{b\in B} C_b\); this is exactly the bin constraint and \(\|C_B\|\le|B|N^{-\kappa}\). No conditional absolute-value estimate on arbitrary original physical paths is inferred.

## 3. Complete once-counted polynomial bin union (arbitrary moving bins)

Fix positive \(\delta,\eta\) with \(\delta+\eta<\kappa/2\), \(\eta<1/2\). At each date \(j\) prescribe disjoint bins \(B_{j,c}\subset\mathbb Z/N\), indexed by any labels \(c\), each of size at most \(\lceil N^\delta\rceil\); absent bins allowed. At most one label is assigned by a color path at each date. Put \(h=\lceil mN^{-\eta}\rceil\) and event \(E_c\) = label \(c\) occurs at least \(h\) times. There are at most \(mN=O(N^2)\) distinct candidate labels with nonempty bins somewhere. Each path belongs to at most \(\lfloor m/h\rfloor\le N^\eta\) events.

For a given intersection of \(J\) distinct events, expand each threshold using the exact binomial identity
\[
 {\bf1}_{n\ge h}=\sum_{k=h}^m(-1)^{k-h}\binom{k-1}{h-1}\binom{n}{k}.
\]
A binomial counts all \(k\)-subsets of marked dates. If two different event labels impose constraints at the same date the term vanishes by disjointness. Otherwise write \(S=\sum_{e=1}^J k_e\), with \(S\) distinct constrained steps. The corresponding exact marked trace is bounded by
\[
 N^2(2 N^{\delta-\kappa})^S
\]
using the trace-rank bound \(N^2\), contractions at unmarked clocks, and §2 at each marked date. For each \(k_e\ge h\), the choices and absolute expansion coefficient are bounded by \(\binom m{k_e}\binom{k_e-1}{h-1}\le(2em/h)^{k_e}\le(2eN^\eta)^{k_e}\). Therefore the signed total of any specified event intersection is bounded in absolute value by
\[
 N^2\prod_{e=1}^J \sum_{k=h}^m (4e N^{\delta+\eta-\kappa})^k
 \le N^2 e^{-c hJ\log N}
\]
for large \(N\), uniformly on compact positive \(m/N\) bands. Exact inclusion-exclusion for the whole once-counted union stops at \(J\le N^\eta\) by the multiplicity bound. At most \(\exp(O(N^\eta\log N))\) intersections occur; since \(h\asymp N^{1-\eta}\) dominates \(N^\eta\), the entire signed union is \(O(e^{-c' N^{1-\eta}\log N})\). This covers low labels and zero, not merely high bins. Its contribution after the physical canonical time weighting and \(N^{-2}\) normalization is negligible. Every estimate pertains to the compressed color trace; it need not equal the same union of original state-unit path terms.

## 4. Exact limitation and useful exceptional-set control for higher fixed lags

It is invalid to assert that \(C^r=(RQR)^r\) has the native fixed-power high-input estimate merely from a theorem for \(Q^r\). Interspersed low projections may alter a multi-step cancellation. However put \(E_r=R Q^r R-C^r\) on \(\operatorname{ran}R\). By induction
\[
 E_r=E_{r-1}RQR+ R Q^{r-1}P Q R
\]
so \(\operatorname{rank}E_r\le(r-1)\operatorname{rank}P\), and \(\|E_r\|\le2\). Hence \(\|E_r\|_F^2\le4(r-1)\operatorname{rank}P\), with ordinary matrix Frobenius norm on HS space. For each \(b\), the lag-\(r\) affine graph mask \(X\mapsto\sum_s R_{\mu_N^r s+b}X R_s\) is Frobenius-contracting, selecting mutually disjoint orthogonal blocks. Thus among input colors \(s\), at most \(4(r-1)\operatorname{rank}P\,N^{2\zeta}\) have
\[
 \|R_{\mu_N^r s+b} E_r R_s\|>N^{-\zeta}.
\]
At all other input colors, the native all-fixed-lag high-input estimate TRACE-1195 for \(Q^r\), together with this bound, gives \(\|R_{\mu_N^r s+b} C^r R_s\|\le C_r N^{-\kappa_r}+N^{-\zeta}\). For each fixed \(r\) and \(0<\zeta<(1-2\beta)/2\), the exceptional count is \(O_r(N^{2\beta+2\zeta})=o(N)\), uniformly all \(b\). This is a genuine all-label exceptional-set estimate but does not give a small operator norm on the **entire** lag-\(r\) graph, or arbitrary overlapping long-lag masks. One-step has no exceptions; §§1–3 do not use any higher-lag claim.

The full canonical statistic after rank-small reduction and polynomial one-step union deletion is exactly the remaining compressed diffuse sum up to \(o(1)\). The required Heisenberg-scale signed compensation is still unresolved.
