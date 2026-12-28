# A single fixed void and a sharp short-spacing test select the unit member of the stationary beta-two Gibbs mixtures

**Registry:** BGS-TRACE-1595.


**Scope.** Assume a deterministic uniform-origin spectral sequence has the property that *every* weak subsequential limit is a mixture \(\mathbb E[\mathsf S_{2,M}]\), \(M\ge0\), \(\mathbb E M\le1\), with vacuum at \(M=0\). This is available from the line residual (L) of TRACE-1576, or from the separately audited circular residual (C) selection theorem. No square-moment control, prelimit pair uniform integrability, recovery of first moments, spectral simplicity in the limit apart from the stated mixture, or native large-clock estimate is assumed. The literal fixed map is not proved here to satisfy either residual or either gap upper bound. The result gives a bounded fixed observation, or a signed one-sided *local* total of very short consecutive spacings, in place of testing large-window density or all growing-window functionals. Unlike selection by exclusion of the vacuum *alone*, it does not use any information specific to the circular rather than the line residual.

## 1. One fixed observation

Let \(D_*(t)=\mathsf S_{2,1}\{\xi((0,t))=0\}\). It is strictly decreasing and strictly convex on \([0,\infty)\). For any stationary simple finite-intensity process the decrement
\(D(t)-D(t+h)=\Pr\{\xi((-t,0))=0,\ \xi((0,h))>0\}\)
is nonincreasing in \(t\), and endpoints have zero mass. This implies convexity. For Sine, after rescaling the interval to \([0,1]\), the series for \(D_*(t)\) is the alternating Fredholm series with analytic kernel \(t\,\mathrm{sinc}(\pi t(x-y))=\sin(\pi t(x-y))/(\pi(x-y))\). On any compact set of *complex* \(t\) the entries are bounded by \(C\), so the terms are dominated by \(k^{k/2}C^k/k!\), summable. Thus \(D_*\) is real analytic. It is not affine: \(D_*(0)=1\) and \(D_*(t)\to0\) by sine count variance \(\le t\). No interval of affineness or constancy is possible by analyticity. Thus strict convexity and strict decrease hold; \(D_*'(t)<0\) for \(t>0\) follows as well by convexity, nonincrease, and no constant tail.

Let \(D_N(L)=P_N\{\xi((0,L))=0\}\). If \(g_{j,N}\) are the periodic unfolded **consecutive** gaps, then exactly
\[
 D_N(L)=N^{-1}\sum_{j=1}^N(g_{j,N}-L)_+
       =1-L+N^{-1}\sum_{j=1}^N(L-g_{j,N})_+,\qquad 0<L<N.
\]
To see this integrate over each possible initial origin in a gap; the eligible length is \((g-L)_+\); the second equality uses \(\sum g=N\). Multiplicities, if allowed, are harmless with zero gaps. Each weak limit has no deterministic endpoint atoms, so along a subsequence realizing it, \(D_N(L)\to\mathbb E D_*(ML)\). Jensen and the missing-intensity inequality give \(\mathbb E D_*(ML)\ge D_*(L\mathbb E M)\ge D_*(L)\). Equality at **one** \(L>0\) requires \(M=1\) almost surely. Therefore the following single, one-sided test at any prescribed \(L>0\), under the mixture premise, is *equivalent* to true weak unit Sine:
\[
 \limsup_N N^{-1}\sum_j(g_{j,N}-L)_+\ \le D_*(L).
\]
Its possible excess cannot be hidden by intensity loss. Quantitatively let \(\delta=\mathbb E D_*(ML)-D_*(L)\) and \(B_L(m)=D_*(mL)-D_*(L)-L D_*'(L)(m-1)\). Then
\[
 \delta=\mathbb E B_L(M)+[-L D_*'(L)](1-\mathbb E M).
\]
The continuous nonnegative \(B_L\) vanishes only at one and \(B_L(m)/|m-1|\to-LD_*'(L)>0\) at infinity. For every fixed \(\eta>0\), \(\mathbb E|M-1|\le\eta+C_{L,\eta}\delta\). This is information about limiting mixtures only.

## 2. A sharp one-sided test of close *adjacent* gaps

As \(t\downarrow0\),
\[
 D_*(t)=1-t+\frac{\pi^2}{36}t^4+O(t^6).
\]
Indeed the second Fredholm term is \(\frac12\int_{(0,t)^2}[1-\mathrm{sinc}^2(\pi(x-y))]\,dx\,dy
=\pi^2t^4/36+O(t^6)\). To bound all \(k\ge3\) terms without assuming a full series expansion of gap distributions, realize the sine factorial determinant as the Gram determinant of \(f_x(u)=e^{2\pi i x u}\), \(|u|\le1/2\), in \(L^2\) of Lebesgue. Subtract the first vector from each of the other \(k-1\) vectors; the exterior product is unchanged, and each resulting norm is \(O(t)\). Hadamard gives \(\rho_k\le(Ct)^{2(k-1)}\), since \(\|f_{x_1}\|=1\). Their integrated Fredholm tail is \(O(t^7)\) for small \(t\). Convexity, or the elementary union bound for empty intervals, gives \(D_*(t)-1+t\ge0\) for *all* \(t\ge0\).

For every mixture as above and along any subsequence realizing it, the limiting neighbor short-gap deficit at fixed \(L\) is
\[
 \lim_N N^{-1}\sum_j(L-g_{j,N})_+
 = (1-\mathbb E M)L+\mathbb E[D_*(ML)-1+ML].
\]
If \(\mathbb E M<1\), dividing by \(L^4\) and sending \(L\downarrow0\) diverges. If \(\mathbb E M=1\), nonnegativity and Fatou give liminf at least \((\pi^2/36)\mathbb E M^4\), allowing \(+\infty\). No exchange of fourth moments with the finite arrays is used. Conversely for pure unit Sine the coefficient is exactly \(\pi^2/36\). Thus another **equivalent** criterion for the weak limit, under the mixture premise, is
\[
 \liminf_{L\downarrow0}\ \limsup_{N\to\infty}
       \frac1{N L^4}\sum_{j=1}^N (L-g_{j,N})_+
       \ \le\ \frac{\pi^2}{36}.
\]
It suffices to check a sequence \(L_i\downarrow0\). The bound forces both \(\mathbb EM=1\) and \(\mathbb EM^4\le1\) along every weak subsequence. Strict Jensen for \(m^4\) then forces \(M=1\) a.s. In particular a finite nonsharp bound on this coefficient recovers the first moment and bounds the fourth mixing moment but by itself does not remove all line mixtures. Under the *circular* residual the distinction is important: once first moments are recovered and the fourth moment of the **limiting** density is finite, the circular Jensen theorem's finite-second-moment selection applies. Therefore under (C), even an unspecified finite upper bound in the last display suffices; more generally any \(o(L)\) short-deficit coefficient recovers unit intensity but without a further tight tail would not by this argument give moments or purity. This criterion does not require the *entire* empirical pair process or any large-gap estimate. The two limits are not reversible: the finite minimum gap of a fixed simple spectrum gives no useful bound in the displayed order.

A weaker numerical left-hand side is available using all ordered pairs at distance \(<L\) instead of adjacent gaps: any rigorous cap dominating the displayed nearest-neighbor sum suffices. Such a cap is not derived from qualitative nonresonance, a prefix estimate, or a numerical fit. The Gaussian/sine repulsion coefficient is a theorem for the target process; it is not assumed for the native spectrum unless the new test is actually verified.

## 3. Sharp weak-second-moment selection for the *circular* residual

The stronger information in (C) yields a strictly less demanding sufficient estimate than the sharp fourth-order spacing asymptotic. Assume (C). If along each weak subsequence the mixing variable satisfies
\[
  \mathbb E M=1,\qquad t^2\Pr(M>t)\longrightarrow0,
\]
then the limiting process is pure unit Sine. A finite second moment is not needed. In terms only of the finite original gaps, it suffices that
\[
 \boxed{\quad\lim_{L\downarrow0}\limsup_N
       \frac1{N L^2}\sum_{j=1}^N (L-g_{j,N})_+=0.\quad}
\]
Conversely this bound holds under weak convergence to unit Sine by §2. Thus in the presence of (C) it is an equivalent criterion. In particular any \(O(L^{2+\eta})\) accumulated small-gap upper bound for fixed \(\eta>0\) suffices regardless of its constant. It is the strict improvement over the \(L^2\) contact size, not knowledge of the unitary exponent four or its coefficient, that matters here.

**Proof.** Recall the audited circular classification's auxiliary positive-real limit \(Z=M+iY,\ MY=0\). Its boundary shielding law is
\(\Pr(M=0,Y\in dy)=[P_1(y)-\mathbb E(P_M(y);M>0)]dy\), \(P_m(y)=m/[\pi(m^2+y^2)]\); also \(\mathbb E\log|W-z|\ge\log|1-z|\) for all \(\Im z>0\), \(W=Z^2\) real, with the positive logarithms integrable. These are specific to (C) and are not statements about a generic line DLR mixture.

If \(\mathbb E M=1\), the vacuum density \(g_0\) satisfies for \(y\ne0\)
\[
 \pi y^2 g_0(y)=\mathbb E\frac{M^3}{M^2+y^2}-\frac1{1+y^2}.
\]
The right side is valid without a third moment, using \(M^3/(M^2+y^2)\le M\). With \(t^2\Pr(M>t)\to0\), tail integration gives \(\mathbb E[M;M>t]=o(1/t)\) and \(\mathbb E[M^3;M\le t]=o(t)\) (bound the latter by \(3\int_0^t x^2\Pr(M>x)\,dx\)). Thus \(g_0(y)=o(|y|^{-3})\). Since \(Y=0\) on the material, \(t^2\Pr(|Y|>t)\to0\). For the real \(W=Z^2\), this means \(t\Pr(|W|>t)\to0\).

For completeness the Jensen rigidity proof requires only this last little-o weak first moment, *not* \(\mathbb E|W|<\infty\). Set \(D_y(x)=\mathbb E\log|W-x-iy|-\log|1-x-iy|\ge0\). The Poisson convolution identity \(P_b*D_y=D_{b+y}\) remains valid since the log moment is finite (the scalar log identity is obtained by differentiation in \(y\), Cauchy convolution and the log normalization at infinity). For fixed \(x\), the translated \(A=|x-W|\) also satisfies \(t\Pr(A>t)\to0\) and its supremum over \(t>0\) is finite. Then
\[
 b\mathbb E\log(1+A^2/b^2)
  =\int_0^\infty \frac{2u}{1+u^2}\,b\Pr(A>bu)\,du\ \longrightarrow0:
\]
the integrand tends to zero pointwise and is bounded by \(2C/(1+u^2)\). The same holds with \(b+y\) instead of \(b\), so \(bD_{b+y}(x)\to0\). Since \(bP_b(t)\to1/\pi\) and \(D_y\ge0\), Fatou yields \(\int D_y=0\). Continuity, differentiation in \(y\), and approximation by the Poisson kernels imply \(W=1\) a.s. and then \(M=1\), as in the circular rigidity theorem.

Now suppose the displayed small-gap test. For each mixture limit, §2 gives \(h(L)=(1-\mathbb E M)L+\mathbb E f(LM)\), \(f(t)=D_*(t)-1+t\ge0\). As \(h(L)=o(L^2)\), first \(\mathbb E M=1\). On \(LM\ge2,\ f(LM)\ge LM/2\), so
\(\mathbb E[M;M\ge2/L]=o(L)\). In particular \(t^2\Pr(M>t)\to0\). The preceding proof applies. This uses only weak convergence at fixed \(L\) and a bounded deficit test via the exact gap identity, not reciprocal-gap uniform integrability at finite \(N\).

**Sharpness of the contact threshold.** The nonnative conductor construction gives (C), full intensity, all subquadratic prelimit count moments, and \(t^2\Pr(M>t)\to c=\cot(a/2)/\pi>0\). Its accumulated limiting small-gap deficit is exactly of order \(L^2\), not little-o. Indeed \(f\) is nonnegative increasing and continuously differentiable, \(f'(u)=O(u^3)\) at zero by §2 and analyticity, \(0\le f'(u)\le1\) by void monotonicity and convexity. Then
\[
 \frac{\mathbb E f(LM)}{L^2}
   =\int_0^\infty f'(u)\frac{\Pr(M>u/L)}{L^2}\,du
   \ \longrightarrow\ c\int_0^\infty f'(u)\,\frac{du}{u^2}
   \ \in(0,\infty)
\]
by \(t^2\Pr(M>t)\le C\) and dominated convergence. Thus neither the corresponding big-O cutoff nor a bounded weak-\(L^2\) density bound suffices, even with full intensity. The example can retain the complete true TRACE-651 scalar prefix, determinant and eigenbasis by the rigid-cell matching proof; it is not the native operator.

## 4. Quantitative Green–Harnack dichotomy and a liminf-only gap criterion

Using the independently audited Green-potential domination, the little-o condition in §3 only needs to hold **along some sequence** \(L\downarrow0\). There is in fact an explicit obstruction constant for every nonpure circular limiting phase. Let \(\mu(dm)=\Pr(M\in dm,M>0)\), and let
\[
 G(z,m)=\log\left|\frac{z+m}{z-m}\right|,\qquad
 D(z)=G(z,1)-\int G(z,m)\,\mu(dm)\ge0,\quad\Re z>0,\ z\ne1 .
\]
This is the positive-half-plane Green inequality, not a generic property of line DLR. Define the single finite detector \(d_*=D(e^{i\pi/4})\). Then \(d_*=0\) iff the limiting process is pure unit Sine. For any nonpure limit the hidden vacuum density of the imaginary Herglotz mark, denoted \(g_0(y)\) in §3, satisfies
\[
 g_0(y)\ \ge\ \frac{d_*}{\pi}\frac{|y|}{1+y^4},\quad y\ne0,\qquad
 \Pr(M=0)\ \ge d_*/2.
\]
If also \(\mathbb E M=1\), sharper consequences for the *observable* density mixture and gap deficit are
\[
 \liminf_{T\to\infty}T\,\mathbb E[M;M\ge T]\ \ge d_*/4,\qquad
 \liminf_{L\downarrow0}\frac{\mathbb E D_*(LM)-1+L}{L^2}
       \ \ge\ D_*(1)d_*/4 .
\]
Here \(D_*(1)>0\): an explicit elementary reason is that \(D_*\) is nonnegative, nonincreasing, analytic and not identically zero, as proved in §1 (an attained zero would force an identically zero tail). In particular all these lower bounds are strict on a nonpure limit, regardless of upper moment assumptions. The short-gap bound \(\liminf_{L\downarrow0}\limsup_N h_N(L)/L^2=0\) for \(h_N=N^{-1}\sum_j(L-g_{j,N})_+\) therefore already selects unit Sine under (C). If intensity is lost, the quotient along that limit diverges by its positive linear term. This argument also directly recovers the finite-second-moment and little-o weak-second-moment sufficiencies, since either implies \(T\,\mathbb E[M;M\ge T]\to0\).

**Proof.** \(D\) is nonnegative harmonic in the open first quadrant. Indeed each Green integrand is harmonic there and bounded uniformly in \(m>0\) on any compact inside it, so its mixture is harmonic by the mean-value property. For \(y>0\), direct differentiation of the logs at \(z=x+iy,\ x\downarrow0\) gives
\[
 \lim_{x\downarrow0}\frac{D(x+iy)}{x}
 =2\left[\frac1{1+y^2}-\mathbb E\frac{M}{M^2+y^2}\right]=2\pi g_0(y).
\]
The integrands' log derivatives are bounded by \(2/y\) near this boundary point; dominated convergence applies. If \(D\) vanishes at one interior point it vanishes everywhere in the quadrant, hence \(g_0(y)=0\) for \(y>0\). The shielding density is even and absolutely continuous, so this gives no vacuum. Then \(\mathbb E M\le1,\ \mathbb E M^{-1}\le1\) force \(M=1\). The converse is immediate.

Otherwise the square root with argument in \((0,\pi/2)\) makes \(u(w)=D(\sqrt w)\) positive harmonic in the upper half-plane. The elementary disk Harnack lower estimate, after the Möbius map \(w\mapsto(w-i)/(w+i)\), is
\[
 u(w)\ge u(i)\frac{4\Im w}{(|w+i|+|w-i|)^2}.
\]
It follows e.g. by the minimum Poisson kernel on each interior circle and its mean value, followed by letting that radius tend to one. Inserting \(w=(x+iy)^2\) and dividing by \(x\) then yields \(2\pi g_0(y)\ge 2d_* y/(1+y^4)\). Evenness extends the bound to \(y<0\), and \(\int_{\mathbb R}|y|/(1+y^4)\,dy=\pi/2\).

For full mean, evaluate the Green inequality at real \(T>2\). For \(0<m<T\), \(G(T,m)=2\,\mathrm{arctanh}(m/T)\ge2m/T+2m^3/(3T^3)\); the unused terms from \(m\ge T\) are nonnegative. It follows that
\[
 \mathbb E[M^3;M<T]\le C_T+3T^2\mathbb E[M;M\ge T],\qquad
 C_T=3T^3\bigl(G(T,1)/2-1/T\bigr)\to1 .
\]
The exact shielding identity in §3 and the Harnack lower bound imply
\[
 \frac{d_*\,T^4}{1+T^4}+\frac T{1+T^2}
 \le T\,\mathbb E\frac{M^3}{M^2+T^2}
 \le \frac{C_T}{T}+4T\,\mathbb E[M;M\ge T].
\]
Finally \(f(t)=D_*(t)-1+t\) is convex, \(f(0)=0\), hence \(f(t)/t\ge f(1)=D_*(1)\) for \(t\ge1\). Substitute \(T=1/L\) in \(\mathbb E f(LM)/L^2\ge D_*(1)T\mathbb E[M;M\ge T]\). The weak-metric residual in Theorem A remains unknown on the literal map: these estimates isolate a precise and optimal (along small scales) two-particle repulsion requirement, not a proof of it.
