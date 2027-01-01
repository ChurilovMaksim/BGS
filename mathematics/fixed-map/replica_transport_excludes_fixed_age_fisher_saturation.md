# A fixed-age replica obstruction for deterministic circular Dyson heat: extensive Fisher information survives a common uniform rotation

**Scope.** This is an obstruction on the *true heat density* of **every deterministic** odd-dimensional unitary matrix, including the literal BGS operator. It applies rather than assuming anything specific about its spectrum. In particular it rules out the suggested fixed-positive-age, vanishing-specific-Fisher route at the end of §4 of [the particle–hole result](../../mathematics/fixed-map/pauli_local_total_variation_and_fisher.md) (TRACE2621); the implication in that result is correct, but the proposed extra hypothesis cannot hold for these heat densities. It does **not** preclude a deterministic common-origin weak Sine₂ law or even Sine₂ for each heated one-replica weak marginal. It neither evaluates the signed statistic nor asserts anything about Fisher information of an unspecified approximate lift of a weak law. Time here is unfolded: microscopic age s corresponds to normalized full unitary Brownian time 4π²s/N. Actual doubled signed powers are not the two independent heat replicas below.

## 1. Independent replicas from one deterministic source cannot develop independent equilibrium height fluctuations at bounded ages

Write T_N=R/NZ and unfold each angle by N/(2π). Let x be any simple N-point configuration, and let X(s),Y(s) be independent β=2 circular Dyson processes from x. Use the same initial ordered lift in the convex alcove x₁<⋯<x_N<x₁+N. Continue the labels without collisions, allowing the center to wind. In these units

    dX_j=dB_j+b_j(X)ds,   b_j=(π/N)∑_{k≠j}cot(π(X_j−X_k)/N).

This is the usual radial circular heat diffusion: generator (Δ+∇log q·∇)/2 where q=q_N is the symmetric normalized CUE_N Vandermonde-square density and b=(1/2)∇log q. The logarithm of the positive Vandermonde on the alcove is concave, since the second derivative of log sin(πd/N) is −(π/N)²csc²(πd/N) for 0<d<N. Along the straight segment of any two lifted configurations this implies ⟨X−Y,b(X)−b(Y)⟩≤0. Itô with independent Brownian drivers thus gives

    E (1/N)∑_j |X_j(s)−Y_j(s)|² ≤ 2s .                                  (1)

For rigor first stop before the gaps go below ε or either norm exceeds R; stopped martingale has zero mean and the time drift bound is 2N. Send ε↓0, R↑∞ using noncollision and continuity on compact time intervals, then Fatou. The eigenangle SDE and noncollision for simple start also follow from the positive Vandermonde Doob transform of killed Brownian motion on the alcove: h=∏_{i<j}sin(π(x_j−x_i)/N) is a positive Dirichlet Laplacian eigenfunction by the alternant of the filled Fourier sea, and h vanishes on the faces. The Friedrichs semigroup ground-state transform is conservative. The center is an independent scalar Brownian component. Equally, for full unitary heat the Weyl density and radial Laplacian give this diffusion. If a collision at the initial time is allowed, one can approximate by simple diagonal sources: multiplication by the same Brownian matrix gives almost-sure terminal convergence, including the independent copies, hence bounded continuous count tests with a random origin converge. At a positive time the group heat density is smooth and positive even at degeneracies; the native tower considered here in any case has simple spectrum.

For ANY two circle multisets and any matching with displacement lengths d_j, the probability for a uniform interval origin a that a single pair has different membership in [a,a+L) is at most 2d_j/N: translate along the shorter arc and cross one of two endpoints. Hence actually

    E_{a,X,Y}|C_X([a,a+L))−C_Y([a,a+L))| ≤ 2√(2s),   0≤L≤N .            (2)

