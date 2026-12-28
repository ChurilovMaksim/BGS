## Sharp stability boundary for the weak microscopic point-process law

**Project priority.** The sufficient transport estimate (9), including its
trace-norm constant and weak-continuity consequence, is prior BGS-TRACE-364,
§1 of *Microscopic precision and exact pair-test stability* (see below).
The single-phase Lipschitz argument is also BGS-TRACE-1877, §1 of
*Rank-one de-averaging for the full microscopic law*. They are recalled
with a direct factor proof here. The matching theorem adds the quantitative
opposite direction for a single spectrally adaptive rank-one perturbation
at every fixed positive budget. The project already had higher-rank
microscopic rounding counterexamples (TRACE-364 §2); no first claim is
made for the absence of arbitrary-rank norm stability.

For arbitrary unitaries \(U,V\in U(N)\), not necessarily simple, let
\(\xi_U^X,\xi_V^X\) be their unfolded period-\(N\) point measures with
multiplicity, using the **same** uniform origin \(X\) on the length-\(N\)
circle. Write \(e^{2\pi i s_j}\) for the eigenvalues of \(VU^*\) with
\(s_j\in(-1/2,1/2]\), and set \(A(U,V)=\sum_j|s_j|\). For every real
\(f\in C_c^1(\mathbb R)\), in every dimension,
\[
 \mathbb E_X|\langle\xi_V^X-\xi_U^X,f\rangle|
 \ \le\ \|f'\|_{L^1} A(U,V)
 \ \le\ \tfrac14\|f'\|_{L^1}\|V-U\|_1 .                       \tag{9}
\]
The input spectra, the multipliers and their eigenspaces are deterministic;
only \(X\) is random.

**Proof.** First change \(U\) by a positive multiplicative rank-one rotation
through \(s\in(0,1/2]\). For simple \(U\), the closed interlacing lifts in
(1) give nonnegative unfolded displacements
\(d_j=N(\eta_j-\theta_j)\) satisfying \(\sum d_j=Ns\).
For \(s<0\), reflect the circle and obtain displacements of the opposite
sign with \(\sum |d_j|=N|s|\). Triangle inequality, summation over the
period translates and averaging \(X\) give
\[
 \mathbb E_X|\langle\xi_V^X-\xi_U^X,f\rangle|
 \le \frac1N\sum_j\int_{\mathbb R}|f(x+d_j)-f(x)|\,dx
 \le \|f'\|_1 |s|.
\]
For \(s=0\) the claim is immediate. At fixed \(N\) the left-hand side is
continuous in \(U,V\) for the common uniform shift: the periodization of
\(f\) is uniformly continuous, the two eigenvalue multisets are
continuous, and boundedness on the compact circle permits averaging.
Approximating \(U\) by simple matrices therefore removes the simplicity
condition without perturbing the rank-one multiplier. Factor \(VU^*\)
using its orthogonal eigenprojections into rank-one multipliers of angles
\(s_j\). Telescope at the same origin; the intermediate matrices may be
multiple, already covered. Finally \(2|\sin(\pi s_j)|\ge4|s_j|\) and
\(\|V-U\|_1=\sum_j2|\sin(\pi s_j)|\), proving (9).

If \(\|V_N-U_N\|_1\to0\), the two sequences have identical weak
subsequential point-process limits: for \(f\ge0\), the difference of their
Laplace functionals is bounded by the left-hand side of (9), since
\(\exp(-x)\) is 1-Lipschitz on the nonnegative axis. Smooth nonnegative
compact tests determine vague local convergence (extend to continuous
compact tests by uniform approximation; the expected count of a bounded
support interval equals its length for both spectra). Tightness of the
point measures also follows from these first local count bounds.

Conversely, no fixed positive trace-norm bound, however small, can
guarantee preservation of simple intensity-one local statistics: choose
any \(0<\sigma\le1/2\) with \(2\sin(\pi\sigma)\) below that bound, and
apply (1)–(2) to any simple input array. A **single** spectrally chosen
rank-one factor satisfies both that trace-norm cap and the same
operator-norm cap and creates a positive density of double sites. By the
double-site counting argument, that perturbed array cannot converge to a
simple process of intensity one, even if the input does. This necessity
is for uniform stability over all perturbations/spectra, not a necessity
for a specific pair of sequences (a fixed scalar rotation, for example,
does not change the common-origin law). Mere operator-norm \(o(1)\) with
unbounded rank is not covered by the sufficient condition. No conclusion
about the literal fixed native kick is reversed.
