# Arbitrary separated reconnection permutations in fixed polygon action cells

**BGS-TRACE-604.** 12 December 2026. Uses (A) [the exact intrinsic action chart](physical_native_four_switches_intrinsic_cell.md), (B) [the natural intrinsic two-encounter cell](physical_native_natural_intrinsic_cell.md), and (C) [the growing separated transposition theorem](physical_native_many_separated_transpositions.md). The new step treats arbitrary cycle lengths, including the three-encounter and all higher permutations. Nothing here asserts that the chosen cells exhaust the trace.

## 1. Statement

Use the original pinned \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), \(\tau=10^{-80}\), the actual odd-\(N\) rooted geometric coefficients \(\beta\), \(a_*N\le m\le b_*N\), \(r=(2\pi N)^{-1/2}\), \(h=r^2\). Choose \(S\ge2,\ S^2\log N=O(N)\), \(J=\lceil C_* S\log N\rceil\), \(L=20J\), \(C_*\) sufficiently large and independent of \(S\). Use (C)'s good-source rule, gap condition \(\ge L\), and labeling by the lexicographically least **midpoint** of the source arcs. Now allow every number of cuts \(2\le n\le2S\), not necessarily even.

Let \(c(i)=i+1\bmod n\). For any fixed-point-free permutation \(\sigma\) of the \(n\) cut labels with \(\sigma c\) a single cycle, concatenate the source arcs in the cyclic target order \(\sigma c\): after arc \(I_i=[a_i,a_{i+1})\) follow \(I_{\sigma(i+1)}\). Thus the jumps are \(a_i\to a_{\sigma(i)}\). We call the cycles of \(\sigma\) **encounters**; the target has just one cycle. Take its true nearby periodic shadow. Keep distinct primitive orbits only.

Within each encounter of length \(q\), write \(z_0,\ldots,z_{q-1}\) for the corresponding source positions in \(\sigma\)-order, starting at its least label. Require the positions to be in the fixed small product neighborhood of \(z_0\) used in (A). Use the normalized chart \(\Psi=\Psi_{z_0}\) from (A) §2, so \(z_i=\Psi(u_i,v_i)\), \(u_0=v_0=u_q=v_q=0\). Put
\[
 R_i=\Psi(u_{i+1},v_i),\quad
 \alpha_i=U(z_0,\Psi(u_i,0)),\quad
 j(u,v)=\int_0^u\int_0^v\rho(s,t)\,dt\,ds,\quad
 J_i=j(u_i,v_i)-j(u_{i+1},v_i)
\tag{1}
\]
with \(U\) the signed intrinsic unstable length of (B), and \(\rho\) the area density in this chart. In particular \(\alpha_0=\alpha_q=0,\ J_0=0\). Impose the **unweighted polygon cell**, for fixed \(d>0\),
\[
 \begin{split}
 &|\alpha_i|\le4d r\quad(1\le i<q),\qquad
                d r\le|\alpha_1|\le4d r,\\
 &d r\le |\alpha_i-\alpha_{i+1}|\le 2d r,\qquad
          |J_i|\le\pi h\quad(1\le i<q).
 \end{split}                                                     \tag{2}
\]
No derivative or measured quantum amplitude is used in the test. Each \(J_i\) is the true oriented symplectic area of one rectangle, with stable sides on \(u_i,u_{i+1}\) and opposite unstable sides on \(v_i,0\). The jump closing the horizontal sequence may need more width than a factor of two: three nondegenerate signed increments summing to zero cannot all have magnitudes in \([d,2d]\) except on a null boundary. The upper factor 4 remains strictly below the one-step expansion 5. For \(q=2\) the cell is exactly (B) (1).

Let \(T_{n,\sigma}\) be the complex ordered pair sum of \(\overline{\beta(p)}\beta(q_{\rm target})\) on this family, counting both roots freely, or equivalently using \(m^2\) on unrooted pairs. Define \(T_{n,\sigma,\mathrm{abs}}\) with termwise magnitudes and \(T_{n,\sigma,+}\) with \(|J_i|\le\pi h/2\) at every wall instead. No interval weights are inserted.