The common root is crucial. This is a true two-replica statement for the physical deterministic initial x, not a claim that one frozen spectrum is itself a random equilibrium. More generally (1) holds from two deterministic lifted sources in the same alcove with the additional initial mean-square discrepancy on the right, and for correlated standard drivers with 2Ns replaced by their expected integrated squared difference (trace bracket).

Let Z=Z_{N,L} count the fixed length-L window in CUE_N, and Z' an independent copy. Put D_N(L)=E|Z−Z'|. From the Fourier projection determinant, Z is a sum of independent Bernoulli variables with parameters the eigenvalues of the band compression of the interval indicator: its finite probability generating function is det(I+(z−1)P1_B P). With v=2Var Z, the fourth cumulant formula for each independent Bernoulli term gives E(Z−Z')⁴≤3v²+v. Hölder interpolation E|D|²≤(E|D|)^{2/3}(E|D|⁴)^{1/3} for D=Z−Z' yields

    D_N(L) ≥ √v / √(3+1/v)   (v>0).                                       (3)

For integer 2≤L≤N/2 the exact circular kernel K_N(u)=sin(πu)/(N sin(πu/N)), up to a harmless phase, gives

    Var Z = ∫_B∫_{Bᶜ}|K_N(x−y)|² dxdy
          ≥ (2/π²)∫₁ᴸ sin²(πu)du/u
          ≥ (1/π²)log((L+1)/2).                                           (4)

Indeed the crossing measure for difference u with |u|≤L is |u|, N|sin(πu/N)|≤π|u|, and on each [k,k+1] the sine-square integral is 1/2. This lower bound is uniform before taking limits. The same proof for the limiting sine kernel on R gives an unbounded square-root-log lower bound for two independent Sine₂ counts. In particular two replicas cannot jointly converge locally, at one common origin and bounded ages, to independent Sine₂: truncate the absolute count difference, use weak convergence away from null boundary points, and then use monotone convergence in the limiting processes; no count UI needed in (2). The bound is compatible with dependent replicas each having the correct one-copy marginal.

## 2. A Lipschitz count comparison for an arbitrary fermionized law, with polynomial window constants

Let ρ be any mixed N-fermion state on ∧^N L²(T_N), γ its one-particle matrix (trace N), P the rank N projection on the consecutive centered Fourier modes, Q=I−P, r=Tr γQ. Write T=M_{1_B} for any interval, a=Tr γQTQ, c₀=Tr γPTP, and b=Tr[(P−PγP)T]. For the positions measured in ρ and the filled sea q,

    W₁(L(C_ρ(B)), L(C_q(B))) ≤ 2√(a c₀)+a+b.                             (5)

Here W₁ is on nonnegative integer counts with cost |m−m'|. This improves the dependence on L of the TV-to-count conversion; it uses only the first particle/hole costs, never a moment cutoff. To prove the external part interpolate the independent-slot two-outcome POVMs with hit effect K_u=(P+uQ)T(P+uQ), 0≤u≤1, and miss effect I−K_u. For any 1-Lipschitz count test g, differentiate the expected g(total hits). For each distinguished slot j and fixed outcomes z of the other slots, the coefficient of K'_u is g(|z|+1)−g(|z|), of modulus at most 1. The other-slot effect R_{j,z} is PSD, commutes with the slot j, and sums over z to I. Now K'_u=QTD_u+D_uTQ, D_u=P+uQ; Hilbert–Schmidt Cauchy–Schwarz across j,z applied to T^{1/2}Q_j R_{j,z}^{1/2}ρ^{1/2} and T^{1/2}D_{u,j} R_{j,z}^{1/2}ρ^{1/2} (T acts on slot j) bounds the derivative in modulus by 2√(a c_u), c_u=Tr γD_uTD_u. Since √c_u≤√c₀+u√a, integration gives 2√(a c₀)+a. Finite N makes any count test bounded on the needed support after subtracting g(0).

At u=0 diagonalize PTP on PH, with eigenvalues λ_i. After tracing out Q, occupation subsets J of these modes have nonnegative probabilities; the exact count generating function for a subset is ∏_{i∈J}(1+(z−1)λ_i), by the exterior-power or occupation trace formula. Thus its count is a sum of independent Bernoulli(λ_i) over J, conditional on J. Couple to the full sea by drawing all Bernoulli variables independently of J and keeping precisely those in J. The missing count has exact mean ∑ λ_i Pr(i∉J)=b. The coupling is monotone, so its W₁ cost is exactly b. This proves (5). Off-diagonal coherences in the occupation basis do not enter the diagonalized count observable.

At common observation origin a, for |B|=L, denoting the source conditional count law by ν_a, we have E_a a=E_a b=Lr/N, and pointwise c₀≤Tr PTP=L. Jensen therefore gives

    E_a W₁(ν_a,L(Z)) ≤ 2L(√(r/N)+r/N).                                   (6)

It is the **mean of conditional distances**, not just the distance of the mixed count law. Taking two independent samples conditionally at the SAME a and coupling each to an independent q count, inequality (6) compares E|Z−Z'| to the mean actual two-copy discrepancy with error at most twice its right side.

## 3. Uniform finite-dimensional Fisher floor, every deterministic source

Fix an odd N. Let p_s^x be the symmetric labeled density on the full torus (assign a uniform permutation to the measured positions after heat). For s>0, p_s^x=q f_s^x where f_s^x is smooth symmetric and strictly positive on the compact torus: centralize the heat law on U(N), smooth with the elliptic group heat kernel at positive time, apply the Weyl integration formula. The symmetrized density of the common-rotated source has the same properties. The one-root placement in (6) is an observation, **not** an independently chosen translation of each replica.

For any such p, use the pure antisymmetric state Ψ=ψ₀√(p/q), where ψ₀ is the normalized alternant of the modes −(N−1)/2,…,(N−1)/2 with |ψ₀|²=q (constant overall phase chosen real). By integration by parts on the torus and the ground eigenfunction equation,

    E−E₀ = ∫ |∇Ψ|² − E₀ = (1/4) I(p||q),
    I(p||q)=∫p |∇log(p/q)|².                                              (7)

This uses a smooth multiplier on the actual fermionic ground state; no singular division at walls is performed. The Pauli variational estimate of TRACE2621 gives E−E₀≥2π² r²/N. Indeed remove r occupation units nearest the two edges of the sea and add them to the two lowest exterior edges to attain the minimal cost. For integer r it is (2π²/N)(r²+(r mod 2)); fractional r linearly interpolates. Thus I(p||q)/N≥8π²(r/N)².

Apply (6) to p=p_s^x, whose independent draws from the same x obey (2). Write h=√(r/N)≤1. Then

    D_N(L) ≤ 2√(2s) + 4L(h+h²) ≤ 2√(2s) + 8L h.

Consequently, for any deterministic x, any 0<s≤T and any 0<L≤N/2,

    I(p_s^x||q)/N ≥ 8π² [ (D_N(L)−2√(2T))₊ / (8L) ]⁴ .                 (8)

By (3),(4) take L=ceil(2 exp(32π²(1+T))). When N≥2L the right side is at least c(T):=A exp(−128π²(1+T)), A=8π²/24⁴. Indeed v≥64(1+T), D_N(L)≥√v/2≥4√(1+T), so D_N(L)−2√(2T)≥1. L≤3 exp(32π²(1+T)). The deliberately crude constant is not an asymptotic prediction. (8) with actual finite D_N is much better numerically. The argument extends through coincident starts by smooth positive-time group heat continuity, or directly by (2).

## 4. A common rotation cannot remove an extensive Fisher excess

Now let A be one uniform independent rotation on T_N, common to the N initial angles, and let p_s=E_A p_s^{x+A}. This is the genuine common-origin heated density. Translating all angles commutes with the heat and preserves q. Set H(p||q)=∫p log(p/q). For any latent source S, with future diffusion independent conditional on S, the entropy chain rule gives

    E_S H(p_s^S||q) − H(p_s||q) = I_mut(S;X_s).                         (9)

The subscript distinguishes mutual information from relative Fisher. Entropy is finite at positive s. For the one-rotation source, the center Brownian motion of variance s/N is independent of the centered configuration: the drifts depend only on differences and sum to zero, Brownian noise splits orthogonally into the center scalar and relative vector. Thus A → (A+G mod N) → observed unordered X_s is a Markov channel (independently add the same random relative configuration), G∼normal(0,s/N). The wrapped Gaussian pdf g obeys ||g||∞≤1/N+√(N/(2πs)), by its nonnegative Fourier series maximized at zero and the decreasing Gaussian sum bounded by its integral. For the uniform rotation this yields

    I_mut(A;X_s) ≤ log(N||g||∞) ≤ log(1+N^{3/2}/√(2πs)).                 (10)

For any other prior on A the same bound follows by maximizing output entropy at uniform. It is not valid to condition on A for free in a Fisher computation; (9),(10) are what make the common-rotation step legitimate.

For the unfolded circular heat, dH/ds=−I/2. Also dI/ds≤0: on each alcove set V=−log q, u=log(p/q). The generator is (Δ−∇V·∇)/2. Differentiating the Dirichlet form gives dI/ds=−∫p[||∇²u||²+∇²V(∇u,∇u)]≤0. Here Hess V is a sum of positive csc² gap weights on (e_i−e_j)(e_i−e_j)^T. There is no collision boundary term: p=q f with f smooth symmetric positive on the torus, so u is smooth, and ∂_iu−∂_ju=O(dist(x_i−x_j,NZ)) on each wall; hence Lu and the Hessian form in the weighted identity have removable or bounded singularities. For direct justification cut the torus at pair gaps ε and integrate by parts: p vanishes quadratically along every cut, gradients of u are bounded, the normal component ∂_iu−∂_ju is O(ε), and the quotients cot(π(x_i−x_j)/N)(∂_iu−∂_ju) have bounded first derivatives by smooth divisibility. All surface terms vanish; finite N means finitely many faces. This proof includes rotation mixtures at positive times, not an informal curvature claim on a singular initial datum.

For h>0 integrate the two de Bruijn identities and apply (9). With ℐ_s=I_mut(S;X_s),

    ∫_s^{s+h} [E_S I(p_u^S||q)−I(p_u||q)]du
      = 2(ℐ_s−ℐ_{s+h}) ≤ 2ℐ_s.                                         (11)

The integrand is nonnegative by convexity of Fisher, though only its integral upper bound is needed. By the monotonicity of the **mixture** Fisher in u, (8) and (11),

    I(p_s||q)/N ≥ c(s+h)−2ℐ_s/(Nh),                                     (12)

whenever N≥2ceil(2 exp(32π²(1+s+h))). The finite-constant version replaces c(s+h) by the right side of (8) with T=s+h and any interval. Take h=1. Equations (10),(12) show that for every fixed positive s the liminf of the normalized Fisher of the deterministic common-origin heated law is strictly positive uniformly over its source. Moreover H(p_s||q)≥(1/2)∫_s^{s+1} I(p_u||q)du, so the specific relative entropy is also bounded away from zero at each fixed age: directly (8),(11) give H(p_s||q)/N ≥ c(s+1)/2−ℐ_s/N. These conclusions coexist with a possible Sine₂ local weak limit of the one-copy law. Full heat smoothness/absolute continuity is essential; a traceless SU(N) law without common rotation is singular and is not substituted in (7)–(12).

For s=s_N≥1 and s_N=o(log N), (12) gives I(p_s||q)≥N^{1−o(1)}, while it does not assert a positive normalized floor at diverging times. More quantitatively at s_N≤κ log N with κ<1/(128π²), the first term in the unnormalized bound is at least a constant times N^{1−128π²κ}, and the logarithmic loss cannot cancel it. The numbers are sufficient, not sharp. A fixed determinant or a microscopic heat normalization with a different factor of 4π² must not be used without converting the time and ambient measure.

## 5. Low information of initial disorder, including approximate templates modulo rotations

For a discrete library x_K and any independent future evolution from its randomly rotated entry, ℐ_s≤H(K)+log(1+N^{3/2}/√(2πs)), without requiring the conditional rotation to be uniform. The conclusion at a fixed age persists whenever H(K)=o(N), even if the mixture has infinitely many possible templates. There is also a geometric, rate–distortion version. Suppose the random source Ξ is encoded by a discrete K, prototype y_K, and shift A∈T_N, with expected **total** squared matching error

    D = E min_σ ∑_j dist_N(Ξ_j,y_{K,σ(j)}+A)².

The encoder may be randomized independently of future Brownian noise given Ξ. Quantize A to the nearest point of an equally spaced grid with M=max(1,ceil(N^{3/2}/√s)) phases, and write A'. Then E∑matched d(Ξ_j,y_{K,σ(j)}+A')²≤ 2D+N³/(2M²)≤2D+s/2.

