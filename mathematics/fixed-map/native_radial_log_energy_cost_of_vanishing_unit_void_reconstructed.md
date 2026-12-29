# Sharp radial logarithmic cost of vanishing unit void at positive off-integer band energy

Reconstruction, 29 Dec 2026. The predecessor frozen proof in /tmp was lost at the session quota reset; the checkpoint GitHub file was not found. The argument below reconstructs the earlier radial result rather than claiming new priority. It builds on the maintained `native_logarithmic_discriminant_cost_of_vanishing_unit_void.md` and `native_sharp_unit_void_band_bound_and_unique_cluster_mechanism.md`. It does not estimate the literal pinned radial energy from above.

## Statement

Let an arbitrary N-label circular spectrum (multiplicities allowed) have unfolded cyclic coordinates u_i on the circle of circumference N, u_{i+N}=u_i+N, gaps g_i=u_{i+1}-u_i≥0, and H=Pr_X(C_1(X)=0)=N^{-1}Σ_i(1-g_i)_+. Set p_m=Σ_i exp(2π i m u_i/N). For fixed a>0 define

E_{N,a}=Σ_{m≥1} exp(-am/N)|p_m|²/m.

For a fixed continuous nonnegative compactly supported weight w in (0,∞) separated from the integers, let I_w=∫w>0 and V_w=N^{-2}Σ_{m≥1}w(m/N)|p_m|². Whenever H→0 and liminf V_w>0,

**liminf E_{N,a}/[N V_w log(1/H)]≥1/I_w.**  (1)

Consequently at the literal native map an O_a(N) upper bound on this positive interior energy, together with a positive lower band limit, forces liminf H>0. The order-N upper bound is NOT proved here. The bound (1) is sharp by the known multiblock and exact-prefix critical examples for the unregularized discriminant defect, as explained below. The result requires neither simplicity nor assumptions on microscopic minimum gaps.

## 1. Convex finite minorant of the radial logarithm

Put r=e^{-a/N}, k=π/N and b=sinh(a/(2N)). Define the symmetric smooth potential on [0,N]

f(x)=-log|1-r exp(2π i x/N)|=a/(2N)-log 2-(1/2)log(b²+sin²(kx)).

Unlike the boundary log this is finite at zero and N. Direct differentiation gives

f'(x)=-k sin(kx)cos(kx)/(b²+sin²(kx)),
f''(x)=k²[sin²(kx)-b² cos(2kx)]/(b²+sin²(kx))².

On [0,N/2] there is exactly one interior inflection point at sin²(kx)=b²/(1+2b²). The derivative decreases to that point and increases afterwards. Choose a fixed L=max(2,a) with N>2L, sufficiently large N relative to a. L lies to the right of that inflection point. The tangent at L lies below f on [0,L]: indeed,
f(0)-f(L)+L f'(L) ≥ (1/2)log(1+sin²(kL)/b²)-1 > 0
for large N, since sin(kL)/b tends to 2πL/a≥2π and -L f'(L)≤kL cot(kL)≤1. For the difference f(x)-[f(L)+f'(L)(x-L)], its derivative is f'(x)-f'(L). It is positive until a unique crossing in (0, inflection), then nonpositive through L. Therefore its minimum on [0,L] is at an endpoint, establishing the claim.

Let g equal f on [L,N-L], and be its tangent-linear extensions on the two end intervals. Then g is convex C¹, symmetric, finite at endpoints, and g≤f. For each integer s=1,…,N-1, g(s)=f(s) unless s<L or N-s<L. Uniformly on x∈[0,L], the difference f(x)-g(x) is O_a(1). This follows by the ratio of b²+sin²(kx) to b²+sin²(kL), which stays in a compact positive interval depending only on a, and the bound |L f'(L)|≤1. Thus Σ_{s=1}^{N-1}(f(s)-g(s))=O_a(1).

On L≤x≤N/2, using sin(kx)≥2x/N and b=O_a(1/N), the displayed second derivative gives

g''(x)=f''(x)≥x^{-2}-C_a x^{-4}.  (2)

Indeed compare it to k²/sin²(kx)≥x^{-2}; subtracting the regularized expression loses at most C k² b²/sin⁴(kx) ≤ C_a x^{-4}.

## 2. Positive radial energy pays the ordered Bregman budget

For s=1,…,N-1 and v_{i,s}=u_{i+s}-u_i∈[0,N], one has Σ_i v_{i,s}=Ns, even with repeated phases. Put

B_g(v|s)=g(v)-g(s)-g'(s)(v-s)≥0,
B_tot=Σ_i Σ_{s=1}^{N-1} B_g(v_{i,s}|s).

Absolute convergence of the Fourier power series at r<1 yields

E_{N,a}=Σ_i Σ_j f(u_j-u_i mod N).

The exact clock (same N) has E_clock=-N log(1-e^{-a})=O_a(N). The diagonal terms N f(0) are common. By linear cancellation, g≤f and the O_a(1) total integer discrepancy proved above,

B_tot = Σ_{i,s}[g(v_{i,s})-g(s)] ≤ E_{N,a}-E_clock +N Σ_s[f(s)-g(s)] ≤ E_{N,a}+C_a N.  (3)

