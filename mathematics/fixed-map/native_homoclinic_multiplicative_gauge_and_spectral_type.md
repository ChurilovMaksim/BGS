# No measurable multiplicative gauge for the actual homoclinic action, with quantitative native nonalignment

**Registry:** BGS-TRACE-1247.


**Theorem.** Take the literal fixed-\(\tau\) actual stationary potential \(V_\tau\) and exact homoclinic difference from the audited exact_homoclinic_potential H1–H10, in the forward bare \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) coordinate. Put \(\lambda=3+2\sqrt2\), \(d=(1/\sqrt2,-1/2)\bmod\mathbb Z^2\), \(D(z)=C_\tau(z,d)=D_{\tau,\infty}(z)\), \(H(q,p)=q+D(q,p)\) with its degree-one q-lift. The actual nonlinear phase \(e(ND)\), and also the full leading homoclinic phase \(e(NH)\) for integer \(N\ne0\), are **not measurable multiplicative coboundaries up to a constant over translation by d**, either under Haar or under the actual pullback inverse-stability Gibbs equilibrium. In particular this closes the *measurable* multiplicative-gauge possibility explicitly left open in H10, not just a continuous/additive gauge. The proof uses the exact actual two-generator cocycle and Pell near-return, not comparison rephasing or generic parameters.

In addition the pushforward of Haar by the real difference \(D\) has a nonzero absolutely continuous component of mass at least \(\sqrt2\pi^2\tau/1000\), by the known monotone phase map and its actual singular derivative. This gives a uniform asymptotic gap from perfect phase alignment of \(e(ND)\) and a polynomial quantitative gap for \(e(NH)\) from the existing Frostman theorem. A common Markov-cylinder comparison transfers them with an arbitrarily small explicitly \(O(\tau)\) power loss to the native inverse-stability Gibbs weights. These are actual phase-only nonalignment and approximate-measurable-gauge estimates, not an estimate of the full unsigned or signed Heisenberg double sum. TRACE-1133 concerns action equidistribution with inverse-stability one-orbit marks, rather than this exact homoclinic translation cocycle. The previously audited logarithmic blank winding theorem already bounds every individual nonzero actual crossed coefficient more strongly than the elementary pointwise polynomial gap obtained here; the new content is the whole measurable cohomology obstruction and its quantitative native near-return mechanism.

Throughout \(e(s)=e^{2\pi i s}\). Denote normalized Haar by \(m_0\), to distinguish the integer physical return clock. Use the audited Hölder exponent \(\alpha=\log(29/5)/\log\lambda\) (any smaller fixed positive exponent also works), and the fixed actual phase map \(D\) with finite Hölder norm from phase_map_frostman §§1–3.

## 1. Exact homoclinic cocycle at large Pell near-returns and quantitative Haar factorization

The true stationary orbit correction H2 is \(S_m V_\tau\), where the symbol S in \(S_m\) means additive sums along the linear map. For every homoclinic translation a, its exact uniformly convergent real difference is
\[
 C(z,a)=\sum_{k\in\mathbb Z}[V_\tau(S^k(z+a))-V_\tau(S^kz)].
\]
The audited H5 identities give \(C(z,a+b)=C(z,a)+C(z+a,b)\) and \(C(Sz,Sa)=C(z,a)\) as exact **real** equalities. Let \(t_j=\operatorname{Tr}S^j=\lambda^j+\lambda^{-j}\in\mathbb Z_{>0}\), \(j\ge1\). Cayley–Hamilton gives \(S^j+S^{-j}=t_j I\). Since d is homoclinic, \(\|S^{\pm j}d\|_{\mathbb T^2}\le C\lambda^{-j}\), hence \(t_jd=S^jd+S^{-j}d\to0\) on the torus. The cocycle and covariance give exactly
\[
 \sum_{\ell=0}^{t_j-1}D(z+\ell d)= C(z,t_jd)
       =D(S^{-j}z)+D(S^jz+S^{2j}d).                          \tag{1}
\]
Put \(F_N^D(z)=e(ND(z))\) for real \(N\ne0\), and \(F_N^H(z)=e(N(q+D(z)))\) for integer \(N\ne0\) so that it is a torus function. In the latter case summing q along the translation gives the common phase \(e(N d_q t_j(t_j-1)/2)\) and the character \(e(Nt_j q)\). By the exact integer matrix identity above, that character splits as \(e(N(S^{-j}z)_q)e(N(S^jz)_q)\). Here torus reductions change nothing for integer N. Therefore for either F=F_N^D or F_N^H, up to a common unit scalar \(\zeta_{N,j}\) (one for D, the indicated quadratic translation factor for H),
\[
 \prod_{\ell=0}^{t_j-1} F(z+\ell d)
   =\zeta_{N,j} F(S^{-j}z)F(S^j z)
                      +O(C |N|\lambda^{-2\alpha j})           \tag{2}
\]
uniformly in z. Indeed the only error consists in replacing the D value at \(S^j z+S^{2j}d\) by D at \(S^jz\); \(\|S^{2j}d\|\le C\lambda^{-2j}\). We used no q-coordinate correction in this replacement.

