# Universal weak-aperture matrix return Fourier law from relative quantum equidistribution

**Statement and scope.** Let $U_N$ be any unitary, $0\le C_N\le I$ a positive contraction, $r_N=\operatorname{Tr}C_N\to\infty$, $a_N=r_N/N$. Suppose there are integers $T=T_N\ge1$ such that
\[
 \sigma_N=a_N^{-1}\left\|T^{-1}\sum_{j=1}^T U_N^{-j}C_NU_N^j-a_NI\right\|_{2,N}\to0,
 \qquad \frac{NT}{r_N^2}\to0.\tag{1}
\]
Here $\|X\|_{2,N}^2=N^{-1}\operatorname{Tr}X^*X$. These are actual native hypotheses for the hard orthogonal moving aperture (caf44741) and the smooth soft positive aperture (a632c443 and its relative QE inputs). No spectral spacing, open gap, individual eigenvector condition or independence is assumed. Fix $s>0$. Put $D=e^{-sC_N/r_N}$ (alternatively $D=I-(1-e^{-s/r_N})C_N$), $K=DU_N$, $B=(I-D^2)^{1/2}$. The analytic matrix return function
\[
 W(z)=D-zBU_N(I-zK)^{-1}B
      =D+\sum_{m\ge1}W_m z^m
\tag{2}
\]
is Schur on the disk. Its positive matrix Fourier masses satisfy
\[
 \boxed{\quad \frac1{2s}\sum_{m\ge1}\|W_m\|_{HS}^2\delta_{m/N}
       \ \Rightarrow\ 2s e^{-2sx}\mathbf1_{x>0}\,dx.\quad}\tag{3}
\]
For a hard projection $C_N=P_N$, restrict to the aperture and erase the constant identity on its orthogonal complement: (2) is exactly the matrix Möbius transform $(uI-V(z))(I-uV(z))^{-1}$, $u=e^{-s/r}$, of the true induced unitary return $V$. For any fixed $d>0$, $R=e^{-d/(2N)}$,
\[
 \boxed{\quad \int\operatorname{Tr}\bigl(I-W(Re^{i\theta})^*W(Re^{i\theta})\bigr)\,\frac{d\theta}{2\pi}
     \longrightarrow \frac{2sd}{d+2s}.\quad}\tag{4}
\]
Both variants have the SAME complete matrix Fourier law, not merely a diagonal matching or clock strip. Nevertheless this does not evaluate the scalar determinant $|\det W|^2$, the native one-sided Laplace pin or Sine₂. The gap is genuine (see §4).

## 1. Weak aperture kills all noncommuting first-order survival error in normalized HS

Write $\epsilon=s/r$. The interaction product for $K^T$, after removing $U^T$ on the left, is the chronologically ordered product of $U^{-j}DU^j$, $1\le j\le T$. With either choice of $D$,
\[
 U^{-j}DU^j=I-\epsilon U^{-j}CU^j+O_{op}(\epsilon^2).
\]
Since $T/r\le NT/r^2\to0$ (using $r\le N$), expand the exact finite product to first order with operator remainder $O_s(T^2/r^2)$; bound all terms of degree at least 2 by the binomial exponential series. By (1) and the scalar expansion,
\[
 \|K^T-e^{-sT/N}U^T\|_{2,N}
 \le \frac{sT}N\sigma_N+C_s T^2/r^2.
\]
Both factors on the left are contractions. For $m=bT+t$, $0\le t<T$, telescope $b$ complete blocks (using unitary invariance of the HS norm or the contraction ideal inequality); the final incomplete interval costs $O_s(T/r+T/N)$. Thus for every fixed $M$, uniformly $0\le m\le MN$,
\[
 \|K^m-e^{-sm/N}U^m\|_{2,N}
 \le C_{s,M}(\sigma_N+NT/r^2+T/r)=o(1).
\tag{5}
\]
Consequently $\|K^m\|_{HS}^2/N=e^{-2sm/N}+o(1)$ uniformly on every compact scaled clock interval. This is an actual nonnormal survival law, valid through all Heisenberg clocks of fixed scaled length. It is not a trace-power estimate: direct conversion to scalar trace costs $N$.

