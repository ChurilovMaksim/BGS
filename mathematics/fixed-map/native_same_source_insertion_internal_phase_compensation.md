# Localized cancellation inside the complete same-source critical insertion family

Keep the literal native odd tower, fixed nonzero tau, exact W6 phases and canonical tent. Use precisely the one-copy aperture, eligible source roots X_d, duration r, geometric injection gamma_r and physical local area Delta_r of the final adjacent-clock insertion theorem (SHA a0113d252261f41ed33f9d22d7d21a1647e2a57b1ea777c5f24b2ce6c347042d) and the one-insertion same-source phase-bin theorem (SHA 69c79d13e07cbaacbbc52aeec6a4c7cf4d56268ccd1363aee3f8b169a8cf611c). Here r=ceil(log N/log lambda_p)+b with the same fixed b. The latter selected real subtotal P_N of pairs of distinct eligible visits on the same true geometric source and in the same one of eight bins of N Delta_r(x) is comparable to N.

Now remove ONLY the shared-bin requirement, keeping every other geometric/eligibility constraint: all ordered distinct target pairs from two different eligible visits on the same true period-d primitive source eta. Let their complete actual signed subtotal be

  Q_N=N^-2 sum_{m,m+1 in I_N} w(m/N) m²
           sum_eta sum_{x!=y in X_d cap eta} beta_{gamma_r(x)} overline{beta_{gamma_r(y)}}.

**Theorem.** For some fixed positive alpha (depending on actual F and fixed aperture),

  |Q_N| <= C(log N + N^(1-2 alpha)+1) = o(N).                            (1)

In particular the actual different-bin pairs *inside this same physical source family* give

  Q_N-P_N = -P_N + O(log N+N^(1-2 alpha)+1) = -P_N(1+o(1)).              (2)

This localized compensation does not use a global bound on V_N, J2 or cancellation in any other primitive family. It uses actual pressure-zero two-mark mixing of the local area phase on the source, not a random phase on the target. It does not evaluate Q_N at order one or the full canonical distinct-primitive complement.

## 1. Uniform physical real amplitude of a single insertion

Let x=Psi_p(u,s) in the aperture, y_r=Psi_p(u lambda_p^-r,s), and x_r^+=F^r y_r=Psi_p(u,s lambda_p^-r). This is the same isolated two-ended true splice as in the actual insertion action proof. In a slightly enlarged fixed aperture (bounded away from u=0 and contained in the product chart), define a real local unstable-log correction from the true Holder unstable log multiplier phi=log J^u F:

  H_r(x)=sum_{j<0}[phi(F^j y_r)-phi(F^j x)]
        +sum_{0<=j<r}[phi(F^j y_r)-phi(p)]
        +sum_{j>=0}[phi(F^j x_r^+)-phi(F^j x)].                         (3)

The first and last sums compare points on the same local unstable and stable leaves, respectively, and their distances decay exponentially forward/backward in the appropriate direction. For the middle sum the exact chart formula gives coordinate labels (u lambda_p^(j-r),s lambda_p^-j). Let 0<beta<=1 be a fixed Holder exponent of phi, and M bound the Lipschitz constants of F and F^-1 globally, enlarged to >1 if necessary. Both x->y_r and x->x_r^+ have uniformly bounded Lipschitz constant because r-dependent coordinate factors are <=1 and the product chart is C^1 on its fixed domain. Each tail summand in (3) has sup at most C theta^(beta |j|), theta<1 fixed, and beta-seminorm at most C M^(beta |j|), uniformly in r. The elementary interpolation inequality [g]_alpha <= C ||g||_infty^(1-alpha/beta) [g]_beta^(alpha/beta) gives summable alpha-seminorm for a sufficiently small fixed alpha>0: theta^(beta-alpha) M^alpha<1. The middle summands have sup and beta-seminorm bounded by C(lambda_p^(j-r)+lambda_p^-j)^beta; their sum is bounded uniformly in r. Thus H_r has uniform sup and fixed-alpha Holder norm, and

  a_r(x)=exp(-H_r(x)/2)

is uniformly positive bounded and uniformly alpha-Holder. Shrink alpha further if needed to fit the fixed chart density q_p, which is Holder by TRACE1141's actual chart regularity (or the C^(1,1/2) product-chart construction).

For an eligible rooted source x of primitive eta, compare the finite actual period-m shadow with the isolated splice on both outer source collars of length floor(d/2) and apply two-ended tracking on the inner floor(d/3) collars, exactly as in the audited adjacent-clock action proof. On those inner collars and the inserted segment the displacement difference is exponentially small, and on all remaining dates both differences from their reference source orbit have exponentially small Holder-weighted tails. Applying phi instead of the ribbon area thus gives the sharper local modulus identity

  log Lambda_{gamma_r(x)} = log Lambda_eta + r log lambda_p + H_r(x)
                            + O(m exp(-c d)),                            (4)

