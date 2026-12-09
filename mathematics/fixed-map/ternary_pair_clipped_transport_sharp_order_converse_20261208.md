# Complete pair convergence characterizes the square-root-log order of optimal clipped transport from the bare ternary grid (necessary two-sided bound)

8 December 2026. A converse *bound on transport size*, not a criterion sufficient for pair convergence. Together with the projected quotient lower, the exponent 1/2 on the logarithm is sharp and universal under complete factorial-pair convergence. Nothing here assumes the actual fixed-coupling propagator satisfies this convergence.

Let N=3^j, delta=3/4, work on the unfolded circle of circumference N with N (unit-weight) points. For a target configuration V_j and the simple bare spectrum B_j let
 C_j(L)=inf_(rotation t, bijection π) N^-1 Σ_a min(dist_circ(a+t,πa),L).
Equivalently one may optimize over transport couplings, since the finite bistochastic polytope has permutations as its extreme points. If the locally unfolded ordered factorial pair measures of V_j converge vaguely to (1−sinc²(πx)) dx, then
 1/sqrt(12π log3) ≤ liminf_(L→∞)(log L)^-1/2 liminf_j C_j(L)
 ≤ limsup_(L→∞)(log L)^-1/2 limsup_j C_j(L)
 ≤ sqrt(1/π²+1/(24 log3)).
Here sinc²(πx) denotes (sin(πx)/(πx))². The lower is [the projected quotient bound](ternary_projected_haar_transport_sqrtlog_pair_only_20261208.md). The upper is new. It is an upper on the cost for every pair-convergent sequence, not merely an example. Optimizers may and generally do depend on L, and the j limit comes first. The claim is exact order, not a sharp multiplicative constant.

## 1. Random-origin counter variance from the pair hypothesis alone

For fixed s≥0 and j sufficiently large that s<N/2, let Y_j(s) count the target in (theta,theta+s], with theta chosen uniformly on the circumference. Its expectation is s by intensity. Its variance is
 Var(Y_j(s)) = s − s² + int (s−|x|)_+ d rho_j(x).
This holds for the ordered distinct-pair measure including all periodic translates and possible distinct-index collisions; endpoint conventions affect only a null set. The test is compact continuous. Hence Var(Y_j(s))→V(s)=s−int_(−s)^s(s−|x|)k(x)dx, k(x)=(sin(πx)/(πx))². For each fixed ℓ, the second moments on 0≤s≤ℓ are uniformly bounded for j large by E Y_j(ℓ)², using monotone counts from the same origin. Thus integrating over s before the limit needs no additional UI hypothesis. Since int k=1,
 V(s)=2s int_s^∞ k(x)dx + 2 int_0^s x k(x)dx
     = (1/π²)log(2+s)+O(1), uniformly s≥0.
Indeed the first term is bounded, sin²(πx)=(1−cos(2πx))/2, and the cosine integral from 1 to s with weight 1/x is bounded by integration by parts. The sinc integral is the elementary Plancherel identity for an interval.

## 2. Finite block matching with a count imbalance

Use the translated ternary hierarchy from the projected-quotient note, and fix K with ℓ=delta·3^K dividing the circle circumference (j≥K+1). Partition into N/ℓ aligned half-open cells of length ℓ. For 0≤s<ℓ the bare count from any cell's left endpoint, excluding it, through position s is independent of the block. Indeed none of the intervening positive site residues 1,…,3^K−1 have ambiguous last digit; all are occupied iff their 3-adic valuation is even. For this prefix write D(s)=count_B(0,s]−s. At s=delta a+v its exact formula is D_K(a)−v, where D_K(3x+b)=b/4−D_K(x). For uniformly sampled s∈[0,ℓ), the K digits are independent uniform on {0,1,2}, v independent uniform on [0,delta). The mean is bounded independently of K and the variance is K/24+delta²/12. In particular
  ℓ^-1 int D(s)² ds=K/24+O(1).
The count of an entire cell is within one of ℓ: at a=3^K−1, D_K(a) equals 1/2 or 0 according as K is odd or even, then the right endpoint adds at most one occupied site after the remaining distance delta. The choice of (left,right] avoids all endpoint duplication.