Here one uses the heat channel KL bound

    H(p_s^x||p_s^y) ≤ (1/(2s)) min_σ ∑_j dist_N(x_j,y_{σ(j)})².           (13)

To verify it choose matched diagonal unitaries U,V, and the deterministic diagonal shortest paths C_u with C₀=VU*, C_s=I. If G_u is Brownian on U(N) from U with noise (2π/N) times an unnormalized-HS-standard Hermitian Brownian driver, then C_uG_u is the same Brownian diffusion from V plus the deterministic left drift (dC_u/du)C_u*. Indeed conjugating the Hermitian driver by deterministic C_u preserves its Brownian law. In these units the squared drift control integral is exactly ∑ d_j²/s. The Gaussian path shift/Girsanov entropy is half that energy; by data processing from the driving path to the endpoint, the shifted process has endpoint G_s (since C_s=I), proving (13), including repeated angles and permutations. This uses full isotropic matrix heat, not anisotropic or traceless heat.

Condition on K,A' and use (9) with comparison law p_s^{y_K+A'} rather than q. The nonnegative entropy of the conditional averaged law to that reference gives I_mut(Ξ;X_s | K,A')≤E H(p_s^Ξ||p_s^{y_K+A'}). The encoder independence ensures the required conditional channel. Therefore

    ℐ_s ≤ H(K)+log M + D/s+1/4.                                         (14)

Combined with (8),(11)–(12), any ensemble with H(K)+D/s=o(N) retains an extensive Fisher and entropy excess at fixed positive microscopic time. In particular vanishing specific Fisher at such a time would require a positive rate–distortion cost for every microscopic template cover. For diverging s retain the explicit loss in (12); o(N) alone need not be negligible against N e^{-128π²s}. This is a necessary information requirement, not a sufficient entropy or weak-universality criterion.

**Scientific boundary.** TRACE2621 makes a statement about ensembles with near-ground Fisher, not a claim that their construction from fixed-age deterministic circular heat already exists. The obstruction is precisely to that construction, and survives the common rotation that matters in BGS. General log-concave drift and number rigidity provide the mechanism, independent of the small-kick assumptions and all holonomy/F₂ estimates. No claim of priority for standard individual ingredients: circular heat normalization and arbitrary-start smoothing are as in [the recorded heat theorem](../../mathematics/fixed-map/circular_dyson_actual_start.md); growing sine count variance is classical (e.g. Costin–Lebowitz, [PRL 75, 69 (1995)](https://doi.org/10.1103/PhysRevLett.75.69)) and (3),(4) supplied the needed bounds directly. No infinite-line Dyson equation or conjectured mixing rate was used.