uniformly in the band. The omitted infinite tails in (3) are exponentially small; the two copies of source collars are disjoint except possibly their common endpoint, not two source tours. Actual W6 ground modulus comparison exp(O(m/N²)) and full trace relative transverse error now give the actual magnitude relative to rho_eta^(1/2) lambda_p^(-r/2) as a_r(x)(1+O(N^-1)); (4) absorbs its own exponential error. The already checked calibrated phase identity and periodic angular representative I_h give the same common source-dependent unit factor C_{eta,N,r} as in the phase-bin theorem, with uniform phase error O(h+N m exp(-c d)+.175^m)=O(N^-1). Therefore

 beta_{gamma_r(x)} = C_{eta,N,r} rho_eta^(1/2) lambda_p^(-r/2)
                        [a_r(x) e(N Delta_r(x))+ O(N^-1)],              (5)

where e(t)=exp(2pi i t). This uses the isolated physical local amplitude, not classical trace amplitudes substituted without control. No uniform high-frequency phase estimate of the full trace is assumed.

## 2. A local oscillatory mean estimate

Put f_N(x)=1_B(x) a_r(x) e(N Delta_r(x)) on the actual torus, zero away from the aperture. Its area mean obeys

  |int f_N(x) dx| <= C N^-alpha.                                        (6)

Indeed in the chart x=Psi_p(u,s), the density is q_p(u,s) and the physical area phase satisfies partial_s Delta_r(u,s)= ± integral_{u/lambda_p^r}^u q_p(v,s) dv. Since |u|>=delta_0/lambda_p on B, q_p bounded above/below, and lambda^-r tends to zero, its absolute magnitude is bounded above and below by fixed positive constants uniformly on the fixed enlarged aperture. For each u in its two fixed intervals the s range is a fixed interval [-zeta|u|,zeta|u|]. Change variable t=Delta_r(u,s) on that interval (reverse orientation if needed); the inverse is uniformly Lipschitz in s and its absolute Jacobian is reciprocal to the displayed derivative. Thus the transformed amplitude a_r q_p/|partial_s Delta_r| is uniformly bounded and alpha-Holder on an interval of bounded length, with alpha as in §1 (possibly decreased). The Fourier integral of such an amplitude is O(N^-alpha) uniformly: compare it to its translate by 1/(2N), which reverses its harmonic, bound the difference of amplitudes on the overlap by its Holder seminorm and the two boundary strips by their lengths. If the interval is shorter than the translation length, the trivial bound is enough. Integration over u proves (6). In particular no nonlocal random angle law is needed.

## 3. Two-mark pressure-zero periodic mixing at well separated dates

We provide the required uniform statement, not an application of a one-mark bound to a function whose norm can grow exponentially with the lag. Let d~N and 0<=t<d. Then for every fixed D>0 there exists C_D such that when min(t,d-t)>=C_D log N,

  sum_{x:least period d} rho_d(x) f_N(x) overline{f_N(F^t x)}
       = |int f_N dx|² + O_D(N^-D),                                     (7)

uniformly in these lags. For all t the same sum is absolutely bounded by a fixed constant since f_N bounded and the pressure-zero partition bounded.

First smooth only the fixed piecewise smooth aperture cutoff in collar width N^-D' for a sufficiently large fixed D'. The function a_r e(N Delta_r) is uniformly bounded and has at most polynomial Holder norm: a_r uniform alpha-Holder, Delta_r uniformly Lipschitz from its bounded density and integral formula. Use a cutoff supported in the fixed enlarged aperture and equal to the original away from the collar, with polynomial fixed Holder norm. The difference is bounded by a constant times the collar indicator. This collar has area O(N^-D') and admits a positive majorant with polynomial Holder norm. The actual one-mark weighted periodic equidistribution theorem and rho_d comparison then give positive root-weighted error O(N^-D') plus an exponentially small term. In a two-mark product the difference is bounded by the sum of the two single collar indicators, using boundedness and invariance of the periodic root weight under F^t. The same area error holds for means. Thus it suffices to prove (7) for the smoothed Hölder function, allowing any chosen polynomial seminorm exponent.

Use the fixed mixing Markov shift and Hölder coding of the literal F as in `weighted_periodic_equidistribution.md` and the normalized positive Ruelle gap proof of TRACE1221. The classical potential -phi has pressure zero; pull back, pass to its future-cohomologous normalized representative g, with normalized Ruelle operator L1=1, stationary law mu projecting to physical area, and a fixed exponential Hölder spectral gap. Periodic Birkhoff weights are preserved by cohomology. The geometric/symbolic periodic boundary exception has exponentially small weighted mass by the previously checked periodic equidistribution theorem. Proper-repeat geometric roots of d also have exponential small weight. All marks are bounded, so these two replacements cost only exp(-c d) in both marked and unmarked sums.

