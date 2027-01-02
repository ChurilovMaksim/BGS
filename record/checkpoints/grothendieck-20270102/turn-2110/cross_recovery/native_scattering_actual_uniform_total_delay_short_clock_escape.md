# Actual uniform total scattering delay from sublogarithmic positive area escape

This gives the actual first-order total delay strong uniformity on the necessary N=41^n tower, for a genuine fixed smooth absorbing aperture with fixed-hole FUP as in d8b. It also permits slowly shrinking auxiliary apertures by diagonal choice. No local scattering eigenphase independence is inferred. The proof uses a full short-time corrected Weyl trace input to avoid applying unmarked trace estimates to an open word.

## Exact determinant and delay Fourier law

For the unitary colligation M=[[A,B],[C,D]],

    det S(z) = det M det(A*−z I)/det(I−z A).                       (1)

Indeed the block matrix [[I−zA,−zB],[C,D]] has Schur determinant det(I−zA)det S; multiply on the right by M* to obtain triangular [[A*−zI,C*],[0,I]]. For stable A, on |z|=1 the Wigner–Smith trace is the logarithmic phase derivative of this determinant, hence exactly

    Tr T_S(z) = N + 2 Re Σ_{k≥1} z^k Tr A^k.                     (2)

The absolute Fourier series converges for each finite stable A. The objective here is its uniform normalized remainder estimate as N grows.

## Actual short trace cap for the open word

Fix a real smooth absorbing symbol q∈[0,1] with q≤κ<1 in a nonempty open physical ball, Q=AW_N(q), A=UQ. Assume the actual fixed-hole stable FUP with ell=O_D(log N), ||A^ell||≤N^-D for arbitrary D (fixed ell choice for each D). Retain the actual short-log Egorov and ordinary Weyl product calculus from maintained native_uniform_microscopic_subspace_quantum_ergodicity.md. At k≤t0=floor(sqrt(log N)), these give

    A^k=Op_N(b_k) U^k+O_op(N^-c),  b_k=Π_{j in a consecutive k-range} q∘F^j,  (3)

where c>0 fixed, and each fixed derivative seminorm of b_k is e^{O(k)}=N^o(1), so its absolutely summable ordinary Weyl Fourier mass is N^o(1). Orientation or cyclic shift of consecutive range immaterial to the area estimate below. To justify (3), move the k physical Q letters across successive U powers by their true Egorov, costing k times polynomially small op errors at sublog times; AW/Weyl fixed-order error is equally negligible. Compose pullback symbols by the fixed-order product estimate with seminorm e^{O(k)} (Leibniz, since |q|≤1 and fixed derivative order touches only a bounded number of factors). These are polynomially small errors, even summing k times. The maintained logarithmic Egorov proof has finite fixed seminorm dependence, sufficient here.

For literal N=41^n, TRACE1540 (1) gives a complete short-clock Weyl vector comparison in normalized trace, not just a scalar unmarked estimate. Its pointwise unnormalized error costs O((k+1)/N+2^-k). Its corrected translated closing root sum for ANY literal Weyl label has cardinality ≤exp(C k), with stability determinant inverse square root bounded and corrected coefficient modulus ≤exp(Ck) (uniform real translated map cone and uniform vertical coefficients of TRACE765–766). The root count is the actual translated closing map count: hyperbolic derivative determinant has fixed sign and degree det(I−M^k), so every nondegenerate root contributes same local degree. Therefore

    sup_l |Tr(W_l U^k)| ≤ exp(C k)+O((k+1)/N+2^-k), 1≤k≤t0.

Ordinary Weyl periodic alias signs have modulus one. Inserting the Fourier series of b_k into (3) and using this uniform bound yields

    sup_{k≤t0} |Tr A^k|/N ≤ N^-c'                                 (4)

for some fixed c'>0. This uses the genuine all-label corrected short-clock theorem and real Fourier marks; no absolute sum at Heisenberg time. Scope on all odd N beyond the verified short-trace input is not asserted.

## Positive sublog area escape controls all later traces

