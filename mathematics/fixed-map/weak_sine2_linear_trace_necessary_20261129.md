# Weak Sine₂ implies uniform vanishing of individual linear-time traces

For any sequence of \(N\)-point spectra on the circle, with multiplicities,
form their random-origin unfolded processes \(\Xi_N\) at scale \(N\).
If \(\Xi_N\Rightarrow\mathrm{Sine}_2\), then for every fixed \(B>0\),
\[
\max_{1\le |k|\le BN}
\left|\frac1N\sum_{j=1}^N e^{2\pi i k\theta_{j,N}}\right|
\longrightarrow 0.
\]
In particular a single nonvanishing normalized trace along infinitely
many dimensions at nonzero \(k=O(N)\) refutes the weak local law.
The conclusion is necessary, not sufficient, and does not establish a
trace bound for the maintained kicked map.

## Proof

Let \(y_j=N\theta_{j,N}\), \(e(t)=\exp(2\pi it)\) and let the
origin \(x\) be uniform on \([0,N)\). Set
\(T_N(k)=N^{-1}\sum_j e(k y_j/N)\).
For a compactly supported continuous complex \(f\), periodization
and change of variables give the exact identity for \(k\ne0\),
\[
 \mathbb E\big[(\Xi_N(f)-\textstyle\int f)e(kx/N)\big]
 =T_N(k)\widehat f(k/N),\qquad
 \widehat f(s)=\int f(y)e(-sy)\,dy.
\]
The same unfolding gives \(\mathbb E\Xi_N(w)=\int w\) for
every nonnegative compactly supported continuous \(w\).

Suppose the conclusion fails. Pass to a subsequence and nonzero \(k_N\)
such that \(|T_N(k_N)|\ge c>0\) and \(k_N/N\to b\in[-B,B]\).
Fix a nonnegative smooth compact bump \(w\) with integral one.
For a fixed \(L>0\), put \(w_L(y)=L^{-1}w(y/L)\) and
\(f(y)=w_L(y)e(by)\). Then \(\widehat f(k_N/N)\to1\).
For this \(L,b\), \(|\Xi_N(f)|\le\Xi_N(w_L)\).
The latter random variables are uniformly integrable: they are
nonnegative, converge in law, and have means identically one, the
mean of the limit as well. To see this, apply bounded convergence
in law to \(X\wedge A\) and subtract its expectation from the
common mean and use \(X\boldsymbol 1_{\{X>2A\}}\le2(X-A)_+\).
Thus \(\mathbb E|\Xi_N(f)-\int f|\) converges to the
corresponding expectation for Sine₂, without needing a prelimit
second-moment bound.

The determinantal two-point identity gives, at the limit only,
\[
\mathbb E|\Xi(f)-\textstyle\int f|^2
=\int_{\mathbb R}|\widehat f(s)|^2\min(|s|,1)\,ds
\le \|w\|_2^2/L.
\]
Indeed the Fourier transform of the squared sinc term in the two-point
function is \((1-|s|)_+\); the diagonal contribution is \(\|f\|_2^2\).
The exact identity now gives \(c\le \|w\|_2/\sqrt L\) for every
fixed \(L\), a contradiction. This order of limits uses no uniform
rate as \(L\) grows.

## Sharp time scale for general spectra

Assume \(k_N/N\to\infty\) for positive integers \(k_N\), and start
from any sequence with the weak Sine₂ law. Round each phase in
turns to the nearest multiple of \(1/k_N\). If simple spectra
are desired, add distinct perturbations of size \(o(1/k_N)\).
The maximal unfolded displacement tends to zero, so using a common
origin preserves the weak limit: for any fixed compact test the
expected difference is at most its modulus of continuity at that
displacement times the expected number of points in a fixed enlarged
compact set. The latter is uniformly bounded by its length. But
the normalized \(k_N\)-th trace tends to one in modulus. Thus no
general extension to superlinear powers is implied by weak
convergence alone.

**Use for BGS.** Persistent single peaks on the true odd dimensions
are a valid refutation route also below the Heisenberg scale, including
logarithmic arithmetic returns. A finite peak, or failure of an
unbounded pair-moment criterion without a limiting separation for
a valid weak test, is not such a refutation.

