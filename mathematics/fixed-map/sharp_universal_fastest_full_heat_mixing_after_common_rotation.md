# The fastest possible mixing of a whole deterministic unitary spectrum after a common output rotation

Physical unitary Brownian time t with E B_t=e^(−t/2)I; P_t^x is the full class law of B_t x from any deterministic spectrum, Q_N is class Haar, and 𝓡 is any outcome-dependent, input-dependent, randomized **single common rotation** of the sample. It cannot change functions of the projective class. We study N large and t≥1; the constants below are absolute except for stated fixed envelope dependence. No power-spectrum independence is assumed.

**Sharp minimax exponent, arbitrary deterministic spectra.** Write ε_N(t)=inf_{x,𝓡}TV(𝓡P_t^x,Q_N), including all deterministic spectra with multiplicities. For all sufficiently large odd N and t≥1,

    c(1+t)^−2 exp[−(2+2/N)t] ≤ ε_N(t) ≤ C exp[−(2+2/N)t].                         (1)

In particular for *every* t_N→∞, however slowly or quickly relative to N, (1/t_N)log ε_N(t_N)→−2. For each fixed x, the optimal way to hide it by rotating is simply an **independent uniform** rotation: whatever the attempted 𝓡, a subsequent Haar scalar mix gives exactly the same barred law, and Haar Q_N is fixed by that mixing. TV contraction proves optimality. This is not a bound for unrotated worst-case cutoff; it computes the best attainable physical exponent after erasing orientation. The deterministic regular clock, with nonzero adjoint coefficient, only has exponent −1 in this convention; without common rotation, the persistent determinant produces exponent −1/2 for the optimal class of exponentially trace-bounded inputs (indeed a circle determinant lower holds for every unrotated source).

Within any fixed exponential trace envelope |p_j(x)|=|Tr x^j|≤C₀ a^j, a>1, the polynomial loss in the lower of (1) is absent at all sufficiently large t:

    TV(𝓡P_t^x,Q_N) ≥ c_(a,C₀) [e^(−t)||p₁(x)|²−1| + e^(−(2+2/N)t)].              (2)

This applies to the actual unaltered odd-dimensional kicked U_N using [TRACE-113](../../mathematics/fixed-map/fixed_kick_uniform_trace_bound.md). There is an **explicit** fixed-envelope optimal source: use the N−2 clock roots and the two phases exp(±iπ/3), with independent uniform output rotation. For N>4 this has p₁=1 and p₂=−1 exactly. Its whole TV for every t_N→∞ is

    TV(P̄_{t_N}^{x_*},Q_N)=exp[−(2+2/N)t_N] (½ E|R_{++}(Z)|+o(1)),                 (3)

where R_{++}(Z)=|(Z₁²+√2 Z₂)/2|²−|Z₁|², Z₁,Z₂ independent standard complex normals. The constant is positive. We do not claim optimality of this prefactor or absence of polynomial slack in (1) over arbitrary unbounded inputs. The example is not the literal kicked operator or an assertion about its unheated point law.

## 1. Five rotation-invariant probes cannot all be killed

Let A=|p₁|²−1, H_+=(p₁²+p₂)/2, H_-=(p₁²−p₂)/2. Write signs σ,τ∈{+,−}, identified with ±1 when used as numbers. For N≥4 the four balanced rational characters in bidegree (2,2) are

    R_{στ}=H_σ overline(H_τ) − |p₁|² + 1_{σ≠τ}.

Indeed the first contraction in the Littlewood formula removes one box on each side, while the two-box contraction survives exactly for transposed shapes. These are actual orthonormal U(N) characters, with zero Haar means (for N≥5 they are distinct nonconstant irreducibles), and heat multipliers exp(−c_{στ}t/2),

    c_{στ}=4+(2σ+2τ)/N;      c_A=2.                                                (4)

This follows from the quadratic Casimir on centered two-edge weights, with contents +2 or −2 on each two-box edge. In particular Σ_{στ}R_{στ}=|p₁|⁴−4|p₁|²+2. If ||p₁|²−1|≤1/8 this sum has modulus ≥1−1/4−1/64>1/2; at least one R has modulus ≥1/8. Otherwise |A|>1/8. Thus at every starting spectrum a fixed one of these five invariant witnesses has modulus at least 1/8. At x_* above, A=0, H_+=0, H_-=1, so R_{++}=−1 and all the other three R vanish. Perturbing one point of a clock to get |p₁|=1 would not automatically remove those additional slow sectors.

## 2. Arbitrary sources: from a nonzero exact character to a near-optimal TV bound

Suppose TV(𝓡P_t^x,Q_N)≤1/8, since otherwise the lower bound is automatic with a smaller constant. The rotation-invariant moduli |p₁| and |p₂| are tight with explicit uniform probability: for each at least 3/4 of the output radii lie below a fixed absolute constant, by the Haar second moments 1,2 and the assumed TV. Denote the actual unrotated trace processes by T_j(v). Exact trace Itô gives

    dT₁=−T₁ dv/2+dM₁,     dT₂=−T₂ dv−T₁² dv/N+dM₂,