Write the pulled-back smoothed observable as a two-sided Hölder function A_N with bounded sup and seminorm at most N^C in one fixed symbolic exponent. Approximate it by a function constant on every admissible centered (2q+1)-word, choosing one actual representative; choose q=C_1 log N sufficiently large that the uniform error is O(N^-D'), by Hölder coding. Shift this local function forward by q to obtain G_N depending only on the first 2q+1 future symbols. Shift invariance of the periodic weight and Gibbs measure permits shifting both marks identically; their lag remains t. The sup remains bounded and the fixed future Holder norm of G_N is at most polynomial N because its cylinder length is O(log N).

For completeness use the explicit periodic interpolation of TRACE1221 §1. Choose j=C_2 log N>=2q+1, with C_2 sufficiently large, and one fixed future z_w in each length-j cylinder [w]. For each periodic word u of length d starting in w, replace its infinite periodic tail by u z_w. These futures agree in their first d+j symbols, so both G_N at 0 and at t are unchanged (even for t close to d), and the S_d g weight changes by relative O(theta_0^j) using fixed Holder variations. The unmarked normalized periodic partition is O(1). The cyclic predecessor condition is exact because z_w starts with u's first symbol; hence there is a one-to-one corresponding predecessor term. Consequently the fully marked symbolic partition equals

  sum_w L^(d-t)[ overline(G_N) L^t(1_[w] G_N)](z_w) + O(theta_0^j).      (8)

This identity follows directly by splitting the normalized predecessor sum at date t, or L^t(H dot J∘sigma^t)=J L^t H. The exponential gap now replaces L^t(1_w G_N) by its mu mean with sup error C theta_1^t ||1_w G_N||_Holder. Positivity and L1=1 imply L^(d-t) is a sup contraction, and G_N is bounded, so the total error after summing cylinders is <=theta_1^t times a polynomial in N (there are at most A^j cylinders and their indicator norms are polynomial). For the main term replace L^(d-t) overline(G_N) by mu(overline G_N) with error bounded by C theta_1^(d-t)||G_N||_Holder sum_w |mu(1_w G_N)|; the latter sum is <=||G_N||_infty. The main scalar is exactly |mu(G_N)|². Choose the stated lag threshold C_D log N to absorb these two polynomial costs. The interpolation error and the earlier cylinder approximation error are O(N^-D) by choices of j,q. Undo coding and aperture smoothing, and use mu pushforward area. This proves (7) with every fixed D and with no lag-dependent explosion of the observable norm.

## 4. Internal cancellation of the all-bin same-source family

The key positivity is on the genuine source-side squares. For all geometric primitive sources of period d (before exclusions), expanding the squared sum over rooted visits gives the exact identity

  sum_eta rho_eta |sum_{x in eta} f_N(x)|²
     = sum_{t=0}^{d-1} sum_{x:least=d} rho_d(x) f_N(x) overline{f_N(F^t x)}.   (9)

Each ordered rooted visit pair corresponds to one cyclic lag t because eta is primitive; rho_eta is invariant. The left side is nonnegative. There are O(log N) short lags with min(t,d-t)<C log N, each bounded absolutely. For all longer lags apply (7) and (6). Hence

  sum_eta rho_eta |sum_{x in eta} f_N(x)|²
      <= C(log N+d N^-2alpha+1)=o(d).                                    (10)

In the chosen eligible family the goodness (absence of long tracks) and no-r-run conditions concern the **entire source orbit**. Thus for any retained source every visit in B is eligible, and for removed sources no visit is retained. Restricting the nonnegative source-side squares in (10) to retained sources only decreases them. This is why the fixed b eligibility exclusion causes no error of order d, and b need not grow with N. No estimate for its signed effect is invoked.

For each retained eta, (5) now gives

  sum_eta |sum_{x in X_d cap eta} beta_{gamma_r(x)}|²
   <= C lambda_p^-r [ sum_eta rho_eta |sum_{x in eta}f_N(x)|²
                           + N^-2 sum_eta rho_eta v_eta² ]
   <= C lambda_p^-r (log N+d N^-2alpha+1),                              (11)

where v_eta is the visit count in B, v_eta<=d, and sum rho_eta v_eta<=C_B by positive aperture weight. The coefficient error in (5) costs at most N^-2 d C_B in the square bound, negligible. Common source-dependent scalar phases disappear from each grouped absolute square. The actual distinct-target sum within each source is this grouped square minus its single-visit diagonals, exactly because geometric target injection is true. Its total absolute value is bounded by (11) plus sum_eta,x |beta_{gamma_r(x)}|²<=C lambda_p^-r, again by positive source weight and actual modulus. Multiply by normalized m²/N² and nonnegative tent and sum over O(N) clocks. Since N lambda_p^-r=Theta(1) and d~N, this proves (1). Subtracting the previous positive same-bin subtotal P_N~N gives (2) as an exact set difference within this same geometric family.

## Scope and prior distinction

Earlier extensive hard-aperture/free-timing positive/negative compensation and two-copy insertion signed deletion are distinct constructions. The immediately prior one-copy phase-bin theorem inferred omitted negative compensation globally from V_N=O(N/log N). This theorem obtains the stronger *internal* cancellation of cross-bin pairs within that same true one-copy source family directly from actual pressure-zero timed correlations of the smooth localized area observable. No global V_N bound or unknown canonical behavior was used. The result still only concerns this selected geometric family and its relative order-N cancellation, not its order-one signed value or the complete native J2 limit.
