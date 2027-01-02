# The true unheated short spectrum through almost half the Lyapunov time from a rough nonlinear W6 calendar

Let $N=41^n$, $\tau=10^{-80}$, $H=\log(3+2\sqrt2)$, $L=\log N/H$. Take the original near-half hard-flag coefficient $B_m(d;r,s)$ of 1243d214 at the **long** physical clock $5N/4\le m\le7N/4$ and the concrete new observation interval
$$ I^\sharp=[.503 L,2L]\cap\mathbb Z,\qquad
 C^\sharp_{N,m}(d)=N^2\sum_{r,s\in I^\sharp}rs B_m(d;r,s). $$
At these actual untouched levels and clocks,
$$
 \boxed{\quad\sup_m\sum_{1\le d\le .49L} e^{d/500}
       \big|C^\sharp_{N,m}(d)-|\operatorname{Tr}U_N^d|^2\big|
           \ \longrightarrow\ 0 .\quad}                                    \tag{1}
$$
This strengthens the $d\le L/10$ readout in 0c3b4d90. The fractional powers below are uniform for all indicated slips, not a diagonal extraction with an unspecified slowly growing cutoff. They require the *nonlinear* double tiling of 4d36fddb: applying the previous pointwise bilinear approximation across this many short roots would not justify (1). We give a rough two-dimensional stationary-phase argument in the physically normalized chart. It uses no second derivatives of the chart density, which is only controlled in a Hölder norm. Neither existence of a separate random-matrix model nor a claim about the full canonical $J_2$ enters (1).

## 1. The principal rectangle of a terminal true root

Let $\alpha=.99$, $r_*=R_d(Y)>1$, $c=1-r_*^{-1}$ and $a_\pm(Y)>0$ be the true unstable outer displacements at terminal root $Y$. By exact finite summation by parts applied to 4d36fddb (3), the first physical moment $N\sum_{t\in I^\sharp}tG_{d,h}(t)$ equals the sum of the actual endpoint primitives with unit holonomy and stability prefactors, plus the two endpoint terms $(t_0-1){\cal P}_{X,N}(t_0)-t_1{\cal P}_{X,N}(t_1+1)$ for $t_0=\lceil .503L\rceil,t_1=\lfloor2L\rfloor$. These two terms are $O((1+\log N)N^{-.4920})$ per root by the full-face argument in 4d36fddb (4), since $v(t_1+1)\ll N^{-.999}$. The finite terminal reindexing at every $t$ in that source is exact for the nonlinear integrand. At any fixed terminal $Y$ the stable shells now fill positive and negative intervals with outer magnitudes $V_\pm$ and inner magnitudes $\delta_\pm$. Uniformly
$$
 N^{.49699}\ll V_\pm\ll N^{.49701},\qquad \delta_\pm\ll N^{-.999}.           \tag{2}
$$
This uses the one-step expansion bound at every root, the fixed positive upper/lower outer axis radii and bounded time rounding, not a single bare multiplier for the whole trajectory.

On these two intervals $y$ and $U=[-a_-(Y),a_+(Y)]$ the actual integrand, apart from the true imaginary correction, is
$$
 M(u,y)e(\epsilon\Phi(u,y)),\
 M=\sqrt{a_Y(u/r_*,y/N)a_Y(u,y/N)},\
 \Phi=\int_0^u\int_{y/r_*}^{y} a_Y(w,z/N)\,dz\,dw .                        \tag{3}
$$
Removing the imaginary insertion costs $O((V_++V_-)(1+\log N)/N)$ per terminal root: its current switch and the conjugate branch stay in bounded boxes as in 4d36fddb §2, so the exact two-sided defect has this uniform relative supremum before integrating. Ignoring the inner holes incurs $O(\delta_++\delta_-)$ by bounded area density. These bounds retain the physical phases until the precise comparisons used here.

## 2. Two longitudinal changes of variable, with the right Hölder norm