For a fixed relative rotation of the target write F_B^A(s), F_V^A(s) for the prefix counts in cell A. Pad the restriction with smaller total mass by atoms at the right endpoint until the two masses agree. Match the lists in increasing order; by the one-dimensional inverse-CDF identity the total cost before dropping padding is exactly int_0^ℓ |F_B^A(s)−F_V^A(s)| ds. Discard all padded pairs; the in-cell cost can only decrease. The total number of remaining unmatched points on EACH side after summing cells is (1/2)Σ_A |F_B^A(ℓ)−F_V^A(ℓ)|, since the two global masses are N. Match them arbitrarily across cells, at clipped cost at most L each. This yields a valid bijection even with repeated target points. For uniform relative rotation, the marginal law of each F_V^A(s) is Y_j(s); no independence between cells or prefix lengths is required. Taking expectation and using a rotation no worse than the mean gives the explicit bound
 C_j(L) ≤ [ℓ^-1 int_0^ℓ (D(s)²+Var(Y_j(s))) ds]^(1/2)
          + (L/(2ℓ))(1+sqrt(Var(Y_j(ℓ)))).
Here the cross term vanishes because E(Y_j(s)−s)=0 separately at every s, and the Jensen bound averages s and relative rotation together. No large optimal matching or frozen eigenbasis coupling is postulated.

## 3. Optimizing the scale and a stronger rotation-uniform order statement

Choose K=K(L) as the smallest integer with ℓ≥L log(2+L). Thus L/ℓ=o(1), log ℓ=log L+O(log log L) and K=(log ℓ−log delta)/log3. Take limsup over j for this FIXED K, use §1 and then let L→∞. The display in §2 proves the stated upper constant. In particular the logarithmic square root cannot be strengthened to a higher power by exploiting only the full limiting pair law at every fixed separation, applied to this rotation-optimized clipped metric.

Even if a relative rotation is prescribed rather than optimized, the order upper still holds, with the larger coefficient 1/sqrt(12 log3)+1/π. To see this, choose the coarse partition origin uniformly on the circle, without moving either point set. For 0≤s≤ℓ the true bare prefix discrepancy from an arbitrary z equals D((z+s) mod ℓ)−D(z mod ℓ) up to an error ≤1, accounting for the one possible aligned-cell boundary. For uniformly random z and uniformly random s in [0,ℓ), those two reduced endpoints are independent and uniform, so the mean square of their difference is twice Var(D)=K/12+O(1). The actual discrepancy therefore has L² norm ≤sqrt(K/12+O(1))+1. For the length-ℓ endpoint itself the two D values are equal, and the bare discrepancy is bounded by one. The target's integrated L² norm is bounded by the same averaged sine variance as in §1. The triangle inequality in L², followed by the same padding/rematching bound, proves the rotation-uniform estimate. Thus even a fixed alignment suffices for the sharp exponent of L; the better displayed upper constant uses freely optimized rotation. This is a geometric implication in the pair-law direction, not evidence that the actual fixed τ meets it.

## A smaller upper constant with optimized rotation

Do not apply Jensen across prefix lengths. At each fixed \(s\), use Cauchy–Schwarz over the random relative rotation separately. This gives the in-cell term \(\ell^{-1}\int_0^\ell\sqrt{D(s)^2+\operatorname{Var}(Y_j(s))}\,ds\), with the same unmatched endpoint bound. Take \(j\to\infty\) first at fixed \(\ell\). Under uniform \(s\), \(D(s)/\sqrt{\log\ell}\) tends in law to \(Z/\sqrt{24\log3}\), with \(Z\) standard normal, by the ternary digit formula; its second moments are uniformly bounded. Also \(V(s)/\log\ell\to 1/\pi^2\) in \(L^1\), since \(V(s)=\pi^{-2}\log(2+s)+O(1)\) and the uniform average of \(|\log((2+s)/\ell)|\) stays bounded. These estimates give uniform integrability of the divided square-root integrand. At \(\ell\asymp L\log L\) the resulting upper constant is \(\mathbb E\sqrt{\pi^{-2}+Z^2/(24\log3)}\), strictly smaller than the earlier one by strict concavity and the nonconstancy of \(Z^2\). This only improves the necessary implication in the pair-law direction.
