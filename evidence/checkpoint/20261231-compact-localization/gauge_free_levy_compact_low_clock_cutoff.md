# Complete smooth compact low-clock deletion by the exact complex broad-ratio generator bound

This strengthens the preceding real-shift smooth exponential union deletion to a genuinely compact smooth lower-clock cutoff of the actual signed two-hole W6 residual. It relies on exact analytic continuation with real contrast and complex broad midpoint, not on termwise absolute bounds or a signed Tauberian inference. It applies to every original deterministic unitary, including the native pin.

## 1. Uniform complex broad bound

Fix real a>0, complex b with Re b≥3a. Put h=b−a,H=b+a, A=e^−H/N,C=e^−h/N, so |A|<|C|<1. The finite one-ratio F_N is the analytic extension of the real positive ratio, including its prefactor e^−2a. In the two opposite eigenangle factors let

    H_v^±(t)=Σ_i w_i (1+e^−t/N λ_i^±)/(1−e^−t/N λ_i^±),

where λ_i^+=eigenvalue times the common origin, λ_i^−=conj(λ_i^+), and w_i=|v_i|². The same definition with flat weights 1/N is H_flat^±. Both are positive-real Herglotz functions whenever Re t>0, also for complex t. The normalized ratio has the exact exponential formula

    F_N=exp[−(1/2) ∫_h^H (H_flat^+(t)+H_flat^−(t)) dt],

where the path is the horizontal real length 2a segment at fixed Im b. Indeed differentiation of the logarithm of each determinant gives (H_flat^±−1)/2, the two constant terms cancel its normalization, and the logarithm is analytic with its branch fixed by the convergent disk series. Hence **|F_N|≤1 for arbitrary Im b**. This uniform bound would not follow for a complex contrast a.

Let ζ=e^{iφ} be the rank-one reflection angle, z=cot(φ/2). The determinant lemma gives the plus determinant multiplier (1−ζ)(H_v^+(t)+iz)/2, and the minus multiplier (1−ζ^−1)(H_v^−(t)−iz)/2; constants cancel in the ratio. Define pole positions z_t^+=iH_v^+(t), z_t^−=−iH_v^−(t), with their respective strictly positive/negative imaginary parts. Put δ_±=z_h^±−z_H^±. The exact complex ratio update factor is

    P(z)= [(z−z_h^+)(z−z_h^−)]/[(z−z_H^+)(z−z_H^−)].

Thus

    P(z)−1=−δ_+/(z−z_H^+)−δ_-/(z−z_H^−)
               +δ_+δ_-/[(z−z_H^+)(z−z_H^−)].

The symmetric PV integral of (z−w)^−1 is iπ sign(Im w) by integrating its real and imaginary parts; the absolutely integrable cross denominator has integral 2π i/(z_H^+−z_H^−) by partial fractions. If b_±=Re H_v^±(H), the pole distance is at least b_++b_->0. For finite N all fields are uniformly bounded in the eigenangles, marks and origin at the fixed complex heights, with a strictly positive lower bound on each b_±; symmetric integration and expectations interchange by finite O_N(z^−2) symmetric tails. Consequently

    |J Z_N(a,b)| ≤ π E |F_N|
        [ |δ_+|+|δ_-| + 2|δ_+δ_-|/(b_++b_-) ].              (1)

The exact derivative bound at complex t is |∂_t H_v^±(t)|≤Re H_v^±(t)/(Re t), because the ratio for each summand is 1/[N sinh(Re t/N)]. Along the horizontal segment, integrating its real logarithmic derivative and then its complex derivative gives

    |δ_±|≤(2a/(Re b−a)) b_±.

Moreover E_origin b_±=1 for every mark v, even at complex H: the imaginary part of H merely translates the relevant angle. Inserting in (1), and bounding b_+b_-/(b_++b_-)≤min(b_+,b_-), gives |J Z_N(a,b)|≤C a/Re b with an absolute C. No lower bound on eigenvalue spacings, count moments, or absolute Hilbert gauge is used.

