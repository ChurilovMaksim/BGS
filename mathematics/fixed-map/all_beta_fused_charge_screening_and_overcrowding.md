# Fused-charge screening: uniform many-point correlations and sharp overcrowding for every Sine beta law

**Model and scope.** Fix $\beta>0$, $\lambda=\beta/2$. Unfold the circular beta ensemble of size $n$ to circumference $n$, hence intensity one; its line limit is unit-intensity Sine$_\beta$. Let $I=[0,b]$, $0<b\le b_0<\infty$, $C_I$ its count. The window may shrink arbitrarily. Below, $k\to\infty$; all bounds are uniform over $n\ge k$, except where the infinite process or a fixed $b$ is explicitly specified. No external-priority claim is made. Neither the finite circular beta ensembles nor Sine$_\beta$ are assumed to describe the actual BGS spectrum.

Write $G_j=\Gamma(1+\lambda j)$, $c_k=\prod_{j=0}^{k-1}G_j/G_{j+k}$,
$$
 A_k=(2\pi\lambda)^{\lambda k(k-1)}G_1^k c_k,
 \qquad J_{b,k}=\int_{I^k}|\Delta(y)|^{2\lambda}dy
 = b^{k+\lambda k(k-1)}\prod_{j=0}^{k-1}
 \frac{G_j^2 G_{j+1}}{\Gamma(2+(k+j-1)\lambda)G_1} .                    \tag{1}
$$
The coordinates of flat Jacobi$_{\beta,k}(I)$ have labeled density $|\Delta(y)|^\beta/J_{b,k}$. Let $v(y)=k^{-1}\sum(y_a-\bar y)^2$. The following three statements hold for **every** $\beta>0$.

1. The ordered factorial densities of Sine$_\beta$ admit on $I^k$ the uniform relative form (essential uniformity away from repeated arguments)
$$
 \rho_k(y)= A_k |\Delta(y)|^\beta
 \left\{e^{-\beta\pi^2 v(y)/4}+O_{\beta,b_0}(k^{-1/5})\right\}.       \tag{2}
$$
Globally on the line, $\rho_k(y)\le A_k|\Delta(y)|^\beta$ a.e., including for bounded $k$. The expression in braces in (2) is bounded away from zero for all sufficiently large $k$.
2. The exact and at-least counts have the same **multiplicatively sharp** asymptotic, uniform over $0<b\le b_0$:
$$
 \Pr(C_I=k)\sim\Pr(C_I\ge k)\sim
 e^{-\beta\pi^2 b^2/32}\,A_k J_{b,k}/k! .                         \tag{3}
$$
Conditionally on $C_I=k$, the full configuration law converges in TV to flat Jacobi$_{\beta,k}(I)$. Given exactly $k$, the probability of *any* other point in $[-\kappa k,b+\kappa k]\setminus I$ tends to zero exponentially in $k$ for every $0<\kappa<2/(\pi e)$. This is a sufficient empty-halo radius, not an optimal radius assertion. For fixed $b$,
$$
 -\log\Pr(C_I\ge k)=\lambda k^2\{\log k+\log[8/(\pi b)]-3/2\}+O_{\beta,b}(k\log k). \tag{4}
$$
3. Finite-size versions hold all the way to saturation $k=n$, without taking the bulk limit first: in (2) replace $A_k$ by $A_{n,k}$ in (5) and $1/4$ by $1/4-k^2/(12n^2)$. In (3) replace $A_k$ by $A_{n,k}$ and $1/32$ by $1/32-k^2/(96n^2)$. The same TV and halo assertions hold uniformly for $n\ge k$; take the actual short arc and its neighboring measured arcs modulo $n$. At $k=n$ the exterior is empty identically. These are ensemble statements, not typical finite self-sampling rates for $\beta\ne2$.

## Exact constants and the merged charge

The density of labeled C$\beta$E with respect to normalized circular Lebesgue product is $|\Delta(e^{i\theta})|^\beta/Z_n$, $Z_n=G_n/G_1^n$. Put $m=n-k$. With the other $m$ angles $\theta_j$, consider the **fused measure** $\mu_0$ proportional to $|\Delta(e^{i\theta})|^{2\lambda}\prod_j|1-e^{i\theta_j}|^{2\lambda k}$, and $\mu_s$ its circular translate by $s$. For $s_a=2\pi(y_a-\bar y)/n$, $\sum_a s_a=0$, define
$$
 D_{n,k}(y)=\mathbb E_{\mu_0} P_s,\quad
 P_s=\prod_{a,j}\left|\frac{\sin((\theta_j-s_a)/2)}{\sin(\theta_j/2)}\right|^\beta .