For any pair with v≤N/2, choose the shorter spatial arc, resolving ties consistently; write s for its forward gap rank. For v<s, the integral Bregman identity B_g(v|s)=∫_v^s (x-v)g''(x) dx combined with convexity gives

B_g(v|s) ≥ log(s/max(v,L))-C_a.  (4)

To verify, let p=max(v,L), q=min(s,N/2). If q<p, the desired bound follows from B≥0 and s/p≤2. Otherwise restrict the curvature integral to [p,q], use (2), and integrate (x-v)x^{-2}: this is log(q/p)+v/q-v/p≥log(q/p)-1. The error integral of C_a x^{-3} is O_a(1). Finally q≥s/2. When v≥s, the desired bound is trivial. Reflection gives exactly equal entries for the reversed ordered pair because g(N-x)=g(x). Thus there is no factor-of-two ambiguity, including for coincident labels.

## 3. Exact gap-field charging proves (1)

The exact split used in the maintained sharp unit-void and logarithmic discriminant papers is valid with multiplicities: the field C_1-1 is the union of signed hole intervals and positive short-gap deficits. Keep T={i:g_i<δ}, b_T=|T|≤NH/(1-δ), with δ=√H eventually. The omitted field has squared unnormalized L² norm ≤CNH/δ; dividing by the unit-box multiplier on the fixed off-integer support and Parseval gives
|√V_w-√E_T|≤C_w H^{1/4}.

For smooth w the retained squared norm equals

E_T=(1/N)Σ_{i,j∈T}K_{g_i,g_j,N}(a_i-a_j),
a_i=(u_i+u_{i+1})/2,
K_{h,g,N}(y)=N^{-1}Σ_m w(m/N)F_h(m/N)F_g(m/N)e^{2π i m y/N},
F_h(t)=sin(π t(1-h))/sin(π t).

The symbols are uniformly smooth on their separated support for 0≤h,g≤δ; the kernels have |K|≤I_w+O_w(δ)+o(1), and |K(y)|≤C_w/(1+dist(y,NZ)²), by two integrations by parts and periodization. This step uses exact finite-gap multipliers, never a tiny-gap endpoint approximation with a potential δNH error.

Write D=log(1/H), S=max(2,ceil(1/(H D²))). The diagonals and all rank s<S contribute O_w(b_T S/N)=o(1). For each fixed label there are at most two labels per shorter spatial-arc rank s; this holds with multiplicities by a fixed cyclic index ordering. For s≥S and spatial length v≥s^{3/4}, the sum is O_w((b_T/N) Σ_{s≥S}s^{-3/2})=o(1), since midpoint distance differs from v by ≤δ.

For the other retained pairs, first take a fixed R>L+1. If v≤R, (4) pays at least log S-log R-C_a=(1-o(1))D. If R<v<s^{3/4}, (4) pays at least (log S)/4-C_a, whereas |K|≤C_w/[1+(R-1)²]. Choose R large enough that this last bound is <I_w/8. Hence all retained pair contributions combined obey

E_T≤o(1)+(I_w+o(1))B_tot/(ND)
≤o(1)+(I_w+o(1))(E_{N,a}+C_aN)/(ND).

Under liminf V_w>0 the previous square-root triangle inequality reverses with relative error o(1), also if V_w diverges. This proves (1) for smooth w. For continuous w use positive smooth compactly supported majorants separated from integers, with integrals arbitrarily near I_w. Their entire positive bands dominate V_w, so passing through the same inequality proves the asserted constant.

## 4. Sharpness and actual native radius/exterior identity

For simple labels let D_disc=N log N-log|Disc det(zI-U)|. The exact inequality |1-r e^{it}|²≥r|1-e^{it}|² yields

E_{N,a}≤D_disc-N log[N(1-r)]-(N(N-1)/2)log r
=D_disc+O_a(N).  (5)

The already established multiblock examples (k→∞, k=o(√N)) have H∼1/k, V_w→I_w, D_disc∼N log k; (1) and (5) show E∼N log k. The critical exact-prefix native comparison at k∼c√N gives the analogous sharpness with E/(N log N)→c²/2. These are nonnative sharp examples, not true physical phase-randomization or a modification of U in the conclusion.

For the literal original N=41^n tower and each fixed a>0, TRACE1846 Eq. (6) (using TRACE1548) gives the actual static exterior W of the uncentered adjoint after scalar and diagonal elimination:

-log|det(I-e^{-a/N}W)|=E_{N,a}+O_a(N/log N).

Therefore the exact same lower ratio in (1) applies to this actual fixed exterior at the real radial carrier. This is a sharp necessary expenditure for a positive off-integer band with vanishing unit void, without microscopic discriminant singularities. The separate prior TRACE1844/1846 results imply an order-N radial upper would be sufficient for local count-square UI and equivalent to an O(N) weighted pre-Heisenberg prefix. The presently available TRACE113 short-clock estimates stop at logarithmic clocks; the contraction of the rank-(N-1) interior and transfer error of TRACE1548 do not bound the remaining exterior determinant itself. In particular no O(N) energy upper, actual void limit, or proof of J₂→−4/3 is claimed.

Finite controls: supplied separately for the convex minorant, ordered Bregman cancellation including collisions, and exact radial energy identity. These tests are not a formalization of the asymptotic charging argument.
