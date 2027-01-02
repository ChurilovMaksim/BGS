# The single open cold diagnostic has exact reference mean-square order N⁻²; one saturated band forces every interior signed response

Use one full genuine complex rank-one Haar compression spectrum and the exact Fourier inverse $\mathcal I_N$ of 95a9b39e; use the cold weak-distance/test framework of fc2c76ed and the linear inverse multiplier of 3084cdbd. By choosing the positive weights in the parent distance sufficiently summable, the same explicit signed scalar
\[
 T_N=\mathcal I_N[D_N+(V_N-v_N)^2]
\]
is unbiased at **every deterministic unitary** and satisfies
\[
             c/N^2\le\mathbb E_{\mathrm{open\ CUE}}|T_N|^2\le C/N^2
             \quad (N\text{ large}).
 \tag{1}
\]
Here $V_N=N^{-2}\sum_{m\ge1}w(m/N)|p_m|^2$, $p_m=\operatorname{Tr}U^m$, $w(t)=16(1-4|t-3/2|)_+^2$, and $v_N=\mathbb E_{\rm CUE}V_N\to8/3$. The reference order is sharp for this unscaled target even among estimators with the same conditional unbiasedness. This is not a bound for one unknown native input. We also show that *under precisely the original two targets* (unheated common-origin weak Sine and this one band limit) the full trace-power measure converges against every smooth signed weight supported in the interior band. In particular the unmodified signed complement in the critical-null geometry has the compulsory positive response stated below.

## 1. Four local probes and the square of the whole-law distance

For a fixed smooth nonnegative compactly supported $\phi$, let $F_x$ denote the unaveraged bounded exponential count test at unfolded origin $x$, let $f=N^{-1}\int F_x dx$ and let $m=\mathbb E_{\rm CUE} f$ as in fc2c76ed. We claim
\[
              \operatorname{Var} f=O_\phi(N^{-1}),\qquad
              \mathbb E|f-m|^4=O_\phi(N^{-2}).                          \tag{2}
\]
The first claim is the parent disjoint-support Fredholm determinant estimate. For four origins on the length-$N$ circle let $D$ be the maximum circular distance from the first of them. Remove the two greatest gaps in their cyclic order to split the indices into two nonempty groups. The largest of the remaining three gaps after removing just the largest has size at least $D/3$, as the other three gaps total at least $D$. Every cross-group circular distance is at least the smaller of the two removed gaps. Small $D$ (including coincident centers) can always be estimated trivially.

For $D$ sufficiently large compared with the support diameter, every subcollection of the four $F_x$ that meets both groups factorizes in expectation up to $O_\phi((1+D)^{-2})$. Indeed, within a group the product is the ordinary multiplicative functional with weight $g=1-\exp(-\sum\phi_x)$ on a union of bounded total length. Between the two groups the supports are disjoint and separated by $D/3-O_\phi(1)$. Their diagonal determinant blocks have inverse norms bounded by $e^{4\|\phi\|_\infty}$ for all sufficiently large $N$. The product defect is bounded by these constants times the **square** of the cross-block Hilbert–Schmidt norm as proved in fc2c76ed. The exact CUE finite projection kernel decays in circular distance as $(1+d)^{-1}$. These facts give the stated bound uniform in every subcollection and placement. Compare the fourth joint cumulant with that obtained by making the two groups independent, keeping each group's whole joint law: the latter cumulant is zero; every one of the finitely many moment products differs by at most $C_\phi/(1+D)^2$. No unjustified independence of overlapping probe windows is used.

Translation invariance removes one integration in the fourth cumulant of $f$. For the other three origins the measure of $D\le u$ is $(2u)^3$ for $0\le u\le N/2$, so the bound integrates to $O_\phi(N)$ before the $N^{-3}$ factor. This is $O_\phi(N^{-2})$ for the cumulant; adding the three variance products proves (2). The far-tail order for this crude four-point cumulant alone need not be sharp.

