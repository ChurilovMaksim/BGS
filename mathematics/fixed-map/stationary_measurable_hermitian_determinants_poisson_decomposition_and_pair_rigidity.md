# All stationary measurable Hermitian determinantal correlation laws: canonical magnetic fermions plus an independent Poisson defect, with sharp scalar rigidity

**Scope.** We remove not only continuity but also the operator and canonical trace-diagonal assumptions from the preceding stationary Hermitian normal-form theorems (exact sources `20e40e7fbfa30536e5b316d80a8bb5320266855fe0ab24285838be2adbfa6c1f` and `cc0aecd94b2d7013e40c37aec6fc21cba6bda07492341f19601de8718139b4fc`). This explicitly covers the looser usage of “determinantal” in which a measurable kernel can be modified on its Lebesgue-null diagonal. We assume throughout that the factorial correlation *measures* of every positive integer order possess the stated densities with respect to Lebesgue measure, and that the one common representing kernel is measurable and Hermitian. No determinantal property of the actual native BGS weak limits is asserted.

## 1. Statement

Let \(\Xi\) be a stationary locally finite simple point process on \(\mathbb R^d\) of finite intensity \(\rho>0\). Suppose there is one jointly measurable Hermitian scalar kernel \(k\) (not assumed to define a bounded operator) such that, for every \(n\ge1\), its nth factorial correlation density satisfies

\[
 \rho_n(x_1,\ldots,x_n)=\det[k(x_i,x_j)]_{i,j=1}^n\quad\text{a.e.}                 \tag{1}
\]

The diagonal is the measurable first-intensity version, so \(k(x,x)=\rho\) for a.e. x, but we do not impose equality with the operator trace diagonal. Then there exists a unique intensity \(\lambda\in[0,\rho]\) such that the law of \(\Xi\) is the independent superposition of (i) a standard stationary positive-contraction locally trace-class operator-defined Hermitian DPP \(Y\) of intensity \(\lambda\), and (ii) homogeneous Poisson \(Z\) of intensity \(\rho-\lambda\). The process \(Y\) is uniquely determined in law. Its kernel is gauge-equivalent via measurable scalar multiplication to a jointly continuous magnetic translation kernel

\[
 e^{iB(y,x)}\kappa(x-y),\qquad \kappa(0)=\lambda,
\]

with B real alternating bilinear, as in the preceding theorem. For \(\lambda=0\), Y is empty. In particular on \(\mathbb R\) it has convolution symbol \(0\le\varphi\le1\), \(\int\varphi=\lambda\). Conversely every such stationary DPP plus independent homogeneous Poisson has a common measurable Hermitian kernel for all factorial densities, by adding \((\rho-\lambda)\mathbf1_{x=y}\) to its canonical kernel. This representation includes pure Poisson, but the latter does not correspond to a positive-intensity trace-diagonal operator DPP.

At total intensity one on the line, let the positive radial probe be

\[
 c_a(x)=\frac{2a}{a^2+4\pi^2 x^2},\quad X_a=\int c_a(x)\,d\Xi(x),\quad a>0.
\]

Then for its unique canonical mass λ,

\[
 EX_a^2\ge 1+1/a-I_a(\lambda)\ge 1+\frac{1-e^{-2a}}{2a^2},\qquad
 I_a(l)=2\int_0^l(l-h)e^{-2ah}dh=\frac l a-\frac{1-e^{-2al}}{2a^2}.              \tag{2}
\]

For fixed λ>0 the first inequality is equality exactly for an interval symbol of length λ (density-λ Sine₂ plus independent Poisson of intensity 1−λ). At λ=0 it is equality for pure Poisson. Equality in the final bound at **one fixed a** forces λ=1 and the unit-intensity Sine₂ law. For excess \(D=EX_a^2-[1+(1-e^{-2a})/(2a^2)]\),

\[
 0\le1-\lambda\le D/I_a(1),\qquad
 \inf_{I:|I|=1}\|\varphi-\mathbf1_I\|_1\le C_a\sqrt D.                         \tag{3}
\]

