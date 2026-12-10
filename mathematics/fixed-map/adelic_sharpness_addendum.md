# The adelic error is sharp over one fixed quadratic field

Claim: **BGS-TRACE-385**.

This strengthens the global sharpness boundary in
[the moving-window theorem](consecutive_form_factor_heights.md), (3).
For every fixed \(N\ge3\) the uniform logarithmic-height error has order
\(\log M/M\) even if all nodes must be distinct and belong to the
single fixed field \(\mathbb Q(i)\). More precisely there are
configurations depending on \(M\) with
\[
 h_{\rm ratio}-H_M^{\rm log}=(\log M+O_N(1))/M .
\]

Put \(b=N-1\), \(G=\lfloor N^2/4\rfloor\), and
\(\xi_j=e^{2\pi i j/(bM)}\), \(0\le j<b\). For each \(M\), select
\(u_j\in\mathbb Q(i)\) with \(|u_j|=1\) and
\(|u_j-\xi_j|\le M^{-3}\); choose \(u_0=1\). This only uses density
of the rational parametrization \((1+it)/(1-it)\), \(t\in\mathbb Q\),
on the relevant unit-circle arc. Since the target nodes are separated
by order \(M^{-1}\), these choices are distinct for all large \(M\).
The \(N\) nodes are \(2,u_0,\ldots,u_{b-1}\), so \(D_\infty=2\).

For every \(m=M,\ldots,M+G-1\),
\[
 \left|\sum_j u_j^m-\sum_j \xi_j^m\right|
 \le b m M^{-3}=O_N(M^{-2})
\]
by telescoping powers on the unit circle. The unperturbed sum is zero at
\(m=M\) and has magnitude \(\asymp_N M^{-1}\) at every \(m=M+k\),
\(1\le k<G\), by the geometric-sum formula in the main proof. Thus for
the perturbed \(S_m=\sum u_j^m\) one has
\(|S_M|=O_N(M^{-2})\), \(|S_{M+k}|\asymp_N M^{-1}\). Apply the exact
identity
\[
 2^{-m}F_m=(1+2^{-m}S_m)(2^{-m}+\overline{S_m}).
\]
The right side is \(O_N(M^{-2})\) for \(m=M\) and is
\(\asymp_N M^{-1}\) for \(1\le k<G\). Since \(G\ge2\) is fixed, the
maximum over the whole block therefore has
\(\log 2-\log H_{\infty,M}=(\log M+O_N(1))/M\).

There is one complex place of \(\mathbb Q(i)\), of normalized weight
one. All finite-place losses \(\log D_v-\log H_{v,M}\) are nonnegative.
By (2) and exact equality at \(p\ge N\), their total weighted sum is at
most \((N-1)M^{-1}\sum_{p<N}\lfloor\log_pG\rfloor\log p=O_N(1/M)\),
independently of the denominators of the rational approximations.
This proves the claimed global asymptotic. It is not inferred by
extrapolating one embedding of a varying-degree cyclotomic field.

For \(N=2\) the global uniform \(O(1/M)\) order is also sharp:
the distinct **fixed rational** nodes \(1,-1\) have \(D_v=1\) at all
places, whereas for every even \(M\), \(F_M=4\), so
\(H_M^{\rm log}-h_{\rm ratio}=(\log 4)/M\). For \(N\ge3\) the displayed
quadratic-field examples vary with \(M\). They contain the nonunit node
2 and so do not claim a logarithmic loss for a physical unitary spectrum.
