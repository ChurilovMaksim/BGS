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
