# Actual growing stationary-overlap rank via hyperbolic bunched slope separation of every sufficiently late fixed diagonal branch

**Native theorem, dimension-first.** Keep the literal unchanged zero-character U_N, τ=10⁻⁸⁰, N=41^n, original physical position basis. Let P_{xj}=|u_j(x)|², J=11ᵀ/N, B_c=PPᵀ−J. There exist c>0 and a deterministic integer sequence K_N→∞ on the literal tower such that

    β_{K_N}(B_c) ≥ c/N                                              (1)

for all sufficiently large N. There is no asserted lower bound on K_N/N or explicit growth power. The result is stronger than the previously frozen seventy fixed modes: every sufficiently large **fixed classical clock** has no diagonal action branches aliased on the quantum position grid, and the classical incoherent spatial diagonal mass is uniformly bounded below. This gives (1) by a diagonal choice of the number of fixed clocks. It is not a long-time semiclassical expansion at Heisenberg scale, nor enough for an extensive stationary-contact obstruction or the full native V_N/J₂ target.

The new step eliminates the nonlinear homoclinic near-alias degeneracy without Taylor expanding branch actions relative to an exponentially small bare branch separation. Instead use the C¹-bunched *endpoint slope fields* and actual initial/final momentum difference. The projective derivative contracts as λ^−2, not the resonant λ^−1 Green displacement of the open action.

## 1. True classical slopes and quantitative C¹ graph transforms

Use the exact original real plane symbol a and f_t=Φ_t∘L, L=[[3,−4],[-2,3]], where Φ_t is the Hamilton--Jacobi characteristic flow of X=(-a_p,a_q), t=τ/(2π). The two bare slope values are w_u=−1/sqrt2, w_s=+1/sqrt2; corresponding vectors u=(1,w_u), s=(1,w_s), with L u=λu and L s=λ^−1s, λ=3+2sqrt2. The exact periodic symbol has |k|+|l|≤9 and sum of absolute Fourier coefficients<2. The Euclidean norm of L and L^-1 is <7, and ||L^j||≤2λ^{|j|} for all integers j by diagonalization.

We record deliberately loose real derivative constants to ensure every small-parameter estimate remains meaningful at t=10^-80/(2π). From the finite Fourier bound, all rth derivatives of a have op norm ≤2·57^r (each individual frequency vector has Euclidean norm≤9). Thus for X the C^j derivative bounds for j=0,1,2,3 are respectively 10³,10⁵,10⁷,10⁹. For |t|≤10^-80, the flow equations give displacement≤10³|t|, ||DΦ_t−I||≤2·10⁵|t|, ||D²Φ_t||≤2·10⁷|t|. Moreover

    ||DΦ_t−I−t DX||_{C¹} ≤10¹⁶ t².                               (2)

Indeed integrate ∂_tDΦ_t=DX(Φ_t)DΦ_t and compare to DX at input; the displacement and first-derivative bounds make the integrand error O(10¹¹|t|). For the spatial derivative use ∂_tD²Φ_t=D²X(Φ_t)[DΦ_t,DΦ_t]+DX(Φ_t)D²Φ_t, subtract D²X at input, and the displayed bounds give integrand error ≤10¹⁴|t|. These constants also cover the opposite time. Composition with L or L^-1 gives ||Df_t^±−L^±||≤2·10⁶|t|, ||D² f_t^±||≤10¹⁰|t|, and ||Df_t^±||≤8. All real fields are periodic where appropriate on the ordinary phase-space torus.

For forward f_t define the slope map R_t(z,w)=(c+d w)/(a+b w) using its derivative matrix entries at z. On the cone w∈[-.8,-.6], the denominator exceeds 5, the slope output is interior to that cone, and |∂_w R_t|≤1/16 by det Df_t=1 and the perturbed bare denominator. On the backward f_t^-1 the reflected cone [.6,.8] has the same properties. Direct differentiation of the ratio, using (2) and the displayed derivative bounds, gives the following safe uniform bounds in either cone:

    ||D_z R||≤10¹¹|t|,
    ||D_z∂_w R||≤10¹²|t|,
    |∂_w² R|≤1.

For example D_z numerator and denominator have norms ≤2||D² f_t^±||, |R|≤.8, denominator≥5; similarly D_z(∂_wR)=-2 D_z(a+bw)/(a+bw)^3. The second w derivative is −2b/(a+bw)^3, absolute <1. The graph map on slope functions, at the new point,

    T_u g(y)=R_t(f_t^-1 y, g(f_t^-1 y))

