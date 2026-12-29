# Arbitrary joint-phase two-positive suppression by two-sided purity on actual near-full compatible codes

Use the original literal physical map, N=41^n, tau=10^-80, true full-box winding loops W_l(0), R=floor(b_* N^(1+10^-62)). The exact balanced four-leg polynomial-rank small-set expansion input is d9a99265c65c80137c633c1c1e861afb5c4a51cd4b4ad16d7e784b28ed1dce61 (coherent/native_balanced_holonomy_polynomial_rank_small_set_expansion.md), (1). The actual geometric prefix and signed two-positive code premises are 1d143f1f, a1ee16f7, and ae93b1c76d04ccb4203d288151dc1ecf0e6f5a41139b8189a35927809cdd1cdf. This companion retains a polynomial deficit even with a completely arbitrary joint phase, not just factorized phases.

Put Hpair=H_N⊗H_N, V_l=W_l⊗W_l and Ψ(A)=E_l V_l A V_l*. From d9a99265, there exist fixed a,η>0 such that for every sufficiently large tower level, any equal-rank projections P,P' on Hpair with rank d<=D_N=floor(N^a) satisfy Tr(P' Ψ(P)) <=(1−η)d. This is the actual full-box channel, and no global balanced rank-N² gap is assumed.

**Claim.** There exist c,C>0 such that any product of k>=C log N independent true full-box two-positive pulses, with arbitrary fixed intervening two-positive unitary operators, has for all unit input/output vectors x,y on Hpair
  E |<y, V_product x>|² <= C D_N^(-1).                                   (1)
Consequently for any arbitrary joint coefficient A(l_1,...,l_k) of modulus at most one (allowed to be chosen after all indices are known),
  || E A V_product ||op <= C D_N^(-1/2).

The same joint coefficient assertion holds for conditional prefix averaging of the actual two charted compatible returns of ae93b1c7, at one or two arbitrary clocks m_1,m_2 in fixed [a_0N,b_0N], with the same code entropy bound H m_min−O(m_min loglogN/logN+log²N). Its first k=O(log N) gaps and end guard are widened by O(log N) with a large fixed margin. For each fixed suffix and ALL joint |A|<=1 on the free prefix indices,
 || E_prefix A ( Vhat_(xi_1,m_1)⊗Vhat_(xi_2,m_2) ) ||op = O(N^(-a/2)).       (2)
In particular this is a genuine small **joint-phase** signed matrix moment on actual compatible turns. Taking ordinary scalar traces costs N²; (2) is not an O(1) bound on the unnormalized arbitrary-phase scalar. The much stronger arbitrary inverse powers for factorized phases remain the separate ae93b1c7 result; no replacement of those phases by jointly chosen ones in its product proof is made.

## 1. Small-set expansion and two-sided pure-density mixing after logarithmically many independent pulses

Work in **unnormalized** Hilbert–Schmidt norm. Let A be any PSD trace-one density on Hpair and B=Ψ(A), also PSD trace one. Take separate orthonormal eigenbases with eigenvalues u_i,v_j>=0. Set p_ij=E_l |<e'_j,V_l e_i>|². It is bistochastic by actual unitarity, and the exact nonnegative energy identity is
 E := Σ_ij p_ij (u_i-v_j)²
     = Tr A²+Tr B²−2 Tr(B Ψ(A)) = ||A||HS²−||B||HS².                       (3)
For any row/column index sets I,J of sizes h,k<=D_N, their mutual flow is at most min(h,k,(1−η)max(h,k)): enlarge the smaller exact spectral subspace to the larger rank and use the equal-rank input. Here if I or J empty the same assertion is immediate. Therefore their crossing flow is
 h+k−2 Σ_(i∈I,j∈J)p_ij >= (η/2)(h+k).
This follows for h<=k by considering h<= (1−η)k or h>(1−η)k separately; the stronger η(h+k)/(2−η) lower at the crossover is harmless.

