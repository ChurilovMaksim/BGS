# Two native hard-edge waves, and an exact short-trace criterion in the critical logarithmic chamber

Use bd53b09d and the normalized-chart/axis transfer of bb7a85f5, always on the **physical** fixed nonzero-$\tau$ model. Put $L_N=\log_\lambda N$, $t_1=o_1$, $t_2=o_0+d$, $E=t_1+t_2-d\ge0$. This proof does not need cancellation between different short anchors for its low-annulus bound.

**Two results.** (i) If $0\le t_1,t_2\le .74L_N$, the two prescribed native maximal-flag coefficient obeys $|S|\le C N^{-1.015}$ before the two free rotations. In particular its entire canonical chamber with bounded flag-label weights is $O(N^{-.01})$. This is an explicit lower-logarithmic region, not all $0<d\le1.48 L_N$ at arbitrary overhangs. Separately bb7a proves the upper chamber $1.55 L_N\le t_i\le100 L_N$, $d\le100L_N$. (ii) Even in the central **symmetric** schedule $d=2t$, $o_1=t$, $o_0=-t$, $.8 L_N\le t\le1.4 L_N$, the native coherent field is, to $O(N^{-.58})$, a finite-frequency **explicitly marked short trace** (7). Thus vanishing of the positive-weight, canonically summed symmetric prescribed-flag product is *equivalent* to an $o(N^{-1/2})$ bound on that single calibrated trace. We do not prove this last bound, discard its physical phase, infer an unmarked trace bound, or resolve the full critical cutoff.

## 1. Exact native rescaled geometry with a nearly flat longitudinal density

Keep $X=H\xi\in\mathrm{Fix}F^d$, $X_i=F^iX$, $r_s=J^u F^s$, $r=r_d(X)$, $j=\lfloor t/2\rfloor$. Use bb7a's normalized true product charts and $\alpha=.99$. All assertions below are valid also when the nonnegative integer $t$ is bounded: use charts on the **universal cover** containing the relevant fixed-size disks, not a single embedded torus chart. Briefly, the lifted stable/unstable foliations of fixed bounded length have unique global intersections by $H$ and their cone graphs. Holonomy on such a fixed-size box and its inverse are uniformly $C^{1,.995}$, by finitely many compact patches or the long-holonomy argument of 82698a05 §1 at a fixed radius. Normalize the two axes by integrating their strictly positive area densities; on any such bounded original box all chart and density bounds and inverse bounds remain uniform in the center by deck equivariance/compactness. Choose that fixed radius large enough for all the bounded intermediate bare rectangles, as their physical size is bounded by the equivariant near-identity lift of $H$. Source charts are translated to compatible lifts under iteration. Pulling back area on the two axes gives the *same* coordinate rules $(u,s)\mapsto(r_e u,s/r_e)$ on every such compatible rectangle; no extension to a universal torus coordinate is used.

Set
$$
 V=r_{t-j}(X_j)^{-1},\qquad U=r_j(X)^{-1},\qquad VU=r_t(X)^{-1}=l .
$$
In (2) of bb7a use rescaled variables $v=V a$, $s=U b$. For each of the two signs on either axis the permitted $a$ and $b$ are intervals of uniformly bounded length and with both endpoints' magnitudes bounded above and separated from zero. Denote the full two-sign sets by $I_u(X_t;c_d),I_s(X;c_d)$ with $c_d=(1-\lambda^{-d})^{-1}$. These are the individual physical signed fixed-scale intervals in bb7a (3), not merely their lengths. To keep their location as well as width, carry each axis endpoint relative to the zero axis; its normalized coordinate transforms by the *same* pure linear factor as lengths. For bounded $t<2a_0$, the fixed number $a_0$ of forward/backward steps used to put the ends in uniformly small charts in bb7a (3) can just be traversed in the opposite direction where necessary. All intermediate charts then have one fixed maximum size. In either case the signs, upper lengths, inner radii and interval widths are uniform by the two-sided continuous monotone axis labels at a fixed nonzero bare displacement.

Actual area invariance along $j$ steps gives the key exact sharpening
$$
 a_{X_j}(V w,U y)=a_X(lw,y)                                               \tag{1}
