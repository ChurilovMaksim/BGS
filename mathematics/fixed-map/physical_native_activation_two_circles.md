# The two persistent critical circles and the sharp activation deficit

**BGS-TRACE-708.**
Use the literal \(\tau=10^{-80}\), the ordinary-half symbol of
[TRACE-106 (5)](physical_kick_trace_decay.md), the exact integer
symbol of (L2)–(L3), and the aperture theorem (Y1)–(Y5).
Let \(p_N=|\kappa_0|^2\) be the **integer** scalar probability in
that [theorem](physical_native_interior_activation_law.md). Put
\[
 c_0=\frac1{2\pi}\int_0^{2\pi}(39.2-.02\cos t)^{-1/2}\,dt,\qquad
 c_\pi=\frac1{2\pi}\int_0^{2\pi}(49.2+.98\cos t)^{-1/2}\,dt .
\]
Then \(c_0>c_\pi>0\), already by disjoint curvature ranges. We have
\[
 \boxed{
 Np_N=\frac{c_0^2+c_\pi^2+2c_0c_\pi\sin(2N\tau)}{2\pi\tau}
                                        +O_\tau(N^{-1/2}).}        \tag{Z1}
\]
The same holds for \(N|\tau_N K|^2\), by the exponentially small
integer alias tail of I2. The constants depend on the fixed time.
In particular \(p_N\asymp_\tau N^{-1}\) as \(N\to\infty\); this
does not describe a computation at \(N\tau\ll1\).

## Exact geometry of the action

Use the angles \(\theta=2\pi q_{\rm pos}\),
\(\beta=2\pi p_{\rm mom}-\alpha_0\). Write
\[
 r=(1-\cos7\theta)(1+\cos\theta),\quad
 R=(1+\cos7\theta)(1-\cos\theta),\quad
 g=\cos7\theta+r/10+r\sin\theta/100-1/10+R\cos\beta/100.
\]
Write the exact integer symbol of K as \(e^{iN\Phi}a_N\), with
\(\Phi=\Phi(\tau,z)\), and let \(F=\Phi/\tau\). The action estimate
on a fixed strip gives
\[
                       \|F-g\|_{C^2}<10^{-40}                       \tag{Z2}
\]
at the literal coupling. Indeed the single-pulse version of the
P7 characteristic estimate gives an action of size \(\le100|t|\)
on the complex time disk of radius \(10^{-16}\), spatial strip
\(3\cdot10^{-4}\), so a remainder \(\le10^{20}|t|^2\) at the
literal time. Spatial Cauchy with gap \(10^{-4}\) suffices.
All fixed spatial derivatives of the amplitudes are bounded
uniformly on the real torus by L2.

At each critical point of g the characteristic starting with
momentum zero is constant. Thus \(\Phi(t,z)=tg(z)\) and
\(\nabla\Phi(t,z)=0\) there throughout the small real interval:
these are the Hamilton equations of
\(-g(z-Jp/(4\pi))\), or directly the characteristic equations of
(L3). On either circle \(\theta=0,\pi\) the Hessian is rank one
in the horizontal direction. In the original z coordinates put
\(H=D^2_z g(z)\), \(D=D^2_z\Phi(t,z)\) at such a point.
The twice differentiated eikonal gives
\[
   \dot D=(I-JD/(4\pi))^t H (I-JD/(4\pi)),\qquad D(0)=0.
\]
Since \(HJH=0\), uniqueness gives **exactly** \(D=tH\). Hence the
circle values and transverse curvatures of F are
\[
 \begin{array}{c|cc}
     &F& F_{\theta\theta}\\\hline
 0& .9& -39.2+.02\cos\beta\\
 \pi& -1.1&49.2+.98\cos\beta .
 \end{array}                                                       \tag{Z3}
\]

Here is the full remaining stationary-point check, to exclude
uncontrolled contributions of the same size. By the derivative
bounds in Y4 and (Z2), for each fixed \(\beta\) there is exactly
one horizontal stationary point \(\theta_j(\beta)\) in each interval
\[
    |\theta-j\pi/7|\le\arcsin(.6)/7,\qquad 0\le j<14
\]
on the circle, and none elsewhere. At the two endpoints the
first derivatives have opposite signs, and on the interval the
second derivative has constant sign and absolute size between
7.7 and 81. These branches are smooth with bounded derivatives.
The branches \(j=0,7\) are the two fixed circles above.

On every other branch \(R(\theta_j)>10^{-7}\).
Indeed \(1-\cos\theta_j>.05\). For even j the other factor is
at least 1.8. For odd \(j\ne7\), at \(\theta_*=j\pi/7\) we have
\(g_\theta=-.2\sin\theta_*+.02(\cos\theta_*+\cos2\theta_*)\)
of modulus \(>.046\), using \(\sin(\pi/7)>.43\). Thus
\(|\theta_j-\theta_*|>.0005\) by (Z2) and the upper bound 81.
The inequality \(1-\cos t\ge 2t^2/\pi^2\) for \(|t|\le\pi\)
gives the claimed bound.

For \(f_j(\beta)=F(\theta_j(\beta),\beta)\) on these twelve branches,
\[
 f_j'=F_\beta,\qquad
 f_j''=F_{\beta\beta}-F_{\theta\beta}^2/F_{\theta\theta}.
\]
If \(|\sin\beta|\ge10^{-6}\), the first derivative has modulus
\(>9\cdot10^{-16}\) by (Z2) and \(R>10^{-7}\). Otherwise
\(|F_{\theta\beta}|\le .32|\sin\beta|+10^{-40}\), and
\(|f_j''|>9\cdot10^{-10}\). Hence each branch has just two
remaining stationary points, at \(\beta=0,\pi\): at each such angle
the corresponding horizontal critical point of g is also a full
critical point of g, thus of F by the characteristic argument.
The first-derivative and monotonicity bounds exclude every other
one. They are nondegenerate by the Schur complement. This proves
that the critical set of F agrees with that of g.

