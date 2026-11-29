# A two-sided finite Haar CUE unit-window benchmark

For \(N\ge10^6\), the void probability of one mean spacing for
finite Haar CUE lies in \((0.170217412,0.170217426)\).
The same enclosure holds for Sine₂. Recall the projection kernel
and Fredholm determinant [Bornemann, Forrester and Mays,
eqs. (1.8) and (3.5)–(3.7)](https://arxiv.org/abs/1608.04638).
For projection-based computation see [Bornemann](https://arxiv.org/abs/0804.2543).
The six-dimensional calculation and both directions of the bound are
specified separately below.

On \(I=[-1/2,1/2]\), remove the centering phase from the kernel to write
\(K_N=N^{-1}\sum_j |e_{t_j}\rangle\langle e_{t_j}|\), where
\(e_t(x)=e^{2\pi itx}\) and \(t_j=(j+1/2)/N-1/2\). The sine kernel
uses the integral over \([-1/2,1/2]\) instead. Both are trace-one
positive contractions. Compress \(K_N\) to the six orthonormal
functions \(\sqrt{2i+1}\,P_i(2x)\), \(i=0,\ldots,5\), with Legendre
polynomials \(P_i\). Call the compression \(A\). Its sorted eigenvalues,
padded with zeros, are termwise no larger than those of \(K_N\)
by the min-max principle. Telescoping products of \(1-\lambda_i\)
gives
\[
 0\le \det(I-A)-\det(I-K_N)\le 1-\operatorname{tr} A.
\]
For the infinite operator, apply the same product argument to
finite truncations and pass to the trace-class limit.

Define \(F_i(t)=\int_I P_i(2x)e^{2\pi itx}\,dx\).
Derivatives through order two have bounds \(1,\pi,\pi^2\),
so the second derivative of \(F_i\overline{F_j}\) is bounded
by \(4\pi^2<40\). The midpoint error is at most \(40/(24N^2)\)
per unnormalized entry. Opposite parity entries vanish by reflection.
Replace the exponential in \(F_i\) by its degree-20 Taylor
polynomial using \(3141592653589793/10^{15}\) for \(\pi\);
Machin's identity and alternating arctangent truncation certify
the error \(<10^{-15}\) in the constant. On this domain the Taylor
error is at most \((8/5)^{21}/21!<5\cdot10^{-16}\), using the
integral remainder for the complex exponential along the real
frequency segment. The phase error costs less than \(5\cdot10^{-16}\).
Thus the product approximation costs below \(3\cdot10^{-15}\),
and the total entry error is below \(2\cdot10^{-12}\), including
midpoint discretization when \(N\ge10^6\). The integral case omits
the latter error.

Normalization costs at most eleven, and matrix dimension six
makes the operator norm error at most \(132\cdot10^{-12}\).
The trace error has the same bound by summing six diagonal errors.
For determinant comparison use Hermitian eigenvalue perturbation
and telescope the six factors, each of modulus at most
\(1+132\cdot10^{-12}\). The determinant error is below \(8\cdot10^{-10}\).
The [rational replay](../../computations/verification/cue_six_legendre_replay.py)
generates the polynomials by their recurrence and exactly integrates the
proxy using monomial moments. It verifies both strict endpoints
with all error allowances.

For an independent finite-to-limit estimate, put \(R(t)=|e_t\rangle
\langle e_t|\). Differentiating the rank-one operator twice yields
\(\|R''(t)\|_1\le2\pi^2(1/\sqrt5+1/3)\). The midpoint rule in
trace norm gives \(\|K_N-K_{\rm sine}\|_1<0.65/N^2\).
The ordered eigenvalue \(\ell^1\) difference is no larger than
the trace norm distance; telescoping the probabilities gives the
same bound on their absolute difference. This benchmark is not
a statement about the BGS model.
