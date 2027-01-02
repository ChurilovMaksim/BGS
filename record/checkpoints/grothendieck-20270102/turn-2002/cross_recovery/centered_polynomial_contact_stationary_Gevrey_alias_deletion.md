# Signed Gevrey alias deletion at polynomial contact scale after actual stationary recentering

**General conditional stationary-transfer theorem, with native exact stationary-anchor input.** This is an alias and boundary estimate, not the zero-alias stationary evaluation or an assertion that the original independent-history scalar has already been reconstructed. It addresses polynomial contact scale L=N^(1-a') while preserving signed shifted-root transfer. The ordinary stationary join/split geometry of c700a384 gives the essential native centered anchor as the exact difference of two seam coordinates; the other analytic and signed ingredients below are explicit hypotheses, not silently inferred from that geometry.

## 1. Precise centered input and signed transfer hypothesis

Let u be a fixed-dimensional real translation parameter in a sufficiently small fixed neighborhood of zero, with a fixed complexification margin. The independent-date variables X have the fixed-width A_R0 Wiener algebra of 19fbf38c. Let the union C_R of radius-R neighborhoods of finitely many distinguished cut dates and P_R be as there. Suppose:

* S(X,u) is real on real (X,u), holomorphic in u and the independent X variables, with S(X,0)=0 and D_u S(X,0)=0 identically in the independent-date algebra, not just after evaluation on actual roots. Uniform fixed-strip bounds and projected tail bounds are

      ||S(u)||_R0 <= C |u|²,
      ||(1-P_R)S(u)||_R0 <= C e^(-cR)|u|².

* A fixed vector of centered real phase angles phi(X,u) is likewise analytic with phi(X,0)=0, and norms/tails <=C|u| and Ce^(-cR)|u|. Its real derivative is uniformly close to a fixed real full-column-rank linear map B0 (uniform in the fixed complex parameter domain, in the independent-date norm). The smallness is strong enough for a fixed sufficiently small chart. Thus phi has a fixed nondegenerate real linear part. Let

      c(X,u)=s^-1 Σ_j cos²(phi_j(X,u)/2),    chi_L=c(X,u)^L.

  The exact centered action and phases must be justified in the true joined/root reference convention for a native application. The localized-date dependence in cce2dd8c is the ingredient for this kind of tail bound, but its pure one-grid statement alone does not establish all the centered identities assumed here.

* a_N(X,u) is an actual relative amplitude with ||a_N(u)||_rho <= N^C on the fixed complex u neighborhood for rho=N^-a, and has actual pointwise analytic bound exp(CN) on that neighborhood. Fixed finite marker products may be included when they satisfy these bounds. There is no assertion that arbitrary full backward histories obey them without their separate chronological comparison.
* On the target rooted reference arrays, let \(\mathcal L_N(B;h)\) denote the complete signed sum with relative independent-date mark B and finitely many extra terminal characters at label vector h. Assume the actual shrinking-strip estimate

      |L_N(B;h)| <= N^C exp(C N^-1/2 |h|_1) ||B||_rho,

  uniformly all integer h appearing below; the same signed root library satisfies the unsigned absolute bound Σ |beta|<=exp(CN) on the compact clock corridor. This is the intended extension of the actual marked-word input, not a consequence of positive root measure estimates. Any finite polynomial number of global clock/label prefactors is allowed.

Let 0<a'<min(a,1/8) and L=floor(N^(1-a')). The stationary anchor in the native ordinary split/join is \(\xi_*(X)=J^{-1}(y-x)\) in translation labels, with x,y the two actual seam coordinates on the target rooted library (c700a384), modulo integer shifts in the chosen lift. Thus for every integer l and n the factor exp(2pi i (l-N n)·xi_*) is exactly a product of two integer external Fourier characters at those cuts, since J is integral and N an integer. It is not a nonlinear phase requiring a high A norm. Assume an exact target regrouping gives this anchor and the genuinely centered relative S and phi above. Anchor dependence in the cutoff and alias factors is only through such external characters.

