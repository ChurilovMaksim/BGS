# Bounded Poisson-height separation at the original odd dimensions

Keep the [original model](fixed_map_path_model.md) at \(\tau=10^{-80}\).
For a uniform origin let \(Y=\operatorname{Im}G_N(u,2i)\), the linear
statistic of the periodized height-two Poisson kernel in unfolded
coordinates, and let \(B=\min((Y-1)^2,9)\). Its expectation under Haar
CUE minus its physical expectation is strictly greater than:

| Odd dimensions | Gap |
| --- | ---: |
| The [pinned prime](inert_band_two_20261129.md), approximately \(2\cdot10^{45}\) | 0.00312 |
| \(11\) | 0.00008 |
| \(11^k\), \(2\le k\le43\) | 0.00085 |

These are finite comparisons with same-dimensional Haar CUE. They do
not decide the fixed nonzero coupling limit on any unbounded sequence.

## Ordered transport at height R

Let the reference minimum gap be \(h>0\) in unfolded units, and let an ordered cyclic match have unfolded RMS \(m\). Write \(V_R=\operatorname{Var}Y_R\). Then
\[
 |\sqrt{V_R(U)}-\sqrt{V_R(M)}|
 \le \frac{m}{eR\sqrt h}\left(2+\frac{4h}{3eR}\right).
\]
Indeed, in the dual of the two-sided Poisson-weighted trace vector let \(F(x)=\sum_{n\ne0} a_n e^{-2\pi R|n|/N}e^{2\pi i n x/N}\). Normalize \(\sum|a_n|^2=1\). Parseval and \(xe^{-Rx}\le1/(eR)\), \(x^2e^{-Rx}\le4/(e^2R^2)\) give \(\|F'\|_{L^2(dx)}\le\sqrt N/(eR)\), \(\|F''\|_2\le4\sqrt N/(e^2R^2)\). At interpolation parameter \(s\), use disjoint centered arcs of length \(\ell=h(1-s)\) around the matched interpolation locations \(x_j(s)\). Integrating each centered-arc fundamental theorem bound, and then Cauchy–Schwarz for the derivative of \(|F'|^2\), gives
\(\sum_j|F'(x_j(s))|^2\le\ell^{-1}\|F'\|_2^2+\|F'\|_2\|F''\|_2\).
Apply Cauchy–Schwarz to the displacement pairing, divide by \(N\), and integrate in \(s\). The integral bound \(\int_0^1\sqrt{(1-s)^{-1}+a}\,ds\le2+a/3\) follows by the substitution \(\sqrt{1-s}\) and concavity of the square root. Using both positive and negative Fourier modes absorbs the usual factor two in the variance without changing the derivative sup bounds. The reference is simple and the known minimizing matches are cyclically ordered.

## Outward bounds for all of the stated sizes

Let \(a=8\pi\), \(q=e^{-a/N}\), and \(z=a/(2N)\). The exact finite Haar
trace formula gives
\[
 V_2^{\mathrm{CUE}}=\frac{2q(1-q^N)}{N^2(1-q)^2}
 =\frac{2}{a^2}(1-e^{-a})\left(\frac z{\sinh z}\right)^2.
\]
For \(N\ge121\), use \(\sinh z/z\le(1-z^2/6)^{-1}\), by
\((2j+1)!\ge6^j\). The lower bound is increasing in \(N\) and is
greater than 0.00315 already at 121. For \(N=11\) separately the
outward exponential enclosure gives a lower bound above 0.0020.

At the pinned prime the bare squared trace is one off multiples of
\(N+1\) and \(N^2\) at those multiples, so
\[
 V_2(M)\le\frac{2}{Na}+\frac2{e^a-1}<(6\cdot10^{-6})^2 .
\]
The bare gap is \(h=N/(N+1)>0.999\) and the certified unfolded RMS
is below 0.000491. The ordered transport bound gives physical
variance below \(4.5\cdot10^{-8}\).

For \(N=p^k\), \(p=11\), put \(c=12a/11\). The arithmetic layers
in the [exact tower proof](eleven_power_clock_20261129.md) give
\[
 V_2(M)=\frac{2}{N^2(e^{a/N}-1)}
       +2(1-p^{-2})\sum_{d=0}^{k-1}\frac{p^{-2d}}{e^{c p^{-d}}-1}.
\]
For \(k\ge3\), keep the first three terms of the sum with outward
exponential bounds. The remaining sum is at most
\(2(1-p^{-2})c^{-1}\sum_{d=3}^{k-1}p^{-d}\).
The removed first term is at most \(2/(a p^k)\), which is exactly
\(2(1-p^{-2})c^{-1}\sum_{d=k}^\infty p^{-d}\). Thus the total
remainder is at most \(2/(a p^3)\), uniformly in \(k\), including
the boundary \(k=3\). Check \(k=2\) directly. The resulting bare
variance bound is 0.002072 for all \(k\ge2\), and the bare RMS in
the variance norm at \(k=1\) is below 0.0433.
The unfolded matching RMS is below 0.005 for \(4\le k\le43\).
For \(k\le3\), the direct operator comparison gives unfolded
RMS at most \(3N^2|\tau|/10<10^{-72}\) from the global chord
bound and the kick mass. With \(h=11/12\) the physical variance is
below 0.00228 for \(2\le k\le43\), and below 0.0019 for \(k=1\).
Strict inequalities are certified by the exact replay.

## Explicit Haar clipping loss below 0.00002

At \(R=2\), \(Y=\sum_j f_N(x_j)\) with \(f_N\ge0\) the periodization on the unfolded \(N\)-circle of \(2/[\pi(x^2+4)]\). Its integral is 1 and its maximum is at zero by the nonnegative Fourier coefficients. For \(N\ge11\), its maximum is at most \(1/(2\pi)+2\pi/(3N^2)<1/5\), by the sum of the periodized tails. For Haar the unfolded projection correlation densities satisfy \(\rho_j\le1\) by Gram–Hadamard. Expand the product defining the exponential moment to get
\[
 \mathbb E_{\rm Haar} e^{sY}\le \exp\!\int_0^N(e^{sf_N(x)}-1)\,dx
 \le \exp(5(e^{s/5}-1)).
\]
Use the convex secant on \(0\le f_N\le1/5\) for the last bound. At \(s=5\), the loss from clipping \((Y-1)^2\) at 9 is
\[
 \mathbb E[((Y-1)^2-9)_+]
 =\int_4^\infty 2(y-1)\Pr(Y>y)\,dy
 \le(6/5+2/25)\exp(5(e-1)-20)<0.00002.
\]
There is no lower tail because \(Y\ge0\). For an elementary guard use \(e<11/4\), so the exponent is below \(-45/4\), and \(e^{45/4}>(27/10)^{11}(5/4)>64000\). The physical clipped expectation is at most its variance, proving the three stated margins. The same positivity argument also applies to Sine₂, with unperiodized \(f\). Compact truncation and exact first intensity control the Poisson tails uniformly, so \(B\) is a bounded local-in-law statistic. An infinite subsequence maintaining this physical bound at literal coupling has not been obtained.

## Reproduction

Run the [rational enclosure replay](../../computations/verification/finite_poisson_height_replay.py)
with Python. It checks the alternating Machin series for π, positive series
and geometric majorants for the needed exponentials, and the exact rational
transport and clipping margins. The [Lean companion](../../formalization/Bgs/FinitePoissonHeightRounding.lean) checks five terminal comparisons. The analytical comparison of the operators
and the expectation estimates are not machine-formalized by this replay.
