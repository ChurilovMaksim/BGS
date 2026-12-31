# Uniform real-time analyticity and exact scalar injectivity of the microscopic Lévy flow

**General theorem.** On the complete one-ratio signed wedge, the finite cot-level Lévy flows have dimension-uniform time-analyticity at every fixed strictly positive pair of real radial margins. The unique dimension-first scalar flow of aad7cbbf is real analytic on t>0 and at t=0 from the right, and is injective on its scalar initial data: equality of all one-ratio expectations at **any one** fixed positive time for two realizable stationary input laws implies equality of their initial one-ratio expectations. In particular same-density Sine-mixture one-ratio statistics at a fixed positive time force them already at the original spectrum's weak limit. This is a scalar retrospective theorem, not full weak-law injectivity, pair UI, or the actual BGS pin.

## 1. Uniform complex-real radial bounds, even crossing the diagonal

Write W_N(t;a,b)=P_t^N W_N(U_N;a,b) from aad7cbbf and exact two-hole formula. At each N it is holomorphic on Re a,Re b>0 by its absolutely convergent signed series on compact interior margins and is antisymmetric on exchange. At most one complex variable at a time will be used to obtain a joint LOCAL bound.

The unweighted ratio bounds in c8d8df16 and 49e800cb show, when a is real, b arbitrary complex with Re b>a>0, |F_N|≤1 by the real horizontal radial comparison in the two opposite factors. When b is real, a complex with 0<Re a<b, the same bound follows by pairing each numerator plus factor with the denominator minus factor and conversely (their phases are opposite; the real-radius modulus inequality). In either case the exact prefactor reciprocal is [csch²(a/N)−csch²(b/N)]/(4N²), bounded by [(Re a)^−2+(Re b)^−2]/4. Both initial spectrum ratio and Haar ratio obey the same bound. At equal real parts the same one-complex-variable bound follows by holomorphic continuity from either strict side; the signed series supplies this analytic continuation without a determinant denominator at the outer boundary. For opposite ordering exchange a,b by exact antisymmetry. Thus for every t≥0 (also after finite Markov averaging),

    |W_N(t;a,b)| ≤ C[(Re a)^−2+(Re b)^−2]                 (1)

whenever one coordinate is real positive and the other has positive real part, regardless of their ordering or imaginary magnitude. No joint global complex bound is being claimed.

## 2. A joint local bound via separate Chebyshev coefficients

Fix any a_0,b_0>0, put m=min(a_0,b_0), r=m/4. Use the real rectangle a=a_0+r x, b=b_0+r y with x,y∈[-1,1]. For either x or y separately continue to the fixed Bernstein ellipse parameter ρ=2 (the image of |z|=2 under (z+z^-1)/2). Its real part enlarged in the physical coordinate is at most 5r/4 in absolute value, so (1) gives a uniform C/m² bound on each such ellipse with the other argument real in its interval.

Expand the restriction to the real rectangle in its double Chebyshev coefficients c_{ij}: equivalently take the ordinary cosine Fourier coefficients of W_N(t;a_0+r cos θ,b_0+r cos φ). For fixed real y and all i, one-variable analyticity on the ellipse gives the coefficient bound C m^-2 ρ^-i, by the Cauchy contour of the analytic Laurent series in z of the cosine argument. Integrate against the real cos jφ to obtain the same upper bound for c_{ij}. Interchange the two variables for C m^-2 ρ^-j. Therefore

    |c_{ij}| ≤ C m^-2 ρ^[-(i+j)/2].

The normalizations at zero indices only change the fixed prefactor C. On the product of any strictly smaller ellipses with parameter 1<ρ'<√ρ, the double series is absolutely uniformly bounded by C'/m², since T_i((z+z^-1)/2)=(z^i+z^-i)/2. It agrees with the original restriction on the real rectangle by uniqueness of the absolutely summable double Fourier series, hence with the holomorphic W_N on the product by consecutive one-variable identity theorems. In particular there is an absolute κ>0 such that on the product bidisc of radius κ m around (a_0,b_0) the bound C'/m² holds, uniformly N,t,U_N. Cauchy's formula yields, for every integer k≥1,

    |∂_a^k∂_b^k W_N(t;a_0,b_0)| ≤ C (k!)² κ^(-2k) m^(-2k-2).     (2)