**Theorem.** No ordered orbit pair is multiply represented across the allowed \(n,\sigma\), up to root choices. Uniformly in the stated regime,
\[
 \begin{split}
 \sum_{n,\sigma}|T_{n,\sigma}|&=O(N^{2/5}),\\
 \sum_{n,\sigma:\,\exists\,q\ge3}|T_{n,\sigma}|&=O(N^{1/5}),\\
 \sum_{n\ge5,\sigma}|T_{n,\sigma}|&=O(N^{-1/5}).
 \end{split}                                                     \tag{3}
\]
With the critical derivative argument in (B) §7, the three upper bounds improve to \(O((\log N)^6),\ O((\log N)^4),\ O(N^{-1}(\log N)^{12})\), respectively. These are sums of magnitudes of the **signed topology subtotals**, not the termwise magnitudes. In particular (3) does not rely on cancellation between the three-encounter and two-transposition classes.

If \(q_1,\ldots,q_b\) are the lengths of the cycles of a given \(\sigma\), define \(\mathcal R_q\subset\mathbb R^{q-1}\) by (2)'s horizontal inequalities with \(\alpha_i/r=t_i\), \(t_0=t_q=0\), and
\[
 C_q=\int_{\mathcal R_q}\prod_{i=1}^{q-1}
                           \frac{dt_i}{|t_i-t_{i+1}|}.
\tag{4}
\]
For \(nL\le m\) the uniform leading coefficients are
\[
 \begin{split}
 T_{n,\sigma,\mathrm{abs}}&=(1+o(1))\frac{m^2}{n}
 \binom{m-nL+n-1}{n-1}\prod_{j=1}^b\frac{C_{q_j}}{N^{q_j-1}},\\
 T_{n,\sigma,+}&=(1+o(1))\frac{m^2}{n}
 \binom{m-nL+n-1}{n-1}\prod_{j=1}^b\frac{C_{q_j}}{(\pi N)^{q_j-1}} .
 \end{split}                                                     \tag{5}
\]
The second statement is complex, in particular positive at leading order. One has \(C_2=2\log2\), \(C_3=2(\log2)^2\); for \(q=3\) the two successive increments have the same sign except on a null boundary. In general \(c_0^q\le C_q\le C_0^q\) for positive constants independent of \(q\). For the upper bound integrate in the triangular increments ignoring the compactness and closing tests. For the lower bound choose the successive horizontal coordinates from the last to the first, alternating \(1.5d\) and \(0\) with the final first coordinate \(3d\) instead of \(0\) if necessary. Then the successive increments have absolute value \(1.5d\), the closing coordinate lies strictly inside the allowed annulus, and every coordinate can vary independently by \(d/10\). This gives a product lower bound.

For \(S\) fixed the gaps need only be large multiples of \(\log N\). For \(S=\max(2,\lceil\sqrt{b_*N/(40C_*\log N)}\rceil)\) all feasible \(n\) with the common gap \(L=O(\sqrt{N\log N})\) are included. The proof does not allow arbitrarily large orders with just a fixed logarithmic gap.

## 2. A polygon action, including the deck phase

On (2) all \(|u_i|,|v_i|\le C_d r\) uniformly in \(q\). Indeed \(d\alpha/du=1+O(|u|)\) on the horizontal axis by (C) §4. Also
\[
 \partial_{v_i}J_i=\int_{u_{i+1}}^{u_i}\rho(s,v_i)\,ds,
 \quad |\partial_{v_i}J_i|\asymp |u_i-u_{i+1}|\asymp r .
\tag{6}
\]
The last comparison uses (2), and \(\rho\in[1/2,2]\). The area variable ranges over the full interval \([-\pi h,\pi h]\) for each allowed horizontal choice within the fixed neighborhood when \(N\) is large. Thus (6) also bounds \(|v_i|\) as asserted. All walls have uniform polynomial Hölder cost on slight enlargements and positive strip volume \(O(C^q\varepsilon)\) for any one scaled wall of thickness \(\varepsilon\), even ignoring the other walls except the corresponding nondegeneracy and the fixed compact neighborhood. More directly for the horizontal walls use the bounded derivative of \(\alpha\); for the area wall use (6) with the horizontal bounds slightly enlarged, which suffices for atoms meeting the cell.

