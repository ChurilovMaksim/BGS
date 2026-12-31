# Unconditional complete signed low-complementary-clock deletion for the finite gauge-free Lévy ratio residual

For every finite deterministic unitary, including the actual literal BGS operator in all odd dimensions, an entire smooth low-clock union can be deleted from the J-weighted two-hole W6 residual with error O(1/L) as the smoothing scale L→infty. No bound on absolute character variation, no native first/second intensity hypothesis and no thermodynamic heat limit is needed. This is a signed finite identity and estimate, not the unweighted native B≤finite statement or J2 evaluation.

## 1. Exact signed union extraction

For fixed 0<a<b let

    W_N(a,b)=N^−2 Σ_{M>n>=1,M−n<N} E_{M,n}
             [exp(−2(bM+an)/N)−exp(−2(aM+bn)/N)]

be the full unmarked ratio residual normalized by N²k_N, as in the two-hole source. Define it by the same absolutely convergent character series for all a,b>0. It is antisymmetric on exchange of a,b and zero on the diagonal. The exact central generator eigenvalue on each E_{M,n} is −4π Mn/[N(M+n)].

For L>0 set q_L(j)=exp(−2Lj/N), and define the symmetric low-clock union weight

    χ_L(M,n)=q_L(M)+q_L(n)−q_L(M)q_L(n)
            =1−(1−q_L(M))(1−q_L(n)).

This lies in [0,1], tends to one as either complementary clock divided by N is much smaller than 1/L, and decays when both are large compared to 1/L. Every term in the complete signed sum satisfies the exact inclusion-exclusion identity:

    J W_N restricted by χ_L
        = J W_N(a+L,b)+J W_N(a,b+L)−J W_N(a+L,b+L).       (1)

Here restriction means literal insertion of χ_L in the signed series, not restriction of an already averaged numerical value. Indeed shifting a or b multiplies the two parts of the wedge by q_L(n),q_L(M) in opposite orders; adding them yields the sum of those multipliers times the original wedge. Shifting both multiplies both wedge terms by their product. The common character generator multiplier commutes with these radial shifts. All series converge absolutely at fixed N and positive radial probes; no uniform character-amplitude bounds are required.

## 2. Two broad single-shift estimates

Write h=b−a,H=b+a, A=e^(−H/N), C=e^(−h/N). For a>b, exchange them and change the sign of W_N. For a<b the exact finite Haar subtraction gives

    J W_N=J Z_N/(N² k_N),
    k_N=(A−C)^2(1−AC)^2/[AC(1−A²)(1−C²)].

The elementary inequality (1−AC)^2≥(1−A²)(1−C²) therefore gives the important **uniform all-N lower bound**

    N² k_N ≥ 4N² sinh²(a/N) ≥4a².                           (2)

Use the marked gauge-free residue representation of the finite J (origin and independent Haar probe are averaged). The marks w_i=|v_i|² are normalized probability weights; put H_v(h)=Σ w_i (1+r λ_i)/(1−r λ_i) at r=e^−h/N, incorporating the common origin in λ_i. Set b_h=Re H_v(h), δ the difference of the two centered complex fields (a rotation of H_v(h)−H_v(H), preserving modulus), b_A=b_H. The normalized positive ratio F_N lies in [0,1]. The exact scalar residue identity and pointwise triangle inequality imply

    |J Z_N| ≤ π E_{origin,v} F_N [ 2|δ|+|δ|²/b_H ].        (3)

The denominator is positive at all finite radii. For every fixed mark v, E_origin b_H=1 by normalization of the circular Poisson kernel.

For each label's analytic Herglotz summand c_h=(1+rλ)/(1−rλ), direct differentiation gives

    |∂_h c_h| / Re c_h = 1/[N sinh(h/N)] ≤ 1/h.

Thus |∂_h H_v|≤b_h/h; integrating the logarithmic derivative of b_h proves b_h≤(H/h)b_H. Integrating the complex derivative between h and H gives |δ|≤(H−h) b_H/h (one may also use the sharper integral of H/t²). If h≥H/2 and H−h=2a with a fixed, (3) yields |J Z_N|≤C a/H uniformly N (E b_H=1). In conjunction with (2),

    |J W_N(a,b)| ≤ C/(a H) if b≥3a.                         (4)

This includes all broad fixed-contrast ratios, without intensity retention. Consequently for L large (depending only on the original a,b), both the first and second terms of (1) are O_{a,b}(1/L), after exchanging arguments as needed.

## 3. Broad double-shift estimate

Now fix the original h=b−a>0 and let H increase arbitrarily. No uniform ratio derivative in h needs to be assumed. The exact per-label difference identity is

    |c_h−c_H|² /
       [(Re c_h)(Re c_H)]
       = 4(r−s)²/[(1−r²)(1−s²)]
       = 4 sinh²((H−h)/(2N))/
                    [sinh(h/N)sinh(H/N)]
       =: β.

The equality is valid on the entire unit circle, as denominators cancel. Weighted Cauchy–Schwarz over the probability vector w then gives

    |δ|² ≤ β b_h b_H.

For all N and H>h>0, β≤(2 tanh(H/(2N)))/sinh(h/N)≤H/h: enlarge the sinh argument in the numerator from (H−h)/(2N) to H/(2N), use the double-angle identity, then tanh x≤x and sinh y≥y. Consequently E|δ|≤sqrt(β) by Cauchy–Schwarz in the common origin and marks, since each E b_t=1. Equation (3) gives |J Z_N|≤π(2sqrt(β)+β)≤3π H/h using H/h≥1. For the double shift (a+L,b+L), h is unchanged and H=a+b+2L, while (2) gives N²k_N≥4(a+L)². Hence

    |J W_N(a+L,b+L)| ≤ 3π(a+b+2L)/[4h(a+L)²]
                     = O_{a,b}(1/L),                    (5)

uniform in every starting spectrum and all N. Combining (1),(4),(5) proves the announced exact estimate

    | N^−2 Σ_{M>n>=1,M−n<N}
        [−4π Mn/(N(M+n))] E_{M,n}
        [exp(−2(bM+an)/N)−exp(−2(aM+bn)/N)] χ_L(M,n) |
           ≤ C_{a,b}/L.                                 (6)

The high-pass complement (1−q_L(M))(1−q_L(n)) therefore replaces the unit multiplier in the complete signed J equation with uniform error O(1/L). This is an actual all-spectrum cancellation estimate for the entire signed low-clock union, not the inequality obtained by taking absolute values of its individual Weyl character terms.

## 4. Native relevance and limitation

In particular (6) applies without change to the original literal physical U_N and its exact W6/positive-ratio two-hole character residual. It removes the complete smooth low-complementary-clock seam from the J-stationarity condition, including both one-low and two-low clocks, and works even for nonnative rare-cluster arrays losing intensity. It is not a bound for unweighted form-factor B: the latter is a different nonnegative pair statistic and can be large on such arbitrary spectra. Nor does (6) permit replacing χ_L by a hard support cut, since the total absolute character variation can be large. The central signed sum with both clocks genuinely microscopic remains unknown. No substitution of spectra by a pulse or ensemble has been made.
