# The pinned, unmasked second-clock dimension law at bounded resolution

**BGS-TRACE-509 (scoped).**

Let μ_r be the dimension-Cesàro distribution of Y_N=|Tr U_N(10⁻⁸⁰)^2|², N≡r mod 16 for a fixed **odd** r. No randomization is applied to U_N. Let W=(1/8)|Z₁+⋯+Z₈+√2 Z₉+√2 Z₁₀|² for ten independent uniform unit complex numbers. Then, on each such residue and in the all-odd mixture,

    W₁(μ_r,Law(W)) < 3·10⁻¹⁸,   sup_x |μ_r((−∞,x])−Pr(W≤x)| < 10⁻¹⁵.    (1)

There is an exact finite band statement underneath the approximations: no nonzero integer character of angular ℓ¹ frequency ≤10²² survives on the true cyclic orbit. In particular every moment through degree floor(10²²/22) equals its nine-independent-angle expression **with the genuine coefficients at the pinned coupling**. Not asserted: that all frequencies dephase, that the actual subgroup is the full torus, or that its pushforward is exactly W. The limit in dimension precedes any comparison. These are native fixed-return-time statistics, not a local-eigenphase or Heisenberg-time CUE test.

## Holomorphic parameter control and literal-frequency separation

Use the nine angular action increments A(τ), the postkick two-site equations and the exact real quadratic-field jets of [the seven-stage calculation](physical_native_finite_dimension_action_filtration.md). In dimensionless angular variables with s=2πτ,

    A(τ)=τ Σ_{j≥0} d_j s^j/(j+1),      A₀(τ)=τ/5.                         (2)

We give a larger analytic disk specifically for the *closed Hamiltonian orbit and action derivative*. No corresponding extrapolation of the quantum amplitudes or action-generating kernel is required. The Fourier ℓ¹ norm of the physical potential a(x,y) is <2 by expanding cos(7x), (1−cos(7x))(1+cos x), its product with sin x, constant −1/10 and (1+cos(7x))(1−cos x)(−3cos y+4sin y)/500. Its harmonics obey |k_x|≤9, |k_y|≤1. On the angular strip max |Im(x,y)|≤0.1 this gives |a|≤2e<6, |X|_∞≤18e<50 and ||DX||_∞≤180e<500, for X=(−a_y,a_x). Fix S₀=10⁻⁴. From an initial position within .07 in complex sup norm of its bare real site, the time-s flow kick H_s(z)=φ_s(z)−z exists holomorphically on |s|≤S₀ and stays in the strip: integration along the time segment displaces by ≤50 S₀<.03, using continuation/Picard. Its derivative has norm ≤exp(500 S₀)−1 by the variational equation.

Let u_S,u_T be both postkick deviations of the two-sheet closed orbit. Its linear system u_S=L u_T+h_S, u_T=L u_S+h_T uses h_S=H_s(z_S^0+L u_T) and h_T=H_s(z_T^0+L u_S), with the fixed bare lattice lifts removed. The inverse blocks for the fixed point are

    K=(I−L²)⁻¹=[[1/2,3/4],[3/8,1/2]],  KL=[[0,1/4],[1/8,0]].

Thus the paired fixed-point map (K h_S+KL h_T, K h_T+KL h_S) maps ||u||∞≤.01 into itself, by (1.25+.25)50S₀<.01. Here ||L||∞=7 ensures the .07 initial margin. Its Lipschitz constant is ≤1.5·7·(exp(.05)−1)<.54, uniformly in the disk. Its limit is holomorphic there, and for real s near 0 equals the physical periodic orbit by uniqueness. Both sites stay in the strip. Consequently the action derivative g_i(s)=a(z_S(s))+a(z_T(s)) is bounded by 12, uniformly, also for the constant protected g_0. Cauchy therefore gives |d_{i,j}|≤12 S₀⁻ʲ. On dividing (2)'s scalar tail after order j by |τs^j|, for h with ||h||₁≤H=10²² the absolute tail is at most

    12H|s| S₀^{−j−1}/(1−|s|/S₀) < 14H |s| S₀^{−j−1}.                  (3)