The incoming endpoint and outgoing start of each jump now have scaled unstable difference in absolute value between \(d-o(1)\) and \(4d+o(1)\) in either endpoint frame. Indeed the affine component is \(\alpha_{i+1}-\alpha_i+O(r^{1+\gamma})\), \(\gamma=4/5\). The \(i=0\) jump uses precisely the closing width in (2). Therefore (C) §2 identifies every switch even across different counts and permutations: the one-date expansion exceeds the upper factor 4. The adjacent offsets differ since \(\sigma\) has no fixed points. The incoming endpoint and outgoing start at every identified switch determine the full **directed** permutation. The midpoint rule fixes all labels. This also proves distinctness of the target from a rotation of the good source and the counting convention of (3)–(5).

Because a cycle can have length greater than two, the direct chords no longer cancel in opposite pairs. Here is the full holonomy argument instead. Write \(e_N(s)=\exp(2\pi iNs)\) and \(\lambda_1=p\,dq\). On the plane the lifted one-step generating function \(G(z)\) satisfies \(dG=F^*\lambda_1-\lambda_1\). In the torus line chart use transition \((z,\zeta)\mapsto(z+(b,d'),e_N(d' q)\zeta)\). These transitions compose because \(N\) is an integer. The one-step lift \((z,\zeta)\mapsto(Fz,e_N(G(z))\zeta)\) is well defined by odd_trace_and_algebraic_rigidity.md (9.2): for \(L_{\rm cat}(b,d')=(a,c')\), the term \((c'a-d'b)/2\) is an integer as \(L_{\rm cat}\equiv I\bmod2\). Parallel transport along a path is \(e_N(\int\lambda_1)\) in a lift, consistent with the transitions. The complete closed-orbit scalar is \(e_N(\sum G-n_p q_0)\), exactly (9.3), (9.6) combined at odd \(N\). This checks that the bundle calculation is on the physical lattice branch.

Let \(z_t^{\rm ref}\) be the reordered source sequence, \(y_t\) the true shadow, \(P_t\) the small path from \(z_t^{\rm ref}\) to \(y_t\). The ratio of the two one-step transports, after identifying fibres by the \(P_t\), is transport along \(F P_t\) followed by the reverse of \(P_{t+1}\), from \(F z_t^{\rm ref}\) to \(z_{t+1}^{\rm ref}\). This follows by integrating \(dG\) along \(P_t\). Multiplying over all dates cancels the comparison fibres; the source transports occur each exactly once even after permutation. At non-jumps these are small closed loops. At jumps the paths connect the specified source positions, closing in **cycles of \(\sigma\)**. In each such cycle all endpoints are now in one small common chart. There is no assumption that the direct chords themselves have zero signed area.

Use the central collars \(H_0=\lceil100S\log N\rceil\) of (C) §3 to replace the nearby tracking paths by the isolated infinite shadows. The four-switch argument there uses only the number of separated switches, not the pairing, and the same bounds \(C(m+nH_0)5^{-H_0/2}\) in scalar sums and \(CN(m+nH_0)5^{-H_0}\) in scaled action apply. For the action one can subtract the direct chord at each jump **without dropping it**: the residual is a smooth triangle and a smooth small-loop bend, and the same chords are added back on both the finite and infinite sides. In the infinite paths replace the negative-date tracking chords by unstable segments and the nonnegative ones by stable segments. Small-loop areas of the replacement differences telescope by symplecticity, with vanishing ends. Each jump contributes the full path \(z_i\to R_i\to z_{i+1}\) along the two leaves. The whole contribution is the integral around this \(2q\)-sided polygon, irrespective of self-intersection. In the chart, \(\lambda_1\) differs from \((\int_0^v\rho(u,t)\,dt)\,du\) by an exact form. Hence the action of this encounter is precisely
\[
             \sum_{i=0}^{q-1}\int_{u_i}^{u_{i+1}}
                             \int_0^{v_i}\rho(s,t)\,dt\,ds
                 =-\sum_{i=1}^{q-1}J_i .
\tag{7}
\]
The only approximation in (7) for the finite configuration is the already bounded isolation error. The previous opposite-jump case is its \(q=2\) specialization.

