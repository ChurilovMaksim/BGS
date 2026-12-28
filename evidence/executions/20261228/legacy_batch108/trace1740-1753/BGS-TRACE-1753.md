# Adaptive kinetic block improvement of the actual strong Heisenberg growing-degree/genus corridor

**Registry:** BGS-TRACE-1753. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

This is a supplementary, purely quantitative improvement of `heisenberg-strong-growing-genus.md` (SHA-256 251890eba1ab54145518fa630fdae6728845b0ac2eb022f65af89dce5472f5f9), requiring no new dynamical assumption. The original fixed block L=ceil(N^{3/4}) was chosen for convenience, not optimum across r and β. Keep all physical, cover, spectral and genus conventions of that theorem, including N=41^n, real weak triangular β, X=Nβ², actual conditional compatible deck laws, and **not** pinned/fixed t asymptotics. This note leaves the already established proofs unchanged; it only widens the sufficient exponent range.

## Theorem

The exponential error, strong trace-norm conclusion, and individual relative growing-genus recovery of the original theorem and `adjacent-genus-individual-recovery.md` hold under the wider conditions
\[
        X\to\infty,\qquad Xr^8=o(\sqrt N),\qquad
                       Xr^6(1+n)^2=o(\sqrt N).                 \tag{1}
\]
All conclusions remain uniform for each compatible deck and every m≥1 as specified in the original theorem, with constants independent of r. At m≥aN, the entry/genus condition remains \((r+G)\log N=o(X)\) and the raw error remains \(C_a e^{-c_aX}\). For power families \(r=\lfloor N^\gamma\rfloor, G=r, X=N^u\), any \(0<\gamma<u\), \(u+8\gamma<1/2\) suffice. Thus growing degree and individual genus can both be of order \(N^\gamma\) for any \(\gamma<1/18\), increasing the previous sufficient \(1/20\) exponent. For fixed positive r, (1) allows \(X=o(\sqrt N/(1+n)^2)\) with X→∞; for fixed power weak β=N^-a this includes all 1/4<a<1/2, in contrast to the original sufficient range 3/8<a<1/2. These are sufficient ranges from the current estimates, not sharp necessary conditions. In particular the previously proved fixed degree two weak threshold on its larger corridor is not replaced by this supplemental estimate.

## 1. Uniform arithmetic comparison at a variable block length

For a consecutive integer interval of length L≤P_n=5N/41, the actual split-unit pure characters admit the primitive conductor-q=p^s completion bound from F8:
\[
 \left|L^{-1}\sum_{j=j_0}^{j_0+L-1}e_q(A\mu^j+B\mu^{-j})\right|
 \le 58p^{-\lfloor s/2\rfloor/2}
 +17(1+2\lfloor s/2\rfloor)\frac{P_s}{Lp^{\lfloor s/2\rfloor}}(2+\log(2P_s)).
                                                               \tag{2}
\]
At conductor q, A,B are primitive as a pair because both physical seed split coordinates are units, and translation multiplies coefficients by units. The complete mean is O(p^-floor(s/2)) by the previously audited stationary count; the zero conductor is identically one. For low s use the period-completion bound 2P_s/L on the discrepancy between interval and complete mean. For high s use (2), where its first term is O(q^-1/4) and its second term is O((1+n)^2√N/L); the complete mean itself is O(q^-1/2). Split at q≤L^(4/5) versus q>L^(4/5): the low discrepancy is O(L^-1/5), while the high first term is also O(L^-1/5). Consequently the uniform pure-pair comparison is
\[
             A_N(L)=O(L^{-1/5}+(1+n)^2\sqrt N/L).               \tag{3}
\]
All bounds hold on every translated interval, since the low-conductor periods divide P_n exactly and the high-conductor estimate is uniform over primitive pairs. No assumption of cancellation between different physical seeds is made.

The native same-side mixed Weyl operator bound from the restricted additive-energy packet holds on each consecutive interval of distinct orbit points of length L≤P_n, with norm at most \((2N/L^2+(p/5)(1+16n)/L)^{1/4}\); the corresponding complete-period norm is O(((1+n)/N)^1/4). Thus the interval-minus-complete mixed-pair discrepancy is bounded by
\[
        B_N(L)=O((N/L^2+(1+n)/L)^{1/4})                        \tag{4}
\]
since L≤P_n≤N. The same proof applies to any left/left or right/right pair in vectorized degree r; all spectators are identities. Opposite pairs use (3) after a fixed slot permutation, not simultaneous diagonalization. Expanding the fixed weighted collective-square generator into O(r²) pairs as in the original proof therefore gives
\[
 \sup_t\Big\|\frac1L\sum_{j=t}^{t+L-1}D^jG D^{-j}-\bar G\Big\|
                       \le C r^2(A_N(L)+B_N(L)).               \tag{5}
\]