## 2. Exact matrix colligation/defect identity

The finite block matrix on the doubled Hilbert space
\[
 \mathcal U=\begin{pmatrix}DU & B\\ -BU&D\end{pmatrix}
\]
is unitary since $D,B$ commute, $D^2+B^2=I$. Its ordinary transfer function is exactly (2). For $|z|<1$, apply the unitary norm identity to the vector $(z(I-zK)^{-1}Bv,v)$: its first output is $(I-zK)^{-1}Bv$ and its second output is $W(z)v$. Hence
\[
 I-W(z)^*W(z)=(1-|z|^2)B(I-\bar zK^*)^{-1}(I-zK)^{-1}B\succeq0.
\tag{6}
\]
This establishes boundedness without assuming that boundary dark states have been removed. On almost every boundary point the rational transfer is unitary (possible resolvent singularities only at finitely many angles, removable as bounded analytic matrix entries). Parseval then gives
\[
 \sum_{m\ge1}\|W_m\|_{HS}^2=\operatorname{Tr}(I-D^2)=2s+O_s(r^{-1}),\tag{7}
\]
because (\operatorname{Tr}C^2\le r\) in either variant. Integrate (6) on $|z|=R<1$; the absolutely convergent resolvent series and $B^2=I-KK^*$ give the exact identity, with unnormalized HS norms,
\[
 \begin{split}
 \int\operatorname{Tr}(I-W^*W)
  &=(1-R^2)\sum_{m\ge0}R^{2m}\|K^mB\|_{HS}^2\\
  &=(1-R^2)\sum_{m\ge0}R^{2m}(\|K^m\|_{HS}^2-\|K^{m+1}\|_{HS}^2)\\
  &=(1-R^2)\left[N-(1-R^2)\sum_{m\ge1}R^{2(m-1)}\|K^m\|_{HS}^2\right].
 \end{split}\tag{8}
\]
No hidden commuting product or scalar trace estimate is used in the loss telescope.

For the hard projection case, $D=Q+uP$ and $B=\sqrt{1-u^2}P$. The complementary block of $W$ is identity; on $P$, $V=zPU(I-zQU)^{-1}P$ is the true unweighted physical return. The resolvent update for $K=QU+uPU$ implies $zPU(I-zK)^{-1}P=V(I-uV)^{-1}$. Thus (2) on $P$ equals $uI-(1-u^2)V(I-uV)^{-1}=(uI-V)(I-uV)^{-1}$, exactly.

## 3. Complete matrix Fourier Laplace limit

For $R=e^{-d/(2N)}$ and fixed $d>0$, (5) plus the trivial $\|K^m\|_{HS}^2\le N$ gives the Riemann limit
\[
 \frac1{N^2}\sum_{m\ge1}R^{2(m-1)}\|K^m\|_{HS}^2
       \longrightarrow\int_0^\infty e^{-(d+2s)x}\,dx=(d+2s)^{-1}.
\]
Indeed truncate at $m\le MN$, use the compact uniform estimate (5), and control the remaining tail by the geometric series $O_d(e^{-dM})$. Insert into (8) and use $N(1-R^2)\to d$; this gives exactly (4). On the other hand Parseval at radius $R$ and (7) identify the left side of (4) with
\[
 \sum_{m\ge1}(1-e^{-dm/N})\|W_m\|_{HS}^2.
\]
Therefore the Laplace transform of the finite positive measures in (3) tends to $2s/(2s+d)$, and their masses tend to 1. The usual uniqueness/continuity theorem for Laplace transforms of probability on $[0,\infty)$ yields (3); equivalently tightness follows from $1-e^{-dL}$ bounds with $d\downarrow0$, and uniqueness from polynomial approximation in the variable $e^{-x}$. Formula (5)–(8) also apply for every fixed finite list of $s$ separately; The hard mixed-strength matrix cross-Gram is proved separately in §5.