Write \(\phi_N^F=\int F\,dm_0\). A direct arithmetic Fourier approximation proves
\[
 \left|\int F(S^{-j}z)F(S^jz)\,dm_0(z)-(\phi_N^F)^2\right|
                      \le C(1+|N|)\lambda^{-\alpha j}.        \tag{3}
\]
Here are details avoiding an unstated mixing constant. The positive one-dimensional normalized squared Fejér (Jackson) kernel of degree \(2R\) has finite Fourier support, total integral one, and \(\int |x|^\alpha J_R(x)dx\le C R^{-\alpha}\): Fejér is bounded by \(\min(R,C/(R\|x\|^2))\), its squared integral is comparable to R by the central peak, and integration of the resulting \(C R/(1+R\|x\|)^4\) bound gives this moment. Its two-dimensional tensor product approximates any Hölder F in sup norm by \(F_R\) with error \(C[F]_\alpha R^{-\alpha}\), preserves its average, and has \(\|F_R\|_\infty\le1\) when \(|F|=1\). Here \([F_N]_\alpha\le C(1+|N|)\), also for H via its degree-N character times \(e(N D)\).

For every nonzero integer vector l the expanding projection in the adapted eigenbasis of \(S^T\) has magnitude at least \(c/|l|\), by the exact quadratic irrational bound \(|\sqrt2 l_1+l_2|\ge c/|l|\) following from \(2l_1^2-l_2^2\) a nonzero integer (the orientation of the eigenprojection changes only a fixed constant). Therefore \(|(S^T)^{2j}l|\ge c\lambda^{2j}/|l|\). Choose integer \(R=\lfloor c_* \lambda^j\rfloor\) with fixed sufficiently small \(c_*>0\) for the two-dimensional support constants. No two nonzero integer frequencies in the support of \(F_R\) can satisfy \(k+(S^T)^{2j}l=0\). By Haar invariance change variables \(w=S^{-j}z\); the integral of \(F_R(w) F_R(S^{2j}w)\) equals its mean squared exactly by Fourier orthogonality. The approximation error proves (3), with small j absorbed by constants. Combining (2),(3):
\[
 \left|\overline{\zeta_{N,j}}\int\prod_{\ell<t_j}F(z+\ell d)\,dm_0
                                 -(\phi_N^F)^2\right|
                  \le C(1+|N|)\lambda^{-\alpha j}.            \tag{4}
\]

If there were measurable \(U:\mathbb T^2\to\mathbb S^1\) and a constant unit c with \(F(z)=c\,U(z+d)\overline{U(z)}\) a.e., the same t_j-fold product would telescope to \(c^{t_j}U(z+t_jd)\overline{U(z)}\). Translations are strongly continuous in \(L^2(m_0)\) (approximate measurable U by continuous functions). Since \(t_jd\to0\), the absolute value of its integral tends to one. But (4) forces it to tend to \(|\phi_N^F|^2<1\). For D this strict inequality follows from continuity and nonconstancy (the audited nonzero isolated Fourier orbit sum in H8–H9); if a continuous real nonconstant D on the connected torus had a constant \(e(ND)\), its image would lie in a discrete translate of \(N^{-1}\mathbb Z\), impossible. For H the q-degree-one lift gives nonconstancy of \(e(NH)\) for every nonzero integer N. This contradiction excludes the measurable multiplicative gauge in both cases.

## 2. Actual absolutely continuous component of the D phase and pointwise gap for H

The known monotonicity theorem says \(q\mapsto H(q,p)\) is continuous strictly increasing at every fixed p, with \(H(q+1,p)=H(q,p)+1\). Thus its periodic q-derivative measure \(\mu=d_q H\) on the torus is positive of mass one; equivalently it disintegrates as \(dp\,\mu_p(dq)\), the degree-one Stieltjes measure on each fibre. The audited H10 at the isolated Fourier orbit \(k_j=(S^T)^j(1,0)\) gives
\[
       \widehat{\mu}(k_j)=2\pi i(k_j)_q\,\widehat D(k_j)
                  \longrightarrow -\sqrt2\pi^2 A_v,\qquad
          |A_v|\ge\tau/1000.                                \tag{5}
\]
The precise sign of (5) is irrelevant, its modulus is nonzero. Write \(\mu=h\,dq\,dp+\mu^s\) with \(\sigma=\mu^s(\mathbb T^2)\). The Fourier coefficients of the \(L^1\) density h vanish at infinity by Riemann–Lebesgue, and those of the positive singular part are bounded by its mass. Consequently
\[
                     \sigma\ge\sigma_*:=\sqrt2\pi^2\tau/1000>0.
                                                               \tag{6}
\]

For a.e. p, the absolutely continuous density of \(\mu_p\) is the a.e. finite derivative of its monotone lift \(H(q,p)\) in q. These densities equal h(q,p) a.e. on the product: for example disintegrate \(\mu^s\) with respect to dp; since it is supported on a joint Lebesgue-null set, its conditional measures are supported on Lebesgue-null q sections for a.e. p by Fubini, while the AC part disintegrates by its density. Uniqueness of conditional measures gives the assertion. Thus the bounded-variation q-fibre \(D(q,p)=H(q,p)-q\) has derivative \(h(q,p)-1\) a.e. Since h≥0 and \(\int h=1-\sigma\), the measurable set
\[
                         E=\{(q,p):\partial_qD(q,p)<0
                                   \text{ exists and is finite}\}
\]
has Haar mass at least \(\int(1-h)_+\ge\sigma\), because on that set \(0<1-h\le1\).

