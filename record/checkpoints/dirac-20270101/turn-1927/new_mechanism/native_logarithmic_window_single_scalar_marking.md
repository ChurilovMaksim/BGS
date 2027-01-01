# One explicit scalar probe recovers the native Laplace field through adaptive polynomial windows and prescribed submacroscopic windows

**Scope.** Actual unchanged zero-character U_N=e^(iN10^−80 A_N)M_N, N=41^n, with one common spatial origin. A pure measuring state is prepared once per level from one scalar, with the same scalar for the entire tower. After that preparation, only the original common-origin randomness remains. This proves an all-test, growing-window transfer theorem for genuine measured returns; it does not evaluate the long native return record, the infrared ramp or J₂. TRACE434 already established the one-state exponential mark idea and the fixed-test weak equivalence in probability; TRACE435–436 extend the marked correlations and Heisenberg pair readout. Here the new input is **position spectral mass of an arbitrarily high-rank short arc**, a fourth-order replacement with this mass, an exact bounded gradient, and a single scalar seed valid uniformly in a test family even after its selection.

Write x_i=Nθ_i/(2π) for the actual eigenvalues in unfolded units; choose any orthonormal eigenbasis and D_{ij}=⟨u_i,e_j⟩ in the physical position coordinates. Define B_N=2N⁴+1 and a single scalar s∈[0,1). With indices j=0,…,N−1 prepare the flat state

    v_j(s)=N^(−1/2) exp(2πi B_N^j s),      z_i=√N ⟨u_i,v(s)⟩,       Y_i=|z_i|².

For X uniform on the original length-N circle use the original periodic configuration ξ_N^X and its positive spectral measure W_{N,s}^X with labels weighted by Y_i. Equivalently, the latter is obtained from the one unchanged-unitary scalar return sequence ⟨v_s,U_N^m v_s⟩. Coincident eigenphases are permitted and simply add their observed weights; no change of eigenbasis inside degeneracies affects the measurements or target.

Let L_N=o(log N) be any prescribed sequence, L_N≥1. For a fixed finite M, and all nonnegative real M-bounded, 1-Lipschitz f supported in [−L_N,L_N], define

    Δ_N(f;s) = E_X exp(−W_{N,s}^X(f)) − E_X exp(−ξ_N^X(log(1+f))).

**Native conclusion.** There is an s-full-Lebesgue set on which eventually

    sup_f |Δ_N(f;s)| ≤ C_M L_N/log N + O_M(N^−1/16).                    (1)

Consequently the uniform supremum tends to zero; test selection may be adaptive in s within this class, and no occupancy UI, moment premise, native spectral simplicity, or bound on the number of labels in the underlying window is needed. The almost-sure set may be chosen common for every prescribed L_N and every fixed integer M by using instead all L_N≤cN/log N for the expectation statement and the deterministic covering radius log N for test concentration. For the main claim it suffices to take the deterministic largest test window [−log N,log N] (expectation error not necessarily small there); this one covering controls every shrinking fraction.

For an arbitrary single nonnegative measurable f bounded by M and supported in an interval of length ≤N/(4T) (T=⌊c log N⌋), one has the independent-phase estimator bias ≤C_M ||f||₁/T and the dimension-free tail below. **Section 6 proves the much stronger absolute transfer for every submacroscopic width, with almost-sure predetermined-window schedules and simultaneous adaptive tests of width N^κ for every κ<1/5.** These estimates apply also to any fixed polynomial count of prescribed translations or fixed deterministic weight collections; an origin restriction can introduce its inverse angular-width factor in the gradient proof, so no assertion about every random microscopic re-centering of the original origin is made. Neither (1) nor finite-rank- or sparse-label CLT calculations evaluate the unknown unheated native law.

## 1. The stronger pointwise physical input

TRACE434 Eq.(0) and its cited actual open-chain estimate give max_j |(U_N^r)_{jj}|≤N^−η for 1≤|r|≤T and fixed sufficiently small c,η>0. For each original-position spectral probability measure μ_j=∑_i |D_{ij}|²δ_{x_i/N}, all these Fourier moments are bounded by N^−η. The nonnegative Fejér kernel of order T at every center is ≥c₀T on a width 1/(2T) arc, and its integral against μ_j is at most 1+2TN^−η. Thus, for every j and every short arc A of length at most N/(2T) in unfolded units,

    ∑_{i : x_i∈A} |D_{ij}|² ≤ C/T.                                    (2)

