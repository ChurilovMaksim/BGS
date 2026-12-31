# Complete scalar wave equation of the gauge-free rank-one generator; all one-ratio stationary laws have the sine-mixture pair readout

**31 December 2026. General exact scalar closure and stationary consequence, not evaluation of the native stationarity premise.** For any realizable stationary rooted weak point law P of finite mean intensity <=1, including nonergodic P and loss of intensity, let Lambda be its invariant conditional density. If the gauge-free cot-level Lévy generator J from `gauge_free_cot_level_rank_one_levy_generator.md` vanishes on all *single centered positive ratio probes* F_{h,H}, 0<h<H, then their entire expectations are exactly those of the sine mixture at Lambda:

 Z(h,H)= ((H+h)^2 L(H-h) - (H-h)^2 L(H+h))/(4hH),
 L(d)=E exp(-d Lambda).                                              (1)

In particular if Lambda=1 a.s., the ordinarily unbounded local factorial two-point measure of P is exactly Sine₂'s, and P has finite local square counts and simplicity. More generally if E Lambda²<infty its factorial pair is exactly the sine mixture pair. Under stationarity of the complete positive-product J algebra, the companion density-conditioning theorem applies without E Lambda² finite and identifies the pair conditionally for Lambda-a.e. lambda. This is a result for the **weak limiting law**; actual prelimit pair UI still needed to evaluate V_N and J₂. The native J condition is not established, and single-ratio equality does not claim full joint point-process Sine₂.

## 1. Exact line marked formulas and the closed Volterra identity

Use dimensionless radial heights h,H, unfolded y_i=2pi(x_i-origin). Let

 C_r=sum_i 2/(r-i y_i), X_r=Re C_r, Y_r=Im C_r,
 F_{h,r}=exp[- integral_h^r X_v dv], Z(h,r)=E_P F_{h,r}.

Here X_r is absolutely integrable over points. Absolute C_r imaginary part need not exist; its differences at fixed heights do, since differences of these kernels decay as inverse square. Every formula below uses only centered differences and real parts. At any h>0, derivatives in r,h or in spatial origin of these differences are absolutely convergent locally uniformly almost surely by finite first intensity and integrable kernel derivative bounds. F_{h,r}=prod_i(h²+y_i²)/(r²+y_i²); its product converges by positive integrated X. It is the true weak limiting normalized one-ratio probe from the finite project formula. For r>h it gives strong damping: on each compact separated (h,r) domain, F<=exp(-c X_h-c X_r) with c>0. For fixed h in a compact subinterval below H and r>=H this holds uniformly by using short subintervals at the two ends of [h,r], each on which the Poisson kernels are uniformly comparable to the endpoints. All derivatives through the orders used below (first and second radial, second origin) of F are therefore uniformly integrable/bounded in expectation there. For example |partial_r X_r|<=X_r/r and the analogous origin derivative bound follows from the Cauchy kernel formula. At r>=H all derivatives of Z used below, including h-derivatives, are uniformly bounded. Consequently the differentiations, root integration by parts, infinite r integrations and their differentiations below are justified by dominated convergence on each such compact h region. Root integration on the stationary line means E derivative of a stationary smooth bounded field is zero, by differentiating its constant expectation (or averaging over a finite translated interval and using stationarity), not integrating over an improperly infinite line.

In the gauge-free single-ratio formula, set kappa=H-h, and attach iid mean-one exponential marks E_i to every label of P, including repeated positions. Write p_i=2H/(H²+y_i²), d_i=2kappa/[(h-i y_i)(H-i y_i)]. The exact conditional marked reciprocal identity is

 E_marks |sum_i E_i d_i|²/(sum_i E_i p_i)
 = integral_0^infty prod_i(1+t p_i)^(-1)
      [|sum_i d_i/(1+t p_i)|²+sum_i |d_i|²/(1+t p_i)^2]dt.            (2)

This follows from 1/b=integral_0^infty exp(-tb)dt for b>0, Tonelli, and tilting independent exponential weights: the mean and variance of E_i under exp(-t p_i E_i) are respectively (1+t p_i)^(-1), (1+t p_i)^(-2). For each realized nonempty configuration all p_i>0, sum p_i and sum |d_i| finite almost surely by first-intensity tail integration. Thus the product and weighted sums converge absolutely for every finite t; passage from finite lists uses dominated convergence for the conditional second moments or the direct infinite tilted product. In vacuum set the expression zero. The first signed term in J gives 2 E F(X_h-X_H)=2(∂_h+∂_H)Z(h,H). By the prior one-ratio residue formula J/pi is this signed term plus the expectation of F times (2).

