# Complete equal-clock opposite-charge exclusion: exact positive hierarchy, form-factor witness, and dust/spike classification

**Registry:** BGS-TRACE-1588.


**New actual finite-tower result, not a proof of the predicted value.** The previous log-track soft-graph deletion empties an extensive geometric class of raw relinkings without changing the compensated full factorial gas by more than o(1). The completely dense graph (every distinct pair at every canonical clock) is not dilute, BUT its full unmarked exclusion can be resummed exactly. It is not expected to be neutral: at the squared-tent probe the leading log response is 4 minus the true physical canonical statistic, so a CUE limit would manifest as +4/3, NOT zero. More strongly the entire small-fugacity response is a positive hierarchy encoding the weighted macroscopic trace spikes separately from diffuse energy. This is a new complete exclusion/certificate expressed as an orbit partition function, not an evaluation of that response or a proof of CUE, Sine_2 or DLR.

## 1. Canonical probe and uniform bounds that are actually available

I_N={m:5N/4<=m<=7N/4}, w(t)=16(1-4|t-3/2|)_+², u_m=sqrt(w(m/N))/N. Let O range over every geometric primitive orbit of least period m, Lambda_O>=5^m, and use the exact once-primitive leading coefficient b_O=m Lambda_O^(-1/2) zeta_O, with calibrated native action and feedback. Define
    a_{mO}=u_m b_O,  T_m=sum_O b_O,  t_m=sum_O a_{mO}.
The native scalar pressure-zero bound and same-sign dephasing (TRACE-1134 Eqs.(2),(5),(6)) give, uniformly in the canonical corridor,
    max_O |a_{mO}|<= C 5^(-m/2),  sum_O |a_{mO}|² <= C/N,
    sum_O |b_O|²=m+O(m theta^m),  |sum_O b_O²|<=poly(N)e^(-cm) .       (1)
For the last two statements pass from the full corrected b_m(O) to leading primitive period m: each such leading coefficient is (1-Lambda_O^-1) times its corrected one, costing O(5^-m m) in the squared sums. Terms with d_O proper divisor of m cost O(m²5^(-m/2)) by (2) of that source after factoring Lambda_O^-1. No random phase assumption enters. It follows
    M_N=sum_{m,O}|a_{mO}|² -> integral w(t)t dt = 4;
the weight is symmetric about 3/2 and integral w(t)dt=8/3.

Native corrected-to-physical scalar bridge gives |T_m-Tr U_N^m|<=C uniformly on I_N. In fact native outer-to-unitary operator-norm telescope costs O(m/N)=O(1) here, outer-to-corrected analytic derivative costs O(N beta^m) (TRACE-1128; TRACE-765), removing primitive stable denominator costs O(5^-m/2) by sum d Lambda^-1<=C, k=2 repeats cost O(1) by the same inverse-weight bound and k>=3 are exponentially small. Thus |t_m|<=C_0 since U_N is unitary. If r_{m,N}=u_m|Tr U_N^m| then ||t_m|-r_{m,N}|<=C/N. Moreover
    sum_m ||t_m|²-r_{m,N}²|
       <= (sum_m |u_m(T_m-Tr U_N^m)|²)^(1/2)
          [(sum|t_m|²)^(1/2)+(sum r_m²)^(1/2)]
       =O((log N)^(-1/2))=o(1),                                  (2)
using the actual short-trace integrated cap V_N=sum r_m²=O(N/log N). This is an additive comparison of complete scalars, not a termwise W6/corrected pair identification.

## 2. EXACT finite nonlinear product for the complete dense exclusion

At physical origin s modulo N, z>=0 real, put omega_m=z e(-m s/N) and H_m(v)=prod_{O:d_O=m}(1+v a_{mO}). The unrestricted once-primitive factorial gas and the one with every opposite-charge, equal-clock distinct-orbit incidence excluded have per-clock polynomials

   F_m=prod_O (1+2 Re(omega_m a_{mO})),
   P_m=H_m(omega_m)+overline{H_m(omega_m)}-1.
