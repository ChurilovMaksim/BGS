# Actual native curvature delocalization, ordered bulk balance, and sharp log-prefix obstruction

**Companion of the all-dimension gap-peak curvature inverse theorem**, source SHA256 9c571272cd6d8057740a7f56cae8cc17f84a5dd214e7c6ae7950f9d6c2e80f01. Here \(N=41^n\), \(\tau=10^{-80}\), the original zero-characteristic unitary and its own unsmoothed characteristic polynomial. This part is an unconditional statement at the known native logarithmic scale, not just finite inverse uniqueness. Inputs are project-scoped BGS-FM-008 (simplicity), BGS-TRACE-651, equation (L1) (complete raw trace power saving on a logarithmic prefix), and the elementary two-weight inverse/peak identity. No randomization is used. The rank-one transform of a spectral measure and the first-return formalism are classical; for the project's flat-seed convention and previously used short-prefix inputs see TRACE-1599. Here the weights are those of the actual determinant gap extrema, not the root reciprocal-derivative weights of TRACE-2071/2072.

Write \(P\) for the actual monic characteristic polynomial, \(x_i\) for its ordered eigenangles, \(y_i\) for the maximum of \(\log|P(e^{it})|\) in gap \(i\), \(K_i\) for the negative second derivative there, and \(q_i=N/(4K_i)\). Put \(\nu=\sum_i q_i\delta_{y_i}\), \(\mu=N^{-1}\sum_i\delta_{x_i}\). Let \(L=\lfloor C_0\log N\rfloor\) be the length supplied by TRACE-651 (L1), with some fixed \(b>0\) and \(|\widehat\mu(j)|\le C N^{-b}\) for \(1\le j\le L\); Fourier convention \(\widehat\mu(j)=\int e^{ijt}\,d\mu(t)\). Then:
\[
\begin{gathered}
 \max_{1\le j\le L}|\widehat\nu(j)+\widehat\mu(j)|=O(LN^{-2b}),\\
 \sup_{I\text{ circular arc}}|\nu(I)-|I|/(2\pi)|=O(1/L),\qquad
 \sup_{B\text{ contiguous cyclic labels}}\left|\sum_{i\in B}q_i-\frac{\#B}{N}\right|=O(1/L),\\
 \max_i q_i\le \frac{1+O(LN^{-b})}{L+1},\qquad
 \min_i K_i\ge \frac{N(L+1)}{4(1+O(LN^{-b}))},\qquad
 H_\alpha(q)\ge\log(L+1)-o(1)\quad(0<\alpha\le\infty).
 \tag{1}
\end{gathered}
\]
The lower bound for each \(K_i\) means explicitly \(K_i\ge N(L+1)/(4(1+C L N^{-b}))\) for a fixed sufficiently large \(C\). In particular ordered blocks of \(h_N\gg N/L\) consecutive peaks have uniformly asymptotic curvature mass \(h_N/N\), irrespective of their starting label. The inequalities include diverging Shannon entropy and \(L^\infty\) delocalization of these particular intrinsic inverse coordinates. No divergence is concluded for the different root-derivative source weights.

**1. Exact transformation and prefix.** For any cyclic spectral measure \(p\) at \(U\), let \(g(z)=\sum_{j\ge0} m_j z^j=\langle v,(I-zU)^{-1}v\rangle\), \(m_0=1\). If a unitary phase \(\alpha\) multiplies the one-dimensional output at \(v\), the rank-one resolvent identity gives
\[
 g_\alpha=\frac{g}{1+(1-\alpha)(g-1)},\qquad
 g_\alpha-1=\frac{\alpha(g-1)}{1+(1-\alpha)(g-1)} .
\]
Indeed \((I-zU_\phi)^{-1}=(I-zU)^{-1}+(\alpha-1)z(I-zU)^{-1}vv^*U(I-zU_\phi)^{-1}\), or the scalar rank-one inversion yields the same displayed formula. At \(\alpha=-1\), \(2g_{-1}-1=(2g-1)^{-1}\), and flat \(p_i=1/N\) gives precisely \(m_j=\widehat\mu(j)\), \(m'_j=\widehat\nu(j)\) by the companion theorem. The transformation is involutive, not an independence or averaging assumption. For any \(|\alpha|=1\), if \(\sup_{1\le j\le L}|m_j|\le\delta\), expanding in \(g-1\) in the truncated formal series gives
\[
 |m'_j-\alpha m_j|
 \le \sum_{k=2}^j 2^{k-1}{j-1\choose k-1}\delta^k
 =\delta[(1+2\delta)^{j-1}-1].
 \tag{2}
\]
It counts compositions into \(k\) positive parts. If \(L\delta=o(1)\), the new prefix is \(O(\delta)\) uniformly even in \(\alpha\), and (2) is \(O(L\delta^2)\). No estimate of higher coefficients is needed. This proves the first line of (1). The atom and arc estimates below in fact hold throughout that entire phase family for any such original marked prefix; only the reflected flat phase is the intrinsic peak curvature coordinate.

**2. Uniform atoms and arcs, with elementary discrepancy proof.** For a probability \(\lambda\) on the circle with \(\sup_{1\le j\le L}|\widehat\lambda(j)|\le\eta\), the Fejér kernel \(F_L(t)=\frac{1}{L+1}|\sum_{j=0}^L e^{ijt}|^2\) has value \(L+1\) at the origin and mean one. Its convolution with \(\lambda\) is at most \(1+2L\eta\) everywhere. Thus each atom is at most \((1+2L\eta)/(L+1)\). Applied to \(\nu\) this gives the last line of (1), because every Renyi entropy of positive order is at least \(-\log\|q\|_\infty\) (including Shannon and min-entropy). No endpoint curvature upper bound is asserted.

For completeness a self-contained interval estimate is
\[
 \sup_I|\lambda(I)-|I|/(2\pi)|\le C(1/L+\eta\log(2L)).
 \tag{3}
\]
We may take \(L\ge4\). On \(|t|\le1/L\) the elementary sine inequality gives \(F_L(t)\ge cL\); hence uniformly over centers, an arc of length \(1/L\) has mass \(O(1/L+\eta)\). By covering, an arc of length \(u\) has mass \(O((1+Lu)(1/L+\eta))\). In particular the \(\lambda\)-mass of the symmetric difference of \(I\) and a translate \(I+h\) is bounded by the same expression with \(u=|h|\), up to a constant for two endpoints and the circle convention. This works also for intervals with atoms at endpoints.

Let \(d=\lfloor L/2\rfloor\), and normalize \(J=F_d^2/\int F_d^2\) using normalized Haar. This positive mean-one kernel has frequencies \(|k|\le L\) and first absolute moment \(O(1/L)\). Indeed \(F_d\le C\min(d,1/(d t^2))\) for \(0<|t|\le\pi\), while \(F_d\ge cd\) on \(|t|\le1/d\); integrating its square gives a lower normalization \(\gg d\), and integrating \(|t|\min(d^2,1/(d^2 t^4))\) gives an absolute constant. Thus \(|\lambda(I)-(\lambda*J)(I)|\le C(1/L+\eta)\) by the preceding symmetric-difference estimate. On the other hand \(|\widehat J(k)|\le1\) and the Fourier coefficient of the interval indicator is \(O(1/|k|)\) for \(k\ne0\), giving \(|(\lambda*J)(I)-|I|/(2\pi)|=O(\eta\log(2L))\). This proves (3). Apply (3) to \(\mu,\nu\) with \(\eta=O(N^{-b})\). For any proper contiguous block \(B=\{i,\ldots,i+h-1\}\) use the oriented half-open arc \([x_i,x_{i+h})\) cyclically: it contains exactly \(h\) roots and the corresponding \(h\) maxima, with none of the maxima on its boundary. Subtract the two arc estimates. Empty and full blocks are immediate.

**3. The scale cannot in general be improved from even an exactly vanishing prefix.** For any \(r\mid N\), \(r\ge2\), split the \(N\) desired positive curvature weights into \(r\) identical consecutive blocks of length \(d=N/r\), each with total \(1/r\). Concentrate mass \(1-\epsilon_N\) within each block at its first label *relative to that block*, distribute the remaining relative mass equally among the other \(d-1\) sites (take \(d>1\), \(\epsilon_N=e^{-N^2}\)). By the peak inverse theorem there is a unique simple spectrum up to rotation. Rotating the labels by \(d\) leaves the peak data unchanged, and hence is the same as rotating the phases by a common angle. Repeating \(r\) times traverses the positive ordered circle exactly once; the common step is \(2\pi/r\). Consequently all its normalized traces of orders \(1,\ldots,r-1\) vanish **exactly** and the unweighted macro limit is Haar when \(r\to\infty\) (Fourier criterion). Yet \(\max q_i=(1-\epsilon_N)/r\), and for every fixed \(0<\alpha\le\infty\), \(H_\alpha(q)=\log r+o(1)\); the within-block Rényi sum differs from one by a term tending to zero even for \(\alpha<1\), since \(d^{1-\alpha}\epsilon_N^\alpha\to0\). The Shannon case follows by the binary entropy identity plus \(\epsilon_N\log(d-1)\to0\).

On \(N=41^n\), take \(r=41^{\lceil\log_{41}(L+1)\rceil}\), a divisor of \(N\) for all sufficiently large \(n\), with \(L+1\le r<41(L+1)\) or equality at the lower end. This yields the claimed order-sharpness on the entire dimension tower. Along a subsequence one gets the leading constant: choose exponents \(n_j=\lceil 41^j/(C_0\log 41)\rceil-1\). Then \(L=\lfloor C_0 n_j\log 41\rfloor<41^j\), with \(41^j-L=O(1)\), so \(r=41^j\) for large \(j\). Thus the atom bound is attained asymptotically at scale \(1/(L+1)\), and entropy exceeds \(\log(L+1)\) by \(o(1)\). Since an arc concentrated tightly around that one peak has normalized length arbitrarily small at a fixed dimension, arc discrepancy is at least its atom in the limit of such arcs; the \(1/L\) order in (3) is also sharp for the curvature comparator. Likewise a singleton label block has \(q_i-1/N\) of that order. These are comparison spectra with a vanishing short trace prefix, *not* examples realizing other features of the actual generator or its exact nonzero low traces. The native microscopic limit and the native entropy beyond the stated lower bound remain open.