preserves the forward cone and the C¹ derivative cap 10¹³|t|, since its derivative norm≤8(10¹¹|t|+10¹³|t|/16)<10¹³|t|. On such capped functions it is a contraction in the norm sup value + sup derivative, with constant ≤.6: the value difference costs 1/16, the derivative difference in derivative norm costs 8/16, and the additional value-dependent derivative factor is ≤8(10¹²+10¹³)|t|. The analogous backward graph map T_s has the same bounds. Starting with constant slopes w_u,w_s gives unique C¹ invariant slopes s_u,s_s. For the finite-time unstable slope s_u^{(m)}(z), defined by image of initial vertical under Df_t^m(f_t^-m z), the first-step vertical slope lies in the same cone with derivative ≤10¹³|t|; for preimage vertical s_s^{(m)} use backward map. Iterating the corresponding contraction gives

    ||s_u^{(m)}−s_u||_{C¹}+||s_s^{(m)}−s_s||_{C¹} ≤ C .6^{m−1}.      (3)

No transversely C² foliation regularity is being assumed. It is only the C¹ graph-transform bunching, with actual base derivative≤8 and projective contraction≤1/16.

## 2. First-order C¹ invariant slopes with a uniform fractional remainder

For a fixed direction v define a_{vv}=vᵀ D²a v. The two first-order slope corrections are the exact convergent series

    h_u(z)=Σ_{j≥0} λ^(-2j) a_{uu}(L^−j z),
    h_s(z)=−Σ_{j≥1} λ^(-2j) a_{ss}(L^j z).                           (4)

They have C^{1,1/2} norm≤10¹⁰. Indeed ||a_{vv}||∞≤3·10⁴, ||D a_{vv}||≤2·10⁶, ||D² a_{vv}||≤10⁸, from the finite frequencies and |v|<2. Its derivative half-Hölder seminorm≤2·10⁸ on the torus. Composing with L^±j costs at most 2λ^j in first derivative and (2λ^j)^{3/2} in this Hölder norm; summing against λ^-2j is geometric. In particular these series are first-differentiable everywhere.

Here is a direct parameter expansion with an explicit adequate error:

    ||s_u−w_u−t h_u||_{C¹}+||s_s−w_s−t h_s||_{C¹}
             ≤10²⁷ |t|^{3/2}.                                   (5)

To verify the bound, first consider the slope of a tangent (1,w) under DΦ_t(z). Expanding the fractional-linear ratio using (2) gives w+t(a_{qq}+2w a_{qp}+w²a_{pp})(z) with C¹(z,w) remainder bounded by 10¹⁸ t² for bounded cone w. Its denominator is 1+O(10⁵|t|), so products of first-order terms and derivatives fit this bound. Forward f_t first applies L, then this kick, and backward f_t^-1 first the negative-time kick then L^-1. At w_u the bare derivative of the forward slope in w is λ^-2; at w_s the bare derivative of the inverse map in w is likewise λ^-2. Consequently the first-order graph recurrences are

    h_u(y)=a_{uu}(y)+λ^-2 h_u(L^-1 y),
    h_s(y)=−λ^-2 a_{ss}(L y)+λ^-2 h_s(L y),

precisely (4). To control the remainder after inserting the approximate functions w_v+t h_v, note that they lie in the cone and satisfy the derivative cap. Before composition with f_t^±, Taylor expansion in slope has C¹ remainder at most 10²³ t²: the bare rational slope derivatives through the needed orders are bounded by absolute constants on the cones, h has C¹ norm≤10¹⁰, and the mixed z,slope derivatives of the first-order quadratic a_{ww} are bounded by 10⁸. The kick C¹ remainder above and the bounded linear maps are smaller than this loose constant. After composition, replacing h_v(f_t^± y) by h_v(L^± y) costs at most 10¹⁶ sqrt(|t|) in C¹: use its derivative half-Hölder constant 10¹⁰, map derivative≤8, map displacement≤10⁵|t|, and first derivative difference≤2·10⁶|t|. Multiplication by |t| gives a residual O(|t|^{3/2}). The smooth a_{vv} composition error is O(t²). Thus the total graph residual in C¹ is at most 10²⁵ |t|^{3/2} per slope (this already dominates the Taylor constants including the factor 8 from composition). Contraction ≤.6 yields (5), with further generous slack. This construction avoids differentiating any merely Hölder holonomy, and the first-order errors are uniform in the locations of the original orbit. In particular the relative error in (5) after dividing by t is at most 10^-13 at the literal coupling.

## 3. What an exact diagonal phase alias would force