The pushforward of \(m_0|_E\) by the real D is absolutely continuous with respect to real Lebesgue measure. Here is an elementary argument that does not assume the globally monotone H itself has a density. For fixed p, each differentiability point in E with negative nonzero D derivative belongs to one of countably many subsets where a fixed \(a>0\) and fixed radius \(1/k>0\) satisfy \(|D(y,p)-D(x,p)|\ge a|y-x|\) for every y that close to x. This follows by the definition of the nonzero derivative, choosing rational a and integer k. Intersect each such subset with intervals of diameter \(<1/k\); on each resulting subset the real map D has a Lipschitz inverse on its image. A Lipschitz map from a subset of the line maps Lebesgue-null sets to null sets (cover by intervals, or use a Lipschitz extension). Thus the preimage within this subset of any Lebesgue-null B is null. Countable union gives the assertion on each p section, and Fubini gives the joint assertion. These sets can be taken measurable by testing the defining inequality on rational points y and using continuity, together with the measurable derivative-existence criterion.

It follows that the real phase law \(D_*m_0\) has an absolutely continuous positive component of mass at least \(\sigma_*\). Its Fourier transform on that component vanishes as \(|N|\to\infty\) by Riemann–Lebesgue; its other part has mass at most \(1-\sigma_*\). Therefore
\[
                      \limsup_{|N|\to\infty}|\phi_N^D|
                              \le1-\sigma_*.                  \tag{7}
\]
No effective large-frequency onset or claim of full Rajchman property is intended. In particular the bound does **not** transfer the AC component of D to \(H=q+D\).

For H the prior exact Frostman estimate gives \(\mu_H(I)\le(28|I|)^\gamma\) for its circle law \(\mu_H=H_*m_0\), \(\gamma=\log\lambda/\log7\). It implies a pointwise (vanishing but polynomial) nonalignment gap at every positive integer N:
\[
             1-|\phi_N^H|\ge c_H N^{-\beta},
                         \quad \beta=2(1-\gamma)/\gamma<1/4. \tag{8}
\]
Indeed align the phase of \(\phi_N^H\) with a unit c, unless the mean is zero which is trivial. The preimage under \(x\mapsto Nx\) on the circle of any arc of radius \(\rho\le1/4\) about that phase is a union of N intervals of length \(2\rho/N\); its mass is at most \(56^\gamma N^{1-\gamma}\rho^\gamma\). Choose \(\rho=c_0 N^{-(1-\gamma)/\gamma}\) with fixed sufficiently small \(c_0>0\), so this mass is ≤1/2. On the complement, \(1-\operatorname{Re}(\bar c e(Nx))\ge c\rho^2\) by the elementary cosine bound. Integrating proves (8). This does not claim \(\phi_N^H\) tends to zero.

## 3. Quantitative approximate-gauge tradeoff under Haar

For any unit constant c and measurable unit phase U set \(\varepsilon=\|F-c\,U(\cdot+d)\bar U\|_{L^2(m_0)}\). Multiplying t_j factors and telescoping differences (all pointwise unit modulus) costs at most \(t_j\varepsilon\) in L², by Haar translation invariance. The exact target product \(c^{t_j}U(\cdot+t_jd)\bar U\) has integral of modulus at least \(1-\frac12\|U(\cdot+t_jd)-U\|_2^2\). Hence (4) gives
\[
 t_j\varepsilon+\tfrac12\|U(\cdot+t_jd)-U\|_2^2
   \ge 1-|\phi_N^F|^2-C(1+|N|)\lambda^{-\alpha j}.             \tag{9}
\]
For D and sufficiently large |N|, choose \(j=\lceil(\log(1+|N|)+C_*)/(\alpha\log\lambda)\rceil\) with sufficiently large fixed C_* depending on the literal map and \(\sigma_*\). By (7) the right side is at least \(\sigma_*/4\); \(t_j\le C |N|^{1/\alpha}\) and \(\|t_jd\|\le C |N|^{-1/\alpha}\). Thus any gauge with small oscillation at that near-return has L² residual at least a fixed positive multiple of \(|N|^{-1/\alpha}\). For H, use (8) and choose \(j=\lceil((1+\beta)\log(1+|N|)+C_*)/(\alpha\log\lambda)\rceil\); (9) has positive right side \(\ge c |N|^{-\beta}\) and \(t_j\le C |N|^{(1+\beta)/\alpha}\). These are quantitative metric tradeoffs, not estimates on the physical Hilbert-space norm of a conjugating matrix. If U is arbitrary measurable its translation oscillation may be large at this scale, so the tradeoff alone is not a uniform residual lower bound over all U; the exact no-gauge result uses all j→∞.

## 4. Weighted native Gibbs nonalignment and measurable gauge obstruction

Let \(\nu\) denote the actual inverse-unstable Gibbs equilibrium in the bare label coordinates, namely the pullback of invariant area by the structural conjugacy. It is S-invariant, full support and exponentially mixing for Hölder observables. These properties follow from the audited mixing finite Markov/Gibbs coding for potential \(\psi=-\phi_\tau\) pulled back to the bare torus, pressure zero, in weighted_periodic_equidistribution; standard Hölder exponential correlation there can equivalently be obtained from the scalar Ruelle gap on the mixing finite coding. It need not be absolutely continuous relative to Haar. Write \(\phi^\nu_N=\int F_N\,d\nu\).

