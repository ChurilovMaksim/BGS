# Closed Frobenius update and actual early high-band survival under all openings
**BGS-TRACE-1078.**
for the literal original \(U_N=e^{iN10^{-80}A_N}M_N\). The algebra applies to any unitary; the strict high-band lower bounds use actual early Cayley cages (TRACE-807). These bounds hold simultaneously for **every** rank-one aperture, hence also for the coherent all-position aperture average, and for rank two at \(n=31\). We do not obtain an asymptotic upper bound.
## 1. Exact all-coordinate Schur Frobenius update
Write \(G=(I-zW)^{-1}\), \(z=\rho e^{i\theta}\), \(0<\rho<1\). For any unit coordinate vector \(e_x\) let \(Q_x=I-e_xe_x^*, A_x=Q_xWQ_x|_{Q_x}\). Define
\[
  g_x=G_{xx},\quad u_x=(G^*G)_{xx},\quad \xi_x=(GG^*G)_{xx},\quad
  R_x=(I-zA_x)^{-1}.
\]
Since \(W\) is unitary, \(G\) is normal and \(\Re g_x>1/2\). The complementary inverse is \(R_x=G_{QQ}-G_{Qx}G_{xQ}/g_x\). If its off-diagonal row/column blocks are \(b,c\), then \(\|b\|^2=\|c\|^2=u_x-|g_x|^2\) by normality and
\(bG_{QQ}^*c=\xi_x-2g_xu_x+g_x|g_x|^2\). Exact expansion yields
\[
 \boxed{\quad \|R_x\|_{\rm HS}^2=\|G\|_{\rm HS}^2+
   \frac{u_x^2}{|g_x|^2}-2\Re\frac{\xi_x}{g_x}.\quad}
\]
Thus averaging over positions does not discard the common full closed Frobenius term. Closed Ward and \(G^2-G=zG'\) give
\((1-\rho^2)u_x=2\Re g_x-1\) and \((1-\rho^2)\xi_x=z g'_x+u_x\). For the bulk density \(b_x=(1-\rho^2)\|R_x\|_{\rm HS}^2/N\) and closed Poisson density \(\nu_W=(1-\rho^2)\|G\|_{\rm HS}^2/N\),
\[
 \nu_W-b_x=\frac2N\Re(z(\log g_x)'(z))
               +\frac{u_x}{N|g_x|^2}.
\]
The last summand is \(j_x+1/N\) with the positive boundary-flux \(j_x\) from the bulk Ward note. The signed derivative need not be positive even **after averaging all positions**. For the two-dimensional unitary \(W\) with diagonal \(1/2\) and both offdiagonals \(i\sqrt3/2\), each \(A_x=1/2\). At \(z=9/10\), \(\|R_x\|_{\rm HS}^2=400/121>200/91=\|G\|_{\rm HS}^2\); at \(z=-9/10\) the inequality reverses. This is only an obstruction to a universal signed improvement, not evidence about the literal map. The full fixed-rank closed-to-bulk \(O_a(1)\) bound remains valid for \(\rho=e^{-a/N}\).
## 2. Actual finite survival under every orthogonal opening
Set \(N=41^n,T=5N/41\), \(W=U_N\), and \(\omega=M_N^T\) as its scalar phase. For an orthogonal rank-\(r\) opening \(P\), write \(A=QWQ|_Q,C=PWQ\), with no change made to \(W\). Let \(\mu_A\) be the positive harmonic angular eigenvalue measure of \(A\), normalized by original \(N\) and of mass \(1-r/N\). A boundary eigenvalue contributes an atom, an interior eigenvalue contributes its angular Poisson kernel. The previously proved rank-\(r\) Schur argument bound gives on any arc \(I\) of angular length \(|I|\)
\[
 \mu_A(I)\ge \mu_W(I)-\frac{r}{N}\left(1+\frac{|I|}{2\pi}\right).
\]
Its exact origin is \(\det(I-zW)=\det(I-zA)\det(I-\mathscr F(z))\) and \(|\Im[-\log\det(I-\mathscr F)]|\le\pi r/2\); integrate the derivative at Abel radius tending to one. Endpoint atoms can be handled by monotone approximation.
TRACE-807 supplies a union \(\mathcal G\) of at most \(T\) disjoint *good* bare-centered angle cages, each of halfwidth \(2\pi\varepsilon/T\), containing at least \(1-L\) of actual closed mass. Here
\[
 (n,\varepsilon,L)\in
 \{(31,1/1600,\ 3\cdot10^{-5}\cdot249\cdot5/41),
       (32,1/200,\ .122)\},
\]
with each printed \(L\) a strict upper bound. The two good barriers retain the entire corresponding initial multiplicity in the actual endpoint, not just an average over homotopies. On these cages, for every \(k=11,\ldots,14\), the demodulated cosine is at least
\(h=1-\tfrac12(88\varepsilon)^2\) by \(\pi<22/7\). The combined good length divided by \(2\pi\) is at most \(2\varepsilon\), so
\[
 \mu_A(\mathcal G)\ge 1-L-\frac{r(T+2\varepsilon)}N .
\]
The outside cosine is at least \(-1\), and the \(m\)-th positive moment of \(\mu_A\) is \(\operatorname{tr}_N A^m\), with algebraic eigenvalues and the closed denominator. It follows that
\[
 \boxed{\quad
   \Re\big(\bar\omega^k\operatorname{tr}_N A^{kT}\big)>
   d_{n,r}:=(1+h)\left(1-L-\frac{r(T+2\varepsilon)}N\right)-1+\frac rN .
 \quad}
\]
This holds for every aperture, since no probe weight/eigenvector match was assumed. In particular it holds for a coherent mean of the rare trace coefficients over any position or subspace aperture ensemble. No phase ensemble is applied to the physical \(W\) itself.
The four canonical weights are \((3600,19600,11664,784)/1681\) of sum \(35648/1681\), so the actual exterior statistic \(\sum_m w(m/N)|\operatorname{tr}_N A^m|^2\) and its coherent aperture-mean counterpart both obey the strict lower bounds from \((35648/1681)d_{n,r}^2\) whenever \(d_{n,r}>0\).
## 3. Actual long survival covariance has the same early positivity
For \(\rho=e^{-a/N}\), let the ordinary bulk survival matrix
\[
 K_\rho=(1-\rho^2)\sum_{j\ge0}\rho^{2j}A^{*j}A^j,\qquad
 I-K_\rho=\rho^2\sum_{j\ge0}\rho^{2j}A^{*j}C^*C A^j.
\]
It satisfies \(0\le K_\rho\le I\), and the positive normalized trace loss is strictly at most \(r/(2a)\): use \(\|A\|\le1,\operatorname{Tr}C^*C\le r\), giving
\[
 \operatorname{tr}_N(I-K_\rho)\le\frac{r}{N(e^{2a/N}-1)}<\frac{r}{2a}.
\]
Consequently \(\Re(\bar\omega^k\operatorname{tr}_N K_\rho A^{kT})>d_{n,r}-r/(2a)\) uniformly over all rank-\(r\) openings. This is an actual signed lower bound on the long survival correlation
\((1-\rho^2)\sum_{j\ge0}\rho^{2j}\operatorname{tr}_N(A^{*j}A^{j+kT})\), not just on a short block or on a one-return term. The corresponding *compensated* bulk physical statistic uses coefficients \(\rho^{-m}\widehat b_A(m)=\operatorname{tr}_N K_\rho A^m\); that radial compensation is important when comparing a high physical band. At \(a=10\) independent exact rational guards yield
\[
\begin{array}{c|c|c|c}
 (n,r)&d_{n,r}\text{ (rounded down)}&
  \text{exterior high-band lower}&
  \text{compensated bulk high-band lower}\\\hline
 (31,1)&.75294&12.02260&10.47888\\
 (32,1)&.43891&4.08528&3.20752\\
 (31,2)&.50923&5.49916&3.55143
\end{array}
\]
Each energy entry uses the unrounded exact rational floor before squaring and rounding down. The proof gives the same strict lower bounds to the *coherent mean* over apertures of the corresponding rank (hence also to the mean squared energy). It makes no asymptotic \(N\to\infty\) claim. Comparison to \(8/3\) here is only a numerical benchmark for the reported exterior/bulk levels, not a CUE law for compressed matrices or a replacement for the original BGS statistic. No repo edits.
## 4. Actual shallow resonance counts, tooth by tooth, at the same finite levels
Write \(\eta\) for the phase offset of the bare grid, so \(\eta^T=\omega\). A pole \(\lambda\) of the actual exterior is called localized here if its depth \(s=N(-\log|\lambda|)\) is less than 1 and its angle lies within \(8\) times the good-cage halfwidth of some center of the whole bare \(T\)-grid. This assignment of center is unique. An interior pole's harmonic measure folded by \(x\mapsto T(x-\arg\eta)\) is a Poisson kernel of radius \(|\lambda|^T\), by exact Fourier moments; a boundary pole gives a folded point mass. The full union of the narrow cages is the inverse image of \(|x|\le2\pi\varepsilon\) under this folding.
A pole of depth at least 1 thus gives mass in the full union at most
\[
 2\varepsilon\frac{1+e^{-5/41}}{1-e^{-5/41}}
 \le 2\varepsilon(1+82/5)=(174/5)\varepsilon ,
\]
using \(e^x-1\ge x\). If its center angle is outside the enlarged cages, all folded offsets to the narrow target arc are at least \(\Delta=14\pi\varepsilon\). Uniformly in radius \(0\le t<1\), \(P_t(\theta)\le1/|\sin\theta|\) for \(0<|\theta|\le\pi/2\) by squaring and using
\((1-2t\cos\theta+t^2)^2-(1-t^2)^2\sin^2\theta=[(1+t^2)\cos\theta-2t]^2\); for \(\pi/2\le|\theta|\le\pi\), \(P_t\le1\). With \(\sin\Delta\ge2\Delta/\pi\), the mass in the narrow arc is at most \(2\varepsilon/\sin\Delta\le1/14\). A boundary pole outside has zero such mass. Thus all nonlocalized poles give mass at most
\(\alpha=\max((174/5)\varepsilon,1/14)\)
to the full narrow cage union. Its actual good-cage subset has mass at least \(J=1-L-r(T+2\varepsilon)/N\) from Section 2. If \(f\) denotes the number of localized poles divided by original \(N\), positivity gives
\[
 f\ \ge\ \frac{J-\alpha(1-r/N)}{1-\alpha}\ =: f_0 .
\]
There is also a per-tooth finite occupancy statement. A localized pole gives at most \(\beta=\varepsilon/3\) harmonic mass to the union of **all other** narrow cages. For a different center at circular index distance \(d\ge1\), all angular offsets to that cage have absolute periodic distance at least \(2\pi(d-9\varepsilon)/T\ge(9/10)(2\pi d/T)\). Since \(s<1\), \(t=|\lambda|\ge1/2\) and \(1-t^2\le2/N\); using \(1-\cos\theta\ge2\theta^2/\pi^2\) on \([-\pi,\pi]\) gives \(P_t(\theta)\le \pi^2/(N\theta^2)\le T^2/(3Nd^2)\). Multiply by normalized cage length \(2\varepsilon/T\), count at most two cages at each \(d\), use \(\sum d^{-2}\le2\), and obtain \(\beta\) because \(8T/(3N)=40/123<1/3\). A boundary pole gives no other-cage mass. This remains true if its assigned center is not good.
Each actual good narrow cage whose widened tooth lacks any localized pole still has unnormalized harmonic mass at least \(d_j-r-2r\varepsilon/T\ge8-r-2r\varepsilon/T\) by the hard arc shift and exact bare multiplicity profile. But across all such cages the only mass comes from nonlocalized poles or spill from localized poles assigned elsewhere. By the preceding bounds their total normalized mass is at most
\(\alpha(1-r/N-f)+\beta f\le\alpha(1-r/N)-(\alpha-\beta)f_0\).
The fraction of all \(T\) teeth containing at least one localized exterior pole is therefore at least
\[
 1-b_{\rm ctr}
 -\frac{\alpha(1-r/N)-(\alpha-\beta)f_0}
 {(T/N)(8-r-2r\varepsilon/T)} ,
\]
where the actual bad-center fraction satisfies \(b_{\rm ctr}<3\cdot10^{-5}\) at \(n=31\), and \(b_{\rm ctr}<.1\) at \(n=32\), by the two separate barrier fractions from TRACE-807. Independent rational evaluation gives the strict rounded-down guards
\[
\begin{array}{c|c|c}
(n,r)& \text{localized poles divided by }N
 &\text{teeth with a localized exterior pole, divided by }T\\\hline
(31,1)&>.86768&>.98868\\
(32,1)&>.70465&>.83842\\
(31,2)&>.73635&>.97402
\end{array}
\]
Thus early native shallow resonances do not merely yield a large integrated harmonic lower bound; a large majority are at radial depth below \(1/N\) and lie in narrow periodic teeth, and occupy a large majority of distinct teeth, uniformly over actual arbitrary apertures of the stated rank. This is a finite **lower** localization result and not an upper count per tooth or an asymptotic result about the fixed map.
The same spill estimate also counts multiplicity: for good teeth carrying fewer than \(k\) localized eigenvalues, their own assigned poles supply at most \(k-1\) mass each. Replace the denominator \(8-r-2r\varepsilon/T\) by \(8-r-(k-1)-2r\varepsilon/T\) in the preceding fraction deficit when it stays positive. For example, more than \(.92099\) of all teeth at \((n,r)=(31,1)\) have at least seven localized poles (the exact bound is \(.9209900093\ldots\)), and more than \(.84429\) at \((31,2)\) have at least six (exact bound \(.8442912913\ldots\)).
There is an actual finite **upper** count on most narrow teeth as well. If the two adjacent bare centers \(j-1,j+1\) are good, use the larger intervening arc \(I'_j\) between the upper barrier of \(j-1\) and lower barrier of \(j+1\). These barriers are never crossed on the actual path, so the closed count on \(I'_j\) is exactly the bare multiplicity \(d_j\), whether or not the central barriers themselves were good. The hard spectral shift gives open harmonic count at most \(d_j+r\) on this arc. A localized pole assigned to \(j\) is at least \(\Delta'=2\pi(1-9\varepsilon)/T\) away from both ends of \(I'_j\). For \(s<1\), the exact symmetric Poisson tail outside this margin is at most
\[
 {2\over\pi}\arctan\!\left[\tanh(s/(2N))\cot(\Delta'/2)\right]
 \le {2\over\pi N\Delta'}=\frac{T}{\pi^2 N(1-9\varepsilon)}<\frac1{60}.
\]
The bound also covers boundary atoms with tail zero. Hence the number of localized poles assigned to this tooth is strictly less than \((60/59)(d_j+r)\), and is at most \(d_j+r\) for \(d_j+r\le59\) by integrality. In particular every primitive center \(41\nmid j\) with both adjacent centers good has at most nine localized poles at rank one, or at most ten at rank two. The fraction of these primitive/adjacent-good centers exceeds \(40/41-2b_{\rm ctr}\), i.e. more than \(.9755\) of all teeth at \(n=31\), and \(.7756\) at \(n=32\). This is an upper count at the two certified **finite** dimensions and only on the indicated teeth; there is no control of fixed-coupling asymptotic shallow angular occupancy.
