# Any fixed near-full actual absolute pressure via a proper folded finite-type opening

**BGS-TRACE-838.**
This theorem concerns the original odd-dimensional fixed-kick map at literal \(\tau=10^{-80}\). For each fixed \(\eta>0\), a single proper phase-independent finite register has exact signed geometric subtotal \(O(e^{-c_\eta N})\) at every canonical band clock, while its weighted absolute-pressure exponent is at least the full one minus \(\eta\) on multiples of a fixed block length. This is a fixed-exponent approximation, not an absolute-mass comparison or a limit theorem for the full form factor. Constants and threshold may depend on \(\eta\).

## 1. True periodic weights

Write \(\Psi=\chi L\chi^{-1}\) for the physical map, \(L=\begin{psmallmatrix}3&-4\\-2&3\end{psmallmatrix}\), \(\lambda=3+2\sqrt2\), and \(X_m=\operatorname{Fix}L^m\), an exact finite group on the bare torus. Let \(g=\tfrac12\log\lambda-\tfrac12\log J^u_\Psi\) in the fixed adapted metric, \(f=g\circ\chi\), \(W_m=\sum_{x\in X_m}e^{S_m f(x)}\), and
\[
 P_{\mathrm{abs}}=\limsup_m\frac{\log W_m}{m}-\tfrac12\log\lambda .
\]
The exact Gaussian normalization (9.5), parity estimate (9.6), and exponentially small relative transverse remainder of the original cocycle give
\[
 |\beta_{N,m}(\chi x)|=(1+O(mh^2)+O(e^{-c m}))\lambda^{-m/2}e^{S_m f(x)}
\]
uniformly in rooted periodic points on \(m\asymp N\). Thus the required exponent is the **true weighted** exponent, without a fixed \(10^{-35}\) allowance. The actual 5.8–5.85 expansion bounds give \(\|f\|_\infty<.003\); the true unstable bundle is Hölder and so is \(g\). The conjugacy and inverse are Hölder with exponents \(>.9\): use the two-sided local stable/unstable contraction when \(|j|\le n\) iterates stay uniformly close (actual \(5.8^{-n}\), bare \(\lambda^{-n}\)). Nearness throughout that window follows from the respective Lipschitz bounds \(\lambda^n,5.85^n\) and uniform continuity of the conjugacy. This gives exponents \(\log5.8/\log\lambda\) and \(\log\lambda/\log5.85\), allowing a slight decrease. The bare finite-window contraction also follows by lifting all sufficiently close iterates without possible integer jumps; the physical version is the local-product/short-arc estimate of the stopped-word proof.

## 2. Exact weighted periodic small balls via finite-group translations

Let \(\mu_m=e^{S_mf}/W_m\) on \(X_m\), invariant under \(L\) by cyclicity. For \(w\in\mathbb Z^2\) put
\[
 v_w=(L^m-I)^{-1}w \pmod{\mathbb Z^2}\in X_m.
\]
For \(n\ge1,\ m\ge2n+C_0\), take all integer \(w\) in a square of radius \(\lfloor\lambda^n\rfloor\); there are at least \(c\lambda^{2n}\). With stable/unstable projections \(P_s,P_u\), the real lifts satisfy
\[
 P_sL^jv_w=\frac{\lambda^{-j}}{\lambda^{-m}-1}P_s w,\qquad
 P_uL^jv_w=\frac{\lambda^j}{\lambda^m-1}P_u w.
\]
For \(n\le j\le m-n\), the distance to zero is therefore \(\le C(\lambda^{n-j}+\lambda^{n+j-m})\), with uniformly summable Hölder powers. The remaining \(\le2n\) dates cost at most \(2\|f\|_\infty\) each. Hence uniformly in \(x,w,m,n\),
\[
             |S_m f(x+v_w)-S_m f(x)|\le4\|f\|_\infty n+C_f.       \tag{P1}
\]
This is an exact comparison on the periodic group, not an assumption about independent phases.

