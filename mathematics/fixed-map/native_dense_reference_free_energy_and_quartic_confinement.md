# Actual integrated dense deletion: logarithmic free energy, Gaussian centre and quartic traceless confinement

**Registry:** BGS-TRACE-1590.


**Scope.** This is an evaluated consequence for the COMPLETE equal-clock opposite-charge-deleted small-source factorial gas in the actual native finite circular beta-two heat bath. It improves its generic pointwise O(N/log N) log-loss to an O(log N) integrated log-loss unconditionally, with an explicit exponent and tight remainder in uniform-origin probability. Along any sequence of genuinely divergent native band energy it also gives a universal total-variation scaling limit for that *modified* resampler. Neither native divergence nor boundedness is asserted. In particular the bounded-energy regime remains fully compatible with CUE and with no such contraction. This does not claim the modification describes the original local law or prove its DLR residual.

## 1. Set-up and statements

Use the true W6 primitive scalar, repetitions and actual physical roots as in native_unmarked_hard_box_physical_gibbs_endpoints.md §§1,6,7 (TRACE-1215,1237), with the exact canonical dense once-counted quotient R(s,y,z)=F_all/F in its Eq.(20). Let C=[5/4,7/4], g real continuous bounded, y0=0, I=(-a,a), 0<a<2/7. Fix J>=1 and any fixed nonzero real source z so small that sup_{n<=J,y in I^n,m/N in C}|z A_m(y) Tr(U_N^m)|<=kappa<log 2 with slack, where A_m=g(t)B_y(t)/m and B_y(t)=sum_j(e(-t y_j)-1). This holds, e.g., if 2pi |z|J a ||g||_infty<kappa. For sufficiently short intervals this explicitly includes unscaled z=1,g=1. The source must be small on the ENTIRE bounded-count trial fibre to infer positivity without absolute values. Let

 S_N=sum_{m/N in C} g(m/N)^2 |Tr U_N^m/N|²,   D_N=1+S_N.

Native TRACE-651 gives S_N=O_g(N/log N), although unitarity alone gives O_g(N) and already suffices for the improved integrated bound. If S_N>0 put mu2_N=(1/S_N) sum t² g(t)^2|Tr U_N^m/N|² in [(5/4)²,(7/4)²]. Denote the actual count on the translated interval by n_s and the unmodified normalized physical circular reference by K_s. Define Z_s=E_{K_s}R(s,y,z) on 1<=n_s<=J; count 0 gives Z_s=1. Then
  1_{1<=n_s<=J} [log Z_s + (n_s²+1)/4 log D_N] = O_{P_s,I,J,g,z}(1),          (A)
i.e. tight under uniform origin even for N-dependent spectra as here. The assertion is a BAD-ORIGIN probability statement, not an unconditional probability claim under conditioning on an arbitrarily rare n. It implies the corresponding conditional version whenever the bounded event has probability bounded below. A deterministic integral estimate on all bounded nonempty fibres is
  E_s 1_{1<=n_s<=J} |log Z_s| <= C_{I,J,g,z} log(2+N).                        (B)
On S_N bounded the stronger pointwise C^{-1}<=R<=C holds for all bounded-count origins and all such y. On S_N->infty a precise scaling law is given in §5. The constants can depend on fixed z!=0 (no uniform decay at zero source is claimed).

## 2. Two-sided trial-coordinate shape from the actual complete dense quotient

The exact physical W6 dense product and same-sign cap give on the stated cone, per clock,
  log R_m= sum_O |x_{mO}|² + log[1-|1-exp(-b_m)|²]+O(poly(N)e^{-cm}),
  b_m=-z A_m(y)e(-ms/N)Tr U_N^m,
