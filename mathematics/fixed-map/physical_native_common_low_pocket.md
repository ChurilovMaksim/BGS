# A common generator in the true low coupling-frequency pocket

Registered scope: **BGS-TRACE-922**.

The four literal compatible fibres may be placed on one Hilbert space by the microscopic unitary Weyl identifications of TRACE-613. In these identifications the Hermitian generator in fibre \(\xi\) is \(A_\xi=A_0+D_\xi/N\), where \(D_\xi\) is uniformly bounded in every smooth symbol norm and exactly centered for \(N\ge41\). The four anchored unitaries \(V_\xi=V_\xi(\tau)\), \(\tau=10^{-80}\), are not replaced. Set
\[
 P_\xi(s)=e^{is(A_0+D_\xi/N)/N}V_\xi,\qquad
 Q_\xi(s)=e^{isA_0/N}V_\xi .
\]
Thus \(P_\xi(s)\) is the true unitary at coupling \(\tau+s/N^2\), and \(Q_\xi(s)\) is the comparison with the same anchor. All statements below are for real \(s\) unless a Fourier filter is specified.

Let \(J=\lfloor c\log N\rfloor\) and \(E_U(s)=\sum_m w(m/N)|\operatorname{tr}_N U(s)^m|^2\) for the actual canonical weight and normalized trace. Uniformly for \(|s|\le N^{9/10}\),
\[
 \left(\sum_{5N/4\le m\le7N/4}
   |\operatorname{tr}_N(P_\xi(s)^m-Q_\xi(s)^m)|^2\right)^{1/2}
 \le C\frac{|s|}{\sqrt N J}.
\tag{1}
\]
For any fixed smooth low-frequency cutoff \(\chi_0\) equal to one near zero, fixing its width in the scaled \(s\)-frequency at \(\rho\asymp\sqrt{\log J/J}\) gives absolute difference \(O((J\sqrt{\log J})^{-1})\) between its output for the true canonical fibre score and the common-generator score, evaluated at the literal anchor. The same holds for any fixed bounded linear combination of the four scores. This says nothing about cancellation of the four different anchors.

## 1. Microscopic translation and block telescoping

Writing the half-label shift in Weyl variables as \(r\), the exact relation is \(W_r^*W_vW_r=e([r,v]/N)W_v\). The ordinary-symbol displacement is \((-r_2,r_1)/N\) in the corresponding coordinates. Thus \(D_\xi\) is the quantization of \(N(g(\cdot+(-r_2,r_1)/N)-g)\), with uniformly bounded finite Fourier coefficients and all derivatives. The constant coefficient cancels, and no nonzero label aliases into the constant at \(N\ge41\). Its directional derivative limit is smooth and centered.

Suppress \(\xi,s\). Duhamel gives the left perturbation
\[
 PQ^{-1}=I+isD_\xi/N^2+O(s^2/N^3)
\]
for \(|s|\le N^{9/10}\); the error comes from replacing the conjugated integrand by \(D_\xi\) over an exponential of parameter \(O(s/N)\). No commuting-generator hypothesis is used. On any positive block length \(r\le J\), expand \(P^rQ^{-r}\) as the exact product of successive conjugates of \(PQ^{-1}\) by \(Q\); its linear term is \(is\sum_{j<r}\operatorname{Ad}_{Q^j}D_\xi/N^2\), with error \(O(rs^2/N^3+r^2s^2/N^4)\). In the sum one can use \(P\) instead: the difference of the two sums in operator norm is \(O(|s|r^2/N^2)\), since the comparison one-step distance is \(O(|s|/N^2)\) and both are unitary.

