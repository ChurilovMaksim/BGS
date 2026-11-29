# A period-sensitive Fejér obstruction to the one-spacing void law

In the [canonical model](fixed_map_path_model.md), let \(N\ge3\) be odd and \(r=\operatorname{ord}_N S\). If
\[
r\le N/2,\qquad |\tau|\le \frac1{100N r^{2/3}},
\]
the probability of an empty interval of one unfolded mean spacing is greater than \(0.31\). Its gap to Sine₂ exceeds \(0.098\). In particular the obstruction works without prescribing a Pell family: the coupling envelope improves with the period deficit \(N/r\). It gives a finite test at a fixed nonzero coupling when the hypotheses hold; it does not imply infinitely many such sizes at that coupling.

## Adaptive cutoff and normalized return

Use \(\|T\|_2^2=N^{-1}\operatorname{Tr}(T^*T)\). If \(r\ge2\), put \(t=N\tau\), \(c=1/100\), \(t_0=c r^{-2/3}\), and \(B=\lceil rt_0\rceil\). The cutoff satisfies \(1\le B\le r/2\): for \(r=2\) it is 1, and for \(r\ge3\) use \(B\le1+r/100\le r/2\). Exact Weyl covariance gives \(M_N^r=\rho I\). The [Fejér estimate](fejer_all_odd_void_20261129.md#the-fejer-estimate), with input mass \(C=6/5\), gives a conjugating unitary and a distance \(\epsilon\) to \(M_N\) such that
\[
r\epsilon
\le C\sqrt{24}(1+C t_0)t_0\sqrt{B r}
  +C^2\sqrt{12}\,t_0^2r\sqrt{r/B}.
\]
The first product involving \(B\) is bounded by \(c\sqrt{r^{-1/3}+c}\), and the second by \(c^{3/2}\), using respectively \(B\le1+rt_0\) and \(B\ge rt_0\). In particular
\[
r\epsilon
\le C\sqrt{24}(1+Cc)c\sqrt{1+c}
   +C^2\sqrt{12}\,c^{3/2}<0.07.
\]
For the last inequality use \(\sqrt{24}<5,\ \sqrt{12}<7/2,\ \sqrt{1+c}<101/100\). Telescoping unitary powers and conjugating back thus give \(\|\rho^{-1}U_N^r-I\|_2<0.07\). If \(r=1\) use \(\|e^{itA_N}-I\|_2\le C|t|\le(6/5)/100<0.07\) directly.

The normalized return trace has modulus greater than \(1-0.07^2/2\), by expanding the squared distance. The modulus of the corresponding Fourier coefficient of the count \(C_1\) of an unfolded unit window is the normalized trace modulus times \(\operatorname{sinc}(\pi r/N)\). The sinc is at least \(2/\pi\) since \(r/N\le1/2\); for example, concavity of sine on \([0,\pi/2]\) gives the chord inequality. Nonzero count Fourier coefficients are unchanged by subtracting the mean one and bounded by \(\mathbb E|C_1-1|=2\Pr(C_1=0)\). Consequently
\[
\Pr(C_1=0) > (1-0.07^2/2)/\pi > 0.31
\]
using \(\pi<22/7\). The [Sine₂ upper void bound](all_prime_void_20261129.md#a-reference-certificate-common-to-finite-haar-and-sine) is \(0.212\). The gap is therefore strictly above \(0.098\).

## Asymptotic scope and comparison

When \(r=o(N)\), the same finite envelope permits a factor proportional to \((N/r)^{2/3}\) beyond the fixed \(N^{-5/3}\) power law. Directly the optimized estimate is \(O(r|t|^{3/2}+|t|\sqrt r)\) for \(t=o(1)\) by taking \(B=\max(1,\lceil r|t|\rceil)\); this follows from \(\sqrt{1+r|t|}\le1+\sqrt{r|t|}\). Thus \(r\le N/2\) eventually and \(|\tau|=o(N^{-1}r^{-2/3})\) imply a void lower limit at least \(1/\pi\), with a separating fixed local statistic. If also \(r/N\to0\), the sinc tends to one, and the lower limit is at least \(1/2\).

At exact odd Pell sizes the [centered-lag estimate](pell_onset_lower_scale_20261129.md) gives a stronger \(r^{-1/2}\) condition in place of \(r^{-2/3}\) on the scaled kick \(t\). The present theorem instead uses only the full period and the uniform orbit-loss bound; no special Pell form or primality of \(N\) enters.
