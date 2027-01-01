# Matched Rényi Schatten-2 upper bound for genuine native real-rectangle curvature by anisotropic graph packets

**Status and scope.** Proof candidate from the exact graph-coarea Wilson rectangle and stopped Gibbs correlation law already maintained in BGS. This strengthens the previously proved operator estimate \(N^{\eta}\), trace-class estimate \(O(\log N)\), and near-Planck annular lower bound. It concerns a genuine actual rectangle at each base, not an arbitrary quantization of a classical Jacobian. It does NOT prove the curvature covariance effective rank, an individual eigenvalue bound, Half, or J₂. The native atom pressure deficit can be extremely small, so every exponent loss below is arbitrary, not fixed independently of the pressure.

## 1. Inputs and assertion

Use normalized Hilbert--Schmidt norm \(\|X\|_{2,N}=N^{-1/2}\|X\|_{HS}\). The source inputs are:

* Raw grothendieck-20270101/turn-0150, native_logarithmic_trace_norm_actual_rectangle_graph_coarea.md, §§1--4: actual connection generators \(A_s,A_u\) are uniformly normalized-HS within \(CN^{-.59}\) of a finite sum of smooth Weyl terms and symmetrized products of fixed smooth cutoffs with coarea integrals of exact conjugate sawtooth gauges. All this is uniform in physical base translation. The two graph families have uniform C^j bounds for every fixed j, are ordered in their level, have stable/unstable slopes with opposite signs in physical charts, and admit periodic extensions with \(F'_t G'_v\le1/2\). For a real stable/unstable rectangle of side \(\ell=N^{.45}\), actual Wilson loop differs from the coarea gauge Wilson loop in normalized HS by \(O(\ell N^{-.59})\), and the actual principal logarithm exists by \(\|W_R-I\|_{op}\le C |\Delta|N^\eta=o(1)\), \(\Delta\asymp\ell^2/N\). Its sign is immaterial here.
* Raw turn-0100/native_entropy_renyi_matched_annular_label_law.md, §1: the actual maximal-entropy structural-Stieltjes level measures have *matched* conditional correlation dimension \(d_2\in(0,1)\), defined by \(P(d_2\phi)=2H\), \(\phi=\log J^u F\). For a fixed transverse reference coordinate \(q_0\) of a stable graph chart,
\[
 \iint 1_{|F_t(q_0)-F_{\tilde t}(q_0)|<r}\,dt\,d\tilde t\le C r^{d_2}.\tag{1}
\]
The same estimate holds for unstable graphs \(G_v\); reverse unstable expansion is cohomologous to forward unstable expansion under reversal by area preservation (angle coboundary), so the reversed pressure gives the same d₂. Bounded stable/unstable holonomy Jacobians imply uniform two-sided comparability of distances between any two same-family graphs on the whole larger chart. The periodic extension by composing with a fixed smooth chart map retains these comparisons. In particular for each pair, the positive graph gap is everywhere comparable to its single reference-transversal gap, and small by the choice of finite narrow charts. These constants do not depend on level or N.
* Raw turn-0120/native_exact_raw_cone_cut_and_near_planck_rectangular_curvature_annulus.md §§3--4: actual low raw Fourier curvature converges to the classical Jacobian measure-minus-area; at near-Planck half radius its annular energy grows. This is a separate lower input, not used in the upper-bound argument.

Write \(\delta_2=1-d_2>0\). For each fixed \(\epsilon>0\), the claim is
\[
\boxed{\sup_x\|D_R(x)\|_{2,N}^2\le C_\epsilon N^{\delta_2+\epsilon},\qquad
D_R=(2\pi i\Delta)^{-1}\log W_R.}\tag{2}
\]
Same proof applies to rectangles with sides \(\ell=N^{.5-\gamma}\) whenever the input actual-log and approximation-error estimates hold, with fixed small positive \(\gamma\): in particular the available vanishing normalized Duhamel error requires \(\gamma<.09\), and principal-log access requires \(2\gamma>\eta\), not the false assumption \(\delta_2>\eta\).

