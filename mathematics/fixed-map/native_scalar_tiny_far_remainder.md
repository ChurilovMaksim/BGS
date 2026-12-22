# A fixed microscopic core in the scalar far-contact renewal remainder

**Claim:** BGS-TRACE-1015.

The result uses the same fixed map and unweighted form factor as [TRACE-1012](native_far_contact_multireturn.md). It uses the unprojected crossed channels instead of the primitive detector. The selected expansions differ, but each has exactly the original raw trace. The analytic input is the short-power entry estimate in [TRACE-433](physical_native_coordinate_single_state_bridge.md) and simple actual eigenphases from [TRACE-1005](native_projective_phase_independence.md), not a spacing estimate. The matrix and angular conventions are those of [FM-001](fixed_model_symmetry_theorem.md).

## Statement and exact normalization

Use the spectator Liouville operator V=Ad(U_N)⊗I, compress by D× onto (x,y;y,x), with d=rank D×=N². This is the UNPROJECTED crossed detector: no simultaneous-translation primitive character removed. Let M(S)=D× E_V(S)D×, as an operator on this detector. The compressed function f(V) is diagonal, not merely block-diagonal, in (x,y): the unchanged spectator forces both active endpoints to match. For U_N φ_a=e^{iθ_a}φ_a and I_{xa}=|φ_a(x)|², the diagonal entry is Σ_{a,b} I_{xa} I_{yb} f(e^{i(θ_a−θ_b)}). Thus Tr M counts phase-pair multiplicities exactly, Tr(D×V^m)=|Tr U_N^m|², and d^-1 Σ_m w(m/N)Tr(D×V^m)=V_N. In the actual simple spectrum, B=M({0}) has Tr B=N (the protected equal-index N). Use radians on the circle. Fix ε=1/200, let B_s=M(0<|θ|≤ε/N), B_f=M(|θ|≥Δ_N), and omit only B_mid=M(ε/N<|θ|<Δ_N). Here L_N, K_N, Δ_N satisfy the same far theorem hypotheses: L_N=⌊log N/(4 log 200)⌋, K_N→∞, K_N=o(L_N), Δ_N=o(1/L_N), N L_N Δ_N²→∞. In particular these sets are disjoint eventually. Put b_s=(N/d)Tr B_s exactly (the number of ordered distinct-index ε/N-close eigenphase pairs divided by N).

Let C_cut retain all stationary, tiny, and far contacts of length >K_N, let H_cut=I−C_cut^-1, and let R_{\rm f+s,K} be the normalized actual canonical band of C_cut−I−H_cut. Then
\[
  R_{\rm f+s,K}(N)\ \ge\ 8/3-1.310322675 + 1.18\,b_s - o(1),
\]
with a scalar additive error independent of b_s. In particular liminf along the original fixed tower is >1.3563, and the same lower bound applies if b_s diverges (with the positive displayed growth term retained). No restriction on the mass of tiny gaps is needed. This is a joint selected subfamily lower bound, NOT a monotonic sign claim for the increment of each selected physical word or for the difference between this selection and the old one.

## Prefix and far transfer remain uniformly paid

The native short power estimate implies Σ_{r=1}^{L_N} ||D×V^r D×||=O(N^-1/2), since each compression is diagonal with entries (U^r)_{xx} conj((U^r)_{yy}). Same Fejér argument as the far theorem gives ||M(I)||≤C/L_N uniformly for every arc of length at most 1/(L_N+1); hence ||B_mid||=O(1/L_N), and the previous far inverse-square estimate is unchanged. Before deletion of the prefix,
\[
 C(z)=\frac{B}{1-z}+\int_s\frac{M(dθ)}{1-ze^{iθ}}
       +\int_f\frac{M(dθ)}{1-ze^{iθ}}+B_{\rm mid}.
\]
It is accretive with Re C≥I/2. For each r≤K_N, the deleted contact coefficient is D×V^r D×−∫_mid e^{irθ}M(dθ). Thus the prefix difference in disk supremum norm is O(N^-1/2+K_N/L_N), the cut inverse remains uniformly bounded, and the normalized first-return band changes by o(1) with a uniform radial pairing. The raw cut band changes by zero from prefix deletion because m≥5N/4. What matters in this argument is the norm of the OMITTED MIDDLE measure, not the normalized trace size b_s of the retained tiny measure.

