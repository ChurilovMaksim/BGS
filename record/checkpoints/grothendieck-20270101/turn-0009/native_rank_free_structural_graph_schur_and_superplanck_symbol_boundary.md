# Rank-free sub-Planck structural graph compression and the matching positive-symbol obstruction

**Scope.** Actual odd native physical fibre, exact continuous Gaussian frame, structural homeomorphism $h$ with global Hölder inverse exponent $b>0$. This gives a rank-independent operator bound on a structural sum/difference tube in a positive two-endpoint coherent measurement, and the precise threshold at which an approximate collective phase-observation argument based only on positive symbols would contradict one-copy unitary norm. It does not assert a full holonomy spectral gap. In the actual parameter range the available positive holonomy symbol comparison stops before this threshold; the entropy-shifted typical PVM comparison does not overcome the corresponding typical inverse-Hölder threshold by itself.

## 1. Exact continuous product analysis and Schur compression

Use the exact periodized Gaussian continuous coherent family of `native_exact_continuous_husimi_frame_height_free_graph_operator_bound.md` (geometry-31/continuous-centralizer, prior frame source), $g_z\in\mathbb C^N$, $N\int |g_z\rangle\langle g_z|dz=I$, with norm $1+O(e^{-cN})$. Direct Gaussian overlap (equivalently the same periodized Gaussian Poisson calculation in the maintained frame) gives for absolute constants, on the ordinary torus distance,

$$|\langle g_z,g_{z'}\rangle|\le C\exp(-cN\operatorname{dist}(z,z')^2).$$

One may replace the right side by the finite periodized Gaussian sum with an adjusted absolute C; the Gaussian integral bound below is unchanged. The one-copy exact analysis isometry is $J_1u(z)=\sqrt N\langle g_z,u\rangle$, and the two-factor analysis $J_2=J_1\otimes J_1$. Its frame projection has integral kernel

$$F((z,w),(z',w'))=N^2\langle g_z,g_{z'}\rangle\langle g_w,g_{w'}\rangle$$

(up to the immaterial convention of conjugating the incoming factor; its modulus is as displayed). For any Borel $\Omega$ with each vertical section $\{w:(z,w)\in\Omega\}$ of Lebesgue area at most $a$, uniformly z, the positive measurement effect is $E_\Omega=J_2^*1_\Omega J_2$. Its norm equals $\|1_\Omega J_2J_2^*1_\Omega\|$, since these operators are $A^*A,AA^*$ for $A=1_\Omega J_2$. On each row of that restricted kernel, use the w'-section area cap a and integrate the z' Gaussian over the entire torus. Thus

$$\int_\Omega |F((z,w),(z',w'))|\,dz'dw'\le C N^2\cdot a\cdot N^{-1}=CNa.$$

The Hermitian kernel has the same column bound (no independent horizontal-section assumption). Schur's test and the exact effect bound by I prove

$$\boxed{\|E_\Omega\|\le C\min(1,Na).}\tag{1}$$

There is no rank factor, no assumption on a vector's marginal states, no approximate independence, and no arithmetic restriction on the graph. The elementary finite-dimensional lower test of a product coherent packet confirms why a tube of width comparable to a Planck radius can have order-one mass, whereas a genuinely smaller transverse section must lose mass.

Apply (1) to $\Omega_{t,r}=\{(z,w):\operatorname{dist}(h(z)\pm h(w),t)\le r\}$, uniformly t. The inverse Hölder bound says for fixed z its w-section lies in a ball of physical radius $C r^b$ (choose target center $h(z)\pm t$ and use the exact inverse homeomorphism), hence area $\le C r^{2b}$. Thus

$$\boxed{\|E_{\Omega_{t,r}}\|\le C\min(1,Nr^{2b}).}\tag{2}$$

The same argument works for every measurable single-source graph with the same vertical section cap, including conjugate momentum reflection and arbitrary fixed affine height. This differs from the earlier wrong-affine graph compression, which uses flat marginals to give decay at wider radii; that earlier result is not superseded by (2).