$$
Hölder gives $\mathbb E_{\mu_0}[1_E P_s]\le\prod_a\mu_{s_a}(E)^{1/k}$ for **any** event $E$, so $0\le D_{n,k}\le1$. This shifted-event bound is critical; a probability estimate under the fused measure alone does not bound the contribution of the unbounded likelihood ratio on bad spectra.

The Morris integral relative to $Z_m$ gives the fused one-point moment $\prod_{j=0}^{m-1}G_{j+2k}G_j/G_{j+k}^2$. Cancelling equal gamma factors gives
$$
 A_{n,k}=\frac{(n)_k}{n^k}(2\pi/n)^{\lambda k(k-1)}G_1^k c_k
       \frac{\prod_{j=n+1}^{n+k-1}G_j}{\prod_{j=n-k+1}^{n-1}G_j},              \tag{5}
$$
where $(n)_k=n!/(n-k)!$, empty products are one, and $k\ge1$. Thus for all arguments on one unwrapped interval the unfolded factorial density equals $A_{n,k}|\Delta(y)|^\beta D_{n,k}(y)$ times $\prod_{a<c}|\operatorname{sinc}(\pi(y_a-y_c)/n)|^\beta$, with $\operatorname{sinc}(z)=\sin(z)/z$. Formula (5) follows also for $m<k$ by writing each product in prefix products; at fixed $k$ the gamma ratio asymptotics give $A_{n,k}\to A_k$. For $k<n$,
$$
 \frac{A_{n,k+1}/A_{n,k}}{A_{k+1}/A_k}
  =(1-k/n)\frac{G_{n+k}}{G_{n-k}(\lambda n)^{2\lambda k}}\le e^2,
 \quad \frac{A_{k+1}}{A_k}=(2\pi\lambda)^{2\lambda k}G_1\frac{G_k^2}{G_{2k}G_{2k+1}} .   \tag{6}
$$
Indeed the digamma obeys $\psi(z)\le\log z$ by Jensen for a gamma random variable of shape $z$. Integrate on $[1+\lambda(n-k),1+\lambda(n+k)]$ and use concavity of log about its midpoint. This proves (6) even close to saturation.

## Ward identity and concentration of the fused susceptibility

Let $M_s=\sum_j\csc^2((\theta_j-s)/2)$, $M=M_0$, $u_j=\cot(\theta_j/2)$, $T=\sum u_j$, $H=\sum u_j^2=M-m$. For $2\lambda k>1$,
$$
 \mathbb E M=\frac{2\lambda k\,m(m+2k)}{(2k+1)(2\lambda k-1)}.                  \tag{7}
$$
To see this, integrate the directional divergences of the vectors with $j$th component $T$ and $u_j$, respectively. The total angular derivative cancels the pair interactions in the first identity. In the second, $(u_j-u_l)\cot((\theta_j-\theta_l)/2)=-(1+u_ju_l)$ and $\sum_{j<l}u_ju_l=(T^2-H)/2$. The two resulting linear equations are
$$
 2\lambda k\,\mathbb E T^2=m+\mathbb E H,\quad
 (2\lambda k+\lambda-1)\mathbb E H=m+\lambda m(m-1)+\lambda\mathbb E T^2 .
$$
Eliminate $\mathbb E T^2$ to obtain (7). For rigor these integrations may be done in each coordinate on the full torus cut at the anchor and the other coordinates, before symmetrizing the pair terms. At an ordinary collision the density vanishes as distance$^{2\lambda}$ and its first derivative is locally integrable. At the anchor even the worst single derivative has power $2\lambda k-2>-1$; the flux vanishes there. For absolute integrability of an unpaired derivative with a collision singularity when $2\lambda<1$, away from anchor this follows by integrating the lone factor $|\sin((\theta_j-\theta_l)/2)|^{2\lambda-1}$. Near anchor any cotangent is absorbed by its own anchor weight since $2\lambda k>1$, leaving the same integrable difference. All remaining positive-power sine factors are bounded. This justifies Fubini, including multiple collisions.

