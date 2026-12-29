# Universal conditional Jacobi law and expanding empty halo for overcrowded bandlimited determinantal processes

**Registry:** BGS-TRACE-1885. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**General theorem; necessary native consequence only under the full weak-law hypothesis.** The reference assumptions below are not asserted for the literal deterministic map. No claim is made that the native overcrowding geometry has been estimated or that these asymptotics resolve BGS. This strengthens the fixed-partition count-profile result by identifying the entire high-count conditional law, its relative probability constant, and the absence of all additional points in an expanding linear halo. All interval coordinates are unfolded, with Fourier convention \(e^{2\pi ixu}\).

Let \(Q_\sigma\) be the stationary determinantal process on \(\mathbb R\) with convolution kernel
\[
 K(x,z)=\int e^{2\pi i(x-z)u}\,\sigma(u)\,du,\qquad
 0\le \sigma\le1,\quad \nu=\int\sigma(u)\,du>0 ,
\]
where the measurable symbol is supported, after translation in frequency, in \([-S,S]\) for a fixed \(S>0\). No interval on which \(\sigma\) is bounded below is required; translation in frequency is only a harmless kernel gauge. Let \(I=[0,b]\) with \(0<b\le b_0\) (fixed \(b_0<\infty\)); \(b\) may tend to zero arbitrarily as \(k\to\infty\). All endpoints have zero point mass. Write \(G_k=\prod_{j=1}^{k-1}j!\), \(\Delta(x)=\prod_{i<j}(x_j-x_i)\), \(v(x)=k^{-1}\sum_j(x_j-\bar x)^2\), and
\[
 Z_{\sigma,k}=\int_{\mathbb R^k}\Delta(y)^2\prod_j\sigma(y_j)\,dy>0,\qquad
 Z_{b,k}=\int_{[0,b]^k}\Delta(x)^2\,dx>0 .
\]
Let \(Y^{(k)}\) have joint *labeled* density \(Z_{\sigma,k}^{-1}\Delta(y)^2\prod\sigma(y_j)\); let \(\mathcal J_{b,k}\) have labeled density \(Z_{b,k}^{-1}\Delta(x)^2\) on \(I^k\). The latter is the flat-weight Jacobi unitary ensemble on \(I\). Ordered or randomly labeled coordinates give equivalent TV statements.

## 1. Statements

Uniformly over \(0<b\le b_0\) as \(k\to\infty\):

(i) The conditional law of the \(k\) points in \(I\), given *exactly* \(k\) points in \(I\), converges in TV to \(\mathcal J_{b,k}\). This holds for every fixed compactly supported symbol \(\sigma\) as above, including very irregular spectral supports.

(ii) The exact count probability has the following **relative** asymptotic, also valid for arbitrarily shrinking positive \(b\):
\[
 \Pr_\sigma(C_I=k)\ =\ (1+o_{\sigma,b_0}(1))
 \frac{(2\pi)^{k(k-1)} Z_{b,k}Z_{\sigma,k}}{(k!)^2G_k^2}
 \mathbb E_{\sigma,k}\exp[-(\pi^2 b^2/2)v(Y^{(k)})]. \tag{1}
\]
The expectation in (1) is uniformly bounded away from zero. The same asymptotic holds for \(\Pr_\sigma(C_I\ge k)\).

For Sine₂, \(\sigma=1_{[-1/2,1/2]}\), this becomes the explicit product including its multiplicative constant:
\[
 \boxed{
 \Pr_{\rm Sine_2}(C_{[0,b]}=k)
 \sim e^{-\pi^2 b^2/16}
 \frac{(2\pi)^{k(k-1)} b^{k^2}}{G_k^2}
 \prod_{j=0}^{k-1}\frac{1}{(2j+1)^2\binom{2j}{j}^{4}} .} \tag{2}
\]
Uniformity for \(0<b\le b_0\) is as in (1); the product for \(\Pr(C_I\ge k)\) is identical asymptotically. The established Holcomb–Valkó overcrowding result gives the leading logarithmic scale at general beta; (2) is a self-contained determinant proof in the beta-two case. The present paper does not assert global literature priority or absence of known special-function formulae for the scalar probability.