Indeed H_m consists of the empty or all-plus assignments, its conjugate the empty or all-minus, and only the empty assignment is counted twice. Conversely a signed configuration surviving every opposite-charge pair restriction has only one occupied sign at that m. No graph sparsity or marking is involved. Tensor product over m gives R_N=prod_m P_m/F_m: a genuine once-counted quotient of the FULL unmarked sums in this canonical probe. For a different finite-band numerator, one may leave its unaffected clocks unchanged; the pointwise identities below hold for any fixed coefficient a_{mO}. The canonical u_m is the probe defining the stated form-factor result, NOT asserted to be an actual inside-trial displacement.

Set G_m(v)=1-H_m(v)^(-1). At sufficiently small fixed z_0>0, uniformly for large N, |G_m(v)|<1/2 on all |v|<=z_0. Indeed log H_m(v)=v t_m+O(|v|² sum|a|²) as max|v a| is small, |t_m| uniformly bounded. Choose strict margin for C_0 z_0 and 1/N error. For large N all 1+2 Re(omega a)>0. Then all P_m,F_m are positive there and one has the exact identity
   P_m/F_m = prod_O[1+z²|a_{mO}|²/(1+2 Re(omega_m a_{mO}))]
                         [1-|G_m(omega_m)|²].                    (3)
This is elementary: (H+bar H-1)/|H|²=1-|1-1/H|², while (1+v a)(1+bar(v a))=(1+2 Re(v a))+|v a|². There are no positivity guesses about the individual complex orbit coefficients; positivity is of the complete small-source factor. R_N itself can be arbitrarily small. The bound concerns logs of a positive finite product, not an asymptotic inversion of tiny quantities.

## 3. Exact nonnegative power hierarchy at the original uniform origin

Let L_N(z)=N^-1 integral_0^N log R_N(s,z) ds. The same uniform s drives ALL m, but log R_N is a SUM of one-frequency functions and multiplication by any nonzero integer m preserves the uniform circle law. No independence of clocks is required or asserted. Frozen deterministic per-clock a_{mO} are essential here: an arbitrary origin-dependent candidate tuple cannot be inserted into this angular averaging. Define

   C_N(z) = -sum_{m,O} log[(1+sqrt(1-4z² |a_{mO}|²))/2],
   H_{j,N} = sum_m sum_{k=1}^j (1/k) |[v^j] G_m(v)^k|².

Then on [0,z_0], exactly
   L_N(z)=C_N(z)-sum_{j>=1} z^{2j} H_{j,N},    H_{j,N}>=0 .      (4)

For the first factor of (3), the angular log mean of |1+omega a|² is zero by its convergent Taylor log. Factor 1+2t cos(theta)=c(t)|1+(t/c(t))e^{i theta}|², c=(1+sqrt(1-4t²))/2, t=z|a|<1/2; its angular log mean is log c. For the last factor expand -log(1-|G|²)=sum_{k>=1}|G|^{2k}/k. The integrands are nonnegative, so pass to integrals by monotone convergence; Parseval on the circle yields the squares of the Taylor coefficients of G^k, which starts at degree k. This proves (4). In particular
   H_{1,N}=sum_m |t_m|²=V_N+o(1),
   H_{2,N}=sum_m [(1/4)|t_m²+sum_O a_{mO}²|²+(1/2)|t_m|^4]
             >=(1/2)sum_m |t_m|^4.
Also C_N(z)=z² M_N+O(z^4 sum|a|⁴)=z² M_N+O(z^4 e^-cN), uniformly in this interval. At the formal quadratic level (4) consequently gives L_N(z)/z²=M_N-H_{1,N}+O_N(z²) as z->0. This clarifies why erasing all distinct opposite charges cannot simply be counted as an o(1) blank mechanism for a nonzero CUE correction.

