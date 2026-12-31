# Exact variable-damper passivity and sparse positive-word insertion in the native signed clock trace

**General finite principle and actual consequence.** For arbitrary chronological contractions and positive damping slots R_j=I−p_j C_j, insertion of arbitrarily many such slots is controlled by the original UNdamped quadratic defect sum, without a growing modified-trajectory telescope loss. Applied to the genuine static native K=P U_2 P and positive core R_P=P R P, this improves the growing consecutive soft-block signed error from O(ℓ^{5/2} N^{1−c_*} polylog) to O(ℓ N^{1−c_*} polylog), and allows sparse positive random-word insertions across a proportional bulk clock at o(N) signed cost per clock. The sharp P remains in place unless a separate short uncompressed-block theorem applies. No actual random word mixed spectral gap, signed full residual cancellation, or BGS/J2 conclusion is made.

## 1. Exact variable-damper passivity on vectors and matrices

On a finite Hilbert space consider two chronological sequences with the same arbitrary contraction steps and extra designated damping slots in one sequence. At slot j put 0≤C_j≤I, 0≤p_j≤1, R_j=I−p_j C_j; the corresponding slot in the other sequence is I. Start both sequences with the same vector, or the same matrix in ordinary Frobenius norm (the argument is columnwise). Just before a damping slot denote the undamped and damped matrices x_j,y_j, and e_j=y_j−x_j. Then just after the slot e'_j=e_j−p_j C_j y_j and direct real-inner-product expansion gives

 ||e'_j||_F²−||e_j||_F²
  =p_j(||C_j^.5 x_j||_F²−||C_j^.5 y_j||_F²−||C_j^.5 e_j||_F²)
     +p_j²||C_j y_j||_F²
  ≤p_j(||C_j^.5 x_j||_F²−(1−p_j)||C_j^.5 y_j||_F²−||C_j^.5 e_j||_F²).       (1)

Here 2 Re <e,Cy>=||C^.5 y||²−||C^.5 x||²+||C^.5 e||² and C²≤C. Ordinary common contraction steps cannot increase ||e||_F. Put

 X²=Σ_j p_j||C_j^.5 x_j||_F², Y²=Σ_j p_j||C_j^.5 y_j||_F²,
 E²=Σ_j p_j||C_j^.5 e_j||_F², p_* = max_j p_j.

Sum (1) from e_initial=0, using the nonnegative final error:
 ||e_final||_F²+E²+(1−p_*)Y²≤X².
Since E≥|Y−X| by the triangle inequality in the weighted Hilbert direct sum, the elementary scalar quadratic inequality gives

 Y≤[2/(2−p_*)]X ≤2X.                                   (2)

This holds also when X=0 (then E=0 and Y=0 by the triangle inequality). There is no assumption of commutation amongst the different C_j or with the contractions, no normality, and no length-dependent constant.

## 2. General signed trace replacement bound

Let G_1…G_r be a product of contraction factors with G_j=I at selected damping slots, and F_1…F_r the same product with F_j=R_j at those slots. Let A,B be arbitrary exterior matrices. In the exact reverse telescope

 Tr(A F_1…F_r B)−Tr(A G_1…G_r B)
    =−Σ_(slots j) p_j Tr(A F_1…F_(j−1) C_j G_(j+1)…G_r B),

write y_j=(A F_1…F_(j−1))* and x_j=(A G_1…G_(j−1))* so both are chronological adjoint-factor sequences starting A*. In the adjoint sequences the same R_j appears because it is selfadjoint; passivity (2) applies with the same selected slots and weights. Write z_j=G_(j+1)…G_r B. Hilbert–Schmidt Cauchy–Schwarz bounds the j-th trace by p_j ||C_j^.5 y_j||_F ||C_j^.5 z_j||_F. Weighted Cauchy over j and (2) give the uniform exact comparison

 |Tr(A F_1…F_r B)−Tr(A G_1…G_r B)|
  ≤[2/(2−p_*)] sqrt(Σ_j p_j||C_j^.5 x_j||_F² · Σ_j p_j||C_j^.5 z_j||_F²).  (3)

Both sums involve solely the original undamped products. In particular S unitary in an exterior signed swap trace can be absorbed in A (its right adjoint factor does not affect the undamped HS norm). No estimate of the modified trajectory using original decay is silently assumed.