For the countable original determining class choose strictly positive $u_j$ summable also against $(\sup_N N^2\mathbb E|f_j-m_j|^4)^{1/2}$ and $\|\phi_j'\|_1(\sup_N N\operatorname{Var} f_j)^{1/2}$, as well as the earlier budgets. All individual constants are finite by (2). Weights can be made fully deterministic from support length/height/variation majorants in the proof (or divide $2^{-j}$ by one plus the sum of those constants and budgets). For any finite $J_N\to\infty$ set $D_N=\sum_{j\le J_N}u_j(f_j-m_j)^2$. Minkowski in $L^2$ gives $\|D_N\|_2=O(N^{-1})$. The **integrated** gradient bound, not the worst-case bound, is stronger:
\[
 \|\nabla D_N\|_{L^2(\mathrm{HS})}
 \le 2\sum_j u_j\,\sup\|\nabla f_j\|_{\rm HS}\,(\operatorname{Var}f_j)^{1/2}
 =O(1).
\]
The angular differentiation estimate in fc2c76ed gives the supremum $\sqrt N\|\phi_j'\|_1/(2\pi)$ on simple matrices, sufficient almost everywhere. The exact balanced-character Sobolev inverse bound in that source thus gives $\mathbb E_{\rm open\ CUE}|\mathcal I_N D_N|^2=O(N^{-2})$. The positive determining weights still test the full weak law after truncation. No time evolution or local-count moment assumption on the unknown spectrum enters.

## 2. Connected flows for rough finite Heisenberg bands

