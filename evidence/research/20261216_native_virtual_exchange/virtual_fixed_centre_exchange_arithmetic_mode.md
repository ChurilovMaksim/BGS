# Distinct-fixed-centre virtual exchanges carry an actual irrational odd-level mode

Literal \(\tau=10^{-80}\), zero character on odd \(N\), physical \(F=C_\tau L\), canonical \(m\in[5N/4,7N/4]\), \(w(m/N)=16(1-4|m/N-3/2|)_+^2\), normalization \(N^{-2}\). This is an evaluated **fixed-aperture** sector of the original distinct-primitive band, not a forward rearrangement of all source dates. Its complete sum over all ordered distinct fixed-centre pairs is nonconvergent in \(N\); its exact nonzero dimensional oscillation is small of order \(\tau\), but fixed. The rest of the form factor can cancel it. This does not claim nonconvergence of \(V_N\).

## V1. Physical set, exact count, and exterior

Name the four actual fixed points
\[
 P_0=(0,0),\quad P_1=(0,1/2),\quad P_2=(1/2,0),\quad P_3=(1/2,1/2).
\]
Their status follows directly from \(\nabla g=0\) and \(L(P_i)=P_i\) on the torus (there are exactly four by conjugacy). Use the same normalized local product charts and last-unstable sections \(B_{P_i,N}\) as the prior pinned short-imbalance sector, with \(R^2=3/5\), \(\delta=R/\sqrt N\), instantaneous multiplier \(\Lambda_i>5\), and \(\delta/\Lambda_i<|u|\le\delta,\ |s|\le\delta\). Require good primitive shores, with the established small fixed tolerance and \(J=C_J\log N\). Use time margin \(L_N=C_L\log N\) large relative to \(J\) and all coding precision.

On a rooted source \(x\), choose dates A,D with \(h=A-D\bmod m\) in \([L_N,\lfloor m/2-L_N\rfloor]\). Its arcs are one-step S at A, longer X=[A+1,D), shorter Z=[D,A); lengths \(1,g=m-h-1,h\). Require \(x_A\in B_{P_i,N}\), \(x_D\in B_{P_j,N}\) with \(i\ne j\). Delete the source one-step block, and insert the **true fixed point** \(P_j\) before Z on the target word \((P_j)\,Z\,X\). This is not a relinking of the deleted source site. Let \(y\) be that word's true periodic shadow, with its inserted date at \(t\bmod m\). All defects are \(O(\delta)\); the actual cyclic inverse/expansivity used in TRACE-594 §5 gives the unique rooted target. Include disjoint transposes and call the set \(\mathcal Q_m\).

