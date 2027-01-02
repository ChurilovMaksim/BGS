# Odd logarithmic resonance of the actual normalized product density

**New local dynamical theorem, candidate independent review.** For the genuine fixed near-linear analytic symplectic map F and all true periodic roots Y (all periods d, including repeats), use the normalized true product label coordinates (U,V) of 806af14a, cd46f45e, with axis density identically 1 and exact affine step covariance. There is a uniform smaller chart radius δ>0 and bounded real coefficient κ(Y_j) on the actual orbit Y_j=F^jY such that, for 0<|U|,|V|<δ,
\[
 \log ρ_Y(U,V)=-2UV\left[\sum_{j=0}^{t_+(|U|)-1}κ(Y_j)+\sum_{j=-t_-(|V|)}^{-1}κ(Y_j)\right]+O(|UV|).
\tag{1}
\]
Here t_+(s),t_-(s) are deterministic forward unstable and backward stable *linear affine* stopping times to a fixed small radius, and all constants uniform over actual roots and periods. In particular only the **odd-odd** component carries the potentially logarithmic resonance; the remainder is genuinely O(|UV|), stronger than a mixed C^α estimate or parity without coefficient. The coefficient sequence uses a fixed smooth-axis canonical chart construction, not an arbitrary scalar phase calibration. It is not asserted that each κ_j≠0 or that the remaining short spectral sum is small.

## 1. Uniform smooth canonical charts preserving both affine axes

The individual true stable and unstable plaques of the actual C^∞ map are C^k for each fixed finite k, with uniform bounded local plaque norms on the compact surface. This usual one-dimensional invariant-manifold regularity also follows directly by differentiating the contracting inverse graph construction in the longitudinal variable; only leafwise smoothness is used, not transverse smoothness of the entire foliation. The C^1 transverse field regularity is the known actual input (655d7612 / 806 §1).

The genuine affine labels on each fixed axis themselves have uniform smooth one-dimensional parametrizations. Here is a direct justification avoiding any stronger smoothness assumption on the full product chart. In a smooth longitudinal coordinate, the shrinking one-step maps along the unstable axis backwards, or stable axis forwards, are g_j with g_j(0)=0, positive derivatives a_j≤1/5 at zero and bounded higher derivatives. Let G_n be the successive shrinking composition and A_n=∏a_j. On a fixed sufficiently small initial interval, each derivative through any fixed k of G_n is O_k(A_n). The first derivative follows from the uniform distortion product ∏(1+C|G_i(x)|) bounded since the maps contract uniformly. Higher derivatives follow by the chain rule inductively: divide the recurrence for the kth derivative by A_n; its leading term has the same distortion factor and the terms using at least two differentiated factors of lower order are O(A_{n-1}²/A_n)=O(A_{n-1}) (one-step a_j also bounded below), summable. The normalized iterates G_n/A_n converge in C^k because g_j(z)−a_j z vanishes quadratically, whose composition with G_n has C^k norm O_k(A_n²). Successive normalized difference is thus O_k(A_n), summable. The limit has derivative 1 at zero and the exact affine one-step intertwining along the axis. Shrinking fixed radius once, it is invertible uniformly C^k.

Any already supplied C^1 affine label with this same tangent normalization agrees with that unique label: use exact covariance along the shrinking iterates and ratio of the two labels →1 at zero. Thus these are precisely the actual normalized affine axis labels of earlier chart construction, not new labels affecting ρ. The stable and unstable tangent normalization at the center forms the symplectic frame with det=1.

Take the preliminary smooth chart Ψ_j^0(u,v)=U_j(u)+V_j(v)−Y_j in compatible plane lifts using those two genuine axis embeddings at Y_j. Its local area density is smooth and positive, equals 1 at (0,0), and its derivatives/inverse derivatives uniformly bounded. Make it symplectic while preserving both axes pointwise by a small-chart Moser correction. For f=ρ_j^0−1, f(0,0)=0, use the explicit smooth vector field
W^u=u f(0,v),\quad
W^v=v f(u,0)+\int_0^v[f(u,s)-f(u,0)-f(0,s)] ds.
It vanishes on both axes and has divergence f. For the interpolation density 1+t f, the vector field −W/(1+t f) solves the Moser equation. Its fixed-time flow on a smaller chart fixes each axis pointwise and pulls back ρ_j^0du dv to du dv. Uniform smooth bounds hold on a common smaller radius because f is uniformly smooth, positive interpolation and W=O((|u|+|v|)^2). Denote the resulting canonical coordinates at each Y_j by (u,v). Choose the chart construction deterministically along the true orbit with the fixed axis tangent signs and fixed flow recipe; hence for a periodic sequence it repeats at period d. Both affine axis labels are exactly preserved.