## 2. A wave-packet frame lemma for coarea graph gauges

Write \(B_t=U_{F_t}s_R(P-\bar F_t)U_{F_t}^*\), \(C_v=V_{G_v}s_R(Q-\bar G_v)V_{G_v}^*\), R=floor N^.6. Here \(s_R=saw*K_R\), \(K_R\ge0\), \(\int K_R=1\); the implementation is exactly that of the source. We prove
\[
 \left\|\left[\int b(t) B_t\,dt,\int c(v) C_v\,dv\right]\right\|_{HS}^2
 \le C_\epsilon N^{-d_2+\epsilon}\tag{3}
\]
for bounded scalar level weights. The normalization in (3) is UNNORMALIZED HS. No improvement for individual t,v is claimed.

First replace each saw gauge by spectral interval projectors. For \(saw(z)=\{z\}-1/2\) away from seam, use \(saw(z)=\int_0^1 1_{[y,1)}(z)\,dy-1/2\). Convolving with K_R and using triangle/Minkowski reduces to a fixed interval \(I\) in the relative spectral coordinate \(P-\bar F_t\), and similarly fixed \(J\) for G. The possible seam-point convention on eigenvalues has no effect after continuous convolution. For fixed intervals, their gauge-basis spectral endpoints shift by \(\bar F_t,\bar G_v\) respectively. Denote the two orthogonal projectors by \(P_t,Q_v\).

### 2.1 Dyadic Abel packet decomposition

Let \(T_{kl}=\langle f_{t,k},g_{v,l}\rangle\) be exact two-gauge eigenbasis overlap. The source §3 proves, on finitely many uniform smooth phase charts,
\[
 T_{kl}=N^{-1/2} e(N\Phi_{t,v}(\xi,\eta))a_{t,v}(\xi,\eta;N)+O_M(N^{-M}),\quad
 \xi=k/N,\eta=l/N,
\]
uniformly with arbitrary fixed symbol derivatives. Its phase satisfies
\(\partial_\eta\Phi=-p(\xi,\eta)\), \(\partial_\xi\Phi=-q(\xi,\eta)\), where \((q,p)\mapsto(p-F_t(q)+\bar F_t,q-G_v(p)+\bar G_v)\) is the uniform global torus diffeomorphism. Holding η fixed, p as function of ξ is a circle diffeomorphism with derivative bounded above and below; holding ξ fixed, q similarly depends on η.

