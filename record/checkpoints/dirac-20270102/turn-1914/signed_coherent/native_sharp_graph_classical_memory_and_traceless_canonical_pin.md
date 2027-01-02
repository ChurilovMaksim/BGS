# Exact natural-scale classical memory in actual moving clock windows and the off-diagonal graph pin

Fix the literal odd zero-character FM001 map, its true forward classical map F in the matched physical orientation, Q=Ad U, and normalized doubled vectors v_j=vec(U^j)/sqrt(N). Put q_j=Tr(U^j)/N, e0=v_0, P_c=I-|e0><e0|. No randomization of U or its epochs. Use the actual normalized coherent grid G_x and its extension constant on the equal square cells, and the precise unital quantization A_N(f)=N²∫f |G_x⊗bar G_y><G_x⊗bar G_y| dxdy of the Grothendieck 18:40 EKB checkpoint d09dd28f. The doubled measure is ordinary area. Fix r a nonnegative integer and a smooth normalized-shape real Schwartz profile b on R², allowing also the positive polynomial profile b(z)=(1+|z|²)^(-s), fixed integer s≥4. Set a(x,y)=Σ_{k∈Z²} b(sqrt N (x-F^r y+k)), β=∫b, T=F×F, and Z=H^-1Σ_{d=1}^H a∘T^d. H is any integer in [A N,B N], 0<A<B fixed. The following claims concern physical discrete Wigner gauge and actual cell integrals, not sampling an oscillatory symbol at its cell centers.

**Uniform native clock-window law.** For v'_j either v_j or P_c v_j, and every window length M→∞ and arbitrary integer starts h,
  
    sup_h |(N/M) Σ_{j=h+1}^{h+M} <v'_j,A_N(Z)v'_j> − β| →0.                     (1)

More generally for arbitrary complex weights |w_j|≤1 on this window the difference from β (Σ w_j)/M, with each summand weighted, has the same uniform o(1). Uniformity in weights does not assert pointwise at a chosen bounded number of dates. The error is O((1+log L)/L + (log N)/sqrt N), L=min(M,max(1,floor(c log N))) for sufficiently small fixed c and M,N large (fixed s,b,r,A,B). For example for the canonical squared tent and H~N, Σ_j w(j/N)<P_c v_j,A_N(Z)P_c v_j>→8β/3. Previous 0b2e233e supplied a sharp ORDER O(1/N) in arbitrary vector states; it gave neither this uniform moving-window asymptotic coefficient on *actual powers* nor the following off-diagonal pin. The sum in (1) is of the quantized **classical** memory; it is not the true quantum occupation replaced by a classical approximation.

**Direct compensation bridge.** With r=1, b(z)=(1+|z|²)^(-s) as above, this same positive aperture in the *original* coherent frame obeys, for some map-dependent c_s>0,
  
    P_c A_N(a) P_c ≥ c_s |P_c v_1><P_c v_1|.                                  (2)

The graph is not the diagonal. The right side closes the actual unmarked trace from entirely traceless states at shifted dates: put D=Q^-1 A_N(g)Q−A_N(g∘T), g=Σ_{j=0}^{H−1}(1−j/H)a∘T^j. For the canonical nonnegative window w,

    c_s V_N ≤ 8β/3 + Σ_m w(m/N)<P_c v_{m+1}, D P_c v_{m+1}> + o(1).           (3)

The unknown drift in (3) is real and SIGNED (no absolute-value sum), and no O(1) bound on its positive part is asserted. For this off-diagonal graph the identity vector has initial occupation O(1/N) while the true traceless vector P_c v_1 has occupation ≥c_s(1-o(1)). Thus a uniform-in-traceless-commutant O(1/N) drift statement is false for this graph. More strongly, for any fixed R one can use the sum of R fixed graph tubes of dates 1,...,R, with classical mean Rβ and at least R order-one positive compressed quantum drift eigenvalues on the traceless *true* commutant. This last assertion is about a specified sum of graph marks, not the unshifted single annulus. None of these native statements estimates the remaining long quantum drift on the specified Heisenberg clocks or proves V_N→8/3, J₂→−4/3 or Sine₂.

## 1. Late returns equilibrate on each finite physical cell

Write δ=N^-1/2, a= f_N(x-F^r y), with the indicated periodization. Its integral in x or in F^r y equals exactly β/N by area preservation. Fix any desired J, uniformly in the translate z in the target f_N(z−·). It has bounded sup and polynomial Hölder (even Lipschitz) norm, also for the stated polynomial profiles. For d≥C_J log N, uniformly in physical y-cells Y of area N^-2 and z,
  
    N²∫_Y f_N(z-F^(d+r)y)dy = β/N + O(N^-J).                                 (4)