Take a fixed periodic Gevrey cutoff zeta in the original translation label, with smooth support chosen so that for all actual target arrays retained by their chart masks it has centered u support strictly inside the valid small real chart. Additional fixed Gevrey chart masks at distinguished coordinates are allowed by the same finite external Fourier expansion. Suppose the actual zero-extended lattice sum on this chart has the corresponding Poisson integrals, whose nonzero alias terms after recentering are

    I_n = L_N( exp(-2pi i N n·xi_*) ∫ zeta(xi_*+u)
                   a_N(X,u) exp(i N S(X,u)) chi_L(X,u)
                   exp(-2pi i N n·u) du ; 0 ),     n∈Z^q\{0}.

The display is notation for the exact sum over real actual target roots, not an instruction to place the anchor exponential or nonanalytic cutoff in the relative Wiener norm. We show the entire nonzero alias contribution is O_B(N^-B) for every fixed B, even after any fixed polynomial lattice prefactor. No zero-alias estimate is claimed.

## 2. Centered analytic Gaussian control in the actual shrinking Wiener norm

Take R=ceil(C1 log N), C1 sufficiently large. Write S=S_R+S_T and phi=phi_R+phi_T via P_R. The core functions depend on O(log N) scalar variables; tails are bounded in fixed A_R0 by Ce^-cR |u|² and Ce^-cR|u|, respectively. Their exponent and contact corrections at polynomial L cost no large norm:

    ||exp(i N S_T)||_rho <= exp(C N e^-cR |u|²) <= C.
    
Let c_R=s^-1 Σ cos²(phi_R/2). Uniformly for sufficiently small complex u, ||c_R-1||_R0<=C|u|²<1/2, so c_R has a bounded inverse in that actual Wiener algebra. By the analytic Taylor difference of cos², ||c-c_R||_R0<=C e^-cR |u|² (one tail factor and one near-zero phase factor). Hence

    ||(c/c_R)^L||_rho <= exp(C L e^-cR |u|²) <= C.

These are exact product factorizations; there is no approximation of the tail by a scalar real error. For the finite core, at complex independent coordinates with |Im X|<=2rho and u=x+iy in the fixed small chart, near-bare full-rank real linearity gives

    |c_R(X,x+iy)| <= exp(-c0 |x|²+C0|y|²).

One direct justification is the expansion c_R=1-(4s)^-1 Σ_j phi_R,j²+O(|u|⁴). The real part of this quadratic sum is bounded below by c|Re u|²-C|Im u|², using phi_R=B0 u+O(epsilon |u|) uniformly in the core strip and choosing epsilon small; the quartic term and the squared difference from one in estimating its modulus are absorbed by the same bounds on a sufficiently small complex chart. This also covers x=0 or y=0 without division by u.

The centered S_R is real on real arguments, and its real-axis imaginary variation in the complex base strip is <= C rho |x|²: use the fixed-strip first Fourier moment of S_R(X,x) and its real symmetry. Its u derivative is O(|u|) by analytic Taylor at u=0. Therefore

    |exp(iN S_R(X,x+iy))|
       <= exp[ C N rho |x|² + C N |y|(|x|+|y|) ].

Since L>>N rho by a'<a, the first exponent is absorbed by the real Gaussian. Fourier contour shift from core strip 2rho to rho incurs only (Σ_n exp(-rho|n|))^O(logN)=exp(C log² N). Multiplying the exact tail factors above and the assumed a_N norm gives the uniform analytic bound, for

    F_N(X,u)=a_N(X,u) exp(iN S(X,u)) chi_L(X,u),

    ||F_N(x+iy)||_rho
       <= N^C exp(C log² N)
           exp[-c1 L |x|² + C1 L |y|² + C2 N |y|(|x|+|y|)].    (1)

Here constants are fixed. In particular for real u outside a fixed positive-radius neighborhood of zero, the entire relative signed norm is exponentially small in L. The independent-date core entropy exp(O(log²N)) is retained explicitly; it is not misrepresented as a polynomial prefactor.

## 3. Gevrey cutoff and external Fourier expansion