These shifts are \(c_1\lambda^{-n}\)-separated. In integer coordinates the two scalar projections are fixed multiples of \(a\pm\sqrt2 b\), and for any nonzero integer pair,
\[
 |a\pm\sqrt2 b|\ge (|a|+\sqrt2|b|)^{-1}
\]
by \(|a^2-2b^2|\ge1\). If the real lift difference for \(v_w,v_{w'}\) is within \(c_1\lambda^{-n}\) of an integer \(u\), then \(|u|\le C\lambda^n\), while its unstable projection is at most \(C\lambda^{n-m}+C'c_1\lambda^{-n}\). Fix \(C_0\) sufficiently large and \(c_1\) sufficiently small; the Diophantine lower bound forces \(u=0\). For \(w\ne w'\) the stable projection of the lift difference itself is at least \(c_2\lambda^{-n}\) by the same lower bound, again a contradiction. No even-period requirement enters.

For a small radius \(r\), take \(n=\lfloor\log(c_1/(4r))/\log\lambda\rfloor\). The radius-\(r\) ball translates are disjoint, \(\lambda^{2n}\gtrsim r^{-2}\), and each has \(\mu_m\)-weight at least \(e^{-4\|f\|_\infty n-C_f}\) times the original by (P1), since each shift is in \(X_m\). Summing the disjoint masses gives
\[
 \mu_m(B(x,r))\le C r^{\,2-4\|f\|_\infty/\log\lambda},
             \qquad m\ge2n+C_0.                                  \tag{P2}
\]
This is a true **weighted** periodic-ball estimate and costs no global \(e^{O(\tau m)}\).

For the physical vertical seam \(d(q,\mathbb Z)<\delta\), cover it by \(O(\delta^{-1})\) physical balls of radius \(C\delta\). Their inverse images by \(\chi\) lie in bare balls of radius \(C'\delta^\alpha\), for a fixed Hölder exponent \(\alpha>.9\) of \(\chi^{-1}\). For polynomially small \(\delta\) the condition of (P2) holds for large \(m\), giving a single-date seam bound \(C\delta^\kappa\), with
\[
 \kappa=\alpha(2-4\|f\|_\infty/\log\lambda)-1>.7.
\]
For large \(R\), set \(\delta_R=R^{-5}\) and union bound over \(R\) dates by cyclic invariance. At least \(W_R/2\) in actual weight has all q dates in \([\delta_R,1-\delta_R]\). This is valid even for \(\delta_R\ll\tau\). From the limsup one can choose arbitrarily large \(R\), odd or even, with \(\log W_R/R-\frac12\log\lambda\) near \(P_{\mathrm{abs}}\). No rectangular grid at even lengths or padding individual periodic roots is needed for this argument.

## 3. Exact nonlinear cylinder test and locality

For an actual orbit avoiding the seam, lift q in \([0,1)\), recover the unique image \(j_i\in\{0,1,2,3\}\) by the exact deck congruence, and recover \(d_i\) as nearest integer to \(6q_i-q_{i-1}-q_{i+1}\). The fixed true derivative error is \(<.01\), so the possible d's lie in \(\{-2,-1,\ldots,6\}\); use all nine rather than omit endpoints for a very thin seam. Write \(a_i=(d_i,j_i)\) with \(j_{i+1}=3(j_i-d_i)\bmod4\) and \(k_i=(j_i-3j_{i+1}-d_i)/4\). Each such infinite raw code has a uniquely reconstructed bounded true solution of
\[
 6q_i-q_{i-1}-q_{i+1}=d_i+e_i(q_{i-1},q_i,q_{i+1};j_i,j_{i+1}),    \tag{P3}
\]
because the positive Green inverse of \(6-\mathcal R-\mathcal R^{-1}\) has sup norm \(1/4\) and the actual phase correction \(e_i\) has uniformly tiny first derivatives on the real plane. Thus the right side after the Green inverse is a strict contraction on bounded sequences; its solution has \(\|q\|_\infty\le2\). The same holds for cyclic and finite Dirichlet solutions with bounded endpoints. The exact p is recovered by the two generating derivatives, so a cyclic bounded solution gives a folded periodic trajectory. None of this compares a tiny physical seam against a fixed \(O(\tau)\) discrepancy to bare critical points.

If two solutions match \(d_i,j_i,j_{i+1}\) throughout a finite interval, subtract (P3) and use the tiny derivatives to get
\[
 |w_i|\le .18(|w_{i-1}|+|w_{i+1}|).
\]
The discrete maximum principle with the sum of two barriers \(C(.2)^{\mathrm{distance\ from\ endpoint}}\) gives central error \(\le C(.2)^K\) for radius \(K\), since \(.18(.2+.2^{-1})<1\). Use \(C\) to dominate the bounded endpoint differences. Matching q at an adjacent date gives the same p estimate by the smooth generating relation (with a fixed one-date loss). This locality is for **two true nonlinear** reconstructions.

Fix \(K\) so this Dirichlet window error \(<\delta_R/16\). Define the fixed language by j-recurrence, and at each centered date solve the exact finite Dirichlet problem on \([-K,K]\) with endpoints \(1/2\) and one extra \(j_{K+1}\); require its central value in \([\delta_R/4,1-\delta_R/4]\). This is a finite true nonlinear cylinder test. Equivalently a finite certified contraction enclosure can be used with strict inner margins; the thresholds can be shifted inside the positive margins to avoid any equality among finitely many test values. Every accepted bi-infinite reconstruction then stays in \([\delta_R/8,1-\delta_R/8]\); every true code with q in \([\delta_R/2,1-\delta_R/2]\) passes. All data of the language are fixed before \(N\).

## 4. Weighted concatenation lower

Use the safe physical period-\(R\) roots from §2. Their rooted finite label words are distinct by the unique exact q reconstruction and p/image lift. Every word starts/returns with the same j for that word, irrespective of \(R\)'s parity. Choose \(H=\lceil10\log R\rceil\) (or enlarge its fixed factor) so \(H<R/2\) and \(C(.2)^{H-2}<\delta_R/4\). Pigeonhole the **first and last H labels by actual positive weight**, not count. One context class \(\mathcal B\) has
\[
                   W(\mathcal B)\ge W_R/(2\cdot36^{2H}).           \tag{P4}
\]
Thus the initial j and the compatible terminal context are common. Every cyclic concatenation of \(k\) such R-blocks obeys the register law. Compare the reconstructed trajectory through each block with the period-\(R\) orbit of that block: its whole code matches together with \(H-1\) dates on each adjacent side, including j edges. At a date at distance \(s\) from the nearest seam, the true q,p difference is \(\le C(.2)^{H-2+s}\). All concatenations stay in the safer q range \([\delta_R/2,1-\delta_R/2]\), so are included in the single finite-type language, and distinct concatenations give distinct rooted physical periodic points. The Hölder periodic potential \(g\) loses at most \(C_g \sigma^H\) in log-weight per block, for some fixed \(\sigma<1\), by summing the exponential spatial error from either seam. Consequently the absolute mass of the full accepted geometric class on \(m=kR\) in the band is bounded below, up to a uniform factor, by
\[
  \lambda^{-kR/2}
   \left(e^{-C_g\sigma^H}W_R/(2\cdot36^{2H})\right)^k.
\]
Its lower exponent is at least
\[
  \frac{\log W_R}{R}-\tfrac12\log\lambda
       -\frac{\log2+2H\log36+C_g\sigma^H}{R}.
\]
The overhead tends to zero for arbitrarily large \(R\), and the limsup selection in §2 yields \(P_{\mathrm{abs}}-\eta\) for every fixed \(\eta>0\). This is along all large multiples \(kR\) in the band; the pressure notion here is the limsup, and imposing an all-integer periodic lower bound is unnecessary. The signed upper below applies to every band clock.

## 5. Full finite-type register signed bound (not only its lower certificate blocks)

Use overlapping windows of the accepted local labels as finite register states, transition by shifting and adding one label, and use (G1) at the central edge. A full (d,j) word determines every window state, so no multiplicity appears and no additional block-position register is imposed. The \(\mathcal B\) return blocks above are just a lower certificate; the state graph is the complete proper Dirichlet-coded language. The exact deck **integrand** equality applies unchanged to this larger digit alphabet and all such windows. The number of closed rooted state walks is at most \(4\cdot9^m\). The same huge fixed nonperiodic plateau beats this count: at \(m\le7N/4\), \(4\cdot9^m\le \exp(3.846N+O(1))\), so the conservative \(e^{-10N}\) individual plateau gate gives at most \(e^{-5N}\) total after polynomial factors, or one can further enlarge the plateau. There are again no incorrect-root defects because selection is by the exact register digits.

The full proper compact register trap projects bijectively onto its physical torus trap by unique \(q\) lifts away from the seam, nearest-integer digits, and exact j congruence. The true p need not fit in one chart per state when \(\delta_R\ll\tau\). Instead the full discrete code continuously embeds the compact trap into a finite alphabet product (bounded solution uniqueness plus p recovery), making it zero-dimensional. A finite disjoint clopen refinement gives sufficiently small q,p lifts and disjoint torus cutoffs per patch. Equivalently, for the finitely many nonzero integer translates in a bounded enlargement, compact injective projection separates each state component from its translates. The verified two-sided H1 torus-chart identification now applies to the finite refinements; with disjoint cutoffs, at each surviving physical phase point there is at most one allowed source/target pair. The torus opening still uses the exact common \(U_N\), with principal attenuation \(0\le a\le1\) and unit plateau on the proper trap, so all midpoint/Cotlar and sharp FUP constants are the ordinary supported-open ones. Porosity follows by the audited absence of unstable/stable intervals in a proper compact invariant torus subset and local distortion. The plane adjacency norm is only charged at fixed/log clocks and the infinite-space Hilbert-Schmidt bound is as before. Thus \(\left|\sum_{\mathscr T_{\eta,m}}\beta_{N,m}\right|\le C_\eta e^{-c_\eta N}\) for all band clocks once the register/weighted-seam extension is independently checked.

For a fixed \(\eta\) this is a single proper geometric sector selected before N and phase-independent. It must not be interpreted as a constant fraction of absolute mass: a strictly smaller exponent can still make that relative mass exponentially small. Sending the seam to zero changes the fixed language with no uniform gap claim. No estimate of the full unconstrained signed trace or BGS limit is given.


Proof dependencies: [exact closed-walk trace](physical_native_fixed_tau_folded_register_exact_trace.md), [supported register gap](physical_native_fixed_tau_folded_register_supported_gap.md), [five-digit example](physical_native_fixed_tau_five_digit_register.md), [all-clock Green-window instance](physical_native_fixed_tau_explicit_Green_window_pressure.md), and [unmarked shrinking-seam guards](physical_native_fixed_tau_shrinking_seam_guard_union.md).
