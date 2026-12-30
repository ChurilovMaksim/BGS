# The exact remaining projected unmatched test needs only bounded total degree: a native deterministic tail bound

Inherit the independently reviewed fixed-pair positive determinant-ratio criterion and the full finite Schur-projected W6 matched Gaussian-transfer theorem (source `ea5ecc6f57ae833cf0da1bd36e9f27f2b93a76b1a6f55a978001489275b81bc2`). Here we complete the **actual** total-degree tail control for the physical unmatched remainder, using the boundedness of the genuine positive ratio at a slightly larger common center radius. No CUE approximation, factor-moment bound, or count UI is used for the physical tail. This is a new bounded-degree formulation of the still open actual unmatched signed problem.

Fix $b>a>0$, any finite repeated shift list $s_1,\ldots,s_l$, the original literal zero-character $U_N$, and set $A_i=e^{-(b+a)/N}e(s_i/N)$, $C_i=e^{-(b-a)/N}e(s_i/N)$, as in the foregoing proofs. Let
\[
 F_N(z)=\prod_i D_N(C_i z)/D_N(A_i z)=\sum_{h\ge0}f_{N,h} z^h,
 \qquad \widetilde F_{N,h}(\boldsymbol\xi)=\sum_{|\lambda|=h,\ \ell(\lambda)\le N}s_\lambda(A-C)s_\lambda(P^{\rm prim}(\boldsymbol\xi)).
\]
The second polynomial at fixed total degree involves only finitely many native primitive markers and equals $f_{N,h}$ when all markers are set to one, by exact physical W6 repetition and finite Schur specialization. Put the normalized **complete grouped signed projected-unmatched coefficient**
\[
  J_{N,h}=e^{-2al}\left(|f_{N,h}|^2-\mathbb E_{\boldsymbol\xi}|\widetilde F_{N,h}(\boldsymbol\xi)|^2\right).
\]
The marker expectation selects identical primitive multiplicities only. It is not the physical average.

**Theorem.** For any fixed $0<\delta<b-a$ and every fixed $B>0$,
\[
 \begin{split}
 \sum_{h> BN} e^{-2al}|f_{N,h}|^2&\le e^{-2\delta B},\\
 \limsup_{N\to\infty}\sum_{h> BN}e^{-2al}\mathbb E|\widetilde F_{N,h}|^2&\le e^{-2\delta B},\\
 \limsup_{N\to\infty}\sum_{h> BN}|J_{N,h}|&\le 2e^{-2\delta B}.             \tag{1}
 \end{split}
\]
The first bound is finite exact; the second uses the newly proved complete projected matched evaluation, applied at a still-interior slightly enlarged source. Thus the original full positive weak BGS criterion is equivalent to the following **bounded total-degree** native signed condition for all fixed rational shift lists (with repeats), at this single pair of radii:
\[
         \lim_{B\to\infty}\limsup_{N\to\infty}
              \left|\sum_{0\le h\le BN}J_{N,h}\right|=0.                  \tag{2}
\]
One may use any increasing real $B\to\infty$. This is a genuinely aggregate signed condition, not individual cancellation at every degree. The analytic tail and diagonal matched reference are now both controlled without UI, including all source multiplicities. What remains is only the actual complete distinct-primitive interference in bounded-degree windows, not any adjustment of the reference or any Riemann–Siegel seam. No assertion that (2) holds is made.

**Proof.** The exact self-inversive representation at interior radius gives, for complex $z$ with $|z|\le e^{\delta/N}$,
\[
 F_N(z)=\overline{c_N}^{-l}e^{al}\prod_i B_{N,a}(e^{-b/N}e(s_i/N)z),
 \qquad |c_N|=1.
\]
Every factor is bounded by one on the disk because its argument has modulus at most $e^{-(b-\delta)/N}<1$. Thus $|F_N(z)|\le e^{al}$ on the enlarged circle, without a trace estimate. Parseval at that circle gives
\[
                  e^{-2al}\sum_h e^{2\delta h/N}|f_{N,h}|^2\le1 .           \tag{3}
\]
This implies the exact first tail bound. For the matched part, replacing both $A_i,C_i$ by $e^{\delta/N}A_i,e^{\delta/N}C_i$ multiplies the degree-$h$ marked polynomial by exactly $e^{\delta h/N}$, using homogeneity of every source Schur factor. The enlarged source is the positive test at radius pair $a,b-\delta$ (still $b-\delta>a$), with the same scalar normalization $e^{-2al}$. The full projected matched theorem therefore gives
\[
 e^{-2al}\sum_h e^{2\delta h/N}\mathbb E|\widetilde F_{N,h}|^2
       =\mathcal H_N(a,b-\delta,s)+o(1)\le1+o(1),                         \tag{4}
\]
where $\mathcal H_N$ is the exact finite Haar reference of the same bounded positive ratio; its upper bound is pointwise Blaschke contractivity. This proves the second tail bound. The third follows from the elementary difference inequality $|p-q|\le p+q$. In particular the full grouped signed remainder is an absolutely convergent sum over total degree (not an assertion of termwise absolute primitive interference). By the full projected matched theorem and finite Schur CUE reference, the physical ratio moment differs from the Sine₂ reference by $\sum_hJ_{N,h}+o(1)$. Equation (1) makes convergence of this complete remainder to zero equivalent to (2). The positive fixed-pair criterion then gives exactly the full weak law equivalence. There is no step requiring a physical center average to enforce equality of each primitive marker.

For clarity, the actual short-prefix deletion may be applied *independently* to the bounded physical ratio: multiplying $F_N(z)$ by the exponential of the negative first $L$ trace-log coefficients removes them. At $L=\lfloor c\log N\rfloor$ with sufficiently small $c>0$, TRACE-113 $|p_m|\le C a_*^m$, $a_*>1$, together with $|\sum_i(A_i^m-C_i^m)|\le C m/N$, bounds the removed trace logarithm uniformly on the same enlarged circle by $C N^{-1+c\log a_*}e^{\delta L/N}=o(1)$. The modified physical positive center norm and its enlarged tail thus differ by at most $o(1)$ or a factor $1+o(1)$ respectively. This is a physical short-clock estimate only; the larger $C_0\log N$ cutoff needed for the projected matched Gaussian comparison is a separate internal scale and is **not** asserted to satisfy this same physical prefix bound. The interval between these two cutoffs does not close (2).

**Scope.** These tail and bounded-degree conclusions concern the original unaltered positive ratio, the exact finite Schur projection, and a source enlargement still strictly inside both determinant denominators. They do not prove the actual aggregate signed limit, the original one-pair form factor value, or weak Sine₂. The direct native advantage is that no bound on uncontrolled high-degree physical coefficient moments can now be an additional obstacle: (3) is a maximum-modulus estimate and (4) follows from the independently audited all-degree projected match.
