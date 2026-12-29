# Actual all-Weyl signed pair-curvature stability at quantitative local moment scales

On the original literal tower N=41^n, let V_s be the arbitrary centered ordered gauge path of `native_all_weyl_path_microscopic_operator_stability.md` (SHA256 465fe678ec81eefba357c42bcecb11a22f1e9f53d23b63d96b3639d955961e8e), total Wiener length A_N=o(sqrt(log N)), instantaneous generator coefficient norm a_N(s), and the unchanged pin V_0=U_N. This is a quantitative comparison of true unweighted pair tests under the given physical gauges; its new small-length estimate uses the actual native diagonal stripe bound and short trace cap, not a generic matrix norm perturbation theorem.

Let u_i(s) be the cyclically ordered unfolded angular labels of V_s with periodic lifts. For fixed real or complex C^1 compactly supported f in (0,infinity), eventually inside (0,N/2), define the unsigned and alternating directed pair tests
\[
 Q_f(s)=\frac1N\sum_{i=1}^N\sum_{h=1}^{N-1}f(u_{i+h}(s)-u_i(s)),\qquad
 S_f(s)=\frac1N\sum_{i=1}^N\sum_{h=1}^{N-1}(-1)^{h+1}f(u_{i+h}(s)-u_i(s)).
\]
At the physical pin S_f(0)=1/4 pairing of f with its parity curvature P_U'', and Q_f(0)=1/4 pairing with |P_U''| by the exact projective independence of actual distances in the native parity curvature inverse theorem. At V_s the signed identity still holds counting multiplicity; we do **not** presume Q_f(s)=1/4 total variation of its P_s'' if distances coincide and cancel. Also let
\[
 V^{\rm can}(s)=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}V_s^m|^2
\]
with the exact squared tent w, and let T(s) denote any of these three tests. Then unconditionally
\[
 \sup_s |T(s)-T(0)|\le C_f A_N N/(\log N)^{3/2}.                 \tag{1}
\]
For the canonical test the constant depends only on the fixed tent. In particular A_N=o((log N)^{3/2}/N) suffices for additive o(1) even without a count moment; this corresponds to operator path displacement o((log N)^{3/2}/N²). On the entire A_N=o(sqrt(log N)) corridor the difference is o(N/log N), relative to the known unconditional cap scale. For signed/unsigned curvature, the same statement is for every fixed smooth compact test, not total variation of the signed atom measure.

There is a stronger conditional result at precisely local moment scales. If the origin-unit-interval count C_s(X) for V_s satisfies
\[
 \sup_{N,s}\int C_s(X)^{2+\beta}\,dX<\infty
 \quad\text{for some }\beta>0,
\]
then for each such test
\[
 \sup_s |T(s)-T(0)|\le
      C_{f,\beta} A_N (\log N)^{-\min(1/2,\,\beta/(1+\beta))}.   \tag{2}
\]
Thus a uniform third or higher local count moment is sufficient for additive o(1) on the entire admissible all-Weyl length corridor. If A_N is bounded, the moment condition need be assumed only for the *unchanged pin*: deterministic bounded angular matching transfers it to every V_s. Furthermore if A_N is bounded and the squares of the actual native unit counts are merely uniformly integrable (with no fixed higher moment), then sup_s |T(s)-T(0)| tends to zero. This statement gives a sufficient native moment condition for whole signed pair-curvature and unmarked canonical transfer; such a moment is **not** established here.

## Instantaneous angular velocities and actual diagonal control

An absolutely continuous unitary matrix path admits continuous cyclically ordered eigenangle branches, locally via Hermitian logarithms away from a cut and hence globally via periodic lifts. At almost every parameter the unfolded angular velocities are H_N(s) diagonal entries in an instantaneous orthonormal eigenbasis divided by 2pi, with the basis chosen inside a degenerate eigenspace to diagonalize its compression of the generator. One may prove this first for differentiability points of the path by the finite Hermitian logarithm perturbation formula; at exact degeneracies the first-order ordered slopes are the eigenvalues of the compressed derivative, as follows from local resolvent reduction or min-max. The branches are absolutely continuous since the spectral matching displacement under a relative unitary logarithm is bounded by the integrated op-norm velocities. This is the same finite spectral-flow mechanism used in TRACE2256; no labeling through a splitting with different slopes is prescribed except cyclic order. At a seam of the ordering, cyclic relabeling leaves both tests unchanged.

For almost every s abbreviate H=H_N(s), a=a_N(s). The actual instantaneous centered adjoint-stripe bound proved in the all-Weyl path theorem gives
\[
 \frac1N\sum_i |H_{ii}|^2\le C a^2/\log N,\qquad \max_i |H_{ii}|\le a.
\]
The first follows since the diagonal (indeed every degenerate-eigenspace block) lies in the adjoint gap-zero stripe; thus any permissible velocity basis is covered. For all s the path operator displacement is <=A_N/N, so a relative-unitary principal logarithm and its spectral flow match the V_s eigenangles to the pin with maximum unfolded displacement <=C A_N. The actual short-clock TRACE113 plus Fejer count cap is C(N/log N+L) in any unfolded interval of length L, by covering a larger arc with length-N/log N intervals. Enlarging by C A_N gives the same O(N/log N) cap on each fixed unit interval for V_s, uniformly over the entire admitted path.

