# Exact native pure-primitive zero divisor and uniform sharp-count reconstruction

**Stable claim:** BGS-TRACE-1237

**Independently audited scoped theorem.** Literal fixed analytic map, fixed tau=10^-80, exact W6 physical U_N at N=41^n, zero boundary. Let p_m=Tr U_N^m and beta_{gamma,N}=Tr T_{gamma,N} be the exact actual W6 monodromy trace for each geometric primitive gamma of period d. Put

    p_m^circ = m sum_{gamma:d=m} beta_{gamma,N}.           (1)

Then the exact trace discarded-repeat error satisfies
    |p_m-p_m^circ| <= C min(1,N exp(-c m))                (2)
for every positive integer m and all sufficiently large N, uniformly in m. The strictly primitive exponential germ has EXACTLY the native finite unitary zero divisor on a fixed disk radius>1, not merely approximate spectrum of a corrected operator. The complete literal high-clock canonical statistic can therefore use (1) with exponentially small error. Furthermore any fixed microscopic interval sharp count of the ACTUAL native spectrum is recovered by rounding its strictly primitive Abel count at every non-endpoint center for N large enough, with a uniform O(length * log N / N) pre-rounding error. This is a spectral reconstruction theorem, not an evaluation of the remaining distinct primitive interference or of BGS. It upgrades the previously corrected TRACE765 pure-primitive zero/count result to the literal exact W6 native coefficients, with uniform rather than rooted L²/additive comparison.

## 1. All-period signed repeat estimate for actual W6

Exact W6 rooted repeat formula is
    p_m = sum_{d|m} d sum_{gamma:d} Tr(T_gamma^(m/d)).
There are precisely d cyclic roots of each geometric primitive, and the action, winding, Maslov phase and monodromy repeat identity are exact. Use the audited native monodromy estimates
    rho_gamma=Lambda_gamma^-1/2 exp(Cd/N²),
    ||T_gamma||_1<= C rho_gamma,
    ground eigenvalue alpha, ||B_gamma||_1<=C |alpha| (.175)^d,
    T_gamma=ground plus B_gamma with mixed products zero,
    |alpha|<=rho_gamma,
    sum_{gamma:d} d Lambda_gamma^-1<=C, Lambda_gamma>=5^d.
The trace powers satisfy |Tr T_gamma^k|<=C rho_gamma^k, as in the audited exact W6 repetition estimate (constants uniform k; alternatively use the ground/transverse contraction after a fixed small-period treatment). More generally an exp(C k d/N²) factor with the fixed constant already in rho is harmless, uniformly all m.

For k=m/d>=3 the absolute sum of all roots is bounded by
    C exp(Cm/N²) sum_{d<=m/3} 5^{-(m/2-d)}
    <= C exp(Cm/N²) 5^{-m/6},
where summing over all integers d rather than divisors only increases the positive bound; the displayed geometric sum costs a fixed constant. For even m=2d, the only remaining imprimitive term has k=2. By the independently audited all-period exact native principal-charge cap, §6 equation (11) of cross-tower action-charge resonance/power coupling, take the single level N with r=2,s=0,K=2, J=1, and restrict to actual geometric primitive roots. Then
    |d sum_{gamma:d} beta_gamma²|
       <= C N exp(-c0 d+C(d/N+.22^d)).
This holds at all d, not only d<=BN: the auxiliary level 2N and Wiener logs have the stated explicit d/N correction and c0=(log(3+2sqrt2))/2-.001>0. The phase-common root normalization is unit. Ground/transverse splitting gives
    |beta_gamma²-Tr T_gamma²|
       <= C rho_gamma² (.175)^d,
so its weighted root sum after multiplying by d is bounded by C exp(Cd/N²)(.175)^d using the exact inverse-stability sum. Combining with the k>=3 terms and taking N large enough to absorb C/N and C/N² into fixed exponential rates yields a uniform all-clock bound C N exp(-c m) on the discarded repeats. This uses actual same-sign amplitude cancellation at auxiliary dimension, not a Diophantine or independent phase assumption.

Also the absolute repeat bound for all k>=2 gives
    |p_m-p_m^circ|<= C exp(Cm/N²) sum_{d<=m/2}5^{-(m/2-d)}
                    <= C' exp(Cm/N²).
For m<=C_1 log N this is bounded uniformly. For m>C_1 log N choose C_1 sufficiently large and use the signed bound C N exp(-c m)<=C. Thus (2) holds (take common larger C). In particular
    sum_{m>=1}|p_m-p_m^circ| <= C log N,                 (3)
