# A single positive sub-half-Heisenberg pin, its literal 32-level excess, and a positive all-calendar edge ladder

Use the genuine \(Q=\mathrm{Ad}\,U_N\) on Hilbert--Schmidt matrices and \(p_m=\mathrm{Tr}\,U_N^m\) at the literal zero characteristic. Write \(\omega_{m,N}=w(m/N)/\sum_l w(l/N)\) with the full original \(w(t)=16(1-4|t-3/2|)_+^2\). Use all positive weights, setting others zero, and let \(c_{h,N}=\sum_m\omega_{m,N}\omega_{m+h,N}\). The following unmarked low-frequency number is **positive**, with support only at \(0<h<N/2\):
\[
             L_N=\frac2N\sum_{h\ge1}c_{h,N}|p_h|^2.            \tag{1}
\]
It does not include \(m\simeq3N/2\), the zero clock, an angular mask, a branch cut or a sampling of orbits. Under the existing **bounded marked Ward limits**, which are still open for the real map, the one-sided upper
\[
                        \limsup_N L_N\le 5/56                  \tag{2}
\]
is necessary and sufficient for weak unit Sine\(_2\) **and** square-count UI, hence sufficient on the tower for the full \(V_N\to8/3\), \(J_{2,N}\to-4/3\). A priori no approximate local sine law is used. Even the approximate upper \(5/56+\eta\) forces full mean intensity in each weak limit and \(\mathrm{Var}(D)\le(280/983)\eta\) for the limit's Ward mixture density \(D\). It does not assert square-count UI for positive \(\eta\). The complementary zero-frequency compressibility theorem allows a rate-free test on arbitrarily short initial intervals in place of (2).

**Exact operator identity, reference and stability.** Let \(C_N=\sum_m\omega_{m,N}Q^m\). Subtracting the \(N\) ordered identical-label stationary directions, the normalized actual trace is
\[
 N^{-1}\operatorname{Tr}'(C_N^* C_N)
    =L_N+N\sum_m\omega_{m,N}^2-1 .
 \tag{3}
\]
The prime means remove precisely the \(N\) self labels (the whole stationary space for simple spectrum); if comparison labels collide their offdiagonal interactions stay included. This follows by diagonalizing the genuine adjoint, or expanding \(\operatorname{Tr}_{HS}(Q^h)=|p_h|^2\). The angular pair kernel of (3) at unfolded difference \(x\) is \(g_N(x)=|\sum_m\omega_{m,N}e^{2\pi i m x/N}|^2\). On compact sets it tends uniformly to \(g(x)=|\int \omega(t)e^{2\pi i t x}dt|^2\), with \(\omega=w/\int w=6(1-4|t-3/2|)_+^2\). On the fundamental interval \(|x|\le N/2\) it obeys \(g_N(x)\le C/(1+|x|)^2\) by summation by parts: \(\sum_m|\omega_{m+1,N}-\omega_{m,N}|=O(1/N)\) and \(|1-e^{2\pi i x/N}|\gtrsim|x|/N\). The kernel is uniformly positive on a fixed neighborhood of zero. Also \(N\sum\omega_{m,N}^2\to\int\omega^2=18/5\).

