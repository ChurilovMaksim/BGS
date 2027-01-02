# Positive optical pair defect implies the exact closed finite wave identity

**Independent alternative proof, with exact prior attribution.** The limiting one-ratio scalar uniqueness and equivalent finite complementary-clock identity are already registered BGS-TRACE-2612 (mathematics/fixed-map/gauge_free_levy_scalar_stationarity_by_exact_harmonic_mean.md, gauge_free_levy_two_hole_harmonic_mean.md, and the referred radial wave note). This source derives that SAME identity directly from the positive two-label variance and Dirichlet integral of 2650ced673ddc28e15b04c4c51632e260a3ca0c1e4854c8f6ea31d2f71656cb4, without secular characters or signed complementary clocks. It adds an explicit finite hyperbolic factorization, finite scalar uniqueness, and elementary rectangular residual inversion. No new claim to the already known scalar conclusion, and no native stationarity or pair UI claim.

## 1. Exact deterministic reduction of the positive pair kernel to derivatives

For fixed h<H let s=e^-h/N, r=e^-H/N and L(h,H)=E_Theta F_(s,r) with F as in 2650ced6. For a deeper height ell≥H write rho=e^-ell/N. At each origin put D_t(i)=|1−t ζ_i|², S_t=Σ_i 1/D_t(i), Z_t=Σ_i ζ_i/D_t(i), and H_t^tot=Σ_i (1+tζ_i)/(1−tζ_i). Thus Re H_t^tot=(1−t²)S_t and
    2t Z_t=(1+t²)S_t−N+i Im H_t^tot.

The positive pair kernel of the exact Dirichlet defect formula (7) of 2650ced6 is
    P(s,rho)=Σ_(i<j) |ζ_i−ζ_j|²/[D_s(i)D_s(j)D_rho(i)D_rho(j)].
With a_i=1/[D_s(i)D_rho(i)], one has P=(Σa_i)²−|Σa_i ζ_i|² exactly.
Let c0=(1−rho/s)(1−rho s)>0. Since D_rho=(rho/s)D_s+c0,
    Σa_i=(S_s−(rho/s)S_rho)/c0,
    Σa_i ζ_i=(Z_s−(rho/s)Z_rho)/c0.
The two displayed identities for Z_t therefore imply
    4(s−rho)²(1−s rho)² P
       = 4 gamma_(s,rho) Re H_s^tot Re H_rho^tot − |H_s^tot−H_rho^tot|²,
    gamma_(s,rho)=(s−rho)²/[(1−s²)(1−rho²)].                 (1)
For detail the real difference of squares is
    (2s S_s−2rho S_rho)²
     −[(1+s²)S_s−(1+rho²)S_rho]²,
whose diagonal terms are −(1−s²)² S_s² and −(1−rho²)² S_rho², and cross coefficient 2[(1−s rho)²+(s−rho)²]. Since (1−s²)(1−rho²)=(1−s rho)²−(s−rho)², this is the real part of (1). The imaginary square completes it. No approximate microscopic kernel or density assumption occurs.

The exact logarithmic derivatives of F_(s,rho) are ∂_h log F=Q_h and ∂_ell log F=−Q_ell, where Q_t=Re H_(e^-t/N)^tot/N. In particular
    E F Re H_s^tot Re H_rho^tot = −N² L_(h ell).
For simultaneous common height shift t, ∂_t log F=(Re H_s^tot−Re H_rho^tot)/N. Also ∂_Theta log F=−(Im H_s^tot−Im H_rho^tot) in the chosen origin convention. The log ratio is harmonic in the common radial logarithm and angle, since it is the real part of an analytic nonvanishing determinant ratio; the normalizing radius power is constant under common height shift. Therefore
    (∂_t² + N^-2 ∂_Theta²) F
       = F [(∂_t log F)²+N^-2(∂_Theta log F)²].
Angular integration gives exactly
    (∂_h+∂_ell)² L = N^-2 E F |H_s^tot−H_rho^tot|².
Consequently
    E_Theta F_(s,rho) P(s,rho)
       = N²/[4(s−rho)²(1−s rho)²] B(h,ell),                 (2)
    B(h,ell)=−4 gamma L_(h ell)−(∂_h+∂_ell)² L ≥0.
The nonnegative B is the actual positive spectral pair production, not a sign assertion about the individual mixed derivative. Every derivative here is at a finite unitary and strictly separated positive heights.

## 2. Closed finite Volterra relation and differential identity

Insert (2) in the exact positive Dirichlet pair-defect integral of 2650ced6 and change radius rho to ell. Write
    gamma=gamma_(s,r),
    k0=1+2gamma,
    A(h,H)=k0 L_h+L_H,
    c(h,H)=(s−r)²(1−s r)²/[4 r(1−r²)],
    K(h,ell)=rho(1−rho²)/[(s−rho)²(1−s rho)²].
