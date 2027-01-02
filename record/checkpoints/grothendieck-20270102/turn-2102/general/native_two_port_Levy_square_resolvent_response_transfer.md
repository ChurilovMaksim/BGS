# Exact cot-weighted spectral leakage and actual two-port Lévy-square resolvent response transfer

Independent antecedents: root5247ddc6 (marked spectral averaging and phase-averaged aperture stability, independently reviewed PASS), Pair73e8547d (normalized broad Gaussian full optical transfer and weighted moments, independently reviewed PASS). The new result is an exact singular-phase leakage estimate and an actual native joint second-moment response comparison for a FRESH port tested after a used physical rank-one reflection. It is not a stationarity or double-generator identity for arbitrary observables, and does not replace a used correlated port by an independent one.

## 1. Exact cot-Lévy leakage without truncation

In the notation of 5247ddc6 let U arbitrary, v normalized, V_phi=(I+(u-1)vv*)U, u=e^(i phi). Let Pi_L and Pi'_R be the old/new micro projections centered at independent uniform Theta, radii L/N and R/N, 1≤R≤L/2, L≤cN. The exact separated overlap formula there is
    |<e_i,f_j>|² = |u−1|² w_i tilde w_j/|z'_j−z_i|².
Multiply by the full cot measure dnu(phi)=dphi/(2sin²(phi/2)). The coefficient |u−1|² cancels its singularity EXACTLY, giving 2 dphi. The same positive origin coverage bound CR/N and exact uniform-phase marked averaging for the truncated chord denominator therefore prove
    ∫ dnu(phi) E_Theta ||(I−Pi_L)Pi'_R||_HS² ≤ C R/L.          (1)
No small-pulse truncation is needed for this leakage itself. The point phi=0 is irrelevant to the integral and its leakage is zero. This also applies conditionally to any fixed v or any port law independent of the origin.

For the actual aperture defect E=P/a−I the difference of compressed covariances obeys
    ∫ dnu E_Theta ||Pi'_R E Pi'_R−Pi'_R Pi_L E Pi_L Pi'_R||_HS²
        ≤ C R/(a² L).
The old compression term itself must NOT be integrated against the infinite cot measure; it is the difference/response that is square-integrable. Likewise for a fresh Gaussian x of covariance P/(aN), independent of the used pulse,
    ∫ dnu E_(Theta,x) N ||Pi'_R x−Pi'_R Pi_L x||² ≤ C R/(a L)
by positive covariance order and (1). For isotropic Gaussian replace a by 1. These are exact response estimates, not a phase-averaged probability-law assertion with an infinite measure.

## 2. Exact two-port optical resolvent increment and its Lévy response Gram

At each fixed probe w=e^-h/N e^-i(Theta+offset/N), h>0, write R_w=(I−wU)^-1, B_w=R_w−I. Used normalized port v defines b_w^v=v*B_w v, H_w^v=1+2b_w^v. A second normalized port x is fresh, independent of the used port and its pulse phase. Define the actual increment of its resolvent response under the used pulse
    Delta_w^x(z)=x*[B_w(V_phi)−B_w(U)]x,  z=cot(phi/2).
Sherman–Morrison on the exact rank-one perturbation gives
    Delta_w^x(z)=2i A_w/(z−iH_w^v),
    A_w=(x*R_w v)(v*B_w x).                                  (2)
