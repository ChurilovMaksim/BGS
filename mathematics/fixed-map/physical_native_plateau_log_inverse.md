# Inverse theorem at the logarithmic ceiling of the actual far band

**BGS-TRACE-725.** Fixed original zero-character family, odd
N, literal \(\tau=10^{-80}\). No changed coupling, phase or dimension
averaging. This constrains the unmarked canonical band at the scale
\(N/\log N\), **not** at the order-one scale of the CUE prediction.

Use \(z_j=\operatorname{Tr}(U_N^j)/N\), \(\mu=N^{-1}\sum\delta_{\theta_j}\)
for eigenangles in turns with multiplicity, \(e(t)=\exp(2\pi i t)\),
\(L=\log N\), and \(A=\log a\), where \(1<a<\sqrt{3+2\sqrt2}\) is
any admissible base in [TRACE-113](fixed_kick_uniform_trace_bound.md) (1).
Set
\[
  f(t)=16(1-4|t|)_+^2,\quad W=\sum_{j\in\mathbb Z} f(j/N),\quad
  V=\sum_m f(m/N-3/2)|z_m|^2,\qquad b_N=LV/W.
\]
Then \(\limsup b_N\le A\). Both here and below one can replace V
in \(b_N\) by the real signed canonical sum on the zero-center,
symmetrized smooth **far** mask of [TRACE-718](physical_native_planck_graph_union.md)
(G8), at a cost \(O(L/N)\) in \(b_N\), since that sum is
\(V-8\gamma+o(1)\). No estimate of \(V-8/3\) at bounded V is inferred.

If \(b_N\ge b>0\) on a subsequence, for any \(0<2\epsilon<\alpha<1\)
there is a \(\delta>0\) such that at every large N therein and for
**every** \(B\subset\{0,\ldots,\lfloor N^\alpha\rfloor\}\),
\(|B|\ge N^{2\epsilon}\), at least \(N^{-\epsilon}|B|^2\)
ordered pairs \(u\ne v\) in B have \(|z_{u-v}|\ge\delta\).
In particular at least \(\frac12 N^{-\epsilon}|B|\) distinct positive
differences carry such a peak. Taking
\(B=\lfloor N^\sigma\rfloor\{0,\ldots,\lfloor N^\eta\rfloor\}\)
with \(\sigma,\eta>0\), \(\sigma+\eta<1\), forces polynomially many
peaks on sub-Heisenberg clocks of size at least \(\lfloor N^\sigma\rfloor\).
Conversely, a single such sequence of polynomial-size sets B with
\(\max_{u\ne v}|z_{u-v}|=o(1)\) would give \(V=o(N/L)\).

There is also a necessary loss of intensity: on any subsequence with a
weak local limit of the original spectrum unfolded at a uniform origin,
the limiting intensity is at most \(1-\limsup b_N/A\) (limsup along
that subsequence). This does not assume convergence of any unbounded
observable. At saturation \(b_N\to A\) a weak limit must be empty.

## I1. Positive majorant and cap

Let \(h(t)=W^{-1}\sum_j f(j/N)e(jt)\). The continuous Fourier transform is
\[
 \widehat f(\xi)=64(1-\operatorname{sinc}(\pi\xi/2))/(\pi^2\xi^2),
 \qquad \widehat f(0)=8/3,\quad\operatorname{sinc}(x)=\sin(x)/x.
\]
This follows by two integrations; in particular it is nonnegative.
Periodizing by Poisson summation (continuous piecewise polynomial
with absolutely summable transformed translates) gives
\(W=8N/3+O(1/N)\ge8N/3\), \(0\le h\le1\), and
\[
 \left|\sum_m f(m/N-3/2)e(mt)\right|
 \le N\sum_{\ell\in\mathbb Z}\widehat f(N(\ell-t))=Wh(t).
\]
The shifted samples have unit multipliers \(e(-3N(\ell-t)/2)\);
dropping them is an inequality, not an integer change of index.
Also \(h(t)\le12/(N\|t\|)^2\) for \(t\notin\mathbb Z\).
Indeed the centered second differences of \(f(j/N)\) are nonnegative
away from zero by convexity on each half-line. Hence their absolute sum
is \(4(f(0)-f(1/N))\le512/N\); divide by
\(4\sin^2(\pi t)W\ge16\|t\|^2(8N/3)\).
For two independent \(\mu\)-points X,Y this proves
\[
                    V/W\le \mathbb E h(X-Y).                        \tag{I1}
\]

Uniformly in x the closed torus ball \(B(x,L^{-2})\) has mass
\(\le(A+o(1))/L\). Indeed take
\(s=\lfloor(L-3\log L)/A\rfloor\); the integral against \(\mu\) of
\(s^{-1}|\sum_{j<s,\ j\ge0}e(j(y-x))|^2\) is at most
\(1+2\sum_{1\le j<s}|z_j|=1+O(L^{-3})\) by TRACE-113, and the kernel
is at least \(s(1-o(1))\) on that ball. Combining with (I1) and the
tail bound outside the ball proves \(\limsup b_N\le A\).

