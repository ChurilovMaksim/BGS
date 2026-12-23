# Shallow resonance angles are not controlled by exact native short scalar prefixes

**BGS-TRACE-1065.**

This is a precise limitation of the weak-rail Schur/characteristic-polynomial route, not a result about the actual fixed map's spectrum. It matches **both** exact native scalar short prefixes (unmarked and one rail), including the exact rank-one total radial depth, has simple closed spectrum and a cyclic probe, while exterior microscopic angular multiplicities are polynomially large. It does not match all native matrix entries or Weyl histories.

Take \(N=41^n\), \(L=41^{\lfloor n/2\rfloor}\), \(M=N/L\), and \(H\le \log N/(12\log200)\). Given any target positive-frequency prefixes
\[
 q^*_m=\operatorname{tr}_N W^m,\qquad c_m=\langle e,W^m e\rangle,\qquad
 1\le m\le H ,
\]
from the cut or uncut native short theorem, we use only \(\sum_m(|q_m^*|+|c_m|)\ll N^{-5/12}\) (a harmless polynomial logarithm factor would suffice). At a cut rail \(|c_1|=N^{-1/2}\). Choose distinct real \(\delta_s\), \(1\le s\le M\), with \(|\delta_s|\le\delta=e^{-4N^3}\), and \(\ell_m=M^{-1}\sum_s e^{im\delta_s}\). The comparator has distinct eigenvalues
\[
 \lambda_{j,s}=\exp(i[x_j+t(x_j)+\delta_s]),\qquad x_j=2\pi j/L,\quad
 t(x)=2\Re\sum_{m=1}^H a_m e^{-imx}.
\]
It first matches the exact unweighted prefix. The map
\[
 F_m(a)={1\over im L}\sum_{j=0}^{L-1}e^{im(x_j+t(x_j))}=a_m+\mathcal R_m(a)
\]
has the displayed linear part by \(L>2H\); Taylor's theorem gives \(|\mathcal R_m|\le 2m\|a\|_1^2\) and
\[
 \|\mathcal R(a)-\mathcal R(b)\|_1
 \le C H^2(\|a\|_1+\|b\|_1)\|a-b\|_1 .
\]
Thus the equation \(F_m(a)=q_m^*/(im\ell_m)\) is a contraction fixed point on the ball of radius \(2\sum_m|q_m^*/(m\ell_m)|\), for large N. (If this radius is zero take \(a=0\).) It gives \(\frac1N\sum_{j,s}\lambda_{j,s}^m=q_m^*\) exactly. Since \(\|t'\|_\infty\le 2H\|a\|_1=o(1)\), the undeformed grid order is preserved and the moved center phases \(\zeta_j=e^{i(x_j+t(x_j))}\) have pairwise chord separation \(\gtrsim 1/L\).

Next let \(q_m=N^{-1}\sum \lambda^m\) also up to \(|m|\le2H\); all nonzero such \(q_m\) are \(O(H(\|t\|_\infty+\delta))\) by comparison to the exact \(L\)-grid. For \(m,j\in[-H,H]\) the Gram \(G_{m,j}=q_{m-j}\) satisfies \(\|G-I\|_{\ell^1\to\ell^1}=o(1)\). Solve \(Gb=c\), where \(c_0=1,c_{-m}=\overline{c_m}\), and put
\[
 w_{j,s}={1\over N}\sum_{h=-H}^H b_h\lambda_{j,s}^{-h}.
\]
Invariance under reflected conjugation gives \(b_{-h}=\overline b_h\); the bound \(\|b-\delta_0\|_1=o(1)\) gives real \(w_{j,s}\ge1/(2N)\). These weights have mass one and exactly the required \(\sum_{j,s}w_{j,s}\lambda_{j,s}^m=c_m\). Realize them as spectral weights of a chosen unit vector \(e_*\) for the diagonal unitary \(W_*\); changing basis makes \(e_*\) any specified position vector. The strict phase distinctness and strictly positive weights imply cyclicity. Hence \(A_*=P_{e_*^\perp}W_*|_{e_*^\perp}\) has all eigenvalues strictly inside the disk: equality of norms for a hypothetical unimodular eigenvector would make it a \(W_*\)-eigenvector orthogonal to \(e_*\). Jacobi's complementary-minor identity gives \(|\det A_*|=|c_1|\), so at a cut-rail target the exact radial depth sum is \(\frac12\log N\).

There are nevertheless at least \(M-1\) exterior eigenvalues in a disc of radius \(e^{-N^2}\) about **each** \(\zeta_j\). To see this without any nonnormal eigenvalue stability assumption, the rank-one determinant identity writes the monic compression polynomial as
\[
 p_{A_*}(z)=\sum_{j,s} w_{j,s}\prod_{(j',s')\ne(j,s)}(z-\lambda_{j',s'}).
\]
Collapse the splittings to zero while retaining the same weights in this formula. The resulting polynomial factors
\[
 p_0(z)=\prod_j(z-\zeta_j)^{M-1}p_B(z),\qquad
 p_B(z)=\sum_j W_j\prod_{i\ne j}(z-\zeta_i),\quad W_j=\sum_s w_{j,s}.
\]
At \(z=\zeta_j\), \(|p_B|\ge (2L)^{-1}(c/L)^{L-1}\) for a fixed \(c>0\). Its derivative is bounded by \(L3^L\) on \(|z|\le2\); hence on the entire indicated disc \(|p_B|\) is at least half the center lower bound. On its boundary the remaining factors of \(p_0\) give \(|p_0|\ge e^{-2N^3}\) for all large N. Product telescoping bounds \(|p_{A_*}-p_0|\le N3^N e^{-4N^3}\) there. Rouché gives exactly \(M-1\) eigenvalues in the disc, with none on the circle above. They are thus exponentially shallow and concentrated within angular width \(o(1/N)\), despite exact native short scalar invariants.

In particular the positive open Poisson-square energy grows at least \(c N/L\): on each of the \(L\) disjoint angle windows of radius \(c'/N\), each of the \(M-1\) shallow poles contributes a fixed positive number to the density normalized by \(N\) at any fixed microscopic radius \(e^{-a/N}\). The high physical band itself also contains \(\asymp N/L\) clocks with \(|q_m|\) large in the special case \(q^*_m=0\) and thus \(t=0\); no high-band claim for arbitrary matched prefixes is needed or made. The demonstrated unbounded positive angular square rejects deriving actual microscopic A2/UI from the exact short unmarked and rail scalar data, cyclicity, total log depth, and all-order rank-one spectral shift alone. No claim follows about original \(W\) without a genuinely long native angular constraint.