For the actual \(P\) at its nearby real coupling, log-time Egorov and two-time exponential mixing of the shifted centered symbol give
\(\|\sum_{j<r}\operatorname{Ad}_{P^j}D_\xi\|_{2,N}\le C\sqrt r\), uniformly \(r\le J\) and in the four fixed shifts. Indeed the squared norm equals the finite correlation sum, with each classical coefficient exponentially decaying and uniform quantum power error after choosing \(c\) small. The spectral logarithmic-time window is uniformly inside a fixed sufficiently small real neighborhood of the literal coupling. Telescoping between blocks of length \(J\) gives
\[
 \|P^m-Q^m\|_{2,N}
   \le C\left(\frac{|s|}{N\sqrt J}+\frac{s^2}{N^2}\right)
   \le C\frac{|s|}{N\sqrt J}\qquad(m\asymp N).
\tag{2}
\]
The last comparison uses \(|s|\sqrt J/N=o(1)\). It is not a bound for unbounded \(s\).

## 2. A trace frame retains the clock normalization

For \(m=m_0+k\), \(0\le k<J\), separate the exact normalized trace of \((P^{m_0}-Q^{m_0})P^k\) from that of \(Q^{m_0}(P^k-Q^k)\). The former squared block sum is at most \(C\|P^{m_0}-Q^{m_0}\|_{2,N}^2\) by the true short trace Gram estimate, whose row sum is bounded by the fixed real W6 weak trace bound as in [TRACE-918](physical_native_complex_frame.md). The latter has pointwise bound \(C|s|k/N^2\). Sum across \(O(N/J)\) blocks and use (2), obtaining a squared trace bound \(Cs^2/(N J^2)+Cs^2J^2/N^3\le C's^2/(N J^2)\). The short trace frame for the comparison also transfers from \(P\), since the Gram entries change by at most \(C|s|J/N^2\). Thus each real canonical score is \(O(N/J)\) on that interval, and (1) gives both
\[
 |\sqrt{E_{P_\xi}(s)}-\sqrt{E_{Q_\xi}(s)}|
   \le C|s|/(\sqrt N J), \qquad
 |E_{P_\xi}(s)-E_{Q_\xi}(s)|\le C|s|/J^{3/2}.
\]
The first bound uses reverse triangle in the weighted trace vector; the second uses the score upper bound, not a purported finite limiting value.

## 3. Exact filters and remaining high pocket

Smooth convolution in \(s\) with the inverse transform of \(\chi_0(v/\rho)\) has absolute first moment \(O(1/\rho)\), and tails at \(N^{9/10}\) negligible against the global real unitary score bound \(CN\). This proves the claimed absolute low-pocket comparison at \(\rho\asymp\sqrt{\log J/J}\). For each prescribed \(B_0\), the **true** separate high pocket at \(\rho=M_{B_0}\sqrt{\log J/J}\) is \(O_{B_0}(N/J^{B_0})\) by the contour of TRACE-918: insert a compact multiplier equal to one on the total exact frequency support, split signs at the vanishing interval about zero, and shift by \(a\rho J/N^2\) in the physical coupling. The shifted kernel has \(L^1\) mass at most \(C_k(1+\rho^{-1}+a\rho J)^k e^{-c a\rho^2 J}\) by integration by parts. The exact local complex score bound adds \(e^{Ca^2\rho^2J}N/J\); take small \(a\), then \(M_{B_0}\) sufficiently large. The exterior real pocket is negligible by the arbitrary fixed integration-by-parts order and global \(CN e^{C\rho J}\) envelope. This does not make the high remainder absolutely \(o(1)\), and no estimate for the comparison high pocket is inferred.

Finally for a nonnegative Schwartz kernel \(K_\rho(s)=\rho K(\rho s)\) of unit integral and finite second moment, Minkowski in \(K_\rho(s)w(m/N)\,ds\) gives a square-root smoothed score gap \(O((\rho\sqrt N J)^{-1})\), with superpolynomial tails at \(\rho\ge cN^{-1/2}\). At the CLT coupling window \(N^{-3/2}\) (\(\rho=N^{-1/2}\)), the gap is \(O(1/J)\). This yields an absolute \(o(1)\) smoothed score gap if either score is bounded, but boundedness is not proved here. The exact filtered reduction is not an asymptotic CUE result.