On the convex chamber $0<\theta_1<\cdots<\theta_m<2\pi$ the negative logarithm of the density has Hessian at least $(\lambda k/2)\operatorname{diag}(\csc^2(\theta_j/2))$: each pair interaction adds a positive rank-one term. The Brascamp–Lieb variance inequality on a convex domain for $M$ gives
$$
 \operatorname{Var} M\le\frac{2}{\lambda k}\mathbb E\sum_j\csc^2(\theta_j/2)\cot^2(\theta_j/2)
 \le\frac{2}{\lambda k}\mathbb E M^2 .                                             \tag{8}
$$
Use smooth Lipschitz truncations of $M$ and dominated convergence; $\mathbb E M^2<\infty$ if $2\lambda k>3$ since $M^2\le m\sum\csc^4$. Thus $\operatorname{Var} M\le 2(\mathbb E M)^2/(\lambda k-2)$ for large $k$. For $m=0$ take $M=0$. In particular, uniformly in $n\ge k$,
$$
 \mathbb E\left|\frac{kM}{n^2}-\frac{1-(k/n)^2}{2}\right|=O_\beta(k^{-1/2}).       \tag{9}
$$
This is the concentration that supplies the order-one screening constant instead of merely a two-sided bound.

## Uniform desingularization of the split charge

Write $K=k^{1/5}$ and $E=\{M>K n^2/k\}$. By (7), $\mu_0(E)=O_\beta(1/K)$. More importantly, uniformly for $|s|\le 2\pi b_0/n$, $\mu_s(E)=O_{\beta,b_0}(1/K)$: on $M_s\le K n^2/(4k)$ each nonempty denominator $|\sin((\theta_j-s)/2)|\ge 2\sqrt{k/K}/n$. Adding a shift of absolute size at most $\pi b_0/n$ changes this sine by at most half its magnitude for large $k$, implying $M\le4M_s$. Apply Markov to $M_s$ under its own translate, then use the shifted-event Hölder inequality to bound $\mathbb E_{\mu_0}[1_E P_s]=O(1/K)$ uniformly in the whole vector of split charges. An empty environment gives the same conclusion directly.

