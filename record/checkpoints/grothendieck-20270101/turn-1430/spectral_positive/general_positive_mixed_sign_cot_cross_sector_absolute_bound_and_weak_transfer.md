# Complete mixed-sign cot contractions form a positive sector: absolute band control and weak-law transfer

**General exact refinement and actual native allocation of sign compensation.** Use the exact all-mixed cot logarithmic/Beta kernel from `general_all_mixed_cot_log_kernel_positive_Beta_resummation_and_absolute_cross_cap.md`. Its genuinely mixed-sign Haar permutations (a cycle containing both positive and negative insertion labels) form a separate coefficientwise NONNEGATIVE completed sector, not an arbitrary signed remainder. We give an exact sum-of-squares formula, and its radial Laplace transform is a bounded continuous functional of any common-origin weak point law, even losing intensity or containing vacuum. This sector has an absolute microscopic band cap uniform in N; it cannot provide negative compensation for the superlinear positive selected sign-preserving actual native source library. In fact the completed sign-preserving sector itself has the uniform O(1) band cap from the prior quadratic Poisson jump identity, so that compensation must occur within its OTHER geometric source families. The unit-sine reference mixed spectral measure is explicit; conditional on the independent first-mark renewal mixture classification one positive scalar band lower comparison would eliminate vacuum. No such actual native lower evaluation is proved.

## 1. Exact sign-preserving/mixed split of the shared Beta product

Use the previous source's notation q_i(z)=z a_i/(1−z a_i), qbar_i(ζ)=ζ bar a_i/(1−ζ bar a_i), Haar cot-cross kernel

    Q_m = (4πm²/N)[z^m ζ^m] ∫_0^1 (1−u)^N/u²
            [∏(1+u(q_i+qbar_i))^−1 −1+uΣ(q_i+qbar_i)]du,

for m≥1. Its cycle-index expansion in h_n(q+qbar) contains every Haar permutation. A permutation's cycles are sign-preserving iff each factor is drawn exclusively from the q or qbar list. Its subseries is therefore exactly

    P_sp(u;z,ζ)=∏_i (1+u q_i)^−1 (1+u qbar_i)^−1
               = A_u(z) Atilde_u(ζ),
    A_u(z)=P_U(z)/P_U((1−u)z),   P_U(z)=det(I−zU).        (1)

The pure degree-zero and degree-one subtraction terms are identical and do not affect a positive neutral coefficient. Hence the completed sign-preserving cot-cross contribution is itself coefficientwise nonnegative:

    Q_m^sp = (4πm²/N) ∫_0^1 (1−u)^N |[z^m]A_u(z)|² du/u² ≥0.       (2)

Their complementation is EXACT in actual Haar cycle types, not an independent-mark substitute for the original shared normalized Dirichlet moment. Indeed the denominator (N)_(j+l) used in the original shared Beta transform remains unchanged for this sign-preserving restriction. The numerator factorization follows only from forbidding each individual cycle to use both signs.

For the genuinely mixed sector use the elementary factorization

    ∏(1+u(q_i+qbar_i))^−1
       = P_sp(u;z,ζ) ∏(1−g_i(z) gtilde_i(ζ))^−1,
    g_i(z)=u z a_i/[1−(1−u) z a_i].                       (3)

Since |g_i(z)|≤u|z|/[1−(1−u)|z|]<1 for |z|<1 and 0<u≤1, expansion converges on compact subdisks. Multiplying the geometric series and subtracting the empty multiindex gives

    Q_m^mix:=Q_m−Q_m^sp
      = (4πm²/N) ∫_0^1 (1−u)^N/u²
          Σ_(α∈N^N,1≤|α|≤m) |[z^m] A_u(z)∏_i g_i(z)^{α_i}|² du ≥0.      (4)

The sum is finite at a fixed coefficient because every g_i has zero constant term. This is a genuine completed positive sector carrying at least one mixed cycle; it allows cancellations between its internal physical orbit terms but not negativity of the final coefficient. It is exact for every N, arbitrary repeated old roots, and one shared Haar mark. U's original eigenangles are unchanged. In particular 0≤Q^mix_m,Q^sp_m≤Q_m coefficientwise. The product identity (3) and its positive norm square are stronger than merely positivity of the radial angular average.

