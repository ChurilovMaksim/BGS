# Polynomial-time fixed-curvature diffusion gives a simultaneous power-small mixed Lie packet

**Actual scope.** Assume the extensive genuine horizontal frame and normalized four-body Ward hypotheses of raw Hilbert turn-0532 SHA319c59da… and turn-0538 `native_fast_winding_endogenous_Lie_packet.md`. Their nonlinear self-Brownian scheme gives logarithmically small *intrinsic* bracket leakage. This independent modification uses a fixed physical curvature covariance, hence can run at polynomial intrinsic time, and yields power-small *mixed* Lie invariance while preserving the near-Heisenberg genuine winding Hellinger rate. The two results are complementary, not interchangeable: the first input in the mixed bracket here is the original rare-curvature seed, not the selected new ellipsoid itself. No native compact reconstruction or BGS closure follows from that distinction being overlooked.

## 1. Fixed coherent generator and polynomial Ward budget

Use normalized one-body matrix metric tr_N AB on traceless Hermitians. Let X_0(x) be the actual isotropized rare curvature seed, a positive real covariance of trace one. From turn-0532 §1,

    ||X_0|| <= N^{-eps_*+o(1)},  S_1(X_0)=E_{A~X_0}A^2 <= (1+o(1))I,
    ∫ theta_0(x) dx <= N^{-.79},
    theta_0(x)=E_{A~X_0}||J(A)Psi_x||^2.

Here J(A) is the true additive derivative on all four balanced physical slots (plus passive logical fiber), Ψ_x is the normalized purification, and T_x its positive one-body tangent form. The small-tangent projector K_x=1_{[0,1]}(T_x) obeys ∫rank K_x≤N^{1+o(1)}, I-K≤T. Let ν be a symmetric genuine polynomial-winding test with

    delta_x=E_{g~nu}||(R_g-I)Psi_x||^2,   ∫delta_x dx <= N^{-1+eta_N}, eta_N→0.

It may include the designated native word tests in the nonlinear predecessor. Fix 0<a<.79 and a fixed 0<sigma<1-a (or an admissible vanishing sigma_N as below). Put T=N^a, M=N^{1-a-sigma}. On real matrix space write B_A=i[A,·], skew adjoint, u_g=Ad_g orthogonal. Evolve a **linear**, time-independent covariance semigroup

    dX/dt = (1/2) E_{A~X_0} [B_A,[B_A,X]] + M(E_g u_g X u_g^* - X), X(0)=X_0.

All random test matrices here are analytical operations applied to the genuine measured curvature; the external jumps are precisely genuine common-origin physical gates, not independent opposite-shore histories.

Construct the semigroup by finite-dimensional Lie–Trotter: a small Brownian step of duration h takes the average of conjugations by exp(±sqrt(h) B_A) with equally likely signs, and independent genuine Poisson jumps. For any fixed N the symmetric step has generator (1/2)E[B_A,[B_A,·]] by a dominated second-order difference quotient; E||B_A||² is finite. Thus for each t there is a probability law of physical unitary matrices U_t (limit of the preceding finite products on compact U(N)) such that

    X(t)=E u_{U_t} X_0 u_{U_t}^*.

The same product laws, in the actual collective representation and with inverse orientation, have mean

    E R_{U_t}=E R_{U_t}^*=exp(-t C),
    C=(1/2) E_{A~X_0} J(A)^2 + M(I-E_g R_g) >= 0.

This follows from the same symmetric exponential step and independent Poisson jumps; both generators are self-adjoint negatives, hence their Lie–Trotter limit is self-adjoint even if they do not commute. The two displayed identities can be obtained from the same weakly convergent product laws because all finite-matrix representations are continuous; no independent relabeling between them occurs. In particular

    E||(R_{U_t}^*-I)Psi||² =2<Psi,(I-exp(-tC))Psi>
       <= t(theta_0+M delta_x).

