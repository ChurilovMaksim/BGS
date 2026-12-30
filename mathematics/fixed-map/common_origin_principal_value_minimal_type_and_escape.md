# The hard principal value, minimal entire type, and its Cauchy escape under one origin

**Scope.** This strengthens the [one-origin secular-lift theorem](common_origin_secular_lift_and_cauchy_escape.md) without changing its earlier proof. The first part concerns *every* stationary random point measure on the line with finite mean intensity, including arbitrary local multiplicities or infinite count variance. The second concerns entire compact-open limits of genuine deterministic unitary determinants under one common origin. It identifies exactly the exponential type lost or gained in the limit; it does not assert that the physical limit exists, is Sine, or has uniformly integrable pair counts.

## Statement

Let $X$ be a translation-stationary locally finite point measure with finite intensity. Work on an ergodic component, writing $\rho$ for its point intensity; equivalently the statements are almost sure with the random component intensity substituted for $\rho$. At the ordinary origin there is no atom almost surely. With multiplicities included, the genuine **hard, symmetrically truncated** limits
$$
 A_X=\lim_{T\to\infty}\sum_{0<|x|\le T}\frac1x,\qquad
 P_X(z)=\lim_{T\to\infty}\prod_{0<|x|\le T}(1-z/x)                              \tag{1}
$$
exist almost surely, the product locally uniformly on the whole plane. They do not require variance estimates, integrability of absolute reciprocal sums or separately numbered positive and negative zeros. As a centered scalar, $A_X$ has Cauchy law of width $\pi\rho$ on that component (a point mass at zero when $\rho=0$). The hard product is normalized by $P_X(0)=1$. For every compact $K\subset\mathbb C\setminus\mathbb R$,
$$
 \sup_{z\in K}\left|\frac1T\log|P_X(Tz)|-\pi\rho|\operatorname{Im}z|\right|
           \longrightarrow0.                                                       \tag{2}
$$
Its exponential type $\limsup_{T\to\infty}T^{-1}\log\max_{|z|=T}|P_X(z)|$ is exactly $\pi\rho$. Among **all** entire functions of finite exponential type with precisely the given zero divisor and value one at zero, $P_X$ uniquely minimizes this type. More precisely, every such function is $e^{az}P_X(z)$ for one complex $a$, and its type is
$$
 \left[(\operatorname{Re}a)^2+(\pi\rho+|\operatorname{Im}a|)^2\right]^{1/2}.          \tag{3}
$$
The empty zero set gives $P_X=1$. No real-axis pointwise log-growth assertion at or near the zeros is implicit in (2), and no Cartwright logarithmic-integral claim is made.

Now let $U_N$ be any deterministic unitary with multiplicities, $s$ uniform in $[0,N)$, and
$$
 Q_N(z)=\frac{\det(I-e^{2\pi i(s+z)/N}U_N^*)}{\det(I-e^{2\pi i s/N}U_N^*)},
 \qquad C_N(z)=e^{-i\pi z}Q_N(z).
$$
The real entire $C_N$ has type **exactly $\pi$ at every finite dimension**. Suppose the corresponding unfolded and periodically repeated zero process converges in law to the above ergodic $X$, of intensity $\rho\le1$. Then
$$
 C_N\ \Longrightarrow\ C(z)=e^{-Dz}P_X(z),\quad
 D\ \perp\ X,\ D\sim\mathrm{Cauchy}(0,\pi(1-\rho)),\quad
 \operatorname{type}(C)=\sqrt{(\pi\rho)^2+D^2}.                                    \tag{4}
$$
In particular
$$
 \Pr(\operatorname{type}(C)>\pi)=\frac{\arccos\rho}{\pi}.                           \tag{5}
$$
The order of limits matters: this is a property of the *entire limiting function*, not convergence of the finite types, which are always $\pi$. The two diagonal rays already read both the local intensity and any missing real slope: if $l_\pm(T)=T^{-1}\log|C(T(\pm1+i))|$, then
$$
 \frac{l_+(T)+l_-(T)}{2}\to\pi\rho,\qquad
 \frac{l_-(T)-l_+(T)}{2}\to D .                                                     \tag{6}
