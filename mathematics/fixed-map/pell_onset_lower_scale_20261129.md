# Odd Pell dimensions delay uniform one-spacing convergence

Use the [canonical kick](fixed_map_path_model.md). Let \(C_1\) count
eigenangles in a forward window of one mean spacing at a uniform origin.
Let \(N_{0.05}(\tau)\) be the least integer \(N_0\) such that for every
odd \(N\ge N_0\) the probability of \(C_1=0\) differs from Sine₂ by at
most \(0.05\), or \(+\infty\) if there is no such integer. With
\(E=1+\sqrt2\), for this **uniform over sizes** onset,
\[
 \liminf_{\tau\to0,\;\tau\ne0}
  |\tau|\sqrt{\log(1/|\tau|)}\,N_{0.05}(\tau)
 \ \ge\ \frac{\sqrt{\log E}}{4E^2}.
\]
The proof gives a finite failing size at each sufficiently small
nonzero coupling. It does not establish convergence at a fixed
coupling, an infinite failing sequence at such a coupling, or an
optimal onset scale.

## A uniform Pell return bound

Write \(\alpha=E^2\) and \(E^r=u_r+v_r\sqrt2\). For odd \(r\ge17\),
put \(N=u_r=(E^r-E^{-r})/2\), which is odd, and \(t=N\tau\).
Integer coordinates are those of multiplication in \(\mathbb Z[\sqrt2]\),
so \(S\) acts as \(E^2\). The norm of \(E^r\) is \(-1\), giving
\(S^r-I=2N E^r\) in these coordinates and \(M_N^r=\rho I\)
by exact Weyl covariance and irreducibility. Also \(N>\alpha^{r/2}/3\).
Parity \(u_r\equiv1\bmod2\) follows directly by multiplication by \(E\).

In the periodic Weyl expansion the nonzero label coordinates are
\(|l|\le1,\ |k|\le9\). Both embeddings of the corresponding
quadratic integers are bounded by 14 in absolute value. If a label
had smaller period \(d\mid r\) modulo \(N\), then \(d\le r/3\)
since \(r\) is odd. Each integer coordinate of \((S^d-I)v\)
is bounded by \(28\alpha^d<N\), using
\(\alpha^{r/6}>84\) (already true at \(r=17\)). The zero congruence
would imply a zero integer vector, impossible for this hyperbolic
\(S^d\) and a nonzero \(v\). Each input orbit therefore has exactly
\(r\) different labels.

Use normalized Hilbert–Schmidt norm and write
\(A_j=M_N^j A_NM_N^{-j}\). The sum \(\mathcal A=\sum_{j<r}A_j\)
has norm at most \(C\sqrt r\), with \(C=6/5\) the
[absolute coefficient bound](inert_band_two_20261129.md#inert-clock-and-exact-matrix-bound):
each input orbit is orthonormal. For two input labels and a centered
lag \(d\), the integer Weyl determinant has absolute value at most
\(140\alpha^{|d|}\). This follows from the two-embedding determinant,
whose numerator has absolute value at most \(2\cdot14^2\alpha^{|d|}\)
and whose change-of-basis denominator is \(2\sqrt2\).
Exact covariance reduces the commutator between times \(i,j\) to
the lag \(j-i\bmod r\), and the phase identity for the periodic Weyl
product bounds each commutator by
\(\min(2,2\pi\cdot 140\alpha^{|d|}/N)\)
before multiplying by the input masses. In the index
\(q=(r-1)/2-|d|\ge0\) this is bounded by
\(\min(2,2640\,5^{-q-1/2})\), using \(\alpha>5\) and \(\pi<22/7\).
The first five terms have total at most 10 and the remaining geometric
sum is less than \(1/2\). Each positive circular distance occurs in
exactly \(r\) unordered time pairs. Successive two-factor Duhamel
bounds on the product of the \(r\) kicks then give
\[
 \|\rho^{-1}U_N^r-e^{it\mathcal A}\|_2
  \le \tfrac12t^2\sum_{i<j}\|[A_i,A_j]\|_2
  < \tfrac{21}{4}C^2rt^2.
\]
The distance to identity is at most this plus \(C|t|\sqrt r\).
If \(|t|\sqrt r\le1/4\), its bound is \(0.7725<0.773\), so the normalized
return trace has modulus greater than \(1-0.773^2/2>0.701\).

## A finite failing size at each small coupling

At \(r\ge17\) odd, \(r/N<3r/5^{r/2}<0.01\). The count Fourier
coefficient at frequency \(r\) has modulus
\[
 N^{-1}|\operatorname{Tr}U_N^r|\,
          \frac{\sin(\pi r/N)}{\pi r/N}.
\]
The sinc exceeds \(0.98\) by \(\sin x/x\ge1-x^2/6\), so exact
mean count one and
\(\mathbb E|C_1-1|=2\Pr(C_1=0)\) imply physical void above \(0.34\).
Both finite CUE and Sine₂ have
[void less than 0.212](all_prime_void_20261129.md#a-reference-certificate-common-to-finite-haar-and-sine).
Thus each such dimension fails the \(0.05\) criterion.

For small \(|\tau|>0\), choose the last odd \(r\ge17\) satisfying
\(4|\tau|u_r\sqrt r\le1\). The next odd index fails the inequality.
Since \(u_r\sim E^r/2\) and \(u_{r+2}/u_r\to E^2\), these two
inequalities give \(r\sim\log(1/|\tau|)/\log E\) and
\[
 u_r > \frac{u_r/u_{r+2}}{4|\tau|\sqrt{r+2}}.
\]
The observed failure at size \(u_r\) forces \(N_{0.05}(\tau)>u_r\),
and the asserted constant follows.

The [Lean companion](../../formalization/Bgs/PellOnsetRounding.lean)
checks the terminal integer and rational inequalities only, not the
Weyl/Duhamel estimates, the arithmetic proof, or the limiting step.