The use of separate complex estimates only is essential: independent arbitrarily large imaginary shifts are not asserted.

## 3. Uniform analytic radius in microscopic time

The harmonic-mean rate on each exponential is λ(p,q)=2π pq/(p+q), p,q>0. Its k-th time derivative therefore has the exact real diagonal integral expression

    ∂_t^k W_N(t;a,b)
      = (-2π)^k/(k−1)! ∫_0^∞ u^(k−1)
                     ∂_a^k ∂_b^k W_N(t;a+u,b+u) du.    (3)

Indeed mixed derivatives contribute (pq)^k and the elementary Laplace integral for (p+q)^−k proves literal equality coefficient by coefficient. For each fixed N,k and positive margins, absolute character convergence with polynomially increased clock weights justifies this integration, also at t=0. Now apply (2) with minimum real margin m+u. By the exact beta integral,

    ∫_0^∞ u^(k−1)(m+u)^(-2k−2)du
       = m^(-k−2)(k−1)!(k+1)!/(2k+1)!.

Substitution into (3) gives

    |∂_t^k W_N(t;a,b)|
       ≤ C m^-2 [2π/(κ² m)]^k (k!)² (k+1)!/(2k+1)!
       ≤ C m^-2 [C_0/m]^k k!,                           (4)

since k!(k+1)!/(2k+1)!≤1. This bound holds uniformly for all real t≥0, every N and every spectrum; k=0 from (1). In particular Taylor's ordinary real remainder tends to zero geometrically on real intervals with |Δt|<m/(2C_0), provided the segment stays at nonnegative t, and all finite scalar flows have a holomorphic time Taylor extension to fixed-radius neighborhoods of these real times. For the dimension-first scalar limit of aad7cbbf, the Taylor coefficient bounds and compact subsequence extraction give a locally analytic limit (on real points it is the already unique locally-uniform scalar limit; equivalently use the uniform Taylor remainder). Thus W_P(t;a,b) is real analytic at every t>0 and has the same one-sided analytic series at 0. No signed coefficient variation or uniform analytic continuation of the full point law is assumed.

## 4. Scalar positive-time retrospection

The scalar dynamics depends only on the initial one-ratio wedge as proved in aad7cbbf. The finite semigroup identity yields the corresponding composition property on this scalar data: at any fixed t_0, any rooted weak limit of the actual finite flow realizes its scalar data W_P(t_0); applying the unique dimension-first scalar dynamics to these intermediate random arrays gives W_P(t_0+s) at every s≥0. This needs only tightness by the first-intensity bound and scalar realization independence, not full finite-time law uniqueness. Equivalently use the full law semigroup in 3b14b10c.

Suppose two realizable stationary inputs P,Q give equal scalar data at fixed t_0>0, i.e. W_P(t_0;a,b)=W_Q(t_0;a,b) for every positive a,b. At the intermediate time their scalar data agree; by the just-established composition and uniqueness, W_P(t;a,b)=W_Q(t;a,b) for every t≥t_0. For each fixed pair a,b the difference is real analytic on the connected interval (0,∞) by §3. Vanishing on a nonempty open subinterval forces it to vanish everywhere there (successive Taylor overlaps), and right continuity yields equality at t=0. For a≠b the exact positive normalization factor is nonzero, giving equality of the original ratio expectations; the diagonal wedge is identically zero by definition. Thus positive-time scalar information is not destroyed by the Lévy flow.

Choose Q to be the same-density Sine mixture (which is a realizable stationary law when mean intensity≤1, by the periodic construction with compensating rare missing/excess labels, or the existing arbitrary-intensity realization theorem). Its scalar one-ratio data are the broad seam D(a)−D(b), stationary by the previously exact scalar stationarity theorem. Accordingly if W_P(t_0) equals that seam on all positive real margins, W_P(0) equals it. No statement that one-ratio equality determines the complete original law is made. As in the separate full weak relaxation theorem, the actual native fixed spectrum has not been shown to satisfy any such heated or unheated scalar premise, and the original pair statistic or B remains separate.

**Scope:** the Chebyshev coefficient argument establishes only local joint holomorphic bounds in a bidisc proportional to the positive real margins. The time bound uses the exact two-hole harmonic mean and is not asserted for all-hole generator rates or the full point process. All spectra and all finite auxiliary flow times are covered; the original common-origin native sequence is never replaced by the flow.
