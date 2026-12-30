# Actual logarithmic-stride Gabor shadow variation and transfer of the sublinear dense-slip primitive hard-core deletion

**Native scope and result.** The original fixed all-odd physical U_N and its exact normalized Gaussian Weyl frame are retained. The TRACE556 absolute Gabor path variation per true periodic shadow, originally proved with each fixed large stride giving exp(εm) loss for arbitrary fixed ε>0, can be strengthened at a sufficiently small logarithmic stride to exp(C m/log N). This is sufficient to transfer the actual corrected distinct-primitive dense temporal-slip exclusion of rate exp(−c m loglog N/log N) into the physical Gabor shadow regrouping of the determinant-ratio logarithm, using the existing primitive hard-core graph completion theorem. No fine intermediate projections are inserted. No relative individual amplitude comparison or identification of all Gabor graph components with the primitive W6 partition is needed. The full unmatched dense sum, native density and canonical J₂ remain open.

## 1. Exact frame and growing macrostep endpoint bound

In the notation of TRACE556, h=(2πN)^−1, Γ_N=(N^-1 Z/Z)^2, J:C^N→C^{N²}, (Jv)_z=N^-1/2<g_z,v>, J*J=I. Set K_j=J U_N^j J*. Its products are exact: K_j K_l=K_{j+l}. The actual one-step Gaussian graph estimate of TRACE556 §2 is

 |(K_1)_{wz}|≤ C/N exp(−cN dist(w,Fz)^2),                    (1)

where F is the actual torus map. Choose Λ≥2 greater than its global Lipschitz constant and inverse Lipschitz constant, and increase other fixed constants as needed. For any path z=z_0,…,z_j=w write defects d_i=dist(z_{i+1},Fz_i). Then

 dist(w,F^j z) ≤Σ_{i=0}^{j−1} Λ^{j−1−i} d_i,
 Σ_i d_i² ≥ c_Λ Λ^{-2j} dist(w,F^j z)^2

by Cauchy-Schwarz and the geometric sum. Spend half the Gaussian in (1) on the endpoint bound; sum all remaining intermediate labels successively, using the uniform row/column Gaussian lattice sums O(N) (F is a fixed diffeomorphism). Via exact K_1 products this gives for every j≥1

 |(K_j)_{wz}|≤ C_1^j/N exp(−c_1 N Λ^{-2j} dist(w,F^j z)^2).   (2)

This holds at growing j as well; no cancellation or wavepacket asymptotic is needed for this upper tail. It will only be used for **bad-link tails**, not the retained-link absolute envelope.

Let r=floor(c_0 log N) with sufficiently small fixed c_0>0, and let m lie in any fixed compact positive proportional band [aN,bN]. Choose k~m/r steps r_i∈[r,2r) summing exactly m (all but the last may equal r). Use good-link radius δ_N=Λ^{2r} log N/√N, which tends to zero for small c_0. A cyclic microhistory has amplitude H(z)=N^-k∏_{i=0}^{k−1}<g_{z_{i+1}},U_N^{r_i}g_{z_i}>, z_k=z_0. Its sum is exactly Tr U_N^m. By (2), any omitted link with dist(z_{i+1},F^{r_i}z_i)>δ_N has transfer entry ≤C_1^{2r}/N exp(−c log² N); the op norm of its entire bad matrix is ≤N C_1^{2r} exp(−c log² N)=O_B(N^-B) for every fixed B. Good-link matrices are K_{r_i} minus these bad parts, norm≤1+superpolynomial error. Telescope their product and take trace in dimension N². Thus the retained good cyclic sum differs from the original trace by O_B(N^-B), uniformly all m in band. This is a signed trace comparison, not an absolute bad-path bound.