The following finite cumulant count was obtained by two independent derivations in this research run; it is one result, not two registrations. High-degree CUE pair counting CLTs and their Fourier cumulant expansions are classical: see A. Aguirre, A. Soshnikov and J. Sumpter, [Pair Dependent Linear Statistics for Circular Beta Ensemble](https://arxiv.org/abs/1912.07110), especially §§4,5 and the local regime. The repository already has the canonical constant $2008/105$ in native_lower_secular_channel_exact_rational_characters_and_cue_hs_scale.md. We give a short direct bound for arbitrary *varying, bounded* Fourier coefficients supported on $1\le m\le AN$, and use it to sharpen the inverse statistic; ordinary CUE pair counting or that numerical variance constant is not claimed new.

For $r\ge2$ fixed take such $r$ possibly different coefficient arrays $w_{i,m}$ and let $V_i=N^{-2}\sum_m w_{i,m}p_m p_{-m}$. Then
\[
             |\operatorname{cum}(V_1,\ldots,V_r)|
                       \le C_{r,A} N^{1-r}\prod_i\|w_i\|_\infty.       \tag{3}
\]
For a bounded list of nonzero integer frequencies $h_1,\ldots,h_s$ (their magnitudes need not be uniformly bounded), the joint trace cumulant vanishes unless $\sum h_i=0$ by simultaneous rotation of Haar. Its absolute value is $\le C_sN$: in the coefficient of $t_1\cdots t_s$ of
$\log\det[I+(e^{\sum t_i e^{ih_i\theta}}-1)K_N]$ there are finitely many traces of products of unit-norm Fourier shifts and copies of the rank-$N$ projection. Each such trace has absolute value at most $N$. This bound depends only on the list length, including repeated frequencies.

The product-cumulant formula sums products of these trace cumulants over partitions of the $2r$ slots whose join with the prescribed pairs is connected. One direct proof is to expand each joint product moment over ordinary cumulant partitions of its individual factors; grouping a factor partition by the induced connected components on the $r$ pairs gives the moment–cumulant recursion, hence exactly the connected terms survive. Let a surviving partition have $t$ blocks. On these blocks draw an oriented edge for each frequency $m_i$ from its negative-slot block to its positive-slot block; loops are allowed. The undirected graph is connected. All incidence sums must vanish. Fix a spanning tree: after the $r-t+1$ off-tree edge values are specified, successive leaf conservation determines every tree edge, with coefficient $+1$ or $-1$. There are at most $(AN+1)^{r-t+1}$ solutions in the band, including loops among the freely chosen edges. The product of block cumulants is $O_r(N^t)$, uniformly. Summation over the finitely many partitions and division by $N^{2r}$ prove (3). No independence of the high power traces was assumed.

For clarity, when $m,n\ge N$ the exact pair covariance is $N^2\mathbf1_{m=n}-(N-|m-n|)_+$. In the fourth trace cumulant with slots $m,-m,n,-n$ the one-block term is $N$; all terms with a singleton block in the expansion of the log determinant vanish, since an isolated shift of magnitude $\ge N$ kills the projection sandwich (the one singleton-total case does not occur). The two-block proper pairings give $-N$, zero and $-(N-|m-n|)_+$ respectively, by the overlap of two length-$N$ index intervals. The remaining Gaussian pairing supplies the Kronecker term. Therefore for the present tent,
\[
 N\operatorname{Var}V_N\to\int w^2-\iint w(x)w(y)(1-|x-y|)_+dxdy
      =128/5-64/9+40/63=2008/105.
\]
Here $\int w=8/3$; under the normalized density proportional to $w$, the variable $4(x-3/2)$ has density $3(1-|z|)^2/2$ on $[-1,1]$. Its expected absolute difference from an independent copy is $5/14$, giving the $40/63$ term. Equation (3) also gives the centered Gaussian limit $\sqrt N(V_N-v_N)\Rightarrow\mathcal N(0,2008/105)$ with all fixed moments, by cumulants and moment determinacy. This is a direct normalization check on the specific band, not an assertion about the native CUE convergence.

In particular $\mathbb E(V_N-v_N)^4=3(\operatorname{Var}V_N)^2+O(N^{-3})=O(N^{-2})$. The centered square has mixed tensor bandwidth $\le 2AN$; the exact inverse multiplier hence transfers this $L^2$ cost boundedly to open CUE. This estimate and §1 yield the upper half of (1). For the reverse half, any conditionally unbiased estimator of this same target has reference mean $\mathbb E D_N+\operatorname{Var}V_N\ge(2008/105+o(1))/N$. Jensen proves the lower half. The scalar remains signed on individual observations. The lower bound is not a comparison with arbitrary rescalings, different unbiased targets or other statistical tests.

## 3. What one nondeficient positive plateau already forces

Let $\Gamma_N=N^{-2}\sum_{m\ge1}|p_m|^2\delta_{m/N}$. The original lower-semicontinuity argument in punctured_diffraction_defects_after_fixed_dyson_heat.md, §1, already shows that under unheated weak Sine convergence every test $|\psi|^2$, $\psi\in C_c^\infty(0,\infty)$, obeys $\liminf\Gamma_N(|\psi|^2)\ge\int|\psi(t)|^2\min(t,1)dt$. Indeed inverse-Fourier Schwartz linear statistics converge in distribution by the exact first-intensity-one tail bound on their absolute sums, and uniform-origin Parseval with Fatou gives the inequality. A weak Sine limit alone allows positive excess.

If also $V_N=\Gamma_N(w)\to8/3=\int w\min(t,1)dt$, then the entire measure $w\Gamma_N$ converges weakly on the compact band to $w(t)\min(t,1)dt$. To see this take a subsequential weak limit $\mu$, using bounded total mass. On every compact subinterval of $\{w>0\}$ the measures $\Gamma_N$ are locally bounded since $w$ has a positive minimum. The previous square-test inequalities, smooth square-root approximation of continuous compact nonnegative tests, and division by the positive continuous $w$ imply $\mu\ge w(t)\min(t,1)dt$ in the interior. Matching total mass leaves neither residual excess nor endpoint atoms. Thus every compactly supported smooth **signed** filter $h$ in $(5/4,7/4)$ converges to $\int h$ for the original traces: $h/w$, extended by zero, is continuous on the compact band. No separate unheated pair-UI hypothesis is required once *both* original targets hold.

In the actual native tower geometry of 1333e99d, let $R$ be its once-counted signed complement and take $h=g'/t^2$ for a nonzero nonnegative $g\in C_c^\infty((5/4,7/4))$. That source proves $S_N[P-R;h]=\int th+O_{g,M}(N^{-M})$ for every $M$. Consequently the two original targets, equivalently vanishing of the expectation of the single omnibus scalar, **force**
\[
              S_N[R;h]\longrightarrow\int(1-t)g'(t)/t^2\,dt
                    =\int(2-t)g(t)/t^3\,dt>0 .
\]
Neither the native saturation nor this signed convergence is established unconditionally here. This conclusion identifies a family of genuinely necessary signed responses, rather than adding an independent unknown moment premise to the original target.
