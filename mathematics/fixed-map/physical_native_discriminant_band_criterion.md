# Logarithmic discriminant deficit controls the full canonical band

**BGS-TRACE-795.** Let \(U\) be any \(N\)-dimensional unitary with simple spectrum \(\lambda_j=e^{2\pi i\theta_j}\). Define the nonnegative clock deficit
\[
 D_N=N\log N-\log\!\left|\operatorname{Disc}\det(zI-U)\right|
     =N\log N-\sum_{j<k}\log|\lambda_j-\lambda_k|^2.
\]
At a repeated eigenvalue put \(D_N=+\infty\). For the full canonical weight \(w(t)=16(1-4|t-3/2|)_+^2\),
\[
 \boxed{\quad 0\le V_N=\sum_{m>0}w(m/N)\left|\frac{\operatorname{Tr}U^m}{N}\right|^2
       \le 1152\,\frac{D_N}{N}.\quad}                                      \tag{1}
\]
This holds, in particular, on the literal original odd, fixed-strength \(U_N\) with zero boundary character. Thus \(D_N=O(N)\) there would give a true order-one cap for the entire form factor; \(\limsup D_N/N<1/432\) on an infinite subsequence would give a strict upper gap from \(8/3\), and \(D_N=o(N)\) would force \(V_N\to0\) there. No such physical discriminant estimate is asserted.

## Proof of the exact bound

Sort the phases in turns and extend \(\theta_{j+N}=\theta_j+1\). With \(x_{j,l}=N(\theta_{j+l}-\theta_j)\in(0,N)\), \(1\le l<N\), the mean over \(j\) is exactly \(l\). Put \(f_N(x)=-\log(2\sin(\pi x/N))\) and \(B_f(x\mid l)=f(x)-f(l)-f'(l)(x-l)\). The full ordered list of pairs includes both directions exactly once, and the clock discriminant is \(N^N\). It follows that
\[
 D_N=\sum_{j,l}B_{f_N}(x_{j,l}\mid l)\ge0.                               \tag{2}
\]
The tangent terms vanish after summing each fixed \(l\). Strict convexity gives equality only at a rotation of the clock.

Use the transform \(\widehat w(u)=\int w(t)e^{-2\pi iut}\,dt\) and write
\(G_N(x)=\sum_{r\in\mathbb Z}\Re\widehat w(x+rN)\). The compactly supported functions \(t^j w(t)\), \(0\le j\le2\), have finite second derivative measures; each corresponding transform is \(O((1+u^2)^{-1})\). Thus the periodization and its first two derivatives converge locally uniformly. Its Fourier coefficients are \(N^{-1}[w(m/N)+w(-m/N)]/2\), and the ordered sum gives
\[
 V_N=N^{-1}\sum_{j,k}G_N(N(\theta_k-\theta_j)).
\]
The clock has no nonzero trace in the canonical band, so its value is zero. Subtract it in this identity: the self terms are identical and the tangent terms at every \(l\) vanish again. Hence
\[
 V_N=N^{-1}\sum_{j,l}B_{G_N}(x_{j,l}\mid l).                            \tag{3}
\]
No truncation in the clock or in the periodization is made.

For \(h(t)=t^2w(t)\), the identity \(u^2(\Re\widehat w)''(u)=\Re\widehat{D^2h}(u)\) yields the full curvature domination
\[
 |G_N''(x)|\le \|D^2h\|_{\rm TV}\sum_{r\in\mathbb Z}\frac{1}{(x+rN)^2}
       =\|D^2h\|_{\rm TV} f_N''(x),\qquad 0<x<N.
\]
The Taylor integral remainder has a nonnegative kernel in either direction, so (2)–(3) give \(|V_N|\le\|D^2h\|_{\rm TV}D_N/N\). The regular second derivative of \(h\) is \(3072t^2-3840t+800\) on \((5/4,3/2)\) and \(3072t^2-5376t+1568\) on \((3/2,7/4)\). Both are positive. Endpoint first derivatives are zero and the atom at \(3/2\) is \(-576\), so the total variation is \(576+576=1152\). The same proof compares any real \(w\) supported on the nonnegative half-line with the clock when \(t^j w\), \(j=0,1,2\), meet the same regularity; subtract the clock value \(\sum_{k\ge1}w(k)\) in (3).

## Sufficient actual-map inputs

For a concrete unit seed \(\psi\), form the full \(N\)-step Gram matrix \(G_\psi=(\langle U^i\psi,U^j\psi\rangle)_{0\le i,j<N}\). Exact diagonalization gives
\[
 \det G_\psi=\left|\operatorname{Disc}\det(zI-U)\right|\prod_j|\langle\psi,\psi_j\rangle|^2
             \le e^{-D_N}.
\]
Thus a physical \(-\log\det G_\psi=O(N)\) would prove the order-one cap. Simple spectrum alone and control of a short prefix do not prove this.

A complementary target uses actual unfolded gaps. The universal curvature bound \(f_N''(x)\ge x^{-2}\) gives \(B_{f_N}(x\mid l)\ge H(x/l)\), \(H(y)=y-1-\log y\). For the literal pinned odd sequence \(7\nmid N\), which is simple by FM-008, fixed-power trace decay (TRACE-113) gives weak Haar and therefore \(o(1)\) interval-count discrepancy after dividing by \(N\). In particular all \(l\le N/2\) have \(x_{j,l}\le3N/4\) for large \(N\). On this range the curvatures \(f_N''(x)\) and \(x^{-2}\) are comparable, while reversal pairs \((x,l)\leftrightarrow(N-x,N-l)\). Consequently \(D_N/N\) is comparable to \(\sum_{l\le N/2}\mathbb E_j H(x_{j,l}/l)\). It would suffice to show both
\[
 \sum_{l\le N/2}\frac{\mathbb E_j(x_{j,l}-l)^2}{l^2}=O(1),\qquad
 \int_{\log2}^{\infty}\frac{\#\{(j,l):l\le N/2,\ x_{j,l}<le^{-t}\}}{N}\,dt=O(1).
\]
The first term absorbs everything above \(x/l=1/2\) and the bounded constant on the complement, where the second term controls the true logarithmic tail. Neither bound is presently available on the pinned map. Similarly the lower Bregman comparison bounds the normalized count of gaps \(x_{j,l}\le R\) with \(l\ge L>eR\) by \((D_N/N)/(\log(L/R)-1)\).

[Calibration, finite checks, and scope](../../evidence/research/20261216_native_discriminant_band/README.md).