The longer X on the target ends at \(t\), and its source-offset prediction is \(d_X=D-t\). Shorter Z starts at \(t+1\), ends at \(T=t+1+h\), and has offset \(d_Z=D-t-1=A-T\). Thus longer-minus-shorter is **+1**. Compare two descriptions of the same rooted pair by matching long overlaps, using source goodness and each long length at least \(L_N-O(1)\). Opposite-offset common runs have length \(<J\); matched longer and shorter offsets agree and respective end dates differ by \(O(J)\). The corresponding source shifts equal the target-end shifts by the displayed offset identities. For example between earlier t plus the one short date and later \(t'\), the old shorter and new longer overlap and compare consecutive source points near the old endpoint \(x_D\). Near T, the old longer and new shorter compare consecutive source points near \(x_A\). If the two times are at distance at most one, the same statement that they stay in the local fixed-point chart follows by direct Lipschitz propagation. Otherwise the comparisons force \(\operatorname{dist}(x_s,Fx_s)=O(\delta)\) in the entire controlled interior. The nondegenerate fixed points give \(\operatorname{dist}(x_s,\mathrm{Fix}F)=O(\delta)\), and successive visits stay near the same fixed point by separation and continuity, including the last true image. Thus exact normalized chart covariance forbids any nonzero slide with both unstable magnitudes in their last-exit annulus. It also identifies both fixed centers, not just their membership in the four-point set. The longer intervals in a putative inverse overlap macroscopically (both exceed \(m/2+L_N-O(1)\)), and inverse offsets have difference \(-1\), so direct and transpose are disjoint. Two distinct long offsets forbid a rotation of the good source as target.

For fixed schedule \(A,D,t,i,j\), the map to \(y\) is injective: the two long source tracks are recovered within \(O(\delta)\) from \(y\) and the missing one-step source date is constrained to the same fixed-point cell. Two hypothetical sources therefore stay close at every date, giving equality by expansivity. Bad-source weights cost \(O(N^{-20})\) per schedule as in TRACE-599 §7. Bad-target weights cost the same by injection and the bounded comparison of source and target weights proved in V2. Both shores good implies primitive at these clocks. There are exactly \(m^2(m/2+O(\log N))\) schedules for each \(i,j\); the root \(x\) is already counted by the periodic Gibbs sum.

These pairs are outside the earlier actual broad AP family because the latter has three distinct macroscopically long matching offsets. They are outside the previous centered short-residence broad family: an overlap would equate both long offsets and force its imbalance to be \(d=1\). Compare the endpoints of both matched long intervals across two descriptions, even with differing radii. Between earlier and later endpoint the controlled opposite-offset overlap again compares a d=1 source displacement, and its initial fixed neighborhood persists throughout by the same separation argument, with \(o(1)\) radii. Hence the respective centers at both joins must agree. The previous \(d=1\) fixed-point residence uses the **same** center at both joins, whereas here \(i\ne j\). The positive-vs-negative longer offset difference excludes opposite orientations. The higher-period short transfers have imbalance \(d\ge2\) and thus do not overlap this family either.

## V2. Replaced connection holonomy and physical two-block weight

Use the original connection convention of TRACE-768 §3 and TRACE-765 §B. In the p product chart choose a local line gauge with primitive \(\alpha_p=(\int_0^s q_p(u,r)\,dr)\,du\); \(d\alpha_p=-q_p(u,s)\,du\wedge ds\). This is possible on the single contractible chart. The parallel phase along a path is \(e(N\int\alpha_p)\). Exact area/axis covariance at the fixed point gives \(F^*\alpha_p=\alpha_p\) in the local transition (change variable by reciprocal scaling). Therefore the actual one-step lift has **constant** scalar on that transition, equal to \(e(NA_1(p))\) times the common physical normalization, by evaluating at the fixed point. This does not set the lift to identity; it retains the entire physical winding and kick phase of \(p\).

Let the source A labels at \(P_i\) be \((u,s)\), and the source D labels at \(P_j\) be \((v,z)\). The source longer arc departs from \(F x_A=(\Lambda_i u,\Lambda_i^{-1}s)\) in the \(P_i\) chart. The target longer arc departs (after the shorter arc) from \((\Lambda_i u,s)\), up to \(O(\delta5^{-\min(g,h)})\): use outgoing unstable and incoming stable pinning along the two long arcs in exact normalized charts, with the one true image at each incoming endpoint. The target inserted step starts after the longer arc at \((\Lambda_j^{-1}v,z)\) in the \(P_j\) chart (its incoming stable comes from old D), and ends at \((v,\Lambda_j^{-1}z)\) (its outgoing unstable goes to the shorter arc). The target short transition stays in the \(P_j\) chart, and the original deleted transition stays in the \(P_i\) chart.

For each long arc compare the two prequantum transports with stable-first comparison paths at departure and arrival. This is an **exact branch comparison**: the image of the departure path under the common long iterate is the corresponding stable-first arrival path. To justify the local path claim, in the successive source-centred charts the departure rectangle joining source and true target has the two relative coordinates bounded by their full endpoint separations; each intervening step is exact separated reciprocal scaling, and each transformed rectangle remains inside the uniform small chart because the true target tracks the source there. Hence the image stays on the validated short stable and then unstable arcs at the arrival, without wrapping. Changing to the \(P_i,P_j\) endpoint charts preserves order of those leaves. Connection covariance expresses each ratio as arrival comparison transport divided by departure comparison transport. The departure connectors are stable apart from exponentially small unstable errors, so their phase in \(\alpha_p\) is negligible. Arrival connectors supply before the two local replacements the integrals
\[
 j_{P_i}(\Lambda_i u,s)-j_{P_i}(u,s),\qquad
 j_{P_j}(\Lambda_j^{-1}v,z)-j_{P_j}(v,z),
\]
where \(j_p(U,S)=\int_0^U\int_0^S q_p(a,b)\,db\,da\). These coincide with the stable-first sign convention; simultaneously conjugating the whole action has no effect after transpose. Dividing the target short lift by the original short lift leaves the constant \(A_1(P_j)-A_1(P_i)\). Thus the actual prequantum difference is this **global** fixed-point action difference plus the displayed two local terms, up to \(O(\delta^2 5^{-\min(g,h)})\), modulo one. The local leading part is \((\Lambda_i-1)us+(\Lambda_j^{-1}-1)vz\), with error \(O(\delta^{5/2})\). No relation asserting zero winding between \(P_i,P_j\) was used.

The unstable-product ratio \(\Lambda_m(y)/\Lambda_m(x)=\Lambda_j/\Lambda_i+O(\delta^\gamma)\) follows from the Hölder log unstable multiplier, geometrically decaying comparison differences on each long arc, and the replaced fixed-point-near one-step log multiplier. The implicit physical scalar angles agree up to \(o(1)\): the two long comparisons have summable Hölder errors and the one replaced site is handled by the uniform \(O(N^{-1})\) bound on its first physical subprincipal jet (TRACE-599 §4). TRACE-113 §2(4), with the exact per-root transverse terms retained and the uniform relative form in the physical primitive diagonal expansion §1(3)–(4), supplies the actual coefficients at \(m\asymp N\). Thus
\[
 \overline\beta(x)\beta(y)=\rho_m(x)\sqrt{\Lambda_i/\Lambda_j}\!
  \left[e\!\left(N[A_1(P_j)-A_1(P_i)+(\Lambda_i-1)us+(\Lambda_j^{-1}-1)vz]\right)+o(1)\right]
\tag{V1}
\]
uniformly on the selected set. This uses the exact long-time trace representation, not a short-time approximation promoted to the Heisenberg band.

The two marked true source dates are A and D. TRACE-594 §3(9) at sufficiently large logarithmic centered words gives their relative periodic Gibbs product under \(\rho_m\), with stationary area. Hard cell halos and finite mode errors cost negligible positive measure at adjustable polynomial precision, exactly as S4 of the earlier short-imbalance proof. Their joint mark mass is \(O(N^{-2})\) per schedule so the error in (V1) is relative to that scale. The physically rescaled local integrals at the two cells are \(J_{\Lambda_i}(\Lambda_i-1)\) and \(J_{\Lambda_j}(1-\Lambda_j^{-1})\); \(J\) is the same sine-integral function at \(R^2=3/5\) as in short-imbalance S1. Define real
\[
 F(\lambda)=\sqrt\lambda\,J_\lambda(\lambda-1),\qquad
 G(\lambda)=\lambda^{-1/2}J_\lambda(1-\lambda^{-1}).
\]
The two root anchors, O(m) timing choices and already-counted source root sum, after \(N^{-2}\) normalization and clock summation including transposes, give exactly \(2(1/2)\int t^3 w(t)\,dt=363/40\). Therefore the complete distinct-centre sector is
\[
 W_N(\mathcal Q_m\sqcup\mathcal Q_m^\top)
 =\frac{363}{40}\Re \sum_{i\ne j}
      F(\Lambda_i)G(\Lambda_j)e(N[A_1(P_j)-A_1(P_i)])+o(1),
\tag{V2}
\]
where the left notation includes the full canonical sum over m.

## V3. Literal actions and fixed-point unstable data

In the integer-deck gauge of TRACE-768 §3 the return phase for a lift with winding \(n=(n_q,n_p)\) is \(e(N[S(Q,q)-n_p q])\), where \(dS=P\,dQ-p\,dq\). For \(L=(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix})\), this gives \(S(Q,q)=(2Qq-3Q^2-3q^2)/8\) up to common scalar. Direct substitution into the four actual fixed points, with \(Q=q+n_q\), gives respectively \(0,1/2,-1/4,-1/4\) modulo one. In detail the windings are \((0,0),(-2,1),(1,-1),(-1,0)\), and the unreduced S values are \(0,-3/2,-3/4,-1/4\). The deck term contributes \(+1/2\) only on the third point. The kick flow fixes each point even on its lifted orbit since \(\nabla g=0\), and its connection-preserving generator \(iNg-\nabla_X\) adds \(\tau g(P_i)/(2\pi)\) in action turns. The values of \(g\) are \(9/10,9/10,-11/10,-11/10\). Hence exactly
\[
 A_1(P_i) = (0,1/2,-1/4,-1/4)_i+\tau g(P_i)/(2\pi)\pmod1
\tag{V3}
\]
with one common shift omitted. The ordinary odd sign is already included in the TRACE-768 connection/deck agreement; do not insert an extra \(n_q n_p/2\) into (V3).