A finite two-fugacity positivity inequality follows, with D_N(z)=(C_N(z)-L_N(z))/z², z>0. For 0<z_1<z_2<=z_0,
   [z_2²D_N(z_1)-z_1²D_N(z_2)]/(z_2²-z_1²)
       <= H_{1,N} <= D_N(z_1),
   (z_2²-z_1²)H_{2,N} <= D_N(z_2)-D_N(z_1).                 (5)
For each j>=2 this is just z_1^(2j-2)/(z_2^(2j-2)-z_1^(2j-2))<=z_1²/(z_2²-z_1²). It brackets the full physical V_N up to the original additive o(1) comparison using two complete nonlinear orbit observables, with no possible signed high-order compensation in these inequalities.

## 4. Native one-orbit pressure makes the entire curvature a universal positive transform

In fact (1) gives at every |v|<=z_0 the sharper
   log H_m(v)=v t_m+O(|v|² poly(N)e^-cm).
Indeed the quadratic sum sum a² uses the signed actual equal-charge estimate (1); all Taylor orders r>=3 are bounded by C|v|³ max|a| sum|a|². Accordingly G_m(v)=1-exp(-v t_m)+O(|v|² poly(N)e^-cm). Both lie in a disk of radius <1/2 after reducing z_0. The log(1-|.|²) difference is O(|v|² poly(N)e^-cm), also after summing O(N) clocks. Define, for r small nonnegative,
   h(r)= -(1/2pi) integral log(1-|1-exp(-r e^{i theta})|²) dtheta
        = sum_{j>=1} c_j r^{2j},
   c_j= (j!)^-2 sum_{k=1}^j k!(k-1)! {j brace k}² >0.        (6)
Here {j brace k} is a Stirling number of the second kind. Derive the formula by applying the same Parseval positivity, with [v^j](1-e^-v)^k=(-1)^{j+k} k!{j brace k}/j! from finite inclusion-exclusion. The first four coefficients are 1, 3/4, 31/36, 75/64. Thus
   L_N(z) = z² M_N - sum_m h(z |t_m|)+O(z² e^-cN).             (7)