where x_{mO}=-z A_m(y)e(-ms/N)b_O^(W6) is the individual plus activity. More precisely this follows from (20),(21): replace H_m=prod_O(1+x_{mO}) by exp(b_m) by the true same-sign quadratic cap and the exponentially small higher one-site terms, and use the exact repeat error. Its sign/conjugation convention is immaterial here. The denominator term is O_J(1) after summing and NONNEGATIVE; in fact it is <=C sup_{t in C}|B_y(t)|² by sum_{O:d=m}|b_O|²<=C m. Small cone ensures all trial R positive and |1-exp(-b)|^2 bounded strictly below 1. On |b|<=kappa<log 2,
   c_kappa |b| <= |1-e^{-b}| <= C_kappa |b|.
For the lower bound (1-e^-b)/b is continuous and never zero on this closed small disk; the other zeros are 2pi i times nonzero integers. Use -log(1-u) between u and C_kappa u. Therefore
  C^-1 exp(-C sum_m |b_m|²) <= R(s,y,z) <= C exp(-c sum_m |b_m|²)              (C)
with fixed constants. No per-clock independence is needed; tails/zeros outside this cone cannot be included.

Let P=sum y_i, Q=sum y_i². Uniformly t in C and y in I^n,
   c (P²+Q²) <= |B_y(t)|²/t² <= C(P²+Q²).                                   (D)
In fact -Re B_y=sum_i(1-cos(2pi t y_i)) is between positive constant multiples of Q, since |2pi t y_i|<pi, t bounded away from 0. Im B_y=-2pi t P+O(Q) by the bounded quadratic Taylor remainder on this compact range. Together these imply both directions, including cancelling first-order shifts in symmetric candidate tuples; merely estimating |P| alone would miss the repulsive quartic directions. Since sum_m |b_m|²=z² S_N integral |B_y(t)|²/t² dnu_N(t) with the actual positive weights defining mu2_N, (C) bounds R by fixed multiples of exp[-c S_N(P²+Q²)] above and the analogous lower with a larger constant.

## 3. Actual physical exterior: tight force and curvature under one common origin

Let d_N denote shortest unfolded circular distance, f_N(v)=log|2 sin(pi v/N)| and let l_s(y)=sum_{u outside s+I}[f_N(s+y-u)-f_N(s-u)]. Every exterior root has d=d_N(s,u)>=a. Define
  H_s=sum_{out} (pi/N) cot(pi(s-u)/N),       K_s=sum_{out} d_N(s,u)^(-2).
At every nonendpoint origin, on all of I, l_s(y)<=H_s y by concavity of log|sin| on intervals avoiding its zeros. On |y|<=a/2 the reverse l_s(y)>=H_s y-C y² K_s follows by Taylor and f_N''=-(pi/N)^2 csc²(pi v/N), bounded in absolute value there by C/d². Haar Fubini with exactly N labels gives E_s K_s<=C/a and E_s |H_s|<=C_a log(2+N) by the triangle bound integral of 1/d from a to N/2 per label.

In fact H_s is tight in probability on n_s<=J, uniformly in N and the deterministic input configuration, with an elementary exact full-force argument. For unit labels lambda_j set H(w)=N^-1 sum_j (lambda_j+w)/(lambda_j-w) on the disk: Re H>0 and H(0)=1. B(w)=(H(w)-1)/(H(w)+1) maps disk to disk and B(0)=0. On the boundary away from the finite set of labels H is purely imaginary, so |B|=1 a.e. Boundary moments of B^k equal B(0)^k=0 for positive k, by boundedness and the analytic mean-value theorem; conjugation handles negative k. Thus B at Haar boundary has exactly uniform circle law, hence H has the standard imaginary Cauchy boundary law. Direct substitution H(e( s/N))=i N^-1 sum_j cot(pi(s-u_j)/N) fixes the harmless sign. The full physical cot-force has EXACT real Cauchy law of scale pi. On n_s<=J and min_j d_N(s,u_j)>=eta, the inside subtraction has magnitude <=C J/eta. The excluded collar has probability <=2eta by union bound and Fubini. Taking eta proportional to J/T and using the direct Cauchy tail yields P_s(n_s<=J,|H_s|>T)<=C(J+1)/T for large T. This step uses no native density hypotheses and is stronger than the O(log N) expectation obtained from the truncated absolute sum. It includes coincident physical labels.