The square-root exponent is optimal; every compact nonnegative Laplace functional differs from the Sine₂ functional by O_{a,g}(sqrt D). Thus the earlier conditional native one-width pair criterion holds even if its weak limits are only assumed to admit (1), with no continuity, operator or trace-diagonal axiom.

## 2. A positive locally trace-class operator is forced by the measurable factorial determinants

The first-density equality gives k(x,x)=ρ for a.e. x. The nonnegative two-point determinant then gives \(|k(x,y)|\le\rho\) for a.e. (x,y). Hence for every bounded measurable B of finite volume its off-diagonal integral representative defines a Hilbert–Schmidt self-adjoint operator \(A_B\) on \(L^2(B)\), with kernel k restricted to B². The diagonal is null for this operator. All principal minors of the n-by-n site matrix are nonnegative for a.e. n-tuple: use (1) at every subset of sites, lift the null sets by Fubini, and intersect the finitely many full-measure sets. The Hermitian principal-minor criterion gives a positive semidefinite site matrix at these tuples.

For \(f\in L^2(B)\), restrict to B with positive volume b=|B|; it is also in L¹(B). Let \(x_1,\dots,x_n\) be independent normalized Lebesgue samples on B. Its a.e. site PSD inequality gives

\[
 0\le E\sum_{i,j}\overline{f(x_i)} k(x_i,x_j)f(x_j)
 =\frac{n\rho}{b}\|f\|_2^2+\frac{n(n-1)}{b^2}\langle A_B f,f\rangle.          \tag{4}
\]

Here the quadratic form is written in the convention \(\langle f,g\rangle=\int f\bar g\); integrability follows from the kernel bound and f∈L¹. Divide by n(n−1)/b² and let n→∞. Thus A_B≥0; no original operator positivity was assumed. For a null-volume B the operator is zero.

Partition B by intersections with progressively refined dyadic cubes, discarding zero-volume cells. Each level gives finitely many positive-volume cells C because B is bounded. The normalized cell indicators \(e_C=\mathbf1_C/\sqrt{|C|}\) are orthonormal, their spans increase and their union is dense in L²(B), by ordinary dyadic simple-function approximation. For every level,

\[
 \sum_C\langle A_B e_C,e_C\rangle
 \le\sum_C |C|^{-1}\int_{C^2}|k(x,y)|\,dxdy\le\rho |B|.                      \tag{5}
\]

Because A_B is positive compact, expand in its eigenvectors \(u_j\) with eigenvalues \(\mu_j\ge0\). The left side equals \(\sum_j\mu_j\|P_m u_j\|^2\), for the increasing step-space projections P_m→I strongly. Monotone convergence gives \(\operatorname{Tr}A_B=\sum_j\mu_j\le\rho|B|\). Thus every local compression is positive trace class. The same holds for any bounded measurable C; compressing A_B to C⊂B gives exactly A_C (off-diagonal kernels agree a.e.).

## 3. The canonical trace intensity is constant, even with arbitrary diagonal convention

Fix an increasing sequence of open bounded boxes B_j exhausting Euclidean space and with B_j compactly contained in B_{j+1}. For each B=B_j, the above trace-class spectral expansion supplies a strongly measurable square-integrable feature \(f_x^B\in\ell^2\) on B such that its Gram kernel

\[
 G_B(x,y)=\langle f_y^B,f_x^B\rangle
\]

agrees with k(x,y) a.e. on B² (HS equality); take, for instance, \((f_x^B)_j=\sqrt{\mu_j}\,\overline{u_j(x)}\) with inner product linear in the first slot. Its squared norm \(\tau_B(x)\) is integrable. In particular

\[
 \int_C\tau_B(x)dx=\operatorname{Tr}A_C\quad(C\subseteq B\text{ measurable}).   \tag{6}
\]

Indeed compress the positive spectral expansion and sum the nonnegative trace contributions. Equality for all measurable C makes these trace-density versions consistent a.e. on overlaps, producing one locally integrable \(\tau(x)\); (5) for all C also gives 0≤τ≤ρ a.e. We must not assume τ=ρ, or even that τ is constant, before proving it.