## 3. Exact row separation for every scalar correction

For any Hölder observable \(f\), let \(D_f(u,v)\) be the **paired** four-corner observable of (A) (5), with base \(z_0\) and partner \(\Psi(u,v)\). Thus its summand at date \(t\) is
\[
 f(F^t\Psi(u,0))+f(F^t\Psi(0,v))-f(F^tz_0)-f(F^t\Psi(u,v)).
\]
The scalar difference of the \(q\) isolated jumps is exactly
\[
 D_f^{(q)}=\sum_{i=1}^{q-1}
              [D_f(u_i,v_i)-D_f(u_{i+1},v_i)] .                 \tag{8}
\]
Indeed at each date the right side equals \(\sum_i[f(F^t R_i)-f(F^t z_i)]\): the horizontal-axis terms telescope in the sum over the cycle and the other unwanted terms cancel. This is the scalar difference for the isolated jumps because at positive dates the outgoing partners permute the same set of points. All series converge absolutely when grouped as above by hyperbolic tracking. The \(i=0\) summand vanishes since \(v_0=0\). For \(f=\phi\), the four-corner holonomy identity of (A) (7) gives \(D_\phi(u,v)=\log\rho(u,v)\) in this normalized chart.

Put \(f_h=p_h-p_0\), \(\theta_h\) as in (A) §4, and \(A_N(u,v)=\tfrac12D_{f_h}(u,v)+iD_{\theta_h}(u,v)\). Then
\[
 \|A_N\|_\infty\le C(h r^\gamma+h^2\log N)
\tag{9}
\]
on the uniformly small rectangles by (A) (13), taking \(\gamma=4/5\). The local factor of the physical ratio \(\overline{\beta(p)}\beta(q_{\rm target})/e^{S_m p_h(p)}\) is
\[
 K_q=
 \prod_{i=1}^{q-1}
     e^{-iJ_i/h}
     \sqrt{\frac{\rho(u_{i+1},v_i)}{\rho(u_i,v_i)}}
     \exp[A_N(u_i,v_i)-A_N(u_{i+1},v_i)] .
\tag{10}
\]
It follows from (7), (8) and the **complete-period** \(p_0\) identity, exactly as in (A) (15). Its modulus is bounded by \(\exp(O(q r^{1+\gamma}))\) since
\[
                    \rho(u,v)=1+O(r^{1+\gamma})              \tag{11}
\]
on \(|u|,|v|=O(r)\) by (B) (4)–(5). This applies also at \(u_{i+1}\) with \(v_i\). Products over all encounters are thus uniformly bounded for \(n\le2S\). With the natural measure \(dm_0^{q-1}\) for the partners, the square root in (10) becomes \(\sqrt{\rho(u_i,v_i)\rho(u_{i+1},v_i)}\) against \(du_i\,dv_i\). In particular all **vertical** factors are separated at fixed horizontals. No rectangular independence of the true dynamical Gibbs measure has yet been used.

## 4. Positive Gibbs approximation by a bounded cellwise density

This subsection is essential for growing \(q\). A single relative \(O(N^{-2}\log N)\) replacement against the absolute mass of a whole \(q\)-cycle is not enough to obtain a power gain per rectangle when \(q\) is large. Nor is the exact equilibrium measure at \(h>0\) asserted to be absolutely continuous.

