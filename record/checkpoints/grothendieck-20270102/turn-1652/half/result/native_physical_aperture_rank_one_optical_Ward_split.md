# Exact rank-one optical Ward split and evaluation of the positive native Heisenberg return term
This is a scoped native advance toward missing local Haar reflection stationarity of 73583225/758071db. It identifies the actual signed triple-trace obstruction and evaluates the positive local diffractive overlap term at proportional physical clocks. The full stationarity and J₂ limit are NOT established.

## 1. Exact finite phase derivative and Haar average
Let p_m=Tr U^m, R_v(φ)=e^{iφ vv*}, p_m(φ)=Tr(R_v(φ)U)^m. Direct differentiation of the finite product and cyclicity give for m≥1
    p_m'(0)=i m v*U^m v,
    p_m''(0)=−m v*U^m v−m Σ_{j=1}^{m−1}(v*U^j v)(v*U^{m−j}v).
The second sum arises from ordered pairs of differentiated factors: for each cyclic separation j there are exactly m ordered positions. Thus
    (|p_m|²)''=2m²|v*U^m v|²−2m Re[conj(p_m)(v*U^m v+Σ_j(v*U^jv)(v*U^{m−j}v))].
For Haar v∈PH rank r, the exact sphere covariance gives
    E(v*Bv)=Tr(PB)/r,
    E(v*Bv)(v*Cv)=[Tr(PB)Tr(PC)+Tr(PBPC)]/[r(r+1)].
Write t_j=Tr(P U^j), h_m=Tr(P U^m P U^−m)≥0, s_{j,m}=Tr(P U^j P U^{m−j}). Then the complete local Haar second Ward is
    E (|p_m|²)'' =
      2m/[r(r+1)] { m(|t_m|²+h_m)
         − Re[conj(p_m)((r+1)t_m+Σ_{j=1}^{m−1}t_j t_{m−j}+Σ_{j=1}^{m−1}s_{j,m})] }.      (1)
This is exact at any N and no semiclassical approximation is used.

For P=I, t_m=p_m, h_m=N, s_{j,m}=p_m. It simplifies to
    E_full Haar (|p_m|²)''
       = 2m/(N+1)[m−|p_m|²−N^−1 Re(conj(p_m) Σ_{j=1}^{m−1}p_j p_{m−j})].              (2)
In particular even if one knew pair-level stationarity, the compensating term at proportional clocks m>N is a genuine signed THREE-trace convolution; it must not be discarded. For Haar U the expectation of (2) is zero by Haar left invariance. The literal fixed U is not assumed to be Haar stationary. This formula applies to the actual weighted canonical window via linearity in finite m; no infinitesimal interchange with the original weak target is presumed.

## 2. Positive diffractive Heisenberg return is evaluated
Use the actual native hard aperture P of 62959c7c/05a2bfb2, a=r/N (exact rank fraction), T=c logN, and relative time-average defect σ=a^−1||K_T(P)−aI||_{2,N}. The actual short-time estimate is strong enough that σ/√a→0 (inverse iterated-log a and polyloglog numerator). We prove uniformly for any fixed nonnegative smooth compactly supported clock profile f on a positive proportion of N,
    (1/N)Σ_m f(m/N) h_m = a² N ∫ f(t)dt + o(a² N).                  (3)
For proof, write q=P−aI, so h_m=a²N+Tr(q U^m q U^−m), q normalized HS norm ≤√a. Let F_N=1/N Σ_m f(m/N) U^m q U^−m. Replace q inside each conjugate by T^−1Σ_{s<T}U^s q U^−s; its HS norm ≤aσ because the norm of the forward average is identical to that of backward K_T after conjugation. Reindexing m→m+s changes the coefficients by average ℓ¹ ≤C_f T/N (mean-value derivative and compact support), so
    ||F_N||_{2,N} ≤ C_f aσ + C_f (T/N)√a.
Therefore absolute averaged correlation ≤N||q||_{2,N}||F_N||_{2,N} 
    ≤C_f N a^{3/2}σ+C_f a T=o(a²N).
The Riemann sum constant term matches ∫f; (3) follows. This proves an actual positive local return/overlap control at Heisenberg clocks WITHOUT any long-time Egorov or microscopic eigenphase assumptions. It is the true positive swap contraction in the Haar local probe second derivative, not a scalar signed trace surrogate.

For canonical w and term m² h_m in (1), use f(t)=t²w(t) (compact piecewise smooth Lipschitz suffices for the Abel difference). Then its contribution to the normalized second derivative N^−2Σ w E (|p_m|²)'' is
    2/[N² r(r+1)] Σ_m m² w(m/N) h_m
       = 2 (N/(N+o(N))) ∫ t² w(t)dt + o(1)
       = 2 ∫ t²w(t)dt + o(1).
Here Σ m²w h ≈ N³·a²N∫t²w=a²N⁴∫t²w, denominator ≈a²N⁴. This is precisely the positive Haar optical source term in that derivative. The remaining terms are signed and no analogous scalar bound is inferred.

## 3. Exact spatial aperture twirl removes one linear scalar error, but not the needed covariance
Take an aperture construction covariant under ordinary finite Weyl translations: P_c=W_c P_0 W_c*, c ranges over N² discrete physical mesh translations of its center. Anti-Wick coherent covariance and spectral threshold ensure this exact covariance, with same rank r. Irreducible Weyl twirl gives (1/N²)Σ_c P_c=a I exactly. Thus center averaging t_m(P_c)=a p_m exactly, not a scalar approximation from relative QE. Let ordinary normalized Weyl coefficients b_k=tr_N(W_k*P_0), so b_0=a. On the finite residue chart with appropriate unit Weyl phases, twirl orthogonality yields
    avg_c |t_m(P_c)|²=a²|p_m|²+Σ_{k≠0}|b_k|² |Tr(W_k U^m)|²,
    avg_c t_j(P_c)t_{m−j}(P_c)
       =a²p_j p_{m−j}+Σ_{k≠0}|b_k|² Tr(W_k U^j) Tr(W_k* U^{m−j}),
    avg_c s_{j,m}(P_c)
       =a²p_m+Σ_{k≠0}|b_k|² Tr(W_k U^j W_k* U^{m−j}).
(The b_k conjugation follows from P self-adjoint, and residue alias phases cancel between opposite Weyls. Can use a fixed finite orthonormal Weyl basis and its actual adjoints.) These are actual finite identities, not an independence approximation. ∑|b_k|²=a by projection trace, so nonzero coefficients have total a−a². The center twirl cancels the linear t_m deviation of (1) exactly but leaves positive marked covariance and signed two-insertion/triple trace sectors. Orthogonality only gives Σ_k|Tr(W_kU^m)|²=N², too weak at proportional clocks to remove these terms. The actual model-specific W6 marked phase interference is precisely what this Ward requires.

## Scope
(3) evaluates one genuine positive Heisenberg-scale source in the native local reflection generator. The missing signed balance in (1)/(2), or an equivalent bounded-ratio small-phase Ward with native phase cancellation and required UI, is indispensable before claiming rank-one stationarity/Sine₂/J₂. The exact d297/735 induction intertwining and 758071 physical-Haar kernel localization survive, but the rigid comparator 5a1a1e0c demonstrates that their abstract ingredients cannot force cancellation of these signed terms.