Choose Gevrey order s_g=6/5, or any fixed 1<s_g<5/4. Fixed nonnegative smooth plateau cutoffs of this order with any fixed support margin exist via the standard explicit bump exp(-1/t^p) for t>0, zero for t<=0, p=5 in the first case. To check derivative growth directly, in a complex disk radius c t the real part of z^-p is >=c' t^-p; Cauchy gives j! (Ct^-1)^j exp(-c' t^-p). Maximizing in positive t gives at most C^(j+1)(j!)^(1+1/p). Products and rescaling of fixed intervals preserve this bound, and integrating a nonnegative compact bump gives a plateau step. A fixed local torus periodization preserves it. Integrating by parts j times and choosing j comparable to |l|^(1/s_g) yields the cutoff Fourier bound

    |zeta_hat(l)| <= C exp(-c |l|^(1/s_g)).

The same applies to a fixed finite collection of Gevrey masks on seam coordinates; a product can be expanded together, with total frequency size and unchanged exponential-power decay after fixed constants.

Choose b=1/4, and choose K with K/s_g>1 and K(1-1/s_g)<1/2; K=5/4 works for s_g=6/5. For moderate aliases 1<=|n|<=N^b expand zeta(xi_*+u)=Σ_l zeta_hat(l) exp(2pi i l·xi_*) exp(2pi i l·u). Terms |l|>N^K can be discarded within this moderate finite alias set using the absolute root bound exp(CN), the actual real-u pointwise bound |F_N(u)|<=N^C (pure phase unit modulus and real contact <=1), and the cutoff tail exp(-c N^(K/s_g)). It is smaller than every inverse polynomial because K/s_g>1. The polynomial number of moderate aliases does not change this.