Indeed convolve N² 1_Y with a nonnegative smooth unit bump of width N^-K on the torus. This gives mass one, polynomial C¹ norm, L¹ error O(N^(1-K)) because the boundary length of a cell is O(N^-1). First choose K>J+3, then use exponential mixing of the fixed true area Gibbs Anosov for the smooth normalized input and translated target. The constants for each C¹ norm are polynomial in N and independent of z, and f_N's sup absorbs the cutoff error. The exponential in d+r handles them by enlarging C_J. The fixed area-preserving map and its inverse each have precisely this two-observable exponential correlation input (as used in 0b2e233e). In a product cell X×Y insert z=F^d x before integrating x; (4) is uniform even though z varies rapidly. Hence EVERY product-cell average of a∘T^d equals β/N+O(N^-J), and the actual unital positive coherent synthesis gives A_N(a∘T^d)=(β/N)I+O_op(N^-J). No derivative of the long classical iterate or Egorov along d is used.

## 2. Two distinct controls on the early part

(i) For f_N from the stated classes use a positive profile envelope and the exact coherent self-smoothing inequality (0b2e233e §1). The actual rectangular unstable-leaf estimate there bounds the area of y with dist(y,q)≤ε and dist(F^k y,z)≤η by C(ε²η+εη λ_*^-k), for sufficiently small radii. Keeping x fixed, set k=d+r and z=F^d x, and integrate the initial normalized coherent Gaussian density. Sum its Gaussian shells and the target shells of radii 2^l δ with weights O(2^(-2sl)) (or Schwartz majorant with s≥4). Each small-radius shell contributes at most C 2^l (δ+λ_*^-(d+r)) after initial Gaussian summation. The polynomial target tail beyond fixed small physical radius is O(δ^(2s)), using the bounded total mass of the initial density, and periodic images outside that radius contribute the same order. Initial large-radius Gaussian shells cost O_J(N^-J). The integrated x Gaussian has unit mass. Thus
  
    ||A_N(|a|∘T^d)|| ≤ C(δ+λ_*^-(d+r)), d≥1.                                 (5)

This extends to negative-valued b by majorization. For each fixed r it already reproduces ||A_N(Z)||=O(1/N) by the short/late split, with the early geometric series retained.

(ii) There is an independently calibrated *actual clock average*. On any interval I of M consecutive integer clocks, uniformly over actual input/output packets x,y,

    (1/M) Σ_{m∈I} |<G_x,U^m G_y>|² ≤ C/L,      L=min(M,floor(c log N)).        (6)