## A complementary necessary condition on accumulated traces

For every fixed \(\eta>0\), weak Sine₂ also implies
\[
 \sum_{1\le n\le \eta N}\frac{|\operatorname{Tr}U_N^n|^2}{n^2}
 \longrightarrow\infty .
\]
Here \(U_N\) may be any unitary with the given spectrum. This test
accumulates weighted power near frequency zero; it does not follow
from the uniform normalized-trace condition above.

To prove it, choose a nonnegative Schwartz function \(g\) with
integral one and \(\widehat g\) supported in \([-\eta,\eta]\), for
example by normalizing the squared modulus of the inverse transform of a
smooth bump supported in \([-\eta/2,\eta/2]\). Let
\(f_L=\mathbf1_{[0,L]}*g\). For each fixed \(L\),
\(\Xi_N(f_L)\) converges in distribution to the corresponding sine
statistic: compact cutoffs reduce to local convergence, and the
expected absolute cutoff errors equal the integrated tails because
both intensities are one. The common mean is \(L\). Writing
\(p_n=\operatorname{Tr}U_N^n\), Parseval under the uniform origin
gives the finite variance
\[
 \frac{2}{\pi^2}\sum_{n\ge1}|\widehat g(n/N)|^2
    \sin^2(\pi nL/N)|p_n|^2/n^2 .
\]
Let \(L=|V-W|\) for two independent uniform variables on \([0,R]\)
with \(R\) fixed. The mean of the sine square is
\((1-\operatorname{sinc}^2(\pi Rn/N))/2\), with
\(\operatorname{sinc}(x)=\sin(x)/x\) and value one at zero.
The resulting averaged variance, multiplied by \(\pi^2\), is at
most the displayed trace sum since \(|\widehat g|\le1\).
Lower semicontinuity of the square at each fixed \(L\) and Fatou
over the law of \(L\) show that the liminf of the trace sum is
at least
\[
 \int_0^\eta |\widehat g(t)|^2
 (1-\operatorname{sinc}^2(\pi Rt))\frac{\min(t,1)}{t^2}\,dt .
\]
This uses the same sine structure factor as in the preceding
proof. For any fixed \(0<a<\min(1,\eta)\), replace
\(|\widehat g(t)|^2\) by one on \([0,a]\) at bounded error because
the difference is \(O_g(t)\). The interval away from zero contributes
a bounded term. On \([0,1/R]\) the factor
\(1-\operatorname{sinc}^2(\pi Rt)\) is \(O((Rt)^2)\), and on
\([1/R,a]\) the integral of \(\operatorname{sinc}^2(\pi Rt)/t\)
is bounded. The lower bound is therefore \(\log R+O_g(1)\).
Now let \(R\) grow, after the limit in \(N\). No rate in \(N\)
or prelimit uniform integrability of count squares is claimed.

### Why vanishing individual traces is not enough

For each \(N\), place one point independently and uniformly in
each unit cell of the unfolded circle. At every nonzero integer
frequency the trace has mean zero: summing its expectations
integrates the exponential over the whole circle. Each summand
has modulus one, and its variance is at most
\(\min(1,(2\pi n/N)^2)\), using the squared deviation from the
deterministic exponential at the cell's left endpoint.
Consequently the expectation of the entire inverse-square trace
energy is bounded by an absolute constant: split the sum at
\(n=N\). By Markov's inequality it is bounded by twice that
constant with probability at least one half. Meanwhile Hoeffding
on real and imaginary parts and a union bound up to \(n=N^2\)
give \(\max_{1\le n\le N^2}|p_n|=O(\sqrt{N\log N})\) with
probability tending to one. Select one realization in the
intersection for each sufficiently large \(N\). These are
deterministic simple spectra with vanishing individual
normalized traces on every linear band, but bounded
inverse-square energy. They cannot converge weakly to Sine₂.

**Scope.** Bounded low-frequency trace energy on an infinite odd
subsequence would refute the literal fixed-coupling local law.
This paragraph does not prove that bound for the maintained map.