The exact finite two-hole identity analytically continues to this half-plane in b by both sides' holomorphy (absolute finite-N character series and no disk determinant denominator zeros); Haar term independent of U is killed by J. In the prefactor put x=e^−2b/N. Then

    k_N=4 sinh²(a/N) (1−x)²/[(1−xe^−2a/N)(1−xe^2a/N)].

For t=2a/N>0 and Re b≥3a, |x|≤e^−3t, so

    |x|(e^t−1)/|1−x| ≤ (e^t−1)/(e^(3t)−1) ≤1/3.

The numerator for e^−t is no larger. Each denominator factor has absolute value ≤(4/3)|1−x|. Therefore |N² k_N|≥(9/4)a², all N and all Im b. We have proved the uniform **complex broad bound**

    |J W_N(a,b)| ≤ C/(a Re b),       a>0 real, Re b≥3a, Im b arbitrary.       (2)

The complete normalized signed wedge W_N extends by its convergent series to Re a,Re b>0 and stays antisymmetric, so (2) also applies with the two arguments exchanged.

## 2. Exact compact lower-clock extraction

Take a fixed smooth real cutoff ψ on R, compactly supported, with ψ=1 near zero and ψ=0 on [R,infty) for a fixed R>0 (the negative-side extension is arbitrary). Let g(y)=e^(2y) ψ(y), also smooth compact support, and use g(y)=(2π)^−1∫ g_hat(t)e^(ity)dt with integrable g_hat.

For L>0 set s(t)=L−itL/2. Then for each positive integer j,

    ψ(Lj/N)=(2π)^−1 ∫ g_hat(t) exp(−2 s(t) j/N) dt.

The exact wedge-shift identity from the real low-union theorem also holds for complex shifts. Thus the complete signed J-weighted series with symmetric multiplier ψ(Ln/N)+ψ(LM/N) equals exactly

    (2π)^−1 ∫ g_hat(t)
        [J W_N(a+s(t),b)+J W_N(a,b+s(t))] dt.               (3)

For each fixed N, exchanging sums and integral is justified by absolute character convergence with strictly positive real radial shifts L and integrable g_hat (the imaginary parts contribute unit modulus). For fixed original real 0<a<b and sufficiently large L, swap the first term's arguments and apply (2) to each; all estimates are uniform t. Therefore the absolute value of (3) is bounded by

    C ||g_hat||_1 (1/a+1/b) / L.

Most importantly every **nonempty actual exterior block** E_{M,n} has M+n≥N+1: its hole index obeys i+M≥N and i≤n−1. Since M>n, necessarily M>N/2. Thus for L>2R, ψ(LM/N)=0 identically on every contributing character, not just approximately. We obtain the genuine compact lower-clock bound

    | N^−2 Σ_{M>n>=1,M−n<N}
        [−4π Mn/(N(M+n))] E_{M,n}
        [exp(−2(bM+an)/N)−exp(−2(aM+bn)/N)] ψ(Ln/N) |
       ≤ C_ψ (1/a+1/b)/L.                                 (4)

Here ψ(Ln/N) vanishes exactly for n≥RN/L and equals one for n sufficiently below N/L. The compact smooth low-clock contribution can therefore be deleted uniformly in the **entire signed** central generator equation. Unlike the prior exponential filter no terms from higher n are retained in the deleted subtotal. This leaves a genuine positive lower bound n/N≥c/L in the retained smooth sum, while M/N≥1/2 was exact already.

## 3. Scope

This is a uniform theorem for every original finite deterministic spectrum and consequently a real signed low-seam estimate for the actual unmarked physical W6/positive-ratio residual, not an absolute variation estimate or an ensemble replacement. A discontinuous hard-cut indicator has not been justified, and raw unheated B is not controlled by this signed cancellation. The remaining both-positive microscopic complementary-clock native generator sum still needs a physical cancellation mechanism. The proof uses the exact finite J residue and harmonic mean, retaining all original signed character coefficients.