The seed collective Casimir S_0=E J(A)^2 has op norm ≤16||S_1(X_0)||≤32. By covariance under this same U_t,

    S(X(t))=E R_{U_t} S_0 R_{U_t}^*,
    theta_x(t)=Tr(T_x X(t)) <=2 theta_0(x)+64 t(theta_0(x)+M delta_x).

Crucially there is **no factor exp(Ct)** (the generator is fixed, unlike self-Brownian). All t≤2T therefore satisfy

    ∫theta_x(t) dx <= O(N^{a-.79}+N^{-sigma+eta_N}).               (1)

Also ||X(t)||≤||X_0|| and S_1(X(t))≤(1+o(1))I by convex conjugation. This is a genuine polynomial intrinsic time budget. For sigma→0 one may take sigma_N≥max((logN)^-.01,sqrt(eta_N^+)) with sigma_N eventually less than 1-a. Then the RHS of (1) decays faster than any reciprocal power of logN, not a fixed negative power uniformly in sigma.

## 2. Positive entropy selection at both rates

At a fixed base and time use eigenvalues λ_i of X(t). Define symmetric w^0_{ij}=E_{A~X_0}|(B_A)_{ij}|² and w^g_{ij}=E_g |(u_g)_{ij}|² in this orthonormal real eigenbasis; w^0 row sums ≤4||S_1(X_0)||, w^g row sums =1. The entropy production is

    d(-Tr X logX)/dt = D_0+M D_g,
    D_j=(1/2)Σ_{i,k}w^j_{ik}(λ_i-λ_k)(log λ_i-log λ_k) >=0.

This is the same exact diagonal derivative as in turn-0532: the mixed generator has fixed X_0, whereas the evolving *target* X supplies its eigenvalues. At zeros use X+zI in entropy regularization; each derivative summand increases to the displayed nonnegative expression as z↓0, and entropy endpoints converge. Time-base integral ≤2logN. Select one t∈[T,2T] with ∫(D_0+MD_g)≤2logN/T; outside base mass o(1) jointly obtain

    D_0 <= N^{-a+o(1)},    D_g <= N^{-1+sigma+o(1)},
    theta_x(t) <= (N^{a-.79}+N^{-sigma+eta_N})^{1/2} × O(1),
    rank K_x <= N^{1+beta} for any fixed beta>0.

For the first two use Markov with a diverging polylog factor; for the third use (1) and a square-root threshold. Hence θ remains power-small for fixed σ or faster than reciprocal powers of log N for admissible vanishing σ.

For either weighted symmetric matrix w=w^0 or w^g, set l_i=min(5logN,-log λ_i). Bounded row sums, ratio-two split, and Cauchy give

    Σ_{i,k} λ_k w_{ik}|l_i-l_k| <= C(sqrt(D)+D).                (2)

On comparable eigenvalues λ_i/λ_k∈[1/2,2], sqrt(λ_k)|log ratio|≤C|sqrt(λ_i)-sqrt(λ_k)| and 4(sqrt(s)-sqrt(t))²≤(s-t)(log s-log t); Cauchy uses Σ λ_k w_{ik}≤C. For ratios outside this interval λ_i+λ_k≤3|λ_i-λ_k|, directly paid by D. Positive-to-zero transitions of nonzero weight have infinite D and are absent at the selected finite-rate bases. Clipping can only lessen the log difference.

Use a common random log-grid shift of bin width w=(logN)^.9. Its expected weighted hard crossings for the two laws are at most the respective bounds (2) divided by w. Use a triangular smooth taper f supported [0,1], positive on its interior, equals one on [.001,.999], as raw Hilbert turn-0538. The expected total lost soft mass ≤.002. Choosing constant Markov multipliers gives one shift with both crossing bounds and retained smooth mass≥1/2. Choose a smooth bin of largest mass p≥c(logN)^-.1, hard eigenprojector P, hard mass p_h≥p, real subspace V=ran P, and

    Q=X f_j(l)^2/p,   Q_h=PX/p_h.