The same product calculus and normalized trace estimate at k=t0 give

    ||A^{t0}||_{2,N}² = ∫ Π_{j<t0} q(F^j x)^2 dm(x) + O(N^-c'). (5)

For a fixed ball the classical integral decays exponentially in t0. Here is the underlying elementary Gibbs argument, requiring the actual mixing Anosov finite Markov coding and area Hölder Gibbs measure (maintained positive periodic transfer uses this measure). Choose a finite cylinder with image inside a smaller ball where q≤κ, avoiding the coding-boundary ambiguity (area zero). Mixing finite-state graph gives a fixed-length bridge from any last state to that cylinder, padding to one common sufficiently large length if needed. The fixed-length completion cylinder has conditional probability ≥p>0 under area Gibbs uniformly over any preceding finite admissible word: the Gibbs upper/lower cylinder ratio and bounded Hölder distortion leave only a fixed number of new symbols and fixed Gibbs constants, with no preceding-length loss. By refining to whole disjoint blocks of one fixed length b, each block therefore supplies a visit success indicator with conditional probability ≥p given the previous complete blocks. The required centered cylinder coordinates are all inside that block, hence the indicators are measurable with respect to the block prefixes. For a finite number of full blocks, repeatedly condition on the preceding prefix and use E[κ^{2 I}|past]≤1−p(1−κ²)<1. The pointwise survival product in (5) is at most κ^{2 Σ I}. This proves C exp(−c t0) bound; unused endpoint blocks cost at most one. No stochastic independence or signed Gibbs phase cancellation is assumed.

By contraction, for every k≥t0,

    |Tr A^k|/N ≤ ||A^k||_{2,N} ≤ ||A^{t0}||_{2,N} ≤ C exp(−c t0/2)+O(N^-c'/2).

Summing from t0 to ell=O_D(log N) tends to zero; the earlier interval by (4) also tends to zero. Beyond ell the FUP norm tail sum ≤ell N^-D /(1−N^-D) gives negligible normalized trace sum. Consequently the actual uniform first-order total delay law is

    Σ_{k≥1}|Tr A^k|/N→0,      sup_{|z|=1}|Tr T_S(z)/N−1|→0.     (6)

For any sequence of fixed-radius physical smooth absorbing q_j with independently verified fixed-hole FUP, choose N_j so the fixed-j estimates (6) hold past N_j with error ≤1/j and ell≤log^{1+1/j}N; then j(N)→∞ slowly gives the same uniform total delay on a physically shrinking choice. The closed U remains exactly unchanged; only the auxiliary aperture varies. This statement remains conditional on the explicit fixed-hole FUP assumption and the maintained native short-time calculus. It has no second-order spectral law consequence by itself; the normalized trace of delay is not the delay matrix on individual scattering eigenspaces, and its uniform constant cannot force signed return-count covariance.

## Stronger actual hard aperture companion (authenticated prior prerequisites)

The preceding fixed smooth variant is not the only actual realization. The already verified exact physical hard aperture at raw source 1b22a51a, `record/checkpoints/grothendieck-20270102/turn-1627/half/result/native_physical_aperture_exponential_proper_delay_law.md`, ref ba7c1b7b, Git blob 551ee3f0d5dc1834c0e5b5780d54d107e771979a, proves the genuine hard gap for P=1_[1/2,1](AW(b)), Q=I−P, A_Q=QUQ on QH: ||A_Q^n||≤2^−floor(n/T_open), T_open=O(log³N), by actual undamped observation. This is not a deep smooth FUP monotonicity assumption. The hard first-return V(z) on PH has exact determinant Schur identity and total delay trace as in that source. The stronger prior raw05a2bfb, `record/checkpoints/grothendieck-20270102/turn-1640/half/result/native_induced_exponential_delay_all_moments_and_Heisenberg_clock_variance.md`, ref b7a92168, Git blob 3af33823375e2f767cbd7486455c16b916b57a83, provides transition η=exp(−(loglog N)^2), ||P−AW(b)||_(2,N)≤C√(aη)+N^−1/2+o, generic-center area no-hit μ(τ>n)≤C exp(−c a n), and the all-fixed-moment proper delay law and matrix relative clock variance. These inputs are authenticated by the named refs and blob IDs; the latter matrix variance does not imply scalar trace concentration.

For this literal hard aperture, replace every Q=I−P by I−AW(b) in each product of at most t0=sqrt(logN) true contracted steps: telescoping in normalized HS costs ≤t0(C√(aη)+N^−1/2+o), smaller than every inverse fixed log power. Normalized trace cost is bounded by the same normalized HS. At early k the smooth product proof (3) and absolute all-label trace estimate hence give |Tr (UQ)^k|/N=O(log^-D N) for every fixed D. The derivative seminorms of b and its sublog compositions are N^o(1), so all errors from true one-step calculus are still N^−c. At t0 the classical smooth survivor product differs from hard indicator survival only in the union of t0 physical transition-annulus preimages of area O(t0 aη). The prior actual no-hit bound then gives (5) with hard aperture normalized HS² error O(log^-D) and survival ≤C exp(−c a t0). Contraction propagates the normalized HS smallness to all later times. The nonzero trace of (UQ)^k is exactly Tr A_Q^k by the block triangular form, and ||(UQ)^k||≤||A_Q^{k−1}||. Sum to ell=T_open ceil((log N)^2), at most O(log^5 N), and beyond use the hard geometric tail with ratio 1/2 per T_open; this yields the actual stronger weighted law

    Σ_{k≥1} k^j |Tr A_Q^k|/N →0                  for every fixed j≥0.      (7)

The trace determinant Fourier relation for reduced V follows either from the full colligation with Q a projection (decoupled −1 external channels contribute no derivative), or the direct unitary Schur determinant on QH⊕PH; its total winding is N, not r. Hence normalized total proper delay converges to one in every fixed C^j angular norm. This is genuinely stronger uniform first-order trace normalization for the existing exact r×r physical first-return matrix, and complements the prior phase-averaged normalized Schatten all-moment law. It is not a scalar connected pair-law calculation. The generic center and necessary N=41^n tower scope remain explicit.
