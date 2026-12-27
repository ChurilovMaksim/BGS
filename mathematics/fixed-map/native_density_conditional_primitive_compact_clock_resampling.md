# Mesoscopic density removes the low and high clocks of the actual primitive Gibbs reference

**Registry:** BGS-TRACE-1581.


**Status.** Conditional on the fixed-then-large-window relative L1 density condition (D) for the actual literal fixed map, this is a quantitative compact-clock reduction of the complete bounded circular Gibbs residual. No independent phases, orbit replacement, energy/variance bound, or evaluation of the remaining middle-clock residual is asserted. Inputs: TRACE-1128 (corrected determinant and radius/angle matching), TRACE-1134 (primitive factorial identity), TRACE-1571 (reference beta-two DPP Lipschitz response and weak Herglotz tail), TRACE-1572 (actual primitive purification), and the relative density condition (D) in the stationary DLR density criterion. The new estimate suppresses the entire infrared sector by a *weak harmonic* bound, not an absolute trace sum; and suppresses arbitrarily long clocks by a smooth finite-band kernel estimate independent of N.

## 1. Statement

For the physical root configurations X_N at the fixed pin, let Y_N be the projected corrected angles of TRACE-1128, lambda_j(B_N)=rho_j exp(2pi i x_j/N). They satisfy matched mean displacement d_N=O(1/log N), |log rho_j|<=C/N². Let

    eps_N(R) = E_s |#(X_N cap [s-R/2,s+R/2])/R - 1|,
    lim_{R->infty} limsup_{N->infty} eps_N(R)=0.              (D)

Intervals are taken on the circle when R<N. This is precisely the relative density condition of the weaker beta-two DLR criterion; it is not asserted here. Fix a bounded nondegenerate I and a nonnegative Lipschitz compact Laplace mark phi. Denote the actual bounded circular resampling residual by R_N. Let a>0, b>a, 0<delta<M/2; use a fixed smooth even cutoff chi on R with 0<=chi<=1, chi=1 on [-1,1], chi=0 outside [-2,2]. Define

    h(t)=(1-chi(t/delta))chi(t/M),
    g(t)=h(t)(e^{-a t}-e^{-b t}),      t>=0,
    r_a=e^{-a/N}.

At origin s, J_s is the set of corrected projected labels inside I. Define a finite-clock Gibbs reference on the same corrected count fibre, with its usual squared circular interior Vandermonde, and the one-particle factor

    W_{N,a,b,delta,M}(s,y)=
      exp[-2 Re sum_{delta N<m<2 M N} g(m/N) p_m^lead e(-m(s+y)/N)/m]
      / prod_{j in J_s}|1-r_a e(-(s+y)/N) lambda_j(B_N)|²,     (1)

where p_m^lead is exactly the original once-primitive leading halfdensity sum of TRACE-1572 §7 and e(v)=exp(2pi i v). No imprimitive, repeated, or modified orbit is inserted. Denote its bounded corrected residual by R_N^{band} (same original and replacement Laplace tests on Y_N as in TRACE-1572).

**Theorem.** For a,b,R,delta,M fixed with a small, b>=1, R>=1, b delta<=1, M>=1, and N large enough (limits are N first),

    |R_N-R_N^{band}| <= C_I,phi[(log N)^(-1/2)+a^(2/3)
         + eps_N(R)(1+log_+(1/eps_N(R))) + (R+|I|+1)/b
         + b delta + C_{a,b} exp(-a M/4)] + o_{a,b,R,delta,M}(1). (2)

Interpret eps log at eps=0 as zero. Constants outside C_{a,b} are independent of N,a,b,R,delta,M with the stated ranges; the displayed little-o includes the actual projected-angle/radius and analytic-factor errors and is taken only after all parameters are fixed. In particular under (D), for each tolerance choose first a small, then R large, then b large relative to R, then delta small relative to 1/b, then M large. The actual residual is approximated arbitrarily well in the limsup by **only primitive clocks in a compact Heisenberg band** [delta N,2 M N]. The exact inside-zero denominator of (1) is kept. No estimate of its inverse near a collision is needed for this bounded-kernel transfer.

This statement is about the original physical residual, not an approximation of an absolute primitive sum. It does not show vanishing of the band residual at any of these parameters, nor establish (D) on the pin.

## 2. Broad Poisson force: the infrared jump handled by weak-(1,1)

