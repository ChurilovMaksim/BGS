# Excess small gaps in the original spectrum at N = 41^33

**Claim ID:** `BGS-TRACE-829`.

The [native first-return theorem](physical_native_41_n33_full_first_period_two_energy_gauges.md) (BGS-TRACE-825) supplies the sole dynamical input. It applies to the complete original zero-character fixed-strength operator \(U\), at \(N=41^{33}\), with \(T=5N/41\), \(M^T=\omega I\), and
\[
  \delta:=1-\operatorname{Re}\bigl(\overline{\omega}\,\operatorname{tr}_N U^T\bigr)<0.0751,
  \qquad \operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\]
All statements below use that original spectrum, not a late power, a marked operator, a selected sector, or a static approximation.

## Finite statement

Use unfolded units, so the circle has length \(N\) and its mean spacing is one. Let \(G_N(R)\) be the fraction of all \(N\) consecutive cyclic gaps strictly less than \(R\), and let \(A_N(R)\) be \(1/N\) times the number of ordered distinct-index pairs with circular distance strictly less than \(R\). Eigenphases are counted with multiplicity. For the original spectrum,
\[
 G_N(1/2)>0.24219,\qquad A_N(1/2)>0.48439.
\]
At the same dimension the CUE expectations satisfy
\[
 \mathbb E_{\rm CUE} G_N(1/2)<0.13712,\qquad
 \mathbb E_{\rm CUE} A_N(1/2)<0.27424.
\]
In particular the nearest-neighbor and ordered-pair excesses exceed \(0.10507\) and \(0.21015\), respectively. These are deterministic statistics of the native spectrum compared with ensemble expectations, not probability bounds on what a CUE sample can exhibit.

There is also a bounded binary witness on \([0,1)\). It equals one if a point in \([0,1/2)\) is followed by a gap of length at least \(1/2\), and zero otherwise. For the native spectrum with a uniform circular origin its expectation is less than \(0.378905\); the finite CUE and Sine\(_2\) expectations are each greater than \(0.43144\). The expectation discrepancy exceeds \(0.05253\).

## From one native return to the small-gap counts

Choose any \(\mu\) with \(\mu^T=\omega\), and write the eigenvalues of \(\mu^{-1}U\) as \(\exp(2\pi i\theta_i)\), with \(\theta_i\) in turns modulo one. A global phase rotation does not affect gaps. Taking principal arguments, put \(b_i=\arg\exp(2\pi iT\theta_i)\in[-\pi,\pi)\). Then
\[
 \delta=\frac1N\sum_{i=1}^{N}(1-\cos b_i).
\]
Choose \(\beta=153/200\). The \(T\) disjoint intervals about the Cartan grid \(r/T\) of radius \(\beta/(2\pi T)\) contain precisely the eigenphases with \(|b_i|\le\beta\), with a consistent endpoint convention. The fraction \(f\) they contain satisfies
\[
 f\ \ge\ 1-\frac{\delta}{1-\cos\beta},\qquad
 1-\cos\beta\ \ge\ L_\beta:=\frac{\beta^2}{2}-\frac{\beta^4}{24}.
\]
The first inequality follows by counting the costs of all eigenphases outside the intervals; the second is the alternating cosine bound. Since \(L_\beta>0.0751/0.27\), we have \(f>0.73\).

Divide each interval into four equal disjoint subintervals (assign split endpoints to one side). Each has unfolded diameter
\[
 \frac{\beta (N/T)}{4\pi}<0.49945<\frac12,\qquad N/T=41/5.
\]
If one subinterval contains \(c\) phases, it forces at least \(\max(0,c-1)\) consecutive cyclic gaps shorter than \(1/2\), even if the subinterval crosses the origin. It also provides \(c(c-1)\ge 2c-2\) ordered distinct-index short pairs. Distinct subintervals do not duplicate any counted gap or pair. Summing over the \(4T\) subintervals gives
\[
 G_N(1/2)\ \ge\ f-\frac{20}{41},\qquad
 A_N(1/2)\ \ge\ 2f-\frac{40}{41}.
\]
The claimed finite native bounds follow using \(f>0.73\).