## 4. Scalar determinant upper pin remains genuinely different

Write $E(z)=I-W(z)^*W(z)\succeq0$. Then $E\le I$ and
\[
 |\det W(z)|^2=\det(I-E(z)).
\]
Its elementary determinant inequalities give $1-\operatorname{Tr}E\le\det(I-E)\le e^{-\operatorname{Tr}E}$; integrating the latter does NOT turn an evaluation of the expected trace into an upper bound because the exponential is convex. This is exactly where signed/common-origin local information remains.

In particular the prior simple clustered cycle comparator 15ce878c has $T=b$, $\sigma=0$, $NT/r^2\to0$, nilpotent hard open operator and arbitrary prescribed delay law, even exact disjoint return channels. Thus (3)–(4) hold for it. Yet its original weak common-origin law is empty, the exact hard damped scalar Blaschke transfer (823f3433, 4cfec81f) is valid there as well (relative QE exact), and its scalar interior ratio converges to 1 for every $s,d>0$. The unit-density Sine₂ scalar pin is strictly less than 1. Equivalently in that example positive trace defect mass persists in mean while being carried by rare origins, so even exact matrix Fourier limiting laws do not force the determinant upper pin.

The finite transfer function/positive colligation identities are classical elementary linear algebra (no novelty asserted there); the new consequence is the actual full scaled matrix return Fourier exponential law, hard mixed-strength cross-Gram, and trace-norm defect operator transfer from just the audited relative QE and $NT/r^2\to0$, simultaneously for hard and weak soft damping. Contrast this to (scalar) secular Blaschke probability, which remains open. No external input beyond standard Laplace uniqueness and the already established actual native aperture hypotheses is needed.

## 5. Genuine signed mixed-strength matrix Fourier cross-Gram (hard aperture)

For the hard projector \(P\), write \(u_s=e^{-s/r}\), \(K_s=(Q+u_sP)U\), \(W_{s,m}=-(1-u_s^2)PUK_s^{m-1}P\) for \(m\ge1\). For any two fixed strengths \(s,t>0\), define
\[
 X_m=\operatorname{Tr}K_s^m(K_t^*)^m,\quad c=1-u_su_t,\quad
 A=\frac{(1-u_s^2)(1-u_t^2)}{c^2}.
\]
The cross measure \(\sum_{m\ge1}\operatorname{Tr}(W_{s,m}W_{t,m}^*)\delta_{m/N}\) can be complex. Nevertheless TWO exact loss identities turn it into the second difference of a single survival cross-correlation. Indeed \(I-K_sK_t^*=cP\) gives
\[
 X_m-X_{m+1}=c L_m,\quad L_m=\operatorname{Tr}(K_s^mP(K_t^*)^m).
\]
Since \(I-K_t^*K_s=cU^*PU\), cycling the trace yields
\[
 L_m-L_{m+1}=c\operatorname{Tr}(PUK_s^mP(K_t^*)^mU^*P).
\]
Consequently for \(m\ge1\),
\[
 \operatorname{Tr}(W_{s,m}W_{t,m}^*)
       =A(X_{m-1}-2X_m+X_{m+1}).\tag{9}
\]
Identity (5) for both strengths and normalized HS Cauchy--Schwarz give \(X_m/N=e^{-(s+t)m/N}+o(1)\) uniformly on bounded scaled clock intervals. Also \(X_0=N\), \(X_1=N-cr\) exactly. For \(q=e^{-d/N}\), \(d>0\), summing (9) exactly gives
\[
 \sum_{m\ge1}q^m\operatorname{Tr}(W_{s,m}W_{t,m}^*)=
 A\big[qN-X_1+(q-2+q^{-1})\sum_{m\ge1}q^mX_m\big].
\]
The bracket tends to \((s+t)-d+d^2/(d+s+t)=(s+t)^2/(d+s+t)\) by the same Riemann/tail argument as §3. Since \(A\to4st/(s+t)^2\), the limit is \(4st/(d+s+t)\). By Cauchy--Schwarz the total variations on any Borel set are bounded by the geometric mean of the corresponding positive diagonal masses in (3); in particular they are tight and uniformly bounded. Laplace uniqueness for finite signed/complex measures therefore proves the actual **signed matrix** convergence
\[
 \boxed{\quad \sum_{m\ge1}\operatorname{Tr}(W_{s,m}W_{t,m}^*)\delta_{m/N}
       \Rightarrow 4st e^{-(s+t)x}\mathbf1_{x>0}\,dx.\quad}\tag{10}
\]
This is a full common-origin matrix cross-Gram, not a scalar trace cross-Gram, and does not assert independence of return channels.

