# Small rank-one reflection stationarity forces the complete positive Dyson generator and the Sine₂ pair law

**31 December 2026, candidate theorem.** This is a general implication about a stationary unit-component-density rooted point law, not proof of invariance of the actual BGS pin. It uses the precise compact-gauge continuity theorem in `rooted_rank_one_interlacing_continuity_and_escaped_hilbert_barrier.md` (source SHA 0f62518e…, A/B/C). The positive Dyson-generator screening and exact dual probe PDE are prior project results in `heat_transfer_global_microscopic_positive_ratio_dual.md`, exact #700 blob 25ab291b3b133c57a511ecfe792bec0ffaad04b7. We use both. No uniqueness for the rank-one chain, nor a reversible/DLR identification, is presumed.

## 1. Statement

Let P be a stationary weak subsequential common-origin limit of any finite unitary spectra, with component density one a.s. Write \(\mathscr R_\varphi P\) for the weighted rank-one reflection transition from the preceding source, for \(0<\varphi<2\pi\); negative phases are understood modulo 2π. Assume there is a sequence \(\varphi_j\downarrow0\) so that
\[
                    \mathscr R_{\varphi_j}P=P=\mathscr R_{-\varphi_j}P.     \tag{1}
\]
Then the limiting screened Dyson generator expectation vanishes for EVERY finite product of shifted positive microscopic determinant ratios at fixed strictly interior parameters, with the full mixed dual differential equation inherited from the project source cited above. This is stationarity of the generator, not yet a proof of stationarity for its full heat semigroup. In particular P has *exactly the stationary Sine₂ factorial two-point measure*. Its intensity is already one by assumption, its local count second moments are finite, and it is simple. No second-moment hypothesis on P or prelimit uniform integrability of square counts is imposed. If in addition actual pair UI is supplied, the original finite weighted pair statistic has its Sine value by the existing canonical pair-transfer theorem. The full higher-order weak Sine₂ law is not asserted here; the full mixed dual stationary equations may have further constraints or a uniqueness theorem, still to be supplied.

The native bridge in A/B/C replaces Haar vectors at each fixed phase without altering the limiting transition. Thus if its one-step native spectral law can be shown asymptotically invariant along the above small phases on the actual pin, the implication applies on that tower. Neither this invariance nor unit component density of the untreated pin follows from the design. This note provides a new conditional route to the exact pair target, independent of signed orbit enumeration.

## 2. Finite fields, scale and bounded change under every reflection