The crucial point is that (2) bounds the **total** spatial spectral projection weight even when A carries many or arbitrarily coincident labels. Taking its trace gives the older counting bound O(N/T), not a microscopic count bound. No replacement by a trace-only assumption gives (2) in an arbitrary preparation basis.

## 2. A dimension-free fourth-order positive-field replacement

Initially let the phases ξ_j be independent Steinhaus. Fix X, periodize f into its one supported short arc, and write f_i=f(x_i−X)≥0 using that arc. Let V_j be the vector indexed by all N spectral labels, with i-th coordinate √f_i D_{ij}. Then the test is exp(−||∑_j ξ_jV_j||²). Compare to independent standard proper complex Gaussians G_j (E|G_j|²=1). Their real-vector mixed coordinate moments through degree three agree with the phase (mean zero, isotropic covariance, all odd moments zero).

The function H(z)=exp(−||z||²) on any complex Hilbert space, treated as a real space, has fourth real directional derivative bounded by C||h||⁴ uniformly in z and direction h: differentiating H(z+th) four times gives a fixed polynomial of Re⟨z+th,h⟩ and ||h||² times H, bounded by the scalar sup of a polynomial in ||z+th|| times that Gaussian. Thus Taylor along the jth summand, with all other terms fixed, cancels the first three Taylor terms (and the constant) and leaves in expectation at most C||V_j||⁴(E|ξ_j|⁴+E|G_j|⁴)=3C||V_j||⁴. Replacing the terms one by one is legitimate for every finite N. By (2),

    ∑_j ||V_j||⁴ ≤ (max_j∑_i f_i|D_{ij}|²)(∑_{i,j}f_i|D_{ij}|²)
                  ≤ (CM/T)∑_i f_i.                                 (3)

In the all-Gaussian comparison DG consists of independent proper Gaussians by exact unitarity, so its Laplace expectation is ∏_i(1+f_i)^−1, precisely the unweighted target at this fixed X. Averaging the error and using E_X∑_i f_i=||f||₁ proves the bias bound C M||f||₁/T. In particular high-rank rare clusters are included without a truncation by their occupancy. No approximate stochastic independence of the true eigenvectors is assumed.

## 3. Exact torus gradient and independent-phase concentration

Write F_f(ξ)=E_X exp(−∑_i f_i|z_i|²). For any independent phase coordinates parametrized in radians,

    a_i=E_X[f_i exp(−∑_k f_k|z_k|²)] ≤ ||f||₁/N,
    ∂_{θ_j}F_f=−2 Re(iξ_j∑_i a_i D_{ij} bar(z_i)).

The transpose Dᵀ is unitary, hence the aggregate squared differential is at most

    4∑_i a_i²|z_i|² ≤ 4||f||₁²/N.                                 (4)

Here the sum of |z_i|² equals exactly N, not just its mean. For completeness, a dimension-free exponential tail follows from the torus Poincaré (nonzero Fourier frequencies have squared Euclidean norm≥1) alone. For any centered differentiable real statistic X with ∑|∂X|²≤Q², apply Poincaré to exp(tX/2):

    M(t)(1−t²Q²/4) ≤ M(t/2)²,      M(t)=E exp(tX),      |t|Q<2.

Iterate at |t|=1/Q. Since log M(t/2^j)=O(t²4^-j) for fixed finite N and X bounded, the limiting term vanishes; and ∑_{j≥0}2^j[-log(1−4^−j/4)] is bounded absolutely. Thus P(|X|>r)≤C exp(−r/Q), and for all p≥1, ||X||_p≤C p Q by tail integration. This is subexponential, not a purported Gaussian concentration. With Q=2||f||₁/√N, it is enough for the almost-sure result. If f=0 then all assertions are immediate.

## 4. A single explicit scalar with all necessary finite moments

For large N and fixed M, approximate exp(−x) uniformly on x∈[0,MN] by its degree-D Taylor polynomial with D=⌊N²⌋. The Lagrange remainder is ≤(MN)^{D+1}/(D+1)!≤exp(−cN² log N); the nonnegative quadratic x used here is always ≤MN because ||Dξ||²=N. Let P_f be the phase trigonometric polynomial obtained by substitution in the phase field and averaging over X. Its uniform difference from F_f, for **every** phase vector including the lacunary one's, is ≤that exponential error. In each Laurent monomial, coordinates have absolute exponents ≤D, as x is a sum of products ξ_j bar(ξ_k). The Laurent exponents in its centered even power p=2⌊N^{1/8}⌋ are bounded by pD<B_N for large N. Integrating such a polynomial under the scalar seed phases exp(2πi B_N^j s) gives exactly its product-torus integral: if ∑a_jB_N^j=0 and every |a_j|<B_N, reduce the smallest-index coefficient modulo B_N repeatedly. Thus the independent-phase center E P_f is also its scalar center; every centered pth moment is exactly preserved. Combining with (4) and the uniform approximation gives

    ||F_f(s)−E_ind F_f||_{L^p(ds)} ≤ C p ||f||₁/√N + 2exp(−cN² log N).       (5)

