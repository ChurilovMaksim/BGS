# Balanced two-cycle: reciprocal anchor swap controls the hard invariant-area aperture

Extension of [the one-balanced-cycle proof](one_balanced_cycle.md) and [the factor-before-pressure result](multiple_balanced_cycles.md). Same actual original physical \(F=\Phi_\tau L,\ \tau=10^{-80}\), odd zero-character operator and implicit coherent/comb coefficients. This proves an **unweighted hard, invariant-area** cancellation for a balanced transposition cycle \(|C|=2\), with no fictitious second co-scaling reference and no higher transverse derivatives. It does not estimate an arbitrary hard stable-coordinate aperture. Other cycles, raw coverage and full-band scope are stated in A5.

## A1. Actual two-mark fibre and signed area

Keep the simultaneous-cut topology of B1, with \(\sigma\) interchanging the two source portals of this balanced cycle and zero canonical short gaps. Put \(p\) at the actual source anchor, \(b=\Psi_p(u,s)\) at its other independent sampled portal, and write \(\rho(x,t)=\rho_p(x,t)\), \(J=j_p(u,s)=\int_0^u\int_0^s\rho(x,t)\,dt\,dx\). The exact classical isolated phase for \(\bar\beta(x)\beta(y)\) is \(-J\). By B2 or TRACE-599 §2(7), the exact positive classical measure of these two source samples after the target half-density is inserted is
\[
 d\mu=\sqrt{\rho_p(u,s)}\,dp\,du\,ds
      =\rho_p(u,s)^{-1/2}\,dp\,db .
\tag{A1}
\]
The coordinates \(u,s\) in (A1) are unscaled. Define \(v=|u|>0\), \(\epsilon=\operatorname{sgn}u\), and the horizontally averaged density
\[
 a_p(u,s)=\int_0^1\rho_p(tu,s)\,dt .
\]
At fixed \(p,u\), \(\partial_sJ=u\,a_p(u,s)\) has correct sign and modulus between \(v/2\) and \(2v\). Thus the change \(s\mapsto J\) is invertible on every physical comparison range here and gives the exact disintegration
\[
 d\mu=dJ\,d\mu_J,\qquad
 d\mu_J=r(p,v,\epsilon,J)\,d\mu_{0,J},\qquad
 d\mu_{0,J}=dp\,\frac{dv}{v},\quad
 r=\frac{\sqrt{\rho_p(u,s)}}{a_p(u,s)} .
\tag{A2}
\]
Each sign has a copy of the radial measure. There is no assumed transverse differentiability of \(\rho\).

## A2. Anchor swap is reciprocal, preserving area and actual mass

This involution acts on the two independent source **marks** in the full cycle integral for each fixed schedule, after the cycle Gibbs law is compared with area. It need not swap chronological track labels on an individual periodic pair; canonical pair covering only used synchronous physical slides with its chosen anchor. For the pair-space involution \(T:(p,b)\mapsto(b,p)\), use normalized chart labels \((X(x),Y(t))\) about \(b=(u,s)\) on the same small product patch, with \(X(u)=Y(s)=0\). Both coordinate transitions are increasing separated functions. Writing \(\rho_b^*=\rho_p(u,s)\), their exact derivatives are
\[
 X'(x)=A\,\rho_p(x,s),\qquad Y'(t)=B\,\rho_p(u,t),\qquad AB=1/\rho_b^* ,
\tag{A3}
\]
with positive bounded constants depending on the two frames. Indeed the new density is \(\rho_p(x,t)/(X'(x)Y'(t))\), normalization along each new axis gives the separated identities and their joint normalization at the new centre. At old \(p=(0,0)\), the new density is \(\rho_b^*\), since all three old axis densities equal one. This proves directly \(\rho_b(p)=\rho_p(b)\) in the sense relevant to (A1), so \(T\) preserves the actual measure (A1).

