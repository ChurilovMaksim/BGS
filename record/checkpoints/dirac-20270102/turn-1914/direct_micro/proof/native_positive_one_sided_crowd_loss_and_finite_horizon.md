# One-sided saturated crowd loss: an all-scale deterministic density certificate and strong microscopic separation through the first 33 actual tower levels

**Scope.** The estimates use all original eigenlabels of the literal
\(U_N=e^{iN10^{-80}A_N}M_N\), with one common uniform origin, not a random
replacement of the map. Some bounds apply more generally to any \(N\)-point spectrum,
including multiplicities. Part IV is an actual, finite bounded-observable separation;
it does **not** show failure of weak Sine on an infinite subsequence.

## I. No second-moment assumptions: a finite dual bound at every scale

Work on a circle of circumference \(N\), with its \(N\) unfolded nodes \(x_j\).
Let \(p_h^{(N)}(x)=\sum_{\ell\in\mathbb Z}h/(\pi(h^2+(x+\ell N)^2))\);
convolution is with \(dx\), whereas spatial **averages** use \(dm=dx/N\).
Set \(S_h(x)=\sum_j p_h^{(N)}(x-x_j)\), \(T_j=S_{2h}(x_j)>0\).
Define the full label loss and spatial error by
\[
  \Delta_{2h}=\frac1N\sum_j(1-1/T_j)_+,\qquad
  D_h=\int |S_h-1|\,dm .
\]
Then at every \(N\), every \(h>0\), without spacing, moment or
macroscopic uniformity assumptions,
\[
 \boxed{\quad \frac{\Delta_{2h}}{2e}\ \le\ D_h\ \le\
                \sqrt{\Delta_{2h}}+\Delta_{2h}.\quad}                 \tag{1}
\]
In particular a **single positive upper-crowd label loss** is necessary and
sufficient, with a square-root modulus, for spatial density flattening at
*that same pair of radii*, uniformly in arbitrary joint scale-dimension schedules.

For the upper bound, retain label mass \(w_j=\min(1,1/T_j)\) at each site.
Then \(\int V\,dm=1-\Delta_{2h}\) for \(V=\sum_j w_j p_h^{(N)}(\cdot-x_j)\).
Poisson convolution and \(2w_iw_j\le w_i^2+w_j^2\) give
\[
 \int V^2dm
 =N^{-1}\sum_{ij}w_iw_j p_{2h}^{(N)}(x_i-x_j)
 \le N^{-1}\sum_i w_i^2 T_i\le N^{-1}\sum_iw_i.
\]
Thus \(\int(V-1)^2dm\le\Delta_{2h}\), and
\(\|S_h-V\|_1=\Delta_{2h}\), proving the claim. This energy controls the whole
retained measure, not just the labels with \(T_j\) above a fixed cutoff.

Conversely, \(B=p_h^{(N)}*(S_h-1)_+\) satisfies \(T_j-1\le B(x_j)\).
It follows that \((1-1/T_j)_+\le \phi(B(x_j))\), where
\(\phi(y)=\min(1,y)\). Each real-line kernel has logarithmic derivative bounded
by \(1/h\), hence so does every nonzero positive periodization or mixture.
On the lift, \(\phi(B(y+t))\ge e^{-1}\phi(B(y))\) for \(|t|\le h\); the
zero case is trivial. The real-line Poisson kernel places exactly half its mass
there, even if the lift winds around the circle. Hence
\(\phi(B)\le 2e\,p_h^{(N)}*\phi(B)\), so
\[
 \Delta_{2h}\le 2e\int S_h\phi(B)dm
 \le 2e\left(\int Bdm+\int(S_h-1)_+dm\right)=2e D_h .
\]
Here \(\int S_hdm=1\) exactly. No square integrability of the unthinned density
in a limiting law has been used.

**The square-root exponent cannot be improved.** For the deterministic simple
unit clock, \(S_h=P_r(2\pi x)\) with \(r=e^{-2\pi h}\) and
\(P_r(t)=(1-r^2)/(1-2r\cos t+r^2)\).
Then \(T_j=(1+r^2)/(1-r^2)\), \(\Delta_{2h}=2r^2/(1+r^2)\), while
\(D_h=4r/\pi+O(r^2)\), by the uniform absolute Fourier remainder after the
first cosine. In particular no \(o(\sqrt{\Delta})\), let alone a linear upper
bound, holds universally. The clock is an adverse spectrum, not a candidate
for the native limiting law.