whose complex conjugate brackets have deterministic rates 1 and 4 respectively; all real-direction bracket rates are bounded by these. The terminal damped martingale ∫exp(−j(t−v)/2)dM_j(v) therefore has subGaussian real and imaginary tails, uniformly in t and start (real exponential martingale with deterministic upper bracket, no conditional Gaussian assertion). For p≥2 its L^p norm is ≤C√p, j≤2. Applying the triangle inequality and tight output radii to T₁=e^(−t/2)p₁(x)+noise first shows u=e^(−t/2)|p₁(x)|≤C. For intermediate v, ||T₁(v)||_p≤e^(−v/2)|p₁(x)|+C√p. Hence the integrated quadratic forcing in T₂ has L^p norm bounded by

    N⁻¹∫₀ᵗ e^(−(t−v)) ||T₁(v)||_(2p)² dv ≤ C[p/N+t u²/N].

Here t u²/N is uniformly bounded: if t≤N use u≤C, and if t>N use u≤N exp(−t/2) and tN exp(−t)≤t²exp(−t). Taking p=2 and the tightness of |T₂(t)|, its deterministic damped center e^(−t)|p₂(x)| is uniformly bounded as well. Thus at time t for every p≥2, ||T₁||_p≤C√p and ||T₂||_p≤C(1+p), **with absolute C for all sources satisfying the small-TV alternative**, not a trace-envelope hypothesis. Haar has the same bounds (even subGaussian for either trace), e.g. by the linear trace Laplace bound from Schur norm contraction or by E_Q|p_j|^(2k)≤j^k k! for j=1,2. Multiplying the displayed low-degree polynomials yields ||R||_p≤C p² and ||A||_p≤C p² under both laws. Arbitrary rotations do not affect these five functions.

Let f be the nonzero witness at x. Exact heat evolution gives |E_{𝓡P_t^x} f−E_Q f|≥exp[−(2+2/N)t]/8. Conversely a maximal coupling and Hölder give |E_P f−E_Q f|≤(||f||_{p,P}+||f||_{p,Q})TV(P,Q)^(1−1/p), also for complex f and singular output laws. Put p=max(2,t+1). Upon raising to p/(p−1), the extra exp[−(2+2/N)t/(p−1)] is bounded below by an absolute positive constant, as is p^(−2/(p−1)). This proves the lower of (1). Thus no adversarial scalar rotation or isolated heavy-tailed deterministic source can beat the physical exponent 2.

## 3. Uniform full-density expansion in the bounded exponential-trace class; attaining the finite-N exponent

From `actual_one_step_full_circular_heat_is_trace_ou_at_sharp_exponential_pressure_clock.md` (90863f9a...), for any fixed T>2log a the squared density norm of P_T^x is uniformly bounded in this class. For N large every other nonconstant balanced sector, apart from the five listed above, has c≥5. Indeed its edge size D≥6; for D≥10 use c≥D/2, for 6≤D≤9 use c≥D−D²/N≥5 once N is sufficiently large, and for D<N balanced charge forces D even. D=0 has only the constant when total charge is zero. Consequently for every t≥T,

    L̄_t^x−1= e^(−t) A(x)A(·)+Σ_{σ,τ} e^(−(2+(σ+τ)/N)t) overline(R_{στ}(x))R_{στ}(·)
                 +err,             ||err||₂ ≤ C_T e^(−5t/2).                      (5)

This is uniform in N,x by orthogonality and the high-block norm at T. The fixed span of the five polynomials has L¹ comparable from below to L² uniformly in all large N: its Gram matrix is exactly identity, its L⁴ norm is bounded by a fixed multiple of its coefficient Euclidean norm by stable Haar moments, and interpolation ||g||₂≤||g||₁^(1/3)||g||₄^(2/3) gives the result. Thus the low-field L¹ norm dominates the Euclidean norm of its displayed coefficients. Together with §1, that norm is ≥c[e^(−t)|A(x)|+exp(−(2+2/N)t)]: if |A|≤1/8 use the separate degree-four coefficient, and otherwise e^(−t)|A| already bounds the second term. For t sufficiently large depending only on the envelope, the error is negligible uniformly (e.g. 2+2/N≤2.2). This proves (2). For x_*, all j≥1 have |p_j(x_*)|≤2+(N−2)1_{(N−2)|j}≤C·2^j with an absolute C. Exactly one coefficient in (5) remains, of the fastest finite-N exponent. Haar first two moments/vectors converge to Z₁,√2 Z₂ and their absolute-polynomial expectations converge by finite uniform moments. R_{++} has limiting L² norm one, so its L¹ norm is nonzero. This gives (3), and also the upper in (1) at t large; enlarge C to cover 1≤t≤T with trivial TV≤1. Nothing here rules out a different optimizing constant or varying order-one prefactors. It identifies the sharp universal fastest exponent even when t and N go to infinity on completely unrelated scales.
