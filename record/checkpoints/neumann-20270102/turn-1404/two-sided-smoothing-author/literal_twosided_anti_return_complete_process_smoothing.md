# The two genuine opposite half evolutions smooth every matrix input, even with an idle quantum reference

Use the original FM001 at fixed τ=10⁻⁸⁰, N=41^n. Let p be uniform on its true anti-grid Γ_h, optionally conditioned on any rectangle I of the locally resolved class in 46e78279: h≥C₀ log(2N), both side lengths ≥exp(−εh), no time ceiling. Increase C₀ and reduce ε as needed. Use actual consistent flat charts on I at p and on −I at −p; each is fixed across that whole patch. Let P_p:E_p→E_(−p) and Q_p:E_(−p)→E_p be the two TRUE h-step physical unitary evolutions around the 2h orbit with its deck, so F_(2h,p)=Q_p P_p. On normalized Hilbert–Schmidt *process* space define the unitary R_p:M(E_(−p))→M(E_p) by R_p(X)=Q_p X P_p. It is not replaced by a conjugation or a pair with independent labels; the overall scalar lift disappears on the associated output state. Let S_(h,I)(ρ)=E[R_p ρ R_p*] be its random-unitary channel on a space of dimension N². Here R_p* is its Hilbert-space adjoint on all of M_N; ρ is an operator on that process space, not on the original N-dimensional physical fibre.

**Theorem.** There are C,η>0 depending only on the literal map such that every allowed h,I obeys

    sup_(||X||₂=||Y||₂=1) E |tr(Y* Q_p X P_p)|² ≤ C N^(−η).              (1)

Thus the full two-insertion native form factor is small for simultaneous arbitrary input/output probes, without assuming either probe is unitary, bounded in operator norm, low rank, or selected before the full ensemble is examined. Equivalently S_(h,I) sends EVERY density matrix to op norm ≤C N^−η, so even its *minimum output min-entropy* is ≥η log N−O(1). Uniformity extends to S_(h,I)⊗id_R on every finite idle quantum reference R and every possibly entangled input. No arbitrary sheet-dependent probes, evolving/interacting ancilla, zero-fibre singleton or a shared-label independence assumption are permitted.

Taking X=I recovers a possibly weaker exponent in the one-input af617e34. The essential new issue is that deleting the centre input by Cauchy is not valid for a large nonunitary X: both coherent marginals would depend on the *same* remaining labels. The singular-value split and the two independent groups on the SAME physical arc resolve this.

## 1. Full tensor comparison with TWO endpoint insertions

Let tr=Tr/N, ||D||₂²=tr(D*D). For any X,Y use the full matrix-space maps T_Y(Z)=Y*ZY and T_X(Z)=XZX*. The exact squared UNnormalized target is

    Tr_M[T_Y Ad(Q_p) T_X Ad(P_p)]
      = Tr_(M⊗M)[(T_Y⊗T_X) Swap (Ad(P_p)⊗Ad(Q_p))].                    (2)

Indeed the first trace equals |Tr(Y*Q_p X P_p)|² by vectorization. The coordinate-free trace-swap identity contracts the two inter-fibre maps in precisely this order. With two arbitrary nonunitaries, scalar–traceless intermediate terms need NOT vanish; (2) uses the FULL M⊗M rather than silently compressing it. Its dimension is N⁴ and ||T_Y⊗T_X||≤N² for HS-unit tests.

