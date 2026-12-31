# Exact signed compact two-clock localization of the complete microscopic Lévy equation

For every original finite deterministic spectrum (all N≥2) the complete signed one-ratio gauge-free central generator residual can be localized, with arbitrarily small dimension-uniform error, to a genuinely compact subset of positive complementary clocks n/N,M/N. This combines the preceding exact compact low-clock bound with a new exponential high-clock deletion. The proof uses uniform complex bounds on each radial variable separately, an exact Fourier inversion of smooth cutoffs, and no absolute amplitude estimate. In particular it applies unchanged to the original literal BGS operator. The remaining compact central signed amplitudes are not evaluated.

## 1. Both complex one-variable bounds

For fixed real 0<a<b let W_N be the complete normalized signed wedge with generator multiplier −4πMn/[N(M+n)], from the exact finite two-hole identity. It is holomorphic for Re a,Re b>0 by its absolute finite-N character series, antisymmetric on exchange, and zero on the diagonal. Its ratio representation W_N=(Z_N−Z_Haar,N)/(N²k_N) holds on 0<Re a<Re b by analytic continuation in either single variable with the other real.

There is a useful exact hyperbolic identity for the complex normalization:

    k_N = 4 sinh²(a/N) sinh²(b/N) /
                  [sinh²(b/N)−sinh²(a/N)],

obtained from the original A=e^−(b+a)/N,C=e^−(b−a)/N and sinh(b+a)sinh(b−a)=sinh²b−sinh²a. Consequently

    1/(N²k_N) = [csch²(a/N)−csch²(b/N)]/(4N²),

and using |sinh(x+iy)|²=sinh²x+sin²y,

    |1/(N²k_N)| ≤ [(Re a)^−2+(Re b)^−2]/4.                 (1)

The reciprocal extends holomorphically when sinh²(a/N)=sinh²(b/N), with a zero there. On the actual wedge 0<Re a<Re b, A,C are strictly inside the disk and the ratio identity has no pole. The signed series supplies its own antisymmetric continuation if the arguments cross; no division by a diagonal singularity is used below.

The compact-low theorem already proved |JZ_N(a,b)| uniformly bounded in Im b for a real>0 and fixed Re b>a, indeed O(a/Re b) when Re b≥3a. Its direct Herglotz pole proof works at any strictly separated positive real margins, with constants depending on those margins (the differences are bounded by 2a/(Re b−a) times the denominator positive fields). In conjunction with (1), this gives the first one-complex-variable bound.

We now prove the second bound, for **complex a and real b**, with r=Re a∈(0,b), t=Im a, h=b−a,H=b+a. The two radial phases of A,C are opposite: A=A_0 e^−it/N, C=C_0 e^it/N with A_0=e^−(b+r)/N, C_0=e^−(b−r)/N, 0<A_0<C_0<1. In the ratio's absolute value pair the numerator plus factor with the denominator minus factor, and vice versa, since λ_i^- is the conjugate of λ_i^+. Each modulus square ratio becomes a usual real-radius comparison at the same shifted angle:

    |1−C_0 e^iθ|² / |1−A_0 e^iθ|² ≤ C_0/A_0.

This is elementary since (C_0/A_0)|1−A_0 e^iθ|²−|1−C_0 e^iθ|²=(C_0−A_0)(1/A_0−C_0)>0. The product of the two unsquared ratios for one label is therefore ≤C_0/A_0=e^(2r/N). The normalized factor e^−2a gives the exact |F_N|≤1 for arbitrary t.

Use the same finite marked Herglotz fields and upper/lower poles z_t^±=±i H_v^±(t) as in the compact-low source (here the subscript t in a field denotes the complex height, not Im a). The ratio update P(z) is the same rational product with numerator poles z_h^+,z_h^- and denominator poles z_H^+,z_H^-. Crucially **swap the two numerator assignments**, which does not change P: put

    δ_+'=z_h^−−z_H^+,       δ_-'=z_h^+−z_H^-.

The opposite angular phases imply z_h^− differs from conjugate(z_H^+) only by the real radial change from b+r to b−r at exactly the same angle and positive weights; likewise z_h^+ differs from conjugate(z_H^−) by that real radial change. The derivative estimate |∂_u H_v^±(u)|≤Re H_v^±(u)/Re u, integrated along the real radial segment, gives

    |z_h^−−conj(z_H^+)|≤[2r/(b−r)] b_+,
    |z_h^+−conj(z_H^-)|≤[2r/(b−r)] b_-,

where b_±=Re H_v^±(H)>0. Subtracting the unswapped denominator adds the pure imaginary conjugation difference of modulus 2b_±. Hence

    |δ_±'|≤[2+2r/(b−r)] b_±.

The two-pole PV formula applies to any assignment of numerator poles; their assigned δ'_± now obey the favorable bound even when Im a is arbitrarily large. In detail the PV integral of P−1 is −iπδ'_+ + iπδ'_- + 2π i δ'_+δ'_−/(z_H^+−z_H^-), whose modulus is at most π[|δ'_+|+|δ'_-|+2|δ'_+δ'_-|/(b_++b_-)]. Multiply by |F_N|≤1 and average (each E_origin b_±=1), bounding the cross ratio by min(b_+,b_-). This proves |J Z_N(a,b)|≤C_{r,b} independent of N, all eigenvalues, and Im a. Again (1) gives the desired bound for J W_N.