$$
for all bounded $w,y$ in the integration strips, with $a$ now the product chart density. Indeed pull the rectangle backward $j$ dates: its unstable size contracts by $r_j(X)$, its stable size grows by that same factor, with unit area Jacobian in normalized coordinates. The intermediate bare cross-rectangles all remain bounded (including the entire interval to either axis). Thus $a_X(0,y)=1$ gives sup error $O(l^\alpha)$ from one, and the same $O(l^\alpha)$ Hölder seminorm *in $w$* for $a_X(lw,y)-1$, uniformly in bounded $y$. This is stronger than the local isotropic $O(\lambda^{-.49t})$ in bb7a. It needs no mixed second derivative of an invariant density.

At fixed $a,b$ let $\phi$ be the true real ribbon area after division by $l$, with its value 0 when $a=0$. Up to a global orientation sign the exact formula is
$$
 \phi(a,b)=\int_0^a\int_{b/r}^b a_X(lw,y)\,dy\,dw,\qquad K=Nl.              \tag{2}
$$
This is bd53's actual strip-flux identity integrated from the stable axis, then (1), not a bare product-area replacement. A simultaneous time slide does not affect the short prequantum anchor. The amplitude relative to $r^{-1/2}l$ in these coordinates is
$$
        A(a,b)=\sqrt{a_X(la/r,b)\,a_X(la,b)}.                              \tag{3}
$$
The true $h$-dependent imaginary W6 insertion has modulus one and may in this **one-endpoint** estimate be replaced by 1 at absolute cost bounded by the positive majorant times $O(N^{-1}(d+t+\log N))$. This follows from full bd53 §3; it is not a first-order loss for a two-ended final sum when both one-endpoint estimates are small. The common diagonal real correction remains present later in (2) of bd53.

## 2. Integrate the hard face instead of differentiating the density twice

Write $c=1-1/r\ge 1-1/5$. For each fixed $b$ in one of the true sign intervals,
$$
 \partial_a\phi=bQ(a,b),\quad
 Q(a,b)=\frac1b\int_{b/r}^b a_X(l a,y)\,dy .
$$
The function $Q$ is positive, bounded above and below uniformly, and $Q-c$ has sup and $C^\alpha_a$ seminorm $O(l^\alpha)$ by (1). The same holds for $A-1$ in (3). Change variable $z=\phi(a,b)/b$; its derivative is $Q$, with uniformly Lipschitz inverse on the exact $a$ interval. Consequently the transformed amplitude is *exactly* $c^{-1}+w(z,b)$ where $\|w(\cdot,b)\|_{C^\alpha}\le C l^\alpha$. On an interval of bounded length the integral of $w(z,b)e(\pm K b z)$ is $O(l^\alpha(1+K)^{-\alpha})$ by translating by half a wavelength and including the two uncovered boundary strips; $|b|$ is separated from zero. This argument only uses one directional Hölder control.

For the constant term integrate in $z$ **exactly** when $K\ge1$. It produces two real edge terms with phases $\pm K\phi(a_*,b)$ at the two hard endpoints $a_*$ and amplitude proportional to $1/(Kb)$. There is no assumption of smoothing of those faces. The derivative in $b$ on each such boundary has a clean intrinsic sign:
$$
 \partial_b\phi(a_*,b)
  =\int_0^{a_*}\![a_X(lw,b)-r^{-1}a_X(lw,b/r)]\,dw
  =\int_{a_*/r}^{a_*}a_X(lw,b)\,dw .                                    \tag{4}
$$
The second equality uses $a_X(lw,b/r)=a_X(lw/r,b)$ under the true period-$d$ map in the same centered normalized chart. All relevant intermediate bounds still hold: over $0\le i\le d$, $r_i(X)/r_d(X)\le5^{-(d-i)}$; the bounded initial stable coordinate contracts, and the growing unstable coordinate never exceeds its bounded final value. A box large enough in physical coordinates is justified also directly by the original bare drift plus bounded equivariant $H$, as in §1. The derivative (4) has magnitude $\ge c_0|a_*|>0$ and uniformly bounded $C^\alpha_b$ norm. Changing variable to $\phi(a_*,b)$ and using the same fractional Fourier bound therefore costs $O(K^{-\alpha})$ on the smoothly bounded face amplitude $1/b$. Including its explicit prefactor gives $O(K^{-1-\alpha})$. For $K<1$ use the trivial constant bound. Summing finite sign choices,
$$
 \left|\int_{I_u\times I_s} A(a,b)e(\pm K\phi(a,b))\,da\,db\right|
 \le C\{(1+K)^{-1-\alpha}+l^\alpha(1+K)^{-\alpha}\}.                      \tag{5}