A fixed upper bound on (1) gives bounded unit-window second moments by partitioning into finitely many bins shorter than the positivity neighborhood in (3); first-count UI gives \(\mathbb ED=1\) for every subsequential Ward mixture. Fatou on positive compact pair tests yields \(\liminf N^{-1}\operatorname{Tr}'(C_N^*C_N)\ge\mathbb E\Phi(D)\). The density-\(d\) offdiagonal sine response is explicit:
\[
 \Phi(d)=\int g(x)\left[d^2-\frac{\sin^2(\pi dx)}{\pi^2 x^2}\right]dx
       = d^2(18/5)-\mathbb E(d-H)_+,\quad H=|T-S| .
 \tag{4}
\]
Here \(T,S\) are independent dummy integration variables with density \(\omega\), not modifications of the original spectrum. Fourier convolution of the two interval indicators gives the triangle \((d-|\xi|)_+\), so (4) includes \(d=0\). One has \(0\le H\le1/2\), \(\mathbb EH=5/56\): on the left half, at \(t=5/4+y/4,\ 0\le y\le1\), the CDF of \(T\) is \(y^3/2\). Integrate \(2F(1-F)\) over both halves. In particular \(\Phi(1)=18/5-1+5/56\), agreeing exactly with (2) after (3)'s deterministic terms. More sharply
\[
 \Phi(d)-\Phi(1)-\Phi'(1)(d-1)
   =(18/5)(d-1)^2-\mathbb E(H-d)_+
       \ge(983/280)(d-1)^2.
 \tag{5}
\]
Indeed \((h-d)_+\le h(1-d)^2\) for \(0\le h\le1/2,d\ge0\), by direct expansion when \(d<h\). This gives both the forcing of \(D=1\) and its stated stability.

At exact equality, along every joint subsequence \(\gamma_N\to\gamma_2+\sigma\) with \(\sigma\ge0\) the missing local positive pair measure (the extraction and Fatou argument in the compressibility companion requires here only the already obtained unit second-moment bound). The full-band tail \(O((1+|x|)^{-2})\) and uniform translated cell bounds give convergence of (3)'s expectations to \(\int g\,d(\gamma_2+\sigma)-1\). Equation (2) forces \(\int g\,d\sigma=0\), so \(\sigma\) vanishes in a neighborhood of zero. This implies square-count UI even though \(g\) can have nonzero-distance zeros: for every short interval supported within the positivity diameter, its count's second moment is the triangular test of \(\gamma_N\), which converges to the sine moment; partition and translate to cover arbitrary windows (a finite sum of UI squares stays UI). The complete pair defect is then zero. Conversely weak unit sine with square-count UI gives all compact pair limits, the same summable tails, and \(L_N\to5/56\). This uses the local positive-pair pin principle of the contact companion; the new pin is its explicit complete low-clock realization, with exact rational coefficient and quantitative forcing, not a proof of Ward.

**Actual preasymptotic obstruction, no conditional Ward assumption.** On every one of the first **32** literal levels, \(L_N>4.61\), more than 51 times its limiting sine benchmark. The result is a lower bound for the full original, positive sum, not a substitute form factor. TRACE-2543 gives \(\delta=T_0W_1(\mu_U,\mu_M)<9.65\,10^{-5}\), \(T_0=5N/41\), in turns on all these levels, and \(|\mathrm{Tr}M_N^{jT_0}|=N\). Thus \(|p_{jT_0}|/N\ge1-2\pi j\delta\). Keeping the first four such differences in the lower bound for (1) gives \(L_N\ge\sum_{j=1}^4 2N c_{jT_0,N}(1-2\pi j\delta)^2\) (zero autocorrelations are harmless). All the weights here are rational: \(\omega_m\) is proportional to \((N-|4m-6N|)_+^2\). Divide the integer summation range at the tent and its shifted breakpoints; on each piece the numerator product has degree at most four. The attached exact positive-integer polynomial-sum certificate with \(\pi<22/7\) checks each of the 32 values strictly above \(461/100\), without extrapolation or rounding. No large-\(n\) violation of (2) is inferred.

**Positive full Heisenberg edge ladder.** For the same full, unreplaced calendar set \(A_N=(C_N+C_N^*)/2\), \(B_N=(I+A_N)/2\), \(c^2=4\pi^2\int t^2\omega(t)dt\). For any integer \(\ell\ge0\),
\[
 h_{N,\ell}=N^{-1}\operatorname{Tr}'[A_N^2 B_N^\ell]\ge0 .
\]
This is a finite polynomial trace of the unmeasured adjoint, averaging all signed choices of the original dates when expanded, with a possible zero step in the lazy factor. All formal expansion weights are algebraic; there is no new physical randomness. Under bounded Ward, another necessary and sufficient upper for weak unit sine **with square-count UI** is
\[
 \liminf_{\ell\to\infty}\ell^{3/2}\limsup_N h_{N,\ell}
             \le C_{\mathrm{edge}}=\frac{4\pi^{5/2}}{3c^3}.     \tag{6}
\]
Only a sparse sequence of polynomial degrees is required; the degree limit must follow the dimension limit. The pin is a true positive edge observable, not an inverse response of selected eigenvector perturbations.

For the proof put \(a_N(x)=\Re\sum_m\omega_m e^{2\pi i m x/N}\) and \(a(x)=\Re\int\omega(t)e^{2\pi i t x}dt\); they have \(a_N(x)=1-c_N^2 x^2/2+O(x^4)\) uniformly near zero, \(c_N^2\to c^2>0\). Uniformly outside any smaller fixed neighborhood of zero, on the fundamental interval, \(\sup a_N(x)<1-\epsilon\) for all large \(N\): use the preceding summation by parts in the far field, and compact convergence with strict inequality from the nonconstant continuum phase on the positive-length frequency support. The pair weights \(a_N(x)^2[(1+a_N(x))/2]^\ell\) are nonnegative, bounded by \(C/(1+|x|)^2\), and at all \(|x|\le c_0/\sqrt\ell\) bounded below by an absolute positive constant for large \(\ell,N\). Thus a finite upper in (6) supplies along a sparse \(\ell\) the bound \(\limsup_N P_N(c_0/\sqrt\ell)\le C\ell^{-3/2}\) on the complete ordered distinct-label pair population per \(N\), without assuming Ward.

This last bound yields square-count UI without Ward. One fixed threshold bounds the second moment and hence gives first-count UI. For \(X\) a unit-window count, subdivide into \(m_r=O(1/r)\) equal bins of length \(<r\). Then \(X^2\le m_r(X+Y_r)\), with \(Y_r\) the ordered close pair count anchored in the unit window, \(\mathbb E Y_r=P_N(r)\). Restricting to \(X>R\) and using full \(\mathbb E Y_r\) gives \(\lim_{R\to\infty}\limsup_N\mathbb E[X^2;X>R]\le m_r\limsup_N P_N(r)\). The right tends to zero on the sparse sequence. Translations and finite partitions handle all bounded windows. In particular the implication holds more generally whenever \(\liminf_{r\downarrow0}r^{-1}\limsup_N P_N(r)=0\), regardless of a sine model. This is stronger than treating a bounded tagged succession rate as a complete pair count.

Under bounded Ward the first-count UI forces \(\mathbb ED=1\). With square UI, for each fixed \(\ell\) the actual \(h_{N,\ell}\) on the mixture subsequence converges by pair convergence and the summable uniform tail. For fixed deterministic \(d\), its limiting integral uses \(g_d(x)=d^2-\sin^2(\pi d x)/(\pi^2x^2)\). At zero \(g_d(x)\sim(\pi^2/3)d^4 x^2\) for \(d>0\), and the vacuum is identically zero. Rescale \(x=u/\sqrt\ell\). Since \(a(x)=1-c^2x^2/2+O(x^4)\), the limiting Gaussian is \(e^{-c^2u^2/4}\); on a small fixed interval use \(g_d(x)\le C_d x^2\) and \(e^{-c' u^2}\), on its complement use the strict gap and \(a(x)^2\) integrable. Thus the fixed-density integral times \(\ell^{3/2}\) tends to \(C_{\mathrm{edge}}d^4\). Fatou over the mixing law now gives the lower coefficient \(C_{\mathrm{edge}}\mathbb E D^4\), including infinite fourth moment. The upper in (6) and \(\mathbb ED=1\) force \(D=1\). Conversely full weak sine and square UI give the displayed coefficient by the unit-density calculation. Neither test (2) nor (6) has been verified asymptotically for the native unheated system, and the zero-frequency theorem's coarse budget is not obtained by summing only the proven logarithmic prefix.
