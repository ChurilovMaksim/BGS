# Quantitative evacuation of all subpower Weyl scales for integer native spectral self-translation

This is a quantitative companion to native_transport_cycle_weyl_escape.md (SHA 24cb901299adab1f61521cad13554557c7d015e860091caddf930425b77c5e57). It is about original U_N, not independently marked histories.

Fix integers p>=1 and k!=0. At each N take the optimal inverse eigenbasis permutation Q_N defined in that companion, write T=T_{p,N}<1, and take any integer m (allowed to vary arbitrarily with N). Set X=Q_N^k U_N^m. For sufficiently large native N there are constants C_k,c_*>0 independent of N,T,m,R such that for every 1<=R<=N^{1/28},
  ||P_{0<|u|_infty<=R} X||_{2,N}
   <= C_k [ (log(2+R)/log N)^{1/2} + N^{-1/3} ].       (1)
Here P denotes orthogonal normalized Hilbert--Schmidt projection onto the indicated ordinary centered Weyl basis. Adding the constant mode adds at most T/p to the norm, by (2) of the previous companion when N>p|k|/(1-T). Thus along a transport-vanishing subsequence every R_N=N^{o(1)} Weyl box carries o(1) squared mass, uniformly in m, while the full norm is one. Furthermore for sufficiently small absolute fixed delta>0 the radius N^delta box carries at most a fixed fraction strictly below one (for instance 1/2 in norm after making C_k sqrt(delta) < 1/4). This is genuinely at polynomial scales and does not assume compact Weyl regularity.

Proof. Retain the actual finite Fourier kick A=Op_N(g) and exact metaplectic covariance of FM-016. The ordinary Weyl sine commutator with iNA differs from the corresponding fixed first-order classical Hamiltonian generator, in operator norm for any smooth symbol b, by
   C N^{-2} sum_l (1+|l|)^3 |bhat_l| <= C N^{-2} ||b||_{C^6}.
To see this use |sin x-x|<=|x|^3/6 termwise with the finite kick Fourier support and uniform unit norm of every integer-lift Weyl operator. Fourier tails of C^6 symbols in dimension two have enough absolute summability for the displayed weighted bound. The ordinary signs are included by the exact integer-lift product formula; no alias-phase removal is used. Duhamel for the fixed kick time, then exact cat Egorov, gives the one-step estimate O(N^-2 ||b||_{C^6}), in the actual F convention U^* Op(b) U near Op(b composed with F). Fixed-time Hamiltonian transport is bounded on C^6 uniformly over its fixed time interval. Composition by the fixed smooth F is a bounded linear operator on C^6, so ||b composed with F^j||_{C^6}<=C exp(C j)||b||_{C^6}. Iterating the norm Egorov estimate by unitarity therefore gives
   ||Ad_U^j Op_N(b)-Op_N(b composed with F^j)||_op
       <= C N^-2 exp(C j)||b||_{C^6},                  (2)
where Ad_U denotes U^*(.)U. This supplies a uniform bound even when the tested symbol grows in frequency, with all growth accounted for by its seminorm.

For any smooth b, truncate to |u|_infty <=floor(N/3). Distinct retained labels are orthonormal in normalized HS, so the low part has exactly the L² norm of the Fourier truncation. The discarded part has HS norm bounded by its absolutely summable coefficient tail, at most C N^-1 ||b||C^6 (a deliberately weaker bound than the direct N^-4 tail). Consequently
   ||Op_N(b)||_{2,N} <= ||b||_{L²} + C N^-1 ||b||C^6.  (3)

The actual area measure of F has exponential Hölder correlation decay, as recorded with the mixing finite Gibbs coding justification in native_hamiltonian_heisenberg_transport.md and the maintained TRACE651 fixed-window Ruelle mechanism. We only need the resulting standard smooth estimate for mean-zero observables:
   |<a, a composed with F^d>_{L²}| <= C e^-gamma d ||a||C^1²,
with positive fixed gamma (C^1 dominates the Hölder norm in that classical statement). This estimate applies to complex a by real/imaginary decomposition. Measure invariance gives the trivial bound ||a||L²² instead. If a has mean zero, Fourier support |u|_infty<=R, and ||a||L²=1, Cauchy--Schwarz in the O(R²) Fourier modes gives ||a||C^1<=C R² and ||a||C^6<=C R^7. For H>=1 and b_H=H^-1 sum_{j=0}^{H-1} a composed with F^j the double correlation sum then gives
   ||b_H||L²² <= C H^-1 sum_{d>=0} min(1,C R^4 e^-gamma d)
                <= C log(2+R)/H.                      (4)
The last step splits at the integer ceiling of gamma^-1 log(C R^4), and sums the geometric tail. This bound holds uniformly on the entire bandlimited unit sphere, avoiding counting each Fourier label separately.

Take H=floor(c log N) with c>0 sufficiently small that all exp(C H) in (2)-(3), including the C^6 norm of b_H, are bounded by C N^{1/4}. With R<=N^{1/28}, ||a||C^6<=C N^{1/4}. From (2)-(4),
   ||H^-1 sum_{j<H} Ad_U^j Op_N(a)||_{2,N}
       <= C sqrt(log(2+R)/H) + C N^-1/2 .
All retained original Weyl labels are distinct, so ||Op_N(a)||_{2,N}=1. The previous companion's commutator bound for X gives ||Ad_U X-X||_{2,N} <= sqrt(4pi |k|(p+1)/N) regardless of m. By telescoping adjoint iterates and normalized HS duality,
   |<X, Op_N(a)>_{2,N}|
     <= ||H^-1 sum_{j<H} Ad_U^j Op_N(a)||_{2,N}
             + C_{p,k} H N^-1/2 .
Since H is logarithmic, the final term is O_{p,k}(N^-1/3). Taking the supremum over all such polynomials a, precisely the unit sphere of the nonconstant Weyl projection, proves (1).

Scope. This quantitative native theorem also holds for any normalized-HS norm-one matrix with normalized-HS commutator residual O(N^-1/2), regardless of whether it is an optimal permutation, in the nonconstant projection. The constant control and nonzero winding are specific to the optimal permutations. The upper bound does not exclude mass at polynomial or macroscopic Weyl frequencies, does not rule out rough nonzero-index almost-commutants, and is not a proof of crystal exclusion. No uniformity in the vanishing kick parameter is used; all classical constants are for the fixed literal map.