## The exact leading amplitude

At each of the two circles \(a_N(t,z)=1+O_\tau(N^{-1})\) uniformly
throughout \(0\le t\le\tau\). Indeed in the exact amplitude equation
of L2 write \(d_v=Jv/2\). At the point in question
\(\nabla\Phi=0\), so Taylor expansion of the real shift gives
\[
 \partial_t a_N =
 i\sum_v g_v e(v\cdot z)\, d_v\cdot\nabla a_N
 -\frac12\sum_v g_v e(v\cdot z)(d_v^t D d_v)a_N+O_\tau(N^{-1}).
\]
The first term vanishes by \(\nabla g=0\). The second vanishes
because \(\sum_v g_v e(v\cdot z)vv^t=-H/(4\pi^2)\),
\(D=tH\), and \(HJH=0\). The Taylor error is uniform by the finite
Fourier support and fixed spatial derivative bounds from L2.
Integrate from the initial amplitude one. A fixed small error
\(O(\tau)\) would not suffice to identify the limiting oscillation.

Now \(\kappa_0\) is the double angular integral of
\(e^{ixF}a_N\) divided by \((2\pi)^2\), \(x=N\tau\).
One-dimensional stationary phase in \(\theta\) at the fourteen
uniformly separated nondegenerate critical points has uniform
remainder \(O_\tau(x^{-3/2})\): use smooth cutoffs in the above
intervals and integrate by parts on the nonstationary complement.
The cutoff widths may be fixed, by the first-derivative endpoint
margin and the second derivative upper bound. The leading
coefficients as functions of \(\beta\) have uniformly bounded
first derivatives. On each nonconstant branch the remaining
\(\beta\)-integral is \(O_\tau(x^{-1/2})\) by the displayed derivative
alternatives, using integration by parts or order-two van der Corput.
Thus together those branches cost \(O_\tau(x^{-1})\), while (Z3)
and the amplitude evaluation give
\[
 \kappa_0=(2\pi x)^{-1/2}
       \big(c_0 e^{i(.9x-\pi/4)}+c_\pi e^{i(-1.1x+\pi/4)}\big)
                                          +O_\tau(x^{-1}).
\]
Squaring proves (Z1); the cross term is \(\cos(2x-\pi/2)=\sin(2x)\).

## The observable on the aperture, and its arithmetic

In the notation of Y1–Y2, put \(L_*=H-J+1\ge1\). Uniformly for
the nonempty allowed grids of size h,
\[
 \frac N h\left(1-\frac{N^2 S(B)}{2L_*(1-|z_1|^2)}\right)
  =Np_N+O_\tau(h/N+N^{-8})
  =\frac{c_0^2+c_\pi^2+2c_0c_\pi\sin(2N\tau)}{2\pi\tau}
                   +O_\tau(h/N+N^{-1/2}).                          \tag{Z4}
\]
Indeed \(1-(1-p_N)^h=hp_N+O(h^2p_N^2)\), and the Y2 error remains
negligible after this rescaling. Since \(h=O(N/\log N)\), the
unscaled relative deficit has the sharp order \(h/N\), including
order \(1/\log N\) at the largest apertures. This refers to the
signed sum on the chosen translated range, not to the total trace.

On all odd N the limiting distribution in (Z1), (Z4) is the affine
image of the arcsine law on \([-1,1]\), because the phases
\(2(2j+1)\tau\bmod 2\pi\) are equidistributed: the mean of every
nontrivial fixed harmonic tends to zero by the finite geometric
sum and \(2\tau/\pi\notin\mathbb Q\). In particular all values in
the closed image interval occur as subsequential limits.

On \(N=7^n\) we do **not** assert equidistribution. Nevertheless
there are infinitely many accumulation values even on this tower.
Indeed \(y_n=\sin(2\tau\,7^n)\) satisfies
\(y_{n+1}=P(y_n)\), \(P(y)=7y-56y^3+112y^5-64y^7\).
If the set of accumulation points were finite, continuity and
compactness would make P a permutation of this set. Every periodic
point of period r is repelling: differentiating
\(P^{\circ r}(\sin t)=\sin(7^r t)\) gives derivative of absolute
value \(7^r\) on such a point in the interior, and the endpoint
derivative has modulus \(7^{2r}\) by the limiting formula.
Taking a common multiple of the periods, a sufficiently small
neighborhood of the finite set thus expands distance to it under
that iterate by a factor at least two. An orbit converging to
the set must eventually land on it. But the \(y_n\) are all
distinct, since equality at two indices would equate a nonzero
rational sum or difference of the phases to an integral multiple
of \(\pi\). This contradiction proves the assertion.

For a reproducible arithmetic check, the average of
\((a+b\cos t)^{-1/2}\), multiplied by \(\sqrt a\), is
\(\sum_{r\ge0}\binom{4r}{2r}\binom{2r}{r}4^{-3r}(b/a)^{2r}\).
All coefficients lie in \([0,1]\). Truncating at \(r=11\) and
using the geometric tail gives
\(0.159719149045524141048650657606<c_0<
0.159719149045524141048650657607\) and
\(0.142577095162296983097239478576<c_\pi<
0.142577095162296983097239478577\).
