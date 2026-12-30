# The two tails of the invariant secular drift recover the exact missing macroscopic measure

**Theorem.** Consider any joint one-origin microscopic point/Herglotz limit of deterministic circular spectra with macro probability $\mu=f\,da+\mu_s$ in turns. The macro origin $A$ is uniform in $da$, not in $\mu$. Write $H(w)=i\pi\int (\zeta+w)/(\zeta-w)\,d\mu(\zeta)$ and $H^*(a)=h(a)+i\pi f(a)$ at its almost-everywhere finite boundary. On the limiting stationary component let $D$ be its real invariant center and $R$ its nonnegative spatial point intensity. Use $m(a)=\mathbb E[R\mid A=a]\le f(a)$ and $W=D-h(A)$. No ergodicity, bounded heights or additional moments are assumed.

For **each sign separately**, the following are weak convergences of finite measures on the macro circle:
$$
\begin{split}
 x\Pr(A\in da,\ \pm D>x)&\ \Longrightarrow\ \mu(da)-m(a)\,da,\\
 x\Pr(A\in da,\ \pm W>x)&\ \Longrightarrow\ (f(a)-m(a))\,da,\\
 x\,1_{\{\pm h(a)>x\}}\,da&\ \Longrightarrow\ \mu_s(da).                         \tag{1}
\end{split}
$$
Here $x\to\infty$ **after** the microscopic limit. In particular extreme invariant shifts of either sign locate exactly the missing measure, including singular mass invisible in any pointwise-a.e. conditional formula. One may integrate over continuity sets of the limiting measure; arbitrary Borel sets are not asserted. If that measure has positive mass, division by its total describes the limiting conditional law of the macro tag seen on the sign-specific extreme event. The third line is the classical Hilbert-transform phenomenon; the first two extend it to an invariant center correlated with random microscopic intensity and shape.

On one conull set of macro tags, for both signs,
$$
 \lim_{x\to\infty}x\Pr(\pm(D-h(a))>x\mid A=a)= f(a)-m(a).                         \tag{2}
$$
The mean of $n$ iid samples of this **conditional** residual converges in law without further centering to a centered Cauchy of scale $\pi(f(a)-m(a))$, the point mass at zero when that scale vanishes. These iid samples describe a domain of attraction of the *one* limiting marginal; they are not independent physical origins or independent levels of a spectrum. The symmetric truncated residual expectation tends to zero conditionally, even when its ordinary expectation does not exist.

If $m(a)=f(a)$ and $\mathbb E[R^2\mid A=a]<\infty$, then conditional on this $a$ the ordinary second moment exists and
$$
 \mathbb E[D-h(a)]=0,\qquad
 \mathbb E[(D-h(a))^2]=\pi^2\operatorname{Var}(R),\qquad
 \operatorname{Cov}(D,R)=0.                                                         \tag{3}
$$
This is orthogonality and an exact variance, not independence. If $m(a)<f(a)$, both conditional one-sided first absolute moments of the residual diverge, regardless of how bounded $R$ is. At equality $m=f$ the $o(1/x)$ tails alone do **not** imply integrability; an explicit realizable example is given below. No lower bound on $f$ is needed.

## An elementary one-sided characteristic-function lemma

For a finite positive measure $\lambda$ on the real line let $\phi(t)=\int e^{ity}d\lambda(y)$. Suppose
$$ \phi(t)=M+ibt-c|t|+o(|t|),\qquad M=\lambda(\mathbb R),\ b\in\mathbb R,\ c\ge0. $$
Then $x\lambda((x,\infty))$ and $x\lambda((-\infty,-x))$ both tend to $c/\pi$, and $\int_{|y|\le x}y\,d\lambda(y)\to b$. Here is a proof also covering $c=0$. Put $\lambda_x(E)=x\lambda(xE)$. For a smooth compact test $g$ supported off zero use $\widehat g(t)=\int e^{-itu}g(u)\,du$. Fourier inversion gives
$$ \int g\,d\lambda_x=(2\pi)^{-1}\int\widehat g(t)x(\phi(t/x)-M)\,dt. $$
The integrand is dominated by $C|t\widehat g(t)|$, using the small-argument estimate and the trivial $2M$ bound outside it. The limit of the $ibt$ term is $b g'(0)=0$. The identity $|t|=\pi^{-1}\int(1-\cos(tu))u^{-2}\,du$ shows that the remainder tends to $(c/\pi)\int g(u)\,du/u^2$, by Fubini, Fourier inversion and $g(0)=0$. For uniform tail control average $M-\Re\phi(s/y)$ on $-1\le s\le1$: $1-\sin u/u$ is bounded below strictly positively on $|u|\ge1$. Thus $y\lambda(|v|>y)\le C$ for large $y$ and, after increasing the constant, for all $y>0$. This gives $\lambda_x(|u|>L)\le C/L$, local compactness off 0 and hence weak convergence on each tail past a fixed positive threshold with zero limiting boundary mass. This proves the two one-sided limits, not just their sum.