## 6. Strong actual defect operator transfer: microscopic trace-norm equivalence to the original normal spectrum

For either positive soft or hard \(D\) above, again \(q=|z|^2=e^{-d/N}\), \(G=(I-zK)^{-1}\). The defect \(E=I-W^*W\) has exactly the same nonzero eigenvalues with multiplicity as the following positive operator on the original Hilbert space:
\[
 H=(1-q)G(I-KK^*)G^*.
\]
Indeed (6) is the Gram matrix of \(\sqrt{1-q}GB\), and \(H\) is its opposite Gram. In particular \(0\le H\le I\).

Define the normal comparison **of the original, unchanged spectrum** by \(K_0=e^{-s/N}U\), \(G_0=(I-zK_0)^{-1}\), \(H_0=(1-q)G_0(I-K_0K_0^*)G_0^*\). These are not a Haar comparator. Exact algebra gives
\[
 H=\frac{1-q}{q}\left[G+G^*-I-(1-q)GG^*\right].\tag{11}
\]
In fact \(G(I-qKK^*)G^*=G+G^*-I\) by multiplying out the two resolvents; \(I-KK^*=q^{-1}(I-qKK^*)-(1-q)q^{-1}I\). Same identity for \(H_0\).

By (5), ordinary Parseval, and the geometric tail from \(\|K^m-K_0^m\|_{HS}\le2\sqrt N\),
\[
 \int\|(1-q)(G-G_0)\|_{HS}^2
  =(1-q)^2\sum_{m\ge0}q^m\|K^m-K_0^m\|_{HS}^2=o(1).\tag{12}
\]
For \(m\le MN\) use uniform \(o(N)\) per squared norm, giving \(o(1)\); the remaining sum costs \(O_d(e^{-dM})\), then \(M\to\infty\). Since both resolvent contractions satisfy \((1-q)\|G\|_{op},(1-q)\|G_0\|_{op}\le 1+\sqrt q\le2\), the product ideal inequality in (11) gives
\[
 \int\|H-H_0\|_{HS}^2=o(1).\tag{13}
\]

This can be upgraded without a dimension loss. Under a common uniform angular origin, the eigenvalues of \(H_0\) are the exact nonnegative scalar functions
\[
 h_N(y)=
 \frac{(1-e^{-d/N})(1-e^{-2s/N})}
 {|1-e^{-(s+d/2)/N}e^{2\pi i y/N}|^2},\qquad
 |y|\le N/2.
\]
They converge locally uniformly to \(h(y)=2sd/((s+d/2)^2+4\pi^2y^2)\); they are bounded by \(C_{s,d}/(1+y^2)\) uniformly. Exact common-origin intensity implies
\[
 \int\operatorname{Tr}H_0\to\int_{\mathbb R}h(y)dy=\frac{2sd}{d+2s},
 \quad
 \lim_{\eta\downarrow0}\limsup_N\int\operatorname{Tr}(H_0\,1_{H_0<\eta})=0.
\tag{14}
\]
For the latter first truncate outside \([-L,L]\) using the stated integrable tail, then bound the low eigenvalues on that interval by \(\eta\) times its expected point count \(2L\). The actual mean trace \(\int\operatorname{Tr}H\) has the SAME limit from (4). Here and below all angular integrals are probability normalized.