by summing the first O(logN) terms by C and the remaining geometric tail by the second bound. The purely primitive coefficients satisfy |p_m^circ|<=N+C for all m by native unitarity and (2).

## 2. Exact divisor of the literal spectrum

The germ of the primitive-only exponential is
    D_N^circ(z)=exp[-sum_{m>=1} p_m^circ z^m/m]
               =exp[-sum_gamma beta_gamma z^{d_gamma}].
The equality on the right is initially in a small disk where the full primitive orbit sum converges absolutely; the signed grouped series on the left converges absolutely on |z|<1 by the preceding uniform p_m^circ bound. The native characteristic polynomial D_U(z)=det(I-z U_N) has its normalized logarithm -sum p_m z^m/m on |z|<1. Consequently, as exact analytic germs,
    D_N^circ(z)=D_U(z) exp E_N(z),
    E_N(z)=sum_{m>=1}(p_m-p_m^circ) z^m/m.
By (2), E_N is analytic on the fixed disk |z|<exp(c), for each N, with normalized E_N(0)=0. Hence D_N^circ continues there as D_U times a nonvanishing analytic factor. The continuation has precisely the N native roots on the unit circle, including their exact multiplicities, and no other roots in that disk. No assertion it is a polynomial or that its exterior Euler product converges ungrouped. At |z|<=1 the derivative of E_N is controlled in angular Euler form by (3). This is native exact zero preservation, not an O(1/N) angular transport of a different finite quantum comparison. On every canonical m~N fixed high band, (2) and p_m norm bound immediately give exponentially small difference of the complete weighted N^-2 sum of squared trace coefficients using p_m or p_m^circ.

For completeness an intermediate exact scalar-product representation is also available without the signed double-repeat cap: for all d>=D (any sufficiently large fixed D), replace the individual Fredholm factor det(I-z^d T_gamma) by 1-z^d beta_gamma. On a fixed disk R>1 sufficiently close 1 both are locally nonvanishing for those d, and the first log coefficients agree. From ground/transverse splitting and beta=alpha+Tr B,
    |beta_gamma^k-Tr T_gamma^k|
      <= C^k k rho_gamma^k (.175)^d, k>=2.
Indeed compare beta^k to alpha^k by the scalar telescoping identity, and bound Tr B^k via trace ideal and the same small residual contraction. Summing k>=2 on the disk costs C R^{2d} rho_gamma² (.175)^d per primitive for d large. Next sum over gamma at fixed d using inverse-stability mass, then over d>=D; it is O(exp(-c' D)) because R chosen fixed near1 and N large. This gives a bounded analytic normalized log factor of the entire scalarized/native ratio on fixed disk R>1, with sup O(exp(-c' D)), exponentially small in D. The scalarized product thus has EXACTLY the same zeros as D_U on this disk and its zero-free quotient is small independently of N and all selected periods, requiring no signed cancellation. This auxiliary statement retains all scalar repetitions and exact short Fredholm factors, whereas the preceding pure-primitive exponential removes every repeat by the actual signed cap. Neither claims preservation of finite numerator self-inverse polynomial under individual substitutions.

## 3. Uniform reconstruction of literal sharp counts

Work on the unfolded circle of length N. Let I be any fixed-length interval of length L<=N (may translate with N). Define F_{I,m}=int_I exp(-2pi i m u/N) du, so |F_{I,m}|<=L. For angles u_j (mod N) of the physical unitary eigenvalues, choose the sign convention p_m=sum_j exp(2pi i m u_j/N). The translated interval count C_I(x)=sum_j 1_I(u_j-x) has the ordinary Fourier expansion in the Abel sense
    C_{I,r}(x)= L + (2/N) Re sum_{m>=1}
                r^m F_{I,m} p_m exp(-2pi i m x/N),   0<r<1.
The sign/translation follows by inserting Fourier expansion of indicator I at u_j-x; F definition is the negative sign coefficient. This is convolution of the bounded step function C_I with the circle Poisson kernel, so as r↑1 it tends to the exact sharp count at every x for which no u_j-x is an interval endpoint, and to the average of the two lateral count values at a discontinuity. All endpoints constitute a finite set for each N.

