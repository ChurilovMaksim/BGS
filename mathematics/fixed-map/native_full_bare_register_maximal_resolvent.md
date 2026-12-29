# The complete bare register in the unmeasured one- and two-copy boundary resolvent

**Actual fixed-strength theorem.** Use every growing odd dimension of the literal $U=e^{iN10^{-80}A_N}M$. The pairs $(S,B)$ below are either $(U,M)$ of dimension $e=N$, or $(\operatorname{Ad} U,\operatorname{Ad}M)$ of dimension $e=N^2$ on the ordinary Hilbert--Schmidt space. The second reads the bare *difference-angle* register for the true two-copy channel. No dynamics, eigenvalues, boundary characteristic, or coupling is changed. The only averaging variable in the estimates is one uniform circle origin. Data-dependent selection of an output test and of the depth is allowed **inside** the maximal estimate.

Write $\mathbb T=\mathbb R/\mathbb Z$, $d\phi$ for Haar probability, $\lambda_j$ for the eigenvalues of $S$ in any orthonormal eigenbasis $\psi_j$, and $P_b$ for the full bare phase projections of $B$ at $e^{2\pi i b}$. The positive probability measure read by the $j$th physical state is
$$
 \nu_j=\sum_b\langle\psi_j,P_b\psi_j\rangle\delta_b.
$$
The grouped physical residues and the measure-valued resolvent do not depend on basis choices in repeated eigenspaces. The intermediate sum of squared eigenstate defects in (4) may depend on the basis; its upper bound is uniform. For instance, for $S=I_2$ and $B=\operatorname{diag}(1,-1)$ its first-harmonic energy is one in the bare basis and zero in a balanced basis. For $|w|<1$ define the **signed measure-valued** resolvent
$$
 {\cal B}_N(w)=\frac{i\pi}{e}\sum_{j=1}^e
       \frac{\lambda_j+w}{\lambda_j-w}\,(\nu_j-d\phi).
 \tag{1}
$$
In particular its evaluation on $f$ is exactly $i\pi\,\operatorname{tr}_e[(f(B)-(\int f)I)(S+wI)(S-wI)^{-1}]$, with $f(B)=\sum_b f(b)P_b$. Boundary values outside finitely many poles use exactly the same rational formula. The uncentered measure has mass equal to the full unmarked resolvent. For $m>0$ the unmarked coefficient of $w^m$ is $2i\pi\,\operatorname{tr}_e S^{-m}$; on the two-copy channel the normalized power trace is $|\operatorname{Tr}U^m|^2/N^2$. Centering does not estimate them.

Fix $s>1/2$ and a finite nontangential aperture $a\ge0$. Use the norm
$$
 \|\sigma\|_{-s}^2=\sum_{k\in\mathbb Z}(1+k^2)^{-s}
       |\int e^{2\pi i k b}d\sigma(b)|^2,
$$
the dual Hilbert norm to $H^s(\mathbb T)$. Set $\Gamma_a(A)=\{re^{2\pi i t}:0\le r<1,\ d_{\mathbb T}(t,A)\le a(1-r)\}\cup\{e^{2\pi i A}\}$, where the endpoint is included for regular origins. Define $\|Z\|_{1,\infty}=\sup_{u>0}u\,\mathbb P(|Z|>u)$. If $H=\lfloor\log\log\log N/(4\log 8)\rfloor$ and $J=\lfloor H/8\rfloor$, then for sufficiently large $N$ and the single uniform $A$,
$$
 \left\|\sup_{w\in\Gamma_a(A)}\|{\cal B}_N(w)\|_{-s}\right\|_{1,\infty}
 \ \le C_{a,s}\big[J^{-1}+J^{1-2s}\big]^{1/2}.
 \tag{2}
