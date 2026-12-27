# Explicit full-cover Schur residual bounds for the finite Haar-2 review

**Registry:** BGS-TRACE-1711. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

Companion to F6_conditional_haar2_weak_complete.md and the separate long-orbit finite-coercivity proof. This file proves the quantitative implications of an assumed approximate kernel **before** its exclusion by any long-orbit inequality. It is not by itself a proof of the advertised n34 finite accuracy. It concerns every total/offset sector simultaneously on the actual full \(N\)-fold cover.

Use the notation of F6. For \(0<|\beta|\le10^{-12}\), \(0<c\le.046\), put \(r=1-c\beta^2,\ \varepsilon=10^{-6}c\beta^2\). Suppose a weighted unit vector \(X\perp\Pi_\star\) satisfies \(\|(z-\mathscr L_\beta)X\|\le\varepsilon\) at \(|z|\ge r\). Write \(f=PX/\|PX\|,\ g=Df,\ b_g=\|Kg\|_{\rm ordinary},\ \zeta=z/|z|\), and let \(I(g)=\sum_{v\in{\cal I}_1}|g_v|^2\|[J_v,g]\|^2\) be the singleton score. Here \({\cal I}_1\) excludes only the four paired modes \((\pm1,\pm1)\); the subscript \(g_v\) denotes the native scalar score coefficient, not X or g. There is no assumption of a neutral residue constraint in this estimate.

## 1. Direct explicit Schur bounds

The constants of TRACE527 §2 hold on the full cover, before its comparison \(b_g^2\le D_* I\). In particular \(\|K\|_w,\|K\|_{w^{-1}}\le15,\ \|K\|_{\rm ordinary}\le4.68,\ \|Kg\|_w,\|Kg\|_{w^{-1}}\le4b_g\). For \(|z|\ge r>.99\), \(\|R_0(z)\|\le30,\|R_\beta(z)\|\le50,\|R_\beta-R_0\|\le45000|\beta|\) by the bare gap \(20/21\) and Neumann. With \(Y=e^{i\beta K}-I\), \(\|Y\|\le30|\beta|\), \(\|Yg\|_w\le8|\beta|b_g\), \(\|(Y-i\beta K)g\|_w\le60\beta^2b_g\), and \(\|Y-i\beta K\|\le113\beta^2\). These follow by summing the exponential series at \(15|\beta|\le1.5\cdot10^{-11}\).

The Q equation yields \(\|QX\|\le1500|\beta|+50\varepsilon\), so \(\|PX\|\ge.999\). After normalization, the exact Schur equation is \(zf=g+\Delta\), with
\[
  \Delta=PYg+P Y\mathscr L_0 Q R_\beta(z)QYg+E_{\rm res},
  \qquad \|E_{\rm res}\|\le2\varepsilon .
\]
Indeed the projected raw residual and its correction through \(R_\beta\) cost at most \((1+30|\beta|50)\varepsilon/\|PX\|<2\varepsilon\).

The quadratic coefficient S(z) is exactly that of TRACE525. Because the only positive-lag pairs of score Fourier modes are \(\pm(1,-1)\to\pm(1,1)\) at lag one, it simplifies on **all** constants to
\[
 S(z)=-\tfrac12 PK^2P-z^{-1}PK\mathscr L_0KP .
\]
The direct term has norm acting on g at most \(2.34 b_g\). In the second term just two starting modes survive, their returning coefficient mods are \(1/400\), each collective commutator has norm ≤4, and Cauchy over the two starting-mode norms gives
\[
 \|PK\mathscr L_0Kg\|\le(4/400)\sqrt2\,b_g.
\]
Thus \(\|S(z)g\|<2.355b_g\) because \(|z|>.99\).

