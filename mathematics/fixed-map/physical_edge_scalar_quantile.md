# First scalar distributional correction: an actual displaced median and a sharp Gaussian error

**BGS-TRACE-409 (scoped).**

Fix \(\tau=10^{-80}\), an odd dimension \(N\to\infty\), and the logarithmic observation clock \(T=\lfloor c\log N\rfloor\) in [the joint operator theorem](physical_edge_joint_law.md). Let \(B_{\ell,N}\) be any **fixed nonzero real Hermitian pencil** of the two centered normalized edge sums. This is the actual single Hermitian matrix, not a Floquet phase and not a simultaneous sharp measurement of two matrices. Write \(h_\ell=\ell_1h_1+\ell_2h_2\) for its genuine classical area source, \(v_\ell=\ell^{\mathsf T}\Sigma\ell>0\), and \(k_\ell\) for its third pressure derivative in that one pencil. For \(F_{\ell,N}(x)=N^{-1}\#\{\lambda(B_{\ell,N})\le x\sqrt{v_\ell T}\}\), the standard normal cdf \(\mathsf G\) and density \(\varphi\), one has
\[
  \sup_{x\in\mathbb R}
  \left|F_{\ell,N}(x)-\mathsf G(x)
   -\frac{k_\ell}{6v_\ell^{3/2}\sqrt T}(1-x^2)\varphi(x)\right|
           =o_{\tau,\ell}(T^{-1/2}).                                      \tag{1}
\]
This is a **first-order univariate cdf** expansion. It uses no asserted high-frequency bound beyond compact annuli. It makes no claim of a joint/multivariate Edgeworth law, a density expansion, a phase-conditioned Edgeworth law, shrinking bins, a second-order quantile expansion, or eigenphase statistics.

Here is the classical input precisely. [Fernando–Pène, *Communications in Mathematical Physics* 389 (2022), 273–347](https://doi.org/10.1007/s00220-021-04255-z) prove the first-order Edgeworth expansion for centered generic real Lipschitz observables on an **invertible** irreducible aperiodic finite-type shift with a Hölder Gibbs probability. In the [authors' arXiv:2008.08726v1, printed p. 41](https://arxiv.org/pdf/2008.08726v1#page=41), use **Definition 5.1 and the first assertion of Theorem 5.3** with initial density one, not the stronger second assertion conditional on strong nonintegrability. Their [Corollary 1.7 on pp. 6–7](https://arxiv.org/pdf/2008.08726v1#page=6) and [proof on pp. 22–23](https://arxiv.org/pdf/2008.08726v1#page=22) require small frequencies and fixed compact annuli at this order: the Esseen cutoff is \(A\sqrt T\) in standardized frequency, first \(T\to\infty\) for fixed \(A\), then \(A\to\infty\). No estimate uniform in an expanding *unstandardized* frequency band is inferred from this.

All these hypotheses are checked for this deterministic source. Use the physical Markov coding of [the local-limit note, §2](physical_edge_local_limit_and_skew.md); the projected Gibbs state **is physical invariant area**. The geometric potential and both observable coordinates are Hölder; for some common symbolic exponential metric they are Lipschitz. The source is centered by its actual area mean, so \(\int S_T h_\ell=0\) **exactly for every \(T\)**. A nontrivial solution to the authors' genericity equation at nonzero frequency would in particular supply the coded periodic phase obstruction excluded in that note, even allowing a constant rotation. At zero frequency invariance means the continuous transfer is constant by mixing. The two-sided theorem treats the endpoint coboundary; boundedness alone would not have justified discarding it at this order. The variance and third pressure derivative are the genuine asymptotic cumulants, since \(\operatorname{cum}_2(S_T h_\ell)=Tv_\ell+O(1)\) and \(\operatorname{cum}_3(S_T h_\ell)=Tk_\ell+O(1)\); the proof for arbitrary fixed Hölder factors is given in [the cumulant hierarchy](physical_edge_cumulant_hierarchy.md).

For clarity on normalization, the only cubic term in the first standardized characteristic correction is \(k_\ell(iu)^3/(6v_\ell^{3/2})\), from the simple leading log-transfer branch. A potential linear endpoint term from the first derivative of the characteristic multiplier vanishes: at frequency zero the exact characteristic function has derivative \(i\int S_T h_\ell=0\), and the leading branch has derivative zero as well. This is the first-order polynomial prescription of Fernando–Pène, §§2–3. The Gaussian cubic Hermite density correction has antiderivative \((1-x^2)\varphi(x)\). A bounded finite-\(T\) intercept in the variance influences only order \(T^{-1}\), not (1).

The [power-accurate unscaled spectral \(W_2\) comparison](physical_edge_operator_thermodynamics.md) for a fixed pencil couples the quantum sum to \(S_T h_\ell\) with root-mean-square error \(O_\tau(N^{-\eta})\). Take an unscaled mismatch threshold \(N^{-\eta/2}\): the bad mass is \(O_\tau(N^{-\eta})=o(T^{-1/2})\). On the good event the standardized threshold moves by at most \(N^{-\eta/2}/\sqrt{v_\ell T}=o(T^{-1/2})\). The smooth approximant on the right of (1) has uniformly bounded derivative, so the two classical cdf bounds prove (1) for the actual empirical operator spectrum, uniformly in \(x\). Moreover \(|\operatorname{tr}_N B_{\ell,N}|\le O_\tau(N^{-\eta})\) by this coupling and exact area centering. Subtracting the *operator's own trace times the identity* makes only an \(o(1)\) unscaled shift and leaves (1) and the following constants unchanged.

## The optimal Kolmogorov coefficient and the bulk quantiles

Because \(\max_x|(1-x^2)\varphi(x)|=\varphi(0)\), (1) gives the limit, not just a Berry–Esseen upper bound:
\[
 \lim_{N\to\infty}\sqrt T\,\|F_{\ell,N}-\mathsf G\|_\infty
      =\frac{|k_\ell|}{6v_\ell^{3/2}\sqrt{2\pi}}.                          \tag{2}
\]
Indeed the other stationary points \(\pm\sqrt3\) have smaller absolute value. For the sine direction \(\ell=(0,1)\), \(k_\ell=\kappa_3(\tau)>0\) is [certified, not assumed](physical_edge_cumulant_hierarchy.md). At zero threshold the **signed** limit \(\sqrt T(F_{\ell,N}(0)-1/2)\) equals this same strictly positive constant, between
\[
     0.000001445607209578686717780193
       \quad\text{and}\quad
     0.000001445607209578686717780194 .
\]
In particular eventually more than half of the eigenvalues of the centered sine observation are below zero. The same coefficient holds with a strict rather than a weak cutoff because the largest jump of a cdf uniformly \(o(T^{-1/2})\)-close to the continuous approximant in (1) is \(o(T^{-1/2})\). No effective threshold dimension for “eventually” is claimed.

Let \(q\in[\epsilon,1-\epsilon]\), \(0<\epsilon<1/2\), \(z_q=\mathsf G^{-1}(q)\), and let \(\lambda_{(\lceil qN\rceil)}\) be the ascending eigenvalue of the actual unscaled pencil, including multiplicity. For each fixed pencil,
\[
 \lambda_{(\lceil qN\rceil)}
       =\sqrt{v_\ell T}\,z_q+
          \frac{k_\ell}{6v_\ell}(z_q^2-1)+o_{\tau,\ell,\epsilon}(1)          \tag{3}
\]
**uniformly over this entire compact range of \(q\)**. Substitute the proposed center plus or minus any fixed positive unscaled displacement in (1): the leading sign changes at scale \(T^{-1/2}\) with coefficient bounded away from zero because \(\min_{q}\varphi(z_q)>0\). The sign test sandwiches the generalized inverse, including atoms and integer ranks; then send the displacement to zero.

For every odd \(N\), this identifies the actual central **ordered eigenvalue** in the sine pencil. Its unscaled limit is strictly negative:
\[
 \lambda_{((N+1)/2)}(B_{2,N})\longrightarrow-\frac{\kappa_3(\tau)}{6v_2}
 \ \in\
 (-0.000050883079274372084091412875,\;
  -0.000050883079274372084091412874).
\]
Here \(v_2=\Sigma_{22}\). The bare coefficient is precisely \(-258869\pi/15982935000\); the displayed enclosure is for the *actual* coupling via the analytic margins, not an equality of bare and nonlinear values.

Finally \(k_\ell\) is a real homogeneous cubic in the two pencil coefficients, and is not the zero polynomial because its value in the sine direction is positive. Its zero directions in the real projective line form a nonempty set of at most three points (odd homogeneous degree gives at least one). In those exceptional fixed pencils (1) improves to \(o(T^{-1/2})\) Gaussian cdf error; along every other fixed pencil the \(T^{-1/2}\) rate is sharp with (2). This counting argument neither identifies the particular exceptional directions nor proves a second-order expansion there.