$$
Thus the complete bare output weakly decouples as an $H^{-s}$-valued display even at the true boundary, with adaptive depth, output function and angle within the aperture. The supremum over the *whole* unit $H^s$-ball is already in (2). The same rate holds in ordinary $L^p$ for each fixed $0<p<1$ (constant depends also on $p$). For all uniformly bounded one-Lipschitz bare-angle functions the rate is $O_a(J^{-1/2})$, by the elementary $H^1$ bound; constants can even be subtracted first. This includes nonlinear observable choices based on the same recorded origin. It is not a supremum over independent shifts of every pole.

There is an exact complementary inverse statement. Combine equal physical phases and put $r_\lambda=e^{-1}\sum_{j:\lambda_j=\lambda}(\nu_j-d\phi)$. For every fixed finite spectrum and $s>1/2$,
$$
 \lim_{u\to\infty}u\,\mathbb P\!\left(\sup_{w\in\Gamma_a(A)}
             \|{\cal B}_N(w)\|_{-s}>u\right)
   =2\sqrt{1+(2\pi a)^2}\sum_{\lambda}\|r_\lambda\|_{-s}. \tag{2a}
$$
In particular the maximal weak-$L^1$ quasi-norm vanishes along a sequence **if and only if** its total Hilbert norm of the grouped spectral residues tends to zero. This statement remains true for any finite Hilbert-space-valued set of residues, with the normalization in (1). The order in (2a) is the high threshold limit at each finite spectrum first; no uniform high-threshold expansion is asserted.

**Strong bare negative control.** At zero physical kick $S=B$, use the single smooth output $f(b)=e^{2\pi i b}$. At every regular real boundary origin $w$,
$$
  |{\cal B}^{\rm bare}_N(w)(f)|\ \ge\ \pi(1-|\operatorname{tr}_e B|).
 \tag{3}
$$
The right side tends to $\pi$ for both one- and two-copy choices. In particular (2) is not just a generic consequence of a measured-channel gap that also holds without the kick. At finite $N$ the ordinary $L^1$ norm of the maximal error is **infinite**, and the indicated Hilbert norm at any interior $w$ is **infinite for $s\le1/2$**. Both endpoints in the statement refer to exactly the norm used here, not to discontinuous marks tested separately.

## 1. Small averaged size of the true eigenstate defects

Use the explicit, already registered TRACE1480 commutant theorem, one-body and two-copy cases, [Collective actual marked-word dephasing](native_collective_marked_word_dephasing_local_edit_obstruction.md). In its notation $R=\lfloor H/4\rfloor$. For $0<|k|\le R$ apply its one-word estimate to $b^k$, a reduced word starting with a nonzero bare block, of length $|k|$, outside the group generated by $s=lb$. The normalized Hilbert--Schmidt norm satisfies
$$
 \|E_S B^k\|_{2,e}^2\le J^{-1}+\epsilon_N,\qquad
 \epsilon_N=2e^{-\sqrt{\log N}}+O((H+1)/N)=o(J^{-1}).
$$
Here $E_S$ is the orthogonal projection onto the **full** commutant. The normalized sum of squares of the diagonal entries in *any* eigenbasis of $S$ is bounded by the squared norm of this projection, since the rank-one diagonal projection is subordinate to it. Hence, writing $v_j=\nu_j-d\phi$, the constant Fourier mode vanishes exactly and
$$
 \frac1e\sum_j\|v_j\|_{-s}^2
 \le (J^{-1}+\epsilon_N)\sum_{0<|k|\le R}(1+k^2)^{-s}
       +\sum_{|k|>R}(1+k^2)^{-s}
 \le C_s(J^{-1}+J^{1-2s}).
 \tag{4}
$$
The second sum uses only $|\widehat\nu_j(k)|\le1$. In particular the averaged first norm is bounded by the square root of (4). This step imports the *proved* quantitative commutant bound; freeness alone only gives a non-effective version with fixed Fourier cutoffs. No growing Word-Egorov estimate is being claimed anew.

## 2. A dimension-free maximal estimate for arbitrary vector residues