Normalize the exact interior Vandermonde by replacing each physical circular pair-chord by (N/pi)|sin(pi(y_i-y_j)/N)|. The product squared, V_NdM(y), is within constant factors of Delta(y)^2=prod_{i<j}(y_i-y_j)^2 uniformly on I^n, for n<=J. The removed scalar and 2n L_s(0) are trial independent. Hence the physical unnormalized reference density may be taken as
  q_s(y)=V_NdM(y) exp(2 sum_i l_s(y_i)).
Globally q_s(y)<=C exp(C|H_s|) Delta(y)^2, and on the central cube |y_i|<=a/2 it is >=c exp[-C(|H_s|+K_s)] Delta(y)^2. In particular its normalizer (using a fixed central separated box for the lower bound) lies between exp[-C(1+|H_s|+K_s)] and exp[C(1+|H_s|)]. These do not assert the force is pointwise bounded at all origins.

## 4. Correct power, with proof on bounded nonempty fibres

For fixed 1<=n<=J split mean and traceless coordinates y=(P/n)1+v, sum v_i=0. Then Q=P²/n+||v||² and Delta(y)=Delta(v). On the bounded cube,
   P²+Q² >= P²+||v||⁴,
and at bounded P,v it is at most a fixed multiple of this quantity. In orthogonal traceless Lebesgue volume dy=dp dvol(v)/sqrt(n) for p=P. In both upper and lower integrals, width in P is D_N^-1/2, in each of (n-1) traceless directions D_N^-1/4. The Vandermonde squared is homogeneous of degree n(n-1) in v, yielding scale D_N^(-n(n-1)/4). Precisely, the integral over I^n of Delta² exp[-cS_N(P²+Q²)] is <=C D_N^(-(n²+1)/4) by extending the upper scaled domain to all of R^n when S_N>=1, and by compactness when S_N<=1. For the lower bound on the central cube integrate over any small fixed scaled P interval and a fixed open patch of traceless vectors with distinct coordinates, such that for every D>=1 the corresponding y_i stay in [-a/2,a/2]. The Vandermonde is bounded below on this patch; the exponent is bounded below by a finite constant. For n=1 take no v, Delta=1. Thus the same D power is a lower bound with changed constant.

Equations (C),(D) and the true-reference estimates give for every bounded nonempty fibre
  |log Z_s+(n_s²+1)/4 log D_N| <= C(1+|H_s|+K_s).
This proves (A),(B), including the exact E_s|H_s| logarithmic estimate and unitarity S_N<=C N. Either the existing native all-start cap or the trivial latter bound suffices for O(log N). In contrast (22) of the parent hard-box draft bounds pointwise trial log distortion only on scale S_N, which need not be logarithmic from any native known input.

## 5. Conditional-in-energy universal TV profile of the modified native candidate law

If S_N->infty along a subsequence put
   p=sqrt(S_N) sum_i y_i,    v=(S_N mu2_N)^(1/4)(y-mean(y)1),    sum_i v_i=0.
Let K_s^all have density R q_s/Z_s/ integral(q_s), equivalently density R q_s normalized by its own mass. On every fixed n>=1 bounded-count event, the total-variation distance in these coordinates to the probability density
    C(n,z) exp[-4pi² z² p²-4pi^4 z² ||v||⁴] Delta(v)² dp dvol(v)            (E)
tends to zero in uniform-origin probability, in the precise sense P_s(n_s=n, TV>epsilon)->0. If P_s(n_s=n) is bounded below, this is also conditional-in-probability on that count. For n=1 omit v. The Gaussian mean coordinate and traceless quartic Coulomb coordinates are independent in this limiting law. The radial variable (4pi^4 z²)||v||⁴ has Gamma shape (n²-1)/4 for n>=2, with uniform angular density tilted by Delta². This concerns the mathematically explicit graph-deleted reference, not the actual unmodified eigenphase law.

**Local expansion.** On bounded scaled p,v, uniformly t in C, Taylor expansion gives
  sqrt(S_N) B_y(t)=-2pi i t p-2pi² t² mu2_N^(-1/2)||v||²+o(1).
