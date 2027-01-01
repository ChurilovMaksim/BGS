# The exact subcritical pressure transition for a common-angle Gaussian spectral experiment

**A common scalar angle, not independent mode rotations.** Fix independent standard circular complex Gaussians $G_j$ (variance one) on one product probability space $P$, and deterministic complex coefficients $b_j$. Observe $G_j+b_j e^{-ij\Theta}$, where one uniform angle $\Theta$ is used for every $j$. Write $Q_b$ for the observation law (finite blocks or the full product) and
$$
 L_{b,n}(w)=\int_0^{2\pi}\exp\left(2\Re\sum_{j=1}^n\bar b_j w_j e^{ij\theta}-\sum_{j=1}^n|b_j|^2\right)\frac{d\theta}{2\pi}.
$$
It is the exact finite-block likelihood, is invariant under a common output angle, and $L_{b,n}$ is a positive mean-one martingale under $P$.

**Uniform theorem.** For $0<C<1$, over the entire coefficient box $|b_j|\le C/\sqrt j$ and all finite or infinite sets of retained indices, the densities exist in $L^1(P)$. Their tails are uniformly negligible:
$$
 \sup_{|b_j|\le C/\sqrt j}\|L_b-L_{b,\le k}\|_1\longrightarrow 0.\tag{1}
$$
In particular pointwise coefficient convergence in this box implies convergence in TV of the *whole* observation law, even when the ordinary unrotated Cameron--Martin sum ($\sum |b_j|^2$) diverges. If $b_j=0$ for $j<k$, the TV distance from $P$ tends to zero **uniformly** over the hidden high-frequency band, with no restriction on its length or phases. For every fixed finite collection of coordinates the box may instead have arbitrary finite radii. More generally one may use any fixed first finitely many likelihood factors and the strict asymptotic upper bound $\limsup_{j\to\infty}\sqrt j\,|b_j|<1$, uniformly over a family where the eventual margin is uniform.

The number one is sharp: for every $C\ge1$ and every starting index $k$, the flat critical choice $b_j=1/\sqrt j$ on $k\le j\le n$, zero elsewhere, has TV tending to one as $n\to\infty$. Thus the supremum distance over a moving band is one at and above the threshold, in contrast to (1). Moreover **at any finite dimension** and any prescribed coordinatewise cap $d_j\ge0$, the choice $b_j=d_j$ attains the largest TV distance to $P$, and more generally the largest expectation of every convex function of the likelihood (when defined). For any finite or infinite admissible pair of caps, decreasing their magnitudes corresponds to an actual observation channel preserving $P$. This extremal principle concerns the entire shared-angle mixture, not a phase-averaged sum of independent scalar tests.

## 1. Conditional Gaussian attenuation orders the full likelihood

Let $W_j=\bar b_jG_j/d_j+\sqrt{1-|b_j|^2/d_j^2}H_j$, with $H_j$ independent standard complex Gaussians and $d_j\ge |b_j|$ (use $W_j=H_j$ if $d_j=0$). The $W_j$ themselves are independent standard complex Gaussians. The Gaussian normalizer gives, exactly and for each angle,
$$
 \mathbb E_H e^{2d_j\Re(W_j e^{ij\theta})-d_j^2}
 =e^{2\Re(\bar b_jG_j e^{ij\theta})-|b_j|^2}.
$$
Thus $L_{b,n}(G)=\mathbb E[L_{d,n}(W)\mid G]$, simultaneously for every $n$, on this *one* joint coupling. Jensen proves the convex order, including TV. Equivalently, on the observation side, the Gaussian attenuation channel applied to the cap experiment and its reference gives the smaller experiment by choosing the corresponding complex contraction and independent isotropic noise; it changes no common angle. It does not merely compare covariances pointwise, which would be false for oscillatory Fourier modes.

Suppose the cap sequence has an $L^1$ likelihood limit $L_d$. For any $b$ below it, the same coupling yields
$$
 \|L_b-L_{b,k}\|_1\le\|L_d-L_{d,k}\|_1.\tag{2}
