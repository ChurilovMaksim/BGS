# Superexponential conditioning barrier for signed microscopic heat filters of any narrow plateau band

**Scope.** This is an exact universal kinematic obstruction for all finite unitary starting matrices, including the native start, not a proof of failure of native universality. It extends the positive-mixture obstruction in reciprocal clock heat by allowing arbitrary finite *signed* heat mixtures. It shows that forcing universal exact CUE by bounded-positive-microtime signed extrapolation is catastrophically ill-conditioned. It does not assert that a specific native cancellation must use this method.

Fix 1<a<b<infinity with b−a<1, and B>0. For every integer N sufficiently large, put I_N={m≥1:aN≤m≤bN}. Let η_m be arbitrary finite real signed measures supported on [0,B/N], set η_m=0 outside I_N, and w_m=η_m([0,B/N]). Let P_t be normalized unitary group heat as in the two-hole formula. If

 F(U)=sum_{m in I_N} integral P_t |Tr U^m|² η_m(dt)

is constant on all U(N), then there exist c,C>0 depending only on a,b,B such that

 ||η_m||_TV ≥ |w_m| (N/C)^{cN}  for EVERY m in I_N.                 (1)

For arbitrary prescribed real w_m (no sign condition), there exist explicit η_m with the same support and mass for which F is its Haar value exactly, with

 ||η_m||_TV ≤ |w_m| (CN)^{2N−2}.                                  (2)

In particular the optimal total variation cost for a nonzero fixed bounded-width plateau filter, relative to sum |w_m|, grows exp(Theta(N log N)). This applies to the canonical tent-square support [5/4,7/4] and weights including N^-2 normalization. No comparable conclusion follows for a filter required to be constant only on the single native U_N. We do not exclude nonkinematic physical estimates, or filters of unbounded allowed heat horizon.

## Proof of lower bound (elementary consecutive-block estimate)

The exact all-clock two-hole coefficient algebra gives for every edge of clocks m,n (positive integers, 1≤|m−n|≤N−1 and m+n≥N+1) the equality

 ∫ exp(−mn t/N) η_m(dt)=∫ exp(−mn t/N) η_n(dt).                   (3)

This follows from Haar orthogonality of the nonconstant sorted two-hole alternants: the same mode appears at exactly clocks m,n with opposite sorting signs and common Casimir rate mn/N. For plateau m,a>1 and lower neighbors n≥m−N+1, the m+n bound is automatic. Since η_n=0 outside I_N, equality forces the left side to be zero for ALL n outside I_N in [m−N+1,m+N−1]. In particular the consecutive lower block

 n=m−N+1,...,ceil(aN)−1

has length L=ceil(aN)−m+N−1≥(1−(b−a))N−1; for large N put L≥c_0 N>0. It consists of positive indices n0,...,n0+L−1, n0=m−N+1≥c_a N and n0≤bN. (If b−a=1 the analogous upper block can still be used with a smaller bound, but we need only strict width <1.)

Push η_m forward to the real variable x=exp(−m t/N). Its support lies in [exp(−bB/N),1], so y=1−x∈[0,bB/N]. It has mass w_m and annihilates x^{n0},...,x^{n0+L−1}. The polynomial

 Q_L(x)=x^{n0} sum_{k=0}^{L−1} binom(n0+k−1,k) (1−x)^k

is in the span of precisely those L monomials. Its difference from 1 is the positive tail of the binomial series for (1−y)^(-n0), multiplied by x^{n0}≤1. For y≤bB/N, the ratio of successive tail terms at k≥L is y(n0+k)/(k+1)≤(bB/N)(1+b/c_0), hence ≤1/2 for large N. Moreover binom(n0+L−1,L)≤2^{n0+L−1}≤2^{(b+1)N}. Thus

 sup_x |1−Q_L(x)| ≤ 2^{1+(b+1)N}(bB/N)^L ≤ (C/N)^L

with C depending only on fixed parameters, since L≥c_0 N. The annihilation of Q_L yields |w_m|=|∫ (1−Q_L) dη_m|≤||η_m||_TV (C/N)^L. Taking c≤c_0 proves (1). All steps are uniform in m∈I_N and in the choice of finite signed measure, with no atom/location regularity.

## Sharper full exterior-edge bound and stable obstruction

