# One native-coordinate preparation reads the fixed microscopic spectral law without a comparison map

**BGS-TRACE-433 (scoped).**

Fix the actual odd-dimensional U_N at literal tau=10^-80, and let |x⟩ be its original computational position basis. Prepare exactly one state w=N^(-1/2) sum_x ξ_x |x⟩, with independent uniform unit complex phases ξ_x. No comparison map, additional coupling, spectral diagonalization, or presumed simple spectrum is needed to specify this preparation. It is not a Haar state and no randomness is put into U_N.

The [exact plane-comb flatness result](fixed_power_plane_comb_flatness.md) gives |(U_N^r)_{xy}|≤200^r/√N simultaneously for all positive integers r and sufficiently large odd N. Thus at T=floor(c log N) (small fixed c) there is one eta>0 with

    max_{x,y,1≤|r|≤T}|(U_N^r)_{xy}|≤N^-eta.                 (1)

Three consequences follow from this short-time input alone.

## Uniform native eigenvector delocalization, also at degeneracies

For every normalized eigenvector ψ of U_N, with U_N ψ=e^{iθ}ψ, every x, and every choice of such vectors in a repeated eigenspace, the vector A_x=(1/T) sum_{r=0}^{T-1} e^{-irθ} U_N^r |x⟩ has ⟨ψ,A_x⟩=⟨ψ,x⟩ exactly. The squared norm is the sum of T diagonal entries equal to one, divided by T², plus correlations at nonzero lags of modulus at most N^-eta by (1). Hence

    sup_{ψ,x}|⟨ψ,x⟩|² ≤ 1/T+N^-eta.                         (2)

The same bound for the full eigenprojection follows by choosing ψ proportional to its projection of |x⟩, if nonzero. This is native position nonconcentration, not Haar eigenvectors. It is uniform in all eigenstates and stronger here than a density-one delocalization estimate in a genuine nearby eigenbasis.

## Positive native alignment and one-state criteria

In any U_N eigenbasis u_j, put p_{jx}=|⟨u_j,x⟩|², Q_{jℓ}=sum_x p_{jx}p_{ℓx}, and Y_j=N|⟨u_j,w⟩|². The underlying weights are exact and sum to N. Uniform (2) and row unitarity give a uniform triangular-array central limit theorem for every fixed number of distinct rows: their complex amplitudes converge jointly to independent circular standard Gaussians, hence the Y's to independent mean-one exponentials. The claim is about fixed selected labels or local probes, not all N marks simultaneously. Compact windows sampled at a common uniform microscopic origin contain a bounded number of labels in probability by exact intensity; disjoint double origins factor the finite-label limiting tests. Thus all the [same one-preparation Laplace equivalence](physical_single_state_spectral_measure.md) and ordinary/factorial moment transformations apply to this *single native-coordinate* preparation. In particular for every compact nonnegative f,

    E_X exp[-Xi_{U,w}^X(f)] − E_X exp[-Xi_U^X(log(1+f))] → 0

in probability, where X is a common uniform unfolded origin and Xi_{U,w} is the observed spectral measure in microscopic units with marks Y. Repeated phases are automatically grouped by an operator measurement; this criterion is invertible via f=exp(g)−1. For fixed moment orders, the [correlation hierarchy proof](physical_single_state_correlation_hierarchy.md) gives the sharp distinction between boundedness and uniform integrability at the highest order.

There is also a simple direct contact estimate independent of eigenvectors computations. Write ρ=(1/N)sum_{j,ℓ} Q_{jℓ} δ_{θ_j−θ_ℓ}, a probability on the circle. Its Fourier coefficients are exactly J_m=(1/N)sum_x |(U_N^m)_{xx}|², real nonnegative for every m. From (1), J_m≤N^-2eta for 1≤|m|≤T, while J_0=1. The normalized Fejér filter K_T=T^-2|sum_{0≤r<T} e^{irθ}|² therefore has ∫ K_T dρ≤1/T+N^-2eta. Translated Fejér coefficients give ρ([α−c/T,α+c/T])≤C/T uniformly α. The same positive filter times a unit scalar phase gives Σ_{|r|<T}(1−|r|/T)J_{M+r}≤C, uniformly over all signed start times M. Cover arbitrary blocks of length at least T by the central halves of these triangular windows to obtain block averages J≤C/T. In particular this is uniform at Heisenberg starts without any propagation estimate to time M.

