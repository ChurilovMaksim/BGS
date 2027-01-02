# The actual full return retains uniformly visible bare memory: five-sheet lifting, exact quadratic torsion phase, and a separated harmonic

Use the genuine unheated physical anti-root monodromy and the precise bare scalar calibration in b86b1398d0401b90ee53394ea22c0e93d42768a316ca38ff84eea1ec77cb6964. Couplings here are in its moving diffusive regime; all dates h are proportional to N=41^n, z=Nτ_N√h is bounded, T=2z² and V=1650797/4000000. Denote by b the physical bare 2h matrix up to its calibrated scalar, e its prime-to-41 residue order 1 or 5, D=41^min(n,1+v_41(h)), q=N/D, and a=b^e. This alignment subtracts only a global scalar, not a. Let A be the commutative q²-point physical algebra of J(Du), τ_A its uniform state, and K the explicit Markov covariance of b86 (1). All assertions about fixed q are uniform along its clock sequences, allowing the calibrations to move.

**Whole spectral law.** Instead of a noncommutative e-fold coefficient extension one may use just the abelian torsion coefficient algebra. The complete aligned limiting eigenphase measure of the original full 2h return is the uniform e-th-root lift of the scalar distribution of X_(eT) a in the A-valued multiplicative free diffusion with covariance K. In particular every nonmultiple of e asymptotically disappears, and all multiples e r are given by the r-th moments of this one finite-torsion return. Multiplication by e in the diffusion time is essential: the e appearances are genuinely free over A, not e repetitions of the same scalar phase. This is a law for the full marked physical-return spectrum on the anti-compatible grid in the moving window, not for unmarked microscopic spacings.

**A quantitative observable distinguishing it from free independence.** Work in the ordinary midpoint convention W(l,k)f(j)=exp(2πi k(j+l/2)/N) f(j+l), frequency column u=(k,l), standard wedge, T₀=(3,2;4,3); changing orientation consistently conjugates the following phases. Let S=T₀^(2h), C=(S^e−I)/D mod q. For q>1 odd, define

    Ψ_q(h) = ∑_{O} w_O e_q((u_O ∧ C u_O)/4),     w_O=|∑_{u∈O}c_u|²,

on the literal finite bare Fourier support modulo integer T₀-orbits, with division by 4 *in Z/q*. Then the actual aligned 2e-th normalized Fourier moment has deterministic L² asymptotic

    exp(−VeT) τ_A(a²) [1−eT Ψ_q(h)].                                     (1)

If instead one were to multiply a scalar free unitary Brownian echo of the **identical marginal law** by a freely independent unitary with the same calibrated bare marginal, its model 2e-th moment would be

    exp(−VeT) [τ_A(a²)−eT V τ_A(a)^2].                                    (2)

The calibrated bare marginal meant here is τ_C on b as in b86. Using the literal normalized trace of finite b instead changes this fixed-order expression by O_r(q/N) on bounded time intervals: its fixed moments are within q/N and the finite free Wick expansion or triangular ODE has bounded Lipschitz coefficients. Despite the equality of both individual limiting marginals, for each q≥41 the two predictions differ in modulus of their **complex harmonic difference**, on its correct arithmetic scale, by at least

    q |(1)−(2)| > 0.387 (eT) exp(−VeT)       (T>0).                       (3)

This is NOT a difference of their absolute values. In particular an independent free heat model with identical input marginals gives a wrong actual observable at every nontrivial fixed depth and positive bounded scaled time. This remains true up to o_L²(1) on the q-normalized scale whenever q=N^{o(1)}, q≥41, and z is bounded; if z→0 formula (3) compares the model terms, without claiming that an error o(1) resolves a diminishing signal. Thus there is even a diverging family of arithmetic defects on which the microscopic-size harmonic 1/q keeps detectable macroscopic-diffusive memory after renormalization. No order-one trace/BGS inference follows.

## 1. The five rotations of one path become genuinely independent over the torsion algebra

In the b86 comparison model each fresh time increment Y is centered C-semicircular with covariance η=K E_A; independent dates are free over C. For j=0,…,e−1 set Y_j=b^j Y b^(−j) for this *same* increment, not a new random sample. Its A-valued joint law under E_A composed with C-vacuum expectation is a free semicircular family across j, also across the original independent dates. In fact for a fixed base input f∈A the innermost matching pair of any planar Wick diagram contributes

    b^j η(b^(−j) f b^l) b^(−l) = δ_(j,l) K(f).

If j≠l the homogeneous degree is nonzero and E_A kills it. When j=l the actual Markov kernel commutes with the T₀ action and hence with conjugation by b; different dates are already orthogonal before the comparison. Starting at the innermost pair and iterating proves the full joint A-valued assertion: every surviving internal contraction is again in A. In particular for the discrete product X of the comparison at one time, its e conjugates are free over A and have identical A-valued path marginals. The identity

    (X b)^e = X (b X b^−1) … (b^(e−1) X b^(1−e)) a