Let r=sqrt(H²+2Ht) >=H; dt=r/H dr. Since 1+t p_i=(r²+y_i²)/(H²+y_i²), multiplying the product in (2) by F_{h,H} gives exactly F_{h,r}. Define

 A=(H+h)/(r²-h²), C=(H-r)/(2r(r+h)), B=A-2C=(r²+Hh)/(r(r²-h²)),
 L=(H²-h²)/(r²-h²)^2, M=(r²-H²)/(r²-h²), D=∂_h+∂_r.

Direct partial fractions, with z=i y_i, give

 (H+z)/[(h-z)(r-z)(r+z)]
    = A/(h-z) + (C-A)/(r-z) + C/(r+z),
 (H²+y²)/[(h²+y²)(r²+y²)^2]
    = L/(h²+y²) - L/(r²+y²) + M/(r²+y²)^2.

Consequently sum d_i/(1+t p_i)=kappa[A(C_h-C_r)+2C X_r], while the other one-label term equals

 kappa² [2L(X_h/h-X_r/r) + M(X_r/r-∂_r X_r)/r²].

The first identity is a convergent difference even when the absolute imaginary C fields are undefined. Root differentiation yields ∂_origin log F=-2pi(Y_h-Y_r), ∂_origin(Y_h-Y_r)=2pi(∂_h X_h-∂_r X_r). Twice differentiating its constant stationary mean gives

 E F (Y_h-Y_r)²=E F(∂_h X_h-∂_r X_r),
 E F |C_h-C_r|²=D² Z.

Also E F X_r(X_h-X_r)=−∂_r D Z−E F∂_r X_r, and E F X_r²=∂_r² Z+E F∂_r X_r. The unknown E F∂_r X_r cancels exactly because 4C(C−A)=M/r². Thus the COMPLETE scalar generator closes as

 J(F_{h,H};P)/pi =2D Z(h,H)
  +kappa² integral_H^infty (r/H)[A² D² Z−4AC ∂_r D Z+4C²∂_r² Z
                                      +(2L/h)∂_h Z+(2L/r−M/r³)∂_r Z]dr. (3)

The D at the endpoint in (3) means ∂_h+∂_H. Equation (2) is positive before the algebraic grouping, with total integral finite by the earlier gauge-free generator theorem (or (10) of that source and comparability of marked fields). All signed derivative terms in (3) are individually integrable for fixed separated h,H: A=O(r^-2), C=O(r^-1), L=O(r^-4), M=O(1), so the rr term's coefficient is O(r^-1). For absolute rr integrability, use the sharper expectation bound |∂_r² Z|<=C/r² + E F X_r²: since F<=exp(-c r X_r) for r>=2H by integrating [r/2,r], F X_r²<=C/r², and F|∂_r X_r|<=F X_r/r<=C/r². Similarly ∂_r Z=O(1/r), and mixed ∂_r∂_h Z=O(1/r) by combining the h-end damping with this long-scale r damping. These long-r bounds also justify all endpoint integrations. On bounded r separated from h the fixed endpoint bounds stated above suffice.

## 2. Integrate the complete expression to the radial wave equation

Write W(h,H)=Z(h,H)/(H²-h²)^2 and K(h,H)=integral_H^infty r W(h,r)dr. The integral converges even at vacuum (0<=Z<=1). Expanding the quadratic derivative operator in (3) gives coefficients

 f=r A²/H, g=2r A B/H, j=r B²/H, l=2r L/(Hh), m=(2L-M/r²)/H

on Z_hh,Z_hr,Z_rr,Z_h,Z_r respectively. Integrate g Z_hr once in r, j Z_rr twice, and m Z_r once. The infinity terms vanish from the r-decay just noted (even uniform bounded first derivatives suffice). Direct rational algebra gives the exact remaining coefficients

 f = r(H+h)²/[H(r²-h²)^2],
 l−g' = 2r(H+h)²(3h²+r²)/[H h(r²-h²)^3],
 j''−m' = 12r(H+h)²(h²+r²)/[H(r²-h²)^4].

