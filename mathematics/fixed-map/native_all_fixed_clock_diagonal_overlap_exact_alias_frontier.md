# All fixed native clocks: uniform incoherent diagonal mass and an exact within-clock alias frontier for growing stationary rank

**Actual analytic theorem with explicit remaining bottleneck.** Keep the literal unchanged U_N on N=41^n (the arguments for each fixed power apply to the odd comb sequence), original midpoint and physical position basis, τ=10^−80. Let d_m=(U_N^m)_{xx} and d_m^c be its projection off the constant vector. For **every** fixed positive clock m, not restricted by the size of τ relative to λ^−m, define the exact real open-chain diagonal actions φ_{m,ℓ}(q)=F_{t,m}(q,q+ℓ), ℓ=0,…,b_m−1, t=τ/(2π), with L^m=[[a_m,−b_m],[−c_m,a_m]] as in the actual comb. Define an equivalence relation of branches

    ℓ ~_m ℓ′ iff φ_{m,ℓ}−φ_{m,ℓ′} = k q + c on R
                               for an integer k and real c.         (1)

This is the only possible alias for position samples x/N, since the oscillatory phase is exp(2πi N φ). For each class C choose representative ℓ_C and constants c_l so φ_l−φ_rep=k_l q+c_l, and put positive classical amplitudes

    a_l^{(m)}(q)=sqrt[F_{t,m,Qq}(q,q+l)],
    A_{m,C}(q;N)=Σ_{l∈C} a_l^{(m)}(q) exp(2πiN c_l).

Then for every fixed m,

    ||d_m^c||² = Σ_C ∫₀¹|A_{m,C}(q;N)|²dq + o(1),                 (2)
    Σ_l ∫₀¹ |a_l^{(m)}(q)|² dq ∈ [C_*^−1,C_*],                    (3)

with an absolute constant C_* independent of m. For every pair of distinct fixed positive clocks,

    ⟨d_m^c,d_n^c⟩→0.                                              (4)

Thus cross-clock orthogonality has **no finite small-coupling clock cutoff**. Formula (3) is a uniform underlying classical mass, not the physical coherent sum before the classes in (1). In particular if infinitely many fixed clocks have all branch classes singleton, or more generally the sum in (2) admits a common positive lower bound along the tower, a diagonal sequence of mode counts K_N→∞ satisfies β_{K_N}(PPᵀ−J)≥c/N for a fixed c>0. If infinitely many clocks merely have individually positive (not uniform) liminf in (2), there is still a diagonal growing K_N with β_{K_N}≥1/(N log N) eventually. Both are conditional on the specified branch-class noncancellation. A fraction proportional to N and a Heisenberg-clock semiclassical expansion are not asserted. The previously frozen seventy-mode proof establishes quantitative singleton separation for its initial clocks; this theorem isolates exactly why that argument does not automatically become extensive or even grow with N.

## 1. Exact plane action, bounded periodic perturbation and unlimited fixed-clock transversality

For each fixed m apply the exact open-chain plane kernel and finite torus comb periodization of fixed_power_plane_comb_flatness.md §§1–3. The real generating phase F_{t,m}(Q,q) is the action critical in the m−1 internal variables, with strictly negative Hessian gap independent of m: the bare Dirichlet tridiagonal Hessian has diagonal −3/2 and off-diagonal 1/4, perturbed by a uniformly tiny tridiagonal matrix, as in that proof. Use the actual one-step Hamilton--Jacobi phase and amplitude source exact_amplitude.md, not a repeatedly multiplied entrywise approximation.

The bare critical phase is

    F_{0,m}(Q,q)=−[a_m Q²−2Qq+a_m q²]/(2b_m).

For each fixed m the reduced perturbation F_{t,m}−F_{0,m} is bounded on all real endpoints: the individual G_t are bounded; the internal stationary displacement from the bare root is bounded in norm by 2·10⁴sqrt(m)|t| by the exact linear Hessian equation against their gradient; the bare action change is quadratic in that displacement. It is also analytic in the endpoints everywhere on the real plane by the uniformly invertible implicit internal Hessian, with the original analytic phase. The lattice covariance argument already checked in native_quantitative_stationary_intensity_seventy_modes.md §1 (SHA 911a83d5746f38a948b9d37a29a1d37546cd25d95070460b923a00ea0e0bbc52) gives the exact periodicity in q of F_{t,m}(q,q+l)−F_{0,m}(q,q+l), with period b_m. The argument does **not** use a bound m≤70: one-step perturbation G is unchanged by integer endpoint shifts along L; the internal trajectory shifts by the exact bare integer orbit due to the stationary equation and uniqueness; choose initial lattice displacement (b_m,a_m−1), final q displacement b_m.

