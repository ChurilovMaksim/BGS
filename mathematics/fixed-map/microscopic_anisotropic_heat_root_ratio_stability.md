# Dimension-free microscopic heat comparison by root-averaged positive ratios and the Casimir

**Theorem.** Let two left-multiplication Brownian diffusions on U(N) have constant Hermitian noise covariances, one isotropic I/N in the unnormalized real HS orthonormal Hermitian basis, the other positive covariance Σ_N with ||Σ_N−I/N||op≤δ_N/N. Use microscopic generator normalization 1/(2N) times the expectation of the square of the constant left-action differential field. For any fixed finite product of bounded positive local determinantal ratios (same common uniform origin, fixed test offsets and width parameters), the expectation under the two diffusions differs uniformly in the initial deterministic U and fixed microscopic time s≥0 by

    C(s,probes) δ_N [1+log N].

Thus δ_N=o(1/log N) suffices for equality of all these limiting root-averaged fixed-s ratio tests, without count UI, eigenvalue separation or Frobenius coupling dimension loss. Completeness of this positive ratio family is the prior general root-law theorem. This is a new general *comparison* statement, not actual native heat stationarity or a proof of Sine₂.

## 1. Fixed tests on the unfolded circle

For angle θ_j use x_j=Nθ_j/(2π) mod N. In the exact periodized ratio test write

    F_X(U)=exp(−Σ_j f_N(x_j−X)),   F_N(U)=N^-1 ∫_{circle length N} F_X(U) dX.

Here f_N is a fixed finite sum of positive log ratios with fixed offsets, each of the form

    log[(cosh(2πb/N)−cos(2π(x−t)/N))/(cosh(2πa/N)−cos(2π(x−t)/N))],
    0<a<b, t fixed.

Fixed powers give sums of the same kind. The common constant normalization in determinant form gives this exact real class function. If all summands absent F=1 trivially. Otherwise uniformly for N large, in terms of torus distance d_0(x) to zero,

    c (1+d_0(x))^-2 ≤ f_N(x) ≤ C (1+d_0(x))^-2,
    |f'_N(x)|≤C (1+d_0(x))^-3, |f''_N(x)|≤C (1+d_0(x))^-4.

Indeed cosh(2πa/N)−cos(2π(x−t)/N) comparable to (1+d_t²)/N² on the full circle; the cosh numerator difference is fixed-order N^-2, and differentiated difference of logs gives the stated decay by denominator bounds and |sin(2π(x−t)/N)|≤C d_t/N. Fixed t changes d_0 by a bounded amount. The exact determinant form is a smooth bounded class function of U, even at repeated eigenvalues.

## 2. Uniform instantaneous generator discrepancy

Let X_B F(U)=d/dt F(e^{itB}U)|_0 for Hermitian B. At simple eigenangles, write B in the current eigenbasis. The first and second unfolded eigenangle derivatives are

    x'_j=N B_jj/(2π),
    x''_j=N/(2π) Σ_{k≠j}|B_jk|² cot(π(x_j−x_k)/N).

They follow by second-order perturbation of a unitary along e^{itB}U; all final bounds extend by continuity of the smooth class function at collisions. Let L=(1/(2N)) E_0 X_B², L̃=(1/(2N)) E_Σ X_B². Relative covariance difference δ/N in real Hermitian HS coordinates is unchanged by conjugating into this eigenbasis. In particular the real diagonal covariance submatrix op difference ≤δ/N, and the difference of each E|B_jk|² ≤C δ/N (real and imaginary orthonormal offdiagonal coordinates).

