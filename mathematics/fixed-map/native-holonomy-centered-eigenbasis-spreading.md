# Actual centered holonomy eigenbasis spreading, sharp inverse participation and exchange-kernel suppression

**Registry:** BGS-TRACE-1807. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Literal physical \(\tau=10^{-80}\) on \(N=41^n\), all fixed winding labels.** This strengthens the actual fixed-loop transfer-cap lemma TRACE1301 by centering the *operator* at its true principal mean. For every fixed tolerance, we prove a uniform off-diagonal cap outside a negligible exceptional set, and identify the exact limiting inverse participation ratio. We also obtain a coherent exchange-kernel estimate for distinct good output pairs. It is not a two-copy near-charge gap, and its tolerance is fixed before \(N\to\infty\).

In the actual Floquet eigenbasis \(e_i\) of \(U_0\) let \(W=W_l(0)\) be the true holonomy at a fixed \(l\in\mathbb Z^2\), with the consistent scalar calibration of TRACE1293. Its continuous principal character and mean are
\[
 a_l(x)=e(l\cdot h(x)),\qquad m_l=\int a_l\,dm_{\rm area}.
\]
For every fixed \(\eta>0\) and fixed integer \(p\ge1\), there exists a set \(\mathcal B_{N,l,\eta}\) of size \(O_{l,\eta,p}(N/(\log N)^p)\), independent of any tensor state, such that outside that set
\[
 |W_{ii}-m_l|^2\le\eta,\quad
 \max_{j\ne i}|W_{ij}|^2\le\eta,\quad
 \max_{j\ne i}|W_{ji}|^2\le\eta .                         \tag{1}
\]
In fact the max cap also holds for all entries of \(W-m_l I\) in each good row/column. Hence
\[
 \boxed{\quad \lim_{N\to\infty}{1\over N}
                      \sum_{i,j}|W_{ij}|^4=|m_l|^4 .\quad}    \tag{2}
\]
The mean's absolute value is independent of scalar calibration and (2) is invariant under it. A common bad set can be chosen for any fixed finite list of windings. One may not replace these assertions by an unproved polynomial-in-N or explicit shrinking-tolerance rate.

## 1. Centered spectral transfer measures

Set \(V=W-m_l I\), whose operator norm is at most 2. In the actual eigenbasis with \(U_0 e_a=\nu_a e_a\), define the positive finite column measure on the circle
\[
 \mu_{i,V}=\sum_a |V_{ai}|^2\delta_{\nu_a\overline{\nu_i}} .
\]
Its mass is at most 4. Every Fourier coefficient for integer k is the exact diagonal
\[
 \widehat\mu_{i,V}(k)=\langle e_i,V^*U_0^k V U_0^{-k}e_i\rangle .
\]
No eigenphase gap size is needed; even a repeated eigenvalue would only make an atom larger than a single entry.

For each fixed k the continuous principal symbol of this bounded operator is
\(\overline{a_l-m_l}\,(a_l-m_l)\circ F^{\pm k}\), with the consistent Egorov convention. More precisely, use the actual fixed-l principal-symbol theorem in TRACE1293:
for each fixed early truncation J, the true loop is within \(C_l\tau\lambda^{-J}+o_{J,l}(1)\) in operator norm of the smooth symbol \(a_{l,J}\), and these converge uniformly to \(a_l\). Thus at fixed k, the Weyl product and fixed-time Egorov give a smooth approximation to the displayed operator with norm error as small as desired, eventually. The corresponding limiting mean is
\[
 c_l(k)=\int\overline{a_l-m_l}\,(a_l-m_l)\circ F^{\pm k}\,dm_{\rm area}.
\]
For every fixed tolerance t>0 and every integer p≥1, the actual high logarithmic diagonal QE bound from TRACE1296, equation native-stationary-log-qe, then gives
\[
 {1\over N}\#\{i:|\widehat\mu_{i,V}(k)-c_l(k)|>t\}
                         =O_{l,k,t,p}((\log N)^{-p}).       \tag{3}
\]
To justify applying its fixed smooth observable result to a continuous symbol, fix one sufficiently accurate smooth approximant before the dimension limit so that its mean error and eventual operator norm error are each less than t/4. The QE theorem applies with a fixed tolerance to that one smooth observable. Separating its real and imaginary parts and a union of the two bad sets proves (3). No growing derivatives or running uniform estimate is needed. The same proof applies to \(V^*\), with its conjugate centered principal character. The actual physical area law is mixing under F, as established in TRACE1293 and the geometric Gibbs inputs used in TRACE1296. Thus \(c_l(k)\to0\) as \(|k|\to\infty\), because the principal observable now has **zero mean**.

For positive circle measures the height-one Fejér kernel
\[
 F_H(z)=\left|H^{-1}\sum_{a=0}^{H-1}z^a\right|^2
       ={1\over H}\sum_{|k|<H}(1-|k|/H)z^k
\]
is nonnegative and equals one at the identity. Each atom of \(\mu_{i,V}\) at \(\zeta\) is at most \(\int F_H(\bar\zeta z)\,d\mu_{i,V}(z)\), which in absolute value is no more than
\[
 {1\over H}\sum_{|k|<H}(1-|k|/H)|\widehat\mu_{i,V}(k)|.
\]
Choose H once, sufficiently large that \(H^{-1}\sum_{|k|<H}|c_l(k)|<\eta/2\), possible by the centered mixing limit. By (3), every coefficient up to that finite H differs from its limit by at most \(\eta/2\) except on a set of relative size \(O_{l,H,\eta,p}((\log N)^{-p})\). The Fejér coefficients are nonnegative and sum to one, so for each good column every single entry of \(V\) has squared modulus at most \(\eta\), simultaneously for all row indices. Apply the same argument to \(V^*\) for good rows and take the union. As \(V_{ij}=W_{ij}\) for \(i\ne j\) and \(V_{ii}=W_{ii}-m_l\), this proves (1).