Use (C) §3, with \(n\le2S\) cuts and \(n\) midpoints, and centered word radius \(R_0=\lceil C_1 S\log N\rceil\). For all symbolic centered words \(w\) of that radius put
\[
 R_h(w)=\frac{\mu_h[w]}{\mu_0[w]},\qquad
 \widetilde\mu_h=R_h(w)\mu_0\quad\text{on }[w].
\]
The word comparison of (C) gives
\[
 |R_h(w)-1|\le C\big(S\log N/N^2+N^{-35S}\big)=:\epsilon_N.
\tag{12}
\]
The probability \(\widetilde\mu_h\) **agrees with \(\mu_h\) on every observation atom** at this radius. Its projection \(\widetilde\nu_h\) to the physical torus is absolutely continuous, of the form
\[
          d\widetilde\nu_h=(1+g_N)\,dm_0,\qquad
                            \|g_N\|_\infty\le\epsilon_N ,
\tag{13}
\]
since \(\mu_0\) projects to area and the two-sided measure inequalities survive projection. The function \(g_N\) need not have any regularity. Only this finite-resolution representative is used.

For each choice of labeled gaps and \(\sigma\), applying the estimates of (C) §3 gives
\[
 \sum_{p\ \mathrm{selected}}\overline{\beta(p)}\beta(q_{\rm target})
 = e^{mP_h}\left[\frac1n\prod_{\mathfrak c\ {\rm cycle\ of}\ \sigma}
                              I_{|\mathfrak c|,N}+O(N^{-20S})\right],
 \qquad
 I_{q,N}=\int 1_{\rm cell}K_q\,d\widetilde\nu_h^{\otimes q}.
\tag{14}
\]
The sum includes all source roots and one assigned target root. The same holds for the absolute or half-cell versions. For precision, the collars use \(100 S\log N\) dates, then the code radius \(C_1 S\log N\) is chosen to make each local factor and scaled wall oscillate by less than \(N^{-35S}\) on the localized atoms, and finally \(C_*\) ensures the independent product approximation of all joint words at relative precision \(O(N^{-30S})\). Each rectangle correction uses at most three positions and has Hölder cost \(N^{O(S)}\) after truncation. All constants in this local assertion are independent of \(q\). Summing over \(O(n)\) walls and factors, or over \(O(n^2)\) midpoint comparisons, is absorbed by the available margin. The positive strips are bounded by area using (6), and their relative comparison on all product words costs at most \(\exp O(S^2\log N/N^2)\). On arbitrary atoms one may use the same test approximants under \(\mu_h\) and \(\widetilde\mu_h\) because their word masses agree exactly. The midpoints then give \(1/n\) by independent exchangeability and the projected density. Bad sources, imprimitive targets, and geometric coding exceptions have the size-independent estimates of (C); the same shadow injectivity for a fixed permutation applies by undoing that permutation. The uniform product bound of §3 controls all these errors against the positive weight. No application of (13) to the full singular equilibrium law is made.

## 5. Vertical cancellation at every row

At fixed \(z_0\) and fixed horizontals \(u_1,\ldots,u_{q-1}\), each \(v_i\) occurs only in the corresponding row of (10) and the density for \(z_i\). Put \(D_i=|u_i-u_{i+1}|\). The vertical integral for that row in (14) is
\[
 \frac1{D_i}\int_{-\pi h}^{\pi h}e^{-iJ_i/h}\,B_i(J_i)\,dJ_i ,
\]
where \(v_i\) is determined by (6) and
\[
 B_i=\frac{\sqrt{\rho(u_i,v_i)\rho(u_{i+1},v_i)}}
              {\int_0^1\rho(u_{i+1}+t(u_i-u_{i+1}),v_i)\,dt}
   e^{A_N(u_i,v_i)-A_N(u_{i+1},v_i)}
   (1+g_N(\Psi(u_i,v_i))).
\tag{15}
\]
All statements about the density hold almost everywhere, sufficient by Fubini. By (9), (11), (12) one has \(B_i=1+O(r^{1+\gamma})\) uniformly: \(\epsilon_N=O(N^{-3/2}\sqrt{\log N})\) is smaller. Since the pure exponential integrates to zero on a full turn, each row costs at most \(C h r^{1+\gamma}/D_i\). The restrictions on the horizontals are independent of the \(J_i\). Integrate in the triangular increments \(u_i-u_{i+1}\) and use (6) so \(\int\prod_i du_i/D_i\le C^{q-1}\). Thus
\[
             |I_{q,N}|\le (C r^{3+\gamma})^{q-1}
                           =(C N^{-19/10})^{q-1},\quad q\ge3 .
\tag{16}
\]
For \(q=2\) use the stronger averaged translation estimate of (B), giving
\[
                         |I_{2,N}|\le C N^{-23/10}.             \tag{17}
\]
Indeed the two densities in (13) can be replaced by area for a cost \(O(\epsilon_N/N)=O(N^{-5/2}\sqrt{\log N})\), smaller than (17). Alternatively a single-pair observation at \(O(\log N)\) precision compares to the original \(\nu_h\) as in (A) (18). With critical derivative regularity, (11) improves to \(1+O(r^2\log^2 N)\) by (B) §7. Hence (16) improves to \((C N^{-2}\log^2 N)^{q-1}\), while (17) becomes \(O(N^{-5/2}\log^3 N)\) by that same section. The finite-resolution density error is still smaller.

