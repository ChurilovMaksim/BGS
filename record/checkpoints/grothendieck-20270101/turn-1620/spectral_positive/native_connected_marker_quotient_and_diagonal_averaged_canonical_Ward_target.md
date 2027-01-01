# Native connected marker quotient: exact diagonal averaged canonical Ward target and sufficient seam-weighted log control

**Status.** This note identifies the exact remaining connected target compatible with the nonzero CUE null module and its all-order companion (8ed02ad8). It gives an exact reduced-dimensional averaged formula and a sufficient analytic quotient norm condition for the ACTUAL original canonical J₂, but **does not prove that condition**. It is not a weak-Sine necessity (unbounded determinant/trace coefficients can have rare large echoes), and unitarity alone does not force the Haar connected log support. No new native universality conclusion.

## 1. Formal connected quotient and a sufficient stable norm

Use exact native center-averaged primitive ratio Z_U(x,T,S) of TRACE1212 (one uniform common origin), and true selected matched Z_match=R L_N, R=(1−xT)(1−xS)/[(1−x)(1−xTS)]. L_N has fixed-radius uniform weighted coefficient norm and L_N(x,T,1)=L_N(x,1,S)=1; no inverse of a short primitive factor is asserted. All germs constant x^0=1, support p≥max(a,b), and same one-source identities. Define formal connected error

    C_N = log(Z_U/Z_match),
    E_N = (Z_U−Z_match)/R = L_N(e^(C_N)−1).

Logs formal in x-clock; no analytic nonvanishing needed on a macroscopic disk. C_N has zero x^0 and vanishes at either numerator variable=1. The semigroup support is preserved by products/inverses/log, and E_N satisfies exact one-source zero coefficient sums as TRACE1212. Haar reference log correction relative R has exact support a,b≥N (8ed02ad8). The native actual analogous smallness is not a consequence of finite-degree self-inversion (which constrains raw ratio polynomial, not logarithm) or mere unitarity.

For fixed B=7/4+ε, clip to coefficients p≤BN, a+b≤N. The complement is an ideal because all exponents nonnegative: discarded terms cannot return to this region under multiplication. Thus restriction to this finite quotient is an exact algebra homomorphism, and E_N in the quotient depends ONLY on clipped C_N, clipped L_N via the same exponential. This is stronger than truncating connected order at fixed k, since the nonzero CUE bare null module's companion uses all connected orders up to the physical clock bound. On this quotient use weighted coefficient norm

    ||F||_N=Σ_(p≤BN,a+b≤N)|F_(p,a,b)| N^((a+b)/N).

It is submultiplicative exactly, by additivity of a+b and removal of inadmissible products. L_N norm uniformly bounded because for large N, N^((a+b)/N) ≤ ρ^(p+a+b) for its fixed ρ>1. If **actual** ||clip C_N||_N=o(1), then

    ||clip E_N||_N ≤ ||clip L_N||_N (exp(||clip C_N||_N)−1)=o(1).

By TRACE1212 Eq(2), weighted normalized represented unmatched functional on a monomial of E times R costs O(1) off numerator seam a+b=N, and O(N) at that seam, uniformly canonical band. Indeed min((m−p)_+,N−a−b)≤N and O(N) m, normalized N^-2 after weights; isolated m=p derivative ab≤N² contributes O(1); at seam a+b=N the derivative ab can persist O(N) clocks giving O(N). The norm weight is ≥1 everywhere and exactly N on seam. Therefore actual unmatched canonical contribution is O(||clip E_N||_N)=o(1). Together with independently verified matched plateau this would give the desired actual canonical J₂→−4/3. This is a sufficient **connected** Ward bound, not a purported native estimate. It is deliberately strong in absolute coefficient sense; the selected positive and negative geometric sectors and dimension echoes show why naive absolute shell bounds can fail. The conclusion may hold under much weaker signed averages below.

One can allow an extra fixed-radius analytic connected component U_N with bounded weighted norm and one-source zeros: if actual C_N=U_N+remainder small in the above quotient, then L_N(e^U_N−1) has uniform fixed-radius exponential clock tail and one-source zero. Its shells p≤floor(N/4) vanish exactly in the canonical functional by TRACE1212, remaining ones exponentially small against polynomial N seam weights. The remainder after exp multiplication still small. Thus the useful hypothesis need not force every low finite connected coefficient near zero; an independently controlled analytic light component may be factored. No actual construction of such U_N from the full native hierarchy is given.

## 2. Exact diagonal aggregate target: only total numerator degree and mixed marker derivative

A weaker signed approach can work directly with diagonal connected fields. Let

    E_0(x,z)=E_N(x,z,z), E_12(x,z)=(D_T D_S E_N)(x,z,z),
    D_T=T∂_T, D_S=S∂_S,
    e0_(p,L)=[x^p z^L]E_0, e12_(p,L)=[x^p z^L]E_12.