Stationarity fixes \(\rho_2(x,y)\) up to a function of x−y. More explicitly write \(M(x,h)=|k(x+h,x)|\). For each t, M(x+t,h)=M(x,h) a.e. in (x,h). Measurability and Fubini over t, then the nonsingular variable change \((x,t)\mapsto(x,z=x+t)\), imply \(M(x,h)=M(z,h)\) for a.e. (x,z,h). Therefore M(x,h)=m(h) for a.e. (x,h), for some measurable m∈[0,ρ] (take the unit-cube average in x). Include also the a.e. off-diagonal Gram equality for each of the countably many B_j. By Fubini there is one full-measure set H of shifts h such that for each j and a.e. x with x,x+h∈B_j,

\[
 |G_{B_j}(x+h,x)|=m(h).                                                       \tag{7}
\]

Choose any sequence h_n∈H\{0} tending to zero. On every fixed bounded box Q compactly contained in some B_j, extend f^B by zero off B. Then Bochner L² translation continuity, Cauchy–Schwarz and the reverse triangle inequality give, for sufficiently small |h|,

\[
 \int_Q\big||G_B(x+h,x)|-\tau(x)\big|\,dx
 \le\|f^B(\cdot+h)-f^B\|_{L^2(Q;\ell^2)}\|f^B\|_{L^2(Q;\ell^2)}\longrightarrow0.  \tag{8}
\]

The order of inner-product slots is immaterial here. Along h_n the first term inside the absolute value is m(h_n) a.e. on Q. On one fixed positive-volume box Q₀ the L¹ distance between these constants and τ tends to zero, so m(h_n) converges to a scalar λ∈[0,ρ] (integrate, or use the Cauchy condition). On every other fixed box Q the same sequence of constants converges in L¹(Q) to τ; uniqueness of limit gives τ=λ a.e. on Q. A countable exhaustion proves \(\tau\equiv\lambda\) globally. This shift argument neither replaces a diagonal version by fiat nor requires all values k(x+h,x) to be simultaneously specified on null shift fibres.

## 4. Contractivity, the exact Fredholm–Poisson factorization, and stationarity of its components

Put d₀=ρ−λ≥0. For every bounded B the local canonical Gram G_B has diagonal λ a.e. and agrees with k off-diagonal a.e. (site collisions have product-Lebesgue measure zero). Thus for a.e. n-tuple in Bⁿ,

\[
 \det[k(x_i,x_j)]=\det([G_B(x_i,x_j)]+d_0 I_n)
   =\sum_{S\subseteq[n]}d_0^{n-|S|}\det[G_B(x_i,x_j)]_{i,j\in S}.              \tag{9}
\]

The empty minor is one. The second equality is determinant row multilinearity, keeping a Gram row on S and the corresponding diagonal row elsewhere; expansion along the latter rows leaves exactly the principal minor without additional sign. In particular the matrix on the middle side is PSD with diagonal ρ, and Hadamard gives 0≤ρ_n≤ρ^n a.e. This same bound also follows from the initial site PSD argument.

Let N_B=Xi(B). For complex t, the factorial expansion of E[(1+t)^{N_B}] is absolutely convergent: the expected sum of absolute terms is bounded by \(\sum_{n\ge0} (|t|\rho|B|)^n/n!\). This follows by the factorial moment formula and allows exchange of expectation and series even for negative or complex t. The Fredholm expansion for the local Gram kernel G_B is valid without yet knowing A_B≤I: truncate its ℓ² features to a finite-dimensional basis, use finite Cauchy–Binet, pass in trace norm because the feature factor is Hilbert–Schmidt, and use Gram Hadamard bound λ^n and factorial denominators. Integrating (9) over Bⁿ and summing the binomial split of factorial denominators yields the exact identity

\[
 E(1+t)^{N_B}=e^{t d_0 |B|}\det(I+t A_B).                                    \tag{10}
\]

This also applies to an arbitrary bounded measurable B, by restricting any containing B_j. For t∈(−1,0) the left side is strictly positive, since N_B is finite almost surely and its base 1+t is strictly positive. If A_B had an eigenvalue μ>1, then t=−1/μ∈(−1,0) would force a zero Fredholm determinant and hence zero left side. Contradiction. Thus \(0\le A_B\le I\) on every bounded B. These compatible compression kernels define a sesquilinear form on compactly supported L² functions, bounded by ||f||||g|| and positive: take a common bounded B containing both supports and use the local contraction. Extend by density and the Riesz representation theorem to the global positive contraction A on L²(R^d), with compressions A_B trace class. In particular the customary operator axioms are consequences, not added hypotheses. If λ=0 all local positive compressions have zero trace, so A=0.