Both \(\nu\) and \(m_0\) have Gibbs cylinder descriptions on a common sufficiently small Markov coding of bare S, the constant potential for Haar being \(-\log\lambda\). Put \(\delta=\|\phi_\tau-\log\lambda\|_\infty\); the audited literal geometric potential bound gives \(\delta\le3\cdot10^{10}\tau\) (a larger safe constant would make no difference). For any admissible two-sided cylinder of length \(2L+1\), compare the two Gibbs masses using the same symbolic representative in both. Since both pressures are zero, their ratio \(\nu(C)/m_0(C)\ge c_G e^{-\delta(2L+1)}\). This is a symbolic-space statement; possible coding overlaps cause no problem when integrating lifted functions. A sufficiently fine Markov partition of the linear map can be chosen with projected diameter of a [-L,L] cylinder at most \(C\lambda^{-L}\). Indeed for two points agreeing throughout those dates choose small lift differences at each date, uniquely related by S because the rectangle diameters are below the single-step lift ambiguity bound. Bounds at ±L then constrain both hyperbolic components at date zero by \(C\lambda^{-L}\).

For arbitrary unit c the nonnegative observable \(G_c=1-\operatorname{Re}(\bar c F_N)\) has Hölder seminorm ≤C(1+|N|). Its infimum value on each two-sided cylinder differs from the observable by at most \(C(1+|N|)\lambda^{-\alpha L}\). Let \(\delta_0(N)=1-|\phi_N^F|\), known from (7),(8). Choose \(L=\lceil \log(C(1+|N|)/\delta_0(N))/(\alpha\log\lambda)\rceil\) with sufficiently large fixed C so that this error is ≤\(\delta_0(N)/2\). Integrating the nonnegative cylinderwise infimum and the mass comparison gives, uniformly in c,
\[
 \int G_c\,d\nu\ge c e^{-\delta(2L+1)}\delta_0(N)/2 .
\]
Minimizing over c yields, with \(\epsilon_*=2\delta/(\alpha\log\lambda)<10^{-68}\),
\[
 1-|\phi_N^\nu|\ge c\,\delta_0(N)
                              \left(\frac{\delta_0(N)}{1+|N|}\right)^{\epsilon_*}.
                                                               \tag{10}
\]
In particular for large N this is \(c|N|^{-\epsilon_*}\) for D and \(c|N|^{-\beta-(1+\beta)\epsilon_*}\) for H. The constants include the extremely small fixed literal gap and are independent of N. This is a quantitative weighted nonalignment statement under the native positive geometric measure; it does not assert an AC component for its phase law.

For the measurable gauge obstruction with respect to this possibly singular measure one must justify translation continuity along the special near-returns. The exact native homoclinic Radon–Nikodym argument in physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md applies to any fixed homoclinic displacement with exponential tails, in particular d: periodic approximants \(\sum_{\ell\in\mathbb Z} S^{\ell m}d\) shift the discrete positive weighted periodic set, their weight ratios telescope uniformly to
\[
 R_d(z)=\exp\left(\sum_{k\in\mathbb Z}
                             [\psi(S^k(z-d))-\psi(S^k z)]\right)
      =\frac{d(z\mapsto z+d)_*\nu}{d\nu}(z)>0.
\]
The equality follows by periodic Gibbs equidistribution and uniform convergence of the centered ratio sums; the tails converge by Hölder and \(\|S^k d\|=O(\lambda^{-|k|})\). Its sup norm is bounded by a fixed \(K\ge1\), and the same bound holds under −d and all S^l d by stationarity and the analogous difference formula. Since \(t_jd=S^jd+S^{-j}d\), the pushforward by \(t_jd\) has RN density bounded by \(K^2\) (compose the two shifts). Thus for any measurable U of unit modulus, as \(t_jd\to0\) its translations converge to U in \(L^2(\nu)\) by dense continuous approximation: the error term of the approximation after translation grows by at most K, uniformly in j. This argument is essential; Haar translation isometry cannot be assumed for ν.

For the actual product formula (2) integrate against ν and use S-invariance, then exponential Hölder mixing. With \([F_N]_\alpha=O(1+|N|)\) and the already uniform phase error, for constants \(c_2>0,C\) this gives
\[
 \left|\overline{\zeta_{N,j}}\int\prod_{\ell<t_j}F_N(z+\ell d)\,d\nu
                          -(\phi_N^\nu)^2\right|
                  \le C(1+|N|)^2e^{-c_2 j}.                   \tag{11}
\]
If there were a measurable exact multiplicative gauge under ν, the identity could be iterated through all translates (RN equivalence preserves null sets), and translation continuity just proved forces the modulus of those integrals to one. Yet (11) tends to \(|\phi_N^\nu|^2<1\) for each fixed nonzero N. The strict gap follows either from (10) or from full support and continuity/nonconstancy. Thus there is no such gauge under the actual Gibbs measure either.

For an optional quantitative ν-gauge tradeoff no repeated translation isometry is needed. Any positive integer \(\ell\) can be expanded greedily in the positive Pell trace integers \(t_j\): \(t_0=2,t_1=6,t_{j+1}=6t_j-t_{j-1}<6t_j\). Subtract the largest t_j multiples with coefficients at most5, descend, and leave a remainder 0 or1. The number of terms counting multiplicity is \(O(\log(2+\ell))\). Every \(t_j d\) is two shifted homoclinic translations; composition therefore gives the bound \(\|R_{\ell d}\|_\infty\le C(1+\ell)^A\) for a fixed A≥0 proportional to \(\log K\) (e.g. \(A=10\log K/\log\lambda\), with the finite initial constants absorbed). Thus if \(\varepsilon_\nu=\|F_N-c U(\cdot+d)\bar U\|_{L^2(\nu)}\), telescoping products costs at most \(\sum_{\ell<t_j}\sqrt{\|R_{\ell d}\|_\infty}\varepsilon_\nu\le C t_j^{1+A/2}\varepsilon_\nu\). The same integral/oscillation argument gives
\[
 C t_j^{1+A/2}\varepsilon_\nu
        +\tfrac12\|U(\cdot+t_jd)-U\|_{L^2(\nu)}^2
  \ge 1-|\phi_N^\nu|^2-C(1+|N|)^2e^{-c_2j}.                   \tag{12}
\]
Take j a sufficiently large fixed multiple of log(1+|N|) using (10), to get a positive polynomial lower RHS with explicit exponent \(\epsilon_*\) or \(\beta+(1+\beta)\epsilon_*\). This again is a residual/oscillation tradeoff, not a uniform gap for all arbitrarily oscillatory U.