Indeed in each block of length ≤L the unit vectors U^m G_y have Gram diagonal 1 and off-diagonal entries bounded by C exp(-c'|i-j|), by the actual all-center coherent short-time dispersion theorem (native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md, eq. (1), the unmarked forward dates; negative differences by conjugation). Summing each row bounds the Gram norm by a fixed constant. Apply Bessel to the actual output packet. The shift of the interval is arbitrary. Also (1/M)Σ|q_m|²≤C/L by the accepted native short normalized trace Gram in native_canonical_logclock_budget_and_sharp_full_register_obstruction.md, eq.(1), using HS inputs v_m and unit output e0; equivalently use (6) at x=y and frame Cauchy. These bounds include windows crossing zero.

For every nonnegative cell-integrable f with area mass O(1/N), (6) and <v_m,A_N(f)v_m>=N∫ f|<G_x,U^m G_y>|² give the window mean O(1/L) without constraints on derivatives or location. For P_c v_m apply positivity, |v_m−q_m e0| quadratic-form inequality (factor 2), and ||A_N(f)||≤||f||∞ when f is uniformly bounded. Each |a|∘T^d has precisely such area and is bounded, so the first D1=ceil(C log(2+L)) dates together cost O(log(2+L)/L) in absolute window-mean expectation. Take C sufficiently large for λ_*^-D1≤1/L. For D1<d<C_J log N sum (5): total O(δ log N+1/L); no clock average needed there. For d≥C_J log N use (4) with J≥4. The missing scalar baseline for the first O(log N) dates costs O(log N/N), and (1/M)Σ(1-||P_c v_m||²)=(1/M)Σ|q_m|²=O(1/L). Multiplication by N/H=O(1) proves (1), even with the absolute difference from the scalar inside the average, hence the asserted arbitrary bounded weights. The canonical tent is bounded by 16 and its Riemann sum divided by N tends to 8/3.

## 3. Domination by a true one-step graph test

For any fixed signed t, the actual torus packet proof in fixed_time_wavepacket_trace_bound.md (FM013, §§2–3, arbitrary finite Taylor order) gives, for any fixed K,J and the grid packet centers,
  
    |<G_x,U^t G_y>| ≤ C_{K,J,t}(1+δ^-1 dist(x,F^t y))^-K + C_{K,J,t} N^-J.    (7)

To see the off-center version, apply its normalized periodized polynomial-Gaussian expansion for U^t G_y around F^t y to the testing Gaussian around x rather than y; the same completed square in position and Fourier (Poisson) momentum yields a polynomial times an isotropic Gaussian in the scaled displacement, modulo the summable lattice images and fixed-width squeezing bounds for fixed t. Arbitrarily high-order finite norm remainder comes from taking the fixed Taylor order larger than 2J+1. Restoring unit packet normalizations changes constants only by 1+O(e^-cN). The continuous equal-cell centers differ by O(1/N) even after a fixed F^t; replacing them in this estimate only changes constants. The r=0 case is the exact Gaussian overlap without propagation.

Let H_{x,y}=G_x⊗bar G_y for their actual cell representatives. The analysis map v→N<H_{x,y},v> is an isometry to product area L². The squared transformed modulus of v_r is ρ_r=N|<G_x,U^r G_y>|². For the positive polynomial profile at date r≥1, the periodized aperture a is positive with a^(-1)≤C(1+δ^-1 dist(x,F^r y))^(2s). By (7), with K>s+2, J>s+2,
  
    ∫ρ_r/a ≤ C_s N∫(1+δ^-1 dist(x,F^r y))^(-2K+2s) dxdy
               + C_s N^(1+s-2J) ≤ C_{r,s}.                                  (8)

By the frame identity and weighted Cauchy, |<v_r,v>|² ≤ (∫ρ_r/a)<v,A_N(a)v>. Thus A_N(a)≥c_{r,s}|v_r><v_r| in genuine finite quadratic form order, and (2) follows by compression.

For r=1, the fixed-point set of F consists of finitely many hyperbolic, hence nondegenerate, roots. Therefore ∫(1+δ^-1 dist(y,Fy))^-k dy=O(δ²) for k>2: use an invertible local difference chart at each root and the positive lower separation on the compact exterior. With the Gaussian ρ_0 envelope, convolution in x against the polynomial a and the inequality (1+δ^-1 dist(y,Fy))≤(1+δ^-1 dist(y,x))(1+δ^-1 dist(x,Fy)) now give <e0,A_N(a)e0>=O(1/N). This also holds for any other fixed nonzero r. In contrast ||P_c v_r||²=1-O_r(N^-2) by FM013. Q fixes all v_r and e0. The coboundary identity g∘T−g=−a+Z implies P_fix D P_fix=P_fix (A_N(a)−A_N(Z))P_fix on the *true* Q-invariant subspace. By (5),(4) its classical term has norm O(1/N). Consequently along P_c v_r the compressed signed drift is ≥c_{r,s}-o(1). For r=1,...,R all fixed, the vectors P_c v_r have Gram tending to I_R by FM013 on all their nonzero differences. Sum the positive dominations and use the minimum singular value of the column frame to get ≥c_{R,s}I on their R-dimensional span, then subtract O_R(1/N). The variational principle gives the stated multiplicity lower bound. This is actual nonuniformity on traceless states, not merely an example on an abstract clock.

Finally <v_1,P_c v_{m+1}>=q_m−conj(q_1)q_{m+1}. For m in the support of the tent, the difference between Σ_m w|q_m|² and Σ_m w|<v_1,P_c v_{m+1}>|² is O(1/log N), since |q_1|=O(1/N) by FM013 and both squared clock sums are O(N/log N) by (6) (Cauchy for the cross term). Apply (2), the exact signed drift identity, and (1) for the shifted window. This proves (3). No estimate of the actual invariant-state long-memory defect at m~N, nor any unresolved sign or stationarity approximation, has been inserted.

**References and originality boundary.** Genuine short-time all-center dispersion and FM013 above; Grothendieck d09dd28f 0b2e233e for the self-smoothing comparison and uniform initial Gaussian return estimate, b25d8838 for the exact drift identity. Fixed positive map Gibbs mixing is the same input as in those proofs. 0b2e233e's O(1/N) is *not* this natural-scale coefficient claim. We do not claim new semiclassical propagation, geometric return mixing or classical small-set theory. All new limits are scoped to the unchanged physical model and the precise classical memory readout. A fixed number of clock dates, arbitrary unphysical vectors, or all bounded test clocks without window normalization do not follow from (1).