For the positive mass or half-cell, (15) gives leading vertical integrals \(2\pi h/D_i\) or \(2h/D_i\), respectively, with relative errors \(O(r^{1+\gamma})\) even for the complex half-cell integral, since its normalized leading integral is a fixed nonzero constant. Along a normalized horizontal axis, \(\rho(u,0)=A(u,0)B_1(u,0)=1\). For its backward-contracting pair \(a,R\), the derivative comparison giving (A) (7) expresses the endpoint ratio of \(B_1\) by the ratio of unstable products along the backward orbit. Its logarithm is \(O(|u|)\) by Lipschitz \(\phi\) and geometric contraction. Thus \(d\alpha_i/du_i=A(u_i,0)=1+O(r)\) on the compact range, and \(D_i=|\alpha_i-\alpha_{i+1}|(1+O(r))\) by integration. The scaled horizontal domain is exactly (4). The total relative error on each cycle is \(\exp O(q r)-1\), in the sense of an absolute bound on the complex difference. The product over all cycles has relative error \(o(1)\) since \(n r=O(1/\sqrt{\log N})\). This proves the leading local coefficients of (5), even when the cycle lengths grow.

## 6. Counting all permutation cycles without a fixed-order loss

For each \(n,\sigma\) the number of ordered schedules including target rotations is
\(m^2\binom{m-nL+n-1}{n-1}\).
Combine with the factor \(1/n\) in (14); the source root is already summed. This yields (5), since \(e^{mP_h}=1+O(N^{-1})\) and the lower bounds on \(C_q\) make the additive errors negligible even relatively. With at most \(n!\) permutations the combined raw schedule count for this \(n\) is bounded by \(n m^{n+1}\), so all \(O(N^{-20S})\) errors together cost \(O(N^{-10S})\).

For specified cycle counts \(c_q\), \(\sum q c_q=n\), the number of allowed permutations is bounded by \(n!/\prod q^{c_q}c_q!\) before imposing the single target condition. Since the latter requires \(\operatorname{sgn}\sigma=1\), the integer
\[
                  E=\sum_{q\ge2}(q-1)c_q
\]
is even. In particular a single transposition is impossible. The binomial estimate and (14) thus give the following upper bound on the sum of magnitudes of signed subtotals, ignoring only the negligible errors:
\[
 C m \sum_{\substack{\{c_q\}\ne0\\ E\ {\rm even}}}
       \prod_{q\ge2}\frac{x_q^{c_q}}{c_q!},\qquad
 x_q=\frac{m^q |I_{q,N}|}{q}.
\tag{18}
\]
We may set \(x_q=0\) for \(q>2S\). This is an upper bound by nonnegative terms; it does not claim that every even permutation produces one cycle.