Consider \(P_t Q_v(I-P_t)\). In the F gauge the Q_v kernel is
\[
 N^{-1}\sum_{l\in J+\bar G_v} e(N(\Phi(\xi,\eta)-\Phi(\xi',\eta))) a(\xi,\eta)\bar a(\xi',\eta).
\]
The primary variable measuring separation is \(h=N\operatorname{dist}_{\mathbb T}(\xi,\xi')\ge1\). Discrete Abel summation as in the source yields a fixed number of endpoint terms with separated phases \(e(N\Phi(\xi,\eta_0))e(-N\Phi(\xi',\eta_0))\), smooth amplitudes bounded by \(C/h\), and arbitrary fixed scaled derivative bounds when ξ,ξ′ vary by O(h/N). Iteration leaves entrywise remainder \(O_M(h^{-M})\). The true discrete endpoint η_0 lies within O(N^-1) of one of the relative interval boundaries plus \(\bar G_v\). For charts ending inside the interval use smooth η partition: interior endpoints cancel or their cutoffs vanish and their iterated remainders are arbitrarily small. All statements are local in phase lifts, whose exponential agrees with T on the discrete grid.

To maintain packet smoothness, **do not** use a rectangle with a hard truncation at a cross-cut boundary. On each of the two arcs \(P_t\) and \(I-P_t\), form a smooth dyadic partition by distances of its integer spectral labels to the boundary. More explicitly, on the lifted index interval, use dyadic windows of width D=2^j, supported where the distance to a chosen endpoint is comparable to D, with derivative of order k in the rescaled coordinate bounded by C_k. A fixed smooth left/right partition splits the interval near its midpoint, or a middle overlapping window of its length suffices; the first O(1)-label windows can be exact discrete delta windows. Concretely, choose smooth dyadic functions on the positive half-line summing to one on [1,∞), use distance to the leftmost admissible index plus 1 or to the rightmost plus 1, and multiply by the smooth midpoint partition. On the first O(1) indices use discrete delta corrections if a window meets an endpoint. A bounded number of such deltas can themselves be represented on the integer lattice by a C∞ unit-width bump. The variable endpoints enter only by integer rounding and translation of the windows, not through uncontrolled rescaled derivatives. There are O(log N) windows, bounded overlap, each within CD/N of one of the two endpoints, none has a sharp cut on its interior. Complement arc likewise. This construction is uniform even when an arc contains O(1) labels. Integer rounding shifts all centers by O(1/N). For windows at widths D,E, all cross-cut pairs have h≥c max(D,E), since the circular distance from either interior label to the complement is at least its distance to its nearest endpoint (for first windows use h≥1).

Fix a small auxiliary \(\sigma>0\). For max(D,E)<N^\sigma, no Abel endpoint expansion is needed: the entrywise uniform bound C/h≤C/max(D,E) suffices. Expand each entry as a rank-one delta packet; there are at most C N^{2\sigma} of them in one block, and their coefficient norms are ≤C (this deliberately wastes an arbitrary power). Both F spectral centers lie within C N^\sigma/N of one of the fixed relative F endpoints; each is rank one and needs no G localization.

For max(D,E)≥N^\sigma, Abel remainder nuclear/HS ≤N times its max entry, hence O_A(N^-A) by sufficiently many fixed iterations. Amplitude on each window pair is O(1/max(D,E)) with arbitrary fixed derivatives in the D,E-rescaled coordinates. Extend smoothly on a fixed rescaled box and expand in a separable Fourier series; an amplitude coefficient of frequency (m,n) is ≤C_M(1+|m|+|n|)^-M/max(D,E). One can include an outer smooth window identically 1 on each amplitude support and retain uniform bounds. This gives
\[
 P_tQ_v(I-P_t)=\sum_L \gamma_L(t,v)|u_L(t,v)\rangle\langle w_L(t,v)|+\mathcal E_{t,v},\tag{4}
\]
where for each block, phase chart and endpoint L, the packets are of the form
\[
 u_{k}=D^{-1/2}\chi((k-k_0)/D)e(N\Phi(\xi,\eta_0))e(m(k-k_0)/D),
\tag{5}
\]
in the F gauge, and w analogous width E. Their Hilbert norms are O(1); phase lift cutoffs and smooth dyadic bump factors can be included in χ with uniform rescaled derivatives. The coefficients satisfy
\[
 |\gamma_L|\le C_M(1+|m|+|n|)^{-M}\sqrt{DE}/\max(D,E)
 \le C_M(1+|m|+|n|)^{-M}.
\]
All terms with |m|+|n|>N^\sigma have aggregate coefficient sum O_A(N^-A), as do phase approximation and large-block Abel remainders. There are O(log² N) block choices and a fixed number of phase charts and endpoints. The exact classifications when an interval arc is shorter than a given dyadic width can be implemented by a zero coefficient, so the indexing is uniform in the level pair.

### 2.2 The two simultaneous spectral localizations

Every packet (5) lies in a fixed-relative F endpoint band of width CD/N. In G basis its transform is
\[
 (ND)^{-1/2}\sum_k \chi((k-k_0)/D)\bar a(\xi,\eta)e(N(\Phi(\xi,\eta_0)-\Phi(\xi,\eta)))
 e(m(k-k_0)/D)+O_A(N^{-A}).
\]
Because q(ξ,η) is a uniform circle diffeomorphism in η, discrete ξ phase increments have distance to an integer ≥c dist_T(η,η₀) as long as \(D\operatorname{dist}(\eta,\eta_0)\ge C N^{2\sigma}\) (the added modulation |m|≤N^σ is then absorbed). Smooth χ and the use of common phase lift on local charts permit summation by parts without boundary terms. Every step gains \(O((D\operatorname{dist}(\eta,\eta_0))^{-1})\); this follows from smooth derivative bounds for the difference phase, uniform after scaling ξ on the packet support. At macroscopic distance use finitely many lift charts and the same circle-distance lower bound. Hence for any fixed A the packet has G spectral leakage O_A(N^-A) outside the band
\[
 \operatorname{dist}_{\mathbb T}(\eta,\bar G_v+j_0)\le C N^{2\sigma}/D,\tag{6}
\]
where j₀ is a fixed relative endpoint of J. If the width exceeds 1/2 take the whole G spectrum. This is harmless for D≤C N^{2σ}; the F band alone will suffice. No requirement of simultaneous *exact* sharp membership is used.

### 2.3 Separation of same-family bands

For same-family F_t,F_{t̃}, define \(r_F=|F_t(q_*)-F_{\tilde t}(q_*)|\). By ordered graph comparability the graph difference has constant sign and magnitude comparable to r_F everywhere in the periodic extension. Compare F spectral-band states in relative endpoint bands of width a at the SAME fixed relative endpoint. Their eigenbasis overlap is an N-grid Fourier sum of the relative primitive phase. In a lift,
\[
 S'_{F_t}-S'_{F_{\tilde t}}+\xi-\tilde\xi
 =F_t-F_{\tilde t}+O(a+1/N) \pmod{\mathbb Z}
\]
(up to simultaneous sign convention; the gauge shift by \(\bar F_t\) cancels). If \(r_F>C a\) and \(r_F\ge N^{-1+\sigma}\), the derivative has distance ≥c r_F from integers. Uniform C^M graph bounds and the difference sup bound Cr_F imply by one-dimensional interpolation
\[
 \|\partial^j(F_t-F_{\tilde t})\|_\infty\le C_{j,M}r_F^{1-j/M},\quad j<M.
\]
For completeness apply difference quotients with step r_F^(1/M), using the standard finite-difference Taylor linear combination approximating j-th derivative with remainder O(h^(M-j)); the periodic chart has no boundary issue. Poisson summation in the finite-grid overlap reduces to integrals with phase derivative minus integer. The finitely many near aliases have derivatives ≥c r_F, all others summable by integration by parts. After K integrations the bound is \(C_K (Nr_F)^{-K}r_F^{-C_K/M}\). Choose fixed K large relative to A/σ and then M large relative to C_K/σ. Thus the overlap entries, and by summing at most N² entries the two spectral-band projection product in operator norm, are O_A(N^-A). The same proof holds for G.

Combine with (5),(6): for two u packets of the SAME term L but at arbitrary independent levels (t,v),(t̃,ṽ), their inner product is O_A(N^-A) unless both
\[
 r_F\le C N^{\sigma}D/N,\qquad
 r_G\le C\min(1,N^{3\sigma}/D)
 \tag{7}
\]
hold, with trivial whole-spectrum interpretations if a width is macroscopic. Indeed the F threshold exceeds N^-1+σ; the G threshold also does since D≤N. Apply the projection overlap first in either family, using the leakage bound for G. Squared overlap is O(1) on (7). The packet supports may have different centers k₀ through the levels, but their fixed relative endpoints and dyadic widths are the same in term L. The analogous estimate for w uses E.

### 2.4 Match phase-space volume by independent level measure

The Hilbert-space frame operator \(S_u=\iint |u(t,v)\rangle\langle u(t,v)|\,dt\,dv\) therefore satisfies
\[
 \|S_u\|_{HS}^2
 =\iiiint|\langle u(t,v),u(\tilde t,\tilde v)\rangle|^2
 dt\,dv\,d\tilde t\,d\tilde v
 \le C N^{-d_2+4\sigma d_2}+O_A(N^{-A}),
\]
by applying (1) separately to the two inequalities (7), with the product of truncated widths at most CN^-1+4σ. This requires product level integration dt dv, furnished exactly by the expanded commutator; it does not assume physical phase-space points are independent under a Gibbs trajectory. For width D≤N^σ delta packets of the small-block decomposition, use just r_F≤C N^{2σ}/N, giving the same stated bound. Similarly for w. Scalar t,v-dependent bounded coefficients in (4) can be absorbed as square roots in u,w and a unit phase in one of them; the bound then comes with the square of the coefficient's uniform supremum for each frame norm squared. Equivalently, define continuum synthesis L,R from L²(dt dv) to C^N by these u,w families. Schatten Hölder gives
\[
 \|LR^*\|_{HS}\le\|L\|_{S_4}\|R\|_{S_4}
 =(\|S_u\|_{HS}\|S_w\|_{HS})^{1/2}.
\]
For the integral of each rank-one term this is \(O(\sup|\gamma_L| N^{-d_2/2+2\sigma d_2})\), uniformly. Sum absolutely using the decay of Fourier coefficients and O(log²N) dyadic blocks; the deliberately crude small-block delta expansion contributes at most N^{2σ}. The remaining remainders integrate to O_A(N^-A). With \(\sigma\) chosen sufficiently small for the requested ε, we conclude (3). Finally the identity \([P_t,Q_v]=P_tQ_v(I-P_t)-(I-P_t)Q_vP_t\) gives both orientations, and the interval layer cake restores the actual saw gauges with no N-dependent variation price.

## 3. Smooth cutoff commutators and translated derivatives

The remaining operations of the actual graph approximation do not lose the exponent. Here are the quantitative details rather than just a trace norm estimate.

For \(B=\int b(t) B_t dt\), differentiate in common physical base translation a. Each p-shift coefficient d (|d|≤R) has midpoint kernel
\[
 c_d\widehat K_R(d)e(-d F_t(q))e(i\theta_t(q,d,N)),\quad |c_d|\le C/|d|,
\]
where \(\theta\) is the integrated primitive Taylor correction, leading size d³/N². Its translated derivatives are bounded by the same orders because all same-leaf C^j bounds are uniform. The exact formula is unchanged under arbitrary physical base a. A physical a-derivative of this coefficient cancels the 1/d from the leading phase derivative; the derivative of the correction has an additional d²/N². The cutoffs and smooth multiplier weights have uniformly bounded derivatives. For arbitrary bounded t-amplitude b_q(t), independent of d, (1) plus a positive Schwartz Fourier majorant implies
\[
 \sum_{|d|\le L}\left|\int e(dF_t(q))b_q(t)\,dt\right|^2
 \le C L^{1-d_2}\|b\|_\infty^2.\tag{8}
\]
Indeed integrate the absolute kernel \(CL(1+L\operatorname{dist}(F_t-F_{\tilde t}))^{-M}\) against dt d t̃ and dyadic shells; (1) is uniform by the graph-gap comparison. The midpoint q grid is common for even d and for odd d separately. Taylor-expand the integrated primitive midpoint correction to a sufficiently high but fixed order and expand its phase exponential; all terms are d-polynomials times amplitude independent of d (as in original graph-coarea source). Since R³/N²=N^-.2, each successive Taylor/exponential term is no larger in dyadic ℓ² than this factor times the leading differentiated term's bound via (8). Uniform Taylor and exponential remainder are N^-A for chosen A at fixed order; a factor d or number of terms is absorbed by taking higher order. Frobenius sum over shifts, averaged over q grid, gives
\[
 \sup_a \|\partial_a B\|_{2,N}^2\le C R^{1-d_2},\tag{9}
\]
up to harmless log factors; likewise G. The derivative of the constant d=0 term vanishes. The smooth scalar/Weyl parts have bounded normalized HS derivatives.

A direct differentiation of the exact shifted gauge is legitimate for all base a because R finite. The deck Weyl conjugation identity \(W(k)B(a)W(k)^*=B(a+\mathsf J k/N)\) (sign set by ordinary Weyl convention) is exact for integral k: in position it is shift and multiplication, equivalently momentum shift, and the gauge primitive is periodic. Thus by (9) and the fundamental theorem of calculus
\[
 \|[W(k),B]\|_{2,N}\le C |k|N^{-1}R^{(1-d_2)/2}.
\]
Sum the weighted Fourier ℓ¹ of fixed smooth cutoffs/symbols to obtain this same bound for any fixed smooth Weyl multiplier; exact aliases can be included by folding absolute Fourier weights. Smooth-smooth commutators are O(1/N). Normalized HS derivatives of cutoff products obey (9) by Leibniz and bounded operator norms. Bounded common physical translations of all charts preserve every estimate, and all finite-chart constants can be maximized.

By (3), normalized HS² of complementary integrated-gauge commutator multiplied by N is \(O_\epsilon(N^{1-d_2+\epsilon})\). The smooth-gauge terms multiplied by N have normalized HS² \(O(R^{1-d_2})\), which is smaller because R=N^.6. Applying the Leibniz rule to the symmetrized cutoffs and finite sums in the actual graph-coarea source, with bounded operator norms for all factors, proves
\[
 \sup_x\|N[\tilde A_s,\tilde A_u]\|_{2,N}^2
  +\sup_x\|N(\partial_s\tilde A_u-\partial_u\tilde A_s)\|_{2,N}^2
 \le C_\epsilon N^{1-d_2+\epsilon}.\tag{10}
\]
Here x is the *integer physical-base lift*, physical translation a=x/N; thus N∂_s, N∂_u mean fixed directional derivatives in a. No same-family commutator enters.

## 4. Actual rectangle transfer

The exact non-Abelian Stokes differential formula for the coarea gauge connection, already derived in the logarithmic trace-class source and the actual annular source, integrates the curvature conjugated and multiplied by unitaries along the four sides. The same proof works in normalized HS because it is a unitarily invariant norm, using the triangle inequality for the curvature integral. Equation (10) gives
\[
 \|\tilde W_R-I\|_{2,N}\le C_\epsilon \ell^2N^{-1}N^{(1-d_2+\epsilon)/2}.
\]
Connection HS approximation and unitary Duhamel along each side give \(\|W_R-\tilde W_R\|_{2,N}\le C\ell N^{-.59}\). Divide by \(|\Delta|\asymp\ell^2/N\): the latter error is \(CN^{.41}/\ell=O(N^{-.04})\) at ℓ=N^.45. This argument does not require the coarea gauge Wilson loop itself to have an a priori principal logarithm. The actual loop has one since its actual op difference is o(1); the normal-unitary spectral calculus yields \(\|\log W_R\|_{2,N}\le2\|W_R-I\|_{2,N}\). This proves (2).

The effect is an actual aggregate HS moment matching the Rényi pressure scale in the curvature, modulo arbitrary exponents. The lower annular theorem lives at an independent actual rectangle scale and raw base Fourier average; comparing the two more tightly is a separate step. Neither (2) nor its conjunction with the earlier normalized trace-class bound proves that the *endomorphism covariance* has effective dimension greater than N: a finite-rank nonflat curvature with a very large norm might still give these bounds. To address the original extensive horizontal problem one must exploit actual rotated/clocked covariance or a new weighted Lie/entropy argument, not simply equate operator rank with covariance rank.