The exact optical generator J(h,H) then obeys the CLOSED scalar identity
    A(h,H)−J(h,H)/(2pi) = 2 c(h,H) ∫_H^infty K(h,ell) B(h,ell) d ell.    (3)
All source terms are now derivatives of a single scalar L on the open wedge. At finite N the tail converges by the original positive integral and the bounded radial r→0 factors. Differentiating at the lower endpoint is legitimate at separated heights; the integrand is continuous locally, and tail is finite. Since c(h,H) K(h,H)=1/4 exactly,
    ∂_H [A−j] − (∂_H log c)[A−j] = −B(h,H)/2,  j=J/(2pi).   (4)
Expanding B=−L_hh−L_HH−2k0 L_hH cancels all L_hH terms. The exact finite residual wave equation is
    L_HH−L_hh
      +2(∂_H k0−k0 ∂_H log c)L_h
      −2(∂_H log c)L_H
      = 2[∂_H j−(∂_H log c)j].                             (5)
This derivation used only the positive Dirichlet variance, actual determinant identities and classical analytic harmonicity, not the character harmonic mean. Equation (5) is an identity for arbitrary finite U, not a generator-zero statement.

## 3. Exact hyperbolic integrating factor (finite N)

Use dimensionless a=h/N,b=H/N, x=b+a,y=b−a. Put X=sinh²(x/2), Y=sinh²(y/2), Delta=X−Y=sinh a sinh b, and
    G=XY/(X−Y).
Direct radial algebra gives
    k0=(X+Y)/(X−Y),
    c=2 e^-2a XY/sinh b,
    c/G=2 e^-2a sinh a,
hence ∂_b log c=∂_b log G at fixed a. In x,y the homogeneous left side of (5), multiplied by N², is
    4[L_xy + A_x^coef L_x+A_y^coef L_y],
    A_x^coef=(k0_b−(k0+1)(log c)_b)/2=−G_y/G,
    A_y^coef=(−k0_b+(k0−1)(log c)_b)/2=−G_x/G.
For the last equalities use k0_b=2(XY'−YX')/(X−Y)² and X'−Y'=coth b (X−Y). Since 1/G=1/Y−1/X is already separated, the homogeneous expression equals 4G (L/G)_xy exactly. The right side in these coordinates is 2N G ∂_b(j/G), giving
    (L/G)_xy=(N/2)∂_b(j/G).

Return to original coordinates x0=H+h, y0=H−h, and set
    mathcalK_N(x0,y0)=4N² G(x0/N,y0/N)
                 =4N² sinh²(x0/(2N)) sinh²(y0/(2N)) /
                         [sinh²(x0/(2N))−sinh²(y0/(2N))].
We obtain
    ∂_(x0)∂_(y0)(L/mathcalK_N)= (1/(4pi)) ∂_H(J/mathcalK_N).  (6)
Here ∂_H at fixed h acts as ∂_(x0)+∂_(y0). In prior TRACE2612 coordinates a0=y0/2,b0=x0/2, identity (6) becomes
    (∂_(a0)+∂_(b0))(J/mathcalK_N)
       =2pi ∂_(a0)∂_(b0)(L/mathcalK_N).
This is precisely the registered finite harmonic-mean identity, with the same positive k coefficient mathcalK_N=N² k_N. Subtracting the Haar reference from L is equivalent because that reference solves the homogeneous equation, as below. The new proof is a positive spectral-pair proof of that same known exact identity.

## 4. Scalar uniqueness at finite N, including impossibility of exact deterministic stationarity

If J≡0 for all separated co-radial heights of a finite unitary/averaged spectral law, equation (6) has the general smooth solution
    L(h,H)=[X f(y)−Y g(x)]/(X−Y),
with x=(H+h)/N, y=(H-h)/N and X,Y as above. Indeed L/G has zero mixed derivative on connected x>y>0, hence separates. At x↓y>0 (h↓0), the universal bound 0≤L≤1 forces f(y)=g(y). There is a harmless ambiguity of adding the same constant multiple of sinh²(t/2) to f(t) and g(t), which leaves L unchanged.

At every FIXED finite N, the common broad boundary h→∞ with y=(H-h)/N fixed gives L→e^-Ny directly: radii tend to zero and the determinant ratio tends to one, uniformly all spectra of that dimension. Fixing the harmless ambiguity by this boundary gives exactly f(y)=e^-Ny. Thus
    L(h,H)=(r/s)^N [1+gamma_(s,r)(1−s^(2N))].
This is exactly the finite Haar positive single ratio, obtained here without a character calculation. Haar does satisfy the generator-zero premise by unitary invariance. The uniqueness concerns the scalar ratio function, not identification of the full ensemble by it.

For a SINGLE deterministic finite spectrum with N≥2, this all-height exact stationarity cannot hold. Expanding in d=H-h at zero at that fixed N, the coefficient of d² in this forced L gives
    E_Theta Q_h²=1+(2/N²) s²(1−s^(2N))/(1−s²)².