A bin hitting the clipped bottom has mass at most N² exp(w)N^-5=o(p), hence cannot be chosen. Thus true log and clipped log agree on the selected support, and both Q,Q_h have precisely V as support; Q_h has condition ≤exp(w). By the same Ky Fan dimension argument as turn-0532,

    N^{eps_*-o(1)} <= d=dim V <= N^{1+beta+o(1)}.

Indeed d≥p/||X||; and Tr((I-K)PX)≤theta=o(p_h), so Tr(KPX)≥p_h/2 and eigenvalue comparability gives d≤2 exp(w)rank K. For either Q_* the moment S_1(Q_*)≤(1+o(1))I/p, and the Ward energy ≤theta/p.

## 3. Simultaneous fixed-seed mixed Lie leakage and genuine windings

The hard crossing bounds with the two laws are

    Σ_{i,k in different bins} λ_k w^0_ik <= N^{-a/2+o(1)},
    Σ_{i,k in different bins} λ_k w^g_ik <= N^{-(1-sigma)/2+o(1)}.

For independent A~X_0, B~Q_* (or either of Q and Q_h), these give the mixed bracket and winding leakage

    E||(I-P)i[A,B]||_{2,N}² <= N^{-a/2+o(1)},
    E_g E_B||(I-P)u_g B||_{2,N}² <= N^{-(1-sigma)/2+o(1)}.    (3)

One can additionally use the condition number of Q_h to replace B in these two estimates by uniformly random orthonormal basis element of V. These are squared normalized projector leakage rates. The first is not self-bracket closure: A's law is *fixed X_0*, not Q_*. No projected Jacobi defect of the new Q-Q bracket is claimed.