By the standard operator-defined Macchi–Soshnikov construction, A defines a unique standard DPP Y with its canonical trace diagonal. Its bounded-set factorial densities are those of G_B, of local intensity λ; this is also immediate from the Gram Fredholm expansions just used. Let Z be independent homogeneous Poisson with intensity d₀. The factorial correlations of their superposition are the sums over which labels belong to Y and Z, exactly (9). Both processes are simple and have diffuse intensity; two independently drawn processes almost surely share no point (by conditioning on the locally finite countable first process, at each fixed point the other has zero expected count). Thus the usual superposition is simple. The Hadamard bound ρ^n identifies the full law uniquely from the compact Laplace expansion, by absolute convergence. It follows that

\[
 \Xi\overset{law}=Y+Z,\qquad Y\perp Z.                                      \tag{11}
\]

For nonnegative compactly supported g, the Poisson Laplace functional is strictly positive and translation invariant. Divide the stationary Xi Laplace functional by this Poisson functional to obtain that Y's Laplace functional is stationary. Apply the automatic-continuity result `cc0aecd9…` and the continuous magnetic result `20e40e7f…` to Y (unless λ=0, when it is empty). The magnetic form is therefore jointly continuous after gauge on the canonical component. Its pair-density modulus has a continuous difference representative with limit \(\lambda^2\) at zero. From (9) at n=2, \(\rho_2(x,y)=\rho^2-|\kappa(x-y)|^2\) a.e.; consequently λ is uniquely determined by the law (the square root of the continuous difference defect at zero, even though diagonal correlation values themselves can be arbitrary). Given λ, division by the homogeneous Poisson Laplace functional uniquely determines the canonical Y law. This establishes uniqueness of the decomposition in law. The converse follows directly from (9), starting with a canonical stationary DPP and independent Poisson, and using its canonical kernel plus d₀ on the pointwise diagonal.

## 5. Sharp scalar second-moment extremum and stability including the Poisson defect

On the line the normal form gives \(\kappa(h)=\int e^{2\pi i h\xi}\varphi(\xi)d\xi\) with \(0\le\varphi\le1\), \(\int\varphi=\lambda\). Gauge leaves correlations unchanged. At total density 1, the diagonal shot-noise part, ∫c_a²=1/a, and the two-point formula from (9) give exactly

\[
 EX_a^2 = 1+1/a-J_a(\varphi),\qquad
 J_a(\varphi)=\iint\varphi(s)\varphi(t)e^{-2a|s-t|}dsdt.                       \tag{12}
\]

Indeed c_a has integral one and transform e^{-a|t|} with e^{-2πix t} convention; insert the Fourier expression for |κ|² and use Fubini, justified by integrable nonnegative φ and c_a of finite masses. The terms of the two independent components combine precisely because their total first intensity is 1, while Poisson contributes no off-diagonal pair defect.

For λ>0 the cumulative mass function is continuous, 1-Lipschitz, and takes values in [0,λ]. Its generalized increasing quantile Q on (0,λ) pushes Lebesgue measure there to φ(s)ds (unnormalized mass) and satisfies Q(v)−Q(u)≥v−u for 0<u<v<λ. Consequently

\[
 J_a(\varphi)=2\int_{0<u<v<\lambda}e^{-2a(Q(v)-Q(u))}dudv\le I_a(\lambda).
\]