**Positive physical operator and an actual heat application.** For the original
\(Q=I-\Re(U_N\otimes\bar U_N)\), let
\(A_N(a)=a\operatorname{Tr}_2[I+(aN)^2Q/2]^{-1}\) (this \(A_N(a)\)
denotes the crowd observable, not the kick generator). Put
\(s=(1+a^2N^2)^{1/2},\ r=(s-1)/(s+1),\ H=-N\log r/(2\pi),\ \kappa=aN/s\).
The exact partial-trace identity of f7312def6 gives eigenvalues
\(t_i=\kappa S_H(x_i)\), including the exact self contribution \(a\).
For a prescribed \(H=2h>0\) invert the displayed relation by taking
\(r=e^{-2\pi H/N}\), \(s=(1+r)/(1-r)\) and \(a=\sqrt{s^2-1}/N\).
Thus \(\Delta_{2h}=\operatorname{tr}_N(I-\kappa A_N(a)^{-1})_+\)
is one *basis-free* measurement of the unchanged deterministic map, not an
origin-by-origin estimator. With a semidefinite surrogate use the bounded
continuous scalar function \(t\mapsto(1-\kappa/t)_+\), zero at \(t=0\).
If \(Q\) is changed by a positive-semidefinite-preserving perturbation of rank
\(b\), the two resolvents are positive contractions whose difference has rank
\(\le b\) and op norm \(\le1\); partial trace is trace-norm contractive on
Hermitian differences. Eigenvalue variation and the \(1/\kappa\)-Lipschitz
threshold show the loss changes by at most \(ab/(\kappa N)\).
Consequently rank-\(O(N)\) surgery is invisible on broad scales \(h\to\infty\)
and \(N\to\infty\) (indeed \(a/\kappa=s/N=N^{-1}\coth(2\pi h/N)
=O(h^{-1}+N^{-1})\)). Apply (1) with \(h=Nt/(4\pi)\):
by native_full_common_origin_sine_iff_initial_mesoscopic_density.md
(TRACE2548), for \(0<t=t_N\le1,\ Nt\to\infty\) **actual full Brownian**
\(B_tU_N\) has unit Sine law at one uniform origin iff this one unheated
positive label loss tends to zero; then its angle-\(L^1\) Laplace tests
converge as in that source. This statement concerns the genuine heated map
only. A small or vanishing \(\Delta\) at broad scales alone does not force raw
Sine: the unit clock satisfies it and is not Sine.

## II. All escaped label intensity is identified as a cemetery crowd atom

Along any fixed weakly convergent uniform-origin subsequence \(X_N\Rightarrow X\),
write \(\lambda=\mathbb E X([0,1))\le1\) and
\(\Lambda=\mathbb E[X([0,1))\mid\mathcal I]\) for its invariant component
density. Write \(\rho_H^X=p_H*X\) on the real line. The *entire* unweighted
uniform-label histogram of the crowd \(S_H(x_j)\) converges as a probability
measure on the compactification \([0,\infty]\). For each continuous \(\Phi\)
on this compactification its limit is
\[
 \mathbb E\int_{[0,1)}\Phi(\rho_H^X(x))\,X(dx)
       +(1-\lambda)\Phi(\infty).                                      \tag{2}
\]
In particular the escaped first intensity has not been silently assumed equal
to zero. At fixed \(X\) the subsequent limit \(H\to\infty\) is
\[
       \mathbb E[\Lambda\,\Phi(\Lambda)]+(1-\lambda)\Phi(\infty).       \tag{3}
\]
The complete broad histogram determines both the density law and escape: divide
its finite positive part by its coordinate, complete the probability at zero,
and read its atom at infinity. For the special threshold in (1),
\[
 \lim_{h\to\infty}\lim_N\Delta_{2h}
   = (1-\lambda)+\mathbb E(\Lambda-1)_+
   = \mathbb E(1-\Lambda)_+
   =\tfrac12\lim_{h\to\infty}\lim_N D_h.                              \tag{4}
\]
The inner limits here are along the given weak subsequence. Unlike a reciprocal
mean's broad quadratic calibration, this is the *exact total missing spatial
mass*, counting escape and fluctuations with no square moment.