At r=H, κ² g(H)=2, κ² j(H)=1, and κ²[j'(H)−m(H)]=−(3H²+h²)/[H(H²-h²)]. Combining these boundary terms with 2D Z gives precisely Z_H−(3H²+h²)Z/[H(H²-h²)]. The remaining integrand, after κ² multiplication, is (H²-h²)^2/H times r(∂_h²+2/h ∂_h)W(h,r): this follows directly by differentiating (r²-h²)^(-2) twice. Thus the entire stationary condition is the simple **radial wave equation readout**

       H J(F_{h,H};P)/[pi(H²-h²)^2] = - ∂_H² K + ∂_h² K + (2/h)∂_h K.  (4)

Indeed ∂_H K=−H W, and the stated boundary term equals (H²-h²)^2/H * ∂_H(H W). This identity includes vacuum, where Z=1 and K=1/[2(H²-h²)]; it gives J=0 as it must. All derivatives are classical in 0<h<H from the preceding integrable bounds.

## 3. Stationarity classifies the entire scalar ratio family

Suppose J(F_{h,H};P)=0 for all 0<h<H. Put Y(h,H)=h K(h,H). Equation (4) becomes Y_HH=Y_hh. In characteristic coordinates u=H-h>0, v=H+h>u, its mixed derivative ∂u∂v Y vanishes on the entire open wedge. Hence Y=A(v)+B(u): for example ∂u Y is independent of v on each connected (u,infty), and integration in u followed by the other derivative proves separation. For any fixed H>0, |Y(h,H)|<=h/[2(H²-h²)]→0 as h↓0, so A(H)+B(H)=0 and B=−A on (0,infty). Thus

 K(h,H)=[A(H+h)-A(H-h)]/h,
 Z(h,H)=(H²-h²)^2/[hH] [A'(H-h)-A'(H+h)].                           (5)

We determine the remaining function without assuming density one. Positive broad Cauchy averages X_r converge in L1 to Lambda by the stationary component ergodic theorem (positive Cauchy mixture of interval averages), including lost intensity. For each fixed d>0, integral_h^{h+d} X_r dr -> d Lambda in L1 as h->infty, so Z(h,h+d)->L(d)=E exp(-d Lambda). The prefactor of (5) tends to 4d², giving

 A'(2h+d) -> A'(d)-L(d)/(4d²).

Since 2h+d ranges over the entire real half-line past d, this is a genuine limit of A' at infinity. Therefore the right side is the same constant for every d>0. Substitution of A'(d)=constant+L(d)/(4d²) in (5) proves (1). For any lambda>=0 the explicit unit Sine one-ratio formula, scaled to intensity lambda, is the special case L(d)=exp(-lambda d) (the vacuum value is one). For attribution its finite CUE form follows from the two-hole/positive-ratio character formula maintained in the project `native_full_positive_ratio_finite_hole_character_cancellation.md` and the one-ratio scalar uniqueness calculations of the rank-one companion; it can also be evaluated directly by the ordinary sine determinantal ratio. Thus (1) is precisely the sine-mixture scalar law, not merely a formal PDE solution.

## 4. Factorial pair implication including conditional infinite intensity variance

If E Lambda²<infty, the sine-mixture reference has finite local second counts and finite second Cauchy integrals, since the nonnegative factorial pair density of Sine_lambda is <=lambda² and the self intensity is lambda. For fixed h, write S_d=integral_h^{h+d} X_r dr; exact E S_d=d E Lambda holds for the stationary P. The nonnegative variable 2(e^{-S_d}-1+S_d)/d² tends pointwise to X_h². By equality (1) with the reference, its expectation tends to the reference E X_h² (use domination by the reference X_h² since S_d/d<=C X_h for d≤h/2). Fatou therefore first proves finiteness of E_P X_h² and the upper bound. Then the same domination, now legitimate for P, gives equality by dominated convergence. In particular compact local square moments are finite, since X_h dominates a positive constant times any fixed compact count.

For any stationary law with these moments let gamma be the ordinary symmetric second measure in the difference coordinate, including the identical-label atom (factorial part plus lambda_mean delta_0). The identity E X_h² = integral c_{2h}(x) dgamma(x), c_h(x)=2h/(h²+4pi²x²), follows by Tonelli and the exact normalized line Cauchy convolution. Equality of these integrals for all h>0 identifies the locally finite symmetric measure gamma: push forward by t=x² and rescale to the Stieltjes transforms integral (t+a)^(-1)deta for a>0. The measure (1+t)^(-1)deta is finite; expand near a=1 as a convergent series of powers of y=1/(1+t)∈[0,1] to get equality of every polynomial moment and of total mass. Polynomial density on [0,1] gives equality. Symmetry gives equality of the original measures. Subtract the known identical-label atom. This proves the claimed exact factorial pair of the sine mixture (and simplicity whenever its pair measure has no mass at zero, in particular at unit lambda).

If E Lambda²=infty but stationarity is given for all positive-product probes, the separate gauge-free density-conditioning result disintegrates it by Lambda. Apply this one-ratio proof to each conditional law of deterministic finite lambda (scaling to its unit density when needed, although the proof itself only needs stationary finite intensity). Then ordinary pair measures equal the sine_lambda pairs conditionally; Tonelli gives the unconditional possibly infinite locally weighted pair expectations. The weak law's count-square convergence from actual finite spectra is a separate issue not supplied by this scalar theorem.

This is a full scalar stationary classification for the gauge-free generator, not the original BGS proof. In particular the required native signed generator estimates on J(F_{h,H}) remain open. The Volterra/wave identity exhibits their exact closed form and may be easier to analyze than the whole marked reflection hierarchy. The argument uses only finite/source field identities, stationary bounded probes, and exact positive marked averaging, not random-phase assumptions about the native operator. No uniqueness for full higher-order stationary point laws follows from one-ratio expectations alone.
