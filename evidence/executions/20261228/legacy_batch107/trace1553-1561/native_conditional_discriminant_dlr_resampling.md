# Conditional DLR route from the native discriminant and a bounded determinant-resampling test

**Registry:** BGS-TRACE-1555.

**Status: rigorous conditional bridge; no literal limit proved.** This note combines a recent external uniqueness theorem with an exact circular electrostatic calculation and bounded local tests. It does not claim that the actual fixed map satisfies either of the two new hypotheses below. It does not infer a DPP merely from unitarity, phase averaging, approximate pair statistics, or the one-step contraction. No priority is asserted.

## 1. Statement

Let \(\lambda_{j,N}=e^{2\pi i x_{j,N}/N}\) be any simple spectrum of \(N\) labels on the unfolded circle of circumference \(N\), periodically extend its point configuration \(X_N\), and let \(P_N\) be its uniform-origin law on locally finite counting measures on the line. Set
\[
D_N=N\log N-\log|\operatorname{Disc}\det(zI-U_N)|
     =N\log N-\sum_{i\ne j}\log|\lambda_{i,N}-\lambda_{j,N}|.
\]
For the native \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero boundary character, \(N=41^n\), simplicity is available from FM-008; nonnegativity of \(D_N\), and its relevance to the full canonical energy, are already in TRACE-795. The local candidate TRACE-1548 supplies an asymptotically equivalent normalized logarithmic exterior determinant. None supplies the bound \(D_N=O(N)\).

For a bounded interval \(I\) with rational endpoints and \(L>\sup_{x\in I}|x|\), define a **Gibbs resampling kernel** \(K_{I,L}\) on each configuration \(\xi\): retain its exterior and its inside count \(n=\xi(I)\), replace the inside \(n\) points by the unordered version of the density on \(I^n\) proportional to
\[
 \prod_{i<j}|y_i-y_j|^2
 \prod_{i=1}^{n}p_{\xi,I,L}(y_i),\qquad
 p_{\xi,I,L}(y)=\prod_{u\in \xi|_{[-L,L]\setminus I}} |y-u|^2 .
\]
All products count multiplicities. Empty products/zero-particle sectors have their usual meanings. Endpoint choices are immaterial for stationary laws of finite intensity. For \(\phi\ge0\), continuous with compact support, put \(F_\phi(\xi)=e^{-\langle\phi,\xi\rangle}\).

**Conditional theorem (all local orders as a weak law, independent of quasi-free assumptions).** Suppose along \(N\to\infty\)
\[
 \sup_N D_N/N<\infty,\qquad
 \lim_{L\to\infty}\limsup_{N\to\infty}
 \left|P_N(F_\phi-K_{I,L}F_\phi)\right|=0
 \tag{1}
\]
for every such \(I,\phi\). Then \(P_N\Rightarrow\mathrm{Sine}_2\), and the same discriminant cap gives \(V_N\to8/3\) by (14) below. The resampling test can equivalently be replaced, as a sufficient hypothesis under the same energy bound, by the **single-limit, exact finite circular determinant-resampling residual** (13) below. All observables are bounded; (1) is not prelimit total-variation convergence of conditional distributions. The conclusion means the full point-process law under the common uniform origin, not pointwise \(k\)-point densities. Upgrading to the all-factorial-moment TRACE-005 assertion without further tail control is not claimed.

The actual model-specific inputs in (1) remain open. This is a separate alternative to the already-registered Bourgade–Huang mixed-loop hierarchy, not an automatic consequence of its same-half-plane equations, of TRACE-005's conditional implication, or of any of the matrix-DPP class-conditional tests.

## 2. External theorem and matching conventions