$$
The second term is always $\le N^{-\alpha}$ since $K=Nl$. No regularity of a sharp indicator, global integration by parts across cube lifts, or generic two-dimensional oscillatory theorem has been assumed.

Use bb7a's actual positive anchor weight sum $\le C\lambda^{d/2-t}e^{10^{-5}(d+t)}$ and $|\log r_t-t\log\lambda|\le10^{-5}t$. For $d,t\le100 L_N$, this proves the useful general low-side envelope
$$
 |G_{d,h}(t)|\le C N^{.004}\lambda^{d/2-t}
 \big[(1+N\lambda^{-t})^{-1.99}+N^{-.99}+N^{-1}\log(3N)\big].              \tag{6}
$$
For $t_1,t_2\le.74L_N$, $d=t_1+t_2-E\le1.48L_N$, so each bracket is $O(N^{-.5174})$. Multiplying (6) at the two genuine endpoints and using $\lambda^{d-t_1-t_2}=\lambda^{-E}\le1$ leaves $O(N^{-1.0268})$. On this chamber bd53's positive remainder is $O(N^{-2+.002}\operatorname{polylog}N)$ and the common real factor is bounded. This proves (i) with margin after all bounded label counts and actual clock normalization. For other positive-overhang pairs the minimum of (6), the positive bound, and bb7a (6) whenever $t\le d$ is valid separately at each end. This is not a uniform assertion in the uncovered central region.

## 3. The actual surviving finite-frequency short trace, not an unmarked scalar

By (1)–(3), $\phi=cab+O(l^\alpha)$ and $A=1+O(l^\alpha)$ uniformly on these fixed rescaled intervals. Thus *without* assuming $Nl\to0$ define
$$
 \mathcal T_{d,t,N}=
 \sum_{F^dX=X}a_{d,X}(N)^{-1}r_d(X)^{-1/2}r_t(X)^{-1}
   \int_{I_u(F^tX;c_d)\times I_s(X;c_d)}
       e\left(\pm(1-r_d(X)^{-1})\frac{N}{r_t(X)}a b\right)\,da\,db.          \tag{7}
$$
Here $e(x)=\exp(2\pi i x)$; use the one physical orientation from (2) consistently, not free signs by root. The calibrated anchor orbit uses the original prequantum odd comb. Replacing the integrand by this *true-frequency* aperture integral costs at most $C((1+Nl)l^\alpha+(d+t+\log N)/N)$ times the positive envelope, uniformly with no sign cancellation required. At $d=2t$, $.8L_N\le t\le1.4 L_N$, that envelope is $O(N^{.00003})$. The worst comparison exponent before the tiny model losses is $.8\cdot .99-(1-.8)=.592$; the scalar error $O(N^{-1}\log N)$ is smaller. Therefore
$$
                       G_{2t,h}(t)=\mathcal T_{2t,t,N}+O(N^{-.58}).           \tag{8}
$$

To state precisely the implication, for each $N$ choose one such integer $t(N)$ and for every even canonical $m$ set $\ell_1=\ell_2=m/2$, $k=m/2-t$, $d=2t$. Sum the prescribed two-flag product over $m^2$ independent common rotations without subsequently dividing it a second time; this is a label-counted full-root observable, not the once-counted existence indicator on distinct primitive configurations. For any fixed bounded Riemann-integrable nonnegative canonical weight with positive weighted integral, $N^{-2}\sum_{m\ {\rm even}}w(m/N)m^2 b_{m,h}\asymp N$ with a positive limiting proportionality constant. By bd53 the sum of all remainders after the same canonical factors is $o(1)$. The resulting signed subtotal vanishes **if and only if** $G_{2t,h}(t)=o(N^{-1/2})$, and by (8) if and only if $\mathcal T_{2t,t,N}=o(N^{-1/2})$. This equivalence at the required scale does not assert an *absolute* $o(1)$ difference of the two rescaled squares if neither field obeys the required bound. The weights and the oscillatory function of $N/r_t$ in (7) are essential. In particular at the core $t\sim L_N$ it would be incorrect to replace that integral by its area, to promote a full-vector Parseval bound to its fixed pin, or to import the linear-cat Gauss value. This is a true short-clock criterion on one symmetric sector only.