There is a stronger soft rate for both motions. Let F(s)=s f_j(-2log s), F(0)=0. Its scalar Lipschitz norm is bounded independently of N (differentiate on smooth pieces: |F'|≤1+2Lip(f)/w). Thus sqrt(Q)=F(sqrt X)/sqrt p and [B_A,F(sqrt X)] has entries (F(s_k)-F(s_i))(B_A)_ik. Combining the divided-difference estimate with the Hellinger inequality in §2 proves

    E_{A~X_0}||[B_A,sqrt Q]||_F² <= C D_0/p <= N^{-a+o(1)}.   (4)

For actual winding use the two eigenbasis Hilbert–Schmidt divided-difference formula (or directly compare the same spectrum in the u_g-conjugated basis), obtaining

    E_g||u_g sqrt Q u_g^* - sqrt Q||_F² <= C D_g/p
      <= N^{-1+sigma+o(1)}.                                  (5)

The same selected physical support and soft covariance satisfy (4),(5), not two unrelated optimized covariances. At vanishing σ the second rate is genuine N^{-1+o(1)}. For a arbitrarily near .79 the first is a polynomial N^{-.79+fixed loss}; this is the improvement over logarithmic-time self-Brownian for the fixed seed. The prior intrinsic packet has a stronger self-bracket meaning at a weaker rate and remains separate.

If desired exponentiate the mixed infinitesimal test: for each A and any fixed s, Duhamel and skew adjointness show

    ||exp(sB_A)sqrt Q exp(-sB_A)-sqrt Q||_F
       <= |s| ||[B_A,sqrt Q]||_F.

Thus the same exact soft Q is nearly invariant under a continuum of actual derivative exponentials (analytic tests, not new physical kicks) to squared error s²N^-a+o, including s polynomial below N^{a/2}. This does not turn them into independent physical chronology.

## 4. A precise conditional use and limits

On the real traceless matrix space suppose, as a separate quantitative premise, the fixed seed's commutator form on its endomorphisms

    F ↦ E_{A~X_0}||[B_A,F]||_F²

has scalar kernel and spectral gap Λ_0. The traceless part of sqrt Q has Frobenius norm 1-o(1), since (Tr sqrt Q)^2≤d and d≤N^{1+beta+o(1)} for fixed beta<1 while ambient dimension N²-1. Thus (4) would force Λ_0≤N^{-a+o(1)}. In particular a genuine native seed gap >N^{-.79+fixed margin} would contradict the extensive frame. Bare exact generation or irreducibility is not such a quantitative gap. Indeed the existing curvature Ward already tests low energy on a four-body vector; this conditional observation is just the now-structured soft covariance witness of low gap, not an independently proven gap estimate.

More generally, with nonscalar kernel one may project sqrt Q onto the exact seed-generated adjoint commutant at a squared Frobenius cost ≤N^{-a+o(1)}/Λ_0 if that gap is available. Converting that projection into a physical seed ideal or a one-body compact model requires additional algebraic structure; the support of Q has not been shown to lie inside the Lie algebra generated by X_0 alone (genuine winding jumps are also used). In particular the mixed bracket (3) cannot simply replace the intrinsic Q-Q hypothesis in the nonlinear predecessor's Lie-ideal criterion. The unresolved native step is endogenous compact rounding or a direct mixed seed commutant gap. No actual Half/J2/Sine closure has been inferred.

## 5. Native near-critical recalibration: the fixed seed permits intrinsic time N^.9995

The .79 seed exponent used above is the conservative old .45-side choice. The actual preceding rare-curvature and nuclear proofs are valid at the explicit larger side scale ℓ=floor(N^.4999), with |Δ|=|det(b,c)|/N≍N^-.0002, keeping all other fixed constants and exact native rectangle orientation. The verification below uses exact historical primary proofs, not a continuation of an unproved limit.

**Rare signed Fourier calibration**: raw turn-0110 `native_individual_real_rectangle_curvature_rare_positive_spectral_mass.md` at 0ce7ea87, §§Arbitrary growing integer curvature trace / Exact real rectangle orientation / Rare projection. Its word-log expansion requires ℓ²N^-1+η=o(1), true for η=10^-8, and the same trace-test error for |k|≤K=N^.0001 is

    C[(1+K²)N^-1+2η + ℓ K N^-1+2η + |Δ| N^2η + N^-1+η/|Δ|].

Multiplication by the selector's structural Fourier absolute sum O(K) still tends to zero: the least margin comes from K|Δ|N^2η=N^(-.0001+2η). The unchanged true H_k to AW comparator costs O(N^-.01+K²N^-1+η) in operator norm and a further factor N^η from ||D_R||op≤C N^η, then O(K) for the sum, all with fixed power margin. The certified Gibbs selector χ_N has κ+ζ=1.1·10^-6, same structural cutoff N^.0001 and superpolynomial smooth truncation tail. It therefore gives the same trace calibration tr_N D_R E_N=1+o(1), E_N=AW(χ_N∘Y), tr_N E_N≤C N^-c1+superpoly, hence t=tr_N D_R²≥c N^c1. The rare sharp spectral selection and trace-positive mass also follow, unchanged. No pressure exponent comparison to η is required.

**Nuclear calibration**: raw turn-0150 `native_logarithmic_trace_norm_actual_rectangle_graph_coarea.md` at 2f75b7c3. Sections 1–3 approximate actual scalar generators by smooth graph-gauge generators tilde A with normalized HS error O(N^-.59) uniformly in physical base, and derive trace-class commutator O(logN/N). Neither uses the side length ℓ. Section 4 gives smooth gauge curvature trace norm ≤C logN/N uniformly, so the exact nonabelian Stokes unitary comparison around our larger rectangle still gives

    ||tilde W_R-I||_{1,N}≤C ℓ² logN/N = O(|Δ| logN).

Actual vs gauge four-side Duhamel costs O(ℓ N^-.59), whose ratio to |Δ| is O(N^(.41-.4999))=O(N^-.0899). The old .45 scale was only a convenient choice; this inequality improves upon increasing ℓ. The actual principal-log branch condition ||W_R-I||op≤C|Δ|N^η=o(1) also remains strict. Thus L=tr_N|D_R|≤C logN for the actual near-critical rectangle, not merely a smooth gauge surrogate. (The bound would fail to follow from this proof for ℓ below N^.41; no such extrapolation is made.)

**All bases**: the exact same-leaf composition and bounded base translation estimate from rare_rank §2 give actual rectangle op difference O(ℓ(1+logN)^2 N^-b0) with b0>.99. Divide by |Δ| using the principal log Lipschitz bound: difference of D_R at any bounded base is O((1+logN)^2 N^(1-.4999-b0))=o(1). Uniform nuclear bound, normalized HS lower, and rare positive mass persist; deck conjugation covers all chart representatives. Exact det-one/log trace and signed orientation from turn-0110 are unchanged (we stay on its cut-free branch).

**Ward and seed**: actual real rectangle extraction is a bounded word of genuine polynomial winding labels up to a scalar (balanced collective action cancels it), as rare_rank and turn-0110. The near-identity branch in the four-body representation holds since its op defect ≤4 times O(|Δ|N^η). Thus on actual frame 

    ∫||J(D_R)Psi_x||² dx ≤ C e_N² |Δ|^-2 = N^(-.9996+o(1)).

For details of the branch: the collective action of exp(2πiΔ D_R) is exp(2πiΔ J(D_R)); its generator norm ≤C|Δ| N^η=o(1), so scalar |z|≤C|exp(iz)-1| on that spectrum transfers the unitary word defect. Every individual actual winding needed for this larger rectangle remains in the same polynomial access library. A true broad one-design rotation costs O(polylog N·N^η e_N) in integrated RMS by the prior bound; after squaring this is also ≤N^(-.9996+o), since 2η<.0004. Divide by t≥cN^c1 and average (or conservatively ignore the gain): X_0=E_h|hD_Rh*><hD_Rh*|/t satisfies θ0≤N^(-.9996+o), S_1≤(1+o)I and ||X_0||≤C(logN)^2/N^c1 by the exact rare_rank weighted Cauchy bound. Thus for large N one may replace the old safe .79 exponent throughout §§1–4 by .99959. For example choose intrinsic a=.9995, M=N^(1-.9995-σ) with admissible σ<.0005. At σ_N→0 the same soft Q has fixed-seed mixed infinitesimal squared Hellinger rate N^(-.9995+o) and genuine winding N^(-1+o), while keeping the additive Ward and dimension cap. This comes from a strictly subcritical fixed power; no extrapolation to the critical log branch or exact squared-Heisenberg seed Ward is asserted.

This explicit native near-critical trace-norm recalibration is separate from the plateaux and pressure-scale higher Schatten-moment estimates: it retains the exact logarithmic first absolute moment, and hence the seed covariance maximum-eigenvalue power bound. It still gives no endogenous compact reconstruction or intrinsic self-bracket rate for Q itself.

**Cross-check and priority.** The parallel native_covariance branch `native_integer_Renyi_Schatten_curvature_and_HS_tail.md` SHA05d69f58… already extended the graph-gauge Schatten corridor to ℓ=N^{.5−γ} for each p≥2 with η/2<γ<.09/(p−1), and observed p=1 follows from the raw trace≤HS approximation with exponent γ−.09. The nuclear part of §5 is consistent with that broader corridor and is not claimed as separate priority. The additional exact native content here is the same near-critical rare selector, variance/effective-rank seed, all-base trace-one covariance and true Ward exponent carried into the polynomial-time fixed-seed mixed packet; the companion branch independently confirmed it had not supplied this combined selector/Ward calibration.

**Finite controls.** `verify_polynomial_time_mixed_lie_packet.py` SHA28685cc878613e79fe4d6a2c37f261e7bef2d64f809ca8170fe50badbc3cea29, stdout `polynomial_time_mixed_lie_packet_finite.json` SHAa8215e6ae0f99e705936444e5b91550803d6ac400641e01ab4588e210b3a9172, 467 checks, normal and optimized Python identical. Explicit n=2,3,4 finite real-adjoint generator, exponentiation, Casimir transport (max residual 1.36e−14), linear collective displacement and Ward upper, entropy derivative (4.67e−15), soft divided-difference/commutator Hellinger bounds, exact hard mixed crossing, strict native exponent margins and adverse graph/critical-side examples. These check finite algebra and rates, not native asymptotic calibration independently of its cited proof.
