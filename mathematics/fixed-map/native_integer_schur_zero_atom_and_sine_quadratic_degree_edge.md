# Sharp zero atom and Sine₂ quadratic lower-degree edge of the positive integer Blaschke Fourier probabilities

This companion to the positive integer Blaschke–Schur criterion concerns the **reference law** and sharp necessary consequences for the actual unmarked spectrum. The finite native integer-product degree probabilities have an exact constant term and one-site auxiliary Schur occupations. We identify the zero-frequency atom of their infinite stationary target under a subquadratic number-variance hypothesis; for Sine₂ the continuous positive-frequency mass has a sharp quadratic asymptotic at zero, even for arbitrarily many fixed positive integer shifts. This goes beyond a fixed logarithmic collar: under weak Sine₂ the literal native one-site occupation mean must converge uniformly throughout **every** sublinear degree collar, with no count factorial uniform integrability. This is a new target/reference calculation and conditional necessity, not an actual convergence estimate at the fixed pin.

## 1. Stationary inner phase without a fractional branch: genuine symmetric product

Let Ξ be a stationary random locally finite counting measure on R with intensity ρ<∞ and suppose
$$
               \operatorname{Var}\Xi([0,L])=O(L^{2-\delta}),\qquad L\ge1,\quad 0<\delta<2 .       \tag{1}
$$
If a stronger exponent is available, decrease δ to lie in this range. Local second moments follow at length one. No ergodicity of the process is assumed; (1) itself gives almost-sure deterministic asymptotic density ρ on both half-lines: along each geometric sequence of radii with ratio 1+1/k, Chebyshev and Borel–Cantelli give convergence of count/radius to ρ, and monotonic interpolation, then k→∞, proves it for all radii. Moreover the centered count discrepancies D_±(t)=Ξ([0,t])−ρt and Ξ([−t,0))−ρt satisfy \(\|D_\pm(t)\|_{L^2}=O((1+t)^{1-\delta/2})\); an atom at fixed 0 has probability zero by finite stationary intensity.

Fix a>0, b=a/(2π). For complex z in the closed upper half-plane define the symmetric product
$$
           \zeta_a(z)=\lim_{T\to\infty}\prod_{\substack{y\in\Xi\\ |y|\le T}}\frac{z+y-i b}{z+y+i b}.     \tag{2}
$$
The sign of y agrees with the Poisson-shift convention in the integer Blaschke criterion. This product is not normalized by a random arbitrary phase. We verify its existence and stationarity rather than assuming a principal log-determinant exists. For |y| large, uniformly at z in any compact subset of the closed upper half-plane, the branch log of the fraction near 1 is −2ib/y+O((1+y²)^{-1}); the latter tail is almost surely summable by finite intensity. The sum of leading terms over symmetric |y|≤T converges a.s. and in L² in its tail: the constant-intensity parts cancel and on each half-line the remaining integral of t^{-1} against dD_± converges by integration by parts. Explicitly D_±(T)/T→0 almost surely from density, and ∫_1^∞ |D_±(t)| t^{-2}dt is almost surely finite by the L² bound and Tonelli, with L² tail O(T^{-δ/2}) by Minkowski. This proves uniform convergence of the tail logarithms on each compact. Any finite central factors have no poles in the closed upper half-plane, and their zeros are harmless for the product. Thus ζ_a is analytic in the open upper half-plane, continuous on its boundary, bounded in modulus by 1, and unit modulus on the real axis.

The symmetric truncation in (2) is invariant in its limit under re-centering the process and horizontal coordinate by any fixed real s: changing the cutoff center by a fixed amount changes only O(1)-width strips at ±T, having o(T) points almost surely by the deterministic density just proved; their tail logarithms are O(1/T) each. The same proof is uniform on compact shift ranges. Therefore ζ_a(z+t) is a stationary random field under real translation. On the real line its normalized phase increment equals exactly the prior continuous phase probe: for every real t,
$$
                \zeta_a(s+t)\overline{\zeta_a(s)}
                   =e\left(\int_0^t R_{\Xi,a}(s+v)dv\right),                \tag{3}
$$
with c_a(y)=2a/(a²+4π²y²), R_{Ξ,a}(s)=∫c_a(y+s)Ξ(dy), e(u)=exp(2π i u). This holds for finite products by the direct factor derivative, and passes to (2) by compact convergence of the normalized factors and the absolutely integrable Cauchy derivative tails. No discontinuous phase unwrapping across a point is needed.

For fixed rational or real shifts s_j and nonnegative integer multiplicities d_j (D=Σ d_j≥1), set Z(z)=∏_j ζ_a(z+s_j)^{d_j}. It is the genuine stationary unit-modulus boundary random field whose spectral probability μ is exactly the positive integer criterion law (2) of the preceding theorem, now by (3). In particular
$$
       E[Z(t)\overline{Z(0)}]=\int e(t\xi)\mu(d\xi),\qquad \operatorname{supp}\mu\subset[0,\infty).      \tag{4}
