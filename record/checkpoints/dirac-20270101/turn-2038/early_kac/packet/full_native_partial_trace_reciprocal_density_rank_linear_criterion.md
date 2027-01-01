# Reciprocal partial-trace commutator resolvent exactly detects the early Kac density, even without pair moment integrability

**Full nonselected positive operator criterion.** Keep the original unchanged $U_N$ (in particular the literal native map $e^{iN10^{-80}A_N}M_N$ on $N=41^n$), and one uniform angular origin. Write $W=U_N\otimes\overline{U_N}$ and $S=I-\Re W\ge0$ on the original pair space. Let $\operatorname{Tr}_2$ be the **unnormalized** partial trace over the second physical $N$-dimensional factor. For each $a>0$ define

$$T_N(a)=a\operatorname{Tr}_2\left[I+(a^2N^2/2)S\right]^{-1},\qquad
 F_N(a)=N^{-1}\operatorname{Tr}\left[I+T_N(a)\right]^{-1}.\tag{1}$$

Then **every weak rooted subsequential local point law has deterministic invariant-component density one if and only if**

$$\liminf_{a\downarrow0}\liminf_{N\to\infty}F_N(a)\ge\tfrac12.\tag{2}$$

In that case both successive liminf and limsup are actually limits equal to $1/2$. This is precisely the early physical Haar-port Kac condition (and, via TRACE2011, its native frozen prepared-port counterpart), not the stronger early squared-trace condition caae33ce. It applies to arbitrary deterministic spectra with multiplicities and arbitrary escaped pair second moments. The same criterion holds replacing S by the **actual offdiagonal physical compression** $Q(I-\Re W)Q|_Q$, embedding its inverse by zero on the rank-N physical coincidence aperture before taking the partial trace. More generally (1) is stable under every positive rank-O(N) surgery of the full or compressed commutator metric. The nonlinear bounded inverse is taken *after* partial trace, and thus retains information about the distribution of local density at spectral labels. The actual asymptotic (2) for the literal fixed map remains unproved. No full BGS/Sine2 or signed canonical form factor claim.

## 1. Exact Poisson partial trace of the genuine positive pair metric

At each finite N, let the original eigenvalues be $e^{i\theta_j}$; repeated labels are retained. The genuine positive pair metric has eigenvalues $1-\cos(\theta_j-\theta_k)$ in the product physical eigenbasis. The partial trace of its resolvent consequently diagonalizes in the original one-body eigenbasis, with

$$t_j(a)=a\sum_k\left[1+(a^2N^2/2)(1-\cos(\theta_j-\theta_k))\right]^{-1}.$$

Put $s_N=\sqrt{1+a^2N^2}$, $r_N=(s_N-1)/(s_N+1)$ and $P_r(\theta)=(1-r^2)/(1-2r\cos\theta+r^2)$. The exact identity from caae33ce is $[1+(a^2N^2/2)(1-\cos\theta)]^{-1}=P_{r_N}(\theta)/s_N$. In unfolded coordinate $x_j=N\theta_j/(2\pi)$ on a circle of circumference N, let $p_H(t)=H/[\pi(H^2+t^2)]$ and $H_N=-N\log r_N/(2\pi)$. The periodized real-line Poisson kernel has Fourier series $N^{-1}P_{r_N}(2\pi t/N)$ (its Fourier transform is $e^{-2\pi H_N |m|/N}$). Thus

$$t_j(a)=\frac{aN}{s_N}\sum_{k,\ell\in\mathbb Z}p_{H_N}(x_j-x_k+\ell N),\qquad H_N\longrightarrow H=\frac1{\pi a},\quad aN/s_N\longrightarrow1.\tag{3}$$

Here the sum over k is over the N original eigenlabels, over $\ell$ all integers. At fixed a, replacing $H_N$ by H and the prefactor by 1 costs $o_N(1)$ in the scalar $F_N(a)$, uniformly in eigenangle configurations: positive Poisson kernels at two heights are pointwise comparable by the maximum of the height ratio and inverse ratio. Multiplying any $v\ge0$ by a factor $1+o(1)$ changes $(1+v)^{-1}$ by $o(1)$ uniformly all v. No angular gap lower bound or intensity Gram is used.

## 2. Bounded weighted local count survives escaped moments

Let $X_N$ be the original label point measure periodically lifted to R and rooted at one uniform origin on the length-N circle. These are stationary integer point processes with exact mean intensity 1, and tight on local windows by first-moment Markov and vague tightness. Every subsequential weak law X is stationary with intensity at most 1; counts include multiplicity. For any stationary finite intensity point process $Y$, write