On $E^c$ all sine denominators remain comparable along every shift segment. For $f(\theta)=\log|\sin(\theta/2)|$, $f''=-\csc^2(\theta/2)/4$ and $|f'''|\le C|\csc(\theta/2)|^3$. Centering cancels every first derivative. Consequently,
$$
 \log P_s=-\frac{\beta}{8} M\sum_a s_a^2
       +O_{\beta,b_0}(k n^{-3}M^{3/2})
 =-\frac{\beta\pi^2}{2}\frac{kM}{n^2}v(y)+O_{\beta,b_0}(K^{3/2}/\sqrt k).
$$
Exponentiation is stable because the main exponent is nonpositive. Dropping $E$ for the bounded comparison exponential costs $O(1/K)$; its expectation differs from replacing $kM/n^2$ by its limiting constant in (9) by $O_{\beta,b_0}(k^{-1/2})$. Hence
$$
 D_{n,k}(y)=\exp[-\beta\pi^2(1-k^2/n^2)v(y)/4]+O_{\beta,b_0}(k^{-1/5}).          \tag{10}
$$
The sinc product contributes log $-\beta\pi^2 k^2 v(y)/(6n^2)+O_{\beta,b_0}(k^2/n^4)$ using $\sum_{a<c}(y_a-y_c)^2=k^2 v(y)$. This proves the claimed finite factorial formula, with the coefficient interpolating from $1/4$ to $1/6$ at saturation. For the infinite formula, at each fixed $k$ first let $n\to\infty$ in the two-sided measure inequalities; do **not** substitute a growing $k$ in a fixed-order bulk convergence. The known point-process convergence suffices here: the factorial integrals of bounded continuous compactly supported tests are uniformly integrable from the finite global upper bounds of orders $1,\ldots,k+1$ on that compact. These imply a uniform $(k+1)$st moment of the local count. Ordered factorial sums are continuous at a simple limiting configuration for continuous tests (use inclusion–exclusion on equality of labels or label the points on a slightly larger continuity interval). This proves the infinite upper density and (2) as a.e. measure inequalities. Homogeneity and absolute continuity allow endpoints in count statements.

## Jacobi concentration, exact counts, and the empty halo

For flat Jacobi$_{\beta,k}([0,1])$, $v\to 1/8$ in probability. Here is a short check independent of integrable probability. Set $x_i=(1+\cos\theta_i)/2$, $m_j=k^{-1}\sum_i\cos(j\theta_i)$. Then $v=[(1+m_2)/2-m_1^2]/4$. The equilibrium arcsine measure $\nu(dx)=dx/(\pi\sqrt{x(1-x)})$ has constant logarithmic potential $-\log4$ on $[0,1]$: this follows by uniform $\theta\in[0,\pi]$ and $\int_0^{2\pi}\log|1-e^{iv}|dv=0$. Jensen applied to the integral under $\nu^{\otimes k}$ gives $\log J_{1,k}\ge-\beta\binom{k}{2}\log4-O(k)$ since $\int|\log(d\nu/dx)|d\nu<\infty$. Conversely $|1-e^{iv}|\le r^{-1/2}|1-r e^{iv}|$ for $0<r<1$. Factoring $|x_i-x_j|=|1-e^{i(\theta_i-\theta_j)}||1-e^{i(\theta_i+\theta_j)}|/4$, expand the two regularized logarithms in their absolutely convergent cosine series. One gets
$$
 \log|\Delta(x)|\le \binom{k}{2}(-\log4-\log r)-k^2\sum_{j\ge1}r^j m_j^2/j + k\log(1/(1-r)).
$$
On $|v-1/8|>\delta$, either $|m_1|$ or $|m_2|$ is bounded below by a positive constant depending on $\delta$. Choose and fix $r$ sufficiently close to one to outweigh the $-\log r$ term. The bad probability is $O_\delta(e^{-c_\delta k^2})$. This implies $\mathbb E|v-1/8|=o(1)$ and, after scaling, $\mathbb E|v-b^2/8|=o_{b_0}(1)$ uniformly in $b$. Setting $r=1-1/k$ without the bad event also gives $\log J_{1,k}=-\lambda k^2\log 4+O_\beta(k\log k)$.

Write $S_k=\mathbb E\binom{C_I}{k}$. The factorial-density formula integrated over $I^k/k!$ and that Jacobi concentration give the right side of (3) and its finite companion as a relative asymptotic for $S_k$ (the displayed exponential is uniformly bounded below). The probability law of a random labeled $k$-subconfiguration under the factorial-size-weighted measure, i.e. the normalized factorial measure, has its density relative to Jacobi proportional to $\exp[-\beta\pi^2(1/4-k^2/(12n^2))v]+O(k^{-1/5})$; this converges in $L^1$ to its normalizing constant, uniformly. Use $1/n=0$ for the infinite process. It remains to justify the distinction between factorial weighting and actual exact counts. Since $\binom{h}{k}\le(k+1)\binom{h}{k+1}$ for $h\ge k+1$, the normalized factorial contribution with extras is bounded by $(k+1)S_{k+1}/S_k$. By (2), its finite companion, the uniform lower bound on $S_k$, the global upper and $J_{b,k+1}/J_{b,k}\le b^{1+\beta k}$, this ratio is at most
$$
 C_{\beta,b_0}\, b^{1+\beta k} A_{k+1}/A_k=\exp[-\beta k\log k+O_{\beta,b_0}(k)]
$$
as an **upper bound** (small $b$ can only help), by (6) and Stirling. For $k=n$ the ratio is zero. This proves the count and exact conditional TV assertions, by removing the vanishing normalized mass of configurations with extra labels. The at-least probability is squeezed between the exact probability and $S_k$.

For fixed $b$, put $P(k)=\sum_{j<k}\log G_j$. Integral comparison and Stirling give $P(k)=\lambda k^2(\tfrac12\log k+\tfrac12\log\lambda-\tfrac34)+O_\beta(k\log k)$. In (1), $\log c_k=2P(k)-P(2k)$, and $\log J_{b,k}=[k+\lambda k(k-1)]\log b-\lambda k^2\log4+O_\beta(k\log k)$. Combining yields (4).

For the halo, count the expectation of $\binom{C_I}{k}C_{[-\kappa k,b+\kappa k]\setminus I}$ by the $(k+1)$-st factorial measure. Integrating out the outside position, the global upper bound yields at most $(A_{n,k+1}J_{b,k}/k!)\,2\kappa k\,(b+\kappa k)^{\beta k}$, with $A_{k+1}$ in the limit. The earlier uniform lower for $\Pr(C_I=k)$ and (6) show the conditional probability of an extra point is at most a constant times $k(b+\kappa k)^{\beta k} A_{k+1}/A_k$. Stirling gives $\log(A_{k+1}/A_k)=\beta k[-\log k+1+\log(\pi/2)]+O_\beta(\log k)$; hence it is at most $\exp\{\beta k\log(\pi e\kappa/2)+O_{\beta,b_0,\kappa}(\log k)\}$. The intervals projected on the finite circle do not overlap for large $k$ since $2\kappa<1$ and $k\le n$. This proves the asserted halo. No statement about its endpoint or a sharp phase transition is made.

## Consequence for one deterministic record and comparison with previous results

For the common-origin metric (one unit of mismatch for unequal counts, otherwise the ordered maximal displacement clipped at one) and fixed $p\ge1$ of the companion one-spectrum theorem, every Sine$_\beta$ now satisfies its density/tail hypotheses with $a=\lambda,\gamma=2$. For the **infimum over all single $N$-label spectra**, the sharp coefficient of $-\log W_p$ on $(\log N)^{2/3}(\log\log N)^{1/3}$ is $(3/2)^{2/3}(\lambda/p)^{1/3}$. Its second-order law is $-\log\inf W_p^p=\lambda s^2(u-1/2)+O_{\beta,b,p}(s\log s)$, with $A_b=\log(8/(\pi b))-3/2$, $u=W_0((3p\log N/(2\lambda))e^{3A_b+3/2})$, $s=(3p\log N/(2\lambda u))^{1/3}$. Indeed (4) has precisely the $O(k\log k)$ error used by the companion saddle; the density upper on $I$ has $\log^+\|\rho_k\|_\infty=O_{\beta,b}(1)$ for large $k$ by (1). The companion finite-template lower and count-adaptive construction, now minimizing $\lambda k^2(\log k+A_b)+p\log N/k$, prove both bounds. This concerns an optimal comparison spectrum, not a convergence assertion for the native BGS spectrum or quenched C$\beta$E beyond the separately proved $\beta=2$ case.

**Dependency and scope ledger.** Morris' circular Selberg integral ($a=b=\lambda k$ and 0, real positive $\lambda$) and the ordinary flat Selberg integral give (1),(5). See the derivation and precise domains in Forrester–Warnaar, [*The importance of the Selberg integral*](https://people.smp.uq.edu.au/OleWarnaar/pubs/Selberg_review.pdf), (1.1),(1.17)–(1.18); their (4.12) already gives the **fixed-order, small-separation** circular fused coefficient. This does not supply the uniform growing-order screening correction in (2). The convex-domain variance inequality in (8) is Brascamp–Lieb, [*On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems*](https://doi.org/10.1016/0022-1236(76)90004-5), also proved directly on a convex domain by Bobkov–Ledoux, [*From Brunn–Minkowski to Brascamp–Lieb*](https://www.math.univ-toulouse.fr/~ledoux/BrunnMinkowski.pdf), §2,(1.5). The only bulk-limit input is Valkó–Virág, [*Operator limit of the circular beta ensemble*](https://arxiv.org/abs/1710.06988), Corollary 2, with a $2\pi$ rescaling to unit intensity. Holcomb–Valkó, [*Overcrowding asymptotics for the Sine_beta process*](https://arxiv.org/abs/1506.07117), Theorem 1, proves the established leading $-(\beta/2)k^2\log k$; it is context, not needed as input here. Project TRACE1885 gives the $\beta=2$ infinite law by determinants and, more generally, compact-band DPPs. At $\beta=2$ the present constant reduces to $e^{-\pi^2b^2/16}$ as required, while the supplied halo radius improves $1/(\pi e)$ to $2/(\pi e)$. No claim is made for all DPPs at general beta, for the literal fixed coupling, or for the unrestricted signed residual.