This is one real seed for the entire tower, not an independence assertion between its digits across dimensions and not an explicit distinguished seed with proven properties. Its large integer exponents are a mathematical finite-resolution prescription, not a practical phase generation algorithm for astronomical N.

## 5. All Lipschitz local field tests simultaneously; inversion

For f,g nonnegative, the original and observed Laplace fields are both deterministically Lipschitz in the test in L¹:

    |F_f−F_g| ≤ ||f−g||₁,
    |E_X∏(1+f_i)^−1−E_X∏(1+g_i)^−1| ≤ ||f−g||₁.

Indeed |e^−a−e^−b|≤|a−b| for a,b≥0, the weighted and counting first moments over the origin equal exactly the uniform density, and log(1+t) is 1-Lipschitz. For the latter equality of weighted first moment, only the exact sum of marks N is used.

On the deterministic window [−log N,log N], choose an L¹-net of the M-bounded unit-Lipschitz functions at error ≤N^−1/16/10 by gridding at resolution d≈N^−1/16/log N and rounding ordinates to that resolution. Piecewise linear nonnegative M-bounded approximants can be used, not necessarily exactly unit-Lipschitz; net log cardinality is O_M(N^{1/16} (log N)^3). They are all supported in that window (or in a one-grid-width collar if needed). In (5) their norms ||f||₁=O_M(log N), so the ratio of the L^p bound to N^−1/16 is O_M(N^{-5/16}log N)+o(1). Markov and the union bound show that the exceptional probability across the entire net is exp(−c N^{1/8}log N+O_M(N^{1/16}(log N)^3)), summable on the 41 tower. The L¹-Lipschitz bound extends this to all tests in the class, and even all tests chosen after the seed within it. Now restrict to f with support [−L_N,L_N]; its bias (3) is ≤C_M L_N/T, so Borel–Cantelli proves (1). Intersect only the full-measure sets over integer M, using the same maximal window; this handles any deterministic L_N=o(log N) and a bounded test valued in that family. The random preparation is not averaged as a substitute for the spectrum or as a new point-process ensemble.

For the inverse statement on every fixed window, the family of nonnegative C_c tests is determined by the bounded-Lipschitz ones after allowing a fixed Lipschitz constant H (the same net argument or rescaling the grid handles every finite H, intersect countably); composing f=e^g−1 in the transfer recovers the unmarked Laplace functional at every nonnegative Lipschitz g of compact support. Thus a single frozen scalar works with the sole physical common-origin shift for every limiting marked/unmarked weak comparison, with the growing-window error independent of microscopic count moments. The actual field's unknown limit is still the fundamental remaining physical quantity.

**Boundary of method.** If the unitary were taken diagonal in the chosen preparation basis with equally spaced eigenvalues, the short normalized traces would vanish, but the weights of the prepared state would be exactly one, not exponential, on every line. Its positional spectral projection mass violates (2). The native pointwise short-time control is therefore essential. If a window length is a fixed nonvanishing proportion of log N, the bias bound in (3) alone gives no convergence; §6 overcomes this limitation by distinguishing small and large positive fields. TRACE434's fixed-test law is not re-proved as a new discovery.

## 6. Stronger all-submacroscopic extension: the pointwise large-field estimate and polynomial test windows

The small-rank bias estimate (3) is not the final scale. Indeed covering any supported arc of unfolded length 2L by Fejér-width subarcs gives, for L<N/4,

    sup_j μ_j(support of f) ≤ C α,        α=T⁻¹+L/N.

At a *fixed* origin write R=∑_i f_i and X_f=∑_i f_i|z_i|², a positive quadratic form of the phase vector. Its mean is exactly R. If A=D*diag(f_i)D, expansion of the independent-phase fourth moments gives

    Var X_f = Σ_{j≠k}|A_{jk}|² ≤ Tr A² = Σ_i f_i² ≤ M R.

