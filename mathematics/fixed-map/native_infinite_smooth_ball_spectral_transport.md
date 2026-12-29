# Gaussian transport over the entire smooth perturbation ball of the literal spectrum

**Full infinite-dimensional, unmarked statement.** For the true odd-dimensional zero-characteristic $U_N=e^{iN10^{-80}A_N}M_N$, there is a fixed finite integer $r$ with the following property. Let $\mathcal B$ be the closure in the real $C^r(\mathbb T^2)$ metric of the smooth functions satisfying $\|b\|_{C^{r+2}}\le1$, and $m_b=\int b\,dm$ for normalized area. Fix $A<\infty$, $1\le S=S_N\le A\sqrt{\log N}$. Consider every physical unitary
$$
                W(b)=e^{iS\operatorname{Op}_N(b)/N}U_N,\qquad b\in\mathcal B .
$$
Quantization is the ordinary torus Weyl quantization, Hermitian for real symbols, with the original raw generator expressed with its physical Fourier signs. The quantization extends continuously in $C^r$ by the absolutely convergent Fourier series. At $b=0$ fix any periodic ordered lifts of all eigenphases, in unfolded turns. Denote the compatible cyclically ordered lifts by $y_j(b)$, $y_{j+N}=y_j+N$, and put
$$
        Y_j(b)=y_j(b)-y_j(0)-S m_b/(2\pi), \qquad D_j=\sup_{b\in\mathcal B}|Y_j(b)| .
$$
There are constants $a,C>0$ independent of $N,S$ such that
$$
             \boxed{\quad N^{-1}\sum_{j=1}^N\exp\{a(\log N)D_j^2/S^2\}\le C .\quad}       \tag{1}
$$
The order of operations is important: each actual ordered level can take a supremum over *every smooth perturbation in the ball* before the Gaussian empirical bound. This neither averages over perturbations nor restricts them to a finite parameterization. For $p\ge1$ and $0<h\le1/2$ one also has
$$
 \left[N^{-1}\sum_j\sup_{\|b-c\|_{C^r}\le h}|Y_j(b)-Y_j(c)|^p\right]^{1/p}
 \le C\frac{S}{\sqrt{\log N}}\left(\sqrt{h\log(2/h)}+h\sqrt p\right).                  \tag{2}
$$
All suprema over $b,c$ are in $\mathcal B$. Constants may depend on the fixed map, $r$ and the stated upper scale constant $A$. Smaller finitely many $N$ can be absorbed for $N\ge3$.

If $S=o(\sqrt{\log N})$, the subprincipal perturbation can exceed one mean level spacing in operator norm, yet all cyclic lag distributions have uniformly vanishing quadratic Wasserstein distance from their actual unperturbed counterparts. Indeed each ordered $h'$-spacing displacement is bounded by $D_{j+h'}+D_j$ after the common scalar cancels, uniformly in $h'\in\mathbb Z$ and in $b$. The bound covers arbitrary $N$-dependent smooth choices in the ball, even selected after inspecting the spectrum. For the perturbed family with the *one* common origin $X$ uniform on $[0,N]$,
$$
   \Xi_N^b=\sum_{j=1}^N\sum_{k\in\mathbb Z}\delta_{y_j(b)-Sm_b/(2\pi)-X+kN},
$$
the entire field approaches the constant unperturbed field in probability for the uniform vague metric if $S=o(\sqrt{\log N})$. At $S=O(\sqrt{\log N})$, even without any unmarked spectral limit, the laws of the full fields are tight in $C(\mathcal B,\mathcal M_p(\mathbb R)_{\rm vague})$. These statements are unconditioned by bin-moment bounds; they assert neither Sine$_2$, a value for $V_N$, independence in the parameter, nor critical-field constancy. If a direction is a fixed multiple of the native $A_N$, the corresponding physical coupling change is exactly a constant times $S/N^2$. The scalar radius, scalar endpoint Gaussian matching, scalar path tightness and visitor formula were already established in TRACE416/420, with scalar localized current in TRACE428. The claim here is the **uniform simultaneous worst-symbol bound and critical tightness on an infinite-dimensional smooth ball**, not the discovery of the scalar scale or a new inequality in probability theory.