For unfolded x in the circle of length N, denote d_N(x,0) its shortest modulus. Let

    K_{N,b}(x)=(pi/N) Im [(1+e^{-b/N}e(x/N))/(1-e^{-b/N}e(x/N))]
       =(pi/N) sin(2pi x/N)/[cosh(b/N)-cos(2pi x/N)].         (3)

This odd real force has zero integral. For b<=N and x in [-N/2,N/2], elementary bounds on its exact derivative give

    |K'_{N,b}(x)|<=C/(b²+x²),    ||K'_{N,b}||_1<=C/b,
    |partial_b K_{N,b}(x)|<=C b |x|/(b²+x²)^2,
    ||partial_b K_{N,b}||_1<=C/b.                             (4)

Indeed cosh(b/N)-cos(2pi x/N) is comparable to (b²+x²)/N², |sin(2pi x/N)|<=C|x|/N, and sinh(b/N)<=Cb/N. Differentiate (3) and bound each term separately. L1 norms hereafter integrate in unfolded x with ordinary Lebesgue measure, not normalized Haar.

Apply (3) to any N-label counting measure mu (multiplicities allowed). Let b_R be the periodic box of mass one and width R, h_R=mu*b_R-1, and e_R=(1/N)||h_R||_1. With uniform common origin and ordinary convolution, by (4),

    E_s |K_{N,b}*mu(s) - K_{N,b}*h_R(s)|
      <= ||K_{N,b}-K_{N,b}*b_R||_1 <= C R/b.                 (5)

The constant background cancels by oddness. The signed measure h_R(x)dx is of total variation N e_R. The positive harmonic argument of TRACE-1571 §2 (applied at the inner radius exp(-b/N), not a boundary PV) gives for every t>0,

    Pr_s (|K_{N,b}*h_R(s)|>t)<= C e_R/t.                     (6)

The factor pi/N in (3) precisely converts the weak-tail mass N e_R to e_R. Integrating min(1,C e_R/t) over t in [0,1] gives

    E_s min(1,|K_{N,b}*h_R|)<=C e_R(1+log_+(1/e_R)).

For a fixed reference y0 in I, stationarity gives the same estimate at s+y0. The expected sup variation on I of K_{N,b}*mu about s+y0 is at most

    E_s int_I |K'_{N,b}*mu(s+y)|dy <= |I| ||K'_{N,b}||_1 <= C_I/b.

Use min(1,A+B)<=min(1,A)+B in this last inequality and (5). It follows that

    E_s min(1,sup_{y in I}|(K_{N,b}*mu)(s+y)|)
        <= C_I[e_R(1+log_+(1/e_R))+(R+|I|)/b].              (7)

There is no uniform square-count assumption. This is the requisite low-clock *force* estimate: a direct absolute Fourier convolution with an even cutoff equal to one at t=0 would fail because the odd cotangent multiplier has a jump at zero and a logarithmic L1 loss. The weak harmonic step avoids that loss.

For corrected projected angles Y_N, e_R<=eps_N(R)+2d_N/R by integrated boundary crossing for each shortest matching path (the symmetric difference of a translated interval and its shift of length |Delta| has measure at most 2|Delta|). Corrected radii merely change b to b_j=b-N log rho_j in each individual kernel. For fixed b and large N these are positive and comparable to b. By (4), their mean absolute force difference at s+y0 is at most C N max|log rho_j|/b=O(1/(Nb)), and the expected supremum of additional variation on I is at most C_I/b by the individual derivative bounds for b_j and b. Thus (7) holds also for the corrected eigenvalue force at the broad radius, with the right side evaluated at eps_N(R), the same O_I(1/b) term, and an o(1) from d_N. Signs of the force depend on reflected angle convention only.

The analytic identity of TRACE-1128 is log Z_N(z)=log det(I-zB_N)+L_N(z), with normalized analytic derivative O(N^{-kappa}) on a fixed disk R0>1. Consequently the broad force computed from the full corrected trace series differs from the above by O(N^{-kappa}) uniformly. Removing all repeats and stable denominator tails changes the broad force by O(log N/N), from TRACE-1572 §7, since the local derivative cancels 1/m and the absolute sum of those signed coefficients is O(log N). So (7) is valid for the actual once-primitive broad force at r_b. This is an evaluated weak nonlinear-kernel effect of the complete infrared excision, not a phase-independence assertion.

## 3. Smooth cutoff of the remaining force: discrete L1 estimate