## 2. Absolute cap and exact radial transform of the mixed contribution

At r=e^(−s/N), s>0, ζ=bar z, put P_i=(1−r²)/|1−z a_i|² and c_r=r²/(1−r²). Then q_i+qbar_i=P_i−1 and |q_i|²=c_r P_i, exact. Thus

    (1−u)^N P_all=∏[1+u P_i/(1−u)]^−1,
    (1−u)^N P_sp=∏[1+u(1+u c_r) P_i/(1−u)]^−1.         (5)

After neutral integration in θ and substitution u=t/(N+t), (4) gives the exact radial positive measure transform

    Σ_{m≥1} r^(2m) Q_m^mix/m²
       = 4π∫_0∞ [L_N(s,t)−L_N(s,t(1+t c_r/(N+t)))]dt/t²,       (6)
    L_N(s,t)=E_{θ,E} exp(−t Rhat_N(s)),  Rhat_N=N^−1Σ_i E_i P_i,

with independent mean-one exponentials E_i and one common θ. The mean E Rhat_N=1 exactly. This is a deterministic old positive reciprocal Poisson product, not an assumption of independent positions. The integrand is nonnegative. Moreover c_r/N≤1/(2s), hence the shift of t in its second argument is at most t²/(2s). For 0<t≤1, the Laplace difference is bounded by the shift times E Rhat_N, i.e. t²/(2s); for t≥1 it is at most one. Therefore

    Σ_{m≥1} e^(−2sm/N) Q_m^mix/m² ≤4π[1+1/(2s)]          (7)

uniformly all deterministic arrays and dimensions. By coefficientwise positivity (4), for every bounded nonnegative compact-band W on [a,b]⊂(0,∞),

    Σ_m W(m/N) |Q_m−Q_m^sp|/N² = Σ_m W(m/N)Q_m^mix/N² ≤ C_(s,W).  (8)

This controls the actual complete mixed-sign contractions in absolute value, not just relative to any large chart family.

For clarity the FULL positive cross Q_m also has an existing stronger absolute compact-band cap than the logarithmic radial-energy bound of the preceding source: `gauge_free_levy_raw_low_band_slope_conservation.md` Eq. (3), which is equivalent to the following short exact verification. Put R_v(h)=Re H_v(e^(−h/N+iθ)), R_X(h)=unmarked Poisson density. With ΔR=R_{V_φ}(h)−R_U(h), differentiating the determinant-lemma log update in the positive radial height h gives the exact cot square integral (use a different real cot variable c to avoid collision of names)

    ∫_(c∈R) (ΔR)² dc = 2π |∂_h H_v|²/Re H_v.

This follows by translating c by the imaginary field and integrating the squared real rational increment (or from the gauge-free generator source). The elementary per-label bound |∂_h H_i|/Re H_i=1/[N sinh(h/N)]≤1/h gives |∂_h H_v|≤Re H_v/h. Average over the common root (mean Re H_v=1 for every aperture) and Haar marks. Exact root Parseval of ΔR gives

    (2/N²) Σ_{m≥1} e^(−2h m/N) Q_m ≤2π/h².                (9)

Thus the full cross and its two completed nonnegative sectors obey an O(1) absolute compact-band cap without any old spectrum hypothesis. Our new result is the coefficientwise positive split and the bounded Laplace functional (6), not novelty of the previously known full cap (9). The independent derivation (7) also bounds a radial weight using 1/m² all the way to low frequency; (9) by itself does not directly give that same low-clock statement.

## 3. Weak-law continuity of the entire mixed-sign spectral measure

Let old common-origin closed arrays converge vaguely weakly to a stationary point law P of finite mean intensity ≤1. For each fixed microscopically positive height s, the iid exponential-marked Poisson field Rhat_N(s) converges in law to the same marked line field R_P(s): conditional finite-label independence is literal, local kernel convergence follows the usual unfolded cot/Poisson formula, and far angular tails have uniformly O(1/R) mean using exact root first intensity and mean-one marks. No absolute imaginary Hilbert field, count UI or preserved first intensity is assumed. The real Poisson scale is the same as the standard unfolded convention c_s(x)=2s/(s²+4π² x²), with root in turns of circumference N.

