# Exact cot-level Lévy log-determinant Gram and marked Herglotz entropy identity

General finite identity for every unitary U of dimension N, Haar aperture, and all positive integer trace clocks. It includes all same- and mixed-sign Haar contractions at once (no selected primitive class and no restriction on insertion order). It does not evaluate the resulting **actual native** positive coefficient norms; full positive-ratio J-core stationarity is a different, stronger target.

Write R_h(v)=I+(exp(iφ(h))−1) vv*, h=cot(φ/2), v Haar complex unit vector. Use the genuine central generator J with symmetric PV level integral dh. For |z|<1 let

    p_m=Tr U^m, L(z)=log det(I−zU)=−Σ_(m≥1) p_m z^m/m,
    H_v(z)=v* (I+zU)(I−zU)^−1 v.

Thus Re H_v>0 and H_v(0)=1. The determinant lemma and exp(iφ)=(h+i)/(h−i) give the exact analytic log update

    Δ_h L(z)=log[(h−i H_v(z))/(h−i)],                       (1)

with logarithm continued from z=0. The negative shore has independent formal probe w and conjugate coefficients, H_v^-(w)=overline(H_v(overline w)), so its update is log[(h+i H_v^-(w))/(h+i)]. No phase-gauge ambiguity in (1), since both numerator and denominator have negative imaginary part for Re H>0 and Δ_h L(0)=0.

For complex a,b with positive real parts set ℓ_-(h,a)=log[(h−ia)/(h−i)], ℓ_+(h,b)=log[(h+ib)/(h+i)]. Their exact integrals are

    PV ∫ ℓ_-(h,a) dh = π(a−1),
    PV ∫ ℓ_+(h,b) dh = π(b−1),
    I(a,b)=∫ ℓ_-(h,a)ℓ_+(h,b) dh
          =2π[(a+b)log(a+b)−(a+1)log(a+1)
               −(b+1)log(b+1)+2log2]                     (2)
          =2π∫_0^∞ [(e^(−ta)−e^−t)(e^(−tb)−e^−t)]/t² dt.

The same-shore product integrated over h is identically zero. To prove the first identities, differentiate the symmetric PV integral in a or b. At infinity the derivative's odd 1/h part cancels, uniformly on compact right-half-plane sets. The integral of 1/(h−ia) in symmetric PV is iπ, by a semicircle contour or its centered real-part/imaginary-part expression and analytic continuation; for h+ib it is −iπ. The derivative is consequently π and the base a=1 or b=1 is zero. The cross product integral is absolutely convergent at infinity (each factor O(1/h)). Its mixed derivative is

    ∫ dh/[(h−ia)(h+ib)] = 2π/(a+b),

by residue at the upper pole ia. The same-shore mixed derivative is zero by closing the contour in the opposite half-plane, even at coinciding poles. The mixed primitive is uniquely determined by its vanishing on a=1 or b=1, giving (2). The Laplace expression has the same mixed derivative and boundary. All differentiations justified on compact right-half-plane domains by integrable derivatives and symmetric tail for first powers; the t integral converges at zero by subtracting the base and at infinity by positive real parts.

Apply the product increment identity to L(z)L^-(w). Haar E_v H_v(z)=1+(2/N)Σ p_m z^m. Equations (1)–(2) yield

    J[L(z)L^-(w)]
      = π L(z) (E H_v^-(w)−1)
         +π L^-(w)(E H_v(z)−1) + E_v I(H_v(z),H_v^-(w)).

Define the analytic Taylor coefficients c_m(v,t)=[z^m] exp(−tH_v(z)). Extract z^m w^m and use m² prefactor:

    J |p_m|² = −(4π m/N)|p_m|²
                  + 2π m² ∫_0^∞ E_v |c_m(v,t)|² dt/t².       (3)

The off-diagonal coefficient m,n is the corresponding Gram of c_m,c_n with drift −2π(m+n)/N times p_m overline(p_n). This is an exact positive-semidefinite forcing term, not merely an algebraic hook class sign-resummation. A priori coefficient extraction is justified on concentric circles at radii strictly below one: Re H_v≥(1−ρ)/(1+ρ)>0 uniformly all finite U,v, H_v bounded above there, so Laplace integrands are O(t²) before division by t² near zero and exponentially decaying at infinity. Uniform Cauchy bounds and Fubini apply.

It also has a radial entropy form. Fix 0<ρ<1 and a uniform independent common angle θ. Set X=Re H_v(ρ exp(iθ)), so E_(θ,v)X=1 exactly. Parseval for each v,t and c_0=e^−t gives

    Σ_(m≥1) ρ^(2m) E_v|c_m(v,t)|²
       = E_(θ,v) exp(−2tX) − exp(−2t) ≥0.

The Laplace integrand may now be summed by Tonelli; using E X=1 and the elementary compensated logarithm integral,

    ∫_0^∞ [E exp(−2tX)−exp(−2t)] dt/t² = 2 E[X log X].

Indeed for a,b>0, ∫[exp(−at)−exp(−bt)+(a−b)t exp(−bt)]dt/t²
= a log(a/b)−a+b, by differentiating in a and the Frullani integral. Substitute a=2X,b=2 and average. Therefore

    Σ_(m≥1) (ρ^(2m)/m²) J|p_m|²
       =4π E_(θ,v)[X log X] − (4π/N) Σ_(m≥1) ρ^(2m)|p_m|²/m.   (4)

No abstract bounded-width spectral limit, UI, or random old spectrum is assumed. The identity gives a positive coefficient/entropy reformulation of a quadratic trace J response, with every mixed-sign Haar term included. It is not a proof of its vanishing on the literal BGS pin, and a quadratic response alone does not imply full generator stationarity. To use it for the original problem one must still show actual native micro Heisenberg-clock coefficient norm balance (or an adequate positive-ratio hierarchy), without substituting Haar for the old spectrum.