Independent phase contraction gives E[Y_jY_ℓ]=1+δ_jℓ−Q_jℓ. Consequently the expected grouped spectral autocorrelation with universal subtraction 2δ₀ equals the original factorial pair measure to O_f(1/log N) on every fixed compact microscopic test, even when original pairs cluster with no bound. True coincidences of distinct labels remain in the factorial measure; no decomposition of any measured repeated line is needed. The same product-circle Poincaré/row-unitarity estimates from the [pair readout](physical_single_state_pair_readout.md) give absolute convergence in probability when local counts are bounded and relative concentration when they diverge, hence an iff for the full original pair law from one prepared spectrum, with the established top-moment hierarchy extension.

For every signed time m let p_m=Tr(U_N^m)/N and b_m=⟨w,U_N^m w⟩. The exact native identity is

    E|b_m|²=|p_m|²+(1−J_m)/N.

For any bounded weights on O(N) consecutive clocks, the expected wavefunction-return band minus the known baseline (1/N)sum_m a_m recovers the original central form-factor band Σ_m a_m |p_m|² to O(||a||∞/log N), absolutely and uniformly in its start. The earlier conditional concentration over a single wavefunction applies to compact smooth Heisenberg bands under bounded local pair count. This is all for the *actual* U, in its given basis, and requires no knowledge of V. These equations do not evaluate the original central return; that remains the missing input for the BGS law.

## What this improves and does not improve

Mark generation needs only random phases on the native position grid. The deterministic bound (2) avoids the discarded-bad-state step and makes compact phase conditioning straightforward using the already proved coarse phase ranks. The exact central return identity is evaluable from the original matrix action, not an operator-overlap echo between two maps. The short-time flatness estimate used in (1), however, is not a pointwise bound on m of order N; arbitrary-start estimates above apply to J_m, not to the scalar p_m that carries the BGS content.

## A uniform quantitative finite-label transform

The native estimate (2) also yields a bias bound that bypasses even the truncation in fixed-order expectations. Put ε²=max_{j,x}p_{jx}≤C/T and Z_j=√N⟨u_j,w⟩. Any joint cumulant of k amplitude/conjugate factors vanishes if its numbers of conjugate and ordinary factors differ; this follows from invariance under common rotation of each independent phase. Mixed cumulants are sums over the single coordinate x after independence is used. For each k≥4, their absolute values are at most C_k ε^(k−2): bound all but two of the factors by ε and use Cauchy–Schwarz and the unit ℓ² norms of the two remaining rows. For order two, the covariances are exactly the Kronecker pairings of independent standard circular Gaussians. Hence in the moment-cumulant expansion of a product of d weights, all the two-block pairings are exactly the independent Gaussian answer and any residual nonzero term has a block of size at least four. Uniformly for every tuple j_1,...,j_d, including repeats,

    |E ∏_{a=1}^d Y_{j_a} − ∏_{j distinct}(multiplicity of j)!| ≤ C_d/T.

For a nonnegative array of occurrence tuples multiplied by fixed local test weights, this gives relative O_d(1/T) compared with the unweighted total occurrence weight, regardless of occupancy, because the limiting multiplicity factors are all at least one. For signed arrays the bound uses the absolute-weight sum. Thus the exact contact improvement at d=2 is complemented by a uniform quantitative expectation bound at every order, not restricted to density-one labels or to a bounded top moment. Boundedness/relative concentration is still required as described in the higher-order note to turn the expectation identity into absolute vague convergence for one preparation; no uniform integrability at a higher order enters.
