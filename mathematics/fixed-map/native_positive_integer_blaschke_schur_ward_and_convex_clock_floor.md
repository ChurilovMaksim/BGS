# Positive integer Blaschke–Schur criterion and exact cubic Ward moment with a sharp unconditional convex clock floor

**Model and scope.** Use the actual fixed native unitary U_N at the literal pin, with eigenvalues u_j=e(θ_j) and p_m=Tr U_N^m, e(x)=exp(2π i x). Only the common origin is random. The preceding one-radius fractional Fourier criterion and the preceding positive cubic Ward identity apply to any finite unitary spectrum. Here the fractional and signed weights can be removed entirely: only ordinary analytic finite Blaschke products of integer numbers of shifted root lists are needed. Their Fourier supports are all nonnegative, and these tests are equivalent to positive single-site auxiliary Schur occupations. The ordinary cubic Ward statistic is exactly their third degree moment; shifted integer products recover mixed third field moments by polarization. In addition every actual spectrum has an exact convex-order Poisson clock floor, giving a sharp unconditional lower bound on the combined radial pair/split–join Ward discrepancy and a conditional quantitative clock rigidity when saturated. These are criterion, finite identities and actual lower bounds, not an evaluation of the native target or proof of BGS.

## 1. Pure analytic integer products suffice at one width

Fix one a>0, r=e^{-a/N}, and put
$$
 D_r(z)=\det(I-rzU_N),\quad B_N(z)=D_r^*(z)/D_r(z)=\prod_{j=1}^N\frac{z-r\bar u_j}{1-ru_j z}.
$$
This is the actual degree-N finite Blaschke function. For a finite vector s=(s_1,…,s_b) of rational spatial shifts and a vector d=(d_1,…,d_b) of nonnegative integers (not all zero), define
$$
 F_{N,a,s,d}(z)=\prod_{j=1}^b B_N(e(s_j/N)z)^{d_j}
                 =\sum_{k\ge0} f_{N,k} z^k,\qquad
 \mu_{N,a,s,d}=\sum_{k\ge0}|f_{N,k}|^2\delta_{k/N}.                \tag{1}
$$
Every product is analytic beyond the closed unit disk, inner on it, and has Fourier probability on [0,∞) by Parseval. No fractional branch, rounding of exponents, conjugate factor or negative Fourier modes occur. The norm, phase lift, and scaling are those of the original microscopic N, not the enlarged degree D=N Σ d_j. The input lists in (1) are all shifted copies of the **same** physical roots with integer multiplicity (not independent twists or sampled spectra). Each factor differs only by a unit scalar from the standard Blaschke product of the shifted eigenvalues u_l e(s_j/N). That scalar has no effect on |f_{N,k}|².

Let Ξ be a stationary point process of finite intensity, and c_a(y)=2a/(a²+4π²y²), R_{Ξ,a}(s)=∫c_a(y+s)Ξ(dy). The target Fourier probability of (1) has characteristic function
$$
       \Phi_{\Xi,a,s,d}(t)=\mathbb E e\left(\sum_j d_j\int_0^t R_{\Xi,a}(s_j+v)dv\right).       \tag{2}
$$
For each such list and d, (2) is an actual probability characteristic function, **supported on the nonnegative half-line for every stationary finite-intensity counting process**, not just for targets known to arise as limits of finite spectra. The probability assertion follows from the earlier stationary continuous phase-field Fourier construction: squared Fourier transforms of normalized-window restrictions of a unit-modulus phase have characteristic functions (2) times a triangular interval factor, and continuity at zero supplies positivity as the window grows.

For the support assertion, put b_0=a/(2π). For each point y of the counting measure and shift s_j, the function
$$
  L_{y+s_j}(z)=\frac{z+y+s_j-i b_0}{z+y+s_j+i b_0}\frac{y+s_j+i b_0}{y+s_j-i b_0}
