# Local actual mixed scalar Fourier strip FUP with moving spectator centers: exact disjoint-signature factorization and robust perturbative extension

**Native conditional local result.** The balanced fast-coordinate strip estimates proved earlier required uniformly negligible spectator contributions or spectator-independent strip centers. Here nontrivial spectator-dependent centers are allowed, even merely measurable/singular. There is an exact Fourier factorization if the forward strip center depends on a set of spectator coordinates disjoint from those on which the backward center depends. Small remaining interactions are controlled through a separated exponential expansion in operator norm. We state and verify a sufficient terminal-spread condition for the actual four physical affine leaf bands, using exact structural covariance and true inverse leaf Hölder modulus, not smoothness of structural h. This is a local scalar-coordinate Fourier estimate, not the global true squeezed-frame or monitored norm estimate. Arbitrary box capture and overlapping significant spectator sets remain open.

## 1. General spectator-dependent strips, exact unitary phase when dependencies separate

Work in ordinary Euclidean canonical coordinates (q_f,q_s) and (p_f,p_s), with h>0 and d−1 spectators. The physical incoming momentum sign reflection is absorbed into the prescribed center functions; the Fourier pairing is the ordinary canonical dot product. Let X,Y be any measurable subsets of strips
\[
 |q_f-f(q_s)|≤d_q,\qquad |p_f-g(p_s)|≤d_p,
\]
with bounded real measurable f,g on the relevant spectator domains. There is no smoothness assumption. Shifting q_f=f(q_s)+u, p_f=g(p_s)+v is an exact measure-preserving coordinate change by Fubini (no derivative Jacobian required). Enlarge to whole u,v intervals and the relevant spectator domains, which is harmless for an upper operator-norm bound. The ordinary semiclassical Fourier kernel phase becomes
\[
 q_s\cdot p_s+f(q_s)g(p_s)+u g(p_s)+v f(q_s)+uv .\tag{1}
\]
For every fixed u,v the last three terms are unit-modulus input/output multipliers and a scalar; they do not affect the spectator operator norm.

Suppose f=f_A(q_A), g=g_B(p_B) with disjoint spectator index sets A,B. The spectator oscillatory phase q_s·p_s+ f_A(q_A)g_B(p_B) defines an EXACT unitary on the full spectator L² space: partial Fourier transform in coordinates A and the unused spectator set C; multiply by exp(i f_A(q_A)g_B(p_B)/h), a unit modulus function in these mixed (already transformed q_A, still p_B) variables; then Fourier transform in B. This is unitary composition, no differentiability or mixed Hessian assumption. Arbitrary spectator domain restrictions are norm at most one. For each fixed (u,v) the spectator block in (1) therefore has norm ≤1; the remaining normalization is (2πh)^−1/2 and scalar integral over u,v. The operator-valued Schur bound or scalar Cauchy over intervals gives
\[
 ||1_X\mathcal F_h^{-1}1_Y||\le {2\sqrt{d_q d_p}\over\sqrt{2\pi h}} .\tag{2}
\]
Empty A or B is allowed. This is a genuinely variable-center result and permits arbitrary spectator entanglement.

For f=f_A+e and g=g_B+d with residual real measurable e,d, write the extra phase over the preceding exact unitary as e(q_s)g_B(p_s)+f_A(q_s)d(p_s)+e(q_s)d(p_s). Expand each of the three bounded exponentials in its absolutely convergent separated power series; each term acts by left and right multiplication on the exact disjoint-signature spectator transform. Thus its op norm is at most
\[
 \exp M_h,\qquad M_h=h^{-1}(\|e\|_\infty\|g_B\|_\infty+\|f_A\|_\infty\|d\|_\infty+\|e\|_\infty\|d\|_\infty).\tag{3}
\]
All sums converge in operator norm by this majorant; arbitrary domains may be treated by bounded measurable extensions followed by multiplication projections. The side phases in u,v use the actual f,g, not their truncations. Consequently (2) holds multiplied by exp(M_h). In particular residual center errors need not be smaller than the strip widths, only make the products in (3) O(h). For a pure bounded center perturbation argument this is strictly stronger than freezing all centers. It does NOT prove a uniform norm for arbitrary overlapping nonsmooth center dependencies with M_h unbounded.

## 2. Application to actual moving affine structural scalar bands