Finally $x\Im\phi(1/x)-\int_{|v|\le x}v\,d\lambda(v)$ is $\int[\sin u-u1_{|u|\le1}]d\lambda_x(u)$. At infinity use the $C/L$ estimate; near 0 the integrand is $O(|u|^3)$ and the same tail bound implies its integral over $|u|\le\delta$ is $O(\delta^2)$ by layer cake. On intervening compact annuli its limiting integral vanishes by oddness of the integrand against the symmetric measure (its only discontinuities, at $\pm1$, have zero mass). The left sine term tends to $b$. This proves the asserted symmetric principal expectation without taking either positive or negative infinite expectations separately.

## Conditional and tagged proofs

The macroscopic secular theorem gives on one conull set, simultaneously for $t\ge0$ by continuity,
$$ \mathbb E[e^{itD-\pi t R}\mid A=a]=e^{it h(a)-\pi t f(a)}. $$
At fixed $a$, $m(a)<\infty$. Therefore for $t\downarrow0$,
$$ \mathbb E[e^{itW}\mid a]=e^{-\pi t f(a)}+\mathbb E[(1-e^{-\pi tR})e^{itW}\mid a]
   =1-\pi(f(a)-m(a))t+o(t),                                                        \tag{4}
$$
by domination after division by $t$ by $\pi R$. Negative $t$ follows by conjugacy. The lemma gives (2) and the symmetric truncated mean. Taking the $n$th power of the characteristic function at $t/n$ proves the iid-average statement. For the second line of (1) apply the same calculation with a nonnegative continuous tag weight $p(A)$, now using $\int f\,da\le1$ and $\mathbb E R\le1$ for domination. No pointwise tail bound uniform in $a$ has been assumed or inferred.

For the uncentered $D$ there is an extra term, essential for singular $\mu$. First take $p$ a nonnegative real trigonometric polynomial. Write $L_p(K)$ for integration of its boundary values against $p$ for a bounded analytic disk function $K$; it is a linear combination of **finitely many** Taylor coefficients of $K$. For $H$ itself, possibly not bounded, define $L_p(H)$ by the same coefficient functional, equivalently $\lim_{s\uparrow1}\int p(a)H(se^{2\pi ia})da$. Its imaginary part is $\pi\int p\,d\mu$ by the Poisson formula; denote its finite real part by $b_p$. It need not equal a Lebesgue integral of $p h$. The bounded analytic functions $e^{itH}$ have radial boundary $e^{it h-\pi t f}$. The finite Taylor coefficients can be differentiated at $t=0$ on any strict subdisk by Cauchy's formula, so
$$ \int p e^{it h-\pi t f}da=L_p(e^{itH})=\int p\,da+itL_p(H)+O_p(t^2). $$
Adding the term $\mathbb E[p e^{itD}(1-e^{-\pi tR})]=\pi t\mathbb E[pR]+o(t)$ shows that the characteristic function of the $p$-weighted $D$ law is
$$ \int p\,da+i b_p t-\pi\bigg(\int p\,d\mu-\mathbb E[pR]\bigg)|t|+o(|t|).          \tag{5}
$$
The coefficient of $-|t|$ is nonnegative because $m\,da\le\mu$. The lemma gives the first line of (1) for $p$ and gives additionally
$$ \lim_{x\to\infty}\mathbb E[p(A)D\,1_{|D|\le x}]=b_p.                            \tag{6}
$$
Real trigonometric tests of either sign follow by adding constants. Taking $p=1$ bounds the masses of the nonnegative sign-tail measures, so uniform approximation establishes (1) for all continuous tags; no extension of the unbounded signed observable (6) to arbitrary continuous $p$ is claimed. Apply exactly the same coefficient argument to $D=h(A),R=f(A)$, for which the conditional analytic identity is an identity of deterministic functions. This proves the third line of (1), with $\mu-f\,da=\mu_s$. The first two lines are measure identities; they do not assert independence of the two sources of extreme shifts.

