# All fixed moments and the full spectral law of the genuine four-corner half-density; independent review of 1ec6a0fb

**Mathematical audit.** Exact predecessor `1ec6a0fbcf9af3a562b670d764981c7904f733a68793e261f45d2350fd78301f` (root_fourcorner/native_exact_half_density_four_corner_schatten_and_real_join_asymptotic.md): **PASS** including fixed charts and the literal rooted beta claim on shrinking mesoscopic charts only. The conjugated four factors in Tr(TT*)² yield exactly the two plus/two minus values of Φ and all four square-root densities. In the exact vertical-feedback term N(e^{D_b/N}−1)→D_b uniformly; differences u≠v yield a one-dimensional monotone change followed by ordinary Riemann–Lebesgue. No derivative in the rapidly moving periodic base after sampling is required. In the source block cecf2e24 Eqs. (2)–(5) the corrected coefficient ratio has exponential error, and the genuine β/c has proportional-clock O(1/N) only. For fixed nonzero-width literal bumps the latter O(1) total error is NOT discarded. For shrink δ≫N⁻¹ᐟ² the independent squared-source pair mass prior to oscillation is O(δ⁴), making the β correction o((M/N)δ²) after multiplying by the M true root positions. Genuine squared-source exceptional mass is O_D(N⁻ᴰ) from long common tracks; for each δ in the admitted regime the chart and test Hölder norms are polynomial in N. The earlier finite-matrix trace/cycle inequalities, bounded-Schmidt-Schatten libraries, and TRACE599 four-separated-switches geometric family do not by themselves give this true directed single-join coefficient. No independent reproduction of their published/natively pinned foundational results is claimed. The result is not unrestricted four-root or complete signed cubic cancellation.

## 1. Correlated n-step bunching gives every exponent γ<1, with no global max/min loss

The project proof TRACE599 `physical_native_four_switches_intrinsic_cell.md` §2 already supplies a C¹ oriented true stable and unstable line, in narrow fixed global cones on this torus, and a continuous uniformly invertible symplectic frame E_z with

    DFⁿ(z) E_z = E_{Fⁿz} diag(r_n(z),r_n(z)⁻¹),   r_n(z)≥5ⁿ.