Let $v_j$ now be any finite family in a complex Hilbert space, and $\lambda_j$ arbitrary unit phases including repetitions. For $F(w)=i\sum_j v_j(\lambda_j+w)/(\lambda_j-w)$ one has
$$
   \|\sup_{w\in\Gamma_a(A)}\|F(w)\|\|_{1,\infty}
           \le C_a\sum_j\|v_j\|. \tag{5}
$$
Only the finite-dimensional span of the residues is used. We give the proof to specify the endpoint and independence of dimension.

For positive real scalar coefficients $c_j$ of mass $m>0$, $F$ maps the disk to the upper half-plane, has real boundary values away from its finitely many poles, and $F(0)=im$. For $t>0$, bounded analytic mean-value on $e^{itF}$ followed by radial dominated convergence gives $\mathbb E e^{itF^*(A)}=e^{-tm}$. Thus $F^*$ is centered Cauchy of width $m$ and has weak $L^1$ quasi-norm at most $2m/\pi$. The zero input is trivial. Four positive parts of a complex coefficient array and a union bound show $\|F^*\|_{1,\infty}\le C\sum_j|c_j|$; no moment of $F^*$ of order one is used.

For these finite rational functions $|F(w)|^{1/2}\le P_w*|F^*|^{1/2}$ by subharmonicity. Justification at the poles: first apply the harmonic majorant on a circle of radius tending to one and use dominated convergence; $|\lambda-r\zeta|\ge\sqrt r|\lambda-\zeta|$ makes the square roots of the finitely many simple-pole bounds integrable. The nontangential supremum of a positive Poisson extension is bounded by $C_a$ times the centered interval maximal function $M$ at $A$: split the circle into dyadic arcs of radii $2^h(1-r)$ around $A$, using $P_r(t)\le C(1-r)/((1-r)^2+d_{\mathbb T}(t,0)^2)$ (and a bounded kernel for $r\le1/2$). For the nonnegative $g=|F^*|^{1/2}$ one has $\sup_y y^2\,\mathbb P(g>y)\le C\sum_j|c_j|$. The interval maximal function obeys $\mathbb P(Mg>y)\le (C/y)\int_{g>y/2}g\le C'\sum_j|c_j|/y^2$. The first inequality is the usual elementary weak covering bound applied only to the large part of $g$: a disjoint selection of intervals with the average over threshold covers the superlevel set after tripling their lengths. The second follows by integrating the weak tail including its threshold term. This gives (5) for complex scalars, including the regular boundary itself. All constants are uniform in the number, locations and proximity of poles.

For general Hilbert residues project against a standard isotropic *complex* Gaussian $G$ on their span. For each $v$, $\mathbb P_G(|\langle G,v\rangle|>\|v\|/2)=e^{-1/4}$ for $v\ne0$, while $\mathbb E_G|\langle G,v\rangle|\le\|v\|$. If the maximal norm exceeds $u$, a location with norm exceeding $u$ witnesses, with this fixed probability in $G$, the projected maximal scalar exceeding $u/2$. This event inequality may be applied for each fixed regular $A$; the suprema are measurable by continuity and countable dense sampling of the cone parameters. Integrating first in $A$, applying the scalar inequality for each $G$, and taking the Gaussian expectation proves (5). This Gaussian device introduces **no randomization into the physical observable**. Applying (5) to $\pi v_j/e$ and using (4) proves (2). Integrating the probability bound $\min(1,C/u)$ gives the $p<1$ statement after rescaling.

## 3. Negative control, sharpness and boundary

At zero kick $\nu_j$ can be read in a common eigenbasis and (1) is unchanged by any eigenbasis choice. Writing $F_0=i\pi\,\operatorname{tr}_e[(B+wI)(B-wI)^{-1}]$, scalar polynomial division gives
$$
 {\cal B}^{\rm bare}_N(w)(f)=w F_0(w)+i\pi(w+\operatorname{tr}_e B).