$$\rho_H^Y(t)=\int p_H(t-y)Y(dy),\qquad
 L_H(Y)=\mathbb E\sum_{x\in Y\cap[0,1)}\frac1{1+\rho_H^Y(x)},\tag{4}$$

where repeated atoms are counted with multiplicity. The integrals are finite almost surely on bounded sets by intensity and the integrable tail of $p_H$. Each original eigenlabel enters the unit observation interval for exactly one unit of origin length; by translation covariance (3),

$$F_N(a)=L_H(X_N)+o_N(1).\tag{5}$$

At **every fixed H>0**, $L_H$ is continuous under weak convergence of stationary processes with mean intensity uniformly bounded by 1 (even if their means escape). Proof: let $M=Y([0,1))$, truncate the density kernel to the source interval $[-R,R]$ with R>2. On the observed unit interval the truncated density is at least $c_H M$ with $c_H=\min_{|u|\le1}p_H(u)>0$. The entire weighted observed count is therefore bounded deterministically by $M/(1+c_H M)\le1/c_H$, independent of the local count. In the truncated functional, vague convergence is enough at configurations with no atoms at endpoints of the observed or truncated intervals; stationary finite intensity excludes these fixed endpoints almost surely. Because the kernels are continuous on a compact source interval, coincident or collapsing labels present no problem: they merely add their weights. The functional is bounded and almost surely continuous. Finally the error from restoring the tail is nonnegative and at most

$$\frac{M}{(1+c_H M)^2}\sup_{0\le x\le1}\int_{|y|>R}p_H(x-y)Y(dy)\le\frac1{4c_H}\sup_{0\le x\le1}\int_{|y|>R}p_H(x-y)Y(dy).\tag{6}$$

The expectation of this last supremum is bounded by the intensity times the integral of the supremum kernel, $O_H(R^{-1})$. This is a first-moment estimate; there is no squared local-count bound. Taking R to infinity proves continuity. Thus along every subsequence with $X_N\Rightarrow X$ we have at fixed a

$$\lim_N F_N(a)=L_{1/(\pi a)}(X).\tag{7}$$

## 3. Broad readout is exactly the concave invariant-density statistic

Let $\Lambda=\mathbb E[X([0,1))\mid\mathcal I]$ be the invariant-component density of X, with $\mathcal I$ the stationary invariant sigma field. By the stationary ergodic theorem the normalized counts on growing centered intervals converge to $\Lambda$ almost surely and in L1 (nonnegative counts have the same finite means as $\Lambda$). The positive layer cake