We do NOT infer all exponents by the inequality (5.829)^{1+γ}/25<1, which fails sufficiently near γ=1. Use the same orbit and same point in both factors of the n-step slope equation instead. Stable/unstable bundle bunching is classical; this explicitly establishes the exact regularity needed here without a uniform-k marginal of error or a smooth-foliation claim. Background: [B. Hasselblatt, *Regularity of the Anosov splitting and a new description of the Margulis measure*](https://thesis.caltech.edu/1986/) investigates the general bunching mechanism; our proof below is self-contained conditional on the registered C¹ frame and the native cocycle facts.

In fixed linear eigencoordinates write the unstable slope p(z), and the forward n-step slope transform G_n(z,s)=(c+d s)/(a+b s) from DFⁿ(z)=[[a,b],[c,d]]. The first component of the smooth-vector parameterization of the unstable line is bounded away from zero in the fixed narrow cone (unit or normalized tangent lengths uniformly bounded above/below). Consequently at the actual invariant slope |a+b p(z)| is between c r_n(z) and C r_n(z), constants independent of n,z. Since det DFⁿ=1,

    |b_n(x)|:=|∂_s G_n(z,p(z))|=|a+b p(z)|⁻² ≤ C r_n(z)⁻²,
    ‖D F⁻ⁿ(x)‖ ≤ C r_n(z),                 z=F⁻ⁿ x.                                   (1)

The second bound uses EXACTLY the symplectic frame identity at z and x and its uniformly bounded change of norm. These two inequalities concern the SAME r_n(z), so for any prescribed 0<γ<1,

    sup_x |b_n(x)| ‖DF⁻ⁿ(x)‖^{1+γ} ≤ C' 5^{−n(1−γ)},
    sup_x |b_n(x)| ‖DF⁻ⁿ(x)‖ ≤ C' 5^{-n}.                                              (2)

Fix n sufficiently large AFTER γ that both bounds are below 1/4 (absorb a harmless 2^γ locally). Differentiate the genuine invariant equation p(x)=G_n(F⁻ⁿx,p(F⁻ⁿx)). Its continuous derivative L=Dp, viewed in the fixed trivial cotangent chart, is fixed by

    (T_n L)(x)=A_n(x)+b_n(x)L(F⁻ⁿx)DF⁻ⁿ(x),
    A_n(x)=(∂_z G_n)(F⁻ⁿx,p(F⁻ⁿx))DF⁻ⁿ(x).                                         (3)

The coefficients A_n, b_n and DF⁻ⁿ are Lipschitz for each FIXED n, since F/p are smooth/C¹ and the denominator stays nonzero along the compact graph. The sup norm of the linear part is <1/4 by (2). For any γ-Hölder covector field L̃, split the difference at x,y of the linear term as b_n(x)[L̃(F⁻ⁿx)−L̃(F⁻ⁿy)]DF⁻ⁿ(x) plus two Lipschitz-coefficient terms bounded by C_n‖L̃‖∞ dist(x,y). For dist(x,y)<η_n, uniform continuity of the derivative on the torus and invertibility imply dist(F⁻ⁿx,F⁻ⁿy)≤2‖DF⁻ⁿ(x)‖ dist(x,y) (integrate along a short straight lift). For the complementary pairs just use the uniform product sup bound divided by η_n^γ. It follows using (2) pointwise that

    [T_n L̃]_γ ≤ C_n(1+‖L̃‖∞)+½[L̃]_γ.                                               (4)

Starting from zero the sup norms and Hölder seminorms stay bounded and the iterates converge uniformly to the unique continuous fixed field L. Thus Dp is γ-Hölder. Apply the same proof to F⁻¹ in the stable cone, exchanging r_n with the actual backwards expansion (again bounded below by a uniform exponential, up to fixed frame factors). Hence actual product charts are C^{1,γ} for EVERY fixed γ<1, via the same variational ODE/transversality construction as TRACE599. No Lipschitz derivative, C² or uniform bound as γ↑1 is implied. Separated leaf reparameterizations if needed preserve each fixed exponent.

## 2. Positive half-density transfer spectral law, not merely its first five moments

Let T_N(u,s)=w(Ψ(u,s))√ρ(u,s)e^{2πiN Φ(u,s)} as in 1ec6a0fb; K_N=T_NT_N*≥0 (not to be confused with the one-graph amplitudes). For EACH fixed integer k≥2 choose γ∈(1−1/k,1). The predecessor's difference-variable Fourier estimate, domination by the cyclic h-convolution with exponent k/(k−1), and limit in the mixed Jacobian coordinate now give

    N^{k−1}Tr K_N^k → ∫ w^{2k} dm₀                       for EVERY fixed k≥1.           (5)

k=1 is the exact Hilbert–Schmidt integral of |T_N|². The cyclic integral at y₁=0 is controlled by full Young (not merely an a.e. L∞ convolution value): the nonnegative majorant product can be integrated first with k−1 factors, then ordinary Hölder against the last Lᵖ factor, no pointwise Lebesgue representative ambiguity. The moving-amplitude Fourier limit under fixed k is justified by approximating ψ_u=w² in its transformed r coordinate with smooth mollifiers; its Fourier lies in L^{k/(k−1)} by γ>1−1/k, so multipliers converge in the correct norm. The formula for each fixed k holds likewise after the single mesoscopic rescaling of the predecessor. No uniformity in k is claimed.

Write {e_j(N)} for the nonzero eigenvalues of K_N, counted with multiplicity; these need not be finitely many. The finite POSITIVE measures μ_N=Σ_j e_j δ_{N e_j} converge weakly on [0,∞) to the pushforward of w² dm₀ by x↦w(x)²:

    μ_N ⇒ (w²)_*(w² dm₀).                                                                  (6)

Their total mass is the exact k=1 trace; the bounded k=2 moments give tightness, and taking one more power than each desired moment gives uniform integrability on subsequences. All moments of the limit follow from (5). They uniquely determine the compactly supported RHS: w≤1, the bounds on integer moments of any such limit also force support in [0,1] by taking k→∞ at every fixed threshold >1, then continuous test functions are approximated by polynomials there. This is not a uniform largest-eigenvalue theorem. For every fixed continuity threshold a>0 for w² it gives

    N⁻¹ # {j: N e_j≥a} → m₀{x:w(x)²≥a}.

Use the bounded function x↦1_{x≥a}/x against (6). In particular for every t≥0 the entire positive Fredholm response has the limit

    N⁻¹ log det(I+tN K_N) → ∫ log(1+t w²) dm₀,                                           (7)

since log(1+tx)/x extends as a bounded continuous function at zero. Also for every ε>0, ‖K_N‖=O_ε(N⁻¹⁺ᵋ) by (5) with a fixed sufficiently large k; this is not O(1/N) uniform nor absence of a vanishing-mass collection of outliers. In a mesoscopic chart apply the same proof to the rescaled operator with parameter Nδ² and the bounded fixed limiting shape on each convergent sequence of centers; the root physical literal joined β asymptotic remains exactly its k=2 real positive statement on δ≫N⁻¹ᐟ². The arbitrary k trace law is a property of the specified positive transfer, not proof of k-fold signed native orbit closure or of any level-spacing limit.