Write L_P(s,t)=E exp(−t R_P(s)). Since c_r/N→1/(2s), dominated convergence in (6) (the bound t²/(2s) near zero and 1 away is uniform) gives

    Σ_m e^(−2s m/N) Q_m^mix/m² →
       4π∫_0∞ [L_P(s,t)−L_P(s,t+t²/(2s))]dt/t².          (10)

For varying second Laplace argument use convergence at fixed t and uniform Lipschitz bound in Laplace parameter from E Rhat_N=1 (or compact continuity). Let ν_N^mix=Σ_{m≥1}(Q_m^mix/m²)δ_(m/N), a nonnegative measure on [0,∞). The bounds (7) give local compact mass bounds and uniform exponential tails after weighting by any fixed e^(-s t); diagonal vague compactness and (10) identify every subsequential Laplace transform. Laplace uniqueness for such positive measures follows by weighting at a fixed positive exponent, then polynomial density in e^(-t) on the compact interval [0,1] for the pushforward finite measure; tails at infinity of the weighted measures are uniformly negligible. Thus ν_N^mix converges vaguely to one measure ν_P^mix determined by (10), and for every fixed continuous compact band W,

    Σ_m W(m/N)Q_m^mix/N² → ∫ t² W(t) dν_P^mix(t).       (11)

If P is the entire vacuum then R_P=0, L_P=1 and ν_P^mix=0, so ALL such mixed band contributions vanish. More generally the law-dependence in (10) is linear, hence a mixture of stationary point laws gives the corresponding mixture of ν measures. This transfers one genuine bounded positive joined-contraction observable from the weak law without any local square-count UI (and in contrast to the full unbounded pair statistic).

## 4. Explicit unit-Sine₂ reference

We can compute the reference by the genuine finite CUE calibration and the same weak continuity, with no external new ensemble approximation. For Haar U the expectation of the full cot generator of |p_m|² is zero by Haar invariance under each conjugation-invariant phase reflection; exact Haar Schur orthogonality gives E|p_m|²=min(m,N). Thus E Q_m=4π m min(m,N)/N. For the sign-preserving quotient (1), put ρ=1−u. Its ordinary complete-hook generating series at fixed m gives

    [z^m]P_U(z)/P_U(ρ z)
       = (ρ−1) Σ_{j=0}^{min(m−1,N−1)} (−1)^j ρ^(m−1−j) s_(m−j,1^j)(U).

This is the classical single virtual-variable hook expansion (or multiply the elementary and homogeneous generating functions and apply the hook Jacobi–Trudi telescoping as in the maintained TRACE all-probe finite Schur projector). Haar orthogonality of distinct hooks makes its expected square exactly u² Σ_j ρ^(2(m−1−j)). Substitute in (2), integrate each scalar power, and obtain

    E Q_m^sp = (4π m²/N) Σ_{j=0}^{min(m−1,N−1)} 1/[N+2(m−j)−1].     (12)

Subtract from the full expectation. A Riemann sum in j/N at m/N=t>0 gives the limiting mixed spectral measure

    dν_Sine^mix(t)=4π[ min(t,1)/t
                      − (1/2)log((1+2t)/(1+2(t−min(t,1))))] dt.    (13)

The bracket is strictly positive for every t>0: the log term equals ∫_0^{min(t,1)} [1+2(t−u)]^−1 du < min(t,1)/t when t≤1; when t≥1 it is at most 1/(2t−1) and the strict bound <1/t follows for t>1 (at t=1 it is strict directly). Thus a nonnegative nonzero compact band W gives a strictly positive reference integral. Finite Haar result passes to the sine limit by (10) since empirical CUE rooted weak convergence is classical prior; no actual native weak law is asserted. If needed, domination of expectations in random CUE follows from the uniform bounds (7),(9).

If the independent first-mark renewal theorem has already classified old subsequences as p δ_empty+(1−p)Sine₂, (11) gives exact mixed band asymptotic (1−p) times the unit-sine positive reference (13). A single actual lower inequality ≥ that reference would exclude the empty component. This is a bounded scalar observable of the ALL mixed Haar cycles, not a phase-dependent determinant ratio or an unbounded pair test. Its native value is still open; the criterion cannot replace the mixture classification.