Theodoros Assiotis, *Uniqueness for DLR equations of \(\mathsf{Sine}_\beta\)*, [arXiv:2609.06832v1](https://arxiv.org/abs/2609.06832v1), submitted **6 September 2026**, [primary PDF](https://arxiv.org/pdf/2609.06832v1), Theorem 1.1 and Definitions 2.2, 2.5–2.6. For every \(\beta>0\), a stationary law satisfying the canonical count-preserving beta-DLR equations and possessing finite process-level divergence-compatible renormalized electric energy is uniquely \(\mathrm{Sine}_\beta\). The energy condition is essential: Proposition 9.4 gives a stationary intensity-one counterexample without it. This is a preprint theorem, not a claim of independent external peer review.

Embedded in the plane, \(\gamma\) on the real line has divergence-compatible field \(E\in L_{\rm loc}^q(\mathbb R^2;\mathbb R^2)\), \(1<q<2\), satisfying
\[
 -\operatorname{div} E=2\pi(\gamma-\operatorname{Leb}_{\mathbb R\times\{0\}}).
\]
Set \(f_\eta(X)=(\log(\eta/|X|))_+\) and \(E_\eta=E-\sum_{x\in\gamma}\nabla f_\eta(\cdot-(x,0))\). Assiotis's normalized configuration energy is
\[
\widetilde W^{\rm div}(\gamma)=\inf_E\lim_{\eta\downarrow0}
 \left\{\limsup_{R\to\infty}\frac{1}{2R}\frac1{2\pi}
 \int_{[-R,R]\times\mathbb R}|E_\eta|^2+\log\eta\right\},
\quad W^{\rm div}(P)=\mathbb E_P\widetilde W^{\rm div}.
\tag{2}
\]
It is bounded below universally. This is exactly the Log1 case \(d=1,k=1,\gamma_{\rm weight}=0,s=0,m=1,c_{d,s}=2\pi\) of Leblé–Serfaty, *Large Deviation Principle for Empirical Fields of Log and Riesz Gases*, Invent. Math. 210 (2017), 645–757, [primary authors' PDF](https://courant.nyu.edu/~serfaty/LDPcorrection.pdf), §§2.6.4 and 2.7.1/3/4, equations (2.22)–(2.25), with the configuration normalization \(1/c_{d,s}\) in §2.7.3. Their cube length \(R\) rather than \(2R\) is just a variable change. Lemma 3.9 states lower semicontinuity and compactness of stationary point-process energy sublevels, and Lemma 3.2, equation (3.4), provides the quantitative number-discrepancy bound
\[
\mathbb E_P(\xi([a,a+r])-r)^2\le C(C+W^{\rm div}(P))r
\tag{3}
\]
for stationary finite-energy laws, with unit mean intensity. Only the bound (3) is needed here.

**Caution:** no equality identifying the divergence-compatible infimum in (2) with the explicit field is needed or asserted. In particular do not rely on a purported uniqueness of all divergence-compatible finite-energy fields: the gradient argument in the proof of LS Lemma 2.3 should not be read as excluding compact divergence-free perturbations. The upper bound below and the direct stationary limit argument in §4 avoid this issue.

## 3. Exact periodic electrostatic upper bound and uniform cutoff

Use the periodic cylinder potential
\[
G_N(x,y)=-\log\left|2\sin\left(\frac{\pi(x+iy)}N\right)\right|+\frac{\pi |y|}{N}.
\]
It is periodic in \(x\) of period \(N\), tends exponentially to zero as \(|y|\to\infty\), and has zero horizontal mean for every \(y\). Indeed for \(y\ne0\) the elementary sine factorization leaves the real part of \(\sum_{m\ge1}e^{-2\pi m|y|/N}e^{\pm 2\pi i mx/N}/m\); at \(y=0\) the mean is the integral of the integrable logarithmic sine function. In distributions on the cylinder,
\[
 -\Delta G_N=2\pi(\delta_{(0,0)}-N^{-1}\operatorname{Leb}_{\mathbb T_N\times\{0\}}).
\]
Let \(H_N=\sum_{j=1}^N G_N(x-x_j,y)\), \(E_N=\nabla H_N\); periodically lift to the full plane. Then \(E_N\) is divergence-compatible with \(X_N\), and near each simple charge
\[
 H_N(X)=-\log|X-(x_j,0)|+c_j+O_N(|X-(x_j,0)|),
\quad
 c_j=-\log(2\pi/N)-\sum_{k\ne j}\log|\lambda_j-\lambda_k|.
\]
Its remainder gradient is locally bounded (the \(|y|\) background term is Lipschitz). Define \(E_{N,\eta}=E_N-\sum_{x\in X_N}\nabla f_\eta(\cdot-(x,0))\), and
\[
 I_{N,\eta}=\frac1{2\pi}\int_{\mathbb T_N\times\mathbb R}|E_{N,\eta}|^2 .
\]
For each fixed \(N\) and sufficiently small \(\epsilon>0\), remove disjoint discs of radius \(\epsilon\) around all charges in one period. The periodic side-boundary fluxes cancel and the top/bottom fluxes vanish at infinity. Integrate \(H_N\Delta H_N\) by parts; each inner circle contributes \(2\pi(-\log\epsilon+c_j)+O_N(\epsilon|\log\epsilon|)\), and the background term tends to \(-2\pi\int_{\mathbb T_N}H_N(x,0)dx=0\). Inside the discs \(E_{N,\epsilon}\) has removed exactly the singular self-gradient, so its remaining squared energy is \(O_N(\epsilon^2)\). It follows that
\[
 \lim_{\epsilon\downarrow0}(I_{N,\epsilon}/N+\log\epsilon)
 = \frac1N\sum_j c_j
 = D_N/N-\log(2\pi).
\tag{4}
\]
The long horizontal average of any fixed truncated periodic field equals its one-period average. Translating by the common uniform origin preserves the value of the explicit field energy; hence
\[
 W^{\rm div}(P_N)\le D_N/N-\log(2\pi).
\tag{5}
\]
Equality of the infimum is unnecessary. Applying the published LS Lemma 3.9 to (5) yields
\(\displaystyle W^{\rm div}(P)\le\liminf D_N/N-\log(2\pi)\)
for any weak subsequential limit \(P\) (take the liminf along that subsequence). The direct proof below also verifies the limiting upper bound, using only the explicitly constructed gradient fields.

There is a useful **uniform** fixed-cutoff estimate, valid even when the smallest gap is much smaller than \(\eta\). Let \(0<\epsilon<\eta<1\), let \(\sigma_j^a\) be normalized uniform arc measure on the radius-\(a\) circle about charge \(j\), and set \(u=\sum_{x_j\in X_N}(f_\eta-f_\epsilon)(\cdot-(x_j,0))\ge0\) periodically. Then
\[
 E_{N,\epsilon}=E_{N,\eta}+\nabla u,\quad
 -\Delta u=2\pi\sum_j(\sigma_j^\epsilon-\sigma_j^\eta),\quad
 -\operatorname{div}E_{N,\eta}=2\pi\left(\sum_j\sigma_j^\eta-\operatorname{Leb}_{\rm line}\right).
\]
The sums in distribution identities are periodic. Integrate by parts over one cylinder period, with no flux at infinity since \(u\) is supported in \(|y|\le\eta\):
\[
 I_{N,\epsilon}-I_{N,\eta}
 =\sum_{j=1}^N\int u\,d\sigma_j^\epsilon+
   \sum_{j=1}^N\int u\,d\sigma_j^\eta-
   2\int_{\mathbb T_N}u(x,0)\,dx .
\]
All positive terms are nonnegative, the self term for \(\sigma_j^\epsilon\) is \(\log(\eta/\epsilon)\), and the last integral is at most \(2N\eta\), since \(\int_{\mathbb R} f_\eta(x,0)dx=2\eta\). Thus
\[
 I_{N,\epsilon}-I_{N,\eta}
 \ge N\log(\eta/\epsilon)-4N\eta .
\]
Taking \(\epsilon\downarrow0\) in (4) proves
\[
 I_{N,\eta}/N+\log\eta\le D_N/N-\log(2\pi)+4\eta .
\tag{6}
\]
No quantitative lower spectral gap is used.

## 4. Direct finite-energy limit for the explicit fields

For completeness the following direct argument is an alternative to importing point-process lower semicontinuity (LS Lemma 3.9). It also explains why the order of the cutoff limits is legitimate and why the conclusion is a process-energy bound.

Suppose \(P_N\Rightarrow P\) along a subsequence and \(D_N/N\) is bounded; pass further so it converges to the liminf on that subsequence. Randomly translate the pair of configuration and explicit field by the same uniform origin. From (6), the expectation of the squared \(L^2\) norm of \(E_{N,\eta_0}\) on each compact rectangle is uniformly bounded for one fixed \(\eta_0\in(0,1)\). Extract a joint limit of the configurations and this truncated field in local weak \(L^2\). One explicit compactness construction uses countably many dense smooth linear tests on all rational compact rectangles, tightness of finite-dimensional evaluation laws from the norm estimates, and diagonal extraction. Weak Hilbert balls are compact metrizable on each rectangle and have closed images in the evaluation topology. The uniform norm-tail bound ensures the limiting evaluations correspond almost surely to a local \(L^2\) field, consistently on overlapping rectangles. Hence this extraction does not assume strong local \(L^2\) compactness. Stationarity passes since a fixed spatial translation of any evaluation can be approximated by dense tests on a larger rectangle, uniformly on bounded weak balls.

For every fixed \(\eta\), recover \(E_\eta\) from \(E_{\eta_0}\) by adding the local convolution of the configuration with \(\nabla f_{\eta_0}-\nabla f_\eta\). This difference is bounded, compactly supported, and in \(L^2\); convergence of counting measures allows atom-by-atom matching on a larger rectangle with atom-free endpoints, including multiplicities. The corresponding translations of the kernel converge in \(L^2\) on compacts. Thus the recovered \(E_{N,\eta}\) converge locally weakly in \(L^2\) jointly with the configurations. Recover \(E=E_{\eta_0}+\sum\nabla f_{\eta_0}\) locally in \(L^q\), \(1<q<2\), using local atom matching and \(L^q\)-continuity of kernel translations. Passing the distributional divergence relation gives the required compatibility. Lower semicontinuity of the squared weak Hilbert norms, then increasing the vertical cutoff, yields for the limiting stationary field law
\[
 \mathbb E\frac1{2\pi}\int_{[0,1]\times\mathbb R}|E_\eta|^2+\log\eta
 \le C_*+4\eta,\qquad
 C_*=\liminf_N D_N/N-\log(2\pi).
\tag{7}
\]
This holds for each member of a countable dense family of cutoffs, hence by the continuity argument below all cutoffs.

The limit has finite local count second moments: test the divergence equation for \(E_{\eta_0}\) with a smooth compact nonnegative function equal to one on the radius-\(\eta_0\) circles of all charges in a given unit interval. The test yields count \(\le C+C\|E_{\eta_0}\|_{L^2(\text{larger rectangle})}\), by Cauchy–Schwarz. This also supplies finite local second moments for any block.

Let \(\mathcal I_1\) be the unit-translation invariant sigma-field of the joint stationary law. Birkhoff's theorem gives two-sided number density \(m=\mathbb E[n_0\mid\mathcal I_1]\), and a.s. per-length truncated-field energies \(A_\eta\) for each fixed rational cutoff:
\[
 A_\eta=\lim_{R\to\infty}\frac1{2R}\frac1{2\pi}
              \int_{[-R,R]\times\mathbb R}|E_\eta|^2.
\]
Extend to arbitrary real \(R\) by monotonic comparison of nonnegative integrals. The expectations of these averages equal the corresponding expected unit-strip energy. In fact \(m=1\) a.s. To see it, let \(h(y)=\mathbb E[\int_0^1 E_{\eta_0,y}(x,y)dx\mid\mathcal I_1]\) denote conditional averaged vertical field, which is an \(L^2(dy)\) function by (7). Test the divergence equation using a smooth horizontal cutoff \(\chi_R\), equal to one on \([-R,R]\), tapering on length-one boundary strips with bounded derivative, multiplied by a smooth compact vertical test. After division by \(2R\), the boundary derivative term tends to zero almost surely along \(R=2^k\) by the uniform finite expectation and Borel–Cantelli. Birkhoff gives the vertical averaged equation
\[
 -h'=2\pi(m\,\rho_{\eta_0}-\delta_0),
\]
where \(\rho_{\eta_0}\) is the vertical marginal of unit circle measure. In counting the charge-circle average, only finitely many unit bins near the two ends of the long interval may be partially included; the count second-moment bound controls their normalized contribution by the same argument. The equation holds first on a countable determining test family, then in distributions. Since \(h\) is constant on each of the tails \(|y|>\eta_0\), its \(L^2\) integrability forces those constants to vanish. Integrating the equation gives \(m=1\).

For rational \(0<\epsilon<\eta<1\), use \(u=\sum(f_\eta-f_\epsilon)\) as in §3, now with the cutoff \(\chi_R\). The same integration by parts on the whole plane gives the difference of the long averages, up to cutoff-derivative terms involving \(u\nabla u\) and \(uE_\eta\). Both have bounded expected integrals over unit-width boundary strips by local count second moments and Cauchy–Schwarz; their normalized values tend to zero along \(R=2^k\). The nonnegative self-circle terms on the interior charges and the bound \(\int \chi_R u(x,0)dx\le 2\eta\) times the count in the enlarged interval imply, using density \(m=1\),
\[
 A_\epsilon-A_\eta\ge\log(\eta/\epsilon)-4\eta . \tag{8}
\]
Counts at the edges are harmless by the same density or moment argument. Thus \(B_\eta=A_\eta+\log\eta\) is almost monotone as \(\eta\downarrow0\): \(B_\epsilon\ge B_\eta-4\eta\). In particular all \(B_\eta\) below a fixed cutoff share a deterministic finite lower bound from \(A_{\eta_0}\ge0\). The limit exists in the extended real sense along positive rationals. By Fatou and (7), its expectation is at most \(C_*\), so it is finite a.s.

To include all real cutoffs, fix any compact interval \([a,b]\subset(0,1)\). The single-charge difference \(\nabla f_\eta-\nabla f_{\eta'}\) for \(\eta,\eta'\in[a,b]\) is supported on the annulus between the two circles and has squared \(L^2\) norm at most \(C_{a,b}|\eta-\eta'|\). On a long strip, the squared norm of the sum of all these differences is at most the sum of the squared single-charge norms times the maximum count in each nearby unit-bin cluster, by Cauchy–Schwarz and finite support radius. Dividing by length gives a bound \(C_{a,b}|\eta-\eta'|\) times the long average of local count squares. This average is almost surely bounded by Birkhoff and finite count second moments. Consequently the square roots of the long field-energy averages are uniformly equicontinuous in \(\eta\in[a,b]\), allowing extension of their limits and (8) from rational to all real cutoffs. The chosen compatible field thus has finite expected renormalized energy at most \(C_*\). The infimum in (2) can only decrease the energy, proving
\[
 W^{\rm div}(P)\le \liminf_N D_N/N-\log(2\pi).
\tag{9}
\]
This argument gives even a.s. unit density of a candidate and the stated count second moments. The only required probability compactness is ordinary tightness/weak convergence on counting measures and the bounded weak-field evaluation compactness above.

## 5. Exact Hankel resampler, continuity and canonical DLR in the limit

For the line cutoff kernel, Andreief's/Vandermonde integral identity yields the exact bounded observable
\[
 K_{I,L}F_\phi(\xi)
 =
 e^{-\langle\phi,\xi|_{I^c}\rangle}
 \frac{\det\left[\int_I y^{a+b}p_{\xi,I,L}(y)e^{-\phi(y)}dy\right]_{a,b=0}^{n-1}}
      {\det\left[\int_I y^{a+b}p_{\xi,I,L}(y)dy\right]_{a,b=0}^{n-1}} .
\tag{10}
\]
This follows by expanding the two Vandermonde determinants, integrating termwise, and taking the ratio; the \(n!\) terms cancel. The denominator is positive (Gram determinant of linearly independent polynomials for a positive-a.e. weight on an interval of positive length). No ill-defined ratio occurs even when exterior points coincide: the weight still vanishes at only finitely many points. For \(n=0\) the ratio is one. The ratio is a conditional orthogonal-polynomial-ensemble Fredholm Laplace observable; the native prelimit is **not** asserted to be this ensemble.

For fixed \(I,L,\phi\), this function and \(F_\phi\) are continuous at configurations with no labels at the deterministic endpoints of \(I\) or \([-L,L]\): the count and exterior labels match locally under vague convergence on larger continuity intervals, the polynomial weight and moment integrals converge, the denominator is positive, and the exterior factor converges. Multiplicities pose no problem. Thus for any subsequential stationary weak limit of \(P_N\), each fixed-cutoff expectation in (1) converges to its expectation under \(P\) (stationarity with finite intensity excludes an atom at any deterministic endpoint). Uniform-origin laws are tight from their exactly unit mean intensity; all their limits are stationary.

It remains to pass the exterior cutoff. From (3) or finite-energy variance estimates,
\(\mathbb E_P|A(r)|\le C\sqrt r\) for \(r\ge1\) where \(A(r)=\xi((0,r])-\xi([-r,0))\). Consequently \(\int_1^\infty |A(r)|r^{-2}dr<\infty\) a.s. Also each centered one-sided count divided by \(r\) tends to zero a.s.: by (3), Chebyshev and Borel–Cantelli at \(r=k^2\) give convergence, and monotonicity of raw counts interpolates. Therefore \(A(r)/r\to0\). Stieltjes integration by parts shows convergence of the symmetric tail \(\sum_{1\le |u|\le L}1/u\), and \(\sum_{|u|>1}u^{-2}<\infty\) a.s. by intensity. For bounded \(y\), expansion
\(\log|1-y/u|=-y/u+O_I(u^{-2})\) for \(|u|>2\sup_I|y|\) proves uniform convergence of the exterior log-potential from large \(|u|\). There are only finitely many remaining exterior labels; from local finiteness and absence of deterministic boundary points they are separated from the closed interval. Hence the exterior weight, renormalized by the irrelevant outside product of \(|u|^2\) for distant labels, converges uniformly to a strictly positive finite continuous factor on the interval. This also ensures uniform convergence of exterior move-energy differences on the fixed-count fibre, as in Assiotis Definition 2.2. The same argument for bounded Borel subsets of a larger interval gives the required tail admissibility; finitely many nearby exterior factors may have zeros on the boundary of the set, but are positive a.e. on the resampling region, and the exterior large-\(u\) move-cost convergence stays uniform.

The limit \(K_{I,\infty}\) is therefore the canonical beta=2 resampling kernel with well-defined finite positive normalizer on each nonempty positive-length fibre (the null-region/empty case is trivial). Bounded convergence in (10), followed by (1), yields
\[
 P(F_\phi)=P(K_{I,\infty}F_\phi).
\]
Compactly supported continuous nonnegative Laplace functions determine counting-measure laws. Thus \(P=PK_{I,\infty}\). Resampling preserves the exterior and the inside count, and its kernel is measurable with respect to these variables. For every bounded measurable \(F\) and canonical conditioning event \(A\), invariance applied to \(\mathbf1_AF\) now gives \(P(\mathbf1_AF)=P(\mathbf1_AK_{I,\infty}F)\); this is precisely the canonical conditional law. The identity for rational intervals implies the identity for an arbitrary bounded Borel region \(\Lambda\): place it inside a rational interval \(I\), condition further on the intermediate point configuration in \(I\setminus\Lambda\) and the count in \(\Lambda\), and factor the finite conditional Vandermonde density on \(I\). The factors of interactions with the additional fixed labels are exactly the missing exterior factors for \(\Lambda\), and the count is preserved. Lebesgue-null \(\Lambda\) has zero count almost surely. The symmetric tail convergence already proved supplies the exterior admissibility and the kernels may be taken completed-measurable by ordinary disintegration. This gives Definition 2.2, not merely an unconditioned covariance identity.

Now apply Assiotis Theorem 1.1 at \(\beta=2\), using (9) or (5) and LS lower semicontinuity. Every subsequential weak limit is \(\mathrm{Sine}_2\), proving the claim by tightness.

## 6. Exact full finite circular determinant resampler of the native characteristic polynomial

There is a version with no artificial exterior cutoff in the prelimit. At origin \(s\) let
\[
 U_{N,s}=e^{-2\pi i s/N}U_N,\qquad
 P_{\rm out}(z)=
 \frac{\det(zI-U_{N,s})}{\prod_{x\in(\tau_sX_N)|_I}(z-e^{2\pi ix/N})}.
\]
Here \(I\subset(-N/2,N/2)\), and \(\tau_s\) translates by \(-s\). This is an exact polynomial of degree \(N-n\). The full-circle Gibbs resampler \(K_{I,N}^{\rm circ}\) replaces exactly \(n\) interior labels with density on \(I^n\) proportional to their circular squared Vandermonde times \(\prod_i|P_{\rm out}(e^{2\pi i y_i/N})|^2\). Exterior labels and count remain fixed; when interpreting the resampled local configuration on the line, periodize consistently. Andreief gives the exact native determinant observable with ratio
\[
 \frac{\det\left[
 \int_I e^{2\pi i(a-b)y/N}|P_{\rm out}(e^{2\pi i y/N})|^2
 e^{-\phi(y)}\,dy\right]_{a,b=0}^{n-1}}
 {\det\left[
 \int_I e^{2\pi i(a-b)y/N}|P_{\rm out}(e^{2\pi i y/N})|^2
 \,dy\right]_{a,b=0}^{n-1}} .
\tag{11}
\]
Multiply by the exterior Laplace factor as in (10). For sufficiently large \(N\), no noncentral periodic copy of the resampled \(I\) intersects the fixed support of \(\phi\). This is a genuine Gram determinant on a nondegenerate interval and its denominator is positive. Ordered/unordered normalization cancels. Equation (11) links the bounded residual to the actual secular determinant and the local spectral factor removed. It does not require independent primitive markers or a fictitious global eigenangle joint density.

Under \(D_N/N=O(1)\), this circular kernel and the cutoff line kernel agree asymptotically on bounded observables, in the iterated order \(N\to\infty\), then \(L\to\infty\). For clarity choose representatives \(u\in[-N/2,N/2)\) about the common origin, \(|y|\le R\) for \(y\in I\), and \(L>2R+1\). Ignore normalization constants independent of \(y\). The logarithmic contribution of each distant exterior label \(|u|>L\) is, by Taylor's formula uniformly for \(N\) large,
\[
 \log\frac{|2\sin(\pi(y-u)/N)|}{|2\sin(\pi u/N)|}
 =-y\,\frac\pi N\cot(\pi u/N)+O_R(u^{-2}).
\]
The second derivative bound holds also near the antipodal endpoints because \(|y|\le R\) and \(|u|\le N/2\). The expected sum of the absolute remainders is \(O_R(L^{-1})\) by unit intensity. For \(w_N(r)=(\pi/N)\cot(\pi r/N)\), \(w_N(N/2)=0\), \(0\le w_N(L)\le L^{-1}\), \(|w_N'(r)|\le C/r^2\). Stieltjes integration by parts with \(A_N(r)=\xi((0,r])-\xi([-r,0))\) and the uniform (3) from (5) gives
\[
 \mathbb E\left|\sum_{L<|u|\le N/2}\frac\pi N\cot(\pi u/N)\right|
 \le w_N(L)\mathbb E|A_N(L)|+\int_L^{N/2}|w_N'(r)|\mathbb E|A_N(r)|\,dr
 \le C L^{-1/2}.
\]
Hence the expected sup-norm of the normalized distant exterior log-potential is \(O_R(L^{-1/2})\), uniformly \(N>2L\).

For nearby exterior labels at fixed \(L\), the circular chord factor divided by \((2\pi/N)|y-u|\) is \(|\operatorname{sinc}((y-u)/N)|\), whose log is \(O_{L,R}(N^{-2})\) uniformly including its removable value at a coincident argument. The same argument applies to the interior Vandermonde factors. The random inside count \(n\) and nearby exterior count are tight for fixed \(L\) by exactly unit intensity. Thus the circular log-density and the truncated line log-density differ, up to constants independent of the interior coordinates, by a function whose sup-norm tends to zero in probability in the iterated limit. Indeed cut off \(n\) at a large fixed threshold before controlling the far tail by Markov, and for fixed \(L\) cut off the nearby count before comparing each chord factor. If unnormalized densities differ by a multiplicative factor between \(e^{-\delta}\) and \(e^\delta\), normalized densities differ by a factor between \(e^{-2\delta}\) and \(e^{2\delta}\), and their total variation is at most \(\min(1,e^{2\delta}-1)\) after ignoring Lebesgue-null collision loci. Boundedness gives
\[
 \lim_{L\to\infty}\limsup_{N\to\infty}
 \mathbb E_{P_N}\|K_{I,N}^{\rm circ}(\cdot,\xi)-K_{I,L}(\cdot,\xi)\|_{\rm TV}=0
\tag{12}
\]
on the interior resampling (or equivalently on any fixed local test region for large \(N\)). Use the same exterior in both kernels; if comparing whole periodic versus nonperiodic replacements, interpret (12) on the interior only, since remote periodic copies need not agree. This distinction does not affect a compact Laplace observable for large \(N\).

Consequently with the discriminant bound in (1), the following single-limit hypothesis suffices for the same conclusion:
\[
 \lim_{N\to\infty}
 \left|\frac1N\int_0^N
 [F_\phi(\tau_sX_N)-K_{I,N}^{\rm circ}F_\phi(\tau_sX_N)]\,ds\right|=0
 \quad\text{for all rational }I\text{ and compact }\phi\ge0.
\tag{13}
\]
It extends to all parts of the bounded Laplace law by the argument above and is a concrete determinantal ratio target in the literal spectral coordinates. Even when the deterministic spectrum is simple, the actual equality/estimate in (13) is unproved; the Gram determinant expression evaluates the **reference resampler**, not the native expectation.

## 7. Sharp finite obstruction to strong conditional transfer

At any fixed \(N\), the uniform-origin process lives on one compact translation orbit of a deterministic spectrum. Its entire exterior outside a bounded interval determines every inside label, by periodic replication. The actual canonical conditional law is thus a Dirac mass. Whenever the inside count is positive and the interval has positive length, the circular or line Gibbs resampler above is absolutely continuous on a positive-dimensional interior fibre and assigns mass zero to this Dirac configuration. They are mutually singular, with total variation one and conditional relative entropy infinite.

There is a similar obstruction even conditioning on a **finite fixed exterior window**, on the event that the exterior window has at least one label and the inside count is positive. A single observed exterior coordinate determines the uniform origin up to at most \(N\) possible circle shifts: the coordinate must be one of the \(N\) original labels minus the origin modulo \(N\). Thus the actual conditional interior law is supported on a finite set even in that coarse conditioning, singular against the continuous Gibbs law. This statement concerns exact observed coordinates; it does not apply to a quantized or weak topology of local observables.

It follows that a proof comparing literal finite conditional kernels in TV or relative entropy is not available from global random rotation, even if a genuine Sine limit happens to exist. The bounded integrated residual (1) or (13), with the specified order of limits, avoids this obstruction. No false finite randomization or replacement of the physical map has been used.

## 8. Prior scope and verification plan

- The already-registered Bourgade–Huang route (fixed_map_resolvent_frontier.md and supplement/fixed_map/resolvent-flow/loop_bridge.md; arXiv:2607.07617v2, Theorem 1.9) is a different sufficient hypothesis on the full mixed microscopic loop hierarchy. Same-half-plane tests vanish identically for any unitary spectrum and do not solve the mixed hierarchy.
- The repo's earlier noise-removal/free-energy programme invokes Erbar–Huesmann–Leblé unique minimization. A DLR uniqueness theorem is distinct from assuming free-energy minimization. At the inspected base, no references to Assiotis arXiv:2609.06832 or the alternate DLR uniqueness preprints were found. This is a scoped literature integration, not a claim of new priority for DLR characterization.
- TRACE-795 supplies the exact \(D_N\) definition and its canonical-band bound; the candidate TRACE-1548 links its normalized value to the static exterior. The electrostatic calculation (4) does not give a new native bound on \(D_N\). Neither bound nor resampling invariance follows from the trace gap/overlap controls.
- TRACE-005 requires full fixed-order factorial comparison, not merely weak laws. To infer that stronger conclusion from this DLR bridge one would still need appropriate uniform integrability of the actual higher local counts or an independent stronger tail theorem.

Independent verification before any registry/PR:
1. Check the cylinder Green sign, zero mean, distributional source and \(2\pi\) normalization; compute exact regularized value for the clock and simple nonuniform arrays by quadrature and Fourier integration.
2. Check cutoff identity including overlapping smearing discs and constants. Pure algebra tests for the radial \(\int f_\eta=2\eta\), finite determinant integral identity and Stieltjes tail normalization are amenable to Lean, but these alone do not formalize the limit or DLR theorem. Distinguish all external theorem imports and hypotheses.
3. Independent audit of fixed/iterated limits, compactness of joint weak field laws, the conditional invariant density argument, the long-cutoff boundary estimates, uniform logarithmic potential convergence, resampling continuity and restriction to arbitrary bounded Borel sets.
4. Adversarial finite singular-kernel examples, including clock and clustered spectra, plus an empirical CUE reference for the bounded residual at fixed cutoff. Reference CUE itself is compatible with the full circular conditional Gibbs kernel, but the deterministic realization conditioned on its realized spectrum and seen from one uniform origin is still singular prelimit.
5. Native next target is the actual discriminant quota \(D_N=O(N)\) and/or its transferred exterior determinant, followed by (13) for the actual unaveraged map; neither follows from this structural bridge.

## Discriminant cap upgrades weak convergence to the entire canonical energy

There is a positive entropy gain from the exact discriminant cap, independent of the DLR condition itself. For every fixed unfolded interval of length \(R\), with number of labels \(k\),
\[
 \sup_N\mathbb E_{P_N}[k^2\log(2+k)]<\infty\quad\text{if}\quad\sup_N D_N/N<\infty. \tag{14}
\]
To prove this, use TRACE-795's exact positive Bregman decomposition \(D_N=\sum_{j,l}B_{f_N}(x_{j,l}\mid l)\), where \(f_N(x)=-\log(2\sin(\pi x/N))\), \(x_{j,l}\) is the distance to the \(l\)-th next label. For a length-\(R\) interval containing \(k\) labels, take forward pairs within it of successive rank \(\lceil k/4\rceil\le l\le\lfloor k/2\rfloor\), at least \(c k^2\) pairs for large k. Their distances are at most \(R\), and \(l\le N/2\) so
\[
 B_{f_N}(x\mid l)\ge\log(2l/(\pi R))-1
\]
by \(\sin(\pi l/N)\ge 2l/N\), \(\sin(\pi x/N)\le\pi x/N\), and \((\pi l/N)\cot(\pi l/N)\le1\). Thus \(k^2\log(2+k)\le C_R+C\sum_{\rm pairs\ inside}B_{f_N}\), including smaller k via the constant. In the uniform-origin average each directed pair belongs to such intervals for a set of origins of length at most \(R\). Dividing by the period proves (14); the finitely many dimensions \(N\le2R\) cause no asymptotic difficulty.

In particular, conditional on weak convergence of the native origin laws to Sine-2 and the same discriminant cap, the local pair measures converge with no additional uniform integrability hypothesis. Let \(\nu_N=N^{-1}\sum_j\sum_y\delta_{y-x_j}\) (the second sum over the periodic spectrum, including self). A compactly supported continuous test of this measure is the origin expectation of a bounded-distance pair sum anchored by a compact nonnegative test of integral one. Its absolute value is bounded by a constant times a compact local count squared, uniformly integrable by (14). This gives vague convergence to \(\delta_0+[1-\operatorname{sinc}^2(\pi u)]du\), with \(\operatorname{sinc}(\pi u)=\sin(\pi u)/(\pi u)\). Uniform mass bounds in every unit bin of \(\nu_N\) follow by anchoring a point in \([0,1]\), which requires its partner in a translated interval of length at most 2, and applying Cauchy--Schwarz to the two count second moments. Thus the tail of the canonical kernel \(\operatorname{Re}\widehat w(u)=O((1+u^2)^{-1})\) is uniformly summable. Using the exact periodization in TRACE-795,
\[
 V_N=\int \operatorname{Re}\widehat w(u)d\nu_N(u)
 \longrightarrow \int w(t)dt+w(0)-\int w(t)(1-|t|)_+dt=8/3 .
\]
This upgrades the conditional DLR conclusion to convergence of the full unmarked canonical statistic, but not of every higher factorial moment. The literal discriminant cap and resampling residual in (1) are both still open.
