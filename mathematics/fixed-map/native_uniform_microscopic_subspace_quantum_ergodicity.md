# Actual uniform quantum ergodicity of entire common-origin microscopic spectral subspaces

This strengthens the basis-tagged scar deletion in native_origin_window_scar_excision.md by allowing every unit **superposition**, including at exact degeneracies, in the original spectral window. No quantum-ergodic assumption on each eigenfunction, count-moment bound or spectral statistic is needed.

Retain the literal native odd-dimensional U_N, its actual coherent frame and the positive Husimi probability mu_v of any normalized state. For X in the ordinary turn circle and 1<=L_N<N/20 let P_N(X,L_N) be the spectral projector of U_N onto the closed circular turn arc {|t-X|_T<=L_N/N}. Its rank is exactly the original local count, with multiplicities. Empty subspaces have no bad vectors. Let C be a fixed weakly closed set of probability measures in the physical torus missing invariant area m, and write
   d_C = (2/Lambda) inf_{nu in C, F_*nu=nu}
               [ integral log J_F^u dnu - h_KS(nu,F) ] > 0,
with infinity for an empty invariant subset. Use the actual mixed quantum level-two theorem (3) of native_mixed_quantum_entropy_and_level_two_scar_count.md, including arbitrary orthonormal quasimode banks of uniform error o(1/log N), and its unique-area pressure deficit. If L_N/N=o(1/log N), then for every epsilon>0,
   Haar{ X : exists unit v in Ran P_N(X,L_N), mu_v in C }
         <= C_0 L_N N^{-d_C+epsilon}                           (1)
eventually for finite d_C, and the set is empty eventually if d_C>1. A fixed finite numerical constant C_0 suffices; as in the level-two statement the dimension onset can depend on epsilon,C and the chosen L_N. This is a true physical quantum statement for arbitrary local spectral subspaces, stronger than selecting eigenbasis labels individually.

On N=41^n with the same physical origin X across levels, for L_N=N^sigma (0<=sigma<min(1,d_C)), the limsup bad-origin set has Hausdorff dimension at most max(0,1-d_C)/(1-sigma). For every prescribed subpower L_N=N^{o(1)}, Lebesgue-a.e. common origin on this tower has the following uniform convergence: for every fixed smooth physical symbol b,
   || P_N(X,L_N)(Op_N(b)-(integral b dm)I)P_N(X,L_N) ||_op ->0.     (2)
Equivalently all unit vectors in the local spectral subspace, even arbitrary superpositions or N-dependent choices inside degeneracies, have Husimi measures uniformly tending to area. The assertion is basis invariant. For any fixed finite family of distinct ordinary Weyl labels u_1,...,u_r it follows in particular that
   max_{i,j<=r} || P_N (W_{u_i}^* W_{u_j} - 1_{i=j} I) P_N ||_op ->0.   (3)
Thus all these fixed physical translations of the local spectral subspace become mutually orthogonal in the compression sense, even when the ordinary unmarked local count law is unknown.

There is also a direct quantitative **ordinary unnormalized Hilbert--Schmidt** compression estimate for any fixed smooth real or complex b, putting A_N=Op_N(b)-(integral b dm)I:
   integral_0^1 ||P_N(X,L_N) A_N P_N(X,L_N)||_HS² dX
         <= C_b L_N/log N                                      (4)
whenever 1<=L_N<=c N/log N with sufficiently small fixed c>0. This holds for all odd large N. In particular for L_N=o(log N) the entire local compression tends to zero in mean square, regardless of spectral count; (4) includes all offdiagonal matrix elements and is unaffected by any basis change within degenerate eigenspaces.

## Proof of the subspace exceptional-set law

Partition the origin circle into q=floor(N/L_N) half-open equal bins, with widths between L_N/N and 2L_N/N. Enlarge each bin at its two sides by L_N/N, taking the resulting closed circular arc. For any origin in a bin its radius-L_N/N spectral arc is contained in the enlarged bin. The enlarged bins have length <=3/q and only intersect other enlarged bins with cyclic index distance at most 4, including seam cases and endpoints. Color this finite intersection graph with at most nine colors by the maximum degree bound (or use a larger fixed constant); within a color the enlarged closed bins are pairwise disjoint, including their endpoints.