Expand the direct term to order two and cross factors to order one with the bare resolvent. Using the relative endpoint bounds above, direct norm remainder ≤\(160|\beta|^3 b_g\), left replacement ≤\(113\cdot50\cdot8|\beta|^3b_g\), resolvent replacement ≤\(15\cdot45000\cdot8|\beta|^3b_g\), right replacement ≤\(15\cdot30\cdot60|\beta|^3b_g\). Their sum is <\(10^7|\beta|^3b_g\). The scalar expectation error is much smaller: the reciprocal-weight adjoint estimates give exactly the TRACE527 bound \(10^6|\beta|^3 b_g^2\), since neither of its two endpoint score factors ever uses a neutral-graph comparison. Explicitly the cross constants there are \(60\cdot50\cdot8,\ 4\cdot50\cdot60,\ 4^2\cdot45000\), and the direct ordinary cubic spectral-calculus bound ≤\((4.68/6)|\beta|^3 b_g^2\). The residual adds at most \(2\varepsilon\) to each bound. Therefore
\[
 \|\Delta\|\le 2.356\beta^2 b_g+2\varepsilon,\quad
 |\langle g,\Delta-\beta^2S(z)g\rangle|\le10^6|\beta|^3 b_g^2+2\varepsilon .
 \tag{A}
\]
The scalar difference replacing z by ζ is bounded by
\[
 |\langle g,(S(z)-S(\zeta))g\rangle|
 \le1.02\,||z|-1|\, b_g^2
\]
using just the first lag ordinary self-adjoint K and unitary bare \(\mathscr L_0\). Also
\[
  ||z|-1|\le\|\Delta\|,\qquad
  \delta:=\|Dg-\zeta g\|\le\|\Delta\|+||z|-1| \le2\|\Delta\| .
\]
All these estimates are true on the actual full cover, without assuming that g lies in the neutral subspace or a single bare eigenspace. Since \(\|K\|_{\rm ordinary}\le4.68\), \(b_g\le4.68\).

## 2. Lower radial loss including the formerly omitted paired scores

An especially useful strengthening here is to avoid the very large relative graph comparison \(D_*=2\cdot10^{21}\). The exact native coefficient table in TRACE1609 gives
\[
 g_u=(6-8i)/4000,\quad g_v=(6+8i)/4000,\qquad
      u=(1,-1),\quad v=Tu=(1,1);
\]
the negative pair is its complex conjugate. Write \(s=(1/400)^2\), so \(\Re(\bar g_vg_u)=-(.28)s\). Ordinary real FGR loss is
\[
 \mathcal L_\zeta(g)=-\Re\langle g,S(\zeta)g\rangle
  =\tfrac12 b_g^2+
     \Re\sum_{u=\pm(1,-1)}
      \bar g_{Tu}g_u\langle[J_{Tu},g],
                              [J_{Tu},\zeta^{-1}Dg]\rangle.
\]
This follows from the actual first-lag coefficient \(D[J_u,g]=[J_{Tu},Dg]\); no physical orbit-phase independence assumed. For each pair let \(A_u=\|[J_{Tu},g]\|,\ B_u=\|[J_u,g]\|\). They differ by at most \(4\delta\). It follows that
\[
 s\sum A_u^2
 \le\tfrac12s\sum(A_u^2+B_u^2)+2s\delta\sum(A_u+B_u)
 \le b_g^2/2+4\sqrt{s}\,b_g\delta .
\]
The extra inner product perturbation costs ≤\(4\sqrt{2s}\,b_g\delta\). The complete paired-orbit loss therefore obeys
\[
  \mathcal L_\zeta(g)\ge .36\,b_g^2
      -[1.12\sqrt s+4\sqrt{2s}]\,b_g\delta
   \ge .36\,b_g^2-.017\,b_g\delta .\tag{B}
\]
This bound uses the actual signed coefficient products. It holds on **all** total sectors simultaneously for the approximate mode; it is not an all-vector loss without the \(\delta\) error.