## 2. Automatic odd cubic resonance from area preservation

Write the actual local one-step map in these canonical charts as (u',v')=G_j(u,v). It fixes the axes as sets and is exactly affine there:
G_j(u,0)=(r_j u,0),\quad G_j(0,v)=(0,r_j^{-1}v),\quad r_j>5.
Area preservation strengthens this: along u=0, ∂u u'=r_j since ∂v v'=r_j^{-1} and ∂v u'=0. Along v=0, ∂v v'=r_j^{-1} analogously. Hence the smooth ratios, extended by division via the fundamental theorem of calculus, obey the exact divisibility
\[
 u'=r_j u[1+uv,a_j(u,v)],\qquad
 v'=r_j^{-1}v[1+uv,b_j(u,v)]
\]
with smooth uniformly bounded a_j,b_j. At order uv in the determinant identity det DG_j=1, the coefficient is 2(a_j(0,0)+b_j(0,0)), so b_j(0,0)=−a_j(0,0). Put κ_j=a_j(0,0). Therefore, in signed log coordinates x=log|u|,y=log|v|, I=uv with sign fixed, the step has the uniform form
\[
 x'=x+\log r_j+κ_j I+E_j^u,\quad
 y'=y−\log r_j−κ_j I+E_j^v,\quad
 |E_j^\bullet|+|\partial_x E_j^\bullet|+|\partial_y E_j^\bullet|
 ≤C(|I|(|u|+|v|)+I^2).
\tag{2}
\]
All fields in this calculation are the true canonical charts, not product labels in which the map was already diagonal; the resulting κ is a local nonlinear coefficient.

## 3. Forward stopping expansion including Euler derivatives

For a fixed small radius δ_0 choose t=t_+(|u|) to be the last forward date with R_t(Y)|u|≤δ_0, R_t=∏_{j<t}r_j. Uniform step upper/lower bounds put R_t|u|∈[cδ_0,δ_0] except when t=0 (same comparable statement by definition). It is important that t is a fixed deterministic integer selected from the linear scale, not a differentiation of a varying sharp stopping time.

For initial |u|,|v|≤δ_0, all true iterates j≤t stay in the larger canonical chart. A short bootstrap proves this: if |I_j|≤2|I| and charts still valid, |u_j| grows by at least 4, |v_j| decreases by at least 4, so Σ_{j≤t}(|u_j|+|v_j|)≤Cδ_0 until the first possible exit. Adding the two equations (2) bounds the drift of log|I_j| by C|I|δ_0+CI²t, hence |I_j|≤(1+small)|I|. Summing the first equation gives u_j/(R_j u)=exp(O(|I|t)), uniformly close to 1 after choosing δ_0 small; |I| log(δ_0/|u|)≤Cδ_0². Thus the supposed first exit cannot occur, and the product comparison closes. In particular I_j=I+O(I²) uniformly j≤t (using |I|t bounded), with |u_t|≈δ_0 and |v_t|≤C|I|/δ_0.

Now differentiate with respect to the initial x=log|u| and y=log|v|, keeping this integer t fixed (the point has a small local neighborhood for which bounds hold with enlarged radius). The derivative matrix of the true log trajectory has norm bounded by ∏(1+C|I_j|)≤C. For the sum x_j+y_j the two resonant gradients in (2) cancel exactly. The accumulated remaining gradient is O(Σ(|I|(|u_j|+|v_j|)+I²))=O(|I|), using the uniformly bounded trajectory derivative. Thus both initial Euler derivatives of I_j equal I+O(I²). Applying this in the sum of the first equation gives, writing M_t=log(u_t/(R_t u)) (positive ratio even when u<0),
\[
 M_t=I\sum_{j<t}κ_j+O(|I|),\qquad
 \partial_x M_t=I\sum_{j<t}κ_j+O(|I|),\qquad
 \partial_y M_t=I\sum_{j<t}κ_j+O(|I|).
\tag{3}
\]
The O(I²t) term is O(|I|), as above.