## 5. Exact weak operator Pell limit; no point spectrum or localized gauge

For each fixed admissible nonzero N and F=F_N^D or F_N^H, define the homoclinic translation operators
\[
 (T_N^0 f)(z)=F(z)f(z+d),\qquad
 (T_N^\nu f)(z)=F(z)\sqrt{R_{-d}(z)}f(z+d)
\]
on \(L^2(m_0)\) and \(L^2(\nu)\) respectively. Here \(R_a=d(T_a)_*\nu/d\nu\), \(T_a z=z+a\), as in §4. These are unitary: the second sign and normalization follow by \(w=z+d\) and \(R_{-d}(w-d)R_d(w)=1\), with inverse given by the opposite translation and inverse weight. These are actual homoclinic cocycle operators, not the physical finite-dimensional quantum propagators.

Write \(B_N^0=F\), \(B_N^\nu=F\sqrt{R_{-d}}\). As \(j\to\infty\), for fixed N the exact weak operator limits are
\[
   \overline{\zeta_{N,j}} (T_N^0)^{t_j}
                   \rightharpoonup (m_0 B_N^0)^2 I,
 \qquad
   \overline{\zeta_{N,j}} (T_N^\nu)^{t_j}
                   \rightharpoonup (\nu B_N^\nu)^2 I .       \tag{13}
\]
The phase \(\zeta_{N,j}\) is precisely that of (2), with no additional RN phase.

The RN products in the power of \(T_N^\nu\) are precisely \(\sqrt{R_{-t_jd}}\). The density identities \(R_{a+b}(z)=R_a(z)R_b(z-a)\) and \(R_{S^j a}(z)=R_a(S^{-j}z)\) imply
\[
 R_{-t_jd}(z)=R_{-d}(S^{-j}z)R_{-d}(S^jz+S^{2j}d).
\]
Since \(R_{-d}\) is positive continuous by the uniformly convergent homoclinic difference series, use uniform continuity, \(S^{2j}d\to0\), and (2). The coefficient of \(f(z+t_jd)\) in \(\overline{\zeta_{N,j}} (T_N^\nu)^{t_j}\) then differs uniformly from \(B_N^\nu(S^{-j}z)B_N^\nu(S^jz)\) by o(1) for fixed N. For Haar the same statement is (2). In matrix elements with continuous f,g we may also replace \(f(z+t_jd)\overline{g(z)}\) by \(h(z)=f(z)\overline{g(z)}\) uniformly.

For either measure \(\mu=m_0,\nu\), the needed triple mixing for continuous h,B is
\[
 \int h(z)B(S^{-j}z)B(S^jz)d\mu(z)
          \longrightarrow (\mu h)(\mu B)^2.              \tag{14}
\]
For Haar approximate uniformly by fixed Fourier polynomials. The frequency equation \(h_0+(S^T)^{-j}k+(S^T)^jl=0\) for fixed integer frequencies is impossible for all sufficiently large j unless all three are zero: projection to the expanding line forces l=0 (the irrational contracting eigenline contains no nonzero integer vector), then projection to the contracting line forces k=0, hence \(h_0=0\). Thus (14) holds.

For \(\nu\), use the same mixing finite Markov coding and normalized future Ruelle gap as its ordinary exponential mixing. Every three fixed finite-cylinder observables on the two-sided coding can be shifted simultaneously to depend on future coordinates. The three-function correlation after translating dates is \(\int A\,(G\circ\sigma^j)(C\circ\sigma^{2j})d\nu^+\). With \(\mathcal L1=1,\ \mathcal L^*\nu^+=\nu^+\), the exact transfer identity identifies this with \(\int(\mathcal L^j A)G(C\circ\sigma^j)d\nu^+\). The spectral gap for the fixed locally constant function A gives \(\mathcal L^j A\to\nu^+(A)\) uniformly; the remaining pair correlation factors by the same gap. The continuous functions on the torus, lifted by the continuous coding map, admit uniform fixed-cylinder approximations. This proves (14) with no uniform growing-cylinder estimate required. We obtain (13) for continuous test functions, hence for all \(L^2\) test pairs by density and the uniform unitary norm.