Define C^circ_{I,r} by the same formula using p_m^circ. Both series converge absolutely for r<1 by the uniform trace coefficient bounds. Difference is absolutely uniformly summable even at r=1, by (3):
    sup_{x,r<1}|C^circ_{I,r}(x)-C_{I,r}(x)|
        <= 2L/N sum_m |p_m^circ-p_m|
        <= C L log N/N.                                 (4)
The error Fourier series has a uniform continuous limit as r↑1 (dominated tail by summable coefficients); hence the primitive Abel limit exists at EVERY origin, and at all non-endpoint origins
    |C_I^circ(x)-C_I(x)|<=C L log N/N.
This does not require a microscopic variance or spacing bound. For fixed L, for all sufficiently large N the error is <1/2, implying nearest-integer rounding of C_I^circ yields EXACTLY the literal sharp count at EVERY non-endpoint origin. Finite collections of intervals are handled simultaneously (only a finite exceptional set of endpoints); therefore every law of their sharp count vector under uniform translation, all void/gap count tests made from those intervals and all moments of the rounded counts are exactly reproduced for N sufficiently large. The threshold depends on the fixed interval lengths and not the origin/offset. At endpoints use the actual Abel half-count convention; no arbitrary one-sided rounding assertion at jumps.

The unrounded full pair-product comparison also holds additively without bounded variance: for intervals I,J lengths L_I,L_J, fixed or moving offsets, write each primitive count as actual count plus a uniformly bounded error (4). Actual counts are nonnegative and their translation means exactly L_I,L_J. Thus
    integral_[0,N] |C_I^circ(x) C_J^circ(x)-C_I(x)C_J(x)| dx/N
        <= C L_I L_J log N/N + C L_I L_J (log N/N)^2,
ignoring finite endpoint set, uniformly for offsets and fixed lengths (also with separately shifted origins by translation invariance). For intervals of growing length the same error formula applies, and exact rounding remains valid whenever L log N/N=o(1). This is stronger than a typical corrected-spectrum or rooted L² approximation; the entire error from repeats is a uniform continuous function. The remaining problem is to evaluate the literal primitive-only signed phase sum/count law rather than to justify its spectral equivalence. No conclusion about the actual value 8/3, count distribution limit, or asymptotic pair-correlation universality.

## 4. Exact signed-measure reconstruction and deleting the whole sub-pressure prefix

The measure formulation is stronger than only the Abel-count statement. Let mu_N=sum_j delta_{u_j} be the literal unfolded spectral counting measure of mass N on circle length N. Its positive Fourier coefficients (without normalization) are p_m. Define the real periodic density
    f_N(u)=(2/N) Re sum_{m>=1}(p_m^circ-p_m) exp(-2pi i m u/N)
with zero mean; the sign is chosen so that its Fourier coefficient integrated against exp(2pi i m u/N) equals p_m^circ-p_m. By (3) the series converges uniformly and ||f_N||_infty<=C log N/N; by (2) it is real analytic, extending by the positive/negative conjugate-coefficient series to a complex strip of a fixed positive width in angular turns (thus width proportional to N in unfolded u). It is essential that this strip assertion is for each N, no uniform bound on the whole complex strip claimed.

Then the signed finite measure
    mu_N^circ = mu_N + f_N(u) du                           (5)
is EXACTLY the distribution of the primitive-only Fourier coefficients (mass N, positive modes p_m^circ, negative conjugates). Uniqueness follows because trigonometric polynomials are uniformly dense in continuous functions on the circle, or equivalently uniqueness for distributions from Fourier coefficients. Thus the singular part of the exact primitive Fourier distribution is identically the native point measure, including every multiplicity; no spurious singular support, and no positivity claim about its absolutely continuous part. This also proves the interval count comparison directly by integration against the signed measure at non-endpoint origins. More generally for every integrable f on the circle,
    | integral f(u-x) d(mu_N^circ-mu_N)(u) |
       <= C ||f||_{L1(du)} log N/N
whenever the atomic evaluations are defined (for a.e. x if f specified only a.e.); the difference itself is always well-defined by the continuous density. This controls arbitrary shapes and sign-changing local test functions, not just intervals.

Finally the whole strictly short primitive period prefix can be omitted. Let P be the actual classical half-density pressure (as in the audited exact pressure prefix theorem), whose uniform upper bound gives
    sum_{gamma:d} d |beta_{gamma,N}|
         <= C exp(P d + C d/N²).
