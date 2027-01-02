# Exact chart and true separated-branch gluing of the physical holonomy kernel

Continue exact kernel 6ac5d6e0 and orthogonal aperture Gram e178abca. This result identifies a COMMON input aperture bank on each true product chart, preserving the actual phase gauges. It is an exact geometric/cocycle statement, not an operator-norm estimate on the global signed root sum.

## Overlapping charts

A transition between actual product foliated charts has separated labels (u_C,v_C)=(a(u),b(v)); both are smooth enough one-dimensional orientation-preserving maps after fixing consistent leaf orientations. The area density transforms as ρ_Y=ρ_C(a,b)a'b'. The physical generating corner S_Y(u,v) is the four-corner rectangular increment of S_C at (a(u),b(v)) and (a(0),b(0)). The scalar corner C_f of 6ac is also exactly the four-corner increment of C_{f,C}, because it is the absolutely convergent sum of rectangular differences of f over all forward and backward dates. This follows by adding the four expressions termwise; the past and future differences along true common plaques converge. Both formulas are exact, not approximations near a chart overlap.

Consequently, for Θ_C=2πεN S_C+C_{f,C} and K_C=√(Nρ_C)e^{iΘ_C}, the actual centered kernel of Y is
K_Y(u,v)=√(a'(u)b'(v)) e^{-iΘ_C(a(u),b(0))}e^{-iΘ_C(a(0),b(v))}e^{iΘ_C(a(0),b(0))} K_C(a(u),b(v)).
Thus separated coordinate unitary changes and one-variable phase multiplication, with fixed common scalar, identify every centered Gram B_Y with the stable-label conjugate of K_C*1_{a(U_Y)}K_C. The right pure-v gauge is important; a pure-u gauge cancels in K_Y* K_Y. This statement remains true with the literal hard aperture transported, not merely its area or shape. It proves common chart aperture bank, but the apertures a(U_Y) and stable dilation branches still vary with Y.

## Genuine mapping branches and scalar transport gauges

For any true F^d branch from product chart C to D, the separated labels (a(u),b(v)) need not be linear. Area preservation gives
ρ_D(a(u),b(v))a'(u)b'(v)=ρ_C(u,v).
It follows by double integration that
S_D(a(u),b(v))−S_C(u,v)=A(u)+B(v)+c
with actual one-variable functions. The same separation holds for the scalar corners: the mixed rectangular increment of C_D(a(u),b(v)) equals that of C_C(u,v), from exact reindexing all integer dates of the corner sum. Thus the kernel covariance holds on the actual branch domains, before any choice of phase fits.

To identify true scalar phase gauges, define
g_C^u(u,v)=S_f((u,0),(u,v))−U_f(X_C,(u,0)),
g_C^s(u,v)=−U_f((0,v),(u,v))+S_f(X_C,(0,v)).
Both are actual stable/unstable holonomy sums; the extra terms are respectively pure-u and pure-v. By definition g_C^u−g_C^s=C_{f,C}. Using the exact stable covariance of 6ac, P_df(z)+g_D^u(F^dz)−g_C^u(z) is independent of v on the genuine branch: compare z to the point (u,0) on its stable plaque and use additive stable holonomy from the fixed D axis to their two outputs. The opposite unstable covariance gives P_df(z)+g_D^s(F^dz)−g_C^s(z) independent of u. Denote the two resulting functions α_f(u),β_f(v). Their difference is exactly C_D(F^dz)−C_C(z), with no separate root phases.

For the geometric connection choose the local primitives θ_C^u=−∂u S_C du and θ_C^s=∂vS_C dv (both have curvature ρ_C du∧dv and differ by dS_C). They differ from the actual physical connection on a simply connected branch chart by exact forms, since their curvatures agree. In these gauges the actual prequantum action differential on a true branch is F^{d*}θ_D−θ_C. By the geometric separation above it is −A'(u)du in the unstable gauge and B'(v)dv in the stable gauge. The two scalar differences differ by S_D(F^dz)−S_C(z), including their common calibration by the physical lift; deck terms and overall branch phase come from evaluating the same original gauge at one genuine point rather than fitting arbitrary constants. The sign of scalar f in the transfer must match the inverse short phase of the actual rotor (−P_df in 6ac). Combining exactly these geometric and scalar gauges yields Θ_D(F^dz)−Θ_C(z)=θ_s(v)−θ_u(u) for two true one-variable branch phases with the physical global branch scalar.

Let J_a,J_b be the actual one-dimensional weighted coordinate transformations (J_a g)(a(u))=a'(u)^{-1/2}g(u), etc., as partial isometries between their true intervals. The exact kernel identity is
J_a* K_D J_b=e^{-iθ_u(u)} K_C e^{iθ_s(v)}
on the actual rectangular branch domains. Equivalently L_u* K_D L_s=K_C there, for L_u=J_a e^{-iθ_u}, L_s=J_b e^{-iθ_s}. This is algebraic on the actual integral kernels and genuine intervals. It does NOT assert K_C itself is unitary or that branch cutoffs extend it to an unrestricted chart.

## Remaining global obstruction

A Markov branch has expanding unstable map with disjoint input strips but typically overlapping unstable output intervals across branches, and contracting stable map with disjoint output strips but overlapping stable input intervals. Even though each L_u,L_s on a single branch is an actual weighted partial isometry, their sums need not be contractions: cross terms from the overlapping side remain. One cannot infer orthogonality of all terminal roots from orthogonality of the calendar aperture strips at a fixed terminal root. To use the above branch intertwiners in an actual critical d≈2L signed bound, a global phase-preserving gluing over the deck/Markov branches (with true masks) must yield a bounded collective Fourier operator or cancellation of the cross terms. No such estimate follows from chart covariance alone. The result gives explicit common gauge and aperture framework for attempting it without artificial phase calibration.
