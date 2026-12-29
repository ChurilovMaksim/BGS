# The radial-log budget barrier for the complete off-integer form factor

This is a deterministic extension of the reconstructed radial log-energy cost theorem in `native_radial_log_energy_cost_of_vanishing_unit_void_reconstructed.md`, and the earlier whole-profile entropy budget argument announced by Gaussian on 29 Dec 2026 at the previous stop (frozen source SHA 5d23c4f6b11f696560f876989deeb46406c9976ced82a2da46e909a1cca4296b). It replaces the singular boundary discriminant expenditure by the interior positive radial energy of the true spectrum. This is not an estimate of that actual energy.

Use the same notation as the radial reconstruction. Fix a>0. Suppose H_N→0 and along a sequence E_{N,a}/(N D_N) is bounded, where D_N=log(1/H_N). If H_N=0 infinitely often the spectrum on that subsequence is the exact clock and every tested off-integer band vanishes; otherwise assume H_N>0.

**Claim.** Along any subsequence with a common distributional off-integer limit of the positive-frequency form-factor measures
ν_N=(1/N²)Σ_{m≥1}|p_m|² δ_{m/N},
that limit on (0,∞)\Z is F(t)dt, with F(t)=∫_R e^{2π i t y} dσ(y), for some finite nonnegative symmetric measure σ. Its mass is bounded by the liminf along that subsequence of E_{N,a}/(N D_N). The function F is real, continuous, even, and nonnegative on R, with 0≤F(t)≤F(0)=σ(R). In particular full off-integer CUE ramp+plateau convergence to min(t,1)dt together with H_N→0 forces
**E_{N,a}/[N log(1/H_N)]→∞**
for every fixed a>0. No bounded radial budget or CUE convergence is assumed established for the literal fixed map.

## Proof

Pass first to a further subsequence attaining the liminf of the bounded radial budget. Let δ=√H, T={i:g_i<δ}, b_T=|T|≤NH/(1-δ), a_i=(u_i+u_{i+1})/2. Define
σ_N=(1/N)Σ_{i,j∈T}δ_{[a_i-a_j]_N},
where brackets mean the signed representative of circular length in [-N/2,N/2], splitting exact antipodal ties equally between the two signs. This makes σ_N symmetric. Its total mass b_T²/N need not be bounded.

Use the convex finite potential g from the radial reconstruction, with tangent scale L=max(2,a), and its Bregman budget B_tot≤E_{N,a}+C_aN. For any fixed R and all large N, pairs with midpoint distance ≤R have spatial endpoint distance ≤R+δ; choose shorter spatial arcs and their ordinal rank s. Put S=max(2,ceil(1/(H D_N²))). The ordered diagonal and small-rank s<S pair mass is O(b_T S/N)=o(1). Every other such pair costs at least log S-log max(R+1,L)-C_a=(1-o(1))D_N by the reconstructed Bregman rank inequality. Thus for each fixed R,
σ_N([-R,R])≤o(1)+(1+o(1))(E_{N,a}+C_aN)/(N D_N).
This gives a locally bounded family of positive measures. The standard diagonal subsequence extraction on compact intervals (equivalently, weak compactness in each local finite-measure dual) yields vague convergence to σ≥0. Symmetry is preserved by compact continuous tests; exhaustion of R gives the claimed finite mass bound.

For fixed smooth nonnegative w compactly supported in the positive noninteger frequencies, Parseval and the exact deficit field decomposition give
|√V_w-√E_T(w)|≤C_w H^{1/4},
where
E_T(w)=(1/N)Σ_{i,j∈T}K_{g_i,g_j,N}([a_i-a_j]_N),
K_{h,g,N}(y)=N^{-1}Σ_m w(m/N)F_h(m/N)F_g(m/N)e^{2π i m y/N},
F_h(t)=sin(π t(1-h))/sin(π t).
The scalar lower-bound proof simultaneously gives a uniform O_w(1) bound on E_T(w), using bounded radial budget, hence V_w-E_T(w)→0. On any compact y interval, K_{h,g,N}(y)→K_w(y)=∫w(t)e^{2π i t y}dt uniformly in h,g≤δ, by uniform convergence of the smooth symbols and the Riemann sum. The local mass bound therefore allows replacing the kernels by K_w on compact support with a continuous cutoff.

Here it is essential to control all remaining pairs, not require that σ_N be globally tight. For large R>L+1:
* The diagonals and s<S have total kernel contribution o(1), since the kernels are uniformly bounded.
* For s≥S with v≥s^{3/4} the absolute sum is O_w((b_T/N)Σ_{s≥S}s^{-3/2})=o(1).
* For all remaining pairs of midpoint distance >R we have v≥R-δ and v<s^{3/4}. Each ordered Bregman entry costs at least (log S)/4-C_a≥D_N/5 eventually, using L<R-1. Thus their normalized mass is ≤5 B_tot/(N D_N)=O(1). Their kernels have absolute value ≤C_w/(1+R²) uniformly, from the two-derivative periodization estimate.

The last term vanishes uniformly as R→∞. Combined with the vague limit and compact Riemann sums, this gives
lim V_w=∫ K_w(y)dσ(y)=∫ w(t)F(t)dt.
Interchange is valid since σ is finite and w integrable. The identity extends from smooth nonnegative tests to signed smooth ones on the separated support by expressing each as the difference of smooth positive majorant and nonnegative remainder. Hence the given common measure limit on the positive noninteger line has the asserted density. Positivity on that open set follows since the tested ν_N are positive measures. Continuity and symmetry extend positivity through the isolated integer carriers and t=0. The remaining claimed bounds follow from the finite positive measure and the triangle inequality.

If the entire noninteger form factor converges to the CUE function min(t,1), and the ratio E_{N,a}/(N log(1/H_N)) fails to diverge, take a bounded-budget subsequence. The preceding theorem gives a continuous F agreeing with min(t,1) at every positive noninteger t, since equality is initially distributional and both are continuous there. In particular F(0)=0 by t↓0. This forces σ(R)=0 and F≡0, contradicting F(t)=1 for t>1 nonintegers. This proof requires no simultaneous convergence of microscopic local point process, no minimum gap, and no integer-carrier tests.

For the literal original U_N, TRACE1846 gives the radial static exterior W relation -log|det(I-e^{-a/N}W)|=E_{N,a}+O_a(N/log N), hence exactly the same necessary divergence if H_N→0 and the full off-integer CUE law holds. The difference is negligible relative to N log(1/H_N). No actual estimate E_{N,a}=O(N log N), let alone O(N), follows from this necessary condition.