For the first pass, the canonical source is zero off I_N; assertions at other clocks require their appropriate native bounds. The power representation is absolutely and locally uniformly convergent at a slightly larger r than the maximal z|t_m| after choosing z_0 smaller. For any fixed j, the replacement of the exact H_{j,N} with c_j sum|t_m|^{2j} costs exp(-c_j' N), e.g. by fixed-radius Cauchy applied to G_m^k−(1-exp(-vt_m))^k for k<=j. Eq.(2) also allows replacing |t_m| by r_{m,N} throughout (7) with O(z²/sqrt(log N)), since x->h(z sqrt(x))/z² has derivative uniformly bounded on the relevant compact x interval. For bounded V_N the error is in fact O(z²/sqrt N).

Consequently for any fixed 0<z<=z_0, liminf_N L_N(z)>-infinity iff sup_N V_N<infinity (finite initial N harmless). In fact h(zr) is bounded above and below by positive multiples of z²r² uniformly in 0<=r<=C_0. In particular a finite lower bound on THIS ONE dense no-opposite partition-function response is a sufficient and necessary certificate for bounded canonical energy; no such lower bound on the actual map is proved here. Eq.(7) does not say R_N or its expectation is near 1.

## 5. All bounded-energy limit responses; spikes versus diffuse canonical mass

Work on a subsequence with V_N uniformly bounded. Let
   mu_N = sum_m r_{m,N}² delta_{r_{m,N}²}.
It has mass V_N and compact support [0,C_0²], so there are weakly convergent subsubsequences. Each limit has the special form
   mu = d_0 delta_0 + sum_j r_j² delta_{r_j²},      d_0>=0,   sum_j r_j²<infinity,     (8)
where each r_j>0, repetition records integer multiplicity, and the only possible accumulation of spikes is at zero. Proof: order each finite list of r's nonincreasingly, append zeros, and extract diagonal pointwise limits r_j. The squared-sum bound gives r_j<=sqrt(C/j), so all large-index r are uniformly small. Every test supported away from zero hence sees just finitely many convergent r_j; the remaining limit mass, nonnegative by weak convergence, is at 0. No randomness or eigenphase point process limit is required.

Put phi(t)=sum_{j>=1} c_j t^{j-1}, so h(zr)=z² r² phi(z²r²) and phi(0)=1. Equations (7),(8) give locally uniformly for 0<=z<=z_0 (after a margin at the endpoint)
   L_N(z) -> z²[4-d_0] - sum_j h(z r_j).                     (9)
The series converges uniformly by sum r_j² finite. Uniform convergence also follows from uniform equicontinuity of the compact continuously parameterized test family phi(z² x). The limit curve determines mu uniquely, including d_0 and spike sizes with their multiplicities: its Taylor coefficients determine all moments ∫x^k dmu via every c_{k+1}>0, and polynomials on the compact support determine a finite measure. A limit on any real open interval inside this common analytic neighborhood suffices by analyticity. More explicitly, on a bounded-energy subsequence the response converges on an open interval iff mu_N has one weak limit; apply subsequence compactness, (9) and uniqueness. This is a classification of possible limiting native witness curves, not a proof that a particular mu occurs.

A particularly cheap two-fugacity consequence, requiring no subsequential boundedness assumption in advance:
  If L_N(z_1)/z_1² and L_N(z_2)/z_2² tend to the SAME finite c at two distinct fixed 0<z_1<z_2<=z_0, then V_N->4-c and max_m r_{m,N}->0.
Indeed C_N(z)/z²->4 and (5) forces H_1->4-c, H_2->0, whence max |t_m|->0 using its explicit lower bound. Conversely V_N->4-c with no weighted macroscopic spike (max r->0) implies L_N(z)/z²->c for every fixed sufficiently small z by (7), since sum r^4<=max r² V_N. Thus c=4/3 at two fugacities is EXACTLY a two-observable test for the predicted 8/3 plus absence of weighted macroscopic clock spikes; the latter is stronger than the form-factor assertion alone. With no no-spike assumption, the form factor alone is characterized by the vanishing-source limit
  lim_{z downarrow0} limsup_N |L_N(z)/z²-4/3|=0 .
Necessity uses V_N->8/3, bounded r, and |h(zr)/z²-r²|<=C z² r^4. Conversely the asserted small-source limit supplies one fixed z with L_N(z) uniformly bounded below in the tail, hence bounded V_N by (7); then the same estimate, (2), and z->0 give the result. The full fixed-strength canonical value itself remains open.

## 6. Independent finite controls and limits of interpretation

Synthetic finite algebra only, NumPy with seed 20261227, 24 unequal complex orbit activities at three clock labels (5,7,9), common origin sampled by 8192 periodic trapezoid points, z=.22, Taylor series through j=18. Max pointwise difference between logs from direct enumeration product P/F and factored (3): 3.8e-15. Angular log mean -.002612659022508625, RHS of (4) -.002612659022508638; H1 .14945515247543217 versus direct sum .14945515247543223; H2/sum |t|^4 = .79521 (exact positivity bound >=.5). Evaluated D(.125),D(.25),D(.375): .1495768, .1499436, .1505616. Exact rational Stirling enumeration gives c1...c6 = 1,3/4,31/36,75/64,25231/14400,480641/172800. These are finite formula controls and no evidence for a native asymptotic slope.

The earlier log-track theorem controls a compensated, geometrically reconstructable soft part of this space, without evaluating the generic complement. There is no reason to infer (9)'s native d_0 or r_j from dilute geometry alone. The origin logarithm above is an auxiliary actual probe, not the physical local DLR residual and not a signed W6 termwise decomposition. No assertion is made for independent origins by clock, sigma-conditioned environments, negative fugacity excursions through zeros, or a full eigenvalue process.