## I2. The finite estimate on a single clock set

For \(B\subset[0,D]\cap\mathbb Z\), \(D\ge1\), \(|B|\ge2\), and an integer
\(r\ge1\), set \(d=1/(4rD)\), \(\rho=\sup_x\mu(B(x,3d))\),
\(H=|B|^{-2}\sum_{u,v\in B}|z_{u-v}|^{2r}\). Then
\[
 \boxed{\quad V/W\le192(rD/N)^2+(r-1)\rho^2+
                              (2H/r!)^{1/r}.\quad}                   \tag{I2}
\]
Indeed \(p=\Pr(\|X-Y\|\le d)\ge V/W-192(rD/N)^2\) by (I1).
Take r independent pairs \((X_i,Y_i)\). H equals the expectation of
\(\left||B|^{-1}\sum_{u\in B}e(u\sum_i(X_i-Y_i))\right|^2\).
Require the X points to have pairwise distance \(>2d\) and for a fixed
permutation \(\pi\) require \(\|X_i-Y_{\pi(i)}\|\le d\). All \(r!\)
events are disjoint, since the closed balls of radius d are disjoint.
For each fixed permutation expose the matched pairs one by one.
Each prior \(X_j\) forbids admissible next pairs of mass at most
\(\rho^2\): both new endpoints then lie in \(B(X_j,3d)\).
Each event therefore has probability at least
\([p-(r-1)\rho^2]_+^r\). On it the phase arguments span an arc of
length at most \(2\pi D r d=\pi/2\), using closest lifts of the
matched differences. Projection onto the middle ray bounds the square
from below by \(1/2\). Thus \(H\ge r![p-(r-1)\rho^2]_+^r/2\), proving
(I2) with no assumption that the spectrum is simple.

For the stated inverse theorem take \(D=N^\alpha\), \(r=\lfloor cL\rfloor\).
Then \(3d\le L^{-2}\), and (I2) gives
\[
             b_N\le cA^2+(e/c+o(1))H^{1/r}+o(1).
\]
Choose fixed c so small that \(cA^2<b/4\), \(q=cb/(4e)\in(0,1)\)
and \(c\log(1/q)<\epsilon/2\). Then \(H\ge q^r\ge N^{-\epsilon/2}\)
eventually. The diagonal contributes \(1/|B|\le N^{-2\epsilon}\);
pairs with \(|z_{u-v}|<\delta=\sqrt{q/2}\) contribute at most
\((q/2)^r=o(q^r)\). Since every summand is \(\le1\), the claimed
count follows. Each positive absolute difference accounts for at most
\(2|B|\) ordered pairs.

## I3. Intensity loss

Pass to a further subsequence attaining \(b=\limsup b_N\).
For fixed \(K>1\), \(\eta>0\), put
\(H_0=\{x:\mu(B(x,K/N))\ge\eta/L\}\).
In (I1) split at distances \(K/N\) and \(L^{-2}\). The innermost
mass times L is at most \(\eta+(A+o(1))\mu(H_0)\), the next part
at most \(12(A+o(1))/K^2\), and the rest \(O(L^5/N^2)\).
Thus \(\liminf\mu(H_0)\ge (b-\eta-12A/K^2)/A\).
A maximal subset of \(H_0\) separated by \(>2K/N\) has size at most
\(L/\eta\) by disjointness of the K/N balls, and its doubled balls
cover \(H_0\). Delete the spectral points there (it suffices to delete
only those in \(H_0\)). The chance of hitting any deleted point from a
fixed unfolded window about a uniform origin is \(O_{K,\eta,\mathrm{window}}(L/N)\).
Hence the remaining processes have the same local limit. Their mean
intensity is \(1-\mu(H_0)\) if only those in \(H_0\) are deleted.
For any nonnegative continuous compact test of integral one, truncate
its integral against the random point process at a fixed height,
pass to the weak limit, then let the truncation height increase.
The limiting mean is at most \(1-(b-\eta-12A/K^2)/A\).
Let \(K\to\infty\), \(\eta\downarrow0\); stationarity is inherited
under the random origin. This establishes the intensity assertion.

## Status and precise gap

The finite inequality (I2) is elementary and general. The logarithmic
cap is supplied by the actual map; no anti-coherence hypothesis on a
polynomial-size set is proved here. TRACE-113 only reaches logarithmic
clocks nontrivially. On a progression above with
\(\sigma+\eta<1/16\), [TRACE-454](physical_native_high_charge_fourier_power.md)
gives \(F_m(0)=O(m)\); [TRACE-460](physical_native_no_unit_charge.md)
bounds the entire nonzero no-unit sector by \(o(1)\).
Therefore every forced peak on that progression would require the
**signed sum over charges with at least one unit component** to be
\(\ge \delta^2N^2-O(m)-o(1)\), even though all intermediate nonzero
Fourier support has total squared coefficient mass \(o(1)\) by TRACE-454.
That power bound is not a bound for the coherent sum at phase zero.
No order-one control, fixed-map CUE plateau, or actual violation is claimed.