(iii) For any fixed \(0<\kappa<1/(2\pi e S)\), conditional on \(C_I=k\), the probability of *any additional point* in \([-\kappa k,b+\kappa k]\setminus I\) is \(O_{\sigma,b_0,\kappa}(k r^{2k})\) for any fixed \(r\in(2\pi e S\kappa,1)\). Also, the factorial \(k\)-point density and the exact-window Janossy density satisfy a uniform relative estimate at **all distinct** \(x\in I^k\):
\[
 1-\frac{\nu b(2\pi S b)^{2k}}{(k!)^2}
 \le \frac{j_{I,k}(x)}{\rho_k(x)}\le1. \tag{3}
\]
The lower halo length is explicit, not claimed optimal. In the sine case \(\kappa<1/(\pi e)\).

## 2. Interpolation gives the Palm halo and the Janossy ratio

On frequency space \(L^2(\sigma(u)\,du)\) put \(v_x(u)=e^{-2\pi ixu}\). Let \(P_x\) denote the orthogonal projection onto the span of \(v_{x_1},\ldots,v_{x_k}\). Distinct real sites give a strictly positive Gram determinant: a nonzero exponential polynomial is analytic with a discrete real zero set, whereas \(\sigma>0\) on a set of positive measure. By the Schur-complement determinant identity,
\[
 \frac{\rho_{k+1}(x,z)}{\rho_k(x)}
   = \|(1-P_x)v_z\|_{L^2(\sigma)}^2 . \tag{4}
\]
No unproved assumption on a probabilistic conditioning of the native spectrum is used. Interpolate the function \(t\mapsto e^{-2\pi i t u}\) at the \(k\) distinct real \(x_i\) by its real-node Lagrange polynomial. Its value at \(z\) lies in the span of the \(v_{x_i}\) as a frequency-space vector (coefficients depend on the sites and z, not on u). The divided-difference remainder at real \(z\) is the order-k divided difference at the \(k+1\) nodes, times \(\prod_i(z-x_i)\). The Hermite–Genocchi integral formula for divided differences is obtained by iterating the fundamental theorem of calculus over the simplex (equivalently induct via the usual difference recursion); the normalized simplex form is the expectation of \(f^{(k)}\) at a convex combination of those real nodes, divided by \(k!\). It applies componentwise to real and imaginary parts, and by continuity at coincident nodes. For fixed real \(u\), \(|f^{(k)}(t)|=(2\pi|u|)^k\) on that real convex hull. Therefore
\[
 \|(1-P_x)v_z\|^2
 \le \nu\,\frac{(2\pi S)^{2k}}{(k!)^2}\prod_{i=1}^k|z-x_i|^2. \tag{5}
\]
If \(z\) is a selected site, both sides vanish; (5) remains valid.

For rigor this Gram calculation alone supplies all necessary conditional counting estimates. The remaining Schur-complement kernel \(K_x^{!}(z,z')=\langle(1-P_x)v_{z'},(1-P_x)v_z\rangle\) is obtained from the positive-contraction DPP kernel by subtracting a finite positive operator; \(0\le K_x^{!}\le K\le I\), and it is locally trace class. Its higher determinants are exactly \(\rho_{k+\ell}(x,z)/\rho_k(x)\). Hence the Janossy inclusion-exclusion formula (or the reduced-Palm DPP void identity) gives \(j_{I,k}(x)=\rho_k(x)\det(1-(K_x^{!})_I)\). A finite trace-class positive contraction has probability of no points between \(1-\operatorname{Tr}\) and 1, by the elementary product of \(1-\lambda_j\). With \(z\in I\) every \(|z-x_i|\le b\), and (5) gives (3). This error tends to zero factorially, uniformly even when the prescribed points nearly coincide.