Fix a positive integer m. Let the two distinct diagonal position branches have lifts q₀=q+l, q_m=q and q₀′=q+l′, q_m′=q, with original q∈R. Let p_0,p_m and p_0′,p_m′ be their actual initial/final momenta. The mixed Hessian F_{t,m,Qq} is positive by the exact monotone twist in §2 of the all-fixed-clock frontier (f_t has a uniform expanding slope cone after the first vertical step). As l increases by b_m, the final momentum increases by exactly one and initial momentum by an integer, by integer torus covariance of f_t^m. Thus if their phases differ by an integer-affine function, then

    p_m′−p_m ≡ p_0′−p_0 (mod 1),

and one can swap representatives and add a full b_m to one branch as needed so that δ(q):=p_m′(q)−p_m(q) satisfies 0<δ(q)<1 for all q, with δ(0)≤1/2. Their initial momentum difference is δ(q) plus a single integer by the assumed phase identity. The two endpoints on the torus thus differ by at most δ(q) (pure vertical difference), including the exact initial coordinate equivalence of q+l and q+l′. This is the key conditional geometric restriction; no bare difference or relative Taylor expansion in branch spacing is used.

For a fixed q write Df_t^m(z₀)=[[A,B],[C,D]], with z₀=(q+l,p₀(q)), z_m=(q,p_m(q)). Derivative of the endpoint conditions with respect to the common diagonal coordinate q gives

    p₀′(q)=−A/B+1/B=s_s^{(m)}(z₀)+1/B,
    p_m′(q)= D/B−1/B=s_u^{(m)}(z_m)−1/B.                           (6)

Here primes denote q derivatives, not the second branch. The first equation follows from Q_m′=Q₀′=1; the second uses AD−BC=1. The slope identifications are exact. Likewise denote B̃ on the second branch.

We need a uniform small **relative** bound on the reciprocal B discrepancy, valid even when δ is extremely tiny:

    |1/B̃−1/B|/δ ≤ C (sqrt(8)/4)^m.                                (7)

Indeed each intermediate pair of torus positions has distance ≤δ·8^min(j,m−j) by forward and backward Lipschitz bounds, using the equal end separations. Start the derivative of both paths with the vertical vector (0,1); their subsequent slope vectors are in the uniform cone. At the first step their slope difference is ≤Cδ; the fractional-linear Lipschitz state dependence and 1/16 slope contraction give Σ_{j=1}^m |Δ w_j| ≤ C Σ_j dist(z_j,z_j′) ≤ C δ 8^{m/2}. The positive horizontal multipliers have uniformly Lipschitz logarithms on the cone, and first-step horizontal multipliers have modulus≥3 and smooth logarithm. Hence |log|B̃|−log|B||≤C δ 8^{m/2}. But both |B|,|B̃|≥3·4^{m−1}. The scalar mean value bound for their reciprocal, with both B negative, gives (7). No estimate of the absolute actual endpoint splitting relative to its bare value is needed.

Combining equality of the two phase derivatives, their derivative difference, (6), and periodicity of the slope fields, we obtain the following necessary condition for an alias, with p₀,p_m now the first branch:

    | [s_u^{(m)}(q,p_m+δ)−s_u^{(m)}(q,p_m)]/δ
       −[s_s^{(m)}(q,p₀+δ)−s_s^{(m)}(q,p₀)]/δ |
          ≤ 2 C(sqrt(8)/4)^m.                                    (8)

Integer differences of p or q do not affect these fields. This is where the use of actual invariant slopes avoids the resonant λ^-1 endpoint displacement of a naive branch-action Taylor remainder. The C¹ contraction in (3) and (5) permits division by δ without losing uniformity.

## 4. Incompatible separated high terminal frequency for all large m

Let R=10¹² be a fixed macroscopic interval of the real diagonal variable q. It is independent of m, δ and N; the action identity, if true on the observed period, is analytic and holds on all real q. From (6),(3),(5), and the cone expansion, for all large enough fixed m,

    |p_m′−w_u|+|p₀′−w_s| ≤ C|t|+Cρ^m,  ρ=.8,
    |δ′|/δ ≤ 10¹³ |t|+ Cρ^m.                                    (9)

The latter follows by difference of the final slope formulas using the derivative cap and (7). The first inequality can use the explicit C≤10¹³ (since h C¹ norm≤10¹⁰ and the relative t^{1/2} error of (5) is tiny); constants multiplying the decaying term can be arbitrary fixed finite ones. Hence for m sufficiently large that all such decaying errors are ≤|t|, each p coordinate is within 2·10¹³|t|R of its affine approximation p_m(0)+w_u q, p₀(0)+w_s q, uniformly on [0,R]. Also δ(q) differs from δ₀=δ(0) by at most 2·10¹³|t|R δ₀, using integration of its logarithmic derivative. In particular throughout the interval δ remains positive and ≤.501.