The equality case of the strictly decreasing exponential requires Q(v)−Q(u)=v−u for a.e. pairs; Fubini makes Q(u)−u constant a.e. Thus the maximizers at given λ are precisely indicators of intervals of length λ. For λ=0, φ is zero and J_a=I_a(0)=0. Direct integration yields the expression for I_a in (2). Its derivative is \(I_a'(l)=(1-e^{-2al})/a\), strictly positive for l>0; it is strictly increasing on [0,∞) and convex by its second derivative 2e^{-2al}>0. Hence at λ≤1 the global maximum occurs only at λ=1. All equality statements in (2) follow. More generally the same argument works at total intensity ρ with ρ²+ρ/a in place of 1+1/a, and maximum I_a(ρ).

Set D=I_a(1)−J_a(φ), so D∈[0,I_a(1)]. Since I_a(0)=0 and I_a convex, I_a(λ)≤λ I_a(1) on [0,1]. Therefore

\[
 D\ge I_a(1)-I_a(\lambda)\ge(1-\lambda)I_a(1)>0 \quad\text{if }\lambda<1.    \tag{13}
\]

For the L¹ stability, fill φ to total mass one without exceeding one: pick a large interval J with ∫_J(1−φ)≥1−λ, and let ψ=φ+c(1−φ)1_J with c∈[0,1] chosen to give total mass one (if λ=1 take ψ=φ). The positive pair kernel implies J_a(ψ)≥J_a(φ), hence the unit-mass deficit of ψ is nonnegative and at most D. Apply the earlier quantile square-root stability theorem (source `20e40e7f…` §4) to ψ. There is a unit interval I such that

\[
 \|\varphi-\mathbf1_I\|_1\le (1-\lambda)+\|\psi-\mathbf1_I\|_1
 \le D/I_a(1)+C'_a\sqrt D\le (I_a(1)^{-1/2}+C'_a)\sqrt D.                    \tag{14}
\]

The last inequality uses D≤I_a(1). The sharp non-improvable exponent follows already from λ=1 and the split intervals \([0,1-\epsilon]\cup[1,1+\epsilon]\), 0<ε<1/2. Their best unit interval L¹ discrepancy is exactly 2ε. Direct quantile integration gives deficit \((1-e^{-2a(1-\epsilon)})(1-e^{-2a\epsilon})^2/(2a^2)\sim2(1-e^{-2a})\epsilon^2\). For Laplace functionals, compare the canonical Y kernel to Sine after frequency shift: uniform kernel difference is at most the L¹ bound in (14). Its finite correlation determinants differ by at most k k^{k/2} times the kernel error by row telescoping and Hadamard as in the previous theorem, and the factorial Laplace series sums this for any fixed compact support. The independent Poisson factor differs from 1 by at most \((1-\lambda)\int(1-e^{-g})\), using \(1-e^{-x}\le x\). Product comparison with both Laplace factors in [0,1], and (13), give the stated O_{a,g}(sqrt D) stability.

## 6. Native conditional consequence and attribution

For the actual period-N common-origin spectral process, all statements of the earlier one-width positive pair pin now apply if its weak subsequential limits satisfy merely (1), without any continuity or operator hypotheses. The bounded second moment upper controls first-intensity preservation; the pair minimum (2) then identifies Sine₂ and saturation supplies squared local count UI, as previously proved in `20e40e7f…` §5. This still requires the actual positive trace-energy upper and the actual measurable Hermitian determinantal structure of all weak limits. Neither the full projected matched primitive sector nor the conditional Hardy dressing establishes that structure, and no claim of native J₂ convergence is made.

**Attribution and boundary.** Soshnikov, *Determinantal random point fields*, RMS 55(5) (2000), 923–975, DOI 10.1070/RM2000v055n05ABEH000321, printed pp.927–928 equations (1.13)–(1.14) and Lemmas 1–2, p.931 Definition 4 and Theorem 2, p.934 Theorem 3, give the standard canonical trace-diagonal and Fredholm construction used for Y. Cunden–Mezzadri–O'Connell, *Free Fermions and the Classical Compact Groups*, J. Stat. Phys. 171 (2018), DOI 10.1007/s10955-018-2029-6, §2 Eq. (2.6), explicitly permit a degenerate pointwise Poisson diagonal, motivating the convention addressed here. We give all steps forcing positivity, local trace class and contractivity even under that loose measurable kernel usage; the principal-minor subset expansion, Poisson factorial convolution and standard operator existence are classical mechanisms, not new priority claims. Full Hilbert-space, trace, measure and analytic passages are mathematical proofs; accompanying finite checks and Lean cover specified algebraic and scalar ingredients only, not the entire probability theorem.