Use the actual exact nonstationary symplectic leaf charts of SHA08c34eac and uniform affine covariance of SHA7e4fc1f4, with moving middle centers on the zero signed structural relation. Fix one distinguished physical endpoint f, and choose signed clocks t_±=O(log N) with actual cumulative expanding products A_{i,±}. Write h=(2πN)^−1. Assume
\[
 h A_{f,+} A_{f,-}\ge c>0,\qquad \lambda^{t_+}\delta_N+\lambda^{t_-}\delta_N\to0,\quad \delta_N=N^{-11/20}.\tag{4}
\]
These are local branch conditions, not assertions about arbitrary surviving states. Work in a local canonical affine product coordinate box, with forward coordinates q_i and backward ordinary p_i (physical stable parameter η_i p_i in conjugate representation). Assume all its terminal ranges A_{i,+}|q_i| and A_{i,-}|p_i| are in the common small macro interval of the corresponding actual affine leaf charts. Let A,B be disjoint subsets of spectator indices such that every omitted spectator has negligible terminal range in the appropriate sign:
\[
 \max_{i\ne f,\ i\notin A} A_{i,+}\sup|q_i|\to0,
 \qquad \max_{i\ne f,\ i\notin B} A_{i,-}\sup|p_i|\to0 .\tag{5}
\]
No assumption is made that the retained ranges vanish; they can be order one chart scales. This is possible, for example, if different secondary-fast endpoints are significant in the two competing directions. It does not cover the case of the same additional significant spectator in both signs.

Exact actual structural covariance multiplies each middle directional scalar sum by λ^{t_±}. Thus after the forward clock the scalar band is of the form
\[
 \left|\epsilon_f b_{y_f}^+(A_{f,+}q_f)+\sum_{i\ne f}\epsilon_i b_{y_i}^+(A_{i,+}q_i)\right|≤\lambda^{t_+}\delta_N,
\]
where y_i=F^{t_+}x_i are the actual center points, ε_i the structural mixed signs. The backward form uses the actual stable b profiles at F^{-t_-}x_i and η_i p_i reflection. These are exact scalar-coordinate identities in the stated local lifts; no long-time quantum Egorov is used. Because the middle centers have zero structural chord, no baseline target shift is needed; a bounded translated target in the relevant terminal chart could equally be included in the following inverse formulas.

Every actual macro leaf function b_y is increasing and admits a uniform Hölder inverse exponent b_inv>0 on the common local interval, since the structural inverse conjugacy is Hölder and the physical affine chart inverse is uniformly Lipschitz along its local leaf. The same holds for the reflected stable variable by the appropriate sign. Invert the f coordinate to obtain position strip center
\[
 f(q_s)=A_{f,+}^{-1}(b_{y_f}^+)^{-1}\left(-\epsilon_f\sum_{i\ne f}\epsilon_i b_{y_i}^+(A_{i,+}q_i)\right),\tag{6}
\]
and halfwidth d_q≤C A_{f,+}^-1(λ^{t_+}δ_N)^{b_inv}. Define the inverse on arguments outside its terminal interval by clamping to the appropriate endpoint. This preserves a bounded Hölder extension, the strip containment wherever the original support is nonempty, and allows all center functions to be defined on spectator boxes. Use the same construction for the momentum center g(p_s), with overall η_f reflection in the inverse, yielding d_p≤C A_{f,-}^-1(λ^{t_-}δ_N)^{b_inv}.

Define f_A by (6) retaining only i∈A, and g_B by its backward counterpart retaining only i∈B. All have uniform size ||f_A||∞=O(A_f,+^-1), ||g_B||∞=O(A_f,-^-1). By actual uniform continuity (indeed Hölder) of macro leaf profiles, (5) makes the omitted terminal sums o(1) uniformly over all spectator points in their boxes. The inverse Hölder then gives
\[
 ||f-f_A||_\infty=o(A_{f,+}^{-1}),\qquad ||g-g_B||_\infty=o(A_{f,-}^{-1}).\tag{7}
\]
Clamping is harmless to the same bounds, being 1-Lipschitz in its scalar argument. Therefore (3) satisfies M_h=o((h A_{f,+}A_{f,-})^-1)=o(1) under (4). The strip dimension factor in (2) obeys
\[
 {d_q d_p\over h}\le {C (\lambda^{t_+}\delta_N)^{b_{inv}}(\lambda^{t_-}\delta_N)^{b_{inv}}\over h A_{f,+}A_{f,-}}\longrightarrow0 .\tag{8}
\]
Using the exact disjoint-signature factorization proves the local Fourier operator norm o(1) between the two actual scalar affine directional bands with these support boxes, even when the center functions vary macroscopically on their significant spectator variables. All q,p here are physical canonical affine model coordinates; no identification of these sharp scalar strips with the full true positive directional squeezed-frame outcome operators is made. The Fourier reduction of an arbitrary physical near-mode and capture into these terminal-range boxes remains separate. Unlike fixed finite-Hermite shell gates, this local Fourier estimate is on all supported L² vectors. Unlike the balanced fast-box argument with all spectators frozen, serious variable centers are allowed in either branch as long as their retained dependency sets are disjoint (or the residual bound (3) is independently met). The condition is not implied by one-leg flatness, by common endpoint product imbalance alone, or by the no-affine-line trap theorem.