For g a continuous function on R in W^{2,1}(R) vanishing at infinity together with its first derivative (the cases below are piecewise smooth), define the period-N sum

    T_{N,g}(x)=N^{-1} sum_{m in Z} g(m/N)e(m x/N).

Cell integration bounds ||T||_infty by A=||g||_1+N^{-1}||g'||_1. Also twice summation by parts gives

    |1-e(x/N)|² |T_{N,g}(x)| <= N^{-1}sum_m |Delta² g(m/N)|
                                  <= N^{-2}||g''||_1.

For the last inequality write each second difference as the integral of g'' against the triangular kernel of height 1/N and width 2/N; the sum of translates of those triangles is exactly 1/N. The series converges absolutely by the cell bound and vanishing tails justify summation by parts. Since |1-e(x/N)|>=4|x|/N on the shortest representative, we obtain

    |T_{N,g}(x)| <= C min(A,||g''||_1/|x|²),
    ||T_{N,g}||_1 <= C sqrt(A ||g''||_1).                      (8)

The same bound for its unfolded derivative uses g_1(t)=2pi i t g(t). The bound is uniform in N and is valid for all the functions below, including their weak second derivatives at zero.

At fixed 0<a<b let D(t)=e^{-at}-e^{-bt}, t>=0, so D(0)=0. For a corrected eigenradius write lambda=N log rho_j=O(1/N). The real force corresponding to a scalar Fourier multiplier f(t), t>=0, is, up to fixed scalar/sign, T_{N,g}(x) with

    g(t)=sgn(t) f(|t|) e^{lambda |t|}.

The oriented odd extension is legitimate since the force uses the imaginary sine part of the positive-frequency series; the factor 1/i and 2pi are harmless. Consider low omission f_low(t)=D(t)chi(t/delta). For b delta<=1 the scaled odd function g(delta v), of support [-2,2], is continuous C¹ and satisfies W^{2,1} bounds O(b delta) in v, uniformly for large N. To see the C¹ property, its linear term at zero is (b-a) delta v; the possibly non-even next term is of order v|v| with bounded weak second derivative. Exponential derivatives in v are bounded by C b delta for up to order two since b delta<=1. Thus ||g||_1<=C b delta², ||g'||_1<=C b delta, ||g''||_1<=C b. For g_1 these bounds have one additional factor delta. At fixed delta and N delta>=1, (8) yields

    ||T_{N,g}||_1<=C b delta,    ||T'_{N,g}||_1<=C b delta².   (9)

For high omission f_high(t)=D(t)(1-chi(t/M)), g vanishes near zero, and all the norms in (8) for g,g_1 are at most C_{a,b}(1+M)^c exp(-a M/2), for N large so |lambda|<a/2, M>=1. Absorbing the fixed polynomial in a weaker exponential gives

    ||T_{N,g}||_1+||T'_{N,g}||_1 <= C_{a,b} exp(-a M/4).      (10)

Because M>2delta, 1-h(t)=chi(t/delta)+(1-chi(t/M)) on t>=0: the two omission supports are disjoint and chi(t/M)=1 on the low support. The exact filtered total force difference is their sum, not an approximation of a sharp cutoff.