These are exact sums of e_{p,a,b} and ab e_{p,a,b} over a+b=L. The canonical normalized unmatched contribution from TRACE1212 Eq(2) is EXACT

    Σ_(p≤BN,L<N) A_(p,L) e0_(p,L)
      + Σ_(p≤BN,L<N) N^-2 w(p/N) e12_(p,L)
      + Σ_(p≤BN) B_p e12_(p,N),                               (1)

    A_(p,L)=N^-2 Σ_(m≥p) w(m/N) min(m−p,N−L),
    B_p=N^-2 Σ_(m≥p) w(m/N).

Terms L>N never contribute. All weights w supported in canonical band; A=O(1), B=O(1/N), interior mixed weight O(1/N²). This formula retains exact seam multiplicity and isolated m=p derivative; no off-diagonal marker coefficient is needed separately once the total-degree sum and mixed derivative aggregate are known. In particular exact low p shells with p≤floor(N/4) cancel in (1), rather than requiring their individual smallness. This is a concrete averaged connected diagnostic complementary to the stable null module's specific marker coefficients.

Let C=C_N and L=L_N, and restrict to T=S=z only AFTER differentiating. Then

    E_0=L(e^C−1)|_diag,
    E_12=[L_TS(e^C−1)+L_T e^C C_S+L_S e^C C_T
                      +L e^C(C_TS+C_T C_S)]|_diag.             (2)

Subscripts D_T,D_S. Thus the actual signed target (1) needs only diagonal C, its two first marker derivatives and its mixed derivative on that diagonal (plus known classical light). Their sum first derivative D_z C_diag is already determined by C_diag; only difference and mixed field separate. This does not claim that individual CUE coefficient Ward identities are necessary for the native target; e.g. precise cancellation may occur only after weighted averages (1) and exponent nonlinearities (2). In the Haar reference, clipped C relative R is identically zero by 8ed02ad8, so the exact companion of the 4th connected null sector lies in higher connected orders before taking (2). Actual native geometry could instead prove the weaker averaged (1) without pointwise Haar.

## 3. Exact relation to positive ratio probes and self-inversive diagonal Ward, but no actual estimate yet

For real 0<x<1, original one-shore coefficients F_p(T) defined by D_U(zT)/D_U(z)=Σ_p z^p F_p(T) give exact Gram expansion Z_U(x,T,S)=Σ_p x^p F_p(T) overline(F_p)(S). Along complex diagonal T=S=ζ this is generally not positive (conjugation acts on coefficients only), but Cauchy–Schwarz bounds

    |Z_U(x,ζ,ζ)|² ≤ Z_U(x,ζ,bar ζ) Z_U(x,bar ζ,ζ),

and same type of derivative Gram bounds from F'_p. The right branch factors are genuine positive determinant ratio expectations at conjugate shifts; however their actual high angular Fourier tails are not controlled by the local positive probe identities alone. C_N logarithm can have zeros of Z_U obstructing a global analytic branch on such circles; the coefficientwise formal target above avoids assuming a global log. Native dimension echo/rare-cluster examples prevent treating these global norms as automatically Haar from weak microscopic laws. Thus one cannot presently turn this exact diagonal reduction into an actual Hardy bound without further native information.

For finite U unitary, exact self-inversive raw ratio relates

    Z_U(x,T,S)=(xTS)^N Z_U(x,1/(xS),1/(xT))

as the numerator-polynomial coefficient identity with denominator fixed and neutral clocks (formal Laurent substitution legitimate in the finite numerator variables). In particular for x∈(0,1), real diagonal y, Q_x(ζ)=Z_U(x,ζ/sqrt x,ζ/sqrt x) is self-reciprocal of degree2N: Q_x(ζ)=ζ^(2N)Q_x(1/ζ). It is positive at real positive ζ by Gram (F_0=1). Hence exact log radial derivative at ζ=1 equals N. At the physical coincidence y=1 (ζ=sqrt x), one-source identity gives Z_U=1, first derivatives zero and mixed derivative Σ_{m≥1} x^m |Tr U^m|². Also for y real outward from 1 to 1/sqrt x, each eigenangle factor obeys |1−sqrt x y e^(iθ)|²≤y |1−sqrt x e^(iθ)|², so diagonal ratio ≤y^N and ≥1. These exact positive/radial Ward facts are not enough to obtain the target microscopic curvature at y=1, or its signed high-band clock decomposition: an endpoint derivative does not fix a polynomial's interior curvature, and deterministic rigid spectra provide counterexamples to universal CUE. No conclusion that actual C_N satisfies either norm condition or averaged (1). The open gap is a true native connected determinant/positive ratio estimate or another coupled global mechanism controlling these weights, not more independent spectator completions.