The actual product unstable label U(u,v) is the u-coordinate of the projection of (u,v) along its genuine stable leaf onto v=0, since the canonical axis coordinate is exactly the affine label. Near a bounded chart the stable field gives the scalar ODE du/dv=A_s(u,v), A_s(0,v)=0 and bounded C^1 coefficients. Integrating from v to 0 shows U/u=1+O(|v|), ∂uU=1+O(|v|), ∂vU=O(|u|). The last follows also by moving the initial flow time, ∂vU=−A_s(u,v)∂uU. Thus at the terminal exit |u_t|≈δ_0, the logarithm ℓ_t=log(U(u_t,v_t)/u_t) and both terminal Euler derivatives are O(|v_t|)=O(|I|), with uniform constants allowed to depend on fixed δ_0. The bounded log trajectory derivative gives the same O(|I|) bound for its two initial Euler derivatives. Exact true affine covariance of the leaf labels, U_t=R_t U_0, gives
\[
 A=\log(U/u)=M_t+ℓ_t.
\]
Therefore A and both its initial Euler derivatives equal IΣ_{j<t}κ_j+O(|I|).

For V label apply exactly the reverse-time argument on the stable axis, exchanging u,v. The inverse step has the opposite κ in the u logarithm and the SAME κ_{j} in the expanding backward v logarithm, by direct inversion of the cubic term. Consequently B=log(V/v) and both its initial Euler derivatives equal IΣ_{-t_-(|v|)≤j<0}κ_j+O(|I|).

## 4. Actual density in the true normalized labels

The label Jacobian in canonical coordinates (area du dv) is
\[
 J=e^{A+B}\left[(1+\partial_x A)(1+\partial_y B)-(\partial_y A)(\partial_x B)\right].
\]
Both A,B and their derivatives have size O(|I|(1+t_++t_-)), and |I|(1+t_++t_-)² is uniformly bounded for small axes (s log²(1/s) is bounded). Thus the quadratic error in log J is O(|I|). The expansions above give logJ=2I(Σ_forward κ+Σ_backward κ)+O(|I|). Since ρ_Y(U,V)=J^-1, this is the desired leading log-density resonance in original variables.

Finally U/u,V/v are bounded close to 1 and I−UV=O(I²(t_++t_-)). Multiplying the latter error by the sum of κ's costs O(|I|). Replacing either linear stop computed from |u|,|v| by that from |U|,|V| changes it by O(1) because each affine step expands by at least 5 and the ratios of the coordinates are bounded. The corresponding change in the κ sum is O(1), so the total error is O(|UV|). This proves (1) uniformly with the actual coefficient sequence and stop functions depending only on the two unsigned label magnitudes. Proper periods and recurrences require no exclusion.

## 5. Consequences and exact scope

On the fixed smaller actual chart the even-even component of logρ, and of ρ−1, is O(|UV|); no generic even log cusp can occur. More sharply the *entire* logarithm modulo an O(|UV|) remainder is the explicit separable odd resonance in (1). Its coefficients depend on the visited actual cubic jets, and the two stops are the actual affine expansion sequences, not a fixed average Lyapunov substitution. This is compatible with prior mixed Zygmund proof but supplies a local leading geometric mechanism rather than a regularity inequality.

There is an extra direct amplitude consequence. In the actual cd46 defect D=A−Q/c, where A=√(ρ(u/r,v)ρ(u,v)), Q=∫_{1/r}^1ρ(u,sv)ds and c=1−1/r, the leading term (1) is linear in uv. The stop coefficient changes by at most C(1+log(1/s)) when rescaling v→sv, because multipliers ≥5. Rescaling u→u/r shifts its forward stop by exactly d, and shifts the κ sum by one period (size ≤Cd). In the difference between endpoint average and integral average, the common linear-in-v coefficient cancels exactly because ∫_{1/r}^1 s ds / c = (1+1/r)/2. The remaining endpoint coefficient shift is O(d/r), uniformly bounded, and the remaining integral coefficient variation is O(∫₀¹ s(1+log(1/s))ds)=O(1). The O(|uv|) density remainders and quadratic log errors are likewise O(|uv|). Therefore the actual local amplitude defect satisfies |D|≤C |uv| with NO logarithmic factor in this smaller chart. This is a true physical improvement over a mixed Hölder bound, though not a derivative estimate on D. The larger true hard faces, actual oscillatory integration of the O(|uv|) remainder, and original signed root sum still require control. No native critical short-spectrum bound or full BGS result is inferred.