Let \(P_\eta=1_{H_0\ge\eta}\) and \(Q_\eta=I-P_\eta\), depending on the common origin. Its expected rank is bounded by \(\eta^{-1}\int\operatorname{Tr}H_0=O_{s,d}(\eta^{-1})\) for each fixed \(\eta>0\). Thus by (13) and trace-norm/HS rank inequality,
\[
 \int\|P_\eta(H-H_0)P_\eta\|_1
 \le\big(\int\operatorname{rank}P_\eta\big)^{1/2}
      \big(\int\|H-H_0\|_{HS}^2\big)^{1/2}=o(1).
\]
Positivity and equality of the total mean trace limits show
\(\int\operatorname{Tr}Q_\eta H Q_\eta=\int\operatorname{Tr}Q_\eta H_0 Q_\eta+o(1)\).
Both complement trace masses are therefore arbitrarily small in the iterated limit of (14). Also \(P_\eta H_0 Q_\eta=0\) and the true positive Gram factorization yields
\[
 \int\|P_\eta H Q_\eta\|_1
 \le \big(\int\operatorname{Tr}P_\eta H P_\eta\big)^{1/2}
      \big(\int\operatorname{Tr}Q_\eta H Q_\eta\big)^{1/2}.
\]
The first factor stays bounded by (4). The triangle inequality on all four blocks proves the dimension-free actual operator transfer
\[
 \boxed{\qquad \int\|H-H_0\|_1\ \longrightarrow0.\qquad}\tag{15}
\]
This uses only (1), not the stronger relative eigenvector-local Gram hypothesis, eigenvalue matching, microscopic spacing, UI of counts, or an asymptotic determinant bound.

For each fixed integer \(k\ge1\), telescope \(H^k-H_0^k\) using both contraction bounds to obtain
\[
 \int|\operatorname{Tr}E^k-\operatorname{Tr}H_0^k|
       \le k\int\|H-H_0\|_1=o(1),\qquad
 \int\operatorname{Tr}E^k\to\int_{\mathbb R}h(y)^kdy.
\tag{16}
\]
For example the complete second defect moment is \(s^2d^2/(s+d/2)^3\), by \(\int (A^2+4\pi^2 y^2)^{-2}dy=1/(4A^3)\). More generally (15) allows fixed products of several defect operators \(H_{s_j,d_j}\) at common-origin shifted microscopic centers, and proves convergence of their **single trace** difference from the corresponding product of commuting normal operators, by a bounded operator trace-norm telescope. These expectations reduce to the one-point intensity and scalar kernel integrals, not products of traces.

Finally the determinant is dimension-free trace-norm Lipschitz on positive contractions. Along the positive-contraction segment from \(I-H_0\) to \(I-H\) every adjugate has operator norm at most one by its eigenvalue product formula, also at singular points by continuity. Integrate the derivative of the finite determinant to get \(|\det(I-H)-\det(I-H_0)|\le\|H-H_0\|_1\). Thus
\[
 \int\big||\det W(z)|^2-\det(I-H_0(z))\big|=o(1).\tag{17}
\]
Here \(\det(I-H_0(z))\) is exactly the original ordinary unitary Blaschke interior-radial test with width \(s\) and Fourier-degree Laplace parameter \(d\), by the elementary scalar colligation formula with \(D=e^{-s/N}I\). Formula (17) holds even at \(d=2s\). It also transfers any fixed product of such bounded scalar tests at common-origin microscopic shifts, by the elementary product telescope. This provides a direct alternative to hard/soft spectral matching for this bounded positive test.

The **central limitation** persists: although (16) evaluates the mean single-trace power of every order, factorial determinant terms include products of traces, whose expected limits are local point correlations. No uniform integrability of those products follows from (15); even the empty-cluster comparator §4 satisfies (15)–(16). Evaluating a scalar upper Laplace pin or the marked Ward residual still requires genuine signed native local information.
