# The exact unweighted low-complementary-clock seam is the ergodic density distribution

The preceding compact two-clock localization removes the low signed seam of the central J generator uniformly in all finite spectra. Here the same exact compact lower-clock extraction is applied to the **unweighted** complete signed ratio/character residual. Its low-clock dimension-first limit need not vanish: it is identified exactly in terms of the distribution of the ergodic-component intensity Lambda. Thus the original unweighted compact interior residual measures precisely the difference from the sine mixture at the same component intensities, not the broad density defect.

## 1. Uniform complex unweighted bounds and high-clock deletion

For each finite U_N write W_N(a,b)=(Z_N−Z_Haar,N)/(N²k_N), with its absolutely convergent antisymmetric signed two-clock expansion as already established. Both in the half-plane with a real contrast and complex b, and in the half-plane with b real and complex contrast a, on strict real wedge 0<Re a<Re b, the preceding compact localization proof established |F_N|≤1 without auxiliary count estimates. It follows that |Z_N|,|Z_Haar,N|≤1 by averaging. The exact reciprocal bound

    |1/(N²k_N)|≤[(Re a)^−2+(Re b)^−2]/4

therefore gives uniform |W_N| on either separate complex tube with fixed real margins, all N and all spectra. The high-cutoff proof via Fourier inversion of e^−2c x[1−ψ_H(x/R)] and downshifts of either radius gives exactly the same unweighted high-tail deletion O(e^−2cR), for any fixed smooth high cutoff ψ_H=1 on [0,1], zero on [2,infty). The compact retained weight P_R=[ψ_H(M/(RN))+ψ_H(n/(RN))]/2 is supported in M/N≤2R+1 using M−n<N. No stationarity of the new generator or density condition is used.

## 2. Complex-b weak limits and broad midpoint asymptotic

Let the actual rooted finite spectra along any subsequence converge weakly vaguely to a stationary law P of finite mean intensity ≤1. Let Lambda denote its finite nonnegative ergodic-component intensity. For a fixed real contrast a>0 and any complex b with Re b>a, the analytic normalized ratio at the finite common origin has the exact exponential formula

    F_N(a,b)=exp[−∫_(b−a)^(b+a) Σ_i K_{N,z}(y_i) dz],
    K_{N,z}(y)=(1/N)(1−r²)/(1−2r cos(2πy/N)+r²),
    r=e^−z/N,                                              (1)

with y_i the N root positions relative to the common origin, represented in [−N/2,N/2). The path is the horizontal real length 2a segment. This kernel is the half-sum of the two opposite normalized Herglotz kernels, so Re K_{N,z}>0 whenever Re z>0. The plus/minus **combined** value, unlike either absolute imaginary Herglotz field, loses its 1/y tail.

For fixed z with Re z>0 it converges locally uniformly to

    K_z(y)=2z/(z²+4π²y²),                                  (2)

and satisfies |K_{N,z}(y)|≤C_z/(1+y²) uniformly for N large, |y|≤N/2. To see the latter, factor the denominator into (1−r e^(2πiy/N))(1−r e^(−2πiy/N)); beyond a fixed multiple of |z| each factor's modulus is bounded below by c |y|/N from the sine formula, uniformly up to the half-circle boundary, and in the remaining compact range the positive real height gives c_z/N. The numerator divided by N is O_z(N^−2). These estimates and local convergence are uniform on the fixed compact height segment in (1). Thus common-origin first intensity exactly one bounds the expected omitted kernel tails by C_z/R. Weak convergence on compact supports passes (1) to the complex line ratio

    Z_P(a,b)=E_P exp[−∫_(b−a)^(b+a) Σ_{y∈ξ} K_z(y) dz],

also when intensity is lost. For this use bounded continuity of the exponential on the closed right half-plane (both real parts nonnegative and modulus ≤1); the omitted kernels' mean absolute tails vanish. No Herglotz gauge or unbounded intensity convergence is asserted.

For any fixed ζ with Re ζ>0 the complex kernel K_ζ is L¹ on the line and integral one. For example compute it for positive real ζ by the elementary Cauchy integral, and extend analytically to the right half-plane by locally dominated integration. Stationarity and the component ergodic theorem give

    ∫ (1/L) K_ζ(y/L) ξ(dy) → Lambda   in L¹(P),     L→∞.  (3)

Indeed approximate the complex L¹ kernel by linear combinations of finitely many compact interval indicators. For the basic one-sided interval average, apply the stationary continuous-flow ergodic theorem to the integrable test ξ([0,1]); comparison of its time integral over [0,L] with ξ([0,L]) costs only the expected counts in the two unit endpoint collars, which is O(1), so after division by L the error vanishes in L¹. The conditional mean of the test with respect to the translation-invariant sigma field is Lambda. The same applies in the negative direction; differences of such one-sided intervals give every fixed rescaled compact interval. Thus each interval average converges in L¹ to its length times Lambda. The error mean is bounded by the original finite first intensity times the L¹ approximation error, and the same is true for the limiting Lambda term. This argument does not require ergodicity or preservation of all finite-N labels.