turns their product into exactly the A-valued free increment for e consecutive independent equal-length calendars. Refining the calendar gives time eT. Moments in degrees not divisible by e vanish because the C-valued increments with η are invariant in distribution under the automorphism b↦ω b, fixing real diffusion variables: η commutes with this automorphism, so every nested Wick moment, and hence its limit, does too. Invariance of τ_C yields the desired vanishings. A probability measure on the circle with these Fourier moments and this e-th-power pushforward is precisely the uniform e-sheet lift (uniqueness by trigonometric approximation). This uses the real repeated bare factor in each traversal; the physical F_p matrices have not been independently randomized.

For the comparison asserting scalar freeness from bare b, use instead η₀(c)=V τ_C(c)1 in the same coefficient algebra. Its nested contractions are exactly those of a scalar semicircular family free from all deterministic coefficients, by the scalar Wick characterization. The same conjugate-path argument reduces the e-th power to the scalar drive free from a at time eT, since on A its K₀(f)=V τ_A(f)1. The two-input moment evolution gives (2). The comparator is explicitly nonnative.

## 2. Derive a from the true metaplectic adjoint, then compute the genuine second moment

In the fixed convention J(u)J(v)=e_N(−u∧v/2)J(u+v), J(u)=(-1)^(u₁u₂)W(u). Identify the torsion dual by J(Du)(s)=e_q(s∧u). Then W(v)f(s)W(−v)=f(s−v) for f∈A. Since S^e≡I+DC mod N, C commutes with T₀ mod q. The symplectic determinant identity det(I+DC)=1 mod N, lifted also integrally using the actual matrix S^e and dividing by D, gives tr C≡0 mod q as D is divisible by q. Thus the bilinear form u∧Cv is symmetric over Z/q. For q>1, C is a unit modulo 41: the exact fifth-power depth of b86 is nonsaturated when D<N and gives both split directions units. In particular the associated symmetric matrix for u∧Cv is invertible mod q. Its half-quadratic form is Q(s)=(s∧Cs)/2.

The physical identity a J(v) a*=J(v+D C v) gives on the torsion spectrum the elementary difference equation

    a(s) conjugate(a(s−v))=e_q(s∧Cv+(Cv∧v)/2).

But Q(s)−Q(s−v) is exactly this exponent. As all translations v occur, a(s)=a(0)e_q(Q(s)) exactly. If desired choose the overall e-th-root phase for b so a(0)=1, without affecting (3) or changing any non-scalar Fourier information. Finite quadratic orthogonality gives |τ_A(a)|=|τ_A(a²)|=1/q: square the Fourier sum, average first on one summation variable and use the nondegenerate polar form (the integer 2 is a unit). This is also the native bare Gauss magnitude at powers e and 2e. No action-phase model of the kicked map has been substituted.

For any translation u, Q(s)+Q(s−u)=2Q(s−u/2)+Q(u)/2. Therefore

    τ_A((θ_u a) a)=τ_A(a²) e_q(Q(u)/2).

The identity Q(T₀^d u)=Q(u) follows from the actual determinant-one transport commuting with C. Applying the genuine K of b86 leaves exactly the stated sum over w_O and one phase per orbit, no average of unrelated shear parameters. The r=2 moment formula for positive time eT now gives (1).

From the literal FM001 Laurent dictionary the isolated indices (+7,0),(−7,0) have coefficients 9/20 each. Their only integer T₀-orbit-supported entries are themselves by the direct finite lag check of 63ea (or after one forward or backward step both axes have size exceeding the kick bounds and continue to expand). They are in distinct orbits: hyperbolic T₀ never sends a nonzero vector to its negative. Since Q(−u)=Q(u), these two orbit weights 2(9/20)^2=81/200 enter with the **same** phase. All the remaining nonnegative weights sum to V−81/200. Thus

    |Ψ_q| ≥ 81/100−V = 0.39730075,      |V τ_A(a)^2/τ_A(a²)|=V/q.

As q≥41, their difference exceeds 0.387. The bound is uniform over the clock, with no equidistribution of the nonlinear phases assumed. This proves (3) including the possible unrelated global calibration, which contributes the same scalar squared to both displayed e-th-power return moments.

For completeness the q-normalized observable can be compared on the claimed subpolynomial range. In b86 the coefficient-error bound through degree k for both a trace and its absolute square is N^−(1/40)(C_r k)^(C k), uniform when q≤N^(1/4). For bounded |z|≤Z take k_max=c_r log N/log log N with small enough fixed c_r. After weighting by Z^k the sum is still O(N^−c) for some c>0. To bound both Taylor tails at a power rate choose series radius √k_max, not a constant: the respective absolute majorants cost ≤exp(C_r k_max), whereas the omitted tail factor is at most (Z/√k_max)^k_max=N^−(c_r/2)+o(1) in the exponent sense. The finite-step-to-continuum error is also O(h^−1/2) on compact time intervals, uniformly in the coefficient dimension. The resulting L² norm error for fixed harmonic 2e and bounded z is O(N^−c′) for some c′>0 (the square root of the trace-square error is allowed). Multiplication by q=N^{o(1)} preserves convergence to zero, proving the normalized conclusion. No passage to arbitrarily growing harmonic index, fixed-strength cold limit, or a typical unsampled individual twist is asserted.