This is a centered refinement of TRACE1301: its uncentered measure has an atom contribution \(|m_l|^2\) in the limiting classical spectral measure and consequently a \(|m_l|^2+\eta\) cap on every entry. Subtracting the principal mean eliminates that residual for all off-diagonal entries of a given fixed winding, even when \(m_l\ne0\).

## 2. Exact limiting inverse participation ratio

For good rows,
\[
 \sum_{j\ne i}|W_{ij}|^4\le
 \max_{j\ne i}|W_{ij}|^2\sum_{j\ne i}|W_{ij}|^2\le\eta
\]
because W is unitary. Each exceptional row contributes at most one. Hence the normalized sum over all off-diagonal entries has limsup at most \(\eta\), and tends to zero by first taking \(N\to\infty\) and then \(\eta\downarrow0\). On good rows (1) gives convergence of \(W_{ii}\) to \(m_l\) to arbitrarily small fixed tolerance, with \(|W_{ii}|\le1\) and \(|m_l|\le1\). This boundedness and the negligible exceptional fraction imply that the normalized diagonal fourth-power sum tends to \(|m_l|^4\). Adding proves (2). In particular for the primitive \(l=e_1\) or any fixed nonzero winding, the actual limiting IPR is strictly less than one (the conjugacy pushforward has full support, hence a nonconstant unit character has mean modulus less than one). For a fixed primitive label the near-identity estimate gives \(|m_l|\le C_l\tau\) by comparison to the mean-zero bare character, so the limiting normalized IPR is \(O_l(\tau^4)\). Given any prescribed tolerance, some fixed nonzero l can make \(|m_l|\) arbitrarily small: the measure \(h_*m\) is nonatomic because h is a homeomorphism, and the elementary Wiener square-average identity (proved in TRACE1301 by bounded products of normalized Dirichlet kernels and dominated convergence off the measure-zero diagonal) gives arbitrarily small Fourier means. No primitivity or density for all windings is needed.

An immediate actual graph consequence for \(P=(|W_{ai}|^2)\) is
\[
 \sum_{a\ne b}(P^TP)_{ab}
 =N-\sum_{a,i}|W_{ai}|^4
 =N(1-|m_l|^4+o(1)),
\]
and the same for \(PP^T\). This supplies a uniform positive total off-diagonal rate for each fixed \(l\ne0\). It is only a total mass statement, not by itself a spectral graph gap.

## 3. Distinct-pair coherent exchange kernel

For a fixed unitary W (not an independent-gate assumption) define its exchange kernel on ordinary ordered pair arrays:
\[
 K_{ab,ij}=W_{ai}\overline W_{bi}\,
                     \overline W_{aj}W_{bj}.
\]
It is the cross term accompanying direct products in squared collective symmetric/antisymmetric two-particle matrix entries. For each row pair \(a,b\), put \(w_{ab}(i)=W_{ai}\overline W_{bi}\). Exact unitary column orthogonality gives a Parseval frame:
\[
 \sum_{a,b}w_{ab}w_{ab}^*=I,\qquad
 \|w_{ab}\|^2=\sum_i |W_{ai}|^2|W_{bi}|^2 .
\]
If K is restricted to any output set of pairs \(\mathcal A\), for arbitrary complex matrix f and the ordinary squared \(\ell^2\) sum over ordered entries,
\[
 \begin{split}
 \sum_{(a,b)\in\mathcal A}|(Kf)_{ab}|^2
 &=\sum_{\mathcal A}|\langle\overline w_{ab},f\overline w_{ab}\rangle|^2\\
 &\le\max_{\mathcal A}\|w_{ab}\|^2
            \sum_{a,b}\|f\overline w_{ab}\|^2
 =\max_{\mathcal A}\|w_{ab}\|^2\|f\|_{\rm HS}^2 .
 \end{split}                                                     \tag{4}
\]
Thus there is no \(N\) factor in this norm bound. For actual W and good distinct rows a,b with \(a\ne b\), the off-diagonal cap of (1) gives
\[
 \|w_{ab}\|^2
 \le |W_{aa}|^2 |W_{ba}|^2
       +\sum_{i\ne a}|W_{ai}|^2|W_{bi}|^2
 \le2\eta .
\]
Therefore the exchange kernel restricted to distinct good output pairs has norm at most \(\sqrt{2\eta}\), even for a fixed winding with \(m_l\ne0\). A further orthogonal input restriction can only decrease this norm. For actual coherent states with nearly uniform one-factor marginals, bad eigenlabels can be discarded by the corresponding small-rank marginal bound; neither this nor (4) discards same-sign repeated output pairs in arbitrary near-charge clusters. In addition, the fixed-tolerance bound does not imply an error \(o((\log N)^{-2})\) when the tolerance is allowed to shrink. This supplementary estimate is not a quantitative comparison of the full coherent two-copy near-charge operator with a product of transition probabilities.

## 4. Boundaries

The proof uses the earlier true fixed-loop principal character theorem TRACE1293, the actual high fixed logarithmic QE estimate TRACE1296 and the uncentered transfer cap plus Wiener identity TRACE1301, which are credited explicitly. The improvements are centering the operator to remove the diagonal-mean floor, the exact limiting IPR, and the coherent frame estimate on distinct good exchange rows. No uniformity in growing winding radius, uniform finite-clock dephasing of charges, joint higher-copy spectral gap or pinned BGS law follows.