The independent reviewer observed that all outside neighbors may be used. This yields a stronger lower exponent and a quantitative approximation barrier. Set L_N=2N−1−|I_N|=(2−(b−a))N+O(1). Since the width of I_N is <N−1 for large N, every two different band clocks are neighbors. Every m in I_N therefore has exactly L_N exterior neighbors J_m\I_N. For a finite signed filter not assumed constant, let ε=||F−E_Haar F||_{L²(Haar)}. Then the coefficient at any one exterior two-hole mode is exactly the corresponding Laplace transform of η_m (up to sign). Orthonormality gives modulus ≤ε, including for nonconstant F.

Order those exterior neighbors n_1<...<n_L and put y_i=n_i/N, L=L_N. Each y_i lies in (0,b+1]. For any fixed t∈[0,B/N], interpolate f_t(y)=exp(−mty) at these L nodes and evaluate at y=0. With Lagrange coefficients c_i=prod_{j≠i}(−y_j)/(y_i−y_j), independent of t, elementary repeated Rolle's theorem gives the interpolation error

 |1−sum_i c_i exp(−mn_i t/N)| ≤ (bB)^L prod_i y_i/L! ≤ (C/L)^L.

Indeed f_t is L-times continuously differentiable on the full real interval from 0 to y_L, and its L-th derivative has modulus at most (bB)^L there. For completeness, subtract the unique degree <L interpolant and a scalar multiple of prod_i(y−y_i) chosen to vanish at 0; L sequential applications of Rolle give this displayed bound with derivative evaluated at some interior point. The factorial inequality L!≥(L/e)^L follows by integrating log x from 1 to L.

The coefficients satisfy |c_i|≤[(b+1)N]^{L−1}/[(i−1)!(L−i)!], because the integer nodes are distinct and |n_i−n_j|≥|i−j|. Summing and using L≥cN gives sum_i|c_i|≤C_1^L. Integrating the interpolation identity against η_m now proves the robust bound

 |w_m| ≤ C_1^L ε + (C/L)^L ||η_m||_TV.                            (1')

Thus exact universal cancellation entails ||η_m||_TV ≥ |w_m|(L/C)^L, with the full exterior cardinality rather than only one contiguous block. Approximate cancellation to an L²(Haar) error at most |w_m|/(2 C_1^L) still requires at least (|w_m|/2)(L/C)^L total variation. This is not a polynomial-error no-go; the stated exponentially small error scale is essential to this estimate. The original upper construction remains valid, and combines with (1') to give exp(Θ(N log N)) conditioning even for signed mixtures across band clocks.

## Explicit upper construction

For each plateau m let J_m={m−N+1,...,m−1,m+1,...,m+N−1}, ℓ=2N−2. Let δ=B/(Nℓ), r_n=exp(−δ mn/N), and normalize the degree-ℓ polynomial

 H_m(z)=prod_{n∈J_m}(z−r_n)/(1−r_n)=sum_{j=0}^ℓ c_{mj} z^j.

Define η_m=w_m sum_{j=0}^ℓ c_{mj} δ_{jδ}, where δ_{u} denotes point mass at time u. Then H_m(1)=1 and H_m(r_n)=0 for all neighbors, so every nonconstant heat character in the sum cancels (indeed vanishes individually) by (3). The total variation equals |w_m| sum_j |c_{mj}|; because every root r_n is positive, the coefficients before multiplying w_m alternate and have no within-coefficient cancellation. Hence this is |w_m| prod_n (1+r_n)/(1−r_n). Uniformly for m∈I_N, n∈J_m, λ_n=mn/N is between c_{a}N and C_b N, while δ=B/(Nℓ). Thus δλ_n lies between c/N and C/N. The bound 1−e^-z≥z/2 for 0≤z≤1 gives each factor ≤C'N. This proves (2). The number of nonconstant rates is exactly 2N−2 at all m≥N; no issue with parity, real phases, or coincident spectral roots. Finite signed filtering recovers the constant Haar value, but only at very large cancellation cost; these measures are mathematical extrapolation weights, not physical probability laws.

## Verification boundaries

No numerical or Lean check proves the analytic asymptotic. Direct dependency: two-hole full heat expansion and edge coefficient algebra of exact reciprocal-clock heat theorem. The elementary binomial expansion and finite polynomial construction are included in full; no external theorem is needed. The ratio estimate is for N sufficiently large with constants depending on a,b,B. The only approximate-constancy conclusion is the explicit exponentially small L²(Haar) error estimate (1'); neither it nor the exact theorem evaluates native BGS.
