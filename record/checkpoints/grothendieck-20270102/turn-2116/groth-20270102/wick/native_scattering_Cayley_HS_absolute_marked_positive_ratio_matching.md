# Actual boundary scattering Cayley HS matching, absolute marked fields and positive radial ratios

This strengthens root d3c78c12 and cross c93f (narrow scalar feedback) from weak compact point tests to genuine normalized positive radial determinant ratios and full absolute Herglotz trace/marked fields. It is an actual same-origin comparison, not a phase-averaged independently resampled spectrum. The effective aperture hypotheses are those verified for the maintained broad inverse-iterlog class in c93f: a=tr_N H0=log^-o(1)N, r=aN; for scalar feedback |χ|≤b_N=L_N/r, L_N→∞ slowly, Hχ/a−I has actual T-average normalized HS norm η'_N with T=O(log N), η'_N/a→0, uniformly χ. Also b_N/a→0, as follows there by choosing L_N slowly. We use same-center fixed positive radial probe heights; multiple centers require the joint shift transport and are not assumed here.

## 1. Exact congruence and upgraded HS spectral matching

For z=e^-iΘ and Sχ=e^(iχ)S(z), let X=(-i/N)(I+zUχ)(I−zUχ)^−1 and Y=(-i/r)(I+Sχ)(I−Sχ)^−1. By exact scalar feedback Cayley identity c93f,

    Y = W X W* + Jχ/r,       W=Eχ/sqrt(a),   W*W=Hχ/a,
    ||Jχ||op≤C|χ|.