At fixed new stable coordinate of the swapped endpoint, the old coordinate is \(t=0\). The new horizontal density at this row is \(\rho_b^*/\rho_p(x,s)\). The new horizontal length is \(v'=A v\,a_p(u,s)\), and its density average, with the **new** \(X\)-measure, is \(\rho_b^*/a_p(u,s)\), by cancellation in (A3). Hence \(r(Tx)=1/r(x)\). The new endpoint has sign \(-\epsilon\) in the horizontal label. The signed rectangle area satisfies \(J(Tx)=J(x)\), since both integration orientations reverse when anchored at the opposite corner; this holds also for negative \(J\) and at zero. Thus \(T\) preserves \(d\mu_J\) for almost every fixed \(J\) by exact measure disintegration. It suffices to work almost everywhere in the upcoming \(J\)-integration. Alternatively the fixed-\(J\) measures vary continuously locally by the monotone inverse and Hölder bounds.

## A3. Exact annular quotient, including changed radial cut under recentering

Let \(S\) be synchronized actual advance of both portal visits. In normalized charts \(S\) is \((p,v,\epsilon,J)\mapsto(Fp,\lambda_pv,\epsilon,J)\), as long as all physical corners stay in the local patch. It preserves \(d\mu_{0,J}\) by area preservation in \(p\) and the radial \(dv/v\) change at fixed \(p\); it preserves \(r\) by the exact reciprocal density covariance, hence also \(d\mu_J\). The chart maps express actual \(F\times F\), so \(T\) and \(S\) commute wherever both are defined.

Use
\[
 F_\epsilon(J)=\{(p,v,\epsilon,J):\delta/\lambda_p<v\le\delta\},
 \qquad |J|\le K_0\delta^2
\tag{A4}
\]
for fixed \(K_0\) (use \(K_0=1\) in A5). For every base \(p\), sign \(\epsilon\), radial value in (A4), and \(J\) in this interval, the stable inverse exists with \(|s|\le2|J|/v\le 12K_0\delta\); e.g. monotonicity on this comparison interval with slope \(\ge v/2\) supplies it. Therefore (A4) has full \(d\mu_{0,J}\)-mass \(L_F=\int\log\lambda_p\,dp\) on each sign, independent of \(J\). Within the fixed enlarged small chart all the radii of the swapped pair differ by at most fixed positive multiples of the old one, by (A3), and the new stable coordinate is likewise \(O(\delta)\). Advance or retreat the swapped pair a **bounded** number of times until it enters its own half-open annulus (A4), because each radial step multiplies by a factor between 5 and 6. Every comparison along this adjustment stays \(O(\delta)\) in its actual chart (including the corners), so there is no seam loss or assumed extrapolation of chart covariance. The half-open intervals choose exactly one crossing (current \(v\le\delta\), next \(\lambda_pv>\delta\)); equality at a lower wall goes to the next date.

Denote the resulting map by \(T_\delta=S^{n}T\) with the actual integer \(n\) selected by (A4). It is a bijection \(F_+(J)\leftrightarrow F_-(J)\), with inverse of the same form: swap again, use \(TS=ST\), and the original pair has its unique annular crossing. Thus \(T_\delta^2=1\); \(r(T_\delta x)=1/r(x)\); and on the subsets with fixed \(n\) it preserves \(d\mu_J\), hence so does the full map between signs. For a measurable subset \(E\) of either annulus,
\[
 \mu_{0,J}(T_\delta E)
    =\int_E \frac{1}{r(T_\delta x)}\,d\mu_J(x)
    =\int_E r(x)^2\,d\mu_{0,J}(x).
\tag{A5}
\]
Since both signs have the **same** \(L_F\), \(\int_{F_\epsilon(J)}r^2\,d\mu_{0,J}=L_F\). Consequently the true radial flux on each sign is exactly
\[
 \int_{F_\epsilon(J)}r\,d\mu_{0,J}
   = L_F-\frac12\int_{F_\epsilon(J)}(r-1)^2\,d\mu_{0,J}.
\tag{A6}
\]
This handles the recentered radial boundary, not just covariance of a local density before imposing the cut. In particular no pointwise equality \(r=1\) or smoothness of its \(J\)-dependence is used. It is essential that \(p\) remains all free bases: an arbitrary extra base mask would not preserve (A5)'s comparison of the two bare volumes.

The same flux formula holds if the raw-radius annulus is replaced by the smooth positive pulse \(\psi(\lambda_pv/\delta)-\psi(v/\delta)\), with support \(v\in[\delta/6,2\delta]\): partition this enlarged set by the bounded synchronized number of steps to the annulus and use invariance of \(d\mu_{0,J}\), \(r\) and \(J\); for each fundamental representative the cumulative pulse is exactly one. This confirms equality across both the changed-centre cut and the possible smoothing of its radial wall. The intended hard result below uses only (A4).

## A4. Small mixed actual-density bound, including tails after chart exit

Choose \(0<\alpha<1\) for which the physical frame and normalized product charts are uniformly \(C^{1,\alpha}\) in chart variables; \(\alpha=1/2\) is allowed in TRACE-599 §2. The actual unstable log expansion \(\phi\) is then uniformly \(C^{1,\alpha}\) by the smooth \(DF\) and bounded-away-from-zero frame. In the exact log-density identity \(\log\rho_p(u,s)=D_\phi(p,b)\) of TRACE-599 §2(5),(7), its summand at time \(t\) is the four-corner alternating difference of \(\phi\circ\Psi_{F^tp}\) at \((0,0),(u_t,0),(0,s_t),(u_t,s_t)\) whenever the transported corners are still in the uniform chart. The coordinates reciprocally scale by \(u_t=\Lambda_tu,\ s_t=s/\Lambda_t\). For \(t\ge0\), integrate its \(\partial_s\) difference in the two horizontal labels and use joint \(C^{1,\alpha}\), giving \(C|s_t|\,|u_t|^\alpha=C|s|\,|u|^\alpha\Lambda_t^{-(1-\alpha)}\). For \(t<0\), interchange stable and unstable and sum the analogous geometric bound \(C|u|\,|s|^\alpha\).

After the last forward-in-chart date, its horizontal size is bounded below by the fixed chart radius divided by 6 (take an interior comparison chart and one-step margin); its thin-side stable distances between both appropriate pairs of corners are therefore \(O(|us|)\). These are genuine single stable leaf arcs, whose lengths contract geometrically on all later visits even after their common line runs around the torus. Lipschitz \(\phi\) sums the tail by \(O(|us|)\). The negative-date exit is the same on unstable leaves under inverse iteration. If a coordinate is zero the exact \(\rho=1\) axis normalization already applies. Thus uniformly in the full local physical chart,
\[
 |\log\rho_p(u,s)|\le C(|s||u|^\alpha+|u||s|^\alpha+|us|).
\tag{A7}
\]
This uses neither an extra transverse derivative nor a bare expansion rate. On (A4), including all intervening recentered radial crossings, both physical coordinates have size \(O(\delta)\). Also (A7) holds throughout \([0,u]\times\{s\}\). Therefore \(r-1=O(\delta^{1+\alpha})\), and the deficit in (A6) is \(O(\delta^{2+2\alpha})\) uniformly in \(p\)-free fixed-\(J\) flux, not merely an integrated combined error.

## A5. Hard signed zero to leading order, exact inclusion, and scope

Take \(M_N=\lceil(\log N)^2\rceil\), \(\delta^2=M_N/N\), and impose the **actual raw-coordinate last exit (A4) plus the exact invariant hard wall \(|J|\le\delta^2\)**. This is not a flat replacement of \(|s|\le\delta\), and equality is not claimed with that latter set. The Fourier integral of the flat term of (A6) is exactly zero:
\[
 \int_{-\delta^2}^{\delta^2}e(-NJ)\,dJ=0
\]
since \(M_N\) is integer. The entire classical signed balanced-two factor on either sign (or both) is consequently \(O(\delta^{4+2\alpha})\) by A6–A7, while its positive mass on both signs is \(4L_F\delta^2+O(\delta^{4+2\alpha})\). This exact mechanism also works with a Gevrey invariant \(J/\delta^2\) cutoff instead of the integer-rounded hard wall.

For the actual orbit pairs, the buffered balanced chronological identification of B1 still applies at \(q=2\): duplicated presentations force a common slide; between descriptions the old and new predictions place both source portals within the common chart all along, so the raw \(v\) grows exactly by \(\lambda_p\), and the half-open last exit is unique. An initial raw \(K/\sqrt N\) close pair has \(J=O_K(N^{-1})\), safely inside the invariant area cap. Forward track until the last exit; it is within \(O(J_{\rm good})\) from the starting date, \(J_{\rm good}=C_J\log N\), or good-source self-comparison would fail. Contracting stable side stays physical and the finite rejoin gives the same target by expansivity; buffered reduced timings retain it. No ratio collar exists on a one-gap branch; \(u=0\) would put two distinct primitive positions on the same local stable leaf, impossible. Each realized pair is counted once for this cycle, not re-counted by using the analytic anchor involution (which is an integration variable change, not a second physical schedule). An absolute bad-mask estimate can also ignore pair multiplicity, at chosen arbitrary polynomial accuracy. As before predetermined timing/centre-label sublists preserve the uniform per-schedule signed bound, but not raw coverage if crossing schedules were omitted.

The actual conditioned test on (A4) has positive product-volume \(O(\delta^2)\); its hard halo can be made arbitrarily polynomially thin because the radial endpoints have explicit graph walls and \(|\partial_sJ|\ge v/2\gtrsim\delta\). This remains so for the moving base-dependent \(\lambda_p\) by uniform Hölder precision. Thus the cycle-wise Gibbs comparison and exact scalar packet treatment M1–M4 apply. After factoring before spending errors, the balanced two-cycle contributes a factor bounded by
\[
 O\left(\delta^2[\delta^{2+2\alpha}+\delta^{1/2}/N+N^{-2}\log N]\right).
\]
Since \(N\delta^{2+2\alpha}=N^{-\alpha}M_N^{1+\alpha}\to0\), this factor pays its own free-centre \(N\) cost, just as every \(q\ge3\) smooth B4 cycle does. This provides a **extension to all fixed bounded-gap permuted long-track topologies** in this reduced good, buffered regime, with the stated mixed hard-area/smooth masks. Nonlocal relinking, growing numbers of cuts or short gaps, timing walls without buffers, the different hard box mask, and the full physical signed residual are not evaluated.

For a concrete physical two-double example use \(k=4,\ c=(0\,1\,2\,3),\ \sigma=(0\,2)(1\,3),\ t=(0\,3\,2\,1)\), all canonical delays zero and \(l=(40,20,17,23)n\). Then \(m=100n\), exact offsets \((0,-40,-3,37)n\), and both balanced cycles are size two. The absolute joint Haar volume of the two independently marked factors is \(\asymp\delta^4\) by (A6), so the arbitrary-small bad-root/target loss and relative Gibbs yield actual distinct primitive pairs on large admissible clocks. This is not a formal isolated endpoint identity without actual pairs.