## 5. Stronger unconditional physical signed allocation of the selected superlinear class

The actual selected chart class A_m of `native_all_order_cot_generator_selected_sign_preserving_hook_resummation.md` belongs to the genuine sign-preserving coefficient Q_m^sp/N², not to Q^mix. It is positive with A_m≥exp(c R^(2−2γ))/R^C uniformly on the fixed canonical band. Let B_m^sp be only the complementary sign-preserving physical coefficient sum, retaining the exact same primitive/Haar expansion convention. By (2),(9),

    Σ_m w(m/N)|A_m+B_m^sp| = Σ_m w(m/N) Q_m^sp/N² ≤ C,
    Σ_m w(m/N) B_m^sp = −Σ_m w(m/N) A_m+O(1).            (14)

Thus exact cancellation at an **absolute O(1) residual scale** in the whole canonical cross band is unconditionally required of the remaining SIGN-PRESERVING libraries alone. Further the complete genuinely mixed contribution in that band is nonnegative and O(1) by (8),(9), so it cannot be the source of the compensating superlinear negative mass, even in aggregate. This is a more specific actual signed allocation than the full-cross complement: the negative compensation belongs entirely to other physical source families within the same-sign Haar contractions. On any fixed interior t interval with w bounded below, at most O(1) individual clocks have Q_m^sp/N²>1, hence at all the other clocks B_m^sp=−A_m+O(1). This sharper absolute residual uses the prior full jump bound (9) plus our new exact decomposition and actual selected sign mechanism, not the weaker O(log N) log-energy radial cap.

The selected positive sum itself is superlinear; (14) does not identify a particular remaining geometric negative subfamily, nor evaluate its complete signed result. The MIXED sector is now controlled absolutely and has the explicit weak-law transfer (11), but the sign-preserving completed sector (2), the linear generator term (which contains the actual old trace energy), and the native scalar mixed lower detector remain unevaluated. No actual literal BGS or full phase-flatness is claimed.

## 6. Stronger density-mixture pin by strict concavity (arbitrary Sine intensities)

The preceding detector is stronger than the Sine/vacuum special case. For a scaled unit-sine process of intensity λ>0, spatial scaling gives R_λ(s)=λ R_1(λs) with the same iid exponential mark law. Substitute into (10) and change t→λt. The mixed spectral measure is therefore λ times the pushforward of ν_Sine^mix by frequency dilation t→λ t. Its density at frequency t is f_1(t/λ), where f_1 is the density (13). At λ=0 the process is vacuum and the measure is zero. This scaling is intrinsic to the limiting positive kernel and does not change the original physical operator.

For fixed t>0 put g_t(λ)=f_1(t/λ)/(4π) for λ>0, g_t(0)=0. Its two exact formulas are

    λ≤t: g_t(λ)=λ/t−(1/2)log[(2t+λ)/(2t−λ)],
    λ≥t: g_t(λ)=1−(1/2)log(1+2t/λ).

In the first interval g_t'=1/t−2t/(4t²−λ²)>0 and g_t''=−4tλ/(4t²−λ²)²<0 for λ>0. In the second, g_t'=t/[λ(λ+2t)]>0 and g_t''=−2t(λ+t)/[λ²(λ+2t)²]<0. Values and first derivatives coincide at λ=t. Hence g_t is strictly increasing and strictly concave on [0,∞), continuous at zero. For any mixture of scaled sine laws of invariant intensity Λ≥0 with EΛ≤1, Jensen gives

    E g_t(Λ)≤g_t(EΛ)≤g_t(1),

with equality at any t>0 only if Λ=1 almost surely. Therefore for every nonzero continuous nonnegative compact-band W on (0,∞), the mixed band expectation is at most the unit-sine reference and equals it only for deterministic unit density. A single actual lower liminf comparison to that reference would pin the density of ANY independently established Sine-intensity mixture, not only Sine/vacuum. This is a deduction from exact weak continuity and reference convexity, not a proof of the required native mixed-band lower comparison. It is not inferred from the existing shot-noise or early-clock constraints (a vacuum clustered clock would violate that lower comparison while satisfying such coarse tests).