Hence for m≠n the difference of any two diagonal branch phases is the corresponding bare quadratic difference plus a bounded real-analytic function on R. Since the bare diagonal quadratic Hessian is −2(a_m−1)/b_m=−sqrt(2)(1−λ^−m)/(1+λ^−m), strictly distinct for every positive m, the difference cannot be globally affine. By analyticity it cannot be affine on any nonempty interval. Similarly any individual phase is not affine. For any fixed pair of clocks the discrete oscillatory sum lemma of the seventy-mode proof therefore applies: on compact x/N∈[0,1], remove short neighborhoods of the finite points where φ′ is integer, use first-difference summation by parts elsewhere, and send removed lengths to zero. No needed transversality constant is compared to τ; all fixed clocks are genuinely separated. Within one clock, the same statement applies exactly unless the two phases are equivalent in (1), including the case of constant noninteger derivative. For ℓ≠ℓ′ an equivalence necessarily has (a_m−1)(ℓ−ℓ′)/b_m integer, because the perturbation difference is bounded and periodic. The equivalence is therefore among the bare alias classes, not an arbitrary grouping of phases.

## 2. Uniform all-m classical lower mass by bounded distortion of the exact vertical curve

Let f_t be the actual lifted classical map corresponding to the one-step phase, i.e. the fixed small Hamiltonian map composed with L. It is a smooth area-preserving map equal to L+small in C² derivative bounds, from the audited characteristic estimates and finite Fourier symbol. Its derivatives are periodic; it has exact integer covariance f_t(z+v)=f_t(z)+Lv. On real plane we may choose the following elementary estimates, with uniform constants, since t=τ/(2π) is so small.

Start at (q,p) with q fixed and differentiate j-step image (Q_j(p),P_j(p)) with respect to p. At j=1, Q′_1<−3 and slope w_1=P′_1/Q′_1∈[−1,−1/2]. For a state z and a slope w∈[−1,−1/2], the next horizontal multiplier γ(z,w)=Df_{11}(z)+Df_{12}(z) w is >4 and the next slope map R(z,w) lies in [−1,−1/2]. Indeed the bare multiplier is 3−4w∈[5,7] and bare slope map (−2+3w)/(3−4w) lies strictly inside the cone. The derivative in w of the perturbed slope map is det Df/γ²=γ⁻²<1/16; its dependence and that of logγ on the state and slope are uniformly Lipschitz (smooth on the compact state torus and cone). The first-step slope and log|Q′_1| are also uniformly Lipschitz in p by smoothness and the denominator bound. It follows that Q′_m never vanishes, and |Q′_{j+1}|≥4|Q′_j|.

Consider any two initial p,p′ landing inside a single unit lifted interval of the mth horizontal coordinate Q_m. Monotonicity and integrating the derivative inequality give

    |Q_j(p)−Q_j(p′)|≤4^{−(m-j)}     (1≤j≤m),
    |P_j(p)−P_j(p′)|≤|Q_j(p)−Q_j(p′)|,
    |p−p′|≤(1/3)4^{−(m−1)}.

The vertical bound follows by integrating the slope bound ≤1, and all differences here are in the lifted real plane. The sum of position-momentum differences over all j is uniformly bounded. For the slope difference δ_j=|w_j(p)−w_j(p′)|, the fractional-linear contraction and state Lipschitz bound give δ_{j+1}≤δ_j/16+C|z_j(p)−z_j(p′)|, with δ₁≤C|p−p′|. Hence Σ_j δ_j≤C uniformly in m by summing the geometric recursion. Telescoping the logarithmic positive horizontal multipliers (using |Q′_1| initially) yields

    |log |Q′_m(p)| − log |Q′_m(p′)|| ≤ C*.                         (5)

This is a uniform bounded distortion statement on every one-unit target branch of the true nonlinear vertical curve; it does not approximate m-step evolution by the linear cat.

By integer covariance, Q_m(p+1)=Q_m(p)−b_m. Partition one period of initial p using any fixed lifted target basepoint into its b_m monotone inverse intervals, each covering one unit period of the output q coordinate. The reciprocal derivatives |dp/dQ| vary at most by multiplicative exp(C*) on each such interval by (5); their integrals over unit Q give the lengths of the corresponding initial-p intervals. Therefore, for every fixed initial q and every output Q modulo one, summing the reciprocal derivatives over all b_m preimages modulo p gives a density between exp(−C*) and exp(C*), uniformly in m,q,Q. The original comb's branches with input x+l and output x, translated by the integer initial displacement (−l,0), give distinct output lifts x−a_m l modulo b_m; gcd(a_m,b_m)=1, so precisely all those b_m preimages of (q,Q)=(x,x) occur once, modulo initial momentum period. Since generating functions satisfy p_in=−F_q and ∂Q/∂p_in<0 here, each reciprocal derivative is exactly the positive mixed Hessian F_{t,m,Qq} on that branch. Integrating x proves (3). No determinant asymptotic or arithmetic phase cancellation is part of this classical consequence.

## 3. Exact leading quantum norms and group-by-group criterion

