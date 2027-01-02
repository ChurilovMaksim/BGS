# Robust microscopic soft induction for the actual corrected categorical band

**Native bridge candidate.** Combine the exact soft induction theorem of root_induced with pair 109ff3a6 conditioned scalar-band field, the fixed native U_N, actual positive AW moving-hole soft aperture C, and the same single uniform physical origin Θ. The microscopic *w-zero process of the actual higher-dimensional corrected scalar-band determinant* around w=1 agrees in probability with original common-origin local weak process, even though its finite analytic correction jet need not be Hermitian or unitary. This thus permits working directly with the literal categorical contour's finite band instead of silently substituting the uncorrected AW matrix family at a trace-error level too large. No signed contour evaluation or Sine₂ claim.

## 1. Soft aperture premises at the actual analytic moving ball
Take actual heat-majority filtered soft bump g_N of the slow radius δ, with a true raw plateau 1 on inner ball, 1/2 on a buffered annulus, 0 outside larger ball, and fixed smooth interpolations between these plateaux. Choose explicit monotone interpolation built from exp(-1/t) smooth flat steps; all raw fixed scaled derivatives bounded by powers of δ^-1. Heat-majority filter has analytic strip moments polylog, real g_N∈[0,1], and preserves deep plateaux/exterior with E_N. Its half plateau value 1/2+o(1) has an explicit much smaller than any δ power error by heat tail and polylog majority derivative. Define C=AW(g_N), positive contraction, a=tr_N C≈δ², r=Na, rank parameter not necessarily integral.