$$
The support follows from the earlier analytic positivity theorem; alternatively use the Poisson extension and Cauchy–Riemann identity as below. The entire stationary process does not have to be ergodic.

## 2. Vertical phase limit, exact zero atom, and a quantitative small-frequency bound

For Y≥2b and any fixed shift s, the logarithm of each factor at z=s+iY has the branch near 1 given by
$$
  \ell_{s,Y}(y)=\log\frac{s+y+i(Y-b)}{s+y+i(Y+b)}
                =-\int_{Y-b}^{Y+b}\frac{i\,dv}{s+y+i v} .        \tag{5}
$$
The symmetric PV integral of ℓ_{s,Y} against Lebesgue measure is −2πb=−a: its imaginary part is odd about −s and contributes zero PV, while the real part from the integral is −∫ v/((s+y)²+v²) dv, with spatial integral −2πb. Its derivative in y is bounded in modulus by 2b/((y+s)²+(Y-b)²). Using the discrepancy of the process recentered at −s (stationarity gives the same L² bound) and integration by parts on the two half-lines, the centered logarithm in (2) therefore obeys
$$
    \log\zeta_a(s+iY)=-a\rho+\epsilon_{s,Y},\qquad E\epsilon_{s,Y}=0,
    \quad\|\epsilon_{s,Y}\|_{L^2}\le C\int_0^\infty
                  \frac{(1+t)^{1-\delta/2}}{t^2+(Y-b)^2}dt
              =O(Y^{-\delta/2}).                               \tag{6}
$$
Here the log is the sum of (5), not a principal branch of the product. The PV boundary terms vanish by the same discrepancy-density argument and their L² bounds; all remaining integrals are absolutely convergent in L², so the centered mean is indeed zero. The change of cutoff center is harmless as in §1. For fixed s_j,d_j put ε_Y=Σ d_j ε_{s_j,Y}; thus Z(iY)=exp(−aρD+ε_Y), with mean-zero error of the same order. Since |Z|≤1, Re ε_Y≤aρD always.

A bounded analytic function continuous on the boundary of the upper half-plane is the Poisson extension of its boundary values, by the usual harmonic uniqueness (map to the disk, where the possible point at infinity has harmonic measure zero). Thus Z(iY)=∫c_{2πY}(t) Z(t)dt pathwise. Using stationarity, Fubini, and the Fourier transform of this Cauchy kernel gives exactly
$$
             E|Z(iY)|^2=\int e^{-4\pi Y\xi}\mu(d\xi),          \tag{7}
$$
where (4) makes |ξ|=ξ. In particular as Y→∞ its limit is μ({0}). By (6), the left side tends to e^{-2aρD}, proving
$$
             \boxed{\mu(\{0\})=e^{-2a\rho D}.\quad}           \tag{8}
$$
For example no additional invariant phase randomization arises from the integer Fourier criterion, even for nonergodic processes with the deterministic intensity in (1). The actual inner phase itself has mean e^{-aρD}: EZ(z) is bounded analytic and horizontally stationary, hence constant, and (6) identifies this constant by the vertical limit. This also follows from Poisson extension and stationary expectation. The atom identity does not require independence of Z's field increments or of the shifted factors.

The quantitative version is immediate but stronger than weak convergence alone. Let u=2 Re ε_Y, so Eu=0, u≤2aρD, and E u²=O(Y^{-δ}). For every real u at most this fixed upper bound, 0≤e^u−1−u≤C u² by Taylor's integral remainder. Consequently
$$
 0\le \int_{(0,\infty)}e^{-4\pi Y\xi}\mu(d\xi)
     = e^{-2a\rho D}(E e^u-1)=O(Y^{-\delta}),\quad
                  \mu((0,t])=O(t^\delta)\quad(t\downarrow0).       \tag{9}
$$
The last bound uses Y=t^{-1} and the positive lower exponential multiplier on 0<ξ≤t. If the count variance is O(log(2+L)), replacing the discrepancy bound in (6) by O(sqrt(log(2+t))) gives ε_Y=O_{L²}(sqrt(log Y)/Y), so this argument already supplies μ((0,t])=O(t²log(2/t)). The next section removes the log and gives its exact Sine₂ leading coefficient.

## 3. Exact Sine₂ quadratic edge at any fixed shifted integer list

Now suppose Ξ is the unit-intensity Sine₂ process. Its ordinary square-integrable centered statistic variance for real f∈L¹∩L² is
$$
                \operatorname{Var}\int f\,d\Xi
                   =\int_{\mathbb R}|\widehat f(\xi)|^2\min(|\xi|,1)d\xi,        \tag{10}