Every good path has a unique true shadow p∈Fix(F^m) with sup distance Cδ_N at all native dates (after filling each macrostep with exact F evolution followed by its one small terminal impulse). The periodic Green inverse argument in TRACE556/572 is uniform in m and also in number/placement of impulses: in fixed lifts around the pseudo-orbit solve u_{t+1}−L u_t=f(z_t+u_t)−f(z_t)−e_t with u_m=u_0, where F=L+f and e_t is zero except terminal macrosteps. The Green norm is uniform, the literal global Lip(f) times that norm <1/2, so the unique correction has sup≤Cδ_N. Expansivity gives uniqueness on the torus. This uses all native dates, not a derivative estimate for F^r alone. Define b_{p,m}=Σ_{good paths shadowing p}H(path) and A_{p,m}=Σ_{same}|H|. We prove

 ** A_{p,m}≤exp(C m/log N) (J_m^u(p))^-1/2, uniformly for EVERY shadow p. **     (3)

## 2. Leading squeezed envelope at short logarithmic strides

Use the uniform leading-packet norm control of the independently audited short coherent return theorem `native_short_coherent_return_strict_leaf_loop_contraction.md`, §2, source SHA db24ff50… . That proof propagates the actual leading sampled normalized Gaussian along the trajectory, with norm error C√h e^{C' j}, uniformly in source center for 1≤j≤c logN; the residual is estimated by the actual finite Fourier kick Taylor expansion and sampled unitary Duhamel. Its Gaussian overlap formula in §3 applies to ANY final coherent center (not merely return to the source) with final-center displacement appearing in the exponent. The displacement can be any grid point; periodization alias bound is uniform for centered fundamental displacement, since the largest covariance eigenvalue is ≤C e^{Cj}. Thus, choosing c_0 small enough, for j≤2r and all good links with physical displacement v=w−F^j z in the short lift,

 |<g_w,U_N^j g_z>|
 ≤ C c_{B(z)} exp[−cN vᵀ (I+B(z)B(z)ᵀ)^−1 v]+C N^-ν,    (4)
 B(z)=DF^j(z),  c_B=√2 det(I+B Bᵀ)^−1/4,

for some ν>0. Here the leading Gaussian modulus is the elementary squeezed overlap, FM013 equation (10); its noncentral periodization images have total superpolynomial error when j≤2r is sufficiently small logarithmic. The additive N^-ν is retained, not treated as relative to an exponentially tiny Gaussian tail. The particular c,ν constants may be decreased to make every estimate simultaneous. No high-order Hagedorn expansion or uniform fixed-stride remainder is silently extrapolated.

For a path shadowing p let p_i=F^{t_i}p at observed dates t_i, B_i=DF^{r_i}(p_i). Fixed derivative growth for the true map gives ||D²F^{r_i}||≤C e^{C r} by elementary derivative-product/chain-rule recursion. Since z_i within Cδ_N of p_i, ||B(z_i)−B_i||≤C e^{C r}δ_N=o(1) if c_0 sufficiently small. With M_i=I+B_iB_iᵀ, this gives

 ||M_i^-1/2 [(I+B(z_i)B(z_i)ᵀ)−M_i] M_i^-1/2||
    ≤2||B(z_i)−B_i||+||B(z_i)−B_i||²=o(1),

because ||M_i^-1/2 B_i||≤1. Hence covariance quadratic forms and determinants are uniformly comparable; (4) holds with B_i and modified absolute constants in front and exponent. This avoids multiplying a relative error by the huge largest covariance eigenvalue.

## 3. Absolute path sum by periodic defect coordinates at growing stride

Fix one shadow p. Associate disjoint product cubes of side 1/N (each observed two-dimensional label coordinate) to the good grid tuples shadowing p. For any y in such a cube take observed y_i in the same local lift. Its defects v_i'=y_{i+1}−F^{r_i}y_i differ from the original grid defects by ≤C Λ^{2r}/N, and |v_i'|≤2δ_N for N large. Since M_i^-1/2 norm≤1, the scaled Gaussian argument difference is at most C Λ^{2r}/√N=o(1). The elementary squared-norm inequality |u+v|²≥|u|²/2−|v|² permits a fixed weaker Gaussian constant and larger absolute prefactor in (4), now in terms of v_i', uniformly over every cube. No relative error bound in the outer tails is needed. The additive N^-ν remains.

The observed defect map y↦(v_i') is injective on the union of these cubes associated with p: follow the actual map between observations and insert the terminal impulses v_i'. All intermediate points stay within C Λ^{2r}δ_N=o(1) of p in consistent local lifts. Two tuples with the same impulses solve the identical cyclic correction equation about the lifted p, whose uniformly bounded Green inverse and tiny Lip(f) give uniqueness among these small periodic corrections. Thus injectivity holds on this possibly disconnected union. The block cyclic Jacobian identity is

 |det D_y(v')|=|det(I−B'_{k−1}…B'_0)|,
 B'_i=DF^{r_i}(y_i).

It follows by elementary block elimination of the recurrence differences, with any fixed orientation sign removed by absolute value. Along each interim pseudo-orbit step the derivative differs from the corresponding true derivative by O(Λ^{2r}δ_N), from the fixed Lipschitz bound on DF. All derivatives preserve the native uniform thin unstable cone. Their positive expanding periodic slope sequence is defined uniquely by the contracting projective action (as in TRACE572). Comparing to the true periodic slope sequence, the cyclic sum of slope differences is ≤C m Λ^{2r}δ_N by iteration of the uniform contraction and summing the derivative discrepancies. The logarithm of the first-component expansion is uniformly Lipschitz in matrix and slope on this cone. Consequently the positive expanding eigenvalue Λ' of the full pseudo-derivative product is bounded below by

 Λ'≥ J_m^u(p) exp[−C m Λ^{2r}δ_N].

Each factor is symplectic, so the other eigenvalue is its reciprocal, and the total expansion still exceeds a fixed >1 rate to the mth power. This gives

 |det(I−B'_{k−1}…B'_0)|≥c J_m^u(p) exp[−C m Λ^{2r}δ_N].      (5)

Take c_0 further small so Λ^{2r}δ_N=Λ^{4r}logN/√N=o(1/logN). Thus the exponential correction in (5) is exp[o(m/logN)] uniformly, not exp[o(m)] only.

To bound A_p, replace each weight on its disjoint product cube by the upper envelope just obtained, and integrate with measure N^k ∏dy_i (each product cube has volume N^-2k and path weight prefactor N^-k). By injective defect change and (5), enlarge the image to the product boxes |v_i'|≤2δ_N. Each Gaussian link integral is bounded by

 N∫ c_{B_i} exp[−c N vᵀM_i^-1v] dv ≤C c_{B_i} det(M_i)^1/2
                                 ≤C sqrt(σ_i+σ_i^-1)
                                 ≤C (J^u_{r_i}(p_i))^1/2,

where σ_i=||B_i|| is the largest singular value. The last inequality uses the uniformly transverse invariant stable/unstable splitting: the operator norm of DF^{r_i} is bounded by a fixed constant times its unit-vector unstable expansion, since the stable factor contracts. The product of these unstable expansions is exactly J_m^u(p). The additive error integrates to at most C N^{1−ν} δ_N²≤C N^-ν Λ^{4r} log² N=o(1) for c_0 small enough (simultaneously with all earlier conditions). This is a decisive difference from a pointwise relative envelope argument: the uniform norm error costs only its integrated good-defect volume, not the exponentially large number of paths. It is absorbed in the same C√J^u_{r_i} bound. Product of all k integrals and (5) give

 A_{p,m} ≤ C^k exp[C m Λ^{2r}δ_N] J_m^-1 (J_m)^1/2
         ≤ exp[C' m/log N] J_m^-1/2,

proving (3). All powers and constants can be fixed in order: first the short-log norm error and derivative-growth constants, then choose c_0 smaller so 2r≤that window and every Λ^{4r},e^{Cr} factor times N^-1/2 or N^-ν decays by a fixed power. This is uniform in shadow, stride decomposition and outside clock in the fixed proportional corridor.

## 4. Direct physical primitive hard-core consequence for the dense sublinear-slip family

Use the independently established corrected actual dense-slip edge family and its weighted estimate in `native_sublinear_dense_slip_deletion_bowen_extension.md` (source SHA8b3181fa…), together with the primitive hard-core exact completion in `native_primitive_radial_hardcore_selected_seam_deletion.md` (SHA4f9ebef…). On each selected primitive period d∼N the graph of forbidden distinct geometric primitive pairs has weighted edge total ≤exp[−c d loglog N/log N] (for that selected dense temporal-slip family), and degree exp(o(d)) at each vertex by the established two-sided counting of the same family. These are geometric, fixed physical pin statements. The prior corrected primitive amplitudes' absolute values are comparable to the true unstable half-density J_d^-1/2 on these proportional bands (bounded factors/exp(O(d/N²)), as in the actual modulus comparison). There is no graph family or degree estimate for the entire unmatched complement.

In the actual physical determinant-ratio log series, at a selected d replace Tr U_N^d by the sum of b_{p,d} over all period-d shadows just constructed. This equality holds with superpolynomial scalar error by §1, uniformly d∼N. Group the **least-period-d** shadows into actual geometric primitive vertices γ, assigning

 w_γ^G=d^-1 Σ_{p∈γ} b_{p,d}.

Keep every imprimitive term of the shadow trace as an unmarked remainder; do not identify stride-rooted Gabor weights individually with corrected W6 coefficients or assume cyclic phase equality for unequal stride arrangements. The logarithmic prefactor 1/d is exactly the trace-series prefactor. The uniform absolute bound (3) gives |w_γ^G|≤exp(C d/logN) J_d(γ)^-1/2. Consequently the same selected geometric edge family's Gabor weighted absolute total is at most

 exp[C' d/logN] exp[−c d loglogN/logN]
      ≤ exp[−c' d loglogN/logN]

for all large N. Each vertex activity has exponentially small absolute Gabor weight (J_d≥5^d), times bounded scalar ratio prefactors on the microscopic-radius disk; the maximum weighted incident sum is likewise exponentially small by the same exp(o(d)) two-sided neighbor count. Summing over the O(N) selected periods still gives a vanishing (indeed stretched exponential) weighted total. Thus the primitive hard-core recursion applies to the actual Gabor-shadow vertices on the two analytic ratio shores with the previously proved small weighted degree/edge-total hypotheses. This deletes the complete union forbidding ANY multiplicities of these selected pairs, with the hard-core theorem's uniform analytic error. Replacing the selected trace degrees in the full ratio log incurred only the prior superpolynomial scalar trace error times bounded microscopic-radius factors and d^-1 (O(N) terms), so returns to the literal physical ratio cost o(1). This recovers the dense **sublinear** slip deletion in the Gabor physical shadow grouping, not merely the fixed-fraction slip deletion that follows from the older fixed-stride exp(εd) bound. All actual phases are retained.

**Important boundary.** Macrostep Gabor propagation is unrestricted within each macrostep. Inserting a fine-frame or coarse-cell exclusion at intermediate native dates changes the unitary U^{r_i}; the leading squeezed Gaussian estimate is not then automatic. Thus this hard-core deletion is a genuine physical Gabor regrouping, but we do NOT claim simultaneous union of these shadow-pair exclusions and the independent coarse component-trimming operation in a single completed ratio. The latter groups complete Gabor label graphs and completing principal compressions, not primitive trace vertices. Also the selected near-bijection/slip family is not exhaustive: pairs with no near bijection, huge temporal slips, or too sparse slips remain, as do giant near-simple/coarse-overloaded graphs. No lower density ramp, unheated or fixed-microtime local universality or J₂ conclusion follows.