The elementary $|a_Y(w,z/N)-1|\le C |z/N|^\alpha$ follows from the value one on the unstable axis and bounded joint $C^\alpha$. Here is the stronger directional estimate needed at each $|y|\ge1$:
$$
 \|u\mapsto a_Y(u,z/N)-1\|_{C^\alpha(U)}
       \le C (|y|/N)^\alpha,\qquad y/r_*\le z\le y                         \tag{4}
$$
with signed endpoint ordering reversed for $y<0$, and also at $u/r_*$. A bare Hölder interpolation between the small sup norm and an order-one directional seminorm would *not* yield (4). Instead select the actual stable shell containing this $y$ at fixed $Y$. Its date $t$ and initial root $X=F^{-t}Y$ satisfy $v=N/R_t(X)\asymp |y|$, because the stable inner and outer radii are uniformly separated from zero and infinity. The inverse normalized chart transport along these same $t$ dates gives exactly
$$ a_Y(u,z/N)=a_X(u/R_t(X),\,z R_t(X)/N). $$
All its intermediate rectangles stay in the bounded boxes: the first axis decreases backwards from $U$, the second increases only to $O(1)$ as $|z|\le |y|$. The $C^\alpha$ seminorm in $u$ on the right is at most $C R_t(X)^{-\alpha}\le C(|y|/N)^\alpha$; its sup difference also follows from the value one on the stable axis at $X$. This works at the shell's edges by choosing either admitted side and for both signs; constants are independent of $d$ and $t$. Fill only $|y|<1$ by the simple joint sup bound, so no fictitious shell outside (2) is needed.

For $1\le |y|\le V_\pm$ fix the true $y$ and put $\xi=\Phi(u,y)/(c y)$. Its derivative is the average, over $z$ in the signed interval from $y/r_*$ to $y$, of $a_Y(u,z/N)$. By (4) it equals $1+O_{C^\alpha_u}((|y|/N)^\alpha)$ and is bounded below. The same directional bound applies to $M-1$, by positive bounded densities and the product rule for Hölder functions. The inverse change is uniformly Lipschitz, so the transformed amplitude is exactly $1+w(\xi,y)$ with $\|w(\cdot,y)\|_{C^\alpha}\le C(|y|/N)^\alpha$ on the *true transformed interval*. Integrating $w$ against $e(\epsilon c y \xi)$ gives $O(N^{-\alpha})$ for each such $y$, by a half-wavelength difference with the endpoint strips included. Integrating across the two $y$ intervals costs $O((V_++V_-)N^{-\alpha})$. This removes the factor of $|y|$ lost by pointwise Taylor expansion of a rapidly changing phase.

The constant term integrates in $\xi$ exactly. Its two hard faces give
$$
 \frac{e(\epsilon\Phi(a_+,y))-e(\epsilon\Phi(-a_-,y))}
      {2\pi i\epsilon c y}.
$$
At each signed outer endpoint $u_*\in\{a_+,-a_-\}$ straighten the second variable by $z_*=\Phi(u_*,y)/(c u_*)$. Throughout $|y|\le V_\pm$, including $|y|=1$,
$$
 z_*=y[1+O((|y|/N)^\alpha)],\qquad
 z_*'=1+O((|y|/N)^\alpha).
$$
For the derivative, integrate $a_Y(w,y/N)-r_*^{-1}a_Y(w,y/(Nr_*))$ from $0$ to $u_*$ and divide by $c u_*$. The sup estimate, uniform $c\ge4/5$ and outer endpoints bounded away from zero suffice. The map is strictly increasing with $z_*(0)=0$; no derivative of $a_Y$ is used. On $[1,V_+]$ or its negative companion,
$$
 dy/y=[1+O((|z_*|/N)^\alpha)]\,dz_*/z_*.