After freezing tiny phases (next section), the far transfer is precisely the previous one with B replaced by B′=B+B_s and with B_mid replacing B_n. The frozen exact contact C♭ is still uniformly accretive. The effective comparison is
\[
 C_e=A+zB′/(1-z),\quad A=I-B_f/2+(i/2)\int_f\cot(θ/2)M(dθ),\quad
 A+A^*-B′=I+B_{\rm mid}.
\]
The transfer error is O(|1-z|[(L_N Δ_N²)^-1+L_N]) in the narrow arc and o(1) after canonical radial pairing, as in the previous far proof. In detail let η_N=(N L_N Δ_N²)^-1+L_N/N, a_N=η_N^-1/2, take z=e^-1/N e^{iα}; for |α|≤a_N/N the difference of the two first-return inverses is O(a_Nη_N), since a_N/(NΔ_N)≤√(L_N/N). Outside the arc the radial Fourier pairing kernel has L¹ tail O(a_N^-1) by two finite differences and the inverse norms are uniformly bounded. All constants are independent of b_s. The contact far band itself remains o(1) by the same shifted far-kernel tail argument; no part of the tiny raw band is hidden in this error.

## Relative microscopic freeze, with trace-weighted loss

At z=r e^{iα}, r=e^-1/N, put h(z)=(1−r²)/(2|1−z|²). For |θ|≤ε/N,
\[
 \left|(1-ze^{iθ})^{-1}-(1-z)^{-1}\right|
 \le \frac{ε}{1-ε}h(z).
\]
Indeed r|θ|/|1-z|≤ε/(N(e^{1/N}−1))≤ε, and 2r/(N(1−r²))=1/(N\sinh(1/N))≤1. Also the true and frozen real parts are both ≥I/2+h(z)B_s/(1+ε)^2: the nonconstant scalar real part is exactly (1−r²)/(2|1−ze^{iθ}|²), and |1−ze^{iθ}|≤(1+ε)|1−z|. Positivity supplies the relative bilinear bound on their difference. Thus C^-1−C♭^-1 has operator norm ≤2(1+ε)^2 ε/(1−ε) uniformly, with no bound assumed on N||B_s||. More useful here is the trace version:
\[
 \|C^{-1}-C_\flat^{-1}\|_1
 \le 4 \epsilon h(z)\operatorname{Tr}B_s/(1-\epsilon).
\]
This follows from the resolvent identity, each inverse norm ≤2, and the triangle inequality for the trace norm of the positive-measure integral. Since h(z)≤(1+r)/(2(1−r))≤N+1, the normalized error is at most 4ε(1+1/N)b_s/(1−ε), times the radial tent's L¹ norm. The bound is exact for every N, even when b_s grows.

The required L¹ norm is <73 with normalized Haar circle measure and for every N. Write g(t)=e^t w(t); F_{N,r}(α)=Σ_m g(m/N)e^{-imα}, with g=0 outside the physical tent. Let f(s)=w(3/2+s)=512∫_0^{1/4}(v−|s|)_+dv. Then e^s(v−|s|)_+=h_v*h_v(s), h_v(s)=e^s 1_{[-v/2,v/2]}(s). Fourier product and Parseval give (2π)^-1∫|ĝ(ξ)|dξ≤512 e^{3/2} ∫_0^{1/4} sinh(v)dv =512e^{3/2}(cosh(1/4)−1)<73. Elementary directed constants e^{3/2}<9/2 and cosh(1/4)−1<63/2000 suffice (e<49/18 by degree-four series and geometric tail; first cosh term 1/32 with remainder ≤(1/6144)/(1−1/480)). For the lattice alias, g′ has bounded variation, so ĝ=O((1+|ξ|)^-2). Exact Poisson identity F_{N,r}=NΣ_{k∈Z} ĝ(N(α+2πk)) follows by absolutely convergent periodization and comparison of circle Fourier coefficients. Taking the triangle inequality and integrating gives the same L¹ bound. This proof includes the odd-N half-integer physical tent center without rounding or sign assumptions. Therefore freezing costs ≤292ε(1+1/N)b_s/(1−ε), with no separate additive constant.