$$
For regular $|w|=1$, $F_0(w)$ is real, so $|w(F_0+i\pi)|\ge\pi$. This proves (3). The bare normalized trace tends to zero by the bare marginal of TRACE993; on the adjoint it equals $|\operatorname{tr}_N M|^2$.

At any interior $w$, every distinct bare site in the first term of (1) has a coefficient with strictly positive imaginary part: the Poisson kernel is positive and its total weight at that site is the positive rank of its projector. The other term of (1) is constant times Haar and changes only the zeroth mode. For a finite nonzero atomic measure with distinct sites and complex coefficients $c_b$, Cesaro averages of squared positive Fourier coefficients tend to $\sum_b|c_b|^2>0$ by elementary geometric sums. Dyadic summation then gives divergence of its $H^{-s}$ norm for $s\le1/2$. Separately, at any fixed physical pole the sum of its vector residues is the positive bare spectral profile of that entire eigenspace minus its rank times Haar. It is nonzero because one measure is finite atomic and the other diffuse. For $s>1/2$ it has a finite positive Hilbert norm. The boundary grows as a nonzero constant vector divided by the distance to the pole plus a bounded vector there, so its norm has a logarithmically divergent ordinary first integral. This is compatible with a weak-$L^1$ quasi-norm tending to zero. Bounded rescaled $p<1$ is the correct positive moment claim here.

For (2a), write $\lambda=e^{2\pi i x}$. Outside fixed disjoint neighborhoods of the finitely many distinct pole origins the maximal kernel is bounded. Near one pole put $d=d_{\mathbb T}(A,x)$ and $\delta=1-r$. All other poles contribute a uniformly bounded vector in this cone. A portion where $\delta/d\to\infty$ makes no leading contribution after multiplying the kernel by $d$, because $|\lambda-w|\ge\delta$. When $\delta/d\to y<\infty$ the closest accessible angle to $x$ is at distance $(d-a\delta)_+$, and
$$
 \frac{\min|\lambda-w|^2}{d^2}\longrightarrow
 y^2+4\pi^2(1-a y)_+^2 .
$$
This follows directly from $|\lambda-r e^{2\pi i t}|^2=\delta^2+4r\sin^2(\pi(t-x))$; the numerator $|\lambda+w|$ tends to two on the optimizing portion. The displayed quadratic has minimum $4\pi^2/(1+4\pi^2 a^2)$ at $y=4\pi^2a/(1+4\pi^2a^2)$ (the endpoint is allowed if $a=0$). This lower bound is attained to leading order by the correspondingly chosen depth and angle. Thus $d\sup_{\Gamma_a(A)}\|{\cal B}_N\|\to\sqrt{1+4\pi^2a^2}\|r_\lambda\|$ from either side. Summing the lengths of those two tails around each nonzero combined pole gives (2a), including arbitrary cancellations inside coincident residues. The converse bound on the quasi-norm is (5) with the combined residues; both directions are uniform in finite dimension. This also supplies a quantitative reason why ordinary first moments fail.

**Limits and priority.** The one-point positive Cauchy law is classical (Aizenman--Warzel, arXiv:1312.7769v2, Theorems 2.3 and 5.5) and the harmonic maximal estimates are standard; TRACE105 already distinguishes positive and signed Cauchy sources for a different diagonal-phase model. TRACE1480 already gives commutant bounds and uniform individual clock traces; TRACE2028 gives marked resolvents in the Hermitian Cayley *pencil* at fixed imaginary part, not the boundary display (1). Here the heavy-tailed Hilbert-valued maximal inequality transfers small commutant weights to the complete true *bare-register output* of the original singular one- and two-copy resolvents. Neither the unmarked center, a deterministic exceptional origin such as the two-body diagonal pole, nor moving arbitrary discontinuous tests outside the stated ball are controlled by (2). This alone does not give the canonical high-band energy, signed remainder, or weak Sine statistics; it rules out a measured-only explanation of this particular unmeasured, kick-sensitive effect.