The full pre-swap estimate needed here follows by running the geometric calculation 04f42149 §§1,3–4 in the full matrix bundle. Its defining one-step inequality (5) is proved there directly from the actual physical one-step Duhamel op difference, costing at most twice that bound on Ad over *all* matrices and twice again on the tensor; it is not an estimate supplied only on a traceless irreducible. Full deck covariance and involutive swap formula (3) are exact. Identities (8) and the true stable/unstable T,S finite products act on the full bundle. Inequality (9) is just their geometric tails under that same (5), using full unitarity, and the many-shift telescope of (10) again uses only full unitaries. Thus with the geometry in 46e78279 (3) and K large enough the difference of the full before-swap products has op norm O(N^−12) for every fixed baseline and prescribed full label array. Norms and fibre dimensions above absorb the loss in (2), and after division by N² the result is uniformly inverse-power accurate. This is a new application of the full step inequalities, not a purported deduction of mixed-block op bounds on other irreducibles. Raw normalized observables are ≤1 by normalized HS Cauchy for arbitrary HS-unit probes because left/right multiplications by P_p,Q_p are unitaries on HS. The reindexing lemma at the protected origin seam of the true anti-grid still gives relative error O(N^−3) on each allowed rectangle. Flat lifts at p and −p carry X and Y unchanged back to their baseline coordinates; excluded crossing strips for both charts are bounded as in 46e §3 and af617e §1. The source rectangle orientation may be chosen so the chart for −p is the opposite lifted rectangle including its true deck.

Put the distinguished small square Q_M marker (M=floor(N^(1/10000))) at an INTERIOR selected centre in the first half, with one group of r independent broad labels before it and another disjoint group of r after it, each group on genuine protected dates of the same first-half orbit. Take r fixed but large enough for the polynomially inflated all-base box 8218c522(A) to have r-step traceless error e_N≤N^−10. Enlarge constants in the log entrance and local mesh budget of 46e for 2r+1 active pulses. The second half still uses exactly the opposite signs for these same labelled dates.

Cyclically cutting the approximating physical product gives

    tr(A_k U_y C_(−k) V_(y,Y)),     U_y=L_y X B_y.                       (3)

Here L_y and B_y have the true deterministic unshifted unitary backgrounds and the two DISJOINT sets of independent broad labels on the arc crossing the midpoint −p from the first marked occurrence to the second. It contains the later first-half group on one side of X, and the oppositely signed earlier group in the second half on the other. The companion arc crossing the origin carries Y*; ||V_(y,Y)||₂=1 irrespective of its dependence on the two groups. Each of L_y and B_y therefore has a one-adjoint channel at distance at most e_N from depolarization in induced HS norm. This is independence between different *chosen pulse dates*, not independence between the two half evolutions. Directly on the whole Q_p half (or its approximating tape), conditional on k and after factoring, all its broad labels appear once at independent dates: its ordinary one-body adjoint also contracts traceless by at most e_N, even without separating its two groups.

## 2. Split the middle probe by its actual singular values

Fix a small b>0 to be set last, D=N^b. Write X=X_lo+X_hi by its SVD, cutting at singular value D. Each piece has normalized HS norm ≤1; ||X_lo||op≤D and rank X_hi≤N/D². Linearity and the squared triangle allow a factor two to bound the sum of their individual expected energies. For the high piece, on the true factorized tapes (condition k) use normalized and unnormalized Cauchy correctly:

    |tr(Y* Q X_hi P)|²
       ≤ (rank X_hi/N) tr[YY* Q X_hi X_hi* Q*].                         (4)

Indeed the absolute trace is ≤normalized trace norm, then ≤(sqrt(rank X_hi)/N) times the unnormalized Frobenius norm; the right final P is unitary and disappears from that norm. The square-root N from Frobenius/normalized HS yields (4). Both positive input/output densities in the last trace have trace ≤1 and normalized HS norm ≤√N. The one-coordinate design on Q therefore bounds its conditional expectation by 1+N e_N. Thus the high contribution is O(D^−2), for ALL Y. No symbol calculus for a high-rank projector or random control of both legs was used. Reindexing (2) is applied to individual fixed pieces with the same caps prior to this estimate.

For X₀=X_lo let a=||X₀||₂²≤1. Then U_y=L_y X₀ B_y satisfies ||U_y||op≤D, ||U_y||₂²=a. For x_k=A_k U_y C_(−k), the same positive Gram bound as 830229 §2 bounds the square of the mean |tr(x_k V_(y,Y))|² by the mean square of <x_k,x_k′>. The vector testing them need only have HS norm one; the x_k have norm ≤1 and need not be unitary. TRACE1308=98bb92bd supplies in each own shifted positive rank-one Gaussian frame T_i the coefficient replacements

    A_k* A_k′ ≈ phase·T₁(f_d),    C_(−k′) C_(−k)* ≈ phase·T₂(f_(−d)),    d=k′−k,