Both limiting scalars in (13) have modulus strictly less than one. For Haar use \(|m_0F|<1\) from §1. For \(\nu\) the stronger N-independent affinity bound is
\[
  |\nu B_N^\nu|\le a_\nu:=\int\sqrt{R_{-d}}d\nu
                           \le 1-100\tau^2<1.            \tag{15}
\]
Indeed the verified native Fourier response at \((7,0)\) satisfies \(|\widehat\nu(7,0)|>97\tau\) in physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md. For \(k=(7,0)\), the RN identity gives
\[
 \left|\int e(k\cdot z)(R_{-d}(z)-1)d\nu(z)\right|
   =|e(-k\cdot d)-1|\,|\widehat\nu(k)|>29.1\tau,
\]
using \(2\sin(\pi(5-7/\sqrt2))>.3\). By Cauchy–Schwarz the same expression is at most
\[
 \|\sqrt{R_{-d}}-1\|_2\|\sqrt{R_{-d}}+1\|_2
  =2\sqrt{1-a_\nu^2}\le\sqrt{8(1-a_\nu)}.
\]
This proves (15). Even without its explicit constant, the two translation annihilators are trivial: \(k\cdot d=k_q/\sqrt2-k_p/2\in\mathbb Z\) forces \(k_q=0,\ k_p\) even, and \(k\cdot Sd=k_p(\sqrt2-3/2)\in\mathbb Z\) then forces \(k_p=0\). Thus invariance of \(\nu\) under d and its S-image would force \(\nu=m_0\), contradicted by the actual response. Affinity strictness is a native RN fact, not a finite-matrix bound.

**Consequences.** Both homoclinic translation unitaries have no eigenvalues for every fixed admissible nonzero N. Otherwise an eigenvector \(Tf=\xi f\ne0\) would have \(|\langle\overline{\zeta_{N,j}}T^{t_j}f,f\rangle|=\|f\|^2\) at all j, contrary to (13) and its modulus bound. A phase-only measurable unit gauge is excluded on *every positive-measure translation-invariant set* E as well, without assuming d ergodic. Indeed integrate (2) over E and apply (14) with \(h=1_E\) (bounded continuous approximation in \(L^1(\mu)\) suffices as B bounded). The limiting modulus is \(\mu(E)|\mu F|^2<\mu(E)\). A localized gauge would telescope on E, and the near-return translations, uniformly bounded in \(L^2(\mu)\) as shown in §4, converge strongly to the identity along \(t_jd\to0\); consequently gauge telescoping has limiting integral modulus \(\mu(E)\). This contradicts (14).

If the respective scalar in (13) is nonzero, then there is no absolutely continuous spectral subspace with respect to circle Lebesgue measure either, since a vector f in it would have \(\langle T^m f,f\rangle\to0\) as \(|m|\to\infty\) by Riemann–Lebesgue for its spectral measure. Combined with absence of eigenvalues, this gives purely singular continuous spectrum. In the real D phase case the scalar means are entire functions of N (D bounded), nonzero at N=0 (one and \(a_\nu>0\)). Their real zeros are discrete, so purely singular continuous spectrum holds for all real nonzero N outside the respective discrete exceptional sets. This does not claim that the physical tower misses those zeros; absence of point spectrum holds there too. For H, N must be integer and the nonzero-mean condition stays explicit.

## 6. Quantitative Haar compression of the weak limit

Let \(P_R\) be the Haar orthogonal Fourier projection onto \(|k|_\infty\le R\), \(R\ge0\) integer. Then
\[
 \left\|P_R\left(\overline{\zeta_{N,j}} (T_N^0)^{t_j}
                   -(m_0F_N)^2 I\right)P_R\right\|
 \le C[R\lambda^{-j}+(1+|N|)(1+R)^\alpha\lambda^{-\alpha j}].
                                                               \tag{16}
\]
If \(1+R\) is not smaller than a fixed small multiple of \(\lambda^j\), the trivial bound two suffices after increasing C. Otherwise use the positive Jackson approximant \(F_{N,L}\) of degree \(2L\), \(L=\lfloor c_*\lambda^j/(1+R)\rfloor\ge1\) for sufficiently small fixed \(c_*\). Its sup norm is ≤1, error ≤\(C(1+|N|)L^{-\alpha}\), mean exactly \(m_0F_N\). The frequency equation \(h+(S^T)^{-j}k+(S^T)^jl=0\) with \(|h|_\infty\le2R,\ |k|_\infty,|l|_\infty\le2L\) has only the joint zero solution. Expanding projection for nonzero l would force \(\lambda^j c/L\le C R+C\lambda^{-j}L\) by the irrational eigencoordinate lower bound of §1, impossible for small \(c_*\). Contracting projection similarly excludes nonzero k. Then h=0. Thus exact Fourier orthogonality gives
\[
 P_R M_{F_{N,L}(S^{-j}\cdot)F_{N,L}(S^j\cdot)}P_R
                    =(m_0F_N)^2 P_R .
\]
Translation by \(t_jd\) differs from the identity on \(P_R L^2(m_0)\) by operator norm at most \(C R\lambda^{-j}\), via its diagonal Fourier phases. Combine these with the sup Jackson and (2) splitting errors to prove (16), with no Fourier dimension loss. It is effective for boxes R depending on N,j whenever \(t_j\gg(1+R)(1+|N|)^{1/\alpha}\).

The weak limit (13), its spectral exclusions, and (16) solve the measurable homoclinic cocycle question on its own Hilbert spaces. They are neither a bound for the actual unmarked full-Heisenberg quantum trace nor a proof of the canonical BGS limit. Aggregate phase control across growing displacements remains open.


## 7. Joint native homoclinic spectral measure has uniformly positive correlation dimension and entropy

This is a joint, genuinely native spectral consequence for the inverse-stability equilibrium, stronger than no multiplicative gauge in one direction. Use the **real correction D cocycle** \(C(z,a)\) of H5 (not the full H phase), for \(a\) in the rank-two homoclinic translation group generated by \(d,Sd\). Index it by \(k=(r,s)\in\mathbb Z^2\), \(a(k)=rd+sSd\). Its injection follows from the coordinates of d and Sd: if \(a(k)=0\bmod\mathbb Z^2\), the q coordinate \((r+3s)/\sqrt2-2s\) forces \(r+3s=0\), and the p coordinate \(s\sqrt2-(r+3s)/2\) then forces s=0. Set \(B=(\begin{smallmatrix}0&-1\\1&6\end{smallmatrix})\), so \(Sa(k)=a(Bk)\) by the quadratic relation \(S^2-6S+I=0\).