Here are details allowing multiplicities and unlimited label variance. For
\(r_H=(1+\rho_H)^{-1}\), the averages of \(r_H^m,\ m=1,2,\ldots\), anchored at
labels in \(I=[0,1)\), are continuous under this weak convergence. Indeed for
a truncation of the source to \([-R,R]\) with \(R>2\), the crowd at any
\(x\in I\) is at least \(c_H X(I)\) with \(c_H=\min_{|u|\le1}p_H(u)>0\).
Hence \(X(I)r_H^m\) is bounded by \(1/c_H\) even after truncation. For the
integrated functional this argument applies pointwise *inside* the integral.
The truncation error is at most \(C_{m,H}\sup_{x\in I}(p_H*(1_{|y|>R}X))(x)\):
use the difference of the reciprocal powers, \(m(1+c_HX(I))^{-2}\) as a
derivative bound, and multiply by the local mass \(X(I)\).
Expected error is \(O_{m,H}(R^{-1})\) by first intensity. The truncated
functional is vaguely continuous off the endpoint-null configurations, including
coincident points (compact kernel family uniformly continuous in the observed
coordinate). This proves the claimed continuity, as in f7312def6 §2 without
assuming conservation of the first moment. Subtract the constant
\(\Phi(\infty)\) and uniformly approximate the remainder by polynomials in
\(r_H\) with zero constant term. Since the literal finite uniform label histogram
has exact mass one, while the limiting Campbell measure has mass \(\lambda\),
this gives exactly (2), not a pure Palm law of total mass one. At fixed \(X\),
the ergodic interval-density theorem and Poisson layer cake imply
\(\rho_H^X(0)\to\Lambda\) in \(L^1\), uniformly in probability on \(I\) by the
log-derivative comparison. Truncate the integrable *fixed* variable \(X(I)\)
to pass to the integral in (2), then use conditional stationarity. This proves
(3). Finally \(D_h=2\int(1-S_h)_+dm\); the origin version converges by bounded
truncation and the same intensity tail bound. At broad height it tends to
\(2\mathbb E(1-\Lambda)_+\). No exchange of an arbitrary diagonal sequence with
the iterated limits is required in (4); (1), independently, holds on every
diagonal sequence.

## III. A full bounded microscopic test, at the same height as finite Haar

Fix \(a=3/5\) and use the exact finite physical eigenvalues \(t_i\) in Part I.
Set \(F_N=N^{-1}\operatorname{Tr}(I+A_N(a))^{-1}\). For **every** \(N\), the
exact finite Haar expectation satisfies
\[
 F_N^{\rm Haar}> \frac{1}{2+a^2/2}=\frac{50}{109}>0.4587,\qquad
  \mathbb E_{\rm Haar}N^{-1}\#\{i:t_i>2\}<\frac{29}{70}.                \tag{5}
\]
Here \(F_N^{\rm Haar}\) denotes expectation, not a bound for almost every
Haar draw. Indeed Fourier expansion of the positive Poisson kernel and the
exact Haar identity \(\mathbb E|\operatorname{Tr}U^m|^2=\min(m,N)\) give
\[
 \mathbb E_{\rm Haar}\operatorname{tr}_N A_N(a)
 =\kappa\left[1+\frac{2}{N^2}\sum_{m\ge1}r^m\min(m,N)\right]
 =\kappa[1+\tfrac12a^2(1-r^N)] < 1+a^2/2 .
\]
Summing by increments gives \(\sum r^m\min(m,N)=r(1-r^N)/(1-r)^2\) and
\(r/(1-r)^2=(aN)^2/4\). Jensen of the reciprocal yields (5); to bound the
fraction use \(t_i\ge a\) at *every* eigenlabel and Markov on \(t_i-a\).
The identical strict two bounds hold for the Palm law of limiting unit Sine
at \(H=1/(\pi a)\): its mean crowd is
\(1+\frac12a^2(1-e^{-2/a})\), by the sine determinant pair identity
in checkpoint sine_reciprocal_operator_target_fredholm_and_sharp_broad_calibration.md
§3, and its self mass \(p_H(0)=a\).

## IV. Native evaluation on all first 33 levels; a shadow test controlling a positive fraction of all true eigenlabels

In the actual \(41\)-tower, the bare map has \(T=5N/41\) equally spaced teeth,
each with at least eight labels (the eight full primitive Cartan cycles).
The primitive labels form disjoint groups of eight of total fraction
\(f=8T/N=40/41\); shorter cycles remain, and are *not* subtracted from the true
crowd. Use the actual perfect transport matching of the bare labels to native
ones: the unfolded average circular displacement is \(<0.000039\) for
\(n\le31\) and \(<0.043\) for \(n=32\), by the Cayley/inertia transport.
At \(n=32\) the separate commuting refinement gives
\((N/T)(9.62706720\,10^{-5})<0.000790\) unfolded.
At \(n=33\) TRACE1600 §3 (5) instead supplies a single matched chain with
signed first and second unfolded displacements \(u_i,v_i\) satisfying
\(N^{-1}\sum u_i^2<.233^2,\ N^{-1}\sum|v_i|<.01614\).
Each leg can be given its own shortest signed lift even across the periodic
seam; their sum is the actual displacement modulo \(N\).

The resulting *full*, deterministic bounds (strict) are:

