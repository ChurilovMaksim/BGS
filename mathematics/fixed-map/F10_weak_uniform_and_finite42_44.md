# Supplement: uniform weak-phase Haar-2 for all odd N, and finite literal levels 42–44

**Registry:** BGS-TRACE-1720. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Separate research supplement, after F6–F8.** The proofs below strengthen the already stated weak-strength and finite n34–41 results without modifying their files. They use the actual relative FGR coefficient calculation in F7 and the elementary long-arc estimates in F8. They do not prove fixed literal N→∞ universality.

## 1. Uniform weak-phase channel for all odd moduli

The F7 relative-residual inequality (A)–(E), originally stated for \(0<|\beta|\le10^{-12}\), has no prime-power hypothesis. Likewise the F6 nonzero-total detector requires only that the determinant 4 of \(e_1,Te_1\) be invertible modulo N. All odd N satisfy this. The graph uncertainty alternative used for its neutral component (TRACE550) holds for all odd moduli for the fixed physical singleton routes. The full-cover operators, partial trace, Schur rank decomposition and integer-base singleton phases are unchanged. Thus the following improvement holds for all sufficiently large **odd** N.

With \(l=\log(2N)\) take \(c_N=c_*l^{-12}\), for sufficiently small absolute \(c_*>0\) (constants can depend on the fixed native symbol), and \(0<|\beta|\le10^{-12}\), no dimension-dependent upper phase restriction. Assume an approximate kernel of weighted residual \(\varepsilon=10^{-6}c_N\beta^2\) at \(|z|\ge1-c_N\beta^2\), as in F7. It then obeys
\[
 b_g^2\le2.79c_N,\qquad
 I(g)\le2.00002c_N,\qquad
 \delta=\|Dg-\zeta g\|<4.2\beta^2\sqrt{c_N}=O(\beta^2l^{-6}).
\]
For \(\|g_0\|\ge1/\sqrt2\), the neutral alternative in F6/TRACE550 rules out a large phase defect (which would exceed \(d l^{-4}\)), because the displayed \(\delta\) is \(O(l^{-6})\). Thus the first case of the alternative and observed nonzero physical singleton weights give \(I(g)\ge a_0 l^{-12}\) for an absolute \(a_0>0\). Choose \(c_*<a_0/3\), contradiction. If \(\|g_\perp\|\ge1/\sqrt2\), Newton's direct \(e_1,2e_1\) detector and transport inequality F6 (7) yield \(I(g)\ge a_1/l\), since \(L=O(l)\) there and \(L^3\delta^2=o(1)\). Again a contradiction. This excludes every such approximate kernel, yielding the complete conditional channel bound of F6
\[
 \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1
 \le C N^4\,l^{12}\,\beta^{-2}\,
                    \exp[-c_*\beta^2(m-1)/l^{12}]
\]
for each h and each m≥1, by the F7/F6 Fredholm residual and exact partial trace. In particular every fixed \(0<|\beta|\le10^{-12}\), every \(\beta=N^{-a}\), \(0<a<1/2\), and every subpower \(N^{-o(1)}\) within this small fixed window gives the uniform degree-two Haar moment at positive Heisenberg times with arbitrary inverse-power error. This improves F6's more conservative shrinking upper phase corridor; it does not assert anything about an arbitrary fixed dimensionless strength order one, or the literal growing dimensionless strength.

## 2. Explicit slightly larger finite phase budget

The first four relative Schur bounds of F7 are elementary exponential/resolvent estimates and remain true at \(0<|\beta|\le10^{-9}\): at \(15|\beta|\le1.5\cdot10^{-8}\) the same estimates \(30,113,8,60\) and resolvents 30/50, difference \(45000|\beta|\), have ample strict margins. With \(0<c\le.046,\ \varepsilon=10^{-6}c\beta^2,\ |z|\ge1-c\beta^2\) as there, scalar expectation remainder is still \(10^6|\beta|^3 b_g^2+2\varepsilon\), and norm remainder \(10^7|\beta|^3 b_g+2\varepsilon\); the sharp first-lag coefficient remains \(<2.355b_g\). Hence replace (A)'s norm coefficient 2.356 by \(2.365\) (since \(10^7|\beta|\le.01\)).

