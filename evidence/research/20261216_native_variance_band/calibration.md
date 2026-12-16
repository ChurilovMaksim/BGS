# Finite calibration and the meaning of the physical variance targets

For the finite \(N\)-point circular unitary ensemble (CUE) on the length-\(N\) circle, the normalized determinantal kernel gives
\[
 Q_{\mathrm{CUE},N}(s)
   =s-2\int_0^s (s-u)\left[\frac{\sin(\pi u)}{N\sin(\pi u/N)}\right]^2du .
\]
Equivalently it is \(2\pi^{-2}\sum_{m\ge1}\min(m,N)\sin^2(\pi m s/N)/m^2\) by the exact CUE power expectation. For \(0\le s\le N/2\) this is \(O(\log(2+s))\), by splitting at \(m=N/s\) and \(m=N\), with the determinantal bound \(Q_{\mathrm{CUE},N}(s)\le s\) for \(s\le1\). Its fixed-\(s\) limit \(Q_*(s)\) replaces the kernel ratio by \(\sin(\pi u)/(\pi u)\); in particular \(Q_*(1)=0.3441625935\ldots\).

If the actual \(Q_N(s)\to Q(s)\) for every fixed \(s\) and
\[
 \lim_{R\to\infty}\limsup_N \int_R^{N/2}\frac{Q_N(s)}{1+s^2}\,ds=0,
\]
the exact signed identity of the [main proof](../../../mathematics/fixed-map/physical_native_variance_band_criterion.md) gives
\[
 V_N-\mathbb E_{\rm CUE}V_N\to\int_0^\infty g''(s)[Q(s)-Q_*(s)]\,ds,\qquad
 g(s)=\Re\widehat w(s).
\]
Indeed \(G_N''\to g''\) locally uniformly, squared window counts are monotone in \(s\) at each origin and bound the local variance, and the previous curvature comparison controls the tails. In particular \(Q=Q_*\), with the weighted tightness assumption, would yield \(V_N\to8/3\), since the finite CUE band expectation is \(\sum_mw(m/N)/N\). Neither the actual pointwise variance limit nor the tightness bound has been proved by this calculation.

## Native finite diagnostics and continuous coupling

The bare dense check uses the exact midpoint Fourier-phase convention (up to an irrelevant global phase) from TRACE-455. The kick row sum obeys \(\|A_N\|<2\): in the diagonal the cosine contributes at most \(1\), the nonnegative factor bounded by \(4\) contributes at most \(0.4+0.04\), the constant shift at most \(0.1\), and the two off-diagonal entries total at most \(0.04\). The path from \(M_N\) to \(e^{iN\tau A_N}M_N\) sweeps the eigenphases by at most \(N\tau\|A_N\|/(2\pi)<N\tau\) turns in cyclic order. This follows by the eigenphase derivative along the unitary path (within a repeated eigenspace use the compressed Hermitian generator); the sorted periodic lifts give the same bound through all crossings. Hence every anchored unfolded gap changes by at most \(2\tau N^2\). Both \(|x-l|\) and \(|x'-l|\) are bounded by \(N\), so the change in \(A_N\) is at most \(8\tau N^3\). The triangular close-pair formula for \(Q_N(1)\) gives a difference at most \(4\tau N^3\). Telescoping the \(m\)-th unitary power gives \(|z_m-z_m^{\rm bare}|\le 2m\tau N\); summing the squared-modulus differences in the band gives a total change \(\le7(8/3+16/N)\tau N^3<100\tau N^3\).

This separates a rigorous finite *coupling-difference* cap from the floating-point diagnostics of the bare matrices; it is not a certified bound on floating roundoff and does not resolve the tiny splitting of degenerate bare phases. The effect of coupling on these continuous statistics in the nine tested dimensions is much smaller than the displayed floating precision. No uniformity at growing \(N\) follows.