## Uniform scalar whole-tent bound and positive retained tiny mass

Every crossed coordinate is scalar. Write a=A_x, b=B′_x, q=b/|a|², s=1−b/a. Since 2 Re a−b=1+(B_mid)_x≥1, we have 0≤q≤1 (as |s|²=1−(2 Re a−b)q), and the frozen first-return coefficient satisfies
\[
 |[z^m]H_e| = q\,|s|^{m-1}\le q e^{-(m-1)q/2},\qquad m\ge1.
\]
There is no b upper assumption and no mixing of different coordinates. The whole canonical weighted band on every coordinate is bounded by the supremum over q∈[0,1] of this envelope summed against w. For y=Nq/2, uniform Riemann sums on compact y give 2y∫w(t)e^{-yt}dt; on y≥Y the envelope is ≤2y W_N e^{-(5/4−1/N)y} uniformly, W_N=N^-1Σw→8/3, hence tends uniformly to zero as Y→∞. Here is a directed upper bound on the supremum. Set \(t=3/2+s\) and normalize \(w(t)\,dt\) to a probability measure. Symmetry and \(\mathbb E[s^2]=1/160\), with \(|s|\le1/4\), give
\(\mathbb E\cosh(ys)\le 9/10+(1/10)\cosh(y/4)\) by the power series. It follows that
\[
 2y\int w(t)e^{-yt}\,dt\le
 F(y)=\tfrac{16}{3}y e^{-3y/2}\bigl(\tfrac9{10}+\tfrac1{10}\cosh(y/4)\bigr).
\]
For \(0\le y\le3/4\), maximize \(y e^{-3y/2}\) at \(2/3\), then use the increasing factor at \(3/4\). For \(3/4\le y\le4/5\), use the decreasing \(y e^{-3y/2}\) at \(3/4\) and the increasing factor at \(4/5\). For \(y\ge4/5\), the logarithmic derivative is at most \(1/y-5/4\le0\), since the second factor has logarithmic derivative at most \(1/4\). Use
\(\cosh u\le1+u^2/[2(1-u^2/12)]\) for the two small positive arguments, \(e>271828/10^5\), and the degree-ten positive Taylor polynomial at \(9/8\) for a lower bound on \(e^{9/8}\). The rational upper guards for the first two intervals are respectively below \(1.310322675\) and \(1.301215819\). This bound is uniform for all actual b′, including a divergent aggregate b_s.

The raw stationary band is W_N exactly. The true raw tiny band is ≥W_N cos(7ε/4) b_s because its trace measure is reflected by a↔b and m≤7N/4. It was never replaced by a stationary pole in this raw calculation. After paying all inverse errors and the raw far tail,
\[
 R_{\rm f+s,K}(N)\ge W_N-1.310322675
     +\left(W_N\cos(7ε/4)-\frac{292ε(1+1/N)}{1-ε}\right)b_s-o(1).
\]
The parenthesis is eventually >1.18: its limiting value is at least (8/3)(1−(7/800)^2/2)−292/199>1.19. Replace the coefficient by 1.18 **before** sending W_N to its limit in only the separate bounded baseline. This avoids an invalid additive o(1)×b_s if the microscopic close-pair count grows. The numerical baseline 8/3−1.310322675>1.3563 follows directly.

With the common cutoff, write \(C_{\rm all}\) for the full contact function and \(H_{\rm all}=I-C_{\rm all}^{-1}\), and use a subscript \(s\) for the selection of this theorem. The exact coefficient identity
\[
 (C_{\rm all}-I-H_{\rm all})-(C_s-I-H_s)+H_{\rm all}
  = (C_{\rm all}-C_s)+H_s
\]
shows that the two remaining terms cannot be signed independently by the present bound. It also describes the full residual without introducing a different statistic. On the full contact function the common cutoff changes the first-return band by \(o(1)\), by the same prefix estimate with no omitted mass.

No assertion on interactions involving at least one middle spectral contact, nor on the uncut all-contact first-return band. Nonzero gaps in (1/(200N),Δ_N) are the remaining open window for this selected-sum comparison; this paper-small fixed core cannot erase the certified lower bound when fully included with all its selected interactions.