For R>0, Chebyshev and positivity give E e^−X_f ≤4M/R+e^−R/2; the Gaussian target satisfies ∏_i (1+f_i)^−1 ≤e^−R/(1+M) because log(1+t)≥t/(1+M) on the supported range. The replacement argument (3) gives error≤CMαR at **every** fixed origin. Combining small and large R (split at α^−1/2), including R=0 where there is exact equality, yields

    sup_X |E_ind exp(−W^X(f)) − exp(−ξ_N^X(log(1+f)))|
        ≤ C_M sqrt(T⁻¹+L/N).                                         (6)

In particular this bound already handles all submacroscopic support widths L=o(N), arbitrary nonnegative measurable profiles bounded by M, and arbitrary rare origin positions, before origin averaging. Use the smaller of this and the earlier averaged bound (C_M ||f||_1/T) when the short-arc condition holds.

Moreover (4) improves, because the exact weighted derivative uses that same positive field:

    ∑_j |∂_{θ_j}F_f|² ≤ 4 max_i a_i Σ_i a_i|z_i|²
                         ≤ (4||f||₁/N) E_X[X_f e^−X_f]
                         ≤ 4||f||₁/(eN).                             (7)

This uses no independent-phase averages and holds for every phase realization. All earlier product-torus tails apply with the alternative gradient bound (Q=2 sqrt(||f||_1/(eN))) here. The finite Laurent approximation of §4 matches every even moment p with pN² < B_N for sufficiently large N (more conservatively pN²<B_N/2). Thus:

**(i) Arbitrary prescribed submacroscopic fields.** In probability over the single scalar for every predetermined f_N supported on an arc of size 2L_N=o(N), uniformly M-bounded, the original one-state/full-spectrum Laplace difference tends to zero. This follows using p=2 and (6),(7). If L_N≤C N/(log N)^ε for any fixed ε>0, then on the tower the difference converges to zero almost surely. More precisely set p_N=2⌈A log(2+T)⌉ for a sufficiently large absolute A. Using (5) with the improved (7), Markov at a sufficiently large constant times p_N sqrt(||f_N||₁/N), plus the uniform Taylor remainder, gives exceptional probability at most T^-3. Thus eventual error is bounded by

    C_M sqrt(T⁻¹+L_N/N) + C log(2+T) sqrt(||f_N||₁/N) + exp(−cN²),

which tends to zero on the stated scales. Any prescribed countable list of such experiments can use the same scalar full-measure set. At arbitrary o(N) width without a rate, this statement gives convergence in probability only.

**(ii) Entire adaptive bounded-Lipschitz families on polynomial windows.** For any fixed 0<κ<1/5, take the common deterministic test window [−N^κ,N^κ]. Put b=(1−5κ)/16>0 and a=2κ+2b. In the proof of §5 use L¹-net error N^−b/10, grid length comparable to N^−b/N^κ, and p_N=2⌊N^a⌋. The grid-and-rounded-ordinate net log size is O_M(N^{2κ+b} log N). The improved bound (7) gives the p-moment scale O_M(N^{a+(κ−1)/2}), which relative to N^-b equals O_M(N^{−[(1−5κ)/2−3b]})→0. Also a<1/2, so the scalar moment matching continues to hold with B_N=2N⁴+1. Therefore the all-net exceptional probability is bounded by exp(−c N^a log N+O_M(N^{2κ+b}log N)), summable. The exact L¹ control extends to all M-bounded 1-Lipschitz supported tests, including any adaptive selections, and (6) is O_M(T^-1/2). For almost every same scalar,

    sup_{0≤f≤M, Lip(f)≤1, supp f⊂[−N^κ,N^κ]} |Δ_N(f;s)|
        ≤ C_M /sqrt(T) + O_M(N^−b)                                  (8)

eventually. All rational choices of κ<1/5 (and hence all smaller real choices), all fixed M, and fixed finite Lipschitz bounds may share a full-measure set. This polynomial window result is stronger in width than (1), while (1) retains its sharper small-window bias. The almost-sure and adaptive assertions in (8) concern **tests of a single one-origin Laplace field**, not an assertion that every possible individual weighted microscopic configuration has exactly independent marks. The larger support theorem is possible because very large total positive fields make both Laplace tests negligible. There is no analogous bound here for arbitrary signed unbounded moments.

These cannot be deduced from a mere max individual eigenvector entry or unmarked short-trace cancellation: the Fejér arc spectral **projector** bound and the exact sum of one-state marks are the actual measured native inputs. Nor do (6)–(8) compare the literal unheated field to a free gas, evaluate the infrared budget, or determine the BGS law without its unknown actual long-return limit.