For the retained |l|<=N^K, the external character is exactly exp(2pi i (l-Nn)·xi_*), with cost bounded by exp(C N^-1/2(|l|+N|n|)). Its l-dependent part is harmless uniformly:

    |zeta_hat(l)| exp(C N^-1/2 |l|)
       <= C exp(-c' |l|^(1/s_g))

for large N, because N^(-1/2+K(1-1/s_g)) tends to zero. This uses the genuine Gevrey decay and a finite truncate-and-discard argument; it does not pretend the untruncated Gevrey cutoff has an exponentially weighted Wiener norm. The n-dependent external cost is at worst exp(C N^(1/2+b)) over all moderate aliases.

## 4. Moderate aliases: analytic interior contour and signed exterior ring

Fix a small real centered box D=[-r,r]^q inside the common valid parameter chart and a larger fixed centered integration box D_out containing every retained real cutoff support, with margin. The exact integral can be taken over D_out because of the real cutoff support. After finite cutoff expansion as above, all terms can still be integrated over this fixed D_out; their sum plus the uniformly negligible Fourier tail equals the original real integral on the actual arrays. This avoids integrating a single Fourier mode over an unproved enlarged global chart.

On D_out\D, (1) at y=0 gives the relative A_rho bound N^C exp(C log²N-c L r²) on the integral of each retained Fourier mode, whose oscillatory exp(2pi i(l-Nn)·u) has unit modulus for real u. After exact external signed transfer, the total moderate exterior ring error is still superpolynomial:

    N^C exp(C log²N-c L r²+C N^(1/2+b)),

because 1-a'>1/2+b. This is a signed ring estimate; the exponential unsigned root count is not applied here.

For the central box D, split the retained cutoff indices into two cases.

* If |l|>=N|n|/2, no contour is needed. The bound (1) at real u yields at most a polynomial times exp(C log²N) in A_rho, and the weighted cutoff coefficient gives exp(-c (N|n|)^(1/s_g)). This beats the external cost exp(C sqrt(N)|n|) uniformly for 1<=|n|<=N^b, since (1+b)/s_g > 1/2+b. Summing all such l and moderate n is harmless. One may keep half the Gevrey exponent for summing the l tails.
* Otherwise q_n=N n-l has |q_n|>=N|n|/2. In the analytic central integral shift the contour from u=x to u=x-i t e with e=q_n/|q_n| and small fixed t=t0>0. The sign of this shift gives exp(-2pi t |q_n|) from exp(-2pi i q_n·u). Multivariable Cauchy/Stokes on the box translation accounts for the side faces x∈partial D, 0<=t<=t0, with fixed geometrical factors. It applies to the actual A_rho-valued analytic integrand: equivalently apply continuous linear functionals and the scalar Cauchy theorem, or iterated rectangular contour shifts; the Banach integrals exist by the uniform analytic bounds.

Choose the chart radius and t0 sufficiently small fixed so the growth term C2 N t(|x|+t) in (1), together with C1 L t², is bounded by a fixed smaller fraction of 2pi t |q_n| throughout the box and faces. This is possible uniformly because |q_n|>=N/2, L<=N and |x|<=sqrt(q)r. On the horizontal shifted box we obtain a factor exp(-c N|n|) (with no need to estimate the residual real Gaussian more sharply). On every side face the real vector satisfies |x|>=r, so the Gaussian gives exp(-c L r²) while the remaining imaginary-direction exponential is nonincreasing from t=0 by the same damping estimate. Thus

      ||∫_D F_N(X,u) exp(-2pi i q_n·u)du||_rho
        <= N^C exp(C log²N) [exp(-c N|n|)+exp(-c L r²)].

The side integrals are not silently omitted. Multiplication by the retained weighted cutoff coefficients and the exact signed external-character bound makes this superpolynomial after summing all moderate aliases, again because L=N^(1-a') dominates N^(1/2+b).

Additional fixed Gevrey masks on other distinguished coordinates can be treated by the same finite Fourier truncation; if they do not depend on u they contribute only additional external coefficients and do not alter the contour frequency. All actual cutoff/external-character uses are on the retained true chart and exact signed functional.

## 5. Large aliases: Gevrey nonstationary estimate beats the absolute root entropy

For |n|>N^b use the original compact Gevrey cutoff integrand for each individual true root, not its finite Fourier expansion and not the shrinking-strip signed bound. The anchor shift is real, so Gevrey derivative constants of zeta(xi_*+u) in u are uniform. The remaining analytic factor F_N is pointwise bounded by exp(CN) on a fixed complex u neighborhood of the compact support, by the assumed amplitude bound, analytic bounded centered S, and L<=N with analytic bounded c. Its fixed-order and all higher u derivative estimates follow by Cauchy with a fixed radius: at order j an upper bound exp(CN) C^j j!. Leibniz with the explicit Gevrey cutoff bounds gives

    ||D_e^j [zeta(xi_*+u) F_N(X,u)]||_1
        <= exp(CN) C^(j+1)(j!)^(s_g)

uniformly in the real actual target root and real unit derivative direction e. Here the cutoff is compactly supported strictly inside the analytic real chart, so extension by zero is smooth with the same uniform order and integration by parts has no boundary terms. Any fixed marker factors included in a_N obey the stated pointwise analytic hypothesis; arbitrary histories are not presumed to do so.

Integrating by parts j times in direction n/|n| and choosing j=floor(c (N|n|)^(1/s_g)) gives the pointwise Fourier estimate

    |∫ zeta(xi_*+u) F_N(X,u) exp(-2pi i N n·u)du|
         <= exp(CN-c (N|n|)^(1/s_g)).

This estimate uses all-order analytic parameter derivatives and actual Gevrey cutoff regularity, not a fixed-order nonstationary statement extrapolated to arbitrary aliases. Since (1+b)/s_g>1, the sum over |n|>N^b is smaller than exp(-c' N^(1+b)/s_g) times a fixed polynomial (the count of lattice points per radial shell grows only polynomially). Multiplying by the permitted absolute rooted library entropy exp(C'N) and any fixed polynomial Poisson/clock prefactors still leaves superpolynomial decay. Here, and only here and in the very-high cutoff Fourier tail, the unsigned root bound is intentionally used at domination scales above exp(CN).

Combining sections 3–5 proves the stated full nonzero-alias deletion.

## 6. Native application boundary

For the proposed native stationary reconstruction, the nonlinearity of the actual four-corner geometry is not replaced by a bare constant: the exact anchor and centered parameter identities must come from the true target arrays. The essential external alias phase is a true integral character precisely because that anchor is the seam-coordinate difference in the matched ordinary convention. The proof needs the centered stationary remainder S and phase increment phi in the full independent-date algebra, with their vanishing at u=0 and exponential date-dependence tail before root evaluation; it also needs the actual polynomial shrinking-strip signed marked-word estimate, and analytic control of the actual relative histories that remain in a_N. The source cce2dd8c supplies pure terminal dependence but does not assert these collective centered/history premises. Moreover the zero-alias integral, its exact stationary measure, and cancellation of the retained source/target skew are distinct tasks. No value of native J2 or weak Sine2 follows from alias deletion alone.
