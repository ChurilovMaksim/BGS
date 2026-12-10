# A signed contact expansion for an arbitrary rectangular spectral window

A rectangular sum of marked traces can be replaced by an explicit, compactly
supported signed pair sum, including arbitrarily small gaps and eigenvalue
multiplicities. This gives a **linear**, not square-root, loss in the number
of close pairs. No assertion about the physical spectral pair input is needed
for the deterministic identity, and none is supplied by it.

## Statement

Let \(N,T\ge1\), let \(I=\{A,\ldots,B\}\) have length \(T\), and
take \(0<\delta\le1/2\). Write \(e(x)=e^{2\pi ix}\) and
\(D_I(x)=T^{-1}\sum_{m\in I}e(mx)\). For arbitrary labelled circle phases
\(\theta_r\) and complex amplitudes \(a_r,b_r\), put
\(S_m(a)=\sum_r a_re(m\theta_r)\). At integer lag \(d\), put
\(u_r=a_re(d\theta_r)\), \(v_r=b_r\), and
\[
E_h(w)=\sum_{\|\theta_r-\theta_s\|\le h}|w_r w_s|,
\qquad P_N(h)=\#\{(r,s):r\ne s,\ \|\theta_r-\theta_s\|\le h\}.
\]
All pairs are ordered; the energy includes the diagonal. Set
\(\alpha=\delta/2\). Let \(b_4=\mathbf1_{[-1/2,1/2]}^{*4}\) on the real
line (convolution, not a power) and let
\(k_\delta(x)=\tfrac32 b_4(\|x\|/\alpha)\). This cubic spline takes
values in \([0,1]\), equals 1 at the origin, and vanishes for
\(\|x\|\ge\delta\). The following signed expansion has an explicit
uniform remainder:
\[
\begin{aligned}
 \frac1{NT}\sum_{m\in I} S_{m+d}(a)\overline{S_m(b)}
 &= \frac1N\sum_r u_r\overline{v_r}\;+
    \frac1N\sum_{\substack{r\ne s\\\|x_{rs}\|<\delta}}
      u_r\overline{v_s}D_I(x_{rs})k_\delta(x_{rs})+R,\qquad
 x_{rs}=\theta_r-\theta_s,\\
 |R|&\le\frac{24\pi^2}{NT\delta}\,
     \sqrt{E_{\delta/2}(a) E_{\delta/2}(b)}.                 \tag{1}
\end{aligned}
\]
In particular, for \(|a_r|,|b_r|\le1\),
\[
 |C_I-\operatorname{diag}/N|\le
 \frac{P_N(\delta)}N+
 \frac{24\pi^2}{T\delta}\left(1+\frac{P_N(\delta/2)}N\right).
                                                                  \tag{2}
\]
When \(T\delta\ge1\) the absolute error is
\(O((T\delta)^{-1}+P_N(\delta)/N)\). The signed term in (1), rather
than its absolute majorant in (2), is available when close-pair marks cancel.

## A discrete, two-bandwidth proof

Use \(s(t)=\sin(\pi t)/(\pi t)\), with \(s(0)=1\). Define
\[
 K(n)=\tfrac32\alpha s(\alpha n)^4,\quad
 J(n)=s(\alpha n)^2+s(\alpha n+1/2)^2,\quad
 H(n)=(\mathbf 1_I*K)(n)\qquad(n\in\mathbb Z).
\]
The circle transform \(\widehat h(x)=\sum_n h(n)e(nx)\) of \(K\)
is exactly \(k_\delta\): use
\(s(t)=\int_{-1/2}^{1/2}e(ty)\,dy\), convolve four boxes, scale by
\(\alpha\), and periodize. The support has radius \(2\alpha\le1/2\),
so there is no aliasing (at endpoints the spline is zero).
Since \(b_4(0)=\int_{-1}^1(1-|y|)^2dy=2/3\), \(K\ge0\) has total
mass one; hence \(|k_\delta|\le1\). The two copies of the squared sinc
likewise have circle transforms supported in radius \(\alpha\);
shifting the sinc argument by \(1/2\) only modulates its continuous
triangular transform and leaves its value at frequency zero unchanged.
Thus \(J\ge0\), \(\sum_n J(n)=2/\alpha\) and
\(|\widehat J|\le2/\alpha\). Absolute convergence holds in every
Fourier series used here.

For all integers \(n\) one has the elementary endpoint sandwich
\[
 |\mathbf 1_I(n)-H(n)|\le
  3\pi^2\,[J(n-A)+J(n-B)].                                  \tag{3}
\]
Indeed, \(K(k)\le C_0\alpha(1+\alpha|k|)^{-4}\), where
\(C_0=\tfrac32(1+1/\pi)^4\), using
\(|s(t)|\le\min(1,1/(\pi|t|))\). For an integer \(q\ge0\), sum and
integral comparison give
\[
 \sum_{k\ge q}K(k)\le C_0(\alpha+1/3)(1+\alpha q)^{-3}
 \le 3(1+\alpha q)^{-3}
\]
because \(0<\alpha\le1/4\) and \(\pi>3\).
Inside \(I\) the error is bounded by the two one-sided tails at
distances \(|n-A|,|n-B|\); outside it is bounded by the tail at the
nearer endpoint. Also
\[
 s(t)^2+s(t+1/2)^2\ge
 [\pi^2(1+|t|)^2]^{-1}
\]
by \(\sin^2(\pi t)+\cos^2(\pi t)=1\), including removable
singularities by continuity. This proves (3).

For either translate \(J_c(n)=J(n-c)\), expand the square to obtain
\[
 \sum_n J_c(n)|S_n(w)|^2\le (2/\alpha) E_\alpha(w).
\]
Apply weighted Cauchy--Schwarz to the contribution of
\(\mathbf1_I-H\) using the positive envelope (3) and both translates.
The result, after division by \(NT\), is at most
\(12\pi^2\sqrt{E_\alpha(a) E_\alpha(b)}/(NT\alpha)\).
Finally \(\widehat H=T D_I k_\delta\); its exact diagonal is
\(N^{-1}\sum_r u_r\overline{v_r}\), and its entire off-diagonal is the
signed sum in (1). This proves (1) and (2) also for negative starts,
negative lags, and repeated phases.

## Sharpness and scope

Take every \(L\)-th root of unity once, duplicate \(s\) distinct roots
once each, and take both amplitudes identically one and \(d=0\).
For any positive multiple \(T\) of \(L\) and
\(0<\delta<1/L\), complete-period orthogonality makes the actual
covariance excess **exactly** \(2s/(L+s)=P_N(\delta)/N\). One may
send \(T\delta\) to infinity while this value is fixed. A uniform
absolute collision penalty of smaller order is impossible. The signed
expansion detects these repeated-phase contributions exactly.

With \(K_0=\lceil1/\delta\rceil\) equal bins,
\(N^2\le K_0(N+P_N(\delta))\); hence the simple sparse-collision criterion
still cannot close a Heisenberg window with \(T\asymp N\) and
\(T\delta\to\infty\). Neither (1) nor (2) evaluates the signed
pair statistic of the specified quantum map. The independent physical
finite-edge replacement error is unchanged.

This is an elementary, non-extremal time-window approximation, not a
claim that the underlying large-sieve localization principle is new;
compare [J. D. Vaaler, *Some extremal functions in Fourier analysis*,
Bull. AMS **12** (1985), 183–216](https://doi.org/10.1090/S0273-0979-1985-15349-2).
The accompanying Lean file proves the finite pair-count/Schur/pigeonhole
facts, not the sinc sandwich, interpolation of physical eigenphases, or
universality.