But exact Fourier Parseval gives E Q_h²=1+(2/N²)Σ_(m≥1) s^(2m)|Tr U^m|². Equality for all 0<s<1 forces |Tr U^m|²=min(m,N) coefficientwise. Compact torus recurrence gives arbitrarily large integer clocks m with all eigenphases' m-th powers arbitrarily close to one (simultaneous approximation or powers in their compact group closure), so a subsequence tends to N²>N. Contradiction. Thus exact finite deterministic optical stationarity is impossible, though asymptotic local stationarity may hold and is not ruled out.

## 5. Diffusive-scale limit, distributional passage, and component intensity boundary

On fixed positive separated original heights,
    mathcalK_N→ k=(H²−h²)²/(4hH) = x0² y0²/(x0²−y0²)
smoothly on compact sets. The actual F positive damping controls all its fixed radial derivatives there: derivative kernels at nearby positive heights are bounded by fixed multiples of the positive reference Poisson density, and each derivative of F is bounded by a fixed polynomial of that density times its exponential damping. Hence the L_N family is locally precompact in smooth topology. Alternatively distributional passage suffices: the ratio is bounded by one and the J_N values are locally uniformly bounded by the optical production tail/control of 73e8547d (or the explicit γ upper bound above). If actual J_N→0 for every fixed separated positive h,H, dominated convergence on compact test functions sends (6) to
    ∂_(x0)∂_(y0)(L/k)=0,
without differentiating an o(1) generator error and without exchanging the infinite Volterra integral with N→∞.

Thus L=[x0² f(y0)−y0² f(x0)]/(x0²−y0²), bounded h↓0 again identifying the two functions. Along any realizable stationary rooted weak point-process limit of finite mean intensity ≤1, the common broad boundary at fixed contrast y0 is L(h,h+y0)→E exp(−y0 Lambda), Lambda its component intensity. For completeness the finite positive ratio is exp(−∫_h^(h+y0) Q_t dt); for fixed positive heights this converges in law/mean to the line Poisson-field expression by local weak convergence and exact first-moment integrable tails. At broad h the stationary ergodic theorem for the positive Cauchy kernel gives Q_(h+t)→Lambda in L1 for bounded t, using finite mean intensity and the positive approximate averaging kernel. The bounded exponential then gives the stated boundary. Removing the harmless f(t)+C t² ambiguity, one obtains
    L(h,H)=[(H+h)² E e^(-(H-h)Lambda) −(H-h)² E e^(-(H+h)Lambda)]/(4hH).
This is the registered Sine-component-intensity-mixture one-ratio law. Density-one components imply the Haar/Sine scalar with Lambda=1. The proof does not identify a full joint point process from this scalar alone or recover lost intensity square integrability; the earlier registered further pair conclusions have their own hypotheses.

## 6. Exact rectangular residual inversion (no derivatives of small errors)

An elementary quantitative consequence of (6) is useful. In original x0,y0 coordinates write x=x0,y=y0, W=(L−L_Haar)/mathcalK_N and G0=J/mathcalK_N. Then
    4pi W_xy=(∂_x+∂_y)G0.
Integrate over the rectangle [x,X]×[y,x] for X>x>y>0 (take a small diagonal margin and then its limit). Since bounded L gives W(x,x)=0, obtain exactly
    W(x,y)=W(X,y)−W(X,x)
       +(1/(4pi)) {∫_y^x [G0(X,v)−G0(x,v)]dv
                        +∫_x^X [G0(u,x)−G0(u,y)]du}.         (7)
There is no diagonal singularity in these line integrals: as h↓0 at positive H, |J| is bounded by the coherent drift and γ∂_h L upper production, with ∂_h L≤E Q_h=1 and gamma=O(1/h); mathcalK_N grows comparably to 1/h. Thus G0 remains bounded near the characteristic diagonal on compact positive contrast ranges. At each fixed N, sending X→∞ makes both W broad terms zero and G0(X,v)→0; J decays exponentially in X/N by vanishing radii and bounded finite-N moments, so the remaining integral converges. Equation (7) gives exact scalar reconstruction from one-dimensional generator residual integrals. In asymptotic use keep X finite and control the broad boundary separately; no uniform tail interchange is needed. This is an elementary quantitative consequence of the registered harmonic-mean identity, now obtained from positive optical production.

## 7. Scope

The proof provides an independent sign-resolved derivation of the exact known scalar identity, finite integrating factor/uniqueness and optional residual inversion. The actual broad physical Gaussian generator comparison in 73e8547d gives a native implementation of J at fixed heights but no reason for J→0. Positivity inequalities alone do not force this (regular-clock strict gap in 9c8785cb), and even bounded damped generator stationarity does not invert directly to an unbounded canonical second moment without additional native UI/phase information (same companion). The central actual native stationarity or distinct-label J2 estimate remains open.