$$
For nonergodic limits of the determinant, (1)–(3) and (6) remain componentwise, and the type is given by the same pathwise expression with component intensity and invariant $D$; a universal unconditional independent Cauchy drift or probability (5) is **not** asserted there. In the actual $U_N=e^{iN10^{-80}A_N}M_N$ this is necessary if a claimed ergodic limit holds. In particular Sine2 forces the unique minimal-type real entire lift; equality of type alone is not sufficient for Sine2 (a uniform-origin lattice also has type $\pi$).

## 1. Why the symmetric hard cutoff exists, including for unbounded counts

A direct route explicitly checks the endpoint needed here. On the probability space of configurations let $T_1$ translate the sample by one, and $f=X([0,1))\in L^1$. The two-sided ergodic Hilbert transform theorem of Cotlar, directly proved in K. Petersen, [*Another proof of the existence of the ergodic Hilbert transform*](https://doi.org/10.1090/S0002-9939-1983-0691275-2), Proc. AMS **88** (1983), 39–43, opening Theorem, gives almost-sure convergence of $\sum_{1\le |k|\le m} f(T_1^kX)/k$ for an invertible measure-preserving transformation and **integrable**, not necessarily bounded or $L^2$, $f$. See also the author's [lectures, Theorem 2.6](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2018/04/lecturespdf.pdf). Take the translation convention $f(T_1^kX)=X([k,k+1))=:n_k$. For $|k|\ge2$, replacing $1/k$ for a point $x\in[k,k+1)$ by $1/x$ incurs at most $2/k^2$ per point; $\sum_{|k|\ge2}n_k/k^2<\infty$ almost surely by finite expectation. The finitely many central bins cause no trouble, since zero is not an atom. The discrepancy for a variable hard radius instead of paired complete bins is $o(1)$: $n_{\pm k}/k\to0$ almost surely, by the first Borel--Cantelli lemma since $\sum_k\Pr(n_{\pm k}>\epsilon k)<\infty$ follows from the one common integrable marginal. No independence is needed. This proves existence of $A_X$.

A useful independent route for circular-limit inputs uses only their already established stationary lift and the Aizenman--Warzel theorem, no ergodic Hilbert-transform input. Let $H$ be the median-centered stationary Herglotz lift of the preceding secular theorem with base $X$, real value $h_X$ at zero, and $H(z)=h_X+\sum[(x-z)^{-1}-x^{-1}]$. By [Aizenman–Warzel](https://arxiv.org/abs/1312.7769), Lemma 2.5 and Theorem 5.5 on each component, $H(iY)\to i\pi\rho$; the real part of this high-height limit is the center of the spatial Cauchy law, fixed to zero, not a tacit principal-value convention. Therefore
$$
 \sum_x\frac{Y^2}{x^2+Y^2}\frac1x=h_X-\operatorname{Re}H(iY)\to h_X.                \tag{7}
$$
Let $\mu_Y=Y^{-1}\sum_x\delta_{x/Y}$. By the ergodic theorem for the counting measure on the given component the two one-sided linear densities are $\rho$, so $\mu_Y\to\rho\,dt$ vaguely and the number of points in $[-r,r]$ is $O_X(1+r)$. The difference of the hard reciprocal sum and the left side in (7) equals $\int g(t)d\mu_Y(t)$ with
$$
 g(t)=\big[\mathbf1_{|t|\le1}-(1+t^2)^{-1}\big]/t,\quad g(0)=0 .
$$
This is bounded, continuous except at $\pm1$, and $O(|t|^{-3})$ at infinity. Vague convergence and a uniform dyadic tail bound from the linear count bound yield convergence of the integral to $\rho\int g=0$ by oddness. This proves the *hard* sum equals $h_X$; only after this argument is it legitimate to identify the two gauges. Conversely the general stationary-process construction below gives the same center without first assuming a circle approximation.

## 2. The canonical scalar and its law

Since $\sum_{|x|>1}x^{-2}<\infty$ almost surely, the genus-one product $W_X(z)=\prod(1-z/x)e^{z/x}$ is well defined and (1) equals $P_X=e^{-A_X z}W_X$. Its negative logarithmic derivative is
$$
 H_X(z)=A_X+\sum_x[(x-z)^{-1}-x^{-1}]
       =\lim_{T\to\infty}\sum_{|x|\le T}(x-z)^{-1}
$$
locally uniformly off the poles. For each fixed real $t$, re-centering the symmetric cutoff at $t$ changes the last sums by $o(1)$: only points in boundary strips of bounded width at $\pm T$ enter, with mass $o(T)$ by the unit-bin Borel--Cantelli estimate. The same holds simultaneously for bounded $t$. Thus the meromorphic Herglotz field is translation-covariant and stationary in law, not just its derivative. Its representing spectral measure is $X$. Its boundary values are real at all regular real sites.

The high-height center is zero also directly: if $S(r)=\sum_{|x|\le r}1/x\to A_X$, integration by parts of $\int [r^2/(r^2+Y^2)]dS(r)$ gives
$$
 \operatorname{Re} H_X(iY)=A_X-\int_0^\infty S(r)\frac{2rY^2}{(r^2+Y^2)^2}\,dr\to0.
$$
The kernel has integral one and its mass escapes every fixed bounded interval as $Y\to\infty$; $S$ is bounded with the indicated limit. The imaginary part is $\int(1+t^2)^{-1}d\mu_Y(t)\to\pi\rho$, by the same density and dyadic tails. Aizenman--Warzel's stationary boundary Cauchy theorem now gives $H_X(0)=A_X\sim\mathrm{Cauchy}(0,\pi\rho)$ conditionally on the base component. For $\rho=0$ the configuration is empty almost surely by positivity. This use of stationarity neither implies independence of higher boundary values nor permits replacing the field by independent scalar Cauchy samples.

## 3. Uniform off-axis growth, all directions of type

For $z$ in a fixed compact subset $K$ of the open upper and lower half planes, write the real logarithm of the modulus of the symmetric product as $T\int\log|1-z/t|\,d\mu_T(t)$ with the symmetric cutoff understood. On $\epsilon\le |t|\le M$ the integrands form an equicontinuous bounded family for $z\in K$; cutoff boundaries have zero limiting Lebesgue mass. Vague convergence is therefore uniform in $z$. For $|t|<\epsilon$ the kernel is bounded in absolute value by $C_K+|\log|t||$ if $\epsilon$ is small, because the imaginary parts on $K$ stay away from zero. Using the smallest nonzero distance of a point from zero, local finiteness, and the pathwise bound $n(r)=X([-r,r])\le C_X(1+r)$, summation by parts gives
$$
 \limsup_{T\to\infty}\int_{|t|<\epsilon}(1+|\log|t||)d\mu_T(t)
       \le C_X\epsilon(1+|\log\epsilon|).
$$
For example the logarithmic part is bounded by $T^{-1}n(\epsilon T)|\log\epsilon|+T^{-1}\int_{r_0}^{\epsilon T}n(r)dr/r$, where $r_0>0$ is any fixed radius with no points closer than $r_0$. For $|t|>M>2\max_K|z|$, the kernel is $-\operatorname{Re}z/t+O_K(t^{-2})$. The leading term integrates to $-\operatorname{Re}z\sum_{|x|>MT}1/x$ in the symmetric sense and vanishes as $T\to\infty$ for fixed $M$, uniformly over $K$. The remainder is uniformly $O_X(1/M)$ for large $T$ by the linear count bound. This establishes uniform convergence to the symmetric Lebesgue integral $\rho\int_{\mathbb R}\log|1-z/t|dt$.

That integral is $\pi\rho|\operatorname{Im}z|$ after restoring the density factor: for $z=u+iv$, its derivative in $u$ on $[-M,M]$ is an endpoint log ratio tending to zero, uniformly on compact sets with $v\ne0$. At $u=0$ use integration by parts in $\int_0^\infty\log(1+v^2/t^2)dt=\pi|v|$. This proves (2). To handle the real-axis part of the maximum modulus, the exact finite products in (1), and hence their limit, obey $|P_X(x+iy)|\le |P_X(x+iy')|$ whenever $|y|\le|y'|$, at fixed real $x$. This monotonicity uses all zeros real and is not a claim about a real-axis logarithm at zeros. For $z$ on the unit circle, replace $|\operatorname{Im}z|<\epsilon$ by $\epsilon$ in this upper bound. Apply the uniform off-axis convergence to the resulting compact set, keeping the elementary exponential $e^{aTz}$ evaluated at the *original* $z$. Then send $\epsilon\downarrow0$. A matching lower bound follows along each off-real ray, and by approximation to any maximizing ray. The maximum over $u^2+v^2=1$ of $\operatorname{Re}(a(u+iv))+\pi\rho|v|$ is the right side of (3). Thus (3) really is a global type statement, not an extrapolation from vertical rays. By Hadamard factorization, any finite-exponential-type entire function with this divisor and value one at zero has exactly the same genus-one factors times $e^{bz}$ for a single complex $b$; this standard order-at-most-one case includes the finite or empty divisor. Formula (3) shows uniqueness of the minimizer even at zero density.

## 4. Circular intensity loss and sharp controls

A product of $N$ shifted sines (normalized at zero) gives $C_N$. Equivalently its finite exponential sum has frequencies from $-\pi$ to $\pi$ inclusive, with nonzero extreme coefficients by unitarity, so its type is exactly $\pi$. The one-origin secular theorem gives $C=e^{-(h_X+D)z}W_X(z)$, $D$ independent of $X$ and Cauchy as in (4). Identification $h_X=A_X$ above gives the claimed factorization and (3) gives its type. For $0\le\rho<1$ the event of strictly exceeding $\pi$ is $|D|>\pi\sqrt{1-\rho^2}$. The Cauchy tail is $(2/\pi)\arctan\sqrt{(1-\rho)/(1+\rho)}=\arccos(\rho)/\pi$; for $\rho=1$ the inequality is never strict. The diagonal-ray identities follow directly from (2) with the actual factor $e^{-Dz}$.

* A lattice of spacing $1/\rho$ with uniform shift has normalized sine as its minimal function and zero asymptotic real center. A completely collapsed unitary spectrum has the empty local limit and a real limit $e^{-Dz}$ with $D\sim\mathrm{Cauchy}(0,\pi)$; exactly half the limiting functions have type above $\pi$. A deterministic circle with an equally spaced bulk of $\lfloor\rho N\rfloor$ points and the rest at one macroscopic phase realizes every intermediate $\rho$ in (4); its local grid offset equidistributes under the uniform origin, while the collapsed site disappears locally. The theorem supplies the escaped drift and its independence, not a postulated noise source.
* The *balanced cutoff* in (1) is essential for canonical centering. If the deterministic cutoffs are $[-aT,bT]$ instead, $a,b>0$ fixed, the reciprocal sum changes by $\rho\log(b/a)$ from (1), by the two one-sided densities and summation by parts on fixed-ratio shells. The product then acquires $e^{-\rho\log(b/a)z}$. This is a deterministic normalization effect, not the random circle intensity loss.
* Mere existence of equal deterministic densities without stationarity or a centered lift does **not** establish hard reciprocal convergence. Start with all nonzero integers and add the positive points $\lfloor j\log(j+1)\rfloor+1/3$, $j\ge3$. Both one-sided linear densities remain one, while the added reciprocal series diverges by comparison to $\sum 1/(j\log j)$. Thus neither an elementary density argument nor an arbitrary principal-value prescription replaces the actual convergence proof.

**Attribution and boundary.** Cotlar's two-sided ergodic theorem, stationary Herglotz Cauchy laws, genus-one products, and classical growth theory are pre-existing, not claimed as new. The conclusions here combine a variance-free hard point-process normalization with the exact native one-origin determinant lift, yielding a pathwise minimal entire type, an explicit random type defect and a two-ray slope readout. The observables (5)–(6) concern a weak spectral limit and subsequent growth in the complex variable; they neither determine pair-moment uniform integrability nor establish the fixed-phase BGS form factor.