## Uniform one-increment estimate: a single unperturbed classical map

Write $R=\lfloor c\log N\rfloor$ with small fixed $c>0$. We first give constants uniform for every smooth real direction $f$ with $\|f\|_{C^r}\le1$. Set $g=f-m_f$, $H=\operatorname{Op}_N(g)$, $K_R=\sum_{u<R}U_N^{-u}HU_N^u$, and $k_R=\sum_{u<R}g\circ F^u$, exchanging orientation if needed. The fixed area-preserving Anosov map $F$ has its genuine mixing Markov code/geometric potential $\varphi$ for area, as used in [TRACE416](physical_parametric_eigenphase_transport.md). The Hölder norms of all the lifted $g$ in this unit ball have a common bound: the coding map is fixed Hölder and the original $C^1$ norm is bounded. On a fixed small complex Hölder-norm neighborhood of $\varphi$, the classical Ruelle simple leading eigenvalue is analytic with bounded first two derivatives on a smaller ball. This follows by the resolvent projection on a single isolating circle and its convergent Neumann series for sufficiently small potential-norm perturbations. Real Hölder Gibbs constants and cylinder sum-variations are uniform on the same small ball (the spectral projection, its positive eigenfunction bounded away from zero, and bounded Hölder distortions are continuous there). Thus, for all such $g$ and small real $|z|\le z_0$,
$$
       \int e^{zk_R}\,dm\le C e^{R(P(\varphi+zg)-P(\varphi))}\le C e^{C R z^2}.                \tag{3}
$$
Only the potential changes in this estimate, not the classical map or the reference area law. The first pressure derivative is $\int g\,dm=0$.