There is also a simple exact formula for the unstable multipliers. With \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\), \(r''(0)=392\pi^2,r''(1/2)=8\pi^2\). At the four fixed points the literal \(g\) has Hessian \(\mathrm{diag}(\pi^2 c_i,0)\) because the r factors and their first derivatives vanish and the \(r(q)\sin2\pi q\) term has zero second derivative there. The coefficients from \(g\) are
\[
 (c_0,c_1,c_2,c_3)=(-19606,-19594,24306,24894)/125.
\]
Use \(X=-J\nabla g/(2\pi)\) to obtain the exact kick derivative \(\begin{pmatrix}1&0\\ \pi c_i\tau/2&1\end{pmatrix}\), nilpotent exponent at a stationary point. Thus \(T_i=\mathrm{tr}\,D F_{P_i}=6-2\pi \tau c_i\) and \(\Lambda_i=(T_i+\sqrt{T_i^2-4})/2\). All \(\Lambda_i\) lie within \(10^{-20}\) of the bare \(\lambda_*=3+\sqrt8\); crucially \(\Lambda_0>\Lambda_1\) and \(\Lambda_0-\Lambda_1> (576/1000)\tau\), since \(T_0-T_1=2\pi\tau(12/125)>0.576\tau\) and \(d\Lambda/dT>1\).