$$
Indeed conditional expectation of $L_d(W)$ is the infinite likelihood (finite-coordinate marginals agree), and conditional expectation is $L^1$-contractive. This also follows by taking the finite martingale limit. No tail rate or coefficient regularity is needed; phases and arbitrary omitted indices are allowed. Fixed finite-coordinate continuity of the Gaussian-shift mixtures follows from the elementary Gaussian KL formula and Pinsker, and (2) upgrades it uniformly to full TV. For a finite prefix of larger radii, enlarge the cap there. Its $L^1$ convergence follows from the same argument below for the high-frequency cap with a continuous random weight in the angle: the finite prefix factor has integrable supremum (bounded by $e^{2\sum_{j\le j_0}d_j |G_j|}$), independently of the tail. Alternatively the good-event proof tolerates a uniformly bounded additive covariance and variance in finitely many coordinates.

**Uniform nonsingularity.** Each infinite subcritical likelihood is strictly positive almost surely. For any fixed finite prefix, its angular factor is bounded above and bounded away from zero for every fixed realization of those Gaussian coordinates. Hence the full likelihood and the likelihood with that prefix deleted have the same zero event, by their almost sure martingale convergence. Modulo null sets this is a tail event of the independent Gaussian coordinates. Kolmogorov's zero-one law and the mean-one $L^1$ limit imply that its probability is zero. The full law is therefore equivalent to the Gaussian reference. The product coefficient box is compact in its coordinate topology, and (2) makes its likelihood image compact in $L^1$. As every element has positive overlap with the reference, its minimum overlap is strictly positive. In particular at the subcritical cap the *supremum* TV over all admissible coefficient vectors, including all finite completions by zero, is bounded away from one. The same compactness argument works against any fixed probability law equivalent to the reference, not only the centered law used to construct the likelihood. This conclusion requires a fixed uniform margin below one and fixed finite-coordinate bounds.

## 2. Elementary subcritical uniform integrability at the cap

For completeness the standard subcritical circle chaos input is proved here. Let
$$
 X_n(\theta)=2\Re\sum_{j=1}^nG_j e^{ij\theta}/\sqrt j,\qquad H_n=\sum_{j=1}^n1/j.
$$
Then ${\rm Var}(X_n)=2H_n$ and cap mass is $L_{d,n}=\int e^{CX_n-C^2 H_n}\,d\theta/(2\pi)$. Choose $0<\delta<2C$ so small that
$$
 \xi=2C^2-(2C-\delta)^2/4<1.
$$
This is possible since at $\delta=0$ the exponent is $C^2<1$. Retain only angles with $X_{2^m}(\theta)\le(2C+\delta) H_{2^m}$ for all dyadic sizes $2^m\le n, m\ge m_0$. Call the truncated mass $Z_n$. Under exponential tilting by the likelihood at one angle, $X_{2^m}$ has mean $2CH_{2^m}$, unchanged variance $2H_{2^m}$, so
$$
 \sup_n \mathbb E(L_{d,n}-Z_n)\le \sum_{m\ge m_0}\exp(-\delta^2H_{2^m}/4)\to0.
$$
This is an exact finite Gaussian change of measure.

For two angles at circular distance $u\in[0,\pi]$, the double tilt has normalizing factor $\exp(2C^2\sum_{j\le n}\cos(ju)/j)$. Uniformly in $n,u$, the sum is at most $\log(2+\min(n,1/u))+O(1)$, with $1/0=\infty$: split at $j\le1/u$ and use the bounded partial sums of $e^{iju}$ and summation by parts for the remainder. Put $v=\max(1,\min(n,1/u))$, and whenever $v\ge 2^{m_0+1}$ choose the greatest dyadic $q\le v$. Since $qu\le1$, $\sum_{j\le q}(1-\cos(ju))/j\le u^2q(q+1)/4=O(1)$. Under the double tilt at size $n$, the mean of $X_q$ at the first angle is $2CH_q+2C\sum_{j\le q}\cos(ju)/j\ge 4CH_q-O(1)$, variance $2H_q$. The good condition there makes its tilted probability at most $O_C(v^{-(2C-\delta)^2/4})$: use the real Gaussian lower-tail bound with threshold $-(2C-\delta)H_q+O(1)$. Enlarging constants for bounded $q$ covers all thresholds. Therefore
$$
 \sup_n\mathbb E Z_n^2\le C_{C,\delta,m_0}\int_0^\pi (1+1/u)^\xi\,du<\infty.