The signed omitted-orbit loss (B) of F7 is purely algebraic and unchanged. In its error list, after dividing by \(\beta^2 b_g^2\), the cubic error is now at most .002, other non-residual errors are \(O(\beta^2)\) with the same explicit constants (using \(b_g\le4.68\)), and residual extras after \(4\varepsilon\) remain \(<.0001\varepsilon\). Thus safely replace (C) by
\[
             |z|^2\le1-.717\beta^2 b_g^2+4.0001\varepsilon .
\]
Then \((2+4.0001\cdot10^{-6})/.717<2.79\) still gives \(b_g^2\le2.79c\) and \(||z|-1|\le c\beta^2\). The norm budget gives
\[
 \delta\le (2.365\sqrt{2.79c}+c+2\cdot10^{-6}c)\beta^2<4.2\beta^2\sqrt c ,
\]
using \(2.365\sqrt{2.79}+(1+2\cdot10^{-6})\sqrt{.046}<4.2\). For the singleton estimate E, the cubic normalized error using the new \(b_g^2\) bound is \(\le .002(2.79c)\) and residual ≤\(4\cdot10^{-6}c\); with the negligible remaining quadratic errors this yields
\[
              I(g)\le2.006c .
\]
No reliance on a huge relative loop-ratio constant or neutral-only sector occurs. The complete-channel-bound prefactor \(3.4\cdot10^9N^4/(c\beta^2)\) of F7 is unchanged after exclusion of the near-kernel, since \(e^{15|\beta|}\) still fits the 3400 trace-factor bound.

## 3. Finite levels 42–44 as a further optional extension

For \(N=41^n,\ 42\le n\le44,\ \beta=N10^{-80}\), indeed \(\beta<10^{-9}\). Use the same physical generator \((7,0)\), with a common orbit length \(L=15\cdot10^{40}\), and \(c=2000/(\beta^2m_0),\ m_0=5N/4\). It has \(L^2>N,\ L<P_n\), and \(0<c<.046\). For high conductors \(12\le s\le44\), F8 (3) gives
\[
 |R(a)|\le 58/41^3+
 17\cdot45\cdot 5\cdot41^{21}\cdot170/L <.033=:\eta
\]
since \(2+\log(2P_s)<170,\ t=\lfloor s/2\rfloor\le22\), \(P_s/41^t\le 5\cdot41^{21}\). The low-conductor upper part remains .84 for every nonzero a of additive order ≤\(p^{11}\) by the same proof (the incomplete period remainder remains negligible). The mixed same-side Weyl norm bound from F8 (4)–(5) becomes \((2\cdot41^{44}/L^2+148\cdot44/L)^{1/4}<.0017=:\mu\).

We sharpen the pure-pairing bookkeeping by one elementary step already present in the independent original deck analysis: with \(M=1+.84=1.84\), for the low projector P as in F8, the diagonal potential obeys
\[
             V_d\le 2\eta I+(M-2\eta)P .
\]
In d=0 use the same zero-coordinate removal in both paired bases; all other diagonal values obey the displayed bound. This is simply the interpolation of the high upper bound \(2\eta\) and low upper bound M; \(M-2\eta>0\). Thus the two pure pairing potentials together are bounded by \(4\eta+(M-2\eta)(1+2p^{22}/N)\). F8's four-leg expansion and MUB argument now give the lower
\[
 \frac1L\sum_{j=0}^{L-1}\|[J_{T^j(7,0)},g]\|^2
       \ge 4-8\eta-2(M-2\eta)(1+2p^{22}/N)-4\mu > .181 .
\]
Use \(2p^{22}/N\le2/p^{20}\). The explicit larger phase budget above gives the upper for a would-be approximate kernel
\[
     \left(\sqrt{2.006c/.405}+16.8L\beta^2\sqrt c\right)^2
 \le c\left(2.226+16.8L\beta^2\right)^2 <.094
\]
at every n=42,43,44. The inequalities are exact rational checks accompanying this supplement. Thus no approximate kernel persists in the annulus and the complete conditional channel trace norm for \(m\ge5N/4\) is at most
\[
      (2.125\cdot10^6)N^5\exp[-2000+c\beta^2] <10^{-506}
\]
(use \(N\le41^{44}\), prefactor \(<10^{362}\), exponent greater than \(868\cdot2.303>868\log10\)). Combining the separately audited n34–41 theorem proves the stronger finite n34–44 conclusion, still only chartwise complete conditional Haar-2. This extension makes no assertion for n45 or beyond: the chosen fixed-split long arcs and conservative transport constants no longer clear the required precision there.

**Review scope.** This supplement uses the same analytic/finite decomposition logic as F6–F8, but the wider phase window and later finite levels need their own independent numerical, mathematical and Lean/format checks before repository adoption. The rational checks certify the margins, not the underlying analytic proofs. It is not necessary for the requested n34–41 package or a claim that the actual fixed-tau BGS law is solved.