For **every real N**, the unitaries
\[
   (\mathcal T_k f)(z)=e(N C(z,a(k)))\sqrt{R_{-a(k)}(z)}
                                                   f(z+a(k))
\]
on \(L^2(\nu)\) form an exact commuting representation of \(\mathbb Z^2\). Here \(R_{-a}\) is given by the same positive continuous homoclinic RN series as §4 for each fixed a (its tails are absolutely convergent). Unitarity and multiplication follow from H5 and the RN cocycle with the same orientation as §5. The unit vector 1 defines its joint spectral probability \(\xi_N\) on the dual torus by
\[
   \widehat{\xi}_N(k):=\int e(k\cdot u)d\xi_N(u)
    =\langle \mathcal T_k1,1\rangle
    =\int e(N C(z,a(k)))\sqrt{R_{-a(k)}(z)}d\nu(z).
                                                               \tag{17}
\]
Existence and positivity are the spectral theorem for commuting unitaries (equivalently Herglotz applied to the positive-definite coefficient function), with the inner product linear in its first argument. Let \(Uf(z)=f(Sz)\), unitary by \(\nu\) stationarity. Covariance \(U\mathcal T_k U^{-1}=\mathcal T_{B^{-1}k}\) follows from H5 and stationarity of the RN derivative. Since U preserves 1, \(\xi_N\) is invariant under the dual hyperbolic automorphism \(B^T\), with eigenvalues \(\lambda^{\pm1}\). It is mixing: the character correlation
\[
 \widehat{\xi}_N(k+B^j l)
  =\langle U^{-j}\mathcal T_l1,\mathcal T_{-k}1\rangle
      \longrightarrow\widehat{\xi}_N(k)\widehat{\xi}_N(l)
\]
by mixing of S under \(\nu\) on \(L^2\). The latter follows from ordinary continuous/Hölder mixing and density; no rate is asserted uniformly in k,l,N. Trigonometric-polynomial approximation and then \(L^2(\xi_N)\) density give mixing on the entire dual probability space.

**Uniform decay of the averaged Fourier square.** There are \(\delta_1>0,C<\infty\), depending only on the fixed actual map and not N, such that for every R≥2,
\[
       \sum_{|k|_\infty\le R}|\widehat{\xi}_N(k)|^2
                              \le C R^{2-\delta_1}.           \tag{18}
\]
Here is the native geometric input and its complete counting argument.