Call a bin bad if its enlarged spectral subspace contains a unit vector v with mu_v in C. If a smaller origin window contains such a vector, its bin necessarily is bad. From each bad bin in a fixed color select one such normalized vector. They form an orthonormal bank because spectral projections onto disjoint closed angle arcs are orthogonal, including all eigenvalue multiplicities. Every vector of this bank has a quasimode phase at the midpoint of its enlarged arc, with norm error <=C L_N/N by expanding in any actual eigenbasis and bounding the chord-angle distance of each spectral label. The given L_N/N hypothesis ensures the uniform error o(1/log N). Apply the actual mixed level-two count theorem directly to this orthonormal bank. The number of bad bins in a color is at most N^{1-d_C+epsilon} eventually, and none occur eventually for d_C>1. A finite color union changes only the constant. The total measure of such bins is bounded by the count times bin width <=2L_N/N, proving (1).

For the Hausdorff claim use these same bins as a cover. For finite d_C<=1, every s>(1-d_C)/(1-sigma) allows epsilon>0 with 1-d_C+epsilon-s(1-sigma)<0. The sum of costs over tower levels n is at most C_s sum_n (41^n)^{1-d_C+epsilon-s(1-sigma)}, which converges. The limsup has zero Hausdorff s measure; d_C>1 gives eventual emptiness. For subpower L_N apply first Borel--Cantelli to the countable closed classes C_i={mu:dist(mu,m)>=1/i} in any compatible weak metric and intersect their full-measure sets. Eventually no unit state in the original local window belongs to each C_i, hence uniform convergence of all such Husimi measures to area. For real b, their exact coherent-quantization expectations are integrals against these probabilities. The fixed-symbol AW/Weyl norm difference tends to zero and the operator norm of a compressed Hermitian matrix is the supremum of its absolute expectation on its projected unit sphere; this gives (2). For complex b split real and imaginary parts. For (3) the ordinary exact Weyl product W_{u_i}^*W_{u_j} is I on i=j and a unimodular scalar times the fixed nonzero harmonic on i!=j; its mean is zero, so (2) applies.

## Proof of the absolute matrix-compression estimate

Fix an arbitrary actual eigenbasis U v_j=e^{2pi i t_j} v_j. With ordinary unnormalized HS norm, exactly
   ||P_N(X,L) A_N P_N(X,L)||_HS²
      = sum_{i,j} 1_{|t_i-X|<=L/N} 1_{|t_j-X|<=L/N} |(A_N)_{ij}|² .
Here distances are circular. Each intersecting pair of origin arcs has Haar length at most 2L/N, and can intersect only if |t_i-t_j|_T<=2L/N. Hence its expected sum is at most
   (2L/N) sum_{|t_i-t_j|_T<=2L/N} |(A_N)_{ij}|²
      = 2L ||E_{gap,2L/N}(Ad U) A_N||_{2,N}²,
where the spectral projection selects that exact adjoint eigenphase stripe in matrix space (sign convention immaterial).

Take H=floor(c_1 log N) with c_1>0 fixed sufficiently small for true logarithmic Egorov. The spectral multiplier of the Cesaro operator H^-1 sum_{h=0}^{H-1} Ad(U)^h has modulus at least 1/2 for all gaps in the stripe when H(2L/N) is bounded by a suitably small constant. For H in this corridor and L<=c N/log N choose c to ensure that. Thus the squared normalized HS norm of the stripe projection of A_N is at most four times the squared norm of the time-averaged A_N. The latter is <=C_b/log N: the actual classical area exponential mixing bounds the centered L² time-average norm squared by O(1/H); the fixed smooth logarithmic Egorov and normalized HS trace/alias estimate make the quantum comparison power-small for small c_1 (the same standard argument in TRACE1096 (Q2), or the actual quantitative Fourier evacuation companion). This applies to complex smooth b by real/imaginary decomposition. Substitution proves (4).

The new content is simultaneous arbitrary superpositions and the actual matrix-compression estimate under the sole physical common origin, including every offdiagonal in the true microscopic window; existing origin-window scar deletion only considered a chosen eigenbasis of individual states. This provides a basis-invariant operator-valued local ergodicity assertion even with possible clustered spectra. It is not a bound of O(1) on the rank of the local projector or a proof of Sine-two: an abstract highly isotropic subspace can obey all fixed-observable compressions without its rank distribution being universal. No claim is made of convergence of unbounded factorial moments, the pinned canonical V_N or the unresolved signed complement.