For relative QE of C with **stronger** root soft hypothesis ||avg−aI||²₂=o(a³), compare g_N in L² to a coarse smooth 0/half/1 piecewise plateau profile smoothed only within physical widths δ^B about the boundaries where the interpolating raw bump crosses (or meets) 1/2, for fixed B>8. Indeed outside these boundary strips the raw value differs from 1/2 by at least exp(-C δ^{-B'}) for some fixed B', unless in the exact half annulus. Heat smoothing error in sup is O(h polylog) on the raw smooth profiles and is much smaller than this lower separation. Odd majority degree comparable to δ^-2 log^{2K+2}N then has binomial tail exp(-c degree·exp(-Cδ^{-B'})), smaller than any δ power since δ^-B'=(log^(5)N)^{B'}≪loglogN. On the buffered half plateau, majority at 1/2 is exactly 1/2; its perturbation is polylog times the tiny heat tail (with margins δ^B). The boundary strips have total area O(δ^{B+1}), hence L² error of bounded g_N to that coarse filter is O(δ^{(B+1)/2}) plus super-small. All coarse symbol fixed derivatives are δ^-C=(logN)^o(1). The actual AW HS contraction and classical mixing/logarithmic Egorov as caf44741 therefore give for T=⌊c logN⌋

  || T^-1 Σ U^{-t} C U^t − aI ||²_{2,N}=o(a³),   T/r→0.

The true positive deep-hole guide (I−C)U=AW(1−g_N)U has actual O(logN) block contraction from f0f0c22a direct damped estimate and ordinary Weyl-to-AW O(h polylog) comparison. Thus ρ((I−C)U)<1. These verify the premises of general_soft_quantum_induction_fixed_target_equivalence.md for the same single native origin and the same actual analytic categorical mark (one positive ball, one background).

## 2. Analytic corrected band near w=1 with controlled operator error
Use the actual TRACE765 scalar mark family g_w=1+(w−1)g_N (not unitary unless w=1), and the finite conditioned outer band B_N(g_w) of pair 109ff3a6, analytic in w within a fixed inverse-polylog disk of 1. Set B_N(w)=B_N(g_w). The actual central comparison and parity-cancelled resolvent estimate there give

  B_N(w)= [I+(w−1)C] U_N + E_N(w),
  ||E_N(w)|| ≤ C (h² + h |w−1| log^C N)                            (1)

in that disk (shrinking sufficiently to keep the Banach mark perturbation small); ordinary Weyl-to-AW difference also O(h|w−1| log^C N) because constants cancel. All finite B_N(w) are genuine conditioned outer matrices of the unchanged actual E_N scalar lift, not artificially assumed unitary. Estimate (1) is at the **operator** level and is much stronger at |w−1|=O(1/r) than the scalar repeated trace bound at phase contours width N^-1/2 polylog.

Let z=e^{-iΘ}, with Θ uniform as before. On event d(Θ,spec U)≥2π ε/N (failure probability ≤2ε by exact intensity one), R=z(I−zU_N)^−1 has norm≤ C N/ε. For τ=r(w−1) in any compact, factor the actual analytic determinant as

  det(I−z B_N(1+τ/r))
     =det(I−zU_N) det[L(τ)−Z(τ)],
  L(τ)= I−(τ/r) R C U_N,
  Z(τ)=(I−zU_N)^−1 z E_N(1+τ/r).

By (1), ||Z(τ)||≤ C_ε(1/N+log^C N/r), uniformly bounded τ, analytic. Since r=Nδ²(1+o1), this tends to zero extremely fast. To preserve zeros with multiplicity one still needs resolvent of L, not mere norm-small perturbation of a potentially nonnormal matrix.

## 3. Exact Woodbury and Rouché at microscopic contours
For the true soft aperture, its Cayley matrix from root soft theorem is

 K_C(Θ)=I+2 C^(1/2) U_N R C^(1/2)=I−C+iH_C(Θ).

Exact Woodbury identity yields, whenever either inverse exists,

  L(τ)^−1=I+(τ/r) R C^(1/2) [I−τ(K_C−I)/(2r)]^−1 C^(1/2) U_N.      (2)

The middle is normal i H_C/r plus uniformly O(1/r) bounded Hermitian shift in its dependence on τ. The soft theorem's exact local Gram proof already establishes: after excluding original microscopic points |x|<ε, H_C/r has bounded spectrum, and its nonzero reciprocal-window eigenvalue list matches d_j=1/(π x_j) with vanishing op error, and count of eigenvalues bounded away from 0 is tight in probability. For τ in any fixed compact, potential zeros of I−τ i H_C/(2r) must correspond to those eigenvalues away from zero. On an arbitrarily high-probability event their number in a slightly larger region is ≤K0. Choose fixed small disjoint contour boundaries around clusters of the corresponding τ roots (take union of discs with fixed small radius and merge overlapping ones; shift radius within fixed factor if needed); on each boundary and outside these discs inside smaller compact the inverse of the normal I−τ iH_C/(2r) is bounded by a constant depending on ε,K0 and disc radius. The O(1/r) shift gives the same bound on the exact middle inverse by ordinary perturbation. Components in the smaller compact have only finitely many centers, so their diameters can be forced arbitrarily small. There is also a fixed neighborhood of τ=0 free of such roots on this event, since H_C/r has bounded norm for fixed ε.

Equation (2) now gives ||L(τ)^−1||≤C(1+1/(a ε)) on these contours. This is allowed to grow as the polylog slow rank fraction shrinks. It still satisfies

  ||L(τ)^−1 Z(τ)|| ≤ C_{ε,K0,discs} a^-1(1/N+log^C N/r)=o(1).

Consequently the analytic homotopy det(L(τ)−s Z(τ)), 0≤s≤1, has no zero on any chosen contour. The argument principle preserves number of zeros with algebraic multiplicity there. The same inverse bound excludes new zeros outside these clusters inside the compact. First let N→∞, then shrink fixed disc radius, choose high-probability count bound, and finally let ε→0. This proves matching in probability of corrected-band determinant zeros and true soft determinant zeros in every compact τ region, as tested against continuous compactly supported functions. No general pseudospectral stability of arbitrary nonnormal matrices was assumed: the exact positive soft Woodbury factor and normal Hermitian Cayley comparator are what bound the relevant inverse.

For det(I−z[I+(w−1)C]U), zeros w are 1/ξ with ξ the true soft return eigenvalues. At w=1+τ/r the return microscopic coordinate r(ξ−1)/(2π i)=−τ/(2π i(1+τ/r)) differs by o(1) from −τ/(2π i) on every compact. The root soft induction theorem identifies that entire local process with original common-origin Xi. Thus define corrected-band zero coordinate ζ=−r(w−1)/(2πi); its law with multiplicities in compact complex windows couples to the original Xi embedded on R, with vague-distance→0 in probability, using the SAME actual Θ. The sign is fixed by the reciprocal ξ=1/w, not chosen post hoc.

## 4. Honest contour connection
The analytic field B_N(w) is exactly the conditioned scalar marked transfer used by pair 109ff3a6 for the literal signed categorical contour (up to its rigorously bounded scalar W6 ratio trace error on the unit near-common q tube). The present theorem concerns its actual determinant zeros at a smaller microscopic-scale w disk and proves that correction jet nonnormality does not spoil soft induction there. It does NOT identify literal root weighted determinant with this finite determinant at all w,z, or control signed powers at the larger near-unit contour, where O(h|w−1| polylog) operator differences may have √N-scale trace effects. In particular crossing/soft induction plus off-tube damping leave the main signed occupation interference at the central physical scale unresolved. No mathematical claim of an evaluated J₂ or Sine₂ plateau.