For a fixed homoclinic a choose the centered lift \(u_j\in[-1/2,1/2)^2\) of \(L^j a\), \(L=S^{-1}\), and digits \(b_j=u_{j+1}-Lu_j\). Their support \(\sigma(a)=\#\{j\in\mathbb Z:b_j\ne0\}\) is finite by exponential homoclinic tails. The nonzero alphabet has at most 80 choices, since \(\|L\|_\infty=7\), \(b_j\) integral and \(\|b_j\|_\infty\le4\). Exactly the physical affinity argument of physical_arithmetic_radical_suppression_20261204.md §1 gives
\[
                 \int\sqrt{R_{-a}}d\nu
                              \le C_0 e^{-c_0\sigma(a)},     \tag{19}
\]
with fixed positive constants independent of a. For precision on the limit from finite periodic labels: periodize the fixed a by \(a_m=\sum_{\ell\in\mathbb Z} S^{\ell m}a\) on the torus, a member of \(G_m\) converging to a. The log ratio of the two inverse-stability weights in \(\pi_m(x)=e^{S_m\psi(x)}/Z_m\), shifted by \(a_m\), converges uniformly along the centered m-window to the corresponding exact RN sum \(R_{-a}\) for the positive-shift ratio \(\pi_m(x+a_m)/\pi_m(x)\). This follows by Hölder tails as in §4: the fixed a has exponentially decaying homoclinic representatives, and for \(|j|\le m/2\) the sum of the other periodized representatives has norm \(O_a(\lambda^{-(m-|j|)})\); the sum of their Hölder errors tends to zero. Thus periodic equidistribution identifies the limit of the finite Hellinger affinities with the left side of (19). Every nonzero digit b_j implies one of its two adjacent centered lifts has sup norm at least \(1/8\). Consequently at least \(\sigma(a)/2\) distinct dates have an active coordinate, whose distance to integers is at least \(1/8\). For sufficiently large m these finite dates embed distinctly in the centered periodic m-window, and the corresponding coordinate distance of the periodized \(a_m\) is at least \(1/10\) by convergence. Apply the actual proof of the uniform finite affinity estimate (2) of that source directly to this active list, rather than assuming continuity of the centered wrap digits at their half-integer boundaries: retain one of the two nonzero actual basis Fourier responses on at least half the dates, greedily thin by the fixed separated-time spacing, and use the same two wrong-tail estimate on the overlap at threshold \(1/10\). The separated-time estimate is uniform for arbitrary deterministic spaced lists; its constants and its strict response gap depend only on this fixed positive threshold and the native measure, not a,m. In detail for selected coordinate k and times j use \(D_j=\widehat\nu(k)(1-e(-k\cdot L^j a_m))\) in the deterministic statistic \(\operatorname{Re}\sum_j\overline{D_j}e(-k\cdot L^j y)\). The two translate equilibrium centers differ by \(\sum_j|D_j|^2\ge c_\tau\#\text{selected}\). Both tails at their midpoint have probability \(Ce^{-c_\tau'\#\text{selected}}\) by the admitted separated-time Gibbs bound; Cauchy–Schwarz on each side gives the same exponential affinity bound after adjusting exponent and prefactor. This is exactly the positive probability Hellinger argument, so no finite quantum correction or phase approximation is needed in (19). The constants remain uniform for every fixed a after taking m→∞, even though the onset of the limiting approximation need not be uniform in a.

By (17) and positivity, (19) bounds the modulus of every Fourier coefficient by \(C_0e^{-c_0\sigma(a(k))}\) uniformly in real N. For \(|k|_\infty\le R\), all representatives of \(L^j a(k)\) have norm at most \(C R\lambda^{-|j|}\) for sufficiently large |j|, using the decaying representatives of d and Sd and their integer multiples. Thus all nonzero digits of a(k) are contained in one interval of length at most \(C_1\log(2R)\): choose the tail cutoff so the bound at both neighboring dates is smaller than \(1/16\), which makes the integer digit zero. The full bi-infinite digit word uniquely determines a, because equal words give a bounded two-sided real homogeneous hyperbolic recurrence for the lift differences, which forces both stable and unstable components zero. Injection of k into a then implies injection of k into this word. For a sufficiently small fixed \(\varepsilon>0\), the number of k in the box with \(\sigma(a(k))\le\varepsilon\log R\) is at most \(C R\). Indeed pad the common interval to integer length \(\le C_2\log R\) and count all words with at most \(t=\lfloor\varepsilon\log R\rfloor\) nonzero digits: the upper bound \(\sum_{j\le t}\binom{\lceil C_2\log R\rceil}{j}80^j\) has logarithm at most \(C_2\log R[H(2\varepsilon/C_2)+(2\varepsilon/C_2)\log80]+o(\log R)\), with \(H(x)=-x\log x-(1-x)\log(1-x)\). Choose ε so the bracket times \(C_2\) is less than \(1/2\), using continuity at zero; finite small R are absorbed in C. On the other k, (19) gives \(|\widehat{\xi}_N(k)|^2\le C_0^2 R^{-2c_0\varepsilon}\). The total number is \(O(R^2)\). This proves (18) with \(\delta_1=\min(1,2c_0\varepsilon)>0\).

**Positive correlation dimension and entropy.** The positive two-dimensional tensor Fejér kernel of degree \(\lfloor R\rfloor\) has size at least \(c R^2\) on the centered square of side \(c'/R\) and Fourier multipliers of modulus at most one. Integrating it against the difference distribution of two independent draws from \(\xi_N\) uses exactly the coefficients \(|\widehat{\xi}_N(k)|^2\). Thus (18) and positivity give
\[
  (\xi_N\otimes\xi_N)\{(u,v):\|u-v\|_{\mathbb T^2,\infty}\le r\}
                        \le C' r^{\delta_1},\quad 0<r\le1/2,  \tag{20}
\]
uniformly in N (choose R comparable to \(r^{-1}\) with small enough central-window constant, and absorb bounded R). In particular the joint measures are atomless, their lower correlation dimension is at least \(\delta_1\), and for every \(0<s<\delta_1\) they have finite s-energy by integrating (20) over scales. This implies positive lower Hausdorff dimension as well.

Take any fixed finite sufficiently small square partition \(\mathcal P\) of the dual torus, with side below the one-step lift ambiguity threshold for \(B^T\). Two points in the same \([-L,L]\) itinerary atom have centered differences at all those dates related by the exact real linear recurrence: the smallness at consecutive dates prevents a nonzero integer shift. Both eigencomponents of their difference at date zero are then \(O(\lambda^{-L})\), using the two endpoint bounds. Hence if \(p_C=\xi_N(C)\) for the itinerary atoms, \(\sum_Cp_C^2\le C'\lambda^{-\delta_1 L}\) by (20). Shannon entropy satisfies \(H(p)\ge-\log\sum_C p_C^2\) by Jensen. Stationarity and the entropy-rate definition (join lengths \(2L+1\)) give for the metric entropy of the invariant mixing measure
\[
                    h_{\xi_N}(B^T)
                            \ge \tfrac12\delta_1\log\lambda>0,
                                                               \tag{21}
\]
again independent of the phase parameter N. No Markov-boundary regularity of \(\xi_N\) or entropy formula is needed.

For \(\xi_N\) the first directional marginal is exactly the scalar spectral measure of 1 under \(T_N^\nu\) of §5 with the D phase. Whenever its WOT mean \(\nu B_N^\nu\ne0\), that marginal is singular continuous by (13), so the joint probability is singular with respect to two-dimensional Lebesgue (pull back a null support of the marginal), still mixing and of positive entropy. This therefore holds for all real N outside the discrete exceptional zeros of the entire mean (also at N=0 here, since the Gibbs affinity is strictly between zero and one and (13) remains valid there for the D phase). For exceptional N only the dimension/entropy/non-atomicity and mixing conclusions are asserted from (18)–(21).

These are linked-phase information for the actual joint homoclinic cocycle with its native Gibbs weights and no assumption of phase independence. They do not bound the full finite-quantum signed canonical trace: the fixed-a affinity limit does not give uniform control of the periodic zero-twist fibre on its exponentially fine grid, and the omitted bare/subprincipal phases are not part of this D representation.