## 2. Adaptive length satisfying all error budgets

With variables from (1), define
\[
        H=\sqrt N\max(r^4,r^2(1+n)^2),\qquad U=\frac{N}{Xr^4},
                 \qquad L=\lceil\sqrt{HU}\rceil .             \tag{6}
\]
Indeed H/U=max(Xr^8/√N,Xr^6(1+n)^2/√N)→0. Also H≥√N→∞, hence U≫H→∞. So H≪L≪U; as U/N=1/(Xr^4)→0 this gives eventually L≤P_n, not only L≤N. The key nonlinear block product condition follows from \(\beta^2r^4L=L/U\to0\), and in particular \(\beta^2r^2L\to0\). At the shorter finite kinetic time, the error from (5) tends to zero:
\[
                             r^2(A_N(L)+B_N(L))\to0.           \tag{7}
\]
For (3), the completion term is \(r^2(1+n)^2\sqrt N/L\le H/L\to0\). Also (1) forces r=o(N^1/16); using L≫√N r^4 gives \(r^2L^{-1/5}\le N^{-1/10}r^{6/5}\) eventually, hence tends to zero (even O(N^-1/40)). For (4), use the elementary fourth-root subadditivity upper bound. The first contribution raised to the fourth power is \(r^8N/L^2\le(H/L)^2\to0\); the second is \(r^8(1+n)/L\le r^4(1+n)/\sqrt N\to0\), since r=o(N^1/16) and n=log_41 N. This proves (7).

The other finite-kinetic-time terms are unchanged. In fact (1) yields \(r^2\beta^2\le Xr^8/N\to0\), \(r^6\beta^2=Xr^6/N\le Xr^8/N\to0\), so r|β|→0 and r³|β|→0. The previously established uniform homogenized gap \(\lambda_{N,r}\ge\lambda_*-Cr^2N^{-1/6}\) gives eventually \(\lambda_{N,r}\ge\lambda_*/2\), as r=o(N^1/16). Thus the actual P-block comparison at \(j_0=\lceil C_*/\beta^2\rceil\) has an error controlled by
\[
 C\left[r^2\beta^2+r^3|\beta|+\beta^2r^4L
                   +r^2(A_N(L)+B_N(L))+\beta^2r^2L\right]\to0.           \tag{8}
\]
It uses the same renewal/Taylor expansion and positivity/Duhamel noncommuting block argument as the original source, with the variable estimate (5) substituted for N^-1/8; no altered order of time products or total kinetic-time assumption appears.

## 3. Conclude by actual power tiling

Once (8) holds, the original finite kinetic-time proof applies verbatim: dimension-independent Q-crossing bounds O(r|β|), Q-Q O(q^{j_0}+r²β²), actual full complementary power contraction at j_0 ≤1/2 with fixed sufficiently large C_*, and uniform end-block power norm. Tiling actual powers, then bounding each base-column in the exact full-cover partial trace with the first weighted one-step shrink factor e^{-|k|∞/20}, yields
\[
 \|\mathcal M^{(r)}_{h,m}-P_{N,r}\|_{2\to2}\le C e^{-c\beta²(m-1)}
\]
for every h,m≥1, same dimension-free constants. Once this is available the entire strong and genus conclusions are unchanged, including the last-genus relative estimate using the positive first-upward Nissim operator. This refinement does not require the stronger, independently proved multiscale Bell improvement of the homogenized Haar gap. It is an alternative sufficient window, covering the original polynomial example families and giving a genuine larger exponent family, not a necessity statement.

**Audit boundary.** Both primitive completion and restricted energy estimates are previously proved for arbitrary consecutive L≤P_n, not just for L=N^{3/4}. This note derives (3)–(8), then invokes the earlier actual-power result at exactly its single finite-kinetic-time premise. Evidence should verify exponent examples and the two separate inequalities H≪L≪U; no new native finite trajectory simulation is claimed.