## V4. Explicit nonconstant odd-level mode

Set \(F_i=F(\Lambda_i),G_i=G(\Lambda_i)\), \(\kappa=-1/4-\tau/\pi\). By (V3), the low pair i=0,1 has exact opposite phase at all odd dimensions, the high pair i=2,3 has equal phase, and the high-vs-low phase relative to i=0 is \(e(N\kappa)\). Summing **all 12** ordered distinct center choices in (V2), not selecting a sign of their phase, gives
\[
 W_N(\mathcal Q_m\sqcup\mathcal Q_m^\top)
 = \frac{363}{40}\left[B+\Theta\cos(2\pi N\kappa)\right]+o(1),
\tag{V4}
\]
where
\[
 \begin{split}
 B&=-F_0G_1-F_1G_0+F_2G_3+F_3G_2,\\
 \Theta&=(F_0-F_1)(G_2+G_3)+(G_0-G_1)(F_2+F_3).
 \end{split}
\]
The separate equal-action \(P_2,P_3\) pair contributes the second part of B (a constant near \(-0.78646\)), but (V4) deliberately keeps its other compensating fixed-point pairs and the cross mode.

The elementary outward interval replay bgs_20261216_virtual_fixed_transfer_mode_interval_replay.js certifies uniformly \(\lambda\in\lambda_*+[-10^{-20},10^{-20}]\):
\[
 -.104<F<-.101,\quad .420<G<.423,\quad
 -.029<F'<-.026,\quad -.031<G'<-.027.
\]
It differentiates both Si endpoints exactly and evaluates their sine factors by outward-bounded Taylor arithmetic and the certified \(\pi\) interval. Accordingly, letting \(\Delta_\lambda=\Lambda_0-\Lambda_1>0\), the first cross product is at most \(-.026(.840)\Delta_\lambda\), the second is positive but at most \(.031(.208)\Delta_\lambda\). Thus \(\Theta\le-.015392\Delta_\lambda<-.015\Delta_\lambda<0\), and the oscillatory amplitude \((363/40)|\Theta|\) is strictly greater than \(0.078408\,\tau\). All intervals are on exact sine-integral expressions; the replay is not a finite-\(N\) spectrum or an asymptotic proof.

Since \(\tau\) is nonzero rational, \(\kappa\) is irrational by irrationality of \(\pi\). Along the odd dimensions the \(e(N\kappa)\) are dense on the circle. Therefore the exact selected signed sector's \(\limsup-\liminf\) is \((363/20)|\Theta|>0.156816\tau\); no numerical onset is claimed. Equivalently its canonical odd-dimensional Fourier mean at \(\kappa\), after demodulation by \(e(-N\kappa)\) over odd \(X<N\le2X\), converges to \((363/80)\Theta\ne0\) by geometric summation and the uniform-asymptotic (V4). If the full \(V_N\) has a limit, its complementary actual orbit sector must cancel this mode exactly in that mean. This gives a concrete finite topology and phase character that an all-orders proof must handle. It is not a theorem that only unbounded combinatorics can supply the complementary mode, nor a counterexample to the full BGS limit. No tracked files modified.