The trace-one property (not just HS normalization) allows the lower truncation level t0=1/(D_N+1). Put x_i=(u_i−t0)_+, y_j=(v_j−t0)_+. At most D_N indices on either side are strictly positive. Integrating the crossing bound over the level sets of x_i² and y_j² (finite coarea identity) gives, with T=Σ x_i²+Σ y_j²,
  (η/2) T <= Σ_ij p_ij |x_i²−y_j²|
            <= [Σ p_ij(u_i−v_j)²]^(1/2) [2T]^(1/2).
The second step is Cauchy, using |x_i-y_j|<=|u_i-v_j| and the bistochastic row/column sums. If T=0 no division is needed; otherwise E>=η² T/8. Since for every u>=0, (u−t0)_+²>=u²−2t0 u and Tr A=1, we have
  E >= c (||A||HS²−2/(D_N+1)),   c=η²/8.
Therefore
  ||Ψ(A)||HS² <= (1−c)||A||HS²+2c/(D_N+1).                                 (4)
This inequality applies to **every** trace-one positive matrix, not just an artificially rank-bounded intermediate. Fixed unitary conjugations preserve trace and HS norm. The same (4) holds for the adjoint channel Ψ*: its equal-rank projection expansion is identical because Tr(P' Ψ*(P))=Tr(P Ψ(P')), with the two projections exchanged. For each half of a product of length k>=C log N (increase C by a factor two), iterate (4) in the forward and backward directions, beginning respectively with pure densities |x><x| and |y><y| of squared norm one. Write V_product=V_right V_left, with the two products independent through the disjoint chosen labels and any intervening fixed unitary factors absorbed into these products. The forward and backward mean densities are
  ρ=E_left V_left |x><x| V_left*,   σ=E_right V_right* |y><y| V_right .
Both satisfy ||ρ||HS²,||σ||HS² <= (1−c)^floor(k/2)+2/(D_N+1)=O(D_N^-1). By independence and cyclicity,
  E |<y,V_product x>|² = Tr(ρσ) <= ||ρ||HS ||σ||HS = O(D_N^-1).
The arbitrary joint coefficient estimate follows by Cauchy–Schwarz, giving the square root O(D_N^-1/2) for every fixed unit x,y, then op norm duality. This is stronger than testing a single forward density against an unmixed output projector. The estimate is uniform before taking the supremum over x,y and A. No conditional probability amplification or independence of the phases is required.

## 2. Transfer to actual near-full compatible codes

Use the exact ae93b1c7 chronological geometric code with k increased, if needed, to at least C log N from (4). Widen the first k gaps by (2D_0+10) log_lambda N as there, with D_0 chosen large enough to dominate a/2; choose the same finite/infinite end guard for both clocks. Fix any suffix. Per tuple, the true charted two-positive product differs in ordinary operator norm by O(N^-D_0) from fixed unitary factors, the first k independent expected-product pulses U^(t_i) W_(k_i) U^(-t_i) in positive tensor form, and the **fixed exact** suffix. The identity of each compatible chart, finite/infinite comparison, small final stable correction, and code injection are exactly those checked in ae93b1c7; they depend on the min clock and not on any chosen coefficient A. The code entropy is unchanged apart from the same O(log² N) widened spans.

For each fixed suffix, apply (1) to the genuine independent prefix approximation on Hpair, with all its fixed left/right and intervening unitary factors. The exact two-positive tensor comparison has uniform op error O(N^-D_0); multiplying by any joint coefficient of modulus at most one and averaging costs no amplification. Therefore its arbitrary joint coefficient norm is O(D_N^-1/2+N^-D_0)=O(N^-a/2). This proves (2). The joint phase can depend on the complete fixed suffix and may be chosen after seeing all free prefix labels, unlike the factorized theorem. It does not evaluate the original pin, nor imply Haar 2-design/high rank balanced mixing. The pure scalar comparison can remain large after the dimension-N² trace price.