## 2. Consequence for positive matrix-valued collective phase observations

Let $J:\mathbb C^d\to\mathcal H_N^{\otimes2}$ be any isometric inclusion, and $M(dt)=J^*J_2^*1_{\{h(z)\pm h(w)\in dt\}}J_2 J$ its positive matrix measure. Then $M(\mathbb T^2)=I_d$, and (2) gives $M(B(t,r))\preceq C\min(1,Nr^{2b})I_d$. The normalized product-triangular Fourier weights $\omega_S(k)=\prod_{i=1}^2(S+1-|k_i|)_+/(S+1)^2$ of mass one have positive Fourier sum $F_S(t-u)$, with $F_S\le1$ and $F_S\le C/(Sr)^2$ outside the sup-ball of radius r. Exact finite matrix Parseval and positivity of $\operatorname{Tr}(M(dt)M(du))$ give

$$\begin{aligned}
\sum_k\omega_S(k)\|\widehat M(k)\|_{2,d}^2
&=d^{-1}\iint F_S(t-u)\operatorname{Tr}(M(dt)M(du))\\
&\le C N r^{2b}+C(Sr)^{-2}.\end{aligned}\tag{3}$$

The near-ball contribution uses the operator cap from (2) and normalized total trace one, not d times a scalar probability. The far-ball contribution uses $\operatorname{Tr}M(\mathbb T^2)^2/d=1$. If $S/N^{1/(2b)}\to\infty$, choose r with $N r^{2b}\to0$ and $Sr\to\infty$, for example $r=(S N^{1/(2b)})^{-1/2}$. Then (3) is $o(1)$ uniformly in every d, including d comparable to $N^2$. Were an actual holonomy invariance estimate to identify these Fourier matrices at that entire band with compression of true phase observations, (3) would give rank-independent exclusion, not only the previous polynomial small-rank bound. But positive one-copy symbols cannot do this at the same scale, as the following exact calculation shows.

## 3. Matching positive-symbol limitation

Let $A_k=J_1^*M_{e(k\cdot h(z))}J_1$ be positive anti-Wick quantization of the true structural character. This is a contraction. The same coherent kernel gives

$$\begin{aligned}
\sum_k\omega_S(k)\|A_k\|_{2,N}^2
&=N\iint F_S(h(z)-h(w))|\langle g_z,g_w\rangle|^2\,dz\,dw\\
&\le C N r^{2b}+C (Sr)^{-2}.\end{aligned}\tag{4}$$

Indeed the near condition again restricts w to area $O(r^{2b})$ uniformly z and the Gaussian overlap is bounded; on the far region use the exact frame identity $N\iint|\langle g_z,g_w\rangle|^2 dzdw=1$. Hence for $S/N^{1/(2b)}\to\infty$ the averaged normalized HS norm squared of these symbols tends to zero, whereas every true holonomy $H_k$ has normalized HS norm squared exactly one. For **any** choices of projective unit phases $c_k$, reverse triangle and Cauchy imply

$$\boxed{\sum_k\omega_S(k)\|H_k-c_k A_k\|_{2,N}^2\ge\left(1-\sqrt{\sum_k\omega_S(k)\|A_k\|_{2,N}^2}\right)^2=1-o(1).}\tag{5}$$

This is not a bound for WKB/Wigner or a nonpositive approximation, and it does not contradict smaller-band positive symbol comparison. It is an exact obstruction to using the same unsqueezed positive analysis at a super-threshold frequency to gain a rank-free collective gap. The fundamental issue is quantum beyond the positive scalar-symbol band: actual exact permutation invariants must still survive; a spurious positive-symbol argument at sub-Planck radii would remove them as well. If the true high-frequency defect/curvature distinguishes the nonpairing complement from those invariants, a new signed or noncommutative estimate is required. No marginal frame-potential bound, actual Half deletion or BGS closure follows from (1)–(5).