Divide (8) by |t| and insert (3),(5): the difference of the two h_v p-difference quotients must have supremum ≤2·10²⁷ sqrt(|t|)+Cρ^m/|t|. This is <10^-6 for all sufficiently large m. Each difference quotient is ∫₀¹ ∂_p h_v(q,p(q)+sδ(q))ds. Replacing the actual p curves by their affine approximations and δ by δ₀ costs at most 10¹⁰ times a fixed constant times sqrt(10¹⁴|t|R), by the half-Hölder C¹ bound in §2. At the literal t and R this is <10^-6 as well. Hence on [0,R] the two affine-path functions

    H_u(q)=∫₀¹ ∂_p h_u(q,p_m(0)+w_u q+sδ₀)ds,
    H_s(q)=∫₀¹ ∂_p h_s(q,p₀(0)+w_s q+sδ₀)ds

would obey ||H_u−H_s||∞<1/10, uniformly in the branch intercepts and 0<δ₀≤1/2.

But their Fourier expansions (4) along these affine paths contradict this. In h_u each past iterate L^−j acts on the affine direction u by λ^-j; in h_s each future L^j acts on s by λ^-j. Therefore every q frequency from j≥1 has modulus at most (9+1)/λ<2, while the terminal unstable j=0 contributes the original finite symbol frequencies k+l w_u. For j=0 the derivative ∂_p eliminates the pure-position terms l=0. The unique largest positive remaining Fourier frequency is

    ν=8+1/sqrt2 ,   originating in (k,l)=(8,−1),

with |a_{8,−1}|=1/800 as verified for the actual folded symbol in the seventy-mode theorem. Its complex coefficient in H_u has modulus

    |a_{8,−1}| (2π ν)² |e^(−2πiδ₀)−1|/δ₀
        ≥ (1/800)·36·64·4 >11.

This uses 0<δ₀≤1/2 and sin πδ₀≥2δ₀. Its phase may depend on the terminal intercept but its modulus does not. Every other terminal momentum frequency is separated from ν by at least 1, all past/future terms by >6. The sum of absolute coefficients of both H_u and H_s is ≤10⁹: from (4) and ||L^±j||≤2λ^j, the derivative Fourier multiplier adds at most 2·57 λ^j, while a_{vv}'s coefficient sum is ≤2·114², and λ^-2j leaves a geometric sum. Averaging over the p increment costs at most one. Integrating H_u−H_s against exp(−2πiν q)/R on [0,R], every other frequency has contribution bounded by 1/(πR) times its coefficient (and the gap improves most). The entire leakage is therefore <.001 for R=10¹². The modulus of the projected difference is >10, contradicting its supposed supremum <1/10.

This contradiction proves that no two distinct diagonal branches at any sufficiently large fixed clock have phases differing by an integer-affine real function. Importantly the proof does not assume a lower bound on δ relative to t or to the actual unstable multiplier; it cancels δ before taking the fixed small perturbation expansion.

## 5. Conclusion: growing number of quantitatively visible stationary modes

Use the all-fixed-clock alias frontier (SHA 06039d8cfed33e2428088937bfcb02793bbf2dbae549138a41f8229d61ae959f): exact classical bounded distortion makes Σ_l∫a_l² uniformly bounded below c₀>0; every two distinct fixed clocks have centered diagonal columns asymptotically orthogonal, without any phase perturbative cutoff in the clock. Section 4 has shown all within-clock branch classes singleton for all sufficiently large fixed m. Thus for infinitely many fixed clocks liminf_N ||d_m^c||²≥c₀, uniformly. For any finite prefix of those clocks, the phase-input Gram of columns (z_i^m)_i divided by N tends to the identity (only fixed trace differences needed). The same stationary intensity min--max gives at least K eigenvalues of B_c at scale ≥c₀/(4N) for all sufficiently large N depending on that finite K. Choose a deterministic diagonal K_N→∞ sufficiently slowly to satisfy all finite-prefix onsets. This proves (1).

**Boundary.** The proof is dimension-first in every fixed clock and yields no growth rate for K_N from the discrete oscillatory sums or stationary-phase errors; in particular it neither establishes δN positive bulk at the 1/N scale nor obstructs the desired physical global logarithm at its extensive order. It also does not evaluate the original canonical band. The actual asymptotic growing count, rather than a fixed explicit number of nonzero modes or a solely algebraic full rank, is the new native output.