This follows from the same positive half-pressure sum and exact W6 ground/transverse bounds used in the pressure-prefix comparator; use only d=O(log N) here. If D_N=floor(log N/P - omega_N) with omega_N -> infinity and D_N>=1 (empty deletion otherwise), then
    sum_{d<D_N}|p_d^circ|
      <= C exp(P D_N+C D_N/N²)
      <= C N exp(-P omega_N).
Remove those modes in (1) and set their coefficients to zero, leaving p_m^long=p_m^circ at m>=D_N. Its exponential determinant germ differs from D_N^circ by the entire zero-free exponential of the finite missing logarithmic polynomial, hence has exactly the same native zero divisor on the fixed disk. Its Fourier signed measure differs from mu_N^circ by a trigonometric density bounded in sup by C exp(-P omega_N). Consequently the complete long-primitive Fourier distribution is mu_N plus an analytic density of norm
    O(log N/N + exp(-P omega_N)).
In particular every fixed local interval count is still reconstructed exactly after rounding for large N, now using ONLY genuinely primitive periods at or above the near-pressure threshold log N/P - omega_N. The same uniform estimate holds for deleting any subset of those short primitive labels, since the displayed bound is on absolute root amplitudes. This extends the corrected/library deletion to exact physical short-period prefix removal with a uniform singular-measure reconstruction. It is not an assertion that the remaining long signed primitive sum satisfies random-matrix statistics.

## 5. Exact scalar ground primitive spectrum (remove the transverse trace completely)

Even the full monodromy trace beta_gamma in (1) may be replaced by its exact physical ground eigenvalue alpha_gamma from the audited W6 rank-one/transverse splitting, still retaining its full action and subprincipal data (no principal WKB approximation). The absolute error is already exponentially summable without charge cancellation, since
    d sum_{gamma:d}|beta_gamma-alpha_gamma|
      <= C (.175)^d exp(Cd/N²) d sum_{gamma:d} Lambda_gamma^-1/2.
Using only primitive count O(lambda^d/d), lambda=3+2sqrt2, and Lambda_gamma>=5^d, the last bound is
    <= C [ .175 lambda /sqrt5 * exp(C/N²)]^d <= C q^d,
for a fixed q<1 (indeed .175 lambda/sqrt5<.46), uniformly all d and N sufficiently large. Thus the fully scalar primitive ground coefficients
    p_m^g = m sum_{gamma:d=m} alpha_{gamma,N}
have |p_m^g-p_m^circ|<=C q^m and sum_m error=O(1) uniformly. All assertions of §§1–4 then hold with p^g in place of p^circ, including exact native zero divisor of exp(-sum p_m^g z^m/m), exact singular unfolded point measure plus analytic density of sup O(log N/N), exact rounded local count vectors and all genuinely subpressure prefix deletion. The analytic disk may be shrunk to min(exp(c),q^-1)>1; the additional uniform density error from deleting transverse trace alone is O(1/N). This is an entirely scalar primitive ground-amplitude representation of the literal physical spectrum, with the exact (dimension-dependent) ground eigenvalue not replaced by any finite-order semiclassical approximation. It is not finite-degree polynomial closure for that exponential, and does not evaluate the remaining long primitive signed sums.

There is also an especially direct exact factorization for the ground **Euler product retaining its scalar repetitions**:
    G_N(z)=product_gamma (1-z^{d_gamma} alpha_gamma),
    D_U(z)=G_N(z) product_gamma det(I-z^{d_gamma} B_gamma).
It holds initially as a small-disk germ, by the exact invariant ground decomposition (mixed products zero and a rank-one eigenvalue alpha). The second product has a normalized analytic zero-free log on a common fixed disk radius R>1: at large N, ||B_gamma|| <= lambda^-d/2 (.174)^d, and the just-proved rootwise absolute trace norm bound gives sum_{gamma:d} R^d ||B_gamma||_1 <= C (R q)^d/d with R q<1, after increasing q slightly above .46. Every local factor satisfies R^d||B_gamma||<1 with uniform margin, so its log is bounded by C R^d ||B_gamma||_1 via trace-class log series, and the sum converges absolutely and normally. For example choose R=1.3 and q=.6 for all sufficiently large N. Therefore G_N itself has exactly the native zeros on this disk, with a uniformly bounded analytic zero-free transverse factor. Passage from this exact scalar Euler germ to the strictly primitive ground exponential above removes scalar repetitions using the separate actual signed cap; no assumption of ungrouped convergence of G_N at unit radius.
