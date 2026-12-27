# Stable arbitrary-time readout and a microscopic endpoint-stability barrier

**Claim ID:** `BGS-TRACE-373`

**10 December 2026.** The first result is a finite approximation for the literal model at every time. The second explicitly changes the bare quantizer to isolate what the first result and knowledge of the edge cannot imply. Neither computes the Heisenberg-time energy limit.

## No large-time factor in the original stable low-charge readout

In [the exact finite centered word](marked_energy_finite_all_time.md) use the continuous displacement parameter \(s\), and write \(P_m(s)\) for the matrix product (not its trace). The previous [December 9 bounded-weight readout](physical_same_time_low_weyl_mark_readout_20261209.md) on \(N<m<2N\) includes an \(m e^{-cN}\) truncation error and uses the frequency support of the plane word. The following independent proof uses the **exact analytic translated product**. For all odd \(N\ge3\), all \(m\ge1\), all \(1\le D\le N/1000\), and the fixed small physical coupling interval, the same smooth high-frequency stencil has
\[
 \left\|P_m(0)+\sum_{0<|j|\le D}a_jP_m(j)\right\|\le C e^{-D/2},
 \quad a_0=1,\quad\sum_j|a_j|\le C.                                \tag{1}
\]
Here \(a_j\) depend only on \(D\) and a single fixed bump. No upper bound on \(m\) appears. The absolute corresponding trace error is at most \(CNe^{-D/2}\), with the known individual phases and the exact centered-compatible inserted traces. Thus for each fixed \(A>0\), \(D=O_A(\log N)\) gives \(O_A(N^{-A})\) absolute error at **any** time. The sample fibres are truly distinct and noncentral when the native grid denominator \(q_m>2D\); at small \(m\) the identity still holds but such an informational interpretation would be incorrect. This is an approximation, not an independence or an evaluation of the sample traces.

To prove (1), the entire finite Fourier sum is the actual midpoint symbol. For \(|\Im s|=|y|\le N/100\), realness and paired opposite Weyl labels show that the anti-Hermitian part of \(A_\ell(s)=N\tau\operatorname{Op}_N g(\cdot+s d_\ell/N)\) has norm at most
\[
 N|\tau|\sum_k |c_k|\sinh(2\pi |k\cdot d_\ell||y|/N)
 \le 2 C_1|\tau|\, |y|\,\|d_\ell\|_\infty .
\]
Indeed \(\|k\|_1\le10,\|d_\ell\|_\infty\le1/\sqrt2\), so each sinh argument is below one and \(\sinh t\le2t\) on this interval. Grönwall for \(\exp(ivA_\ell(s))\), \(0\le v\le1\), and \(\sum\|d_\ell\|_\infty\le1/\sqrt2\) give
\[
 \|P_m(s)\|\le e^{67|\tau| |y|}.
\]
This estimate holds uniformly in \(m\), without truncating each kick.

Take an even, nonnegative smooth probability density \(\phi\) supported at torus distance at most \(1/25\) from \(1/2\); let \(J_D=\cos^{2D}(\pi\theta)/\int\cos^{2D}(\pi\theta)\) and \(a_j=\widehat\phi(j)\widehat J_D(j)\) as in the earlier readout. The normalization is at least \(1/(2D+1)\) by the maximal central binomial term. On the complex disc of radius \(1/10\) about each \(\theta\in\operatorname{supp}\phi\), \(|\cos\pi z|<0.6\): its square is bounded by \(\sin^2(0.14\pi)+\sinh^2(0.1\pi)<0.36\). By Cauchy's inequality for \(J_D\), its normalized \(r\)-th derivative divided by \((2\pi)^r\) has modulus at most \(r!(2\pi/10)^{-r}(2D+1)(0.36)^D\) there at the center. Integrating derivatives against \(\phi\) gives the same bound on \(|\sum_j a_j j^r|\).

Expand \(P_m(s)\) at zero to degree \(D\) by Cauchy using radius \(10D\le N/100\). The coefficient norms are bounded by \(e^{670|\tau|D}(10D)^{-r}\). On all sample integers the remainder is \(O(e^{670|\tau|D}10^{-D})\). For the polynomial, the moment bound and \(r!\le D^r\) give a geometric sum of ratio \(1/(2\pi)\); for the remainder use \(\sum|a_j|\le\sum|\widehat\phi(j)|<\infty\). Since \(|\tau|\le2\pi10^{-12}\), the resulting polynomial-in-\(D\) times exponential error is bounded by \(C e^{-D/2}\). This proves (1).

## Why even a microscopically accurate quantum edge alone cannot control Heisenberg time

The [earlier spectral rounding obstruction](rounding_simple_spectrum_endpoint_barriers.md) already shows that an \(O(1/N)\) change of quantizer can destroy endpoint conclusions. Here the new observation is stability of the **full edge operator** under that change while holding **all translated relative kicks exactly fixed**.

Fix \(t_0>0\), \(m_N=\max(1,\lfloor t_0N\rfloor)\), and round each eigenangle of the original \(U\) to the nearest \(m_N\)-th root of unity to form \(V\) in the same eigenspaces. Then \(\|U-V\|\le\pi/m_N\) and \(V^{m_N}=I\). Define \(V(a)=U(a)U^{-1}V\). Thus every translated relative kick equals the original one **exactly**: \(V(a)V^{-1}=U(a)U^{-1}=D(a)\). Construct the infinite reduced edge products \(E_j'\) using \(V,V(a)\) and the original signed early/late displacements, replacing the conjugating powers of the bare one-step matrix in the two norm-convergent products. For a factor with displacement \(j\lambda^{-r}w/N\) and conjugating power \(k=r\) or \(k=-(r+1)\), compare the conjugations of \(D-I\), not of \(D\). The factor difference is bounded by
\[
 2|k|\,\|V-U\|\, C_1 |\tau j|\lambda^{-r}\|w\|_\infty .
\]
There is no loss from other factors, which are unitary. Summing the convergent geometric moment gives \(\|E'_j-E_j\|\le C|\tau j|/m_N\). In particular the full reduced operator is stably known to this accuracy, not merely its leading classical symbol or finitely many Sobolev norms. For any \(r_N=o(N)\),
\[
 N^{-1}|\operatorname{Tr}(V^{r_N} E'_j)-\operatorname{Tr}(U^{r_N}E_j)|
 \le r_N\pi/m_N+O(|\tau j|/m_N)=o(1).
\]
Yet \(N^{-1}\operatorname{Tr}(V^{m_N}E'_j)=N^{-1}\operatorname{Tr}E_j+O(|\tau j|/m_N)\to z_j\), by the physical edge trace correspondence for the original \(E_j\). Taking the coherent symmetric edge gives its real normalization \(\mu\). Consequently the normalized *reduced* marked energy of the altered matrices gives mass tending to one at times tending to \(t_0\), inconsistent with the diffuse CUE target. This statement does not require the unchanged original to obey CUE, and if the altered sequence lacks local tightness it certainly cannot converge to that target. The exact bare metaplectic operator has been removed. No claim is made that the altered finite matrix family has the physical plane Bloch identity or quantizes the literal model at the microscopic accuracy required for its spectral law.

The [explicit stencil](marked_explicit_readout_stencil.md) gives closed-form weights with total variation below 35.

**Normalization convention.** Any extension of the rounded-atom construction to another charge uses a nonzero normalizing moment z_j (or mu_j, in the corresponding classical notation). The original j=1 result satisfies this hypothesis. A zero moment is not divided by.