$$
The accumulated absolute error is $O((\max V_\pm/N)^\alpha)$ by integrating $x^{\alpha-1}/N^\alpha$. At the inner cut $|y|=1$ the new lower endpoint differs by $O(N^{-\alpha})$ from the original one; at the outer cut the new upper magnitude is comparable to $V_\pm$. Extending each now *linear* face integral outward to infinity costs $O(1/\min V_\pm)$ by Dirichlet because $|c u_*|$ is bounded below. We never split the two logarithmically singular face integrals at zero. On $|y|\le1$, use (3) directly: the difference from $\int_U e(\epsilon c u y)\,du$ is $O(N^{-\alpha})$ uniformly by the true sup density estimate, including the missing tiny stable holes as already accounted for.

Combining the low interval with these true upper/lower face calculations gives the improper Fourier integral on the entire real line of $\int_U e(\epsilon c u y)\,du$, already evaluated as $1/c$ by the two-sided Dirichlet tails and Gaussian regularization in 226ed1d8. The uniform per-terminal-root error for this integral is
$$
 O\big((1+V)N^{-\alpha}+(V/N)^\alpha+V_{\min}^{-1}
      +V(1+\log N)/N+\max\delta_\pm\big)=O(N^{-.4920}),
$$
where $V=\max V_\pm$, $V_{\min}=\min V_\pm$. The normalized charts may depend on the terminal root and the stable sign; the estimates never assume identical endpoint lengths for different signs or different roots.

## 3. Native fixed-strength square and the logarithmic range

Write $a=(H+10^{-5})/2$. Weighting by the true $A_Y(N)/\sqrt{R_d(Y)}$ and summing the rooted orbits (no prime-period divisor) now yields
$$
 \left|N\sum_{t\in I^\sharp}tG_{d,h}(t)-Z_{d,N}\right|
       \le C(1+\log N)\, e^{ad}N^{-.4920}
 \quad(1\le d\le .49L).                                                    \tag{5}
$$
The target orbit sum is the actual unmarked inverse action with determinant half-denominator, since $\sqrt{R_d}c=\sqrt{|\det(I-DF^d)|}$. Use bd53b09d (2) as in 4d36fddb §3: both actual lengths exceed half, the full $N^2$-rescaled per-entry remainder is $O(N^{-.51})$, $b_{m,h}=1+O(1/N)$. Multiplication by $rs$, summation over the block and the bounded prefactor change are harmless relative to (5); $|Z|\le C e^{ad}$. In particular the uncorrected classical target in the true square obeys, uniformly,
$$
 |C^\sharp_{N,m}(d)-|Z_{d,N}|^2|
 \le C(1+\log N)^4\big(e^{2ad}N^{-.4920}+N^{-.51}\big).
$$
This error remains $o(1)$ even after summing with weight $e^{d/500}$ throughout the stipulated range: $2ad\le .490004\log N$, $d/500<.000557\log N$.

Finally retain rather than discard the calibrated distinction from the *ordinary* quantum trace. The proof of 0c3b4d90 §1 gives the exact same mark-zero corrected vector bound for every $d\le CN$. Removing the true feedback phase costs $Cde^{ad}/N$ in the unnormalized zero coordinate also for $d\le .49L$, for which this is small. Hence its scalar modulus inequality (4) and the ensuing square estimate $C((d+1)e^{2ad}/N+[(2/5)e^a]^d)$ hold on our whole larger range, without applying a fixed-period stationary phase theorem at growing $d$. For each fixed $d$ separately the error between squares tends to zero by the actual odd stationary formula. The weighted geometric tail is summable since $e^{1/500}(2/5)e^a<1$, and the weighted first term sums to $o(1)$. Fix a finite prefix, take $N\to\infty$ there and then let the prefix grow. Together with the preceding uniform physical calendar estimate this proves (1). Any rank, exact-probe or phase-space experiment not already in these two prescribed native flags is absent. The statement recovers logarithmic ordinary spectral data; it neither reconstructs the full spectral measure nor resolves the Heisenberg-time BGS form factor.