Squaring \(zf=g+\Delta\) in the ordinary P norm using (A), (B), \(b_g\le4.68\), \(\delta\le2\|\Delta\|\), \(|\beta|\le10^{-12}\) and \(\varepsilon=10^{-6}c\beta^2\) gives the explicit conservative bound
\[
 |z|^2\le1-.719\,\beta^2 b_g^2 +4.0001\varepsilon .\tag{C}
\]
For clarity, the complete positive-error list before rounding is
\[
 .034\beta^2 b_g\delta+
 2.04\beta^2||z|-1| b_g^2+
 2\cdot10^6|\beta|^3 b_g^2+
 4\varepsilon +\|\Delta\|^2 .
\]
Using \(\delta\le4.712\beta^2b_g+4\varepsilon\), \(||z|-1|\le 2.356\beta^2 b_g+2\varepsilon\), and \(\|\Delta\|^2\le2(2.356)^2\beta^4 b_g^2+8\varepsilon^2\), the \(\beta^2 b_g^2\) coefficient of the entire non-residual error is below \(2.1\cdot10^{-6}<.001\). The residual extras beyond \(4\varepsilon\) are smaller than \(10^{-4}\varepsilon\) (using \(b_g\le4.68,\ \varepsilon\le 10^{-6}(.046)10^{-24}\)). This proves (C) without dividing by the size of a possibly tiny initial defect.

Since \(|z|\ge1-c\beta^2\), inequality (C) implies
\[
       b_g^2\le2.79 c .
\]
Moreover \(||z|-1|\le c\beta^2\) whether |z|≤1 directly or >1 by (C). The precise transport bound now becomes
\[
       \delta\le(2.356\sqrt{2.79c}+c+2\cdot10^{-6}c)\beta^2
                  <4.2\,\beta^2\sqrt c,\qquad 0<c\le.046 .\tag{D}
\]
The singleton FGR lower bound \(\mathcal L_\zeta\ge I/2\) also holds regardless of (B), giving, with the same norm/expectation-error list,
\[
 I(g)\le 2.00002\,c
\tag{E}
\]
in this corridor: here use \(b_g^2\le2.79c,\ ||z|-1|\le c\beta^2,\ \|\Delta\|^2/\beta^2\le 2(2.356)^2\beta^2(2.79c)+8\varepsilon^2/\beta^2\). The positive cubic normalized term ≤\(2\cdot10^{-6}(2.79c)\) and residual ≤\(4\cdot10^{-6}c\), leaving the displayed numerical slack. In particular at c=.046, I≤.092001 and, separately, \(b_g^2-I\le4\cdot16/400^2=.0004\). For much smaller c, (C) is sharper than this last absolute comparison.

These formulas allow a separate quantitative long-conductor orbit estimate to rule out the approximate kernel. For example the dominant singleton \(g_{(7,0)}=.45\) and its negative have equal commutator norm (adjoint differential of this normal collective operator; \([J,J^*]=0\)), so \(I\ge .405\|[J_{(7,0)},g]\|^2\). At every integer j:
\[
  \|[J_{T^j(7,0)},g]\|\le\sqrt{2.00002c/.405}+4|j|\delta .
\]
This uses metaplectic covariance in the full matrix space; D moves total sectors by T but the norm identity and transport inequality hold on the whole space. No claim is made that an individual total sector is preserved by D. Lower bounds for the average of these squared Lie defects, derived separately on all d and added orthogonally, can now contradict this upper budget.

## 3. Complete-channel target once the near-kernel is excluded

If the separate long-orbit lower bound excludes the above approximate kernel uniformly for \(|z|\ge1-c\beta^2\), the Fredholm resolvent is at most \(1/\varepsilon=10^6/(c\beta^2)\). The trace norm of the first factor \(\mathscr L_\beta\) is ≤\(3400N^4\): sum \(1+8\sum_{j\ge1}je^{-j/20}\le3361\), times \(e^{15|\beta|}\). By Cauchy and exact conditional partial trace,
\[
 \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1
   \le \frac{3.4\cdot10^9}{c\beta^2}N^4
              \exp[-c\beta^2(m-1)] .
\]
This is the **complete superoperator trace-norm** prefactor, not a scalar fourth-moment spectral-radius estimate. At n34, \(N=41^{34}\), literal \(\beta=N10^{-80}\), m≥5N/4, c=.046, its decimal-log upper bound is below −516 (the very small m−1 correction is immaterial and can be bounded by \(c\beta^2\)). A directed interval/rational verification can certify these decimal inequalities; they are not yet a substitute for the prior lower-coercivity proof. Smaller c per later n can use (C)–(E), with correspondingly longer permitted transport averaging. No finite onset is asserted until that missing lower bound is independently audited.