At a saturated tag take real parts before expanding any unknown real-shift moment:
$$ \mathbb E[e^{-\pi tR}(1-\cos(tW))]=\mathbb E[e^{-\pi tR}]-e^{-\pi t f}.
$$
If $\mathbb E R^2<\infty$, the right side is $t^2\pi^2\operatorname{Var}(R)/2+o(t^2)$. Fatou on the nonnegative left side divided by $t^2$ gives $\mathbb E W^2<\infty$ with the corresponding upper bound. Dominated convergence using $(1-\cos(tW))/t^2\le W^2/2$ gives equality. Now both $W$ and $R$ have finite second moments, so expand $\mathbb E e^{it(W+i\pi R)}=e^{-\pi t f}$ to order two. The integral Taylor remainder after the linear term is bounded by $t^2|W+i\pi R|^2/2$ since $R\ge0$. Comparing the imaginary parts of the coefficients yields $\mathbb E W=0$ and $\mathbb E[WR]=0$. This proves (3). For example, a uniform local count-square bound at finite $N$ implies no loss in the global first count, so $\mu_s=0$ and $m=f$ almost everywhere, and $\mathbb E R^2<\infty$ by conditional Jensen on stationary components of $X$. It does not imply $R=f(A)$ almost surely.

## Saturation need not give an ordinary first moment

Use normalized turns $b\in(-1/2,1/2]$. Fix $0<\delta<1/8$ and let $g(b)=c_0+c_1 1_{(0,\delta)}(b)/(b\log^2(1/b))$ with $c_0,c_1>0$ chosen so $\int g=1$. It is a strictly positive integrable probability density. Its Herglotz boundary $H_g^*=k+i\pi g$ defines a Jensen law in $\overline{\mathbb H}$ at $i\pi$: for a bounded continuous subharmonic test use the circular sub-mean inequality on strict radii and bounded convergence. Thus under uniform macro the complete joint realization theorem realizes $D=k(B),R=g(B)$ with independent uniform auxiliary $B$ and, for example, a conditionally uniform translated lattice of intensity $R$. In particular $\mathbb E R=1$. No moment of $k$ was presumed in the realization.

At $b=-x<0$ sufficiently small the constant part of the density has zero real boundary transform. The remaining cotangent kernel $\pi\cot(\pi(u+x))$ is positive on the whole support; on $0<u<x$ it is at least $c/x$ for a fixed positive $c$. Hence
$$ k(-x)\ge {c'\over x}\int_0^x {du\over u\log^2(1/u)}
             ={c'\over x\log(1/x)} . $$
Its positive part is not integrable. Both tails in (2) are nevertheless $o(1/x)$ and its symmetric truncated mean tends to zero. This also precludes an ordinary first moment inferred simply by differentiating an unbounded-characteristic integrand at $t=0$.

**Prior work and scope.** The deterministic Hilbert-transform singular tail is classical; compare [A. Poltoratski, B. Simon and M. Zinchenko, *The Hilbert transform of a measure*, arXiv:0811.0791v2](https://arxiv.org/abs/0811.0791), equations (1.8) and (5.4) for related real-line normalizations and weak localization. The elementary Fourier argument above establishes the circle constants and two-sided-to-one-sided passage directly; no unverified Tauberian or independent-drift theorem is assumed. The new comparison is with the **latent** invariant center after random component intensity is removed, with its tagged missing measure, principal mean and sharp saturated variance. For the native tower the known Haar macro law makes the first two localizations agree, but its microscopic target, its intensity loss and its signed $-4/3$ are not determined here.