For \(J=[-\kappa k,b+\kappa k]\), the same trace bound before subtracting any other points is
\[
 \int_{J\setminus I} K_x^{!}(z,z)\,dz
 \le \nu(2\kappa k+b_0)
       \left[\frac{(2\pi S)(\kappa k+b_0)}{(k!)^{1/k}}\right]^{2k}
 =O_{\sigma,b_0,\kappa,r}(k r^{2k})
\]
by \(k!\ge(k/e)^k\) and fixed \(r>2\pi e S\kappa\). An occurrence of \(C_I=k\) with at least one other point in \(J\setminus I\) is bounded in expectation by \(\binom{C_I}{k}C_{J\setminus I}\). Its expectation is \(1/k!\) times the integral of \(\rho_{k+1}(x,z)\) on \(I^k\times(J\setminus I)\). Divide by \(\Pr(C_I=k)=(1/k!)\int_{I^k}j_{I,k}\), use the uniform (3) and (4)-(5), to prove (iii). The same division, without the extra count, gives
\[
 \Pr(C_I=k)\ge(1-o(1))\mathbb E\binom{C_I}{k}\ge(1-o(1))\Pr(C_I\ge k),
\]
uniformly in b. These arguments avoid exchanging limits in conditioned point probabilities.

## 3. Uniform characteristic asymptotic of one unscaled unitary orbital trace

For any two real arrays \(x,y\) of length \(k\) in fixed bounded ranges, uniformly over both arrays,
\[
 \left|\mathbb E_{U(k)}e^{2\pi i\operatorname{Tr}(XUYU^*)}\right|^2
 =e^{-4\pi^2 v(x)v(y)}+o(1),             \tag{6}
\]
where \(X,Y\) are their diagonal matrices and Haar measure is normalized. Here the trace is *not scaled by k or by its square root*. We include the proof and no large-deviation/HCIZ asymptotic is presumed.