Together we have established:

    sup_{N,U,τ∈R} ( |J W_N(a+iτ,b)| + |J W_N(a,b+iτ)| )
          ≤ C_{a,b}      for every fixed real 0<a<b.       (2)

The same proof is uniform on compact strictly interior positive real margins. No positivity assertion for both variables simultaneously complex is made or needed.

## 2. Smooth exponential-error high-clock deletion

Choose a fixed smooth cutoff ψ_H with 0≤ψ_H≤1 on [0,infty), ψ_H=1 on [0,1], ψ_H=0 on [2,infty). For R≥1 define χ_R(x)=1−ψ_H(x/R) for x≥0 and χ_R=0 for x<0 (smooth since it vanishes on a neighborhood of zero). Fix c>0 so small that c<a and c<b−a. Define g_R(x)=e^−2cx χ_R(x) on the real axis. It is smooth, supported in [R,infty), and rapidly decaying. With Fourier convention g_R(x)=(2π)^−1∫ g_hat_R(t)e^itx dt, direct differentiation and integration give

    ||g_R||_1 + ||g_R''||_1 ≤ C_c e^−2cR,
    ||g_hat_R||_1 ≤ 2||g_R||_1+2||g_R''||_1
                 ≤ C_c e^−2cR.                            (3)

Indeed |g_hat_R(t)|≤||g_R||_1, and integrating by parts twice gives ≤||g_R''||_1/t². For the derivatives of χ_R, each factor R^−1 or R^−2 is bounded by one and the support is still x≥R.

For the complex shift s(t)=−c−it/2,

    χ_R(j/N)=(2π)^−1∫ g_hat_R(t) exp(−2 s(t) j/N) dt.

The exact symmetric wedge shift identity then inserts χ_R(M/N)+χ_R(n/N) into the complete J series by

    (2π)^−1 ∫ g_hat_R(t)
       [J W_N(a+s(t),b)+J W_N(a,b+s(t))]dt.                (4)

Both real shifted margins a−c,b−c are positive and still strictly ordered against the unshifted other argument by the choice of c. Thus each integrand is uniformly bounded in t,N,U by (2), and absolute fixed-N character convergence justifies exchanging Fourier integration and sum. Equations (3),(4) prove that the *entire signed high-clock subtotal with symmetric multiplier (χ_R(M/N)+χ_R(n/N))/2 is O_{a,b,ψ_H}(e^−2cR)*, including all arbitrarily large clock sectors. This is not a bound on total absolute character variation.

Its complementary retained weight

    P_R(M,n)=[ψ_H(M/(RN))+ψ_H(n/(RN))]/2

equals one when both clocks divided by N are at most R, and vanishes when both are at least 2R. Since 0<M−n<N, it vanishes whenever M/N≥2R+1. Therefore this is a genuinely compact smooth high-clock cutoff.

## 3. Combined genuinely compact complementary-clock localization

Take another fixed smooth bump ψ_L with 0≤ψ_L≤1 on nonnegative arguments, ψ_L=1 near zero, and ψ_L=0 for x≥d_0 (some fixed d_0>0). The preceding compact-low theorem proves that inserting ψ_L(L n/N) into the complete J series costs O_{a,b,ψ_L}(1/L), uniformly arbitrary finite spectra, for L sufficiently large. Choose L>d_0 and R>2. Whenever ψ_L(L n/N) is nonzero, n/N<d_0/L<1 and M/N<n/N+1<2<R, hence P_R(M,n)=1 exactly. Thus the product localization

    P_{L,R}(M,n)=[1−ψ_L(L n/N)] P_R(M,n)

equals 1−ψ_L(L n/N)−[χ_R(M/N)+χ_R(n/N)]/2 on all actually contributing edges. The two deletion weights have disjoint support and there is no cross-error. The entire signed J series consequently obeys the uniform estimate

    | J W_N(a,b) − (J W_N(a,b) with weight P_{L,R}) |
       ≤ C_{a,b,ψ_L}/L + C_{a,b,ψ_H} e^−2cR.              (5)

The retained weight is zero for n/N sufficiently small (less than a fixed positive multiple of 1/L), zero for M/N≥2R+1, and lies in [0,1]. It is a true compact localization away from zero in the complementary clocks, with fixed L,R before any dimension limit.

For the literal U_N, to prove one-ratio J stationarity it is therefore sufficient to control only these compact positive-clock signed residuals (with arbitrarily large L,R chosen dimension-first), with no separate unbounded-clock tail or low-clock J estimate. Actual native cancellation in that compact region is still missing, and the unweighted raw zero-band slope B or the original canonical J₂ are not bounded by (5) alone. All conclusions preserve the exact unmeasured original W6 coefficients and require no ensemble replacement or absolute-amplitude dominance.