## Pair derivative and unconditional estimate

Let k_N(u)=(1+|u|_{N})^{-2}, circular geodesic distance on the unfolded circle, and Z_i(s)=sum_j k_N(u_j-u_i). Every fixed compact support derivative f' is bounded by C_f k_N on the directed circle after periodic extension (zero near the seam). The canonical pair potential K_N(L)=N^-1 sum_m w(m/N)cos(2pi mL/N) also has |K_N'(L)|<=C k_N(L) on the entire circle, by the same two-finite-difference argument for the compact coefficient t w(t), whose first derivative has finite variation. Its diagonal contribution is constant and its off-diagonal potential equals V^{can}(s) minus the diagonal. Differentiating any of these finite pair sums a.e. along the ordered path, all signed rank coefficients have absolute value <=1. Thus
\[
 |T'(s)|\le \frac{C_f}{N}\sum_i |H_{ii}| Z_i(s).                 \tag{3}
\]
These sums are AC: on local ordered charts use ordinary Lipschitz tests of AC branches, and their cyclic relabel invariance patches the charts. Coincident labels may be retained and f vanishes near zero and at the seam (the canonical potential is smooth periodic), so collisions do not introduce a missing boundary term. For the signed parity curvature with coincident labels, assign alternating jumps to each repeated eigenangle and combine the pointwise equal jumps; their sum is zero at even multiplicity and the actual sign jump at odd, yielding the same signed distribution on the open interval away from zero.

Summing the unit interval count cap over the summable weights of k_N gives max_i Z_i<=C N/log N. Apply Cauchy with the actual diagonal square bound, to find |T'(s)|<=C_f a N/(log N)^{3/2}. Integrate the path length to prove (1).

## Root-weighted moment control and quantitative transfer

Let q=2+beta. With a fixed summable nonnegative sequence k_b~(1+|b|)^-2 on integer bins b (take representatives on the unfolded circle), Z_i is at most the corresponding weighted sum of unit interval counts at shifts b from the root u_i. Jensen for power q-1>=1 reduces the root (q-1)st moment bound to each bin. For that bin, integrate each root i over common origins x in [u_i-1,u_i] (unfolded length one). Every count in the shifted bin from u_i is then bounded by the count C_B(x+b) in an enlarged interval of fixed length B (e.g. length three). Summing those root-origin loops, at any fixed x there are at most the count C_1(x) roots with x in this arc. Consequently
\[
 \frac1N\sum_i C_{\rm bin}(u_i+b)^{q-1}
       \le \int C_1(x) C_B(x+b)^{q-1}\,dx/N
       \le \|C_1\|_{L^q}\|C_B\|_{L^q}^{q-1}.
\]
The enlarged fixed interval moment is bounded by a fixed sum of translated unit counts; the last bound is uniform b by stationarity. Jensen over summable bin weights gives root normalized L^{q-1} norm of Z_i bounded uniformly. Hölder in (3) uses dual exponent p=(q-1)/(q-2)=(1+beta)/beta for H_diag. If p<=2, its normalized L^p norm is O(a/sqrt(log N)); if p>2, the L^2/L^infty estimates give O(a (log N)^(-1/p)). Integration proves (2). For bounded A_N the angular matching enlarges any unit interval only by a fixed amount, so the assumed native moments transfer uniformly in s.

For the UI statement, the same root-bin inequality also gives uniform integrability of its first root moment when native origin count² is UI: for a bin count Z_bin at roots, (1/N)sum Z_bin 1_{Z_bin>M} <=integral C_1(x) C_B(x+b) 1_{C_B(x+b)>M} dx/N. Cauchy bounds this by ||C_1||_2 times the square root of the UI tail of C_B². Fixed enlargement retains UI of count² via finite translated sums, and uniform root first-moment bounds plus summable weights retain root UI of the full Z_i (truncate the weights in L¹ uniformly, and use UI for each finite sum). Thus for bounded A the root tails (1/N)sum Z_i 1_{Z_i>M} tend uniformly to zero as M→infinity. Split (3) at M; its normalized sum is bounded by C a[M/sqrt(log N)+ uniform tail(M)]. First N→infinity, then M→infinity and integrate the bounded path length. This proves the claimed additive o(1) without a quantitative higher moment.

**Boundary.** This does not establish native UI or a finite fixed local count cap. It tells exactly which additional actual local moment controls the signed pair-curvature and complete canonical transfer under arbitrary physically short nonsmooth Weyl paths; a comparison with an ensemble that satisfies that moment is insufficient unless actual native control (or an independently justified two-sided transfer) is proved. No limit of the original V_N or J2, and no new actual count moment estimate, follows.