The error on a fixed scaled compact is o(1) since sqrt(S) sum|y_i|³=O(S^-1/4), and the mean's contribution to sum y_i² is O(S^-1). The leading cross term in the modulus S|B_y(t)|² vanishes (pure imaginary/real). Integrating it against nu_N(t)/t², the actual t² mean is precisely mu2_N; thus sum_m |b_m|² -> z²[4pi² p²+4pi^4||v||⁴], uniformly on scaled compacts. Also max |b_m|=O(S^-1/2) there by physical unitarity (and bounded t,g). Consequently
  sum_m log[1-|1-e^(-b_m)|²]= -sum_m |b_m|²+o(1)
by cubic Taylor using max |b_m| sum|b_m|²=o(1), without any origin average. The denominator sum of (21) is O(sup |B_y|²)=O(1/S) here, and all W6 same-site/trace-repeat errors are exponentially small uniformly. It follows R tends uniformly on scaled compacts, uniformly even in s there, to the exponential factor (E). On events |H_s|+K_s<=L the exterior variation sum is O_{L,n}((|p|+||v||²)S^-1/2) there, so exp(2 sum l_s)->1 uniformly. The normalized circular repulsion scales to Delta(v)²; factors from volume, constant Vandermonde normalization and mu2_N cancel in the normalized probability.

**Tails and normalization.** On bounded-force events with n<=J, (C),(D), linear upper bound sum l_s<=H_s sum y_i and central lower bounds above give a common integrable scaled upper envelope C_L Delta(v)² exp[-c(p²+||v||⁴)] for large N, including candidates near boundary; mu2_N is in a fixed positive bounded interval. A small fixed separated central scaled open box supplies a positive lower bound after removing the common powers. Dominated convergence therefore gives uniform total-variation convergence on the bounded-force event, by integrating the uniformly convergent compact densities plus the uniform tail. Let L->infty using the actual tightness from §3 to obtain the probability version. No assumption on rare large-count origin fibres (or on any limiting physical intensity) has entered.

## 6. Finite independent controls

For 47 synthetic circle labels including 13 coincident and another 7 coincident, 100000 equally spaced origins offset from poles gave empirical P(|N^-1 sum cot|<=t) at t=.25,1,3 respectively .155950,.499990,.795170 versus the exact Cauchy 2 atan(t)/pi=.155958,.500000,.795167. Separate n=2 flat-exterior continuum probe of the *full trigonometric B_y* at t=1.5, z=.2, a=.18 and 270x270 Gaussian quadrature after the scaled rotation: the ratio of S^{5/4} times the Vandermonde² soft Gaussian-deficit integral to its predicted Gaussian/quartic integral was 1.09067,1.00813,1.000254,1.00000254,1.000000025 for S=1e3,1e5,1e8,1e12,1e16. This checks anisotropic algebra, not the actual native energy or the limiting physical resampler. The exact source and signed graph identities are in native_unmarked_hard_box_physical_gibbs_endpoints.md, independently audited in the accompanying private report.

## 7. Sharpened unconditional integrability (no new native assumptions)

The probability residual in (A) is uniformly bounded in every L^p(P_s), 0<p<1: the pointwise proof bounds it by C(1+|H_s|+K_s) on the bounded nonempty count event, and the proved weak-L¹ force tail together with E K_s<=C gives this fractional moment bound. Further,
    E_s 1_{1<=n_s<=J} |log Z_s| <= C_{I,J,g,z} log(2+S_N).                    (F)
Indeed in addition to the force/curvature estimate, (C),(D) on the compact trial cube give exp[-C(1+S_N)]<=R<=C at every candidate independently of s, hence |log Z_s|<=C(1+S_N). Intersect with the previous bound: the contribution of the force can be truncated at O(1+S_N) for this estimate, whose expectation is O(log(2+S_N)) by the weak-L¹ bound. Curvature has bounded expectation. This refines, and in particular implies, (B). No L¹-uniform bound on the untruncated force or on the residual in (A) is assumed.