Now take τ=10⁻⁸⁰, so 0<s<7·10⁻⁸⁰. For each nonzero h in this band, take the first index j with x=h·d_j≠0; it exists by j≤6, by the exact nine-dimensional rank. At j≤1 the clearing denominators are ≤10⁶, and the conjugate is bounded by 81H (see the [first two exact rows](physical_native_second_clock_literal_moment_transfer.md)). The algebraic norm gives |x|≥1/((10⁶)²·81H); compare after division by j+1 with (3), which is <10⁻⁴⁷ in these two cases. At j≥2, both earlier √2 parts vanish, which forces h₅=h₆ and h₇=h₈, because the two independent paired rows are proportional to (1,1) and (587520,602880). By the conjugate-pair structure h·d_j is then rational. The exact common denominators of d_2,…,d_6 are

    8000000000, 6000000000000, 768000000000000000,
    240000000000000000000, 184320000000000000000000000.

Each is <2·10²⁶, hence |x|/(j+1)≥1/(7·2·10²⁶). Even at j=6 the tail (3) is <9.8·10⁻²⁹, less than half that lower bound. Thus h·A(τ)≠0 literally. All |16 h·A|≤16·12Hτ<1, so exp(i16 h·A)≠1, not just h·A≠0 formally. The same margins imply the coarse uniform separation |h·A|>10⁻⁵⁹⁰ in this band, using |s|>|τ|. No independence at unrestricted frequency is used.

Let F_r(θ;τ) denote the true leading trace polynomial of the [moment calculation](physical_native_second_clock_literal_moment_transfer.md), with the three protected terms at exponents 9,−11,−1 and all true complex amplitudes. Define ν_r as the law of |F_r(θ;τ)|² when θ is Haar on T⁹, merely a comparison model. The nine-dimensional phase laws with the actual cyclic rotation and with full Haar agree on every Fourier polynomial supported in ||h||₁≤H, by the exact geometric-series criterion above. The Fourier degree of |F_r|^{2d} in these units is at most 22d. Consequently μ_r and ν_r have the same polynomial moments through degree D=floor(H/22). This does **not** make a moment-matching assertion against W itself: versus flat amplitudes we instead use the pointwise coupling | |F_r|²−|F_{r,flat}|² |<10⁻⁶⁹.

## Uniform quantitative comparisons

For odd r the actual coefficient magnitudes at exponents 9,−11 are <.51 each (flat modulus 1/2), the mixed −1 coefficient is <.01 (flat value 0), and each of the eight unprotected coefficients is in (1/3,.36) (flat modulus 1/√8). All follow from |b_n−1/√32|≤10⁸|τ|/(2π). Thus the sum of magnitudes A_*<4 and the sum weighted by exponent ℓ¹ norm B_*<14. The space of Y values for the limiting pushforwards lies in [0,16].

**Wasserstein.** Let J_K=F_K²/∫F_K² be the normalized square of the circle Fejér kernel F_K=(sin(Ku/2)/sin(u/2))²/K, using du/(2π). Its bandwidth is 2(K−1), and ∫F_K²=(2K²+1)/(3K) by its triangular Fourier coefficients. Since F_K≤min(K,π²/(K u²)) for |u|≤π, splitting at π/K gives ∫|u|F_K²≤π. Thus ∫|u|J_K<5/K. Take K=floor(H/18), so tensor convolutions on nine coordinates have Fourier support ℓ¹≤18(K−1)<H. For any scalar 1-Lipschitz test g and G(θ)=g(|F_r(θ;τ)|²), use |exp(iu)−1|≤|u| separately in every monomial: ||G−J_K^{⊗9}*G||∞≤2 A_* B_*·5/K<560/K. The smoothed integrals agree for the two phase measures, so W₁(μ_r,ν_r)≤1120/K; the true-to-flat pointwise adjustment adds <10⁻⁶⁹. This is <3·10⁻¹⁸.