$$
For $v<2^{m_0+1}$ the double-tilt factor alone is bounded by a constant depending on $m_0$. This proves the integral bound, including the unresolved microscopic range $u<1/n$, since $v^\xi\le(1+1/u)^\xi$. The $L^1$ distance from the truncated masses is uniformly arbitrarily small. For an explicit UI check, $\mathbb E[L_{d,n}1_{L_{d,n}>K}]\le\mathbb E(L_{d,n}-Z_n)+\mathbb E[Z_n1_{L_{d,n}>K}]\le\varepsilon+\|Z_n\|_2/\sqrt K$, using $\mathbb E L_{d,n}=1$. First $K\to\infty$, then $m_0\to\infty$. Hence the positive martingale converges in $L^1$ with mean one. This argument also applies with finite nonnegative bounded weights independent of the high-frequency variables, and then with integrable random supremum as in Section 1.

## 3. Sharpness and the link to physical heat

At $C=1$ the elementary reciprocal-likelihood martingale and rooted arc Jensen argument in [critical pressure endpoint](../fundamental/critical_pressure_clock_exact_envelope_hidden_phase_obstruction.md) proves TV tending to one for every fixed starting index. For larger $C$, the finite Gaussian attenuation inequality from Section 1 implies the same supremum and separation for the larger flat cap; no independent new critical theorem is presumed. In particular for every $k$ one can choose an arbitrarily large finite $n(k)$ with TV at least $1-1/k$. Uniform tail invisibility fails exactly there. The planted-angle critical spectral example in that source is a real finite unitary heat construction, not a claim that every envelope-saturating native spectrum triggers the critical obstruction.

At physical pressure time $t_*=2\log a>0$, the normalized Gaussian trace prediction has means $b_j^{\rm raw}=a^{-j}p_j/\sqrt j$ and variances $v_j=1-a^{-2j}$. After deterministic componentwise rescaling by $v_j^{-1/2}$, the above applies uniformly whenever $|p_j|\le C a^j$ with $C<1$: choose any $C'\in(C,1)$ for all sufficiently large $j$, permit finite larger caps on the first modes. The centered Gaussian law with variances $v_j$ is equivalent to the standard product (the sum of the coordinate Gaussian KL divergences is finite). Thus if the initial traces have pointwise limits $p_j^\infty$, the full **common-rotated Gaussian prediction** converges in TV to the corresponding prediction with these limiting traces, even if $\sum a^{-2j}|p_j|^2/j$ diverges. If all limits vanish it converges to the Gaussian clock predictor, *not* standard Haar prediction: finite mode variance deficits survive at this fixed physical time. The companion [true critical heat moving experiment](../fundamental/critical_pressure_true_heat_full_moving_experiment.md) supplies the required uniform all-character comparison of the genuine finite matrix heat and the dimensionwise moving prediction at the pressure boundary. With that comparison, post-composing by a single independent common rotation and applying (1)--(2) gives the same whole-law fixed-limit continuity in total variation of experiments for the actual finite heat, uniformly over the strict subcritical envelope. This includes pointwise-zero trace limits and convergence to the true heated regular-clock experiment, by comparing both laws to their common limiting Gaussian prediction. Furthermore the uniform nonsingularity conclusion gives a uniform overlap bounded away from zero against Haar and the true heated clock throughout the strict subcritical endpoint class, even without pointwise convergence of the initial traces. Compare to the fixed equivalent Gaussian Haar or clock prediction; the full reference coupling gives uniform TV error tending to zero. This supplies a sharp worst-case phase-hidden endpoint threshold: prefactor below one uniformly excludes total separation at $t_*$, whereas prefactor one admits the simple deterministic counterexample just cited. The result is not convergence to Haar and is not a statement about bare spectra. The companion comparison is required; fixed finite trace convergence alone is insufficient. No unheated BGS or signed Half conclusion is asserted here.

**Prior attribution.** The subcritical positive-chaos martingale and the rooted/truncated second-moment method are standard GMC techniques. See e.g. Duplantier--Rhodes--Sheffield--Vargas, *Critical Gaussian multiplicative chaos: convergence of the derivative martingale*, arXiv:1206.1671, and Chhaibi--Najnudel, *On the circle, Gaussian multiplicative chaos and Beta ensembles match exactly*, arXiv:1904.00578. Section 2 is included as a direct proof in this particular Fourier convention. The point here is exact convex-order domination by Gaussian attenuation, uniform all-coordinate tail removal and sharp worst-case phase-hidden spectral prediction, not a new general multiplicative-chaos construction.