$$
from the standard projection sine-kernel two-point identity, with Fourier transform in cycles (e^{−2π iξx}). The same formula gives the known logarithmic interval variance by a dyadic split; in particular (1) holds. The real centered error Re ε_Y in (6) for the combined shifts is the centered statistic of the real integrable function
$$
    f_Y(x)=\sum_j d_j g_Y(x+s_j),\qquad
    g_Y(x)=\tfrac12\log\frac{x^2+(Y-b)^2}{x^2+(Y+b)^2}.         \tag{11}
$$
For Y≥2b its sup norm is O(1/Y) at fixed d,a, and direct integration of the Cauchy transform gives, continuously through ξ=0,
$$
   \widehat g_Y(\xi)=-\frac{e^{-2\pi(Y-b)|\xi|}-e^{-2\pi(Y+b)|\xi|}}{2|\xi|},\qquad
    \widehat f_Y(\xi)=\widehat g_Y(\xi)\sum_j d_j e(s_j\xi).     \tag{12}
$$
Indeed g_Y=−∫_{Y-b}^{Y+b} v/(x²+v²)dv, with Fourier transform −π∫ e^{-2πv|ξ|}dv, including the zero value −2πb. Setting ξ=u/Y in (10), dominated convergence gives
$$
         \sigma_Y^2:=\operatorname{Var}(\Re\epsilon_Y)
                   \sim \frac{D^2b^2}{2Y^2}.                   \tag{13}
$$
For the domination use |hat g_Y(u/Y)|≤2π b exp(−π|u|) for Y≥2b, since Y−b≥Y/2, and Y min(|u|/Y,1)≤|u|; the shift factor is bounded by D and tends to D. The limiting integral is D²(2πb)²∫ e^{-4π|u|}|u|du=D² b²/2. This calculation is insensitive to the fixed shifts at leading order.

To expand the positive exponential in (9) through the variance without assuming Gaussian traces we need a third-absolute-moment estimate. We give its elementary determinantal proof. For a finite bounded real compact test f on the Sine₂ projection P in L²(R), the exponential moment formula of a DPP is the Fredholm determinant of I+(e^{tf}−1)P (equivalently compress to the compact support or use the standard positive weighted trace-class formulation). At fixed compact support this follows by the Fredholm expansion of the determinantal correlations; absolute convergence is bounded using the projection diagonal P(x,x)=1. Expanding its logarithm at t=0 gives the nth cumulant as the finite sum over positive compositions l_1+…+l_j=n with coefficient n!(-1)^{j-1}/(j l_1!…l_j!) multiplying Tr(P f^{l_1}P…f^{l_j}P), j≤n. These trace expressions are well-defined since compact bounded multiplication times P on at least two sides is HS, and the sole term Tr(P f^n P) is trace class for compact f. For n≥2 the sum of those universal coefficients is zero, from the formal scalar equality log(1+(e^t−1))=t.

Replace each trace in that sum by its difference from Tr(P f^n P). This difference is bounded by C_n||f||∞^{n-2}||[P,f]||_HS²: insert P+(I−P) at the finitely many internal interfaces of the latter trace, and any term other than the all-P term has at least one Q=I−P. Its cyclic path must then have both a P-to-Q and a Q-to-P transition. The two transition factors P f^l Q or Q f^l P have HS bounds ≤l||f||∞^{l-1}||[P,f]||_HS by the commutator power telescope [P,f^l]=Σ_{k=0}^{l-1} f^k[P,f]f^{l-1-k}. All remaining factors have the elementary operator norm bound ||f||∞ to their powers. Trace duality and the two HS factors give the asserted constant, with finitely many terms at each n. The projection variance is exactly ||[P,f]||_HS²/2 by the two-point determinantal identity. In particular for the centered statistic F=∫f(dΞ−dx),
$$
 E F^4=3(\operatorname{Var}F)^2+\kappa_4(F)
      \le 3(\operatorname{Var}F)^2+C\|f\|_\infty^2\operatorname{Var}F .     \tag{14}
$$
For general real bounded integrable f∈L², apply this first to compact truncations. The Sine variance formula (10) gives L² convergence and convergence of variances. Moreover the same inequality (14) applied to differences of compact truncations shows L⁴ Cauchy because their variance tends to zero and their sup norms are uniformly bounded. Thus both fourth moments and (14) pass to the full f. In particular applying this to f_Y of (11) gives E(Re ε_Y)^4=O(Y^{-4}) and E|Re ε_Y|³=O(Y^{-3}) by Cauchy–Schwarz and (13). This proof uses standard finite determinantal trace expansion and projection identity, explicitly rather than an external high-order central limit theorem.