By (16)–(17),
\[
 x_2=O(N^{-3/10}),\qquad x_3=O(N^{-4/5}),\qquad
 x_q\le C^q N^{-4/5-(9/10)(q-3)}\quad(q\ge3).
\]
In particular \(x_*=\sum_{q\ge3}x_q=O(N^{-4/5})\), \(x_{**}=\sum_{q\ge4}x_q=O(N^{-17/10})\). The full sum in (18) is \(O(m(x_2^2+x_*))\); the sum with a longer cycle is \(O(m x_*)\). For \(n\ge5\), all cases are bounded by
\[
 C m (x_2^4+x_2^2x_3+x_3^2+x_{**})\exp(x_2+x_*).
\tag{19}
\]
Indeed with just transpositions there must be at least four, and with one 3-cycle and only transpositions there must be at least two transpositions by parity unless \(n=3\). All remaining cases are covered by the other two terms. This proves (3). In the critical version \(x_2=O(N^{-1/2}\log^3 N)\), \(x_3=O(N^{-1}\log^4 N)\), \(x_{**}=O(N^{-2}\log^6 N)\). Substituting these into the same expressions gives the three refined bounds. No implied constant in the final series is permitted to depend arbitrarily on the number of switches.

## 7. Scope and audit points

This is a full sum over **permutation types** at the indicated separation and inside (2), not over all close returns, all classical areas or all physical pairings. Each column has a hard full-turn interval in its true oriented area. The sum does not claim that amplitudes outside those intervals are small. In particular one cannot infer suppression of nearby unselected three-encounters from the full-period cell. The compact horizontal bound and nonzero annuli are part of the proof of once-counting. Directed polygons require (7), not cancellation of opposite chords. Likewise (13) is a finite-resolution auxiliary density, not a regularity claim about the equilibrium measure. These are the two steps that distinguish the present argument from simply extrapolating the transposition case.

## 8. Exact admissible cycle-type count and a directed sum formula

For prescribed counts \(c_q\), \(\sum q c_q=n\), the **exact** number of admissible \(\sigma\) is
\[
 \boxed{
 \frac{n!}{\prod_{q\ge2}q^{c_q}c_q!}
 \int_0^1\prod_{q\ge2}[(1-x)^q-(-x)^q]^{c_q}\,dx .
 }
\tag{cycle count}
\]
To see this take \(\sigma\) uniform on the conjugacy class and \(V={\bf1}^{\perp}\subset\mathbb C^n\). The proof in [the matching argument](physical_native_many_separated_transpositions.md) §4 uses only conjugacy invariance: the average \(k\)-th exterior power acts on \(\bigwedge^k V\) by its common trace \(\chi_k(\sigma)\) divided by \(\binom{n-1}{k}\). In the full permutation exterior basis a commuting matrix has no entries with \(|I\setminus J|\ge2\) by transposing two such elements, and the remaining off-diagonal entries are proportional to \({\bf1}\wedge\iota_{\bf1}\), which vanishes on \(\bigwedge^k V\). The determinant selector \(1_{\{g\text{ long}\}}=\det(I-g|_V)/n\) and \(\chi_k(c)=(-1)^k\) give the probability \(\sum_k \chi_k(\sigma)/[n\binom{n-1}k]\). Integrating the beta coefficients and using
\[
 \sum_k\chi_k(\sigma)t^k=\frac{\prod_q(1-(-t)^q)^{c_q}}{1+t}
\]
gives (cycle count). For odd \(E\) the integrand is antisymmetric about \(1/2\); for even \(E\) it is positive off that point and bounded by 1. This also establishes existence for every allowed even cycle type.

For the unbinned signed topology sum set \(P_n=\prod_{j=1}^{n-1}(1-(nL-j)/m)\) on feasible \(n\), zero otherwise. The local \(I_{q,N}\) in (14) depends only on the cycle size because the reference variables are independent under the representative law; the initial anchor is its least label, not a measured orbit-value ordering. The exact finite packing resummation up to the stated global error is therefore
\[
 \sum_{n,\sigma}T_{n,\sigma}
 =m e^{mP_h}\sum_{n=2}^{2S}P_n
 \int_0^1 [z^n]\exp\!\left(
   \sum_{q=2}^{2S}\frac{m^q I_{q,N}}q
               [(1-x)^q-(-x)^q]z^q
                      \right)\,dx+O(N^{-10S}).
\tag{packed sum}
\]
All coefficient extractions are finite here; the \(P_n\) are packing factors, not the pressure \(P_h\). This expression does not supply a nonzero value for the signed local integrals.