Subtract scalar means: the residual phase is deterministic of modulus one. For the centered matrices \(A,B\), exact complex unitary integration (Collins–Śniady, [arXiv:math-ph/0402073v1](https://arxiv.org/pdf/math-ph/0402073v1), §2, equation (11), Corollary 2.4) gives, for fixed integer \(r\) and all \(k\ge r\), the r-th moment of \(\operatorname{Tr}(AUBU^*)\) as
\[
 \sum_{\pi,\tau\in S_r}
      \operatorname{Tr}_\pi(A)\operatorname{Tr}_\tau(B)
                  \mathrm{Wg}_k(\tau\pi^{-1}),
 \qquad
 \operatorname{Tr}_\pi(A)=\prod_{c\in{\rm cycles}(\pi)}\operatorname{Tr}(A^{|c|}).
\]
The Weingarten matrix is the inverse of the finite Gram \(G_{\pi\tau}=k^{\#\mathrm{cycles}(\pi^{-1}\tau)}\) (same paper, Proposition 2.3 and §2.3). After dividing by \(k^r\) it has identity diagonal and all off-diagonal entries \(O_r(k^{-1})\), hence \(\mathrm{Wg}_k(\tau\pi^{-1})=k^{-r}(1_{\pi=\tau}+O_r(k^{-1}))\) by the finite-size inverse expansion. If \(\pi\) or \(\tau\) has any one-cycle the term vanishes by centering. Otherwise their cycle counts are at most \(\lfloor r/2\rfloor\) and their trace products are bounded by \(O_{r,b_0,S}(k^{\lfloor r/2\rfloor})\). Thus odd moments tend uniformly to zero. For even r, only \(\pi=\tau\) a fixed-point-free pairing reaches order one, and their sum is
\[
 (r-1)!!\, [v(x)v(y)]^{r/2}+O_{r,b_0,S}(k^{-1});
\]
every other term vanishes at least at order \(1/k\). All error constants here concern fixed r, not a series at growing r. For arbitrary sequences of arrays pass to a subsequence on which the bounded variances converge. All centered real moments converge to those of the corresponding Gaussian, including the zero-variance degenerate case; the elementary moment method (tightness by the second moment, higher even moments ensure uniform integrability of each lower moment, Gaussian moment determinacy via its exponential moment) gives convergence in distribution and hence of the bounded characteristic function. Compactness of the two variances gives uniformity by contradiction. This proves (6); there is no implicit uniform-in-r estimate or analytic summation of its error.

## 4. Gram reduction, spatial concentration and the full conditional law

The continuous Gram determinant identity follows by expanding the two determinants and permuting the frequency variables:
\[
 \rho_k(x)=\frac{1}{k!}\int|\det[e^{2\pi ix_i y_j}]|^2
                                 \prod_j\sigma(y_j)\,dy .
\]
The normalized HCIZ formula of McSwiggen, [arXiv:1806.11155v2, (1.3)](https://arxiv.org/pdf/1806.11155v2#page=2), analytically continued in the scalar multiplying X, gives
\[
 \rho_k(x)= C_{\sigma,k}\Delta(x)^2 F_k(x),\quad
 C_{\sigma,k}=\frac{(2\pi)^{k(k-1)}Z_{\sigma,k}}{k!G_k^2},\quad
 F_k(x)=\mathbb E_{\sigma,k}\left|\mathbb E_U e^{2\pi i\operatorname{Tr}(XUYU^*)}\right|^2 .
\]
The frequency ensemble is well-defined because \(\sigma>0\) on a set of positive measure, Vandermonde zeros are only coincidences of distinct coordinates, and the measure is finite with bounded support. From (6),
\[
 \sup_{x\in I^k}\left|F_k(x)-\mathbb E_{\sigma,k}e^{-4\pi^2v(x)v(Y^{(k)})}\right|\to0 .
 \tag{7}
\]
The expectations on the right are bounded below by \(e^{-4\pi^2b_0^2(2S)^2}>0\). This imports no assumption that the auxiliary frequency ensemble has a limit or a regular density; rough symbols and disconnected bands are allowed.

Under \(\mathcal J_{b,k}\), the rescaled points \(x_i/b\) have exactly the flat-weight \([0,1]\) Jacobi law. Their empirical variance tends in \(L^1\) and probability to \(1/8\). Here is an elementary verification. The squared-Vandermonde joint density is the finite orthogonal-polynomial projection DPP of the first k orthonormal Legendre polynomials (expand the determinant, integrate successively). On [-1,1], multiplication by t has the three-term orthonormal recurrence with zero diagonal and coefficients \(a_j=j/\sqrt{4j^2-1}\), \(a_0=0\). The recurrence follows from parity, orthogonality and comparison of leading coefficients; the normalization comes from the Rodrigues formula and integration by parts. The normalized expected empirical mean of t is zero, and that of \(t^2\) equals \(k^{-1}\sum_{j=0}^{k-1}(a_j^2+a_{j+1}^2)\to1/2\). For any bounded real f, the variance of its empirical mean is at most \(\|f\|_\infty^2/k\) by the projection DPP variance formula (the first trace is at most \(k\|f\|_\infty^2\) and the subtracted second trace is nonnegative). Thus rescale to [0,1] and center to obtain \(1/8\). This also gives \(v(x)-b^2/8\to0\) in \(L^1\), uniformly for \(0<b\le b_0\). For the sine frequency ensemble the identical argument gives \(v(Y^{(k)})\to1/8\) in \(L^1\).

Write \(c_{\sigma,k}(b)=\mathbb E_{\sigma,k} e^{-(\pi^2b^2/2)v(Y^{(k)})}\). The exponential as a function of \(v(x)\ge0\) has Lipschitz bound at most \(4\pi^2(2S)^2\), uniformly. By (7) and the variance calculation,
\[
 \mathbb E_{\mathcal J_{b,k}}|F_k(X)-c_{\sigma,k}(b)|\to0
\]
uniformly in b, with \(c_{\sigma,k}(b)\) uniformly bounded away from zero. Multiplying by the Janossy factor \(j_{I,k}(x)/\rho_k(x)\) from (3) does not change this convergence. The conditional labeled law given \(C_I=k\) has density proportional to \(\Delta(x)^2F_k(x)j/\rho\); its density relative to \(\mathcal J_{b,k}\), normalized to mean one, therefore tends to one in \(L^1\). This proves (i). Integrating with the exact factor \(1/k!\) proves (1).

For explicit (2), \(Z_{b,k}=k!b^{k^2}\prod_{j=0}^{k-1}h_j\), \(h_j=[(2j+1)\binom{2j}{j}^2]^{-1}\): transform the Vandermonde into the determinant of monic shifted Legendre polynomials on [0,1], whose squared norms are \(h_j\) from Rodrigues or the elementary beta integral; orthogonality then integrates the squared determinant to \(k!\prod h_j\), and scaling gives \(b^{k^2}\). In the sine frequency ensemble \(Z_{\sigma,k}=Z_{1,k}\) by translation. The concentration \(v(Y^{(k)})\to1/8\) and bounded b make \(c_{\sigma,k}(b)\sim e^{-\pi^2b^2/16}\), uniformly. Substitution proves the exact prefactor, including its sign and denominator.

## 5. Native necessary consequence and boundary

Suppose, **only for this paragraph**, the deterministic literal pinned common-origin processes of the fixed map converge weakly to unit-intensity Sine₂ along the desired all-odd sequence (or its \(41^n\) subtower). Fix b>0 and any \(0<\kappa<1/(\pi e)\). For each fixed k the count-event probability \(p_k=\Pr_{\rm Sine_2}(C_I=k)\) is strictly positive: the Gram determinant is positive at distinct sites and the bounded-window compression of the Sine₂ kernel has norm strictly below one (a compactly supported function cannot also be bandlimited). The reduced-Palm compression is bounded by it, so its Fredholm void determinant is positive. The count events on I and on the fixed halo for that k are continuity events under Sine₂ (no deterministic endpoint atoms), hence their probabilities and conditional ratios converge as \(N\to\infty\). Thus for every such \(\kappa\) and \(r\in(\pi e\kappa,1)\),
\[
 \lim_{N\to\infty}
 P_N\{ C_{[-\kappa k,b+\kappa k]\setminus I}>0\mid C_I=k\}
   = O_{b,\kappa,r}(k r^{2k})\quad(k\to\infty). \tag{8}
\]
This is a nontrivial necessary **overcrowded-block isolation law**, not an implication from the existing second-order canonical scalar. In addition, the conditional empirical variance of points in I divided by \(b^2\) must concentrate at \(1/8\) in the iterated order \(N\to\infty\) for fixed k and then \(k\to\infty\). This follows by conditioning the weak limit on the count event and applying (i) and the elementary Jacobi variance calculation. Statements about arbitrary bounded continuous functionals of the labeled k-point positions have the same iterated-limit interpretation. A positive conditional fraction of additional points in that linear halo, or of a macroscopic variance discrepancy, for arbitrarily large fixed k could disprove the actual weak target without requiring native pair uniform integrability. Notably the native conditional law itself is a low-dimensional common-translation mixture, so **no TV convergence of continuous native k-point locations is claimed or possible in general**. No simultaneous moving-k conclusion follows from weak convergence. No failure of (8) was proved here.

External inputs: the Fredholm/Janossy generating function (Soshnikov arXiv:math/0002099v4 §1 Thm 2/(1.28), (1.36), (1.38)); the normalized HCIZ identity (McSwiggen above); and the fixed-order unitary Weingarten integral formula (Collins–Śniady above). The remaining arguments, particularly the interpolation halo, moment-pairing CLT, relative asymptotic, and TV conditional limit, are supplied explicitly. Holcomb–Valkó arXiv:1506.07117 is context for the logarithmic overcrowding scale only. No known theorem proving native BGS, changing the physical coupling, or adding a spectral random origin is invoked.