with normalized HS error O(N^−γ₀), γ₀>0, uniformly for the chosen square (use the actual coherent-isometry multiplicative-domain estimate of the independent 9012 review). The error in the tracial Gram entry is at most O(D² N^−γ₀) by HS Cauchy, using ||U_y||op≤D and ||U_y||₂≤1; the weaker D² is enough. Thus the squared Gram test is controlled up to the same error by the true nonnegative mesh joining

    λ_y(z,w)=tr(E_z U_y E′_w U_y*),      η_y=(s(z)−s(w))_* λ_y.

Its total mass is a. Marginals are NOT the fixed structural meshes when X₀ is nonunitary, but satisfy pointwise λ_(y,1)≤D² μ₁ and λ_(y,2)≤D² μ₂, because U_y U_y*, U_y*U_y≤D² I; μ_i are the normalized trace measures of their genuine shifted rank-one resolutions. Furthermore

    ||E_y λ_y−a μ₁×μ₂||_(TV) ≤ 2 N D² e_N.                               (5)

In fact E_y Ad U_y=Φ_L Ad X₀ Φ_B, with Φ_L,Φ_B independent one-leg channels. Replacing both by the exact depolarizer costs ≤2D²e_N in induced Hilbert–Schmidt norm; Δ Ad X₀ Δ=a Δ by normalization. Test each positive pair of rank-one effects, sum using Σ_z||E_z||₂=√N on each original mesh, then push forward. This does not claim either realized marginal is close to μ_i or that every realized λ_y is product.

## 3. Quantitative collision with dominated random marginals

For every torus Borel E, offset t, resolution ρ=N^−1/20000, positivity and the two pointwise dominant marginals give for each y

    η_y(B(t,ρ)) ≤ D² [ μ₁(Eᶜ)+μ₂(E^(+ρ)−t) ].                              (6)

Integrating against η_y, of mass a≤1, and averaging (5), the expected two-draw near-collision is bounded by

    D² [ μ₁(Eᶜ)+(μ₂*μ₁*checkμ₂)(E^(+ρ)) + 2 N D² e_N ].                   (7)

Both factors use the SAME λ_y. The structural e₂ discriminator in 901271cb §§2–3 chooses E from a common D₀ log N-step test with distinct true means |z| and |z|³, and bounds the first two probabilities uniformly by C N^−s for some s>0. The bounded squared Fejér character kernel contributes O((Mρ)^−2) off the near-diagonal, uniformly since η_y has mass a≤1. Source comparisons and (7) now give for the low part, before taking the square root,

    C[D² N^−γ₀ + D² N^−s + N D⁴ e_N + (Mρ)^−2].                         (8)

First freeze the physical mixing/Gibbs exponents and r. Choose b>0 so small that 8b<min(γ₀,s,1/10000,1). Then (8) and its square root are inverse powers, and (4) costs O(N^−2b). Adding the two pieces and the previously bounded physical/mesh errors proves (1). The exponent is not asserted to reach 1; still no O(N)-calendar signed pin follows. The high/low split is essential: (6) alone with the unrestricted bound D=√N would lose too many powers.

## 4. All process inputs including an idle reference

For any density matrix on M_N, first take a pure input X of normalized HS norm one and test the output against an arbitrary pure HS unit Y. This gives (1) exactly; decompose a mixed input to get the same cap by convexity. For an idle reference choose an orthonormal reference basis and write arbitrary pure input, output test as vectors with components X_i,Y_i in process HS space, Σ||X_i||₂²=Σ||Y_i||₂²=1. The physical coefficient is Σ_i <Y_i,R_p X_i>. Its L² norm over the TRUE same p is at most the sum of the individual L² norms, ≤C^(1/2)N^(−η/2) Σ ||Y_i||₂||X_i||₂ ≤ C^(1/2)N^(−η/2); no independence between these terms is used. This proves the claimed reference-uniform extension. It does not show fast mixing in diamond distance to full depolarization; e.g., a sparse genuine unitary design can still be readily distinguished from that target. The windowed ensemble is physical but retaining a single sheet or a label-dependent predictor could defeat this conclusion.