$$\rho_H^X(0)=\int_0^\infty 2r[-p_H'(r)]\frac{X([-r,r])}{2r}\,dr$$

has total weight 1; by scaling the weight on bounded r tends zero as H goes to infinity. Hence $\rho_H^X(0)\to\Lambda$ in L1, by the ergodic L1 convergence and uniformly bounded mean differences. We also have uniformly for $x\in[0,1]$,

$$e^{-1/H}\rho_H^X(0)\le\rho_H^X(x)\le e^{1/H}\rho_H^X(0),\tag{8}$$

since $|\partial_t\log p_H(t)|\le1/H$. Thus the local densities converge in probability uniformly on the observed unit interval. The corresponding bounded reciprocal converges in probability uniformly to $(1+\Lambda)^{-1}$. Its difference is bounded by 1; multiplying by M and truncating M at a finite level is legitimate since X has finite mean intensity. Conditional stationarity gives $\mathbb E[M\mid\mathcal I]=\Lambda$. Consequently

$$\lim_{H\to\infty}L_H(X)=\mathbb E\frac{\Lambda}{1+\Lambda}\le\frac{\mathbb E\Lambda}{1+\mathbb E\Lambda}\le\frac12.\tag{9}$$

More precisely the broad deficit decomposes **exactly** as

$$\frac12-\mathbb E\frac{\Lambda}{1+\Lambda}=\frac{1-\mathbb E\Lambda}{4}+\mathbb E\frac{(\Lambda-1)^2}{4(1+\Lambda)}.\tag{9a}$$

This follows by elementary scalar division, and separates escaped total intensity from genuine component-density variation with no second moment required. Equality holds *if and only if* $\Lambda=1$ almost surely. In fact Cauchy–Schwarz gives $\mathbb E|\Lambda-1|\le\sqrt{8\, (1/2-\lim_H L_H(X))}$, since $\mathbb E(1+\Lambda)\le2$. In particular any rooted subsequential law with nonunit component density violates (2) by (7),(9).

For the converse it is important to justify the uniformity over a potentially nonunique collection of weak laws. Let $\mathcal K$ be the compact set of all subsequential weak laws of the original tight sequence $X_N$; suppose every one of them has $\Lambda=1$ a.s. Each has exact mean intensity 1. On $\mathcal K$ the count $Y([0,R))$ for each fixed R is uniformly integrable: its distribution is continuous under weak law convergence (the endpoints are almost surely atom-free), its mean is exactly R on all these laws, and weak convergence of nonnegative random variables together with convergence of their means yields uniform integrability on each convergent subsequence. Compactness gives uniformity. This also proves continuity on $\mathcal K$ of

$$e_R(Y)=\mathbb E\left|Y([0,R))/R-1\right|.$$

For dyadic R, these continuous functions are nonincreasing by stationarity and the triangle inequality, and converge pointwise to zero by the ergodic theorem and L1 uniform mean. Compactness (equivalently Dini's theorem) gives uniform convergence over $\mathcal K$. To pass to the Poisson kernel, smooth each density first by a uniform box of length R: stationarity gives

$$\mathbb E|\rho_H^Y(0)-1|\le e_R(Y)+C R/H,$$

since the mean absolute density difference from box smoothing is bounded by the mean intensity times the L1 difference of the original and smoothed kernels, at most $R\|p_H'\|_1=2R/(\pi H)$. Fix a sufficiently large dyadic R then H, giving uniform L1 convergence of $\rho_H(0)$ to 1. Equation (8) and uniform integrability of $M=Y([0,1))$ on $\mathcal K$ give uniform $L_H(Y)\to1/2$. At each fixed H, (7) identifies all liminf/limsup values as extrema of $L_H$ on $\mathcal K$. Therefore both successive limits in (2) equal $1/2$ when all components have unit density. This proves the equivalence with the **full** early Haar-port Kac condition (9) in the maintained `general_rank_one_quantum_Kac_return_law_density_and_distinct_intensity_endpoints.md`, without using or assuming any second-moment UI.

## 4. Sharp rank-linear robustness and actual coincidence deletion

For general positive metrics S,S' on the same pair space with rank(S-S')≤r, their resolvent difference at any positive scale has rank≤r by the resolvent identity. It is selfadjoint of op norm≤1, being a difference of two positive contractions. Therefore its trace norm is ≤r. Unnormalized partial trace is trace-norm contractive on selfadjoint operators: test by $Z\otimes I$ and use $\|Z\otimes I\|_{op}=\|Z\|_{op}$. Multiplication by a and the second positive resolvent identity imply

$$|F_N'(a)-F_N(a)|\le (a/N)r.\tag{10}$$

For compression by deletion of any rank-r projection P, Q=I−P, define the inner resolvent on Q and embed by zero on P: $Q[I_Q+(a^2N^2/2)QSQ|_Q]^{-1}Q$. The full inverse minus this embedded inverse is **positive of rank at most r**. Indeed with A=I+(a²N²/2)S in Q/P block form $A=\begin{pmatrix}B&C\\ C^*&D\end{pmatrix}>0$, the difference is exactly

$$\begin{pmatrix}-B^{-1}C\\ I_P\end{pmatrix}(D-C^*B^{-1}C)^{-1}\begin{pmatrix}-C^*B^{-1}&I_P\end{pmatrix}.$$

It is also bounded by $A^{-1}\le I$, so its trace norm is at most r. Partial trace preserves positivity; applying the second inverse reverses the order. The compressed version therefore has $0\le F_N^Q(a)-F_N(a)\le ar/N$. In particular the true coordinate coincidence P has rank N exactly, and the density criterion is equivalent using only the actual positive offdiagonal physical metric. No cyclicity or spectral conditioning of the missing diagonal is necessary. Further arbitrary positive surgeries of rank O(N) remain harmless. More generally one may use a-dependent rank $r_N(a)$ provided $\lim_{a\downarrow0}\limsup_N a r_N(a)/N=0$.

## 5. Strict improvement and boundary

The p-adic quadratic same-tower comparator c647c1a5 (independently reviewed 3d57471e) has stationary ergodic density 1 but infinite local multiplicity second moment; its broad **scalar trace** commutator diagnostic caae33ce diverges through the levels, while the reciprocal partial-trace test (2) necessarily tends to $1/2$. Thus the criterion is not merely an alternate sufficient test; it is exactly the weaker unit-component condition required by the true early quantum Kac law. It preserves positive rank-linear robustness despite this strict reduction of hypotheses, and can be evaluated on any rigorously justified rank-O(N) physical surrogate. This is an operator-valued nonselected route, not a phase replacement, ensemble average or independent physical phase model. The actual fixed-map resolvent evaluation is the remaining native task; there is no claim of proving unit density, simplicity, −4/3 or full weak Sine₂ for the literal fixed map.