All matrices are self-adjoint almost surely, excluding the finitely many closed crossing poles; the additive Jχ is the actual Hermitian correction from that formula, not set to zero. The effective aperture op norm is bounded uniformly in χ. Choose a deterministic R_N→∞ with a²R_N→∞, R_N(η'_N)²→0 and R_N T/N→0. This is possible under the actual inverse-log QE margin η'/a→0 and a=log^-o(1). Split X at the closed angular window |θ_i(Uχ)−Θ|≤R_N/N. By exact uniform-origin intensity and the elementary cot bound,

    E_Θ ||X_far||HS² ≤ C/R_N,
    E_Θ ||W X_far W*||HS² ≤ C/(a² R_N)=o(1).                 (1)

For any fixed ε>0, the event of a closed eigenangle at distance <ε/N from Θ has probability O(ε), independent of multiplicities. On its complement the full ||X||HS² expectation with this exclusion is bounded by the truncated cot integral C/ε. Hence ||X||HS is tight in probability, uniformly χ; no second moment of local counts is assumed. The actual short-time QE compression estimate C_R=Π_R Hχ Π_R/a gives E||C_R−Π_R||HS²≤C R (η')²=o(1). On its good event, polar WΠ_R=J C_R^1/2 for an isometry J, extend J to a unitary of the full N-space. Then

    ||W X_near W*−J X_near J*||HS
       ≤C ||C_R−Π_R||op ||X_near||HS=o_P(1).

The additive correction contributes ||Jχ/r||HS≤C b_N/(a sqrt N)=o(1). Together with (1), ||Y−JXJ*||HS=o_P(1) uniformly χ. On the bad polar event use an arbitrary unitary; its probability tends to zero. Hoffman–Wielandt for self-adjoint matrices gives sorted Cayley eigenvalue lists t_i (closed) and s_i (boundary) with

    Σ_i |s_i−t_i|²=o_P(1),   ||(s_i)||_2+||(t_i)||_2=O_P(1).   (2)

This is strictly stronger than op-list matching; far tails paid by true common-origin intensity, not discarded at the level of compact point tests. It uses stronger growing R than d3 and the maintained native relative QE margin. It would not follow from a mere op-closeness with no trace or HS control.

## 2. Absolute trace linear gauge: actual small diagonal signed cot measure

The trace of the Cayley difference has exact expression

    Tr(Y−X)=Tr[(Hχ/a−I) X]+Tr(Jχ)/r.

The additive trace is O(b_N/a)=o(1). In the closed Uχ eigenbasis let d_i=(Hχ/a−I)_ii. Its diagonal is unchanged by the verified Uχ time average, so N^-1 Σ|d_i|≤η'_N. The trace on the right is exactly N^-1 Σ d_i cot((θ_i−Θ)/2), a signed finite spectral measure cot convolution of total variation ≤η'_N. Use the elementary finite-radius signed positive-Jordan-part Herglotz weak estimate proved in a8c70058 §2 (also BGS root_truncated_static_kernel_tail_control): it is dimension-free uniform over disk radius and all spectral measures with that total variation. For each fixed finite N it passes to the boundary cot kernel at every origin off the finitely many poles, by Fatou in the tail bound (or first use a smaller fixed threshold). Hence Prob(|Tr[(Hχ/a−I)X]|>u)≤C η'_N/u uniformly χ, no absolute integral bound claimed. No zero total mass assumption is necessary for the imaginary cot kernel. Consequently

    Tr(Y−X)=o_P(1).                                         (3)

This is the separate linear gauge term that would be missed by ℓ² matching alone; the full absolute trace cannot be recovered just by taking traces of op- or HS-closeness.

## 3. Exact spectral functions: absolute Herglotz and positive radial ratios

For dimension scale d (d=N closed, d=r boundary), write t=cot(θ/2)/d. At fixed height h>0, w=e^-h/d, the ordinary scalar H=(1+w e^(iθ))/(1−w e^(iθ)) divided by d is exactly

    Φ_(h,d)(t)=(t−i β_d)/(α_d t−i),
    α_d=d tanh(h/(2d)), β_d=d^-1 tanh(h/(2d)).

Thus uniformly all real t and fixed h compact positive,

    Φ_(h,d)(t)=Φ_h(t)+O(d^-2),  Φ_h(t)=t/((h/2)t−i).

This follows from α_d=h/2+O(d^-2), β_d=O(d^-2), and denominators bounded below by 1. The error summed over N eigenvalues is o(1) since N/r²→0. The nonlinear remainder Φ_h(t)−it is smooth with derivative bounded by C|t| globally (its numerator after subtraction is −i(h/2)t² over the same denominator). Consequently (2) and Cauchy prove

    Σ_i |(Φ_h(s_i)−is_i)−(Φ_h(t_i)−it_i)|=o_P(1),
    Σ_i |Φ_(h,r)(s_i)−Φ_(h,N)(t_i)|²=o_P(1).

The second follows also directly from the globally Lipschitz Φ_h. Using (3) for the linear trace part gives the full ABSOLUTE trace agreement

    Σ_i Φ_(h,r)(s_i)−Σ_i Φ_(h,N)(t_i)=o_P(1).                 (4)

Equivalently Tr H_h(Sχ)/r and Tr H_h(zUχ)/N agree, including absolute imaginary gauge. This is uniform in χ as before and valid jointly for every finite same-center list of heights.

For a fixed pair 0<h<H, the exact normalized radial positive determinant ratio at scale d has one-eigenvalue factor

    exp(-(H−h)/d) |1−exp(−h/d)e^(iθ)|² / |1−exp(−H/d)e^(iθ)|²
      = [cosh(h/d)−cosθ]/[cosh(H/d)−cosθ]
      = [(cosh(h/d)+1)/(cosh(H/d)+1)] [1+α_(h,d)^2 t²]/[1+α_(H,d)^2 t²].

Each factor is in [0,1]. Product over the N eigenvalues uses precisely exp(−N(H−h)/d), important when d=r rather than N. The constant ratio's total log is O(N/d²)=o(1). The log of the variable ratio has derivative bounded by C|t|, uniformly d at fixed heights. Changing α_(h,d) to h/2 costs O(d^-2) uniformly per term (denominators positive, ratio of coefficients bounded). Thus (2) and Cauchy prove that the two full normalized positive radial ratio products, including any fixed number of same-center pairs, differ by o_P(1). Call them F0^S and F0^U; they are both in [0,1]. This controls the full noncompact positive product without any added spectral pair UI; note the exact normalization exp(−N d_h/r) cancels inactive large-angle eigenvalues. Combined with (4), F0 and the unmarked absolute Herglotz traces agree jointly.

## 4. Haar port absolute boundary mark comparison at effective scale

Condition on Θ,χ and use a common normalized standard complex Gaussian coordinate vector in the two matched ordered Cayley eigenbases. This produces external port y Haar in the original N-dimensional scattering channel space and closed port v Haar in the original N-dimensional physical space; both marginal distributions are Haar conditionally on every Θ,χ, even with multiple eigenvalues. Their paired marks satisfy

    (1/a) y*H_h(Sχ)y − v*H_h(zUχ)v
       = N Σ_i w_i [Φ_(h,r)(s_i)−Φ_(h,N)(t_i)],

where w_i=|g_i|²/||g||². Its conditional mean is the trace difference (4), and its centered variance is

    (N/(N+1)) Σ_i |d_i'|² − |Σ_i d_i'|²/(N+1) ≤ Σ_i |d_i'|²,

with d_i'=Φ_(h,r)(s_i)−Φ_(h,N)(t_i), by exact Haar normalized fourth moment. This tends to zero in probability by §3; conditional Chebyshev and truncating its random variance at any fixed small bound give joint convergence in probability of the full absolute boundary marked fields to the corresponding closed marked fields. Thus F0 and any bounded continuous test of these fields (with any original bounded multiplier) match, whenever tightness of the reference fields is used; here absolute closed marked Herglotz fields are tight by the exact positive probability measure weak-type bound for every fixed normalized port. The external mark has effective scale 1/a but still N channels, not a fictitious rank-r Haar vector. This is essential to the exact generator normalization.

Scope: actual same-center narrow boundary level ensemble (uniform χ), actual positive ratio and absolute field equivalence; no output stationarity, no pair U-statistic moment convergence, no replacement of the physical scattering phase by an independent random feedback ensemble. The next optical generator companion uses this strong comparison and separately controlled weighted production tails.
