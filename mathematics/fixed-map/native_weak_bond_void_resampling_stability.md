# Physical growing weak-bond surgery: uniform void transport, vacuum and the finite-circle residual

**Registry:** BGS-TRACE-1602.


**Scope.** The original zero-character fixed-coupling propagator U_N=exp(i tau N A_N) M_N, N=41^n, tau=10^-80, is compared to the same M_N preceded by the Jacobi kick with its weak bonds removed or partially changed. All bounds below concern the actual two spectra; no numerical sampling, state independence or assumed pair-density bound enters. The comparison does NOT prove absence of limiting vacuum or the circular Gibbs residual (C) for either spectrum. The larger growing layer below is for bounded local/circular resampling observables and vacuum, not the unbounded Heisenberg pair energy of TRACE-755.

## Deterministic circular transport estimates

Match N source and N target labels on the unfolded circle of circumference N by shortest oriented paths of lengths d_i. Let A=N^{-1} sum d_i; use the same uniform origin for both spectra. An optimal coupling for the equal weights may be a permutation by Birkhoff, but optimality is not necessary. Then for each interval of length 0≤R≤N,

    E_s |C_R-C'_R| ≤ (2/N) sum_i min(d_i,R,N-R) ≤ 2A,
    |P_s(C_R=0)-P_s(C'_R=0)|≤min(1,2A).

Indeed the two arc-indicators for one matched label differ on a symmetric difference of length at most twice the minimum displayed; now sum over labels. In particular the void comparison is uniform over ALL interval lengths, with no count truncation. For a finite union of b intervals add the boundary charges.

More generally if d_i are tight under uniform label probability in the asymptotic sense lim_{K→infinity} limsup_N N^{-1}#{d_i>K}=0 (in particular if sup_N A<infinity), the vacuum probabilities of EVERY common-uniform-origin joint subsequential limit of the two arrays agree, even if neither has (C). Precisely, the spatial densities in the joint limit are equal almost surely and its two vacuum events agree up to null sets. The joint laws are tight by exact first moments and stationary under simultaneous translations, and each limiting marginal has intensity at most one. For each fixed R the paired counts converge in law, since deterministic endpoints have zero mass by stationarity. Lower semicontinuity under truncation gives

    E|C_R(X)-C_R(X')|/R ≤ 2 limsup_N N^{-1}sum_i min(1,d_i/R)
                       ≤ 2K/R + 2 limsup_N N^{-1}#{d_i>K}.

Taking R→infinity then K→infinity, Birkhoff for integer translations on the joint law gives the common forward density. For each marginal its density zero event is exactly vacuum: on the joint invariant event of zero density the conditional expected unit-bin count is zero, and this applies to all integer translates. Thus the usual uniform-origin long-void criterion (V) is unchanged by tightly distributed label displacements even if some individual particles move arbitrarily far. The same displayed estimate directly preserves the normalized L1 density criterion (D) when it is imposed for both on the usual double limit. No second-moment transfer is claimed.

## Stability of the circular Gibbs residual itself

For any fixed finite real interval I, let K^X_I be the exact finite-circle beta-two inside-count-preserving resampler with the actual X exterior (and analogously X'). On a local nonnegative compactly supported C^1 test phi put F=exp(-<phi,xi>). For A≤1 and all sufficiently large N there is a uniform bound

    |P_X(K^X_I F)-P_X'(K^X'_I F)| ≤ C_{I,phi} A^(1/3).
    |P_X(F)-P_X'(F)| ≤ A ||phi'||_1.

Here P means common uniform-origin averaging of the indicated evaluation at each array, without replacing the input spectra by any ensemble. If the two original arrays differ by o(1) mean unfolded distance, their residuals share the same vanishing limit on any extent of fixed I and bounded local continuous Laplace tests appearing in (C). Conversely the criterion in this implication is symmetric. This is stronger than continuity only of their unresampled local point-process laws; convergence of those laws alone does not generally control their nonlocal exterior forces.

Proof. The difference of translated phi values of one label has normalized origin integral at most d_i ||phi'||_1/N by Fubini; the exponential on the positive ray is one-Lipschitz. Periodically extend phi when evaluating at the representatives; for large N its support fits in one period. The source and target exterior factors of the local test obey the same bound on the good event defined next.

Take 0<eta≤1 and J≥1. Exclude all origins where *any* matched path reaches distance eta of either endpoint of I. Its probability is at most 4eta+2A: at one endpoint a single path sweeps length at most d_i+2eta, and summing over N paths suffices. Outside this event each label remains on the same side of both boundaries throughout the interpolation; the inside labels and their count agree. Exclude also counts >J, of probability at most |I|/J by first moments (the other count agrees on good origins).

Fix one y0 in I. For an exterior label at u relative to the origin define

    l(y,u)=log | sin(pi(y-u)/N) / sin(pi(y0-u)/N) |.

For dist_N(u,I)≥eta and y in I, the derivative in u is bounded uniformly in y by C |I|/dist_N(u,I)^2, by the mean value theorem in y, since (pi/N)^2 csc²(pi(v-u)/N)≤C/dist_N(u,I)^2 on the circular segment v inside I. This bound holds also at the antipode. For the completed matched paths of exterior labels let Delta bound the sup norm in y of the discrepancy in the summed normalized exterior logs. On good origins the fundamental theorem of calculus and Fubini give

    E_s [1_good Delta] ≤ C |I| A/eta.

In fact for each intermediate label location the integral over admissible origins of dist_N(u,I)^(-2) is bounded by the unrestricted integral over dist_N(u,I)≥eta, at most 2/eta. Integrating arclength along each label then normalizing equally proves the bound. This argument allows paths far outside the observation and does not assume absolute summability of unnormalized logarithms or a lower bound on any physical nearest-neighbour gap.

For fixed count n≤J the equal inside Vandermonde cancels, and the ratio of unnormalized resampling densities after a trial-independent constant changes by at most exp(±2n Delta); thus total variation of the normalized densities is ≤min(1,exp(4J Delta)-1)≤C J Delta. This last global linear improvement follows by distinguishing 4J Delta≤1 and ≥1. Multiple coincident exterior labels or zero counts cause no issue. Interior collisions have reference density zero. Combining the exclusions, TV bound, and the possible difference of exterior test factors using the original C^1 translation estimate gives the first claim with eta=A^(1/3), J=ceil(A^(-1/3)). If A=0 the laws coincide exactly. For general compact continuous phi approximate uniformly on a common compact by nonnegative compactly supported smooth functions. The original and both refreshed spatial laws have uniformly bounded expected counts on that compact, since the post-refresh observed count is at most the initial count in its union with I. Thus the limiting residual assertion extends without a phi-derivative hypothesis; no uniform rate in the rough class is asserted.

## Native growing weak-layer consequences

Retain the actual weak Jacobi bonds of TRACE-755, 'physical_native_pinned_return_channels.md' §§H1–2: in raw midpoint q the upper bond is e^{-i alpha}(1-cos(14pi q))(1+cos(2pi q))/200. Let Z={(j/7 mod 1):j integer} union {1/2}, delete any subset of bonds with dist(q,Z)≤L/N, or multiply each by 1-c_x with real |c_x|≤1 and its paired conjugate. Write B for the deleted Hermitian part, U_s=exp(i tau N(A_N-sB))M_N, 0≤s≤1. For 1≤L≤cN the number of these bonds is at most C L and their magnitudes at most C(L/N)^2 by the elementary quadratic zeros (including at 1/2). Each paired offdiagonal matrix has nuclear norm twice its entry magnitude, proving the UNNORMALIZED bound ||B||_1≤C L³/N² throughout this range. This simple geometry, unlike the Heisenberg Bessel estimate later in TRACE-755, does not require L≤(N log N)^(1/6).

By unitary Duhamel the normalized angular path total in all label branches is controlled by the generator: U'_s U_s^* is −i tau N times an integral of unitary conjugates of B, so ||U'_s U_s^*||_1≤ |tau|N ||B||_1. Choose continuous cyclically ordered angle lifts along the path; at multiple points use the eigenvalues of the compressed instantaneous generator, whose absolute sum is bounded by the full trace norm by pinching. Equivalently diagonalize local Hermitian logarithms of this analytic path and switch labels at crossings. Integration and conversion from radians to unfolded units yield one common end-matching with

    A = N^{-1}sum_i d_i ≤ (|tau|N/(2pi))||B||_1 ≤ C |tau| L³/N.

Accordingly the actual uniform void profile deviates by ≤C |tau| L³/N for EVERY radius simultaneously, and the deterministic physical (C) residual for fixed smooth Laplace tests by ≤C_{I,phi} (|tau|L³/N)^(1/3) when this is small. For L=o(N^(1/3)), the modified and original operators have identical subsequential microscopic laws and identical vanishing status of (C); for L=O(N^(1/3)) the joint limits still have the same vacuum event and normalized density. None of these transfers claim to upgrade the old O(1) Heisenberg energy at this larger layer or to solve the remaining no-vacuum problem for the surgically simplified model. Its M_N still couples the different kick blocks.
