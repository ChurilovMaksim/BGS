# Split-independent target lag averages and complete quantum cubic history control

**Companion to e24fca68.** Keep all its actual native assumptions, proportional source clocks m,n, total M=m+n, fixed independent delay length T=floor(cN). Choose a rational target reference fraction λ=p/q in a fixed compact [η,1−η]⊂(0,1), and choose c<η A/4 so both target windows at t1 and d0(M)+t2, d0(M)=floor(λ M), stay disjoint and internal to the period for all independent 0≤t1,t2<T. The scalar two-window retention/relabeling of afbfb375 is valid uniformly in these starts, without fixing target lag near m. Its actual target weight after rerooting is

    B_{M,λ}(W)=1_primitive(W) E_{t1,t2}
          Σ_(a,b<ℓ) h_a(W) h_b(F^{d0(M)+t2−t1+b−a} W)
                            1_same prescribed ball.

In particular it is INDEPENDENT of the source split m at fixed total M. With 6049ff4c's unchanged source join mark A_m(Z) and exact signed functional ℒ_M, for any real clock weights w_{M,m}, the complete retained scalar mixed cubic at fixed M is, up to arbitrary inverse powers under polynomially bounded summation,

    ℒ_M(Σ_m w_{M,m} A_m) overline{ℒ_M(B_{M,λ})}.

The associated two-mark operator is rank one (rather than a sum of differing source and target lag-index pairs). Any convex average over such λ preserves this statement with averaged common B_M. It does NOT identify source and target marks, and it does NOT make the displayed product real by itself.

For the positive quantum entry representation, the target history correction tends to zero under the full balanced proportional cubic normalization uniformly even in rational λ with denominator q≤N^C for any fixed C>0. As in e24fca68, independently averaging both entry delays makes the target

    Tr(W_T U^{d0(M)} W_T U^{M−d0(M)})
      =p_M+Tr(C_T U^{d0(M)} C_T U^{M−d0(M)})+O(Nℓ ε²),

where W_T,C_T,H_T are exactly those of e24fca68, independent of λ,M,m,n and ||C_T||_HS²≤N^-1 log^{o1}N. We show that its quadratic error still vanishes despite the new lag being a nonseparable function of m,n.

## 1. Rational split gives a periodic phase times two independent partial Palm factors

Fix original angular representatives θ_i,θ_j, write δ=θ_j−θ_i∈[-2π,2π], ζ=λ θ_j+(1−λ)θ_i. In the spectral expansion of the negative target trace,

    exp[-i(d0 θ_j+(M−d0)θ_i)]
       =exp(-iM ζ) exp(i δ {λM}).

Here {λM}=(pM mod q)/q. Without loss p,q coprime; otherwise reduce the fraction. Define c_r=exp(i δ r/q) for r=0,...,q−1, periodically extended. Its finite DFT has expansion

    c_r=Σ_(k=0)^(q−1) b_k exp(2π i k r/q),
    Σ_k |b_k|≤C_0 log(2q),                                    (1)

uniformly δ∈[-2π,2π]. For clarity, b_k=q^-1Σ_r exp(i(δ−2π k)r/q), and the geometric sum gives modulus ≤min(1,2/[q |1−exp(i(δ−2πk)/q)|]) with the removable zero denominator bounded by 1. Circular distance of δ/(2π) from integer k modulo q has at most a fixed number of k in each unit annulus; the elementary sine lower bound gives |b_k|≤C/(1+dist) outside the closest unit annulus. Harmonic summation proves (1); q=1 trivial. This includes all edge cases when δ is a multiple of 2π.

Consequently, for the contiguous proportional intervals I,J and same radial q_rad of e24fca68, the normalized balanced history defect is

    N^-3 Σ_(i,j) |(C_T)_ij|²
          Σ_k b_k(δ) M^I(ζ−2π kp/q) M^J(ζ−2π kp/q),

where M^I(x)=Σ_(m∈I) q_rad^m p_m e^-imx, and similarly J. The exact geometric partial-sum bound e24fca68 (13) is uniform for ALL real x, not only eigenangles:

    sup_x |M^I(x)|≤C N(log N+N D_N)=O(N²/log N).

It follows that the absolute value of the entire complex defect is at most

    C log(2q) log^(−2+o(1))N = o(1)                             (2)

when q≤N^C. This is uniform in numerator, denominator, θ-representative choices and source partial intervals. Smooth bounded clock profiles follow by the same double Abel summation as e24fca68. For λ=1/2 specifically the DFT consists just of the parity coefficients (1±exp(iδ/2))/2, so the error is the earlier log^-2+o. No actual spectral spacing assumption is involved.

## 2. Legitimate averaging and precise remaining classical issue

Equation (2) permits averaging over as many as O(N^C) rational reference fractions in the fixed compact interior, with arbitrary positive probability weights; error cannot grow beyond the uniform bound. Thus one may choose the split-independent target distribution over a very broad range of proportional durations, rather than a single m-neighborhood or near-half choice, and still control the complete balanced quantum history correction. For every choice, literal scalar retention is exact as stated above and both primitive-source clocks remain the original clocks. The widened schedule does not assert equality with the old near-m target mark pointwise. It gives a new legitimate representation of the same original signed product.

The decisive unresolved physical object is now the signed projection of the accumulated split-source mark Σ_m w_{M,m} A_m against the single common target mark B_M. The local physical inverse join ratio K_m in A_m, including its actual action phase, is not removed by these delay averages. Norm estimates from 6049ff4c remain positive only; no self-adjointness or orientation cancellation of this rank-one marked operator is claimed. In particular neither J₂ nor full Sine₂ is obtained.