In particular for b_L=b_0+L−itL/2, any fixed real b_0,t, the height z on [b_L−a,b_L+a] satisfies z/L→ζ=1−it/2 uniformly. The scaling K_z(y)=L^−1 K_{z/L}(y/L), together with L¹ continuity of K_ζ in its parameter and (3), gives convergence of the integral in the line ratio to 2a Lambda in L¹. Hence its bounded exponential expectation converges to

    Z_P(a,b_L) → mathcal L(2a):=E exp(−2a Lambda).          (4)

The finite Haar formula analytically continues to this same complex half-plane; after dimension-first limit it is
Z_0(a,b)=(b²e^−2a−a²e^−2b)/(b²−a²). In the broad direction b_L it tends to e^−2a, and the normalization N²k_N tends dimension-first to 4a² b²/(b²−a²), hence to 4a² along b_L. Therefore

    lim_(L→∞) lim_(N→∞ along P) W_N(a,b_L)
        = D(a):=[mathcal L(2a)−e^−2a]/(4a²).                (5)

This is for each fixed Fourier direction t. We will not assume a simultaneous-in-N,L,t weak approximation.

## 3. Exact compact lower-seam extraction

Take a fixed smooth real ψ with 0≤ψ≤1 on nonnegative arguments, equal to one near zero and supported on [0,d_0] there. Extend it smoothly with compact support to the entire real line. For g(y)=e^(2y)ψ(y), use its integrable Fourier transform g_hat. Exactly as in the compact low J theorem, for s(t)=L−itL/2, the unweighted signed series with symmetric multiplier ψ(Ln/N)+ψ(LM/N) becomes

    (2π)^−1 ∫ g_hat(t)
            [W_N(a+s(t),b)+W_N(a,b+s(t))]dt.

Every nonempty exterior block requires M+n≥N+1 and M>N/2. For L>2d_0 the second marker ψ(LM/N) is identically zero. Swap the first W_N arguments antisymmetrically, and apply the separate complex uniform bound from section 1 to both terms (for sufficiently large fixed L). The resulting bound is independent N,L,t since each real contrast is the original fixed a or b and the other radius is broad. Thus dominated convergence first along the given weak subsequence, for fixed L and each t, and then as L→∞ using (5), gives the exact density seam limit

    lim_(L→∞) lim_(N→∞ along P)
       W_N(a,b) with weight ψ(Ln/N)
           = D(a)−D(b).                                   (6)

Indeed (2π)^−1 ∫ g_hat(t)dt=g(0)=1. This identifies the complete original **signed** compact low-clock subtotal, not its absolute variation or raw low-band form-factor sum.

## 4. The compact interior residual is exactly the deviation from the correct sine mixture

Define P_{L,R}(M,n)=[1−ψ(Ln/N)] P_R(M,n). If L>d_0 and R>2, the lower deletion and the high deletion have disjoint support since a low n/N<1 forces M/N<2. Therefore subtracting (6) and the uniform high error from the full W_N gives

    lim_(L,R→∞ after dimension limit)
        [W_N(a,b) with weight P_{L,R}]
      = [Z_P(a,b)−Z_0(a,b)]/k(a,b) − D(a)+D(b),             (7)
    k(a,b)=4a²b²/(b²−a²).

If for a fixed pair L,R the inner limit of the compact residual is not separately known, the same statement is read as limsup absolute difference to the displayed right side tending to zero: the full unweighted W_N and the low-cutoff evaluation do converge at fixed L, and the high error is uniform exponentially small in R. No intermediate signed-limit assertion is needed.

Now

    k(a,b)[D(a)−D(b)]
        = [b²(mathcal L(2a)−e^−2a)−a²(mathcal L(2b)−e^−2b)]
            /(b²−a²).

Consequently the right side of (7) is exactly [Z_P(a,b)−Z_mix(a,b)]/k(a,b), where Z_mix is the one-ratio expectation of the mixture of Sine intensities distributed as the same Lambda:

    Z_mix(a,b) = [b² mathcal L(2a)−a² mathcal L(2b)]/(b²−a²).

In particular for unit component density the compact low seam vanishes in the required iterated order without applying J; for varying component densities it reproduces their complete scalar Laplace defect. The entire nontrivial scalar structure beyond density is captured by the compact interior signed residual. This also explains precisely why the derivative (∂a+∂b)J W=2π∂a∂b W eliminates the density seam D(a)−D(b): its mixed derivative vanishes. No conclusion that the native compact residual vanishes, that native Lambda=1, or that unbounded pair statistics are uniformly integrable is asserted. The original BGS/J2 targets remain open.