Use the native ordinary torus logarithmic Egorov estimate (`native_polynomial_commutant_gap.md`, (Q2); [Nonnenmacher, §5.2(3)](https://arxiv.org/pdf/1004.4964)), and the two-symbol first-order Weyl product and normalized trace estimates. All require only finitely many input derivatives for the fixed-order errors below; choose $r\ge3$ above their maximum, including the chain-rule and product losses. Derivatives of $g\circ F^u$ through every one of these fixed orders grow $\le Ce^{Cu}$ uniformly on the $C^r$ unit ball. Consequently $\|K_R-\operatorname{Op}_N(k_R)\|\le C N^{-1}e^{CR}$ and each generator has norm $O(R)$, the latter by comparison with $K_R$. Duhamel gives the corresponding exponential comparison at $|z|\le z_0$ with an extra $e^{CR}$. To compare $e^{z\operatorname{Op}(k_R)}$ to $\operatorname{Op}(e^{zk_R})$, differentiate $e^{(1-t)z\operatorname{Op}(k_R)}\operatorname{Op}(e^{tzk_R})$ for $0\le t\le1$. Its derivative is bounded by $O(N^{-1}e^{CR})$ via the first-order product error: $\|k_R\|_\infty=O(R)$ and all needed derivatives of $e^{tzk_R}$ are $O(e^{CR})$ by the finite chain rule. The normalized torus trace equals the area integral up to the same power estimate by Fourier tails. Reducing $c$ once for this *fixed* calculus yields, for some $\eta>0$ independent of $f,z$,
$$
                 N^{-1}\operatorname{Tr}e^{z K_R}\le C e^{C Rz^2}+O(N^{-\eta}).              \tag{4}
$$
This is the actual single-map version of the established trace-pressure argument in TRACE416. The logarithmic torus quantum variance technique is also due to [Schubert](https://doi.org/10.1007/s00023-008-0395-3); it is not claimed new.

Join any $b_0,b_1$ by $b(t)=b_0+t(b_1-b_0)$; put $d_0=\|b_1-b_0\|_{C^r}$ and $f=(b_1-b_0)/d_0$ for $d_0>0$. At each $t$, an eigenvector of $W(b(t))$ is an approximate eigenvector of the one $U_N$, with error $CS/N$ at its own phase. Put $B_t=\operatorname{Op}_N(b(t))$. The direction-one angular generator after factoring out $Sd_0/N$ is exactly
$$
             C_f(t)=\int_0^1 e^{iu S B_t/N}\operatorname{Op}_N(f)e^{-iu S B_t/N}\,du,
$$
not the unconjugated operator in general. It differs from $\operatorname{Op}_N(f)$ by $O(S/N)$ in norm, since the finite Fourier norms are uniformly bounded. Telescoping the quasimode condition for $u<R$ therefore gives, uniformly in each vector,
$$
 \left|\langle C_f(t)-m_f I\rangle- R^{-1}\langle K_R\rangle\right|\le C R S/N.            \tag{5}
$$
For every orthonormal eigenbasis and all $|\lambda|\le z_0\sqrt R$, convexity of the scalar exponential in the spectral measure, (4) with $z=\lambda/\sqrt R$, and (5) imply
$$
 N^{-1}\sum_j e^{\lambda\sqrt R\langle C_f(t)-m_f I\rangle_j}\le C e^{C\lambda^2} .        \tag{6}
$$
The error prefactor is at most $\exp(C R^2 S/N)=1+o(1)$. The real variable $L_j=\sqrt R\langle C_f(t)-m_f I\rangle_j$ is deterministically bounded by $K\sqrt R$ with a fixed $K$. Chernoff using both signs and $\lambda=c_1 u$ with $c_1$ sufficiently small gives $\Pr_j(|L_j|>u)\le C e^{-c_2u^2}$ for *all* $u$ (the tail is empty past $K\sqrt R$). Here and below $\Pr_j$ simply means counting uniform actual level indices, not introducing a random map. Thus the corresponding empirical exponential square moment is uniformly bounded.

Globally order the eigenphases of each $W(b)$ in radians by the unique consecutive length-$N$ block of the ordered periodic multiset lifts whose sum is $A(0)+(S/N)\operatorname{Tr}\operatorname{Op}_N(b)$. This is an exact lift of $\arg\det W(b)$; moving the cyclic cut forward one place changes the sum by precisely $2\pi$, including coincident endpoints. It yields the initially chosen lift at zero and is locally continuous, indeed locally Lipschitz by a spectral cut avoiding the eigenvalues and the local Hermitian logarithm. This avoids global eigenvector charts and any topological ambiguity. On each one-dimensional segment finite-dimensional Hermitian analytic diagonalization of the local logarithm supplies differentiable phase branches; ordering merely permutes their derivatives almost everywhere. Each unfolded derivative is $S d_0\langle C_f(t)\rangle/(2\pi)$ in a suitable orthonormal eigenbasis, even at persistent degeneracies, and (6) holds in every such basis. Jensen along the segment for the convex exponential square, then the instantaneous bound, shows that for all $b_0,b_1$
$$
 N^{-1}\sum_j\exp\left\{a R\frac{|Y_j(b_1)-Y_j(b_0)|^2}{S^2 d_0^2}\right\}\le C .          \tag{7}
$$
Zero-length increments are exactly zero. Working first with smooth endpoints suffices; finite-$N$ continuity extends (7) to the $C^r$ closure. While normalized difference directions need not have bounded $C^{r+2}$ norm, (3)–(6) require only $C^r$ for them. The background $b(t)$ only needs its bounded $C^r$ norm. This point is essential when taking fine nets.

## Simultaneous all-function control by finite nets

We give the entropy/chaining step explicitly; it is a standard method, cf. S. Dirksen, [*Tail bounds via generic chaining*](https://arxiv.org/abs/1309.3522). In the $C^r$ metric the class has nets of radius $0<\epsilon\le1/2$ with
$$
       \log \mathcal N(\epsilon)\le C_r\epsilon^{-1}\log(2/\epsilon).                      \tag{8}
$$
Indeed take a periodic mesh of side $c\sqrt\epsilon$ (two physical dimensions), and quantize every Taylor jet through order $r+1$ at every mesh site with step $c_r\epsilon$. Two functions with the same code have $C^r$ distance at most $\epsilon$: for each derivative of order $\le r$, Taylor expansion to one order below $r+2$ at the nearest node has remainder $O_r(\epsilon)$; each rounded coefficient difference is $O_r(\epsilon)$. The number of sites is $O(\epsilon^{-1})$ and each bounded scalar jet entry has $O(1/\epsilon)$ possible codes. Choose one actual function per occupied code, and pass to closure or slightly enlarge radii. Thus the class is compact in $C^r$, since that Banach space is complete and the class was closed.

Let $T_l$ be nets at scale $2^{-l}$, with the first scale covered by a single center 0 up to a harmless fixed factor. For a finite collection of $M$ index-variables satisfying (7) at distance $\le u$, their maximum has $L^p(j)$ norm at most $C(S/\sqrt R)u(\sqrt{\log(2M)}+\sqrt p)$, by the union bound on their Gaussian tails and integration. No independence is assumed. Chain each $b$ through a nearest net point $\pi_l(b)$; for every finite $N,j$, $Y_j(\pi_l(b))\to Y_j(b)$ by continuity, and estimates are uniform over all edges. At scale $l$ all used edges have length $O(2^{-l})$ and count at most $|T_l||T_{l-1}|$. Minkowski, (8) and $\sum_{l\ge1}2^{-l}\sqrt{2^l(1+l)}<\infty$ give
$$
        \|D_j\|_{L^p(j)}\le C(S/\sqrt R)(1+\sqrt p),\qquad p\ge1.
$$
The all-$p$ bound gives (1) by expanding the exponential square and using $k!\ge(k/e)^k$, or by optimizing Markov's inequality. For two points of distance at most $h$ start at the dyadic scale $2^{-l_0}\asymp h$. Their two $l_0$-net points are at distance $O(h)$; at most $|T_{l_0}|^2$ such pairs occur. Add both finer chain tails. The geometric series from $l_0$ costs $C\sqrt{h\log(2/h)}$ in the entropy term and $Ch\sqrt p$ in the moment term. This gives (2). The supremum is measurable without any new randomness: $j$ ranges over a finite set and the function index is compact separable.

## Critical full-field tightness and weak subcritical stability

For $f$ Lipschitz supported on $[-T,T]$ define $\omega_j(h)=\sup_{\|b-c\|\le h}|Y_j(b)-Y_j(c)|$. A periodized label can affect one of these two evaluations only if its initial position is within $T+D_j$ of the common origin, independently of the direction or choice of $b,c$. Summing all translates and integrating that single origin yields
$$
 \mathbb E_X\sup_{\|b-c\|\le h}|\Xi_N^b(f)-\Xi_N^c(f)|
 \le 2\operatorname{Lip}(f)N^{-1}\sum_j (T+D_j)\omega_j(h) .                              \tag{9}
$$
Apply empirical Cauchy, (1) and (2) at $p=2$. At critical $S\le A\sqrt{\log N}$ the right side is $O_{A,f}(\sqrt{h\log(2/h)})$, independently of $N$. The expected number of periodized labels ever visiting $[-T,T]$ is bounded by $2T+2N^{-1}\sum_jD_j=O_{A,T}(1)$, counting even initially remote sweepers. Markov at each integer $T$ gives simultaneous compact containment in the space of locally finite point measures (choose a summable failure budget and local count bounds). For a countable compactly supported Lipschitz determining family, (9), finite truncation of the standard weighted vague metric, and Markov give uniform stochastic equicontinuity on $\mathcal B$. Compact domain, compact containment and Arzelà–Ascoli imply tightness of the entire critical fields; the continuous sample fields at fixed $N$ follow from the finite sorted lift. For subcritical $S=o(\sqrt{\log N})$, replace $\omega_j(h)$ by $D_j$ when comparing all parameters to the origin and use (1) to obtain the uniform $o(1)$ limit in probability. At any deterministic chosen symbol the scalar centering does not change one marginal with Haar origin; if the symbol itself depends on the origin, the pathwise assertion is for the **centered** processes as defined. No claim is made for nonsmooth arbitrary matrices.