| level | true \(F_N\) upper | true fraction \(t_i>2\) lower | true fraction \(t_i>3\) lower |
|---|---:|---:|---:|
| \(1\le n\le31\) | .18348 | .9754 | .9753 |
| \(n=32\), refined transport | .18382 | .9733 | .9709 |
| \(n=32\), coarse Cayley transport only | .20276 | .8556 | .7268 |
| \(n=33\) | .24186 | .6127 | .2229 |

Thus the same bounded positive operator trace stays at least .2168 below
both its exact finite Haar mean and its limiting Sine target on every one
of the 33 true levels. Even at \(n=33\) at least .6127 of all actual labels
have \(t_i>2\), compared with \(<29/70\) in mean under both benchmarks.
This difference also has a *continuous bounded* formulation: the ramp
\(\min(1,(t-a)_+/(2-a))\) is at least the threshold indicator and has
benchmark mean \(<29/70\). No discontinuous-threshold weak-limit assertion
is needed.

**Proof of the finite guards.** Set \(\beta=\pi a,\ c=(1+8a)/(1+a)=29/8\),
\(q_0=(1+8a)^{-1},\ q_\infty=(1+a)^{-1},\ L=q_\infty-q_0\).
For each primitive \(i\), keep its exact self return and its seven distinct
assigned same-tooth neighbors. Since \(|\sin u|\le |u|\), if \(d_i\) is the
signed unfolded displacement of label \(i\) from its assigned tooth, then
\[
 t_i\ge a+a\sum_{j\sim i,\ j\ne i} [1+\beta^2(d_i-d_j)^2]^{-1}.
\]
Convexity of \(1/(1+a+7ay)\) in \(y\) therefore bounds \(1/(1+t_i)\) from
above by the seven-neighbor mean of
\[
 q(z)=\frac{1+z^2}{1+8a+(1+a)z^2}
       =q_0+L\,\frac{z^2}{c+z^2},\qquad z=\beta(d_i-d_j).              \tag{6}
\]
Importantly the resulting positive upper bound \(q_0+e_i\) on the reciprocal
has a nonnegative **excess budget** \(e_i\) independent of any lower bound
on the genuine reciprocal. Write \(E=N^{-1}\sum_{\rm primitive}e_i\). Then
\[
 F_N\le f q_0+(1-f)q_\infty+E,\qquad
 N^{-1}\#\{t_i>b\}\ge f-E/[(1+b)^{-1}-q_0]\quad(a<b<8a).              \tag{7}
\]
This follows because any primitive \(t_i\le b\) spends at least
\((1+b)^{-1}-q_0\) of the nonnegative shadow budget; exceptional true labels
always satisfy \(t_i\ge a\).

For a single mean absolute transport \(\delta\), (6) and
\(z^2/(c+z^2)\le|z|/(2\sqrt c)\) give \(E\le L\beta\delta/\sqrt c\):
each primitive coordinate appears equally often in the directed off-diagonal
neighbor pairs. At level 33, put
\(m=\beta^2(16/7)(.233)^2/f\). On each group of eight,
\(\sum_{i,j}(u_i-u_j)^2=16\sum_i u_i^2-2(\sum_i u_i)^2\),
so the average squared first-leg difference over the directed **distinct**
primitive pairs is at most \((16/7)(.233)^2/f\). Concavity of
\(s\mapsto s/(c+s)\) on \(s\ge0\) bounds the mean contribution by \(m/(c+m)\).
For the second leg the Lipschitz constant of \(z^2/(c+z^2)\) is
\(9/(8\sqrt{3c})<(13/20)/\sqrt c\); the directed mean absolute difference is
at most \(2(.01614)/f\). Therefore
\[
 E \le f L\,\frac{m}{c+m}+2 L (13/20)\,\beta(.01614)/\sqrt c.            \tag{8}
\]
Plug \(\beta<(22/7)(3/5)\), \(1/\sqrt c<263/500\) (by squaring) into these
positive rational upper bounds. The table follows by (7), with no giant-matrix
numerical approximation or perturbative inference beyond the sourced true
matching inequalities. In particular a mere nearest-tooth distance for each
observed eigenvalue would *not* supply the needed injective labels.

Inputs: literal_native_cayley_spectral_flow_transport_through32.md §3;
native_finite_transport_refinement_through32.md opening table and §1;
native_n33_cartan_transport_upper_palm_tails.md §3 (5);
physical_native_41_n33_full_four_clock_form_factor.md §2 for the lifted
Cartan order on all powers. The new estimate locates a strong actual
one-height bounded observable and a large fraction of its individual labels.
The matching inputs cannot be extended by substituting \(n>33\).
Neither native broad one-sided deficit decay, unheated weak Sine, nor the
canonical signed \(J_2\) limit is proved here.