For each fixed m, the same uniformly coercive centered open-contour proof permits the h→0 stationary rescaling, with uniform leading kernel on the finitely many compact diagonal branch endpoints. The positive exact one-step leading amplitude is 2 sqrt(F_{t,Qq}); its metaplectic prefactor modulus is (8πh)^−1/2. Composition of m such phases over the internal stationary point yields leading kernel modulus (2πh)^−1/2 sqrt(F_{t,m,Qq}), not a uniform-in-m perturbative approximation.

For clarity the Jacobian identity here is exact: the product of the m one-step positive mixed Hessians divided by det(−H_int) equals F_{t,m,Qq}. This follows by the Schur complement for endpoint mixed derivative: for m≥2 the only direct endpoint-to-interior cross gradients are the first and last positive mixed Hessians, and the corner cofactor of the tridiagonal matrix −H_int equals the product of all intermediate positive off-diagonal mixed Hessians. For m=1 the identity is immediate. The contour Gaussian has one common phase determined by the definite negative signature and the m fixed metaplectic prefactors, independent of branch; the leading amplitudes are positive. Dominated convergence on the stationary rescaled contour works for any fixed m, using the open-chain proof's product majorant; it asserts no uniform quantum error for m increasing with N.

Comb normalization h=(2πN)^−1 now gives, uniformly in discrete x for each fixed m,

    (U_N^m)_{xx}=c_{m,N} N^−1/2
        Σ_l a_l^{(m)}(x/N) exp(2πiN φ_{m,l}(x/N)) + o(N^−1/2),

where |c_{m,N}|=1 is a common scalar. Group exactly those phases equivalent under (1). On samples x/N their integer-slope difference contributes exp(2πi k x)=1. Squaring the total norm; cross-class terms vanish by the discrete nonstationary lemma from §1, even when the branch amplitudes acquire bounded unit scalar coefficients depending on N (finite number for fixed m). The within-class Riemann sums converge uniformly in these scalar coefficients to the integrals of products of the smooth fixed amplitudes. The constant-vector overlap vanishes by the same lemma on each individual phase; all cross-clock terms vanish by §1. This proves (2),(4), without assuming every branch is distinct. An equivalent explicit criterion is

    ||d_m^c||² = Σ_C w_{C,N}* M_C w_{C,N} + o(1),
      (M_C)_{ll′}=∫₀¹ a_l^{(m)} a_{l′}^{(m)},   (w_{C,N})_l=e^{2πiN c_l}.

Each M_C is a real positive semidefinite finite Gram. If one class has positive definite M_C, its term cannot vanish for arbitrary N; if the sum of singleton masses (or of |C| λ_min(M_C)) has uniform positive lower bound for infinitely many clocks m, then (2) has uniform positive lower bound there. The bare or nonbare constants c_l may carry their own exact arithmetic cancellation along the specific tower; none is silently averaged. Uniform mass in (3) alone does not force the grouped quantity in (2) positive if all surviving amplitudes within exact classes cancel.

## 4. Conditional growing rank and precise remaining phase obstruction

For any finite list of distinct fixed clocks m₁,…,m_K with positive lower diagonal norms in (2) on the literal tower, (4) makes the centered output-column Gram eventually diagonal-dominant. Its phase-input columns (z_j^{m_i})_j have Gram divided by N tending to the identity by the actual short normalized trace bound for each fixed nonzero difference. Exactly as in the seventy-mode proof, min--max applied to D_c=(P−J)V gives at least K eigenvalues of B_c of size at least c/N (with c proportional to the minimum lower diagonal-norm-squared constant of the list). If infinitely many fixed clocks share a uniform lower bound c₀>0 in (2), choose a sufficiently slow deterministic diagonal K_N→∞ that all those finite-list estimates hold for its chosen clock prefix. Then β_{K_N}≥c₀/(4N), say. If the individual positive liminf constants depend on the clock, a slower diagonal choice gives β_{K_N}≥1/(N log N), since every fixed finite minimum will exceed 4/log N eventually. These are true growing-rank implications, but they are conditional on the remaining branch-class interference.

Thus after replacing the perturbative bare Hessian separation by exact periodicity and replacing the leading amplitude estimates by actual bounded distortion, the only missing part for this fixed-clock route is **coherent cancellation among identical periodic branch actions with integer affine difference**. It is not generic short-time WKB, phase spacing across different clocks, norm loss of Van Vleck weights, eigenbasis delocalization, or eigenvalue rank. Evidence for the first 70 clocks proves all their classes singleton; to go to arbitrarily large fixed m one must pin the within-clock classes or prove their coherent grouped lower mass on the 41 tower. Even if this succeeds, the above diagonalization gives a growing (possibly very slow) number of stationary overlap modes, not a positive fraction of N without a genuinely uniform Heisenberg-scale argument. No full form-factor or global log criterion closure is inferred.

The theorem depends on the checked fixed-comb and discrete oscillation ingredients of the seventy-mode predecessor, but rederives every m-independent assertion rather than extrapolating its 70-clock constants.