For N arbitrary corrected eigenangles and the individual radius-dependent kernels satisfying (9),(10), averaging the sum over labels before absolute values is not necessary: the uniform origin gives

    E_s sup_{y in I} |sum_j T_j(s+y-x_j)|
        <= (1/N)sum_j (||T_j||_1+|I| ||T'_j||_1).             (11)

Indeed control the value at one point and integrate the absolute derivative over I. Therefore the expected Lipschitz error of these low and high omitted log potentials is at most C_I[b delta+C_{a,b} exp(-a M/4)], with no dependence on gaps, band count or eigenvalue eigenvectors. The corrected analytic error is also harmless under these bounded Fourier multipliers: by Cauchy in any fixed smaller disk R1>1, the normalized m-th derivative coefficient of L_N is O(N^{-kappa} R1^{-m}). Its filtered derivative is uniformly O(N^{-kappa}) by absolute summation. The TRACE-1572 repeat/denominator correction remains O(log N/N) in uniform derivative under any multiplier of modulus at most two.

## 4. Comparison of the genuine normalized kernels

By TRACE-1571 and TRACE-1572, transport the true circular residual to Y_N with O((log N)^(-1/2)) and replace the exterior angular chord product by the radius-a corrected determinant ratio. The radial bound is O((a+N epsilon_N)^(2/3)+N^{-kappa}) for epsilon_N=O(N^{-2}); in particular it is O(a^{2/3})+o(1) for fixed a. Remove all repeats and subordinate stable factors at O(log N/N) expected reference response. The remaining numerator is the original once-primitive series with e^{-a m/N}, convergent for fixed a>0 and large N. No additional short prefix deletion is needed in this argument.

Subtract from that numerator log potential the series with radius exp(-b/N). The ratio of the two squared single-particle weights equals exp(2D_s(y)) for the real difference of log amplitudes. Both laws preserve the same count and have the same interior squared Vandermonde. Its derivative supremum is bounded by the broad force of §2 (the factor from the squared modulus is fixed). TRACE-1571 §4a gives reference interior TV <=C_I min(1,Lip D_s), independently of the count under arbitrary positive exterior weights. Its average is bounded by (7). Next excise f_low,f_high from the difference multiplier. The expected Lipschitz error (11) gives the TV bound (9),(10) by the same count-uniform DPP response. The inside denominator is untouched at every step. Since all comparison laws share count and exterior on Y_N, the difference between resampled bounded Laplace expectations is at most their reference interior TV. This proves (2). For (D), choose R large with eps_N(R) uniformly small in limsup, b large with (R+|I|)/b small, then delta,M as in §1. Neither the unnormalized product sizes nor their absolute primitive amplitudes occur in these estimates.

## 5. The remaining distinct primitive ratio: boundedness and precise obstacle

For (fixed) a,b,delta,M and count n<=J (J independent of N), choose y0 in I and put

    A_m(y_1,...,y_n)=g(m/N)/m [sum_i e(-m y_i/N)-n e(-m y0/N)].

Only genuine once-primitive periods in (delta N,2 M N) appear. In TRACE-1572's notation define v_O=-2 Re[A_d e(-d s/N)b_d^lead(O)] with d=d_O. The finite-band product of all distinct geometric orbit assignments is exactly F^{band}=prod_O(1+v_O). The primitive pressure mass and charge-two dephasing in TRACE-1134, as already used in TRACE-1572 §8, apply uniformly on this compact band. Since A_m=O_J(1/N) and the band stays above delta N, all same-orbit higher blocks and wrong-sign equal-clock contractions give exponential small errors (the cubic estimate may also be taken as O_J(N^-3)). Hence

    log F^{band} = sum_O v_O - sum_m m|A_m|² + o_J(1),        (12)

with logs real for sufficiently large N because every |v_O|<=C_J/N. The opposite-sign diagonal multiplier is exactly the sum displayed, uniformly bounded at fixed parameters (at most C_J times the sum 1/m over [delta N,2M N]). It is not the diverging small-a endpoint contraction of the previous full-band factorization.

A further direct control is available for the **fully distinct** product ratio (12), not its expectation. The compact-band filtered force itself (multiplier g in (1), smooth and vanishing near zero) satisfies (8),(11) with some finite constant C_{a,b,delta,M,I} and all correction errors above. For uniform origin, the expectation of the supremum of this unfolded force is bounded independently of N. The difference sum_O v_O of the log numerators at a trial tuple and the reference y0 is consequently bounded in absolute value by 2J|I| times that random force supremum. Thus

    E_s [sup_{y_i in I, n<=J} |log F^{band}|] <= C_{J,a,b,delta,M,I}+o(1). (13)

In particular the remaining distinct product ratio and its inverse are uniformly tight in probability, simultaneously over trial tuples with bounded count. On the high-probability origins where n<=J (outside probability <=|I|/J) and the force supremum is bounded, the distinct-product relative factors stay between positive constants. This is not an absolute-moment or exponential-integrability assertion. It gives a finite compact-band, bounded-ratio target for the missing actual conditional identity; no product factor near an inside collision was discarded.

The unresolved step is the dependence of (12) on the actual local zero environment. The doubled-level inverse determinant transfer estimates control the same-primitive square and the same-sign wrong-charge term, already evaluated in (12), but cannot turn the leading halfdensity singleton sum into a pressure-zero decaying transfer. The signed first-order singleton remains exactly the native filtered force, not an independent Gibbs variable. Even the inverse-determinant action uniformity or the known local cyclic area Gibbs expansion only applies after imposing geometric encounter/shadowing masks; it does not evaluate arbitrary fully distinct halfdensity assignments correlated with the inside roots. A true compact-band coherent identity remains necessary. The estimates here bound and localize that target without assuming it.