Expand exp(2 Re ε_Y) using its mean zero. The cubic Taylor remainder has expectation O(Y^{-3}), since Re ε_Y is bounded above by aD and the third derivative of exp is uniformly bounded on that upper-bounded real interval (negative values cause no blow-up). Inserting (13) into (7) gives the sharp spectral Laplace asymptotic
$$
    \int_{(0,\infty)}e^{-4\pi Y\xi}\mu(d\xi)
        =e^{-2aD}(2\sigma_Y^2+O(Y^{-3}))
        \sim e^{-2aD}\frac{D^2 b^2}{Y^2}.                     \tag{15}
$$
Together with the exact atom e^{-2aD}, this determines the ordinary positive Fourier lower edge. To see the conversion without importing a Tauberian estimate, put ν=μ|_{(0,∞)} and λ=4πY. Then (15) says ∫e^{-λξ}ν(dξ)∼4a² D² e^{-2aD} λ^{-2}. For arbitrary ε↓0 the positive measures ε^{-2}ν(ε·) have convergent Laplace values at every fixed s>0, to C s^{-2} with C=4a²D² e^{-2aD}. Tilting at one positive width gives tight finite measures by the convergence at half that width; Laplace uniqueness identifies the tilted limit corresponding to density Cx dx on [0,∞). Thus the original scaled measures converge vaguely there, and convergence on [0,1] follows from continuity of the limiting law including its absence of atoms at zero and one (on this compact set the tilt is bounded and invertible). This is the same positive Laplace uniqueness argument as in the actual Abel pair criterion, not a differentiation of a weak limit. It proves
$$
             \boxed{\mu((0,t])\sim 2a^2 D^2 e^{-2aD}t^2\quad(t\downarrow0)} .       \tag{16}
$$
The coefficient depends only on the radial width and the total fixed integer multiplicity, not the fixed relative spatial shifts. All limits here are the reference law limits (the limit as N→∞ for a native sequence is not asserted).

## 4. Conditional native implications without factorial-moment UI

For the actual finite integer Blaschke product F_N in the earlier positive criterion, its constant Fourier mass is exactly |F_N(0)|²=e^{-2aD}. Suppose the literal common-origin spectra converge weakly along a sequence to a stationary Ξ satisfying (1) of intensity ρ. The positive integer Fourier criterion's forward implication gives μ_N⇒μ. By (8) and the exact constant coefficient,
$$
    \lim_{t\downarrow0}\lim_N\sum_{1\le k\le tN}|f_{N,k}|^2
                =e^{-2a\rho D}-e^{-2aD},                         \tag{17}
$$
where the outer limit is over positive continuity values of μ. The ordinary degree mean loss at infinity was the earlier intensity-defect law; (17) identifies the companion low-degree atom defect exactly, without count uniform integrability. In the intensity-preserving case ρ=1, for **every** integer h_N=o(N),
$$
                          \sum_{1\le k\le h_N}|f_{N,k}|^2\longrightarrow0 .        \tag{18}
$$
Indeed for any fixed positive continuity value t, eventually h_N/N≤t; upper bound by the sum in (17), then t→0. By the exact auxiliary enlarged Schur diagonal K_{ll}=Σ_{k>l}|f_{N,k}|², (18) implies
$$
  \sup_{0\le l\le h_N}|K_{ll}-(1-e^{-2aD})|\longrightarrow0       \tag{19}
$$
uniformly for each such sublinear collar. This strengthens the earlier native logarithmic collar conclusion **conditionally on the weak intensity-preserving limit with (1)**, not as a new unconditional native result.

In particular for weak Sine₂, (16) and the positive one-site criterion give the sharp target curvature of the macroscopic Schur density at its lower edge:
$$
 \lim_{t\downarrow0}\frac{(1-e^{-2aD})-\lim_N K_{\lfloor Nt\rfloor,\lfloor Nt\rfloor}}{t^2}
                            =2a^2D^2e^{-2aD},                    \tag{20}
$$
with inner limits at continuity t. It is important that t is fixed before N→∞ in (20); no conclusion about curvature on a moving t_N follows. Formula (19) does hold for every moving sublinear collar, but without the quadratic rate at such a collar. Thus a persistent true additional sublinear positive coefficient mass of any fixed shifted integer product would contradict weak Sine₂; the absence of that mass, much less the full profile, has not been shown for the actual native map.

**Credit and scope.** Basic harmonic Hardy uniqueness, the projection determinantal Fredholm/cumulant expansion, Sine₂ two-point structure factor, and positive Laplace scaling are standard facts (with the needed cumulant estimate proved directly here). The symmetric stationary phase construction under (1), the exact positive-degree atom/low-edge asymptotic for the integer probe family, and the conditional native implications are the new conclusions. The actual literal spectrum remains deterministic and no stochastic variation in its kick is introduced. Neither (18) nor (20) is asserted unconditionally, and no claim is made for marked Ward convergence, the canonical 8/3, or BGS-TRACE-005/BGS-BGS-001.