Since ∂_j F_X=−f'_j F_X and ∂_j∂_k F_X=F_X(f'_j f'_k−δ_jk f''_j), the diffusion part discrepancy is bounded by

    C δ F_X Σ_j[(f'_j)²+|f''_j|].

The root average of this expression is O(δ): use F_X≤1, each particle's integral equals the same integral on length N, and N particles cancel the uniform origin normalization. For the eigenvalue drift term, symmetrize the pair coefficients E|B_jk|²=E|B_kj|². The bound |cot(πd/N)|≤CN/d for circular distance d∈(0,N/2] and the normalizations above give

    C δ F_X Σ_{j≠k} |f'_j−f'_k|/dist_circ(x_j,x_k).

No inverse spacing alone occurs; the divided difference includes the derivative cancellation.

To bound its origin average, use dyadic radius shells R=1,2,4,..., with initial ball radius O(1), around X, truncated at N/2. Let Z_R(X) count points in shell R. Always E_X Z_R≤CR exactly by uniform origin and total N points. If two shells comparable (R,S within factor 4), their divided difference ≤CR^-4: for separation <cR the circular arc stays away from zero at radius ≳R and use f''; otherwise use f' bounds divided by cR. Combine the finite comparable neighboring shells into a count Z with F_X≤exp(−c Z/R²). Then F_X Z²/R^4≤C Z/R², and origin average ≤C/R, summable over dyadic R. For separated shells S≥4R (enlarge the precise comparison constant harmlessly), circular separation ≥cS by the triangle inequality for distances to root, so divided difference ≤CR^-3/S. Bound F_X Z_R≤CR² uniformly, E_X Z_S≤CS, giving ≤C/R for each shell pair. Sum over S (O(1+log N) choices), then over R gives O(1+log N). The same estimates cover wrapping and point collisions by continuity; arbitrary point multiplicities are allowed.

Therefore

    sup_{U∈U(N)} |(L̃−L) F_N(U)|≤C δ(1+log N).

This root-averaged estimate is stronger for these bounded tests than a pathwise coupled Frobenius perturbation. No second-moment UI has been used.

## 3. Exact semigroup commutation removes the heated-test derivative issue

L is the isotropic Laplace/Casimir operator on the compact group U(N), bi-invariant. In algebraic terms the sum X_{E_a}² for an HS orthonormal full Hermitian basis is unchanged by the adjoint representation and commutes with every X_B: the matrix of [X_B,X_Ea] in the orthonormal basis is skew, and its contraction against the symmetric two-word sum cancels. Hence [L,L̃]=0 for every fixed constant left-action covariance Σ; also L̃−L commutes with the isotropic heat semigroup on smooth functions. Both semigroups P_s, P̃_s are Markov sup-norm contractions. Duhamel thus yields the exact commuted integral

    P̃_s F_N−P_s F_N
        =∫_0^s P̃_{s−t}(L̃−L)P_t F_N dt
        =∫_0^s P̃_{s−t}P_t(L̃−L) F_N dt.

Take the sup norm and use §2. This avoids any derivative estimates on P_tF_N. The arguments work for fixed s and products of positive ratios because f_N remains a sum with the stated envelopes. In particular even subpolynomial covariance error δ=e^{-c sqrt(log N)} suffices. If the physical broad-mark construction yields a constant-covariance Brownian noise close to isotropic at this rate, its fixed-time positive ratio laws agree with isotropic heat. A state-dependent covariance or arbitrary noninvariant drift does not satisfy this commutation argument. No assertion of local law at time zero is made without the separate native fixed-positive-time input or retrospective theorem.

The general worker supplied the generator shell argument and exact central Casimir commutation. Independent analytic review requested. This proof depends on the specified covariance and positive ratio normalization, not on the native entropy-PVM approximation. No mathematical claim of complete BGS from this comparison.

## 4. General bounded Laplace local tests and exact complex-to-Hermitian covariance transfer

The comparison extends to any fixed nonnegative smooth compactly supported test φ on the unfolded real line, periodized on the circle. Add ε times one reference positive contrast of §1 to φ for fixed ε>0. The regularized f_N=φ_N+ε f_ref,N satisfies all envelopes of §1 with constants possibly depending on ε. The same generator proof applies. Removing the regularization costs uniformly at most

    ε E_X Σ_j f_ref,N(x_j−X)=ε ∫_{length N circle} f_ref,N ≤ C ε

by |e^-a−e^-(a+b)|≤b and exact unit root-averaged intensity. Thus first N→∞ and then ε↓0 gives equality of the limiting Laplace functional for any fixed smooth compact nonnegative probe. Uniform approximation extends to nonnegative continuous compact probes with the same unit-intensity estimate. Consequently for fixed positive microscopic time, the weak point-process laws have the same limits whenever either converges; no second-count UI or existing ratio completeness is needed for this extension. Tightness follows from unit intensity on bounded windows (Markov and standard vague topology compactness). This still does not determine the limit law.

For a complex unitary holonomy frame C=E|G><G| on normalized HS, C0=I/N², independent uniform unit phase ζ and Hermitian noise B=(ζG+barζ G*)/sqrt(2), one has for every Hermitian A (unnormalized HS coordinates)

    E(Tr A B)^2=E|Tr A G|²=N²〈A,C A〉_{2,N}.

Thus ||C−C0||op≤δ/N² implies the actual real Hermitian covariance op bound ||Σ−I/N||≤δ/N, without dimension amplification. Also E_ζ B²=I exactly for unitary G, giving the usual physical Itô correction under microscopic scaling. The left-action Brownian construction with constant label sampling satisfies the invariance required by §3; a changing state-dependent label law would not.

Independent reconciliation analytic PASS on scaling, covariance real/complex conversion, radial Hessian, shell summation, collision and wrap continuity, Casimir semigroup commutation and compact probe regularization. This yields a general heat-comparison theorem from relative covariance convergence at rate o(1/log N), far weaker than rates needed by global pathwise HS coupling. In particular it can be used to audit broad-mark physical diffusion comparisons, not to infer that a given deterministic initial spectrum is stationary.

## 5. Projective covariance and deterministic schedules

Only the traceless real Hermitian block of the covariance need be relatively close: the central field X_I annihilates every common-origin averaged class function and commutes all invariant fields, so scalar variance and mixed scalar-traceless terms vanish on this subspace and its evolution. For deterministic time-dependent left-invariant covariance schedules satisfying the same pointwise relative error δ(t) on traceless directions, the central isotropic Casimir commutes each instantaneous generator and its time-ordered propagator. The variation-of-constants argument gives instead

    sup |P̃_{0,s}F_N−P_s F_N|≤C (1+log N)∫_0^s δ(t)dt.

This conclusion requires no random adapted/state-dependent covariance. The fixed-covariance theorem and its proof remain the core; the deterministic schedule extension uses the usual time-dependent Markov propagators.

Independent reconciliation finite tests: 200 Hermitian-path second derivatives at N=3,5,7,9,13 with two shifted positive probes (one squared), radial vs direct finite differences scaled Richardson residual ≤9.09e−11; 30 rigid/all-coincident/near-collision/antipodal-wrap/random cluster configurations through N=251 (analytic collision limit), root shell drift divided by log(2+N) ≤.36392. These are finite checks of the kernel formulas and not a numerical asymptotic proof.
