# Native one-state Heisenberg energy: absolute concentration with no microscopic count hypothesis

**BGS-TRACE-437 (scoped).**

Keep the unmodified odd-dimensional native U at tau=10^-80 and the single native position-phase preparation w=N^(-1/2)(ξ_1,...,ξ_N) from the [coordinate spectral bridge](physical_native_coordinate_single_state_bridge.md). Put b_m=⟨w,U^m w⟩ and p_m=tr_N(U^m). Let a_m be any deterministic nonnegative weights bounded by A and supported in an interval of at most C_0 N consecutive signed clocks, with arbitrary starts. Write

    H(w)=Σ_m a_m|b_m|²,  C_N=Σ_m a_m|p_m|²,  L_N=N^-1Σ_m a_m.

For fixed A,C_0, uniformly over all such bands, as N grows odd, with T=floor(c log N),

    |E H − C_N − L_N| ≤ C/T,    Var H ≤ (C/T) E H + C/N.       (1)

These bounds require **no** assumed bound on original microscopic occupancies, on a prior pair law, or on central energy C_N. If C_N stays bounded, then H−L_N−C_N→0 in probability. If C_N diverges along a subsequence, H/C_N→1 in probability along it. Thus the vague convergence of the original positive time-energy measure Σ|p_m|² δ_{m/N} to any fixed locally finite measure is equivalent to convergence in probability of the one-state measure with the universal intensity-one baseline subtracted. One can also put m−M instead of m for any prescribed sequence of starts. This applies to the actual Heisenberg form-factor target without requiring that a microscopic pair law was already known. It does not evaluate C_N or provide a simultaneously uniform-in-M random statement.

## Coarse phase ranks imply a small random local spectral mass

Let μ_w(B)=⟨w,P_B(U)w⟩ be the spectral probability of the preparation. Partition the angular circle into N half-open equal bins I_j, and define d_w=max_j μ_w(I_j), d_*=max_j tr_N P_{I_j}(U). For each j, the trace estimate at nonzero lags |r|≤T from actual short-power entrywise flatness and the (shifted) positive Fejér filter gives

    tr_N P_{I_j}(U) ≤ C/T, so d_*≤C/T.

Indeed the angular bin length is 2π/N≪1/T, where the normalized Fejér filter is bounded below, and its average against the trace spectral measure is 1/T+O(N^-eta) uniformly in the center. For the random state, the degree-four phase identity gives E μ_w(I_j)=tr_N P_{I_j} and

    Var μ_w(I_j)=N^-2 Σ_{x≠y}|(P_{I_j})_{xy}|² ≤ N^-2 rank(P_{I_j}).

Sum over the disjoint projections: with R_w=max_j |μ_w(I_j)−tr_N P_{I_j}|, one gets E R_w²≤1/N exactly as an upper bound. In particular d_w≤C/T+R_w. No union bound with an uncontrolled factor per bin, and no small-gap regularity, are used.

## A finite band Gram bound and phase gradient

For any positive measure μ on the angular circle with maximum bin mass d, and any trigonometric polynomial P(θ)=Σ c_m e^{imθ} on a range of C_0 N frequencies starting anywhere, the bound is

    integral |P|² dμ ≤ C N d Σ_m |c_m|².                     (2)

To see this directly, remove the initial common Fourier phase, which does not affect |P|. On each interval I, choose a point at or below its average squared magnitude. The supremum over that interval satisfies

    sup_I |P|² ≤ (N/(2π)) integral_I |P|² + 2 integral_I |P||P'|.

Sum over I and use Fourier orthogonality and Cauchy–Schwarz: ||P'||₂≤C_0 N||P||₂ for the demodulated polynomial. Multiply by d. With μ=μ_w, (2) is precisely an operator-norm upper bound C N d_w for the Gram matrix of the vectors U^m w in the specified band. It also applies to the time-reflected band.

Write ξ_x=e^{iα_x}. Differentiating b_m at the preparation phase α_x gives exactly

    ∂_x b_m = i[⟨w,U^m e_x⟩ w_x − conjugate(w_x)(U^m w)_x].

Use ∂H=2 Re Σ a_m conjugate(b_m)∂b_m, |w_x|=1/√N, and the sum of squares inequality for the two terms. Summing over x gives

    Σ_x|∂_x H|² ≤ (C/N)(||Σ_m a_m conjugate(b_m) U^m w||²
                        +||Σ_m a_m b_m U^(-m) w||²)
                  ≤ C d_w Σ_m a_m²|b_m|² ≤ C A d_w H.

Here the second vector results by conjugating the first branch of the derivative; both use exact native unitaries. The product-circle Poincaré inequality from Fourier expansion has constant one. Therefore with V=Var H and m=E H,

    V ≤ C E(d_w H) ≤ (C/T)m + (C/√N) sqrt(V+m²).

Use sqrt(V+m²)≤sqrt V+m, absorb C sqrt(V/N) by V/2+C'/N, and T≪√N. This proves the variance bound in (1). The mean identity there is the central return identity from the [earlier pair readout](physical_single_state_pair_readout.md), with the O(1/T) all-start budget for averaged J_m. All time-bound assumptions are used only through the bandwidth and that positive return budget.

For nonnegative compact tests of m/N the expectation is the original central band plus the known Lebesgue Riemann sum. Boundedness gives absolute convergence in probability by (1). If the deterministic unweighted measures are not locally bounded, some fixed nonnegative compact continuous majorant has unbounded expectation along a subsequence; (1) then gives divergence of that tested positive one-state energy in probability. Conversely boundedness lets one compare all compact signed tests by decomposing into positive and negative parts. Countable test families and local tightness before the fixed Lebesgue subtraction give the stated equivalence simultaneously as a local vague-law criterion. This does not pretend that the single measured return at one precise Heisenberg clock is noise-free, or that its central contribution has already been estimated.

## Two independent preparations as a baseline-free cross-check

Take two native flat phase preparations w and w' independent, without any further change to U. Write b'_m for the second return. For bounded complex or signed weights supported within C_0 N consecutive clocks set L=Σ a_m b_m conjugate(b'_m). There is no diagonal offset:

    E L=Σ a_m |p_m|² exactly,
    E|L−E L|² ≤ (C/T)[Σ |a_m|² |p_m|² + N^-1 Σ |a_m|²].

Indeed condition on w', so L is the phase quadratic form of K=Σ a_m conjugate(b'_m) U^m. A single native phase quadratic form of K has variance at most tr_N(KK*)/N, by direct independent phase pairings. Apply the same bin Gram bound (2) to the deterministic trace spectral probability μ_U, whose maximum bin mass is O(1/T). This costs C N/T in tr_N(KK*), giving the conditional variance bound (C/T)Σ |a_m|²|b'_m|². Its expectation is at most (C/T)Σ |a_m|²(|p_m|²+1/N). The conditional mean Σ a_m p_m conjugate(b'_m) is itself a native phase quadratic statistic (or its conjugate), with variance bounded by (C/T)Σ |a_m|²|p_m|² by the same calculation. The law of total variance gives the bound, uniformly in the start. This is a separate two-state check, not an independence assumption about times within one experiment, and not an evaluation of the central trace.
