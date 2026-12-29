# Reciprocal edge energy typically separates strictly from both its clock minimum and its Haar mean

For Haar \(U_N\) and odd \(N\to\infty\), let \(E_N\) be the unnormalized reciprocal-edge energy of the companion on symmetric powers. In probability,
\[
                 N^2 E_N\longrightarrow+\infty,\qquad
                 N E_N\longrightarrow0.                                  \tag{1}
\]
Thus a typical Haar comparison spectrum has energy larger by a diverging factor than the exact clock minimum \(\pi/(2N^2)\), yet smaller by a vanishing factor than its own ensemble mean \(\sim 2/(\pi N)\). No intermediate rate or scaling limit is asserted. The second limit is the preceding boundary-escape result; the first has a different mechanism, with no critical-chaos theorem as input.

Let \(G_k\) be independent centered proper complex Gaussians of variance \(k\). Write
\[
 \Phi(z)=\exp\!\left(\sum_{k\ge1}G_kz^k/k\right)=\sum_{m\ge0}H_mz^m,\quad |z|<1 .
\]
The series in the exponent converges uniformly on compact subdiscs almost surely and defines an analytic function there. Almost surely \(\Phi\) is **not** in \(H^p\) for any \(p>0\). For completeness, fix \(p>0\) and let \(A_p\) be the event that
\(T_p=\sup_{0<r<1}\int_0^{2\pi}|\Phi(re^{it})|^pdt/(2\pi)<\infty\); one may take rational \(r\) by continuity. Dropping finitely many \(G_k\) multiplies the analytic function by an exponential of a polynomial, bounded above and bounded away from zero on the closed unit disc. Thus \(A_p\) agrees almost surely with the analogous event depending only on the remaining coordinates after every finite cutoff: by Kolmogorov's zero–one law its probability is zero or one.

If \(\mathbb P(A_p)=1\), the expected angular fraction where \(|\Phi(re^{it})|>B\) would be at most \(\mathbb E\min(1,T_p/B^p)\to0\) as \(B\to\infty\), uniformly in \(r\). But at each fixed \(t\), \(\log|\Phi(re^{it})|\) is a centered real normal of variance \(-\tfrac12\log(1-r^2)\to\infty\). For every fixed \(B>1\), Fubini gives that the same expected angular fraction tends to \(1/2\) as \(r\uparrow1\). This contradicts the purported uniform upper bound, proving \(\mathbb P(A_p)=0\). To get the simultaneous assertion, intersect the full-probability failures at \(p=1/j\), \(j=1,2,\ldots\), and use inclusion \(H^p\subset H^{1/j}\) when \(1/j\le p\) by Hölder on the probability angular measure. In particular analytic Parseval and monotone convergence give \(\sum_m |H_m|^2=+\infty\) almost surely.

At every fixed \(M\), the finite vector \((h_m(U_N))_{0\le m\le M}\) of one-row characters converges in law to \((H_m)_{m\le M}\): each component is a fixed polynomial of the first \(M\) traces via the generating exponential, and the unweighted stable trace moments give the required independent Gaussian limit. The complete nonnegative energy identity gives at each \(N\)
\[
 N^2 E_N\ge\pi^{-1}\sum_{m=0}^M\frac{N^2}{(m+N/2)^2}|h_m(U_N)|^2.
\]
At fixed \(M\) the right-hand side converges in law to \((4/\pi)\sum_{m=0}^M|H_m|^2\). Given \(B>0\), Portmanteau for the open event \(>B\) and then \(M\to\infty\) yield \(\liminf_N\mathbb P(N^2E_N>B)\ge1\). This proves the first part of (1). Neither the passage to a fixed finite prefix before \(M\to\infty\), nor the second, mean-collapse part, transfers to the unmarked deterministic spectrum on the strength of a microscopic pair law alone.