**Distribution functions.** The comparison ν_r has an energy density bounded by 72. Conditional on the protected part, the complex amplitude is its translate plus eight independent circle steps of radii >1/3. Their joint planar characteristic function has modulus ≤min(1,(12/|k|)^4). In fact J₀(t)=π⁻¹∫₀^π e^{it cos u}du has |J₀(t)|≤min(1,2/√t): for t≥2 remove the two endpoints of length a=√(2/t), integrate by parts on [a,π−a] to get a remainder of modulus ≤4/(t sin a), and use sin a≥5a/6. The prefactor (2√2+24/(5√2))/π is <2. For t<2 the bound by 1 suffices. Apply the estimate to each of the eight radii. Fourier inversion gives planar density ≤(2π)⁻¹∫₀^∞r min(1,(12/r)^4)dr=144/(2π); area of an annulus in an energy interval of length ε is at most πε, proving the 72 bound. This argument also applies to the flat comparison law W.

For X in [0,16] symmetrize y=±arccos(X/8−1) onto the circle (equal signs). The symmetrized ν_r has density at most 288 with respect to ordinary angular length (Jacobian at most 8 and sign factor 1/2), and μ_r,ν_r have identical cos(k y) moments for 0≤k≤D by Chebyshev polynomials; the sine moments vanish by symmetry. Thus the symmetrized measures have identical convolution by any trigonometric kernel of bandwidth D. Put n=floor(D/16) and smooth with normalized F_n^{16}, of bandwidth 16(n−1)≤D. For |u|≤1/n we have F_n≥4n/π². For |u|≥δ=24/n we have F_n≤π²/(n u²). By integrating these bounds respectively to lower bound the normalizer and upper bound the tails,

    Pr_kernel(|u|>δ) ≤ (π⁴/4)^16/(31·24^31) < 25^16/(31·24^31) =: ε.

For an arc I its first measure is at most the common smoothed mass on I_δ plus ε, hence at most the second unsmoothed mass on I_{2δ} plus 2ε. Apply the complement for the opposite inequality (or use inner arcs). A CDF event X≤x is a single symmetric circle arc; changes of boundary angles have total added length ≤4δ, also near the endpoints. Hence the distance of these CDFs is at most 1152δ+2ε<9.733·10⁻¹⁶, valid without assuming a density for μ_r. ν_r→Law(W) in the pointwise energy coupling above changes the CDF by ≤72·10⁻⁶⁹. This proves (1).

**Optional finite cutoff scope.** For sufficiently large X the crude finite-cutoff Wasserstein estimate on each fixed progression is 3·10⁻¹⁸ + 10⁷⁰⁰/X + O_τ(log(2X)/X). Indeed for every nonconstant mode of the 9D approximant the geometric sum divided by the progression count is ≤200·10⁵⁹⁰/X by the preceding explicit separation. Normalize g(0)=0; the smoothed function has L² norm ≤16. Its Fourier ℓ¹ norm is ≤16(4K+1)^{9/2} by Parseval/Cauchy. The last error is the fixed-clock stationary remainder on taking scalar squared magnitudes and applying g. This estimate advertises how unhelpfully enormous a sufficient explicit dimension scale can be, not that dimensions of that scale have been simulated.

## An actual bounded short-clock deviation from the Haar benchmark

Take g(x)=exp(−x/2), a bounded 1/2-Lipschitz test on the nonnegative axis. For W its d-th moment equals

    (d!)² 8^{−d} [t^d] (Σ_{k≥0} t^k/(k!)²)^8 (Σ_{k≥0} (2t)^k/(k!)²)^2,

by expanding the walk with independent angular phases. Alternating Taylor polynomials of degrees 39 and 40 enclose exp(−x/2) for every x≥0 (Taylor's integral remainder). Exact rational coefficient arithmetic, then the Wasserstein margin, gives on each odd progression and overall

    0.565339354755424 < lim avg exp(−|Tr U_N²|²/2) < 0.565339354755427.     (4)

For Haar V_N, |Tr V_N²|²→Exp(mean 2) in distribution: the stabilized d-th moment equals 2^d d! for N≥2d by the unitary power-sum/Schur-character identity, and these moments determine the exponential law. See [Diaconis–Shahshahani, On the eigenvalues of random matrices (1994)](https://doi.org/10.1017/S0021900200106989). Its limiting bounded expectation in (4) is 1/2, a >0.0653 discrepancy. This explicitly rejects equality of the *dimension-smoothed native fixed-second-clock law* with the Haar fixed-second-clock benchmark. It neither contradicts nor proves the microscopic BGS/Sine₂ claim.