$$
is analytic bounded by one on the upper half-plane, equals one at z=0, and on the real axis is exactly e(∫₀^t c_a(y+s_j+v)dv). On every compact set of the closed upper half-plane, for |y| large its difference from one is O((1+y²)^{-1}), by direct subtraction of the fractions. Finite stationary intensity implies the sum of these tails over all points is finite almost surely. Therefore the infinite product over the points and the fixed integer multiplicities converges uniformly on compact sets, is analytic in the open upper half-plane, continuous on the boundary, and bounded by one. Finite central factors have no upper-half-plane poles, and zeros cause no issue for the finite-tails product. Its boundary value is exactly the integrand in (2) by continuity and absolute integrability of the phase derivative tails. Taking expectation gives a bounded analytic extension of Φ to the upper half-plane (Morera's theorem and dominated convergence). A bounded analytic function with continuous boundary data is the Poisson extension of those data, separately on real and imaginary parts; this follows from ordinary harmonic uniqueness on the disk via a conformal change of variables, with a possible single point at infinity of harmonic measure zero. Thus, writing μ for the probability already identified, the extension at z=x+iy equals ∫e(xξ)e^{-2π y|ξ|}μ(dξ). The Cauchy–Riemann identity ∂_y Φ=i∂_x Φ at y>0, applied to this absolutely differentiable integral, gives ∫e(xξ)(|ξ|−ξ)e^{-2π y|ξ|}μ(dξ)=0 for all x. At x=0 its integrand is nonnegative, so μ((−∞,0))=0. This explains why genuinely positive analytic tests can be specified for an arbitrary candidate point process, without invoking an auxiliary finite approximating ensemble or assuming any moments.

**Theorem.** The actual common-origin laws Ξ_N converge weakly to a specified stationary finite-intensity process Ξ if and only if (1) converges to the law (2) for every finite rational s and nonnegative integer d at this single fixed a>0. Equivalently, it suffices to test characteristic equality at rational t for those lists, using tightness of the original point processes. All these probabilities have solely nonnegative Fourier indices. We may assume the proposed intensity is ≤1 in the reverse implication, since the finite spectra have common-origin intensity one.

The forward implication follows exactly from the shift-correlation identity: if φ_N is a real continuous lift of arg B_N/2π on the turn circle, its derivative is Σ_l P_r(x+θ_l), and φ_N(x+1)−φ_N(x)=N. Thus the Fourier-characteristic value of (1), computed by the shifted autocorrelation of F_N, is (2) for the actual Ξ_N, by the exact periodic Cauchy smoothing (periodization of c_a). Weak point-process convergence passes this bounded characteristic functional by compact truncation and the uniform expected Cauchy tails from stationarity/intensity; no count moment assumption is necessary. This argument also gives subsequential convergence for any weak limit of the original tight processes.

For the reverse implication take such a limit Ξ'. Its continuous fields at width a have equality of the integer-probe characteristic functions (2) with the candidate Ξ. Fix any nonnegative real weights α_j, a rational λ (either sign), and choose positive integers n→∞, d_j(n)=floor(n α_j) and t_n=λ/n; skip the finitely zero list if necessary. Every one of these is an already admitted **fixed** integer test, after the N→∞ and subsequence passage. For each of the two processes continuity of R_a gives almost surely
$$
          \sum_j d_j(n)\int_0^{\lambda/n} R_a(s_j+v)dv
                        \longrightarrow \lambda\sum_j\alpha_j R_a(s_j).     \tag{3}
$$
Bounded convergence of the exponentials now gives equality of the scalar characteristic functions of every positive linear combination Σ α_j R_a(s_j), first at rational λ and then all λ. The field values are nonnegative; taking the Laplace transform of each such scalar law identifies the entire joint Laplace transform on the nonnegative weight cone, hence the finite-dimensional law. This uses all integer weights but no fractional Fourier tests: the large integer limit is *after* obtaining exact equality of subsequential laws, not an unjustified moving-degree estimate on U_N.

For completeness the entire continuous field at width a determines the original random measure law as in the earlier one-width inversion. Values at rational s determine its continuous-path law. Larger widths b>a are obtained by convolution with c_{b−a} (Tonelli and expected finite-intensity tails). At rational s the function of complex b, Re b>0, given by ∫ 2b/(b²+4π²(y+s)²) Ξ(dy) is holomorphic, by almost sure weighted integrability ∫(1+y²)^{-1}Ξ(dy)<∞ and compact-uniform domination. Its derivatives at 2a are measurable limits of finite differences of the known larger-width values; Taylor recovers every positive b≤a, with b=0 on the boundary of that disk. At widths decreasing to zero, integration of the field with g(−s) for compact continuous g gives ∫(g*c_b)(y)Ξ(dy)→∫g dΞ in L¹ by finite stationary intensity and the Cauchy approximate identity. Equality of all these joint integrals determines the point process. This completes the criterion without ever needing negative test weights or a fractional power of the physical determinant. In particular integer ordinary Hardy coefficient probabilities are a countable positive route to the full weak Sine₂ law.

## 2. Positive one-site Schur occupations: exact equivalence with the criterion

For (1), let the enlarged multiset \(\mathcal U\) be U_N's shifted eigenvalues u_l e(s_j/N), each with multiplicity d_j. At radial fugacity r² take the complete Schur–Cauchy probability with weight proportional to r^{2|λ|}|s_λ(\mathcal U)|², λ of length at most D=N Σ d_j. The exact finite Schur model-space projection law from the earlier native Schur–Cauchy/Blaschke occupation theorem applies at this enlarged finite dimension: its decreasing integer occupation positions h_i=λ_i+D−i have a projection DPP on nonnegative integers with
$$
           K_{ll}=\Pr(l\text{ occupied})=\sum_{k>l}|f_{N,k}|^2 .     \tag{4}
$$
This theorem holds for arbitrary unitary root lists, including repeated roots by continuous approximation at fixed radius. Changing the normalizing constant phase of F_N has no effect on (4). In particular all these enlarged auxiliary DPPs are positive even though the lists share the actual native roots. The index scaling in (4) remains l/N, not l/D, so it tests microscopic common-origin shifts.

It follows that the criterion in §1 is equivalent to convergence of the **one-site mean occupation** at l=floor(Nx), for every x≥0 that is a continuity point of the corresponding candidate Fourier probability's tail, for each fixed integer d and rational s. The tail identity (4) is exact; weak convergence of probabilities is equivalent to convergence of their distribution functions at continuity points. One can equivalently test integrated compact mean occupation profiles, since for any fixed d the degree probability has exact mean Σ d_j (differentiate the finite inner product and integrate its winding), hence is tight. For a nonnegative coordinate x,
$$
 \frac1N\sum_{l\ge0}g(l/N)K_{ll}
     =\int\left[\frac1N\sum_{0\le l<k}g(l/N)\right]\mu_{N,a,s,d}(d(k/N)) .  \tag{5}
$$
For compact continuous g the bracket converges uniformly to ∫₀^y g(t)dt. Any weak probability limit of μ therefore has expected occupation density equal to its survival function, as in the earlier Schur shape theorem. Equality of all compact mean profiles determines the probability on [0,∞) (its tail for x>0 determines the mass at zero as well). No joint occupation law or partition-shape fluctuation limit is required for sufficiency. If desired the random profile itself concentrates around these means for compact bounded g, because projection DPP variance of N^{-1} sum g is ≤2D||g||∞²/N²=O_d(1/N), using D fixed times N. The one-site formulation avoids contrasting actual complex signed W6 paths with an assumed positive occupation interpretation; (4) holds for the genuine native determinant itself, and the unknown convergence is an explicitly positive auxiliary observable.

## 3. Exact cubic degree moment: the combined radial split–join is a squared-position Schur observable

For any integer list (1), on the turn circle put F_N(e(x))=e(ψ(x)), with real lift derivative ψ'=N Z(x) where Z(x)=Σ_j d_j R_{Ξ_N,a}(s_j) at the corresponding uniform origin (up to the fixed reflection). This is a true positive linear combination of Poisson-smoothed field values. Let D_0=(2π i)^{-1}d/dx so D_0 e(kx)=k e(kx). Parseval and direct differentiation yield for the actual finite inner product
$$
 \begin{split}
 \sum_{k\ge0} (k/N)^m|f_{N,k}|^2 &= E Z^m,\qquad m=1,2,3.      \tag{6}
 \end{split}
$$
Indeed D_0 F=ψ'F, D_0²F=[ψ'^2+(2π i)^{-1}ψ'']F, D_0³F=[ψ'^3+3(2π i)^{-1}ψ'ψ''+(2π i)^{-2}ψ''']F. The derivative terms integrate to zero by periodicity of all derivatives of the lift. Taking F-inner product gives (6) exactly. No assumption of simple spectrum is used. At m=4 one instead gets the additional positive derivative term E[(Z')²]/(4π² N²) (prime differentiates the turn coordinate x) from ||D_0² F||² after dividing by N⁴, consistent with the distinction between field and spectral higher moments.

For d=1 and s=0 let X=Z be the original normalized actual Poisson field. Write D_{m,N}=N(|p_m|²−m)+Re(\bar p_m Σ_{k=1}^{m−1}p_k p_{m−k}) as in the preceding physical split–join Ward theorem. Its exact cubic identity and (6) give
$$
       N^{-3}\sum_{m\ge1}r^{2m}D_{m,N}
          =\frac{\int y^3 d\mu_{N,a,0,1}(y)-1}{6}
                        -\frac{r^2}{N^2(1-r^2)^2}.               \tag{7}
$$
This is a nonnegative-Fourier form of the combined Ward target, retaining all clocks and the full signed split. From (4),
$$
 \frac1{N^3}\mathbb E\sum_{i=1}^{N} h_i^2
     =\frac13 E X^3-\frac{1}{2N} E X^2+\frac{1}{6N^2},          \tag{8}
$$
where h are the original one-copy Schur occupancy positions. The finite identity follows by summing Σ_{l<k}l²=(k−1)k(2k−1)/6 against the Fourier degree probability and using EX=1. For the enlarged list the same identity holds with Σ d in place of the last mean-one constant and summation over D labels. Thus the positive squared-position moment of a single actual Schur occupation profile is exactly the cubic Ward moment up to its lower explicitly known terms, not just a new signed expression. For any fixed width a, uniform boundedness of the cubic moment/degree third moment is equivalent to boundedness of the corresponding normalized squared-position expectation: if (8) is bounded, use EX²≤(EX³)^{2/3} and N large to bound EX³ (or at k≥2 use Σ_{l<k}l²≥c k³ and handle k=0,1 directly). To evaluate the CUE combined radial target one needs EX³→1+3/(2a²), equivalently the positive normalized second position moment in (8)→1/3+1/(2a²), since bounded cube also bounds the lower moment. This is genuinely equivalent at the original spectrum and its Schur probability; no area-moment estimate from the ordinary shape alone is claimed.

For arbitrary shifted lists, the third moments of the *positive integer products* recover mixed third-order field moments by elementary polarization of (6); for example the coefficient of t₁t₂t₃ in E(Σ t_j R_a(s_j))³ is 6E R_a(s₁)R_a(s₂)R_a(s₃), and this coefficient is determined by the finite differences at t_j∈{0,1}. Repeated shifts and second moments follow from the same formulas. Thus unlike a single unmarked cubic profile, a family of these positive cubic field tests can recover the complete mixed second/third field statistics at that radius, without evaluating an arbitrary signed sum in isolation. No actual convergence of even one of these unbounded moments is inferred by weak convergence of the auxiliary probabilities without the required UI.

## 4. Universal exact convex ordering at finite N and the actual Ward lower floor

Let the origin x be uniform on the turn circle and Z=B_N(e(x)). Write b=B_N(0) with |b|=R=r^N=e^{-a}, and P_b(z)=(1−|b|²)/|z−b|² for |z|=1. The distribution of Z has density P_b against the uniform circle measure dz: for every nonnegative integer k, E Z^k=b^k by the mean-value property; conjugates give the negative harmonics, and their Fourier moments are precisely those of harmonic measure at b. Polynomial/trigonometric approximation proves the distribution identity. On the other hand the normalized speed X=φ_N'/N has the exact weighted pushforward
$$
                    E[X h(Z)]=\int h(z)dz                       \tag{9}
$$
for every bounded measurable h. For continuous h this is a change of variables along the strictly increasing phase lift with winding N, and extends to measurable tests by the resulting equality of measures. The positive derivative of the finite Blaschke gives strict monotonicity even when physical eigenvalues repeat, and phase origin is arbitrary. In particular the conditional mean of X given Z is the **known clock function**
$$
                 g(Z):=E[X\mid Z]=P_b(Z)^{-1}.                  \tag{10}
$$
For every convex function F on [0,∞) for which the finite expectations exist, Jensen gives
$$
                  E F(X)\ge\int P_b(z)F(P_b(z)^{-1})dz.         \tag{11}
$$
All powers and bounded-below convex functions with finite values on the compact range of the actual finite field are allowed. The RHS is the expectation at the regular N-gon (any rotation) because there B_N(z) is, up to scalar and rotation, (z^N−b')/(1−\bar b' z^N) with |b'|=R, and X=P_{b'}(z^N) equals P_b(B_N(z))^{-1} by the Möbius derivative. Thus the regular N-gon is minimal in the full one-point convex-order sense for each positive radial width, with no minimization of arbitrary nonconvex tests asserted. The earlier quadratic Abel minimum is a special case, but (10) retains the full conditioning that produces the exact cubic defect.

For the cubic the conditional centered linear term vanishes, and one has the exact nonnegative equality
$$
       E X^3-E g(Z)^3=E[(X-g(Z))^2(X+2g(Z))].                    \tag{12}
$$
It is the elementary algebra X³−g³−3g²(X−g)=(X−g)²(X+2g). The known value on the clock is
$$
  E g(Z)^3=\int P_b(z)^{-2}dz
      =\frac{1+4R^2+R^4}{(1-R^2)^2}=1+\frac{6R^2}{(1-R^2)^2}.      \tag{13}
$$
The integral is the circle mean of |z−b|⁴/(1−|b|²)², whose elementary cosine expansion gives the numerator. Inserting in (7) yields for the **actual** fixed native pin, every finite odd N and r=e^{-a/N}, the unconditional sharp lower bound
$$
          N^{-3}\sum_{m\ge1}r^{2m}D_{m,N}
                \ge\frac{R^2}{(1-R^2)^2}-\frac{r^2}{N^2(1-r^2)^2}.         \tag{14}
$$
Its N→∞ lower floor is 1/(4 sinh² a)−1/(4a²), which is strictly below the required zero (there is no hidden conclusion of cancellation). This is an actual bound on the *combined* pair and third-clock Ward observable of the literal spectrum, with a matching regular clock comparator at every finite dimension. It strengthens the trivial EX³≥1 floor by precisely the deterministically unavoidable clock contribution.

Moreover if Γ_N=EX³−clock cubic at fixed a tends to zero, (12) and g≥(1−R)/(1+R)>0 give E(X−g)²≤C_a Γ_N. But EX²−E g²=E(X−g)² by (10), and the previous exact Abel-Blaschke deficit theorem TRACE-1138 identifies this square difference with twice its positive Abel pair defect. Its audited near-minimum clock rigidity therefore forces the actual common-origin spectra to converge weakly to the uniformly shifted unit clock, not Sine₂. The statement reuses that prior clock rigidity rather than asserting an alternative deconvolution without proof. The conditional Jensen identity also shows equality at finite N if and only if X=g(Z) almost surely for strictly convex F; the quadratic Abel rigidity already proves that this equality means the original finite roots are a regular N-gon. Thus sharpness of the new cubic bound is completely identified. The actual universal Sine₂ cubic benchmark is strictly above the clock floor by 3/(2a²)−3/(2 sinh² a); the clock-minimal convex order gives a necessary but not sufficient constraint on the genuine native field.

**Limit of this method.** The entire positive integer-product Schur criterion and cubic identity (7) are exact in the actual native determinants; they avoid signed fractional probes and reduce a hierarchy of mixed third field statistics to ordinary positive one-site occupation moments. The unconditional bound (14) uses the real spectrum and not a random ensemble. But nothing here gives a uniform upper cap at even one radial width for the actual nonzero fixed kick, or the specific CUE mean, or all marked Ward residuals. The unresolved analytic problem is the native evaluation of these positive profiles or another true phase-dependent estimate. No new stochastic origin or comparison spectrum is used in their definition.