## 3. Genuine native consecutive and sparse soft insertions

Use the actual static literal K=P U_2 P on its all-traceless center-zero range, with true positive core R_P=P R P; set C=I_(ran P)−R_P. The root-audited actual squared-log trajectory and HS survival a16ca120, and the original quadratic core loss bound from ec90dc2f or c28fda3b, give
 d_t=||C^.5 K^t||_F², d_t^*=||C^.5 (K*)^t||_F²,
 Σ_(t∈I) (d_t+d_t^*)≤C N^{2−c_*}(1+log N)^C              (4)
on any central proportional interval I within the fixed positive Heisenberg band, using a preceding proportional-length starting block. This is the actual true unmodified trajectory estimate, not the soft transfer.

Let h be on the fixed positive proportional N band, ℓ≤h/4 an integer block length. Choose a from the proportional interval [h/4,h/3], b=h−a−ℓ. In the consecutive ℓ interior dates insert the arbitrary individual damping slots R_j=I−p_j C, one before and one after each K (some weights may be zero). Thus every original K factor remains and only the selected dampers are varied. Take A=S K^a, B=K^b in (3); because S commutes with K, reverse undamped vectors on the left slot of date i=0,...,ℓ−1 are (K*)^(a+i) S*, on the right slot (K*)^(a+i+1)S*. Forward undamped factors on these slots are K^(b+ℓ−i), K^(b+ℓ−i−1) respectively. Count each slot separately, as required for variable p_j. All exponents are within fixed central proportional intervals for large N. Averaging the two weighted sums in (3) over this common placement a costs at most
 C(Σ_slots p_j) N^{1−c_*}(1+log N)^C
by (4) and the Θ(N) possible placements. Choose a placement with sum of the two bounds no larger than their average; by elementary arithmetic–geometric mean, (3) yields the signed trace comparison

 |Tr(S K^h)−Tr(S K^a [∏_(i=0)^(ℓ−1)(R_(i,L) K R_(i,R))] K^b)|
    ≤ C (Σ_slots p_j) N^{1−c_*}(1+log N)^C.              (5)

The choice of placement is deterministic for the given clock and weight profile. For a common homogeneous block, cyclicity and S K=K S remove this placement from the modified trace, as in 3589ef89. If all p_j=1, (5) gives O(ℓ N^{1−c_*} polylog), improving the previous O(ℓ^{5/2} N^{1−c_*}) replacement. In particular ℓ≤N^{c_*−ε} for any fixed ε>0 gives o(N), and summing the original canonical fixed band with factor N^-2 gives o(1). A short consecutive block may further use the independently proved uncompressed R U_2 R comparison c28fda3b with extra O(ℓ²η_N² N^{2−c_*}) trace error; choose ℓ within both useful regimes. We do not assert that every possible length permitted by passivity is automatically allowed by the separate uncompression bound if exponents are changed.

For ℓ a positive central fraction of h, choose p_j=p=N^{-1+c_*/2} throughout that block. Then Σp_j=O(N^{c_*/2}) and (5) costs O(N^{1−c_*/2} polylog)=o(N) per clock. This is an actual sparse random insertion: R_j=P[(1−p)I+pR]P on ran P. With independent Bernoulli draws on the individual left/right slots the expectation of the modified chronological product equals the deterministic product of these R_j and original K, by elementary successive conditioning, with expected Θ(N^{c_*/2}) nontrivial slots. When an R is chosen its exact probability word expansion is the truly correlated native positive holonomy mixture in c28fda3b. The neighboring sharp P's remain; no all-date conversion of the original K to uncompressed U_2 is allowed. A random variable choice of the weights can also be handled by averaging (3) and Cauchy/AM–GM when its averaged defect budget is available, not by assuming an arbitrary selected placement is good.

**Boundary.** The general passivity estimate is deterministic and independent of spectral gap. Its native use allows many sparse actual holonomy observations or larger consecutive soft blocks at controlled SIGNED trace cost. It does not show that the resulting random positive word eliminates the chiral near-null sector or the remaining sharp bulk, nor does it provide actual native Lévy stationarity. The original signed W6/J2 remains open.