## CUE comparison and the bounded local witness

The finite CUE eigenphase density is the squared Fourier Vandermonde. Its determinantal projection uses the first N Fourier characters and, in unfolded units, diagonal density one. Summing that geometric series gives the standard kernel (see [Bornemann, Forrester and Mays, (1.3) and (1.8)](https://arxiv.org/abs/1608.04638v4)); its two-point determinant therefore gives, for \(0<R<N/2\),
\[
 \mathbb E_{\rm CUE} A_N(R)
 =\int_{-R}^{R}\left[1-\left(\frac{\sin\pi x}{N\sin(\pi x/N)}\right)^2\right]\,dx.
\]
Because \(|N\sin(\pi x/N)|\le \pi |x|\), its integrand is at most \(1-(\sin(\pi x)/(\pi x))^2\). For \(|x|\le1/2\) this is at most \(\pi^2 x^2/3\), by \(\sin u/u\ge 1-u^2/6\ge0\) on \(0\le u\le\pi/2\). Every short consecutive gap yields an unordered endpoint pair, counted twice by \(A_N\). Consequently
\[
 \mathbb E_{\rm CUE} A_N(1/2)\le\pi^2/36<0.27424,\qquad
 \mathbb E_{\rm CUE} G_N(1/2)\le\pi^2/72<0.13712.
\]

For the binary witness, two beginnings of gaps of length at least \(1/2\) are separated by at least \(1/2\), so at most one lies in \([0,1/2)\). At a repeated eigenphase only the last point in its cyclic ordering can begin a long gap; earlier repetitions have zero gaps. With a uniform circular origin the expected indicator is therefore exactly \((1-G_N(1/2))/2\) for the deterministic spectrum, and this identity also holds in expectation for CUE. It uses no moment bound for unbounded local counts.

For stationary Sine\(_2\), intensity one gives an expected \(1/2\) points in \([0,1/2)\). The expected number there followed by another point at distance strictly less than \(1/2\) is at most
\[
 \frac12\int_0^{1/2}\left[1-\left(\frac{\sin\pi x}{\pi x}\right)^2\right]\,dx
 \ \le\ \frac{\pi^2}{144}.
\]
This follows by counting all forward pairs with that separation and their first point in \([0,1/2)\). Subtracting from \(1/2\) bounds the Sine\(_2\) witness expectation below by a number strictly greater than \(0.43144\).

## Conditional tower criterion

Suppose that along an unbounded subsequence of \(N=41^n\), at the *same fixed physical coupling and boundary condition*, the literal demodulated first-return deficit at \(T=5N/41\) satisfies \(\delta\le0.10\), with the corresponding scalar bare return \(M_N^T=\omega_N I\) at those dimensions. This hypothesis is **not** known from TRACE-825, which gives the finite bound at \(N=41^{33}\). Since \(L_\beta>0.10/0.36\), the same four-subinterval argument gives \(f>0.64\), hence
\[
 G_N(1/2)>0.15219,\qquad
 \mathbb E_{\rm origin} B<0.423905.
\]
This stays more than \(0.00753\) below the Sine\(_2\) witness expectation. The indicator is a continuity test almost surely under Sine\(_2\): configurations are locally finite and simple, and the continuous correlation densities exclude points at the endpoints \(0,1/2,1\) and pairs separated by exactly \(1/2\) almost surely. Therefore the assumed deficit bound along that subsequence would rule out convergence of the uniformly recentered original spectra to Sine\(_2\) along it.

The finite theorem and this conditional criterion concern local gap statistics. Neither gives the sign of the original canonical signed Heisenberg-band form factor relative to \(8/3\), and no unconditional infinite-subsequence conclusion is asserted.

The [exact rational replay](../../computations/verification/replay_native_41_n33_small_gaps_from_first_return.py) checks the scalar guards only. It does not recompute TRACE-825 or diagonalize \(U\).
