# Explicit finite sine-kernel calibration of the native one-bit test hierarchy

The one-bit absolute-slope theorem can be tested without first computing the law of an infinite random meromorphic function. We give native bounded intersection observables, a countable complete set of target values, and an explicit deterministic sine-kernel integral approximating each target. Its error bound is for the **reference calculator**, not a rate of convergence for the native tower.

## Rational spatial intersections suffice

Let $A_N(t)={\bf1}\{|2L'(2\pi t/N)|<N\}$ be the original finite flat spectral-slope bit. For each fixed finite tuple of rational offsets $\mathbf t=(t_1,\ldots,t_q)$ define
\[
        p_N(\mathbf t)=\frac1N\int_0^N\prod_{j=1}^q A_N(x+t_j)\,dx .                       \tag{1}
\]
All the reads share the same origin. Angle counting, curvatures, and aperture randomization are absent. For the canonical sine cotangent field $C$ of the preceding intrinsic peak theorem, put $p_*(\mathbf t)=\Pr(|C(t_j)|<1\text{ for all }j)$. Then
\[
       \Xi_N\Rightarrow\mathrm{Sine}_2\quad\Longleftrightarrow\quad
             p_N(\mathbf t)\to p_*(\mathbf t)\text{ for every finite rational tuple}.        \tag{2}
\]
Indeed every finite mask has precisely $N$ up and $N$ down transitions per period, since the finite cotangent decreases strictly from $+\infty$ to $-\infty$ in each gap. Consequently for a uniform $X$,
\[
      \mathbb E_X|A_N(X+t+h)-A_N(X+t)|\le2|h|.                                             \tag{3}
\]
It is at most the expected number of transition points in an interval of length $|h|$, also when that interval wraps. The sine mask $(|C|<1)$ has the same bound since its two level sets each interlace the sine points and have intensity one. In the forward direction the canonical cotangent field convergence holds at any fixed deterministic positions almost surely avoiding poles and thresholds; their probabilities are zero by stationarity of these locally finite sets. Thus the bounded products converge in expectation. In the reverse direction, all finite-dimensional binary probabilities on rational grids follow from (1) by inclusion–exclusion. Riemann sums on rational grids approximate compact smooth occupation integrals in $L^1$, uniformly in $N$, by (3) and the uniform continuity of the test; the same holds for the limiting mask. Hence their joint laws converge, giving the local occupied-measure convergence required for the proven one-bit inverse. Alternatively a countable weighted sum of the absolute errors in (1), with summable strictly positive weights, is a single metric vanishing exactly in (2). The $q=1$ comparison is always equality $1/2$ and has no discriminating power.

## A finite Fredholm integral with an explicit reference error

For $T\ge\max_j|t_j|$, choose $R\ge2(1+T)$ and $I=[-2R,2R]$. Let $\chi(u)=1$ on $|u|\le1$, $2-|u|$ on $1<|u|<2$, and zero outside. At its finitely many singular arguments any value can be used in the bounded exponential below. Put
\[
 h_{R,\mathbf s}(x)=\exp\!\left(\frac{i\chi(x/R)}\pi\sum_{j=1}^q \frac{s_j}{t_j-x}\right)-1,
 \qquad K(x,y)=\frac{\sin\pi(x-y)}{\pi(x-y)},\quad K(x,x)=1,
\]
\[
 \mathcal D_R(\mathbf s)=\det_{L^2(I)}(I+M_{h_{R,\mathbf s}}K_I),\qquad
 J_R(\mathbf t)=\frac1{(2\pi)^q}\int_{\mathbb R^q}\prod_{j=1}^q\left[\frac{2\sin s_j}{s_j}e^{-s_j^2/(2R^2)}\right]\mathcal D_R(\mathbf s)\,d\mathbf s .      \tag{4}
\]
The integrand may be complex but the answer is real in $[0,1]$. A completely explicit bound is
\[
           |p_*(\mathbf t)-J_R(\mathbf t)|\le q(1+4/\pi)(97+9T^2)^{1/3}R^{-2/3}.           \tag{5}
\]
It is intentionally conservative, uniform in the locations inside the stated box without any minimum separation, and makes no complexity-efficiency claim.

**A smooth-tail estimate at real arguments.** For the sine process define the actual finite sum $C_R(t)=\pi^{-1}\sum_x\chi(x/R)/(t-x)$. Almost surely no sine point is exactly at a fixed $t$. Although both $C(t)$ and $C_R(t)$ may have heavy tails, their **difference**, which uses only $|x|>R$, satisfies
\[
                 \mathbb E|C(t)-C_R(t)|^2\le(96+9T^2)/R^2 .                               \tag{6}
\]
We give the normalization details because a bare $1/x$ is not integrable. For real compact bounded $f$, the sine one- and two-point densities and $\int |K(u,0)|^2du=1$ give
\[
 \operatorname{Var}\sum f(x)=\tfrac12\int_{\mathbb R}|K(u,0)|^2\|f(\cdot+u)-f\|_2^2du\le2\|f\|_2^2.         \tag{7}
\]
The sine integral is equivalently Plancherel for the indicator of $[-1/2,1/2]$. Thus the centered statistic extends by $L^2$ continuity to all real $L^2$ kernels, with (7). For $z=t+ih$, the real part of the symmetric smooth cutoff of $\pi^{-1}\sum_x(z-x)^{-1}$ tends to the centered $Q_h$ statistic, $Q_h(u)=u/[\pi(u^2+h^2)]$: its symmetric-cutoff mean tends to zero by pairing the two tails, and its centered kernel converges in $L^2$. The imaginary part tends to $-P_h*\Xi(t)$ with $P_h(u)=h/[\pi(u^2+h^2)]$. This is precisely the canonical upper-half-plane cotangent field, because the previously used subtractions $(Q_h-Q_H)$ have zero integral and $\|Q_H\|_2\to0$. At a fixed real $t$ match the difference relative to $i$ by the absolutely integrable tail of $(t-x)^{-1}-(i-x)^{-1}$; the finitely many central terms are almost surely finite. Thus the same symmetric cutoff defines the canonical real field, not a drifted solution.

Its tail test is $f(x)=(1-\chi(x/R))/[\pi(t-x)]$. The symmetric mean has absolute value at most $3T/R$: pairing $u,-u$ gives $2t/(t^2-u^2)$ for $u>R$. Hence $C-C_R$ is this mean plus the centered extension from (7). For $|u|>R$ one has $|t-u|\ge |u|/2$, and $|\chi'(u/R)/R|\le1/R$ only on $R<|u|<2R$. Direct integration gives $\|f\|_2^2\le8/R$, $\|f'\|_2^2\le64/R^3$ (weak derivative; the cutoff is Lipschitz). In (7) bound the translation norm by $|u|\|f'\|_2$ for $|u|\le R$ and $2\|f\|_2$ beyond. Using $|K(u,0)|\le1/(\pi |u|)$, the resulting variance is at most $96/R^2$. Smooth transition of the cutoff over a full scale is important to this estimate; no smoothness of the singular *core* is assumed. Adding squared mean gives (6).

**The threshold and Fredholm steps.** The one-point law of $C(t)$ is standard Cauchy: take deterministic simple sine-approximating circles and pass their exact finite harmonic-measure Cauchy law to the local field limit. Its density at any point is at most $1/\pi$. Let $Z_j$ be auxiliary independent standard real Gaussians, independent of the sine points, used only inside this reference computation. For any one coordinate, an incorrect bit after replacing $C(t_j)$ by $C_R(t_j)+Z_j/R$ requires either $\bigl||C(t_j)|-1\bigr|\le\delta$ or a displacement of at least $\delta$. Its probability is bounded by $4\delta/\pi+(97+9T^2)/(R^2\delta^2)$ by (6) and Chebyshev; no independence between the far tail and the true bit is needed. Take $\delta=(97+9T^2)^{1/3}R^{-2/3}$ and use the union bound. The success probability of all the smoothed finite bits is exactly (4): the Fourier transform of the indicator of $[-1,1]$ smoothed at Gaussian scale $1/R$ is $2(\sin s/s)e^{-s^2/(2R^2)}$, and the characteristic function of the finite vector $C_R(t_j)$ is $\mathcal D_R$. For the last identity expand $\prod_{x\in\Xi\cap I}(1+h_{R,\mathbf s}(x))$ by subsets; the defining sine factorial densities give its absolutely convergent integrals with $k$-th term $\frac1{k!}\int_{I^k}\prod_a h(x_a)\det[K(x_a,x_b)]dx$. Absolute interchange follows from $|h|\le2$ and $0\le\det K\le1$ by the Fourier Gram representation. This is the displayed Fredholm determinant; it has modulus at most one as a characteristic function. No numerical evaluation of a singular infinite product enters (4)–(5).

**Explicit finite truncations.** Restrict each frequency to $|s_j|\le S$ with $S\ge R\ge2$. Define $B_R=12+4\log R$ and $E_{R,S}=4(R/S)^2\exp[-S^2/(2R^2)]$. Indeed the $L^1(ds)$ norm of $2(\sin s/s)e^{-s^2/(2R^2)}$ is at most $B_R$ by splitting at $1$ and $R$; the discarded tail is at most $E_{R,S}$ by elementary integration. Truncate the above Fredholm series at $k=K_0$ with $K_0+2>8R$. In addition to (5), the two discarded contributions have absolute sum at most
\[
 (2\pi)^{-q}\left[qB_R^{q-1} E_{R,S}+B_R^q\frac{(8R)^{K_0+1}}{(K_0+1)!}\frac1{1-8R/(K_0+2)}\right].
\]
The resulting expression consists entirely of bounded integrals on compact real boxes. On a given finite box they can be approximated deterministically: remove small neighborhoods of the finitely many $x_a=t_j$ hyperplanes (the integrands have known uniform bounds there) and use ordinary quadrature on the remaining piecewise smooth compact domain. Coincident integration nodes are not a singularity of the continuous sine Gram kernel. In particular (2) is a hierarchy with independently calculable reference values, not an instruction to use native output to fit or train its own reference. The bounds can be impractical at high order or high precision.

**Dependency and scope.** The one-bit tomography and intrinsic real cotangent normalization are the two preceding project results; the only additional random-matrix identity used is the *defining* sine-kernel determinantal correlation formula, with all transform estimates proved above. No new external named theorem is imported. Native multi-offset intersection limits are not evaluated and the original fixed-physical microscopic conjecture remains open.