No spectral simplicity, local count bounds, or normalizing an unnormalized real reflector is used. Since Re H_w^v>0, the full response Gram at any ordered probe pair is
    ∫_R Delta_w^x(z) overline(Delta_(w')^x(z)) dz
         = 8pi A_w overline(A_(w'))/(H_w^v+overline(H_(w')^v)).   (3)
This is residue integration of two simple poles in opposite half-planes, including the coinciding-probe case with denominator 2 Re H. The integral is absolutely convergent for every finite source and both normalized ports. The common Hilbert gauge cancels in the denominator of (3). In particular the diagonal is nonnegative 4pi |A_w|²/Re H_w^v.

Let F0 be any of the fixed positive unmarked ratio multipliers of 73e8547d, determined by U,Theta and independent of both ports. All expectations below include the sole common origin; used/fresh ports are actual independent auxiliary draws before the pulse. We prove that the entire finite Gram of expected F0-weighted responses (3) for two normalized broad physical Gaussian ports agrees to o(1) with that for two independent Haar ports.

## 3. Fresh-port conditional comparison, using actual old local relative QE

Put M=P/a, C=M/N, trace C=1, ||C||≤C0/(aN), aN→∞. Require the actual relative QE eta_N as in 5247ddc6, with the slightly stronger rate eta_N/a³→0 (satisfied by the maintained inverse-log gain and a=log^-o(1)N), and existence of a scale L→∞ with
    LT/N→0,  sqrt(L) eta_N/a→0, 1/(a² sqrt(L))→0.
The actual aperture scales provide such L (equivalently a^-4≪L≪a²/eta_N² with short-time margin).

Fix the used v and origin. For each probe let
    alpha_w=sqrt(1-|w|²) R_w v,
    beta_w=sqrt(1-|w|²) B_w* v.
Then ||alpha_w||²=Re H_w^v, ||beta_w||²=|w|² Re H_w^v. For a finite fixed probe list all their spectral squared norms are comparable up to fixed constants to the reference positive marked Poisson density H=Re H_ref^v, and their outside-Pi_L squared norms are bounded by C H_out, its positive reference tail. These are exact scalar Poisson kernel comparability estimates, including adjoint and cross fields, since R*R=Re[(I+wU)(I-wU)^-1]/(1-|w|²). No derivative of the long dynamics is involved.

For any two of these vectors alpha,beta, spectral compression and Cauchy give
    |alpha* (M-I) beta|
      ≤ C ||Pi_L(M-I)Pi_L||op H + C a^-1 sqrt(H_out H).       (4)
Use the exact original weighted local aperture bound E_Theta||Pi_L(M-I)Pi_L||HS²≤C L eta_N² from 5247ddc6. For the used normalized broad port the weighted moment E F0 H²≤C was proved in 73e8547d; Haar used port obeys the same. In either case E H_out≤C/L by origin integration and normalized port trace. Thus
    E F0 |alpha* (M-I) beta|
      ≤ C sqrt(L) eta_N + C/(a sqrt(L)).                     (5)
This holds for the actual used port; its covariance need not commute with the old eigenbasis.

For an unnormalized fresh Gaussian x with covariance M/N, the conditional Wick mixed moment E_x[A_w overline(A_(w'))] is the sum of two products of its bilinear covariance forms:
    [ (beta_w* M alpha_w)(alpha_(w')* M beta_(w'))
       + (alpha_(w')* M alpha_w)(beta_w* M beta_(w')) ]
       / [N²(1-|w|²)(1-|w'|²)].
The corresponding isotropic Gaussian uses M=I. Denominator here is bounded above/below by constants depending on probe heights. Each bilinear form has magnitude ≤C H/a (or C H for M=I). The denominator in (3) has real part at least c H. Subtract the Wick products and use (4)–(5) to conclude that their expected F0-weighted Lévy Gram difference is bounded by
    C [sqrt(L) eta_N/a + 1/(a² sqrt(L))] = o(1).             (6)
All conditioned quantities in this calculation are defined at the OLD spectrum, and no assumption on a perturbed Egorov theorem or independence of the used port's new marked weights is made.

Normalization of the fresh Gaussian is legitimate also for the COMPLEX cross moment. For C of trace one, lambda=||C||→0, use the exact positive norm tilt of 73e8547d:
    E[Z/S²] = ∫_0^∞ t det(I+tC)^-1 E_(C_t) Z dt,
    S=||x||², C_t=C(I+tC)^-1.
This holds for the complex degree-four Wick product Z by absolute Gaussian integrability and Laplace representation; alternatively use polarization. For every pair of vectors,
    |a*(C−C_t)b| ≤ [t lambda/(1+t lambda)] sqrt(a*Ca b*Cb),
by Loewner comparison and Cauchy. Thus the difference of the two Wick-factor expressions at C_t and C is bounded in absolute value by C t lambda times the product of the four original covariance standard deviations. Moreover E S^-2=1+O(lambda) (lower by Jensen and upper by the previous exact beta bound), and ∫_0^∞ t² det(I+tC)^-1 dt=O(1) by the same beta integral for lambda<1/3. It follows that replacing the unnormalized fresh complex Wick product by the normalized one incurs a relative-scale absolute error O(lambda) times that product of standard deviations; no false monotonicity of complex cross moments is used. In the present scaled bilinear forms this means after division by Re(H_w+bar H_w') an error O(lambda H/a²). The weighted expectation is O(lambda/a²)=O(1/(a³N))=o(1) at the actual aperture scale. The isotropic case normalizes exactly to Haar (also its standard Wick prefactor is N/(N+1)). Therefore (6) holds for the actual two normalized choices of fresh port.

## 4. Used-port comparison after replacing the fresh port by Haar

It remains to compare a broad used normalized v to Haar, with the fresh port now Haar and independent. The conditional expectation of (3) is the explicit finite continuous-field function obtained from the two Wick products in §3 with M=I and exact Haar factor N/(N+1). The fields alpha_(w')*alpha_w, beta_(w')*beta_w, alpha_(w')*beta_w are spectral weighted forms of the used v. Each normalized kernel is a product of two fixed resolvent kernels times sqrt(1-|w|²)sqrt(1-|w'|²). By Cauchy pointwise in the spectral variable, its absolute kernel is bounded by C times the reference marked positive Poisson density kernel. It is thus integrable after angular origin averaging, with microscopic tails O(1/R), uniformly in N. On the bounded micro band its unfolded kernel converges to the corresponding bounded explicit function of local phase, so the exact near-band Gaussian coupling of Wick338930/73e8547d applies to these additional fixed complex fields, not just the original Herglotz list. The denominator H_w^v+overline(H_(w')^v) uses only their real parts and their imaginary difference, already gauge-free fields. A common shift of the absolute gauge cancels exactly.

On a compact set of bounded real reference H the whole conditional Haar Gram function is continuous on the admissible field closure, including H=0. Indeed all numerator field products are O(H²), and denominator real part ≥cH by uniform positive-kernel comparability. Extend the value at H=0 by zero; convergence follows from the O(H) envelope. One may use a bounded continuous extension from this closed admissible subset (or perform the cutoff H≥delta and then use the O(H) error at H<delta). Actual used-port normalized field coupling and tightness thus give the same expected F0-weighted compact Gram in the broad and Haar cases. The weighted second moment E F0 H²≤C provides uniform integrable remainder C/K for the O(H) envelope on H>K. This avoids unbounded field convergence without UI.

Combining §3 and §4 for each fixed probe pair gives
    E_(Theta,v_broad,x_broad) F0 ∫ Delta_w^x overline(Delta_(w')^x) dz
       − E_(Theta,v_Haar,x_Haar) F0 ∫ Delta_w^x overline(Delta_(w')^x) dz →0.  (7)
All ports are independent of each other and the origin before the single used pulse. The pulse is then exactly the physical normalized used-port rank-one reflector. Equation (7) concerns the same fresh port measured before and after that used pulse, integrated in the full singular cot measure. It is a genuine two-port, cross-probe, second-moment optical response comparison from the actual old local QE.

## 5. Scope

This result does not compare the complete twice-iterated nonlinear cot generator without further estimates: an arbitrary product/second derivative of a detector may contain additional F0 evaluated at the perturbed spectrum and nonlinear denominators needing separate optical bounds. It also cannot be applied to an inverse pulse with the already used port in place of independent fresh x. It provides exact square-integrable spectral leakage and a finite-list physical response Gram, strengthening the available tools for a true microscopic detailed-balance proof. No stationarity, unmarked canonical pair value, or J2 closure is claimed.