Set \(x_j=N(\theta_j-X)\) with periodic lift of period N; angles θ are turns, X common uniform turn. In unfolded units let
\[
 c=\pi/N,\qquad k_N(t)=c\cot(ct),\qquad q_N(z)=\sum_{j=1}^N k_N(z-x_j),\quad \Im z>0.
\]
(The full-period N labels appear once, no extra copy in this formula.) Its imaginary part is negative. Fix one reference z₀=i a₀ with a₀>0. For a finite fixed set of upper heights and bounded horizontal shifts, all constants below can depend on that set. Write \(R_N=-\Im q_N(z₀)>0\). The elementary complex cotangent formula gives uniform estimates for all N≥3 (adjust constants for small N)
\[
 |\partial_z q_N(z)|\le C R_N,\quad -\Im q_N(z)\le C R_N,\quad
 |q_N(z)-q_N(z₀)|\le C R_N.                                         \tag{2}
\]
Indeed \(-\Im k_N(u+ia)=c\sinh(2ca)/(\cosh(2ca)-\cos(2cu))\), and \(|k_N'|=[2c/\sinh(2ca)](-\Im k_N)\le a^{-1}(-\Im k_N)\). The Poisson kernels for each fixed height/shift are uniformly comparable to (1+d_N(u,0))^-2, with d_N the shortest periodic distance (for any finitely many fixed centers choose the comparison constants). Integrating the derivative along off-real segments proves the difference bound; conjugated lower heights use the conjugate identity. Higher derivatives at fixed heights are bounded similarly by Cauchy estimates in smaller off-real disks. Individual kernels and their derivatives are bounded by absolute fixed-height constants, and \(\sum_j|k_N(z-x_j)|²\le C R_N\) follows from \(|\cot|²=(\cosh(2ca)+\cos(2cu))/(\cosh(2ca)-\cos(2cu))\le (2\cosh(2ca)+1)/(\cosh(2ca)-\cos(2cu))\), with c²/\sinh(2ca) ≤C. In the following formulas all repeated labels remain separate.

Under ANY finite multiplicative rank-one unitary reflection the input and output angles interlace (possibly weakly, including multiplicities). Therefore their cumulative count difference on any arc has magnitude ≤1 after a suitable cyclic indexing convention for the spectral-shift step; equivalently the signed difference of their periodic empirical measures is the distributional derivative of a periodic function of oscillation at most one. For each fixed upper z integrate the derivative of k_N against that bounded function over one period (any constant of integration is immaterial). This gives
\[
                      |q_N^{\rm new}(z)-q_N(z)|\le \int_0^N |k_N'(z-u)|du\le C_z.       \tag{3}
\]
The derivative inequality just proved and the exact integral of the Poisson kernel give the final constant independent of all spectra, N, vector and angle. For the finite circular proof one can see the cumulative function explicitly from the disjoint arcs joining every old point to the new point in its following gap; their indicators sum to 0 or 1. Collisions and zero weights follow by continuity. In particular a cutoff in |q_N(z₀)| supported up to 2M cannot be entered or left from outside |q_N(z₀)|≤2M+C_{z₀}. No rare large far-field event has to be divided by the square of a small angle.

The unit-component-density argument of the preceding theorem also proves joint weak convergence of these complex fields at any finite list of off-real arguments, and their fixed derivatives. Here is the direct extension from the real field proof. The imaginary part is the positive Cauchy convolution, which converges by first-intensity tail truncation. For the real part subtract \(\Re q_N(iR+\Re z)\), a conjugate-Poisson field which vanishes in the successive large-N, large-R limit by (5)–(7) of that source. The difference kernel has absolutely integrable tail O_R((1+|x|)^−3) and an off-real smooth beginning, by the same cot partial fraction identity. For fixed R its limit is determined by the marked/unmarked local law, and the smooth differences are Cauchy in probability in the large R limit. For derivatives the cot kernel derivatives are integrable and the first-intensity tail bound applies directly. This proves joint convergence without any assumption of absolute integrability of q's real part. We write q(z), R=-Im q(z₀) for the resulting field. Its dependence on a translation of the origin is differentiable in the real shift with derivative bounded by C R at the reference (or uniformly by comparable R for each fixed compact shift), because the common compensated far-field constant is unchanged under translations (the removed conjugate field changes by O(B/R) in probability), while the difference of the cot kernels has absolutely summable derivatives. This supplies stationarity-compatible root differentiation if used directly in the limiting law. Below we may instead perform all root integration by parts before taking limits.

## 3. Uniform small-angle Taylor on compact complex gauge tests

For definiteness F_N is the full **normalized positive** ratio product at one origin, i.e. \(F_N=\exp[-\sum_j g_N(x_j)]\), with g a nonnegative finite sum of translates of \(\log[((b+a)^2+4\pi²x²)/((b-a)^2+4\pi²x²)]\), each 0<a<b, and g_N its periodic extension. Thus 0≤F_N≤1, and its exponent is bounded below by a fixed positive multiple of R_N, with uniform spatial derivative decay as in the prior heat source. Let \(\chi_M(q)\) be a smooth radial real cutoff on \(\mathbb C\), equal to one for |q|≤M and zero for |q|≥2M, with jth derivatives O_j(M^-j), M≥1. Put
\[
                       \Phi_{N,M}(U)=E_X[F_N\chi_M(q_N(z₀))].          \tag{4}
\]
For every fixed M the pointwise pre-root observable is zero both before and after any reflection if |q_N(z₀)|>2M+C by (3). On the remaining set all deterministic mean complex fields at its finitely many probes, including reference q_N, bounded by C_M via (2).

We prove that for Haar complex unit v, with \(T_\varphi\Phi(U)=E_v\Phi(e^{i\varphi P_v}U)\),
\[
 \sup_U\left|\frac{(T_\varphi+T_{-\varphi}-2I)\Phi_{N,M}}{\varphi²}
       -\frac{N}{2\pi²(N+1)}G_N\Phi_{N,M}(U)\right|
       \le C_M|\varphi|                                            \tag{5}
\]
for sufficiently small |φ|, uniformly in N. Here \(G_N=2\pi²\Delta/N²\) is the group heat generator in microscopic unfolded time, Δ the nonpositive Laplace–Beltrami with unnormalized Hilbert–Schmidt metric. All terms concern smooth finite class functions, including repeated eigenvalues.

For details of the uniform Taylor remainder let H^v(z) be the marked Herglotz equivalent to q_N, namely multiply each particle summand by Nw_j then by \(i/\pi\) (depending on orientation convention this is the positive-real transform; take z in upper half-plane and q with negative imaginary part, giving positive real part). Its finite analogue also follows directly from \(v^*(I+rU)(I-rU)^{-1}v\) at the corresponding angular center. At each fixed probe, its conditional unweighted mean is bounded by C_M. Writing c_j for the individual unmarked summands, (2) gives \(\sum|c_j|²≤C_M\) and \(\max|c_j|≤C\). Represent Nw_j=N E_j/ΣE_k. On ΣE_k≥N/2 the marked field is bounded by twice |Σ E_j c_j|; the centered independent sum has every fixed absolute moment bounded by C_{M,p}. This follows by expanding even integer moments of real and imaginary parts: only index multiplicities ≥2 survive, and sums of |c_j|^r for r≥2 are bounded from the squared sum and maximum, with finitely many partitions at fixed order. The complement probability ≤e^{-cN} by the exponential mgf and Markov, while the actual normalized field is ≤CN deterministically. This proves uniform fixed moments. The same proof applies to finitely many complex derivatives, whose coefficients obey the same square bound and fixed maximum, by (2). It includes sums with multiplicities. This step uses Haar; for the native application we only need the limiting equality (1), already transferred under any fixed phase by the preceding design theorem.

The determinant lemma gives, at each radial probe, the exact scalar multiplicative correction to det(I-zU):
\[
 e^{i\varphi/2}\big(\cos(\varphi/2)-i\sin(\varphi/2)H^v\big) .       \tag{6}
\]
This follows from 1−(e^{iφ}−1)L with L=v^*zU(I-zU)^{-1}v=(H^v−1)/2. Conjugate probe factors use its conjugate. For q_N at a reference upper height, subtract its original value after the update by taking the unfolded complex logarithmic derivative of precisely (6); the denominator and numerator are rational in the scalar H^v and its probe derivative. Thus both F_N after update and q_N after update are smooth rational-in-\(t=\tan(\varphi/2)\) expressions with denominators \(1-itH^v\) (and conjugates) times their original values. This formula applies for the whole finite product; the scalar e^{iφ/2} factors cancel in each ratio. On \(\max|t H^v|≤1/2\) over the finite probe list, the denominators are bounded away from zero at all intermediate angles |ψ|≤|φ|. The first three φ derivatives of the cutoff product are bounded by a fixed polynomial in the |H^v|, their first complex derivatives, and the original fixed cutoff bounds. To check explicitly, differentiate (1-itH)^−1 by the product/chain rules (jth derivative ≤C_j(1+|H|)^j on this region), differentiate q change which is a constant multiple of \((it\partial H)/(1-itH)\), and apply the threefold chain rule to χ_M(q) times the finite ratio factors. The base F_N≤1 and original q need not be differentiated because all these formulas are evaluated from the fixed input. Uniform fixed moments just proved bound the expected polynomial. Taylor's integral remainder after symmetric averaging is therefore O_M(|φ|³) before division. On the excluded event max |H^v|>1/(2|t|), arbitrary fixed high moments give probability O_{M,p}(|φ|^p); the actual before/after observable always has modulus ≤1. Its Taylor coefficients at zero are polynomials in the same H^v and derivatives, so their discarded expectation likewise negligible at any required fixed order by higher moments. Outside the initial cutoff neighborhood all terms vanish identically as previously proved. This establishes a uniform averaged second derivative approximation on the common-root observable.

To identify that derivative, choose an orthonormal real Hermitian Hilbert–Schmidt basis {A_l}; write D_l for left invariant derivative in the direction iA_l. For Haar v the second moment of rank-one P_v is \(E P_v^{\otimes2}=(I+\mathrm{Swap})/[N(N+1)]\). Therefore
\[
 E_v D_{iP_v}^2=\frac{\Delta+D_{iI}^2}{N(N+1)}.                       \tag{7}
\]
There is no derivative of the coefficients: P_v is a fixed left direction when differentiating. The trace term in the covariance is exactly D_{iI}², which annihilates the common-root average (4) because simultaneous rotation shifts X and preserves its uniform probability. Scaling Δ gives (5). This derives the normalization directly; no independent-matrix ensemble approximation is used.

## 4. Infinitesimal stationarity and removing the gauge cutoff

For each fixed φ_j in (1), the common-root weak convergence for rank-one perturbations from the preceding source implies
\[
 \lim_N (T_{\varphi_j}+T_{-\varphi_j}-2I)\Phi_{N,M}(U_N)=0.            \tag{8}
\]
This holds for the cutoff observables: in the proof of that theorem the output also has unit component density, so the joint complex field convergence after the update follows either by applying the extended complex-field argument to the output, or by the exact rational formulas (6) and first-intensity truncation. Boundedness gives convergence of expectations. Equation (5), followed by j→∞ (N first), now gives \(\lim_N G_N\Phi_{N,M}=0\) for every fixed M. The assertion applies on the given subsequence (if random spectra, average all displayed scalar expressions); it does not require the finite pin law invariant.

We show that this implies the uncut positive ratio stationary dual identity, despite the potential nonintegrability of the far real field. First compute the exact finite Burgers identity for q_N:
\[
                        G_N q_N(z)=-q_N(z)\partial_z q_N(z).           \tag{9}
\]
At regular eigenvalues this follows from \(G_N=\frac12\sum_i\partial_{x_i}²+\sum_{i<j}k_N(x_i-x_j)(\partial_i-\partial_j)\), the project cot identity \(k_{ij}(k_i-k_j)=-k_i k_j-c²\) with \(k_i=k_N(x_i-z)\), and its derivative in z: \(k_{ij}(k_i'-k_j')=-(k_i'k_j+k_i k_j')\). Also \(k_i''=-2k_i k_i'\). Adding diffusion and pair drift for Σk_i gives \(-Σ_i k_i Σ_i k_i'=(Σ_i k_i)\partial_z(Σ_i k_i)\); q_N=−Σk_i gives (9). All collisions removable, by smooth class extension. The carré du champ convention is \(\Gamma_N(f,g)=G_N(fg)-fG_Ng-gG_Nf=\sum_j\partial_j f\partial_j g\) on real eigenphase coordinates. Thus \(\Gamma_N(q_N,\bar q_N)=\sum|k_N'(z-x_j)|²≤C R_N\) by (2) and the uniform individual derivative bound. Similarly \(|\Gamma_N(F_N,q_N)|≤C F_N R_N\) since \(|\partial_i F_N|≤C F_N (1+d_N(x_i,0))^{-3}\) and the derivative of q_i is bounded by C(1+d_N(x_i,0))^-2. Real-coordinate gradients satisfy the same inequalities. Equation (9) yields \(|G_Nq_N|≤C|q_N|R_N\). On the transition shell M≤|q_N|≤2M, χ_M derivatives cost C/M and C/M². The product chain rule therefore gives
\[
 |F_N G_N\chi_M(q_N)|+|\Gamma_N(F_N,\chi_M(q_N))|\le C F_NR_N\,1_{|q_N|≥M}.       \tag{10}
\]
This right side is bounded uniformly because F_N≤exp(-cR_N). By the established tightness of q_N along the density-one subsequence, the expectation goes to zero in the successive N, M limits. Crucially this uses no second moment of q_N or R_N.

The remaining term \(\chi_M G_N F_N\) has an unbalanced far drift. Use precisely the screened finite decomposition from the prior heat source: for root α in unfolded units take \(B_N(α)=\sum_j K_{0,N}(-x_j)\) with K_{0,N} the real odd cot kernel smoothly cut off near zero. It gives
\[
 G_N F_N = L_{\rm scr,N}(F_N)-B_N\partial_α F_N,
 \quad |L_{\rm scr,N}(F_N)|≤C F_N(R_N+R_N²),\quad |B_N'|≤C R_N .       \tag{11}
\]
Here sign follows from the prior derivation: the drift is −F_N Σ pair k(g_i'−g_j'), with its common subtraction −F_N B_NΣg_i'=−B_N∂_αF_N. The comparison with q_N(z₀) gives \(|B_N-\Re q_N(z₀)|≤C R_N\): off far locations the real cutoff and the complex cot real part differ pointwise by C(1+d_N(x,0))^-2 (integrate the cot derivative over the imaginary displacement), and at near locations both are bounded. Also \(|\partial_α q_N(z₀)|≤C R_N\) by (2) (root α differentiates all x_j together). Thus periodic root integration by parts gives
\[
 E_X[\chi_M G_NF_N]=E_X[\chi_M(L_{\rm scr,N}(F_N)+F_N B_N')]+E_X[F_N B_N\partial_α\chi_M].        \tag{12}
\]
On the shell with nonzero cutoff derivative, |q_N|≤2M and R_N≤|q_N|≤2M, so \(|B_N\partial_α\chi_M|≤C R_N\). The last term of (12) consequently vanishes in the successive limits by the same bounded damping argument. The difference between the first term of (12) and the full screened expectation without cutoff is bounded by C\(E_X F_N(R_N+R_N²)1_{|q_N|≥M}\), which vanishes, again without a square moment. Combining (8)–(12) proves
\[
                       \lim_N G_N E_X F_N =0.                       \tag{13}
\]
This proof holds for each fixed finite product of positive ratios: the sum of their positive g preserves all decay, lower bound and screening hypotheses. No arbitrary vector-field Ward identity follows solely from (13); we have proved the scalar generator identities on the complete positive ratio test algebra.

## 5. Mixed positive ratio dual and one-ratio stationary uniqueness

For the full probe family, the source `heat_transfer_global_microscopic_positive_ratio_dual.md` establishes the exact finite probe operator
\[
 D_{N,w}=-\frac12\sum_a\sigma_a\partial_{w_a}²+\sum_{a<b}k_N(w_a-w_b)(\sigma_a\partial_{w_b}-\sigma_b\partial_{w_a})
\]
for balanced charges on the signed-centroid quotient. Its local holomorphic normal domains around physical positive parameters give uniform boundedness of the entire ratio expectation for all N and allow Cauchy convergence of derivatives. Weak common-origin convergence with exact intensity and integrable tails identifies the limiting positive expectation; holomorphic uniqueness identifies all neighboring probes. Thus (13) passes to
\[
                              D_{\infty,w} E_P Q(w)=0               \tag{14}
\]
on every physical positive multiratio neighborhood with distinct probes, where k_N→1/(w_a−w_b). This is an exact stationary mixed dual hierarchy. Its principal symbol is mixed; a proof of uniqueness of the full hierarchy or heat semigroup is not included here.

For a **single** positive ratio put \(Z_P(a,b)=E_P \exp[-\sum_x g_{a,b}(x)]\) with \(g_{a,b}(x)=\log[((b+a)^2+4\pi²x²)/((b-a)^2+4\pi²x²)]\), 0<a<b. Let Z_S be its Sine₂ value. The exact finite complete two-hole character expansion in the same project source, equation (C), gives the single-ratio generator PDE after subtracting the Haar reference and dividing by \(N²k_N\). Here \(N²k_N\to4a² b²/(b²-a²)\) (insert A=e^{−(b+a)/N}, C=e^{−(b−a)/N} in k_N), a positive finite scalar on every compact subtriangle. Thus (13) and local holomorphic derivative convergence imply
\[
 W(a,b)=\frac{b²-a²}{4a²b²}(Z_P(a,b)-Z_S(a,b)),\qquad \partial_a\partial_b W=0,\quad 0<a<b.        \tag{15}
\]
The constant in front of this mixed derivative is −π² in that source and is nonzero. We use only the stationary equation, not uniqueness of a time-dependent mixed-type PDE.

Equation (15) implies \(W(a,b)=A(a)+B(b)\) on the connected triangle: for fixed b, ∂_b W is independent of every a<b, and integrating on overlapping subrectangles gives this decomposition. For each fixed a, as b→∞ one has \(Z_P(a,b)\to e^{-2a}\) and likewise Z_S. Indeed g_{a,b}=\int_{b-a}^{b+a}c_\kappa d\kappa with \(c_\kappa(x)=2\kappa/(\kappa²+4\pi²x²)\) a unit-integral Cauchy kernel. The stationary unit-component-density ergodic theorem as in the preceding source gives \(\int c_\kappa d\Xi\to1\) in L¹ as κ→∞, hence the exponent tends to 2a in L¹ and bounded exponentials converge. Therefore W(a,b)→0. For any a₁,a₂ choose b larger than both: the difference of W's equals A(a₁)−A(a₂) and tends to zero as b→∞, showing A constant. Finally for every fixed b the bound 0≤Z_P,Z_S≤1 forces \(W(a,b)\to0\) as a↑b by its explicit scalar prefactor. With A constant this implies B(b) is the opposite constant for every b. Consequently
\[
                             Z_P(a,b)=Z_S(a,b)\quad(0<a<b).          \tag{16}
\]
This uniqueness proof avoids backward heat uniqueness entirely, but it is only a one-ratio theorem.

## 6. Exact Sine₂ factorial pair measure without second-moment hypothesis

Fix b>0 and let \(X_b=\int c_b(x)d\Xi(x)\). Its mean is exactly one, also for Sine₂. The unit positive kernel identity and a second derivative Taylor bound show for fixed b and 0<a≤b/2
\[
 |g_{a,b}(x)-2a c_b(x)|\le C_b a³ c_b(x),\quad
 |E e^{-\sum g_{a,b}}-E e^{-2aX_b}|\le C_b a³.                        \tag{17}
\]
For example \(|\partial_\kappa² c_\kappa(x)|\le C_b c_b(x)\) for κ∈[b/2,3b/2] by explicit differentiation; integrate symmetric shifts. The expectation bound is the Lipschitz bound for e^{-s} on s≥0 and E X_b=1. Equation (16) and (17) thus identify the two small-a Laplace expectations up to O_b(a³). For any X≥0 of mean one,
\[
 E\frac{e^{-tX}-1+tX}{t²}\uparrow\frac12 E X²\quad(t\downarrow0),
\]
with possibly infinite right side, by the identity \((e^{-tX}-1+tX)/t²=X²\int_0^1(1-s)e^{-stX}ds\) and monotone convergence. Taking t=2a and using the finite Sine₂ second count moment, (16) identifies \(E_P X_b²=E_{Sine₂}X_b²\) for every b>0. In particular all these second moments are finite, which also bounds every fixed local count second moment by positivity and a positive compact minimum of c_b. No hidden finite-array pair UI has been inferred.

Let ν_P be the stationary factorial two-point difference measure (per unit root length), including distinct coincident labels as appropriate. Its existence as a locally finite even measure follows from translation invariance and finite second local count moments, using disintegration of the stationary second factorial measure into Lebesgue in first coordinate times a difference measure. The exact Campbell formula gives
\[
 E_P X_b²=\int c_b² +\int c_{2b}(x) dν_P(x),                          \tag{18}
\]
where \(c_b*c_b=c_{2b}\) by the Cauchy convolution identity. Since intensity is one the first self-label term is the same in P and Sine. Equality for every b implies equality of the Stieltjes transforms of the pushforwards under x→π²x² of their nonnegative even factorial measures: \(c_{2b}(x)=b/(b²+π²x²)\). For a direct uniqueness argument define their signed difference λ, with \(\int(1+s)^{-1}d|λ|(s)<∞\) from b=1. Its Stieltjes transform vanishes for every positive argument. Write \(d\eta=(1+s)^{-1}dλ\), a finite signed measure with total mass zero (use transform at 1). Then \(\int(t+s)^{-1}d\eta=0\) for t≠1, positive, because \((1+s)/(t+s)=1+(1-t)/(t+s)\). Continuity also gives t=1. These resolvents and the constant function generate a separating algebra on the one-point compactification [0,∞] (products and repeated factors via divided differences and uniform limits); Stone–Weierstrass implies η=0. Hence λ=0, evenness recovers ν_P. Therefore the exact factorial pair measure is
\[
                dν_P(x)=\left[1-\left(\frac{\sin\pi x}{\pi x}\right)^2\right]dx.       \tag{19}
\]
It has no coincidence atom, which rules out repeated labels a.s. by stationarity. It gives the Sine₂ variance for every finite interval for P. Equation (19) is a genuine pair universal conclusion conditional on the small-phase stationarity of a unit-density law, not an assertion that all processes with this pair measure are Sine₂. In particular actual fixed-window weak convergence to Sine₂ and actual signed J₂ remain open without the further native inputs identified in §1 and higher-order identification.

## 7. A second representation-theoretic observation (not used above)

For an irreducible representation contained in a balanced mixed tensor of degrees (+m,−n), m,n≤BN, the generator K_v of a rank-one phase is the restriction of K_+−K_- on the mixed tensor, with K_+=Σ P_v^(a), K_-=Σ \bar P_v^(b) commuting positive integer operators. On the pure positive tensor factors the falling factorial \((K_+)_j\) is the sum over distinct ordered j-tuples of their product projections. Haar vector averaging gives \(E P_v^{\otimes j}=\Pi_\mathrm{sym}/\binom{N+j-1}{j}\), so \(E(K_+)_j≤(m)_j j!/N^j\,I\), and the same for K_-. Thus each fixed absolute moment of K_v averaged over v, then traced in the irrep restriction, is O_{B,j}(1) using \(|K_+-K_-|^j≤2^{j-1}(K_+^j+K_-^j)\) and the falling-factorial expansion. The exact covariance (7) gives second normalized trace Casimir C₂/[N(N+1)] on center-neutral reps, mean zero. The normalized central rank-one character multiplier thus has expansion \(1-\varphi² C₂/[2N(N+1)]+O_B(|\varphi|³)\), uniformly for all these linear degree irreps. A number of reflections of order s/φ² converges at this character level to the fixed microscopic heat multiplier. This observation alone does not control evaluation at a fixed matrix of signed high-dimensional character combinations in sup norm. It is not a proof of uniform Trotter approximation for the full weak-observable algebra. The rigorous pair theorem instead uses the compact complex gauge cutoff and its subsequent removal above.
