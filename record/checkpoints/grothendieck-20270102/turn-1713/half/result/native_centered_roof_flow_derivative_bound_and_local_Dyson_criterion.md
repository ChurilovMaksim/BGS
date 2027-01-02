# Native induced-roof angular derivative bound and exact centered-flow Dyson criterion
The physical induced dynamics of 1b22/62959/94aed8/05a2bfb2 has an additional genuine regularity: the derivative of the scaled proper delay in its natural return angular unit is superpolylogarithmically small in angular mean, despite microscopic spectral crossings. This enables a precise conditional route from a genuinely quantum microscopic roof covariance to the stationary Dyson generator. TWO substantive inputs remain open, especially the target-rotation issue; no stationarity or universal spectral law of the actual original operator is deduced.

## A. Native angular derivative bound at the actual return scale
Use thinner smooth aperture of 05a2bfb2, A=QUQ true hard gap ||A^j||≤2^−floor(j/T_o), T_o=O(log³N), a=physical area (or exact rank fraction r/N). Let X(z)=Σ_{n≥1}z^n X_n, X_n=A^{n−1}B, exact G=I+X*X. For every fixed D>0 prove
    ∫ ||a² ∂_θ G(e^{iθ})||_{1,r} dθ/(2π) = o(log^−D N).             (1)
This is actual model-dependent, not a general property of a unitary inner matrix.

Take L=floor(C_D a^−1 loglogN) with C_D large. By 05a2bfb2 exact Kac tail,
    ε_N=N^−1 Σ_{n>L}||X_n||²_HS 
is smaller than any chosen inverse log power (choose C_D accordingly; smooth errors superpolylog small). The hard open power gap shifts this entire positive tail: for integers t≥0,
    Σ_{n>L+t}||X_n||²_HS ≤ ||A^t||² Σ_{n>L}||X_n||²_HS
                                  ≤ 4^−floor(t/T_o) N ε_N.
Discrete summation by parts therefore gives 
    Σ_{n>L} n²||X_n||²_HS ≤ C (L+T_o)² N ε_N,
and same for the full sum with L=0, ε≤1, giving C T_o²N. Indeed writing n²=(L+1)²+Σ_{j=L+1}^{n−1}(2j+1) and exchanging nonnegative sums yields the geometric tail estimate. Parseval for ∂θ X and X yields
    ∫||X'||²_HS ≤ C T_o²N,   ∫||X_>L'||²_HS ≤ C (L+T_o)² N ε_N,
    ∫||X||²_HS=N−r,        ∫||X_>L||²_HS=N ε_N.
Trace-norm product inequalities and angular Cauchy imply the derivative error from replacing G by G_L=I+X_≤L*X_≤L has angular mean normalized by r, after a² scaling, bounded by C a (L+T_o)√ε_N. Since L=o(log N) and T_o=O(log³N), choose the tail budget to beat the desired log power.

For G_L', diagonal n=k coefficients vanish identically:
    G_L'=Σ_(1≤n≠k≤L) i(n−k) z^{n−k} X_k* X_n.
Actual last-visit disjointness and short Egorov (1b22 §4 with 05a2 thinner transition and this growing L=o(logN)) give the sum of offdiagonal normalized trace norms/N ≤ C L³√(aη)+N^−1/2+o, smaller than every log power. Multiply by a² N L/r ∼a L to bound the short derivative. This proves (1). Operator cap ||X||≤C√T_o and derivative cap ||X'||≤C T_o^(3/2) follow by exact row Gramian block Cauchy and geometric inverse (derivative adds at most O(T_o) per block). Thus ||a² G'||≤O(a² T_o²), a fixed polylog, so (1) also upgrades to every fixed normalized Schatten p-th angular moment with arbitrary inverse log power. No differentiation of a semiclassical remainder in N or extrapolation to long-time Egorov occurs.

## B. Exact centered angular vector-field Ward (with target smoothing)
Let V(θ)=V(e^{iθ}) be the actual r-dimensional unitary return family, G=−i V*∂θV. Write h(θ)=tr_r(aG) and H(θ)=aG−hI, exact traceless centered proper-delay matrix. Right invariant derivative D_K of a class function means derivative under V→V exp(i s K) at s=0 with K fixed. Left/right class derivatives at first and second order coincide for fixed K, by cyclic spectrum similarity. Let Φ_{r,M}(V;α) be the smooth bounded local determinant-ratio test with compact gauge, targeting physical eigenphase α, as in maintained compact gauge reflection source. Its microscopic coordinate is x_i=r(φ_i−α)/(2π). Thus changing α shifts origin and ∂_αΦ=−D_IΦ. Also ∂θΦ=D_GΦ exactly. The centered vector field L=a∂θ+h∂α therefore obeys LΦ=D_HΦ. Applying L again along the truly varying H gives
    L²Φ = D_H²Φ + D_{a∂θ H}Φ,
    a∂θ H = a² G'−a h'I.                                  (2)
In particular the correction cannot be silently ignored.

Choose a nonnegative smooth probability density ρ_b(α)=b^-1ρ(α/b) on a shrinking target interval b=b_N (on circle with no wrap for large N), ∫ρ=1, with b inverse fixed polylog. Then b→0, r b²→∞. Expectations below use uniform θ and this independently selected target α solely to state the criterion. It is not the fixed-phase target of the original spectrum. Integrate L² explicitly: θ boundary terms vanish by periodicity; since h depends only on θ,
    E_{θ,α} L²Φ = E_{θ,α} [h² ∂_α²Φ − a h' ∂_αΦ].
This follows from L²=a²∂θ²+2ah∂θ∂α+h²∂α²+a h'∂α and integrating the mixed θ term by parts. Integrating target derivatives by parts against ρ_b gives
    |r^−1 E L²Φ| ≤ C/(r b²) ∫h² + C/(r b)∫|a h'| →0,
using all-moment proper-delay law 05a2 for h² and (1) for a h'=tr_r(a²G'). For the directional correction in (2), a fixed compact gauge test has first eigenangle derivatives integrably localized in the microscopic coordinate: |∂_{φ_i}Φ|≤C_M r (1+d_r(x_i,0))^-2 (or finite shifted comparable kernels). This follows from the positive determinant-ratio derivative decay, compact-gauge cutoff and cot derivative bound in maintained small_reflection_stationarity_forces_dyson_positive_generator_and_sine_pair.md. Therefore integration in α gives ∫ρ_b |∂_{φ_i}Φ|≤C_M/b, uniformly θ,i. For any Hermitian B(θ), spectral derivative D_BΦ=Σ B_ii∂_{φ_i}Φ, so
    |r^-1 E D_BΦ| ≤ (C_M/b)∫||B||_{1,r}.
With B=a²G'−a h'I, (1) makes this tend zero for inverse-polylog b. Consequently the ACTUAL native centered roof satisfies the averaged Ward
    (1/r) E_{θ,α∼ρ_b} D_{H(θ)}² Φ_{r,M}(V(θ);α) → 0.             (3)
This is a nontrivial exact mean-drift-canceled, second-order zero identity for a specific deterministic local roof direction. It does NOT rely on incorrectly treating a mesoscopic target rotation as an O(1/r) shift. The price is explicit mesoscopic TARGET smoothing; the original problem has target exactly1 (phase0) and a single common Θ, hence transfer of this extra target averaging is not automatic.

## C. Precise sufficient microscopic covariance criterion
For regular induced eigenphases (extend smooth class formulas at degeneracies), write x_i=r(φ_i−α)/(2π), k_r(t)=(π/r)cot(πt/r). At fixed Hermitian H the exact second eigenangle derivative gives
    (1/r) D_H² Φ =
      (1/4π²) Σ_{i,j} r H_ii H_jj ∂_{x_i x_j}Φ
      +(1/2π²) Σ_{i<j} r |H_ij|² k_r(x_i−x_j)(∂_{x_i}−∂_{x_j})Φ.              (4)
This follows from phase velocities H_ii and accelerations Σ_{j≠i}|H_ij|² cot((φ_i−φ_j)/2), with removable diagonal collisions in the class Hessian. Thus SUFFICIENT microscopic roof covariance, in the exact averaged screened tests, is
    E Σ_{ij}(r H_ii H_jj−δ_ij) ∂_{ij}Φ →0,
    E Σ_{i<j}(r|H_ij|²−1) k_r(x_i−x_j)(∂_i−∂_j)Φ →0.           (5)
Only their properly combined expectation is required; no pointwise GUE matrix entry assumption. The expectation is same θ and ρ_b target as (3). One may equivalently use the full class Hessian at collisions. Traceless centering corresponds to removing the mean rotation mode; any negligible residual scalar covariance can also be handled by the same target integration.

With (5), (3) implies E G_r^{Dyson} Φ→0, where G_r^{Dyson}=1/2Σ_i ∂_i²+Σ_{i<j}k_r(x_i−x_j)(∂_i−∂_j), up to a fixed nonzero normalization. To turn this into stationarity of the ACTUAL original common-origin limit, also require that the mesoscopic smoothed-target laws (α width b≫r^−1/2) and corresponding compact gauge tests have the same limits as fixed target α=0 at uniform θ, and that the limit has unit component density. Under these explicit extra inputs the maintained screened-positive-ratio and heat-stationarity/relaxation theorems identify Sine₂ (with the stated needed full generator-core closure, and additional UI if claiming original unbounded pair statistics). For the simpler pair-only conclusion use small_reflection_stationarity_forces_dyson_positive_generator_and_sine_pair.md once the same generator identities are supplied.

## D. Genuine missing microscopic covariance and target-rotation obstruction
The proper-delay Exp spectrum and finite induced Bernoulli roof correlations 94aed8d9/05a2bfb2 control the weighted gap spectral measure of centered functions of G on macroscopic gaps and growing-power time averages. They do NOT supply scale-r matrix covariance (5) at gaps O(1/r), or sqrt(r)-scaled partial velocity fluctuations. Actual fixed-target crossing speeds 62959c7c merely concentrate in mean square without those scales. In the exact de Bruijn rigid countermodel 5a1a1e0c all H_ii in the induced V eigenbasis are exactly zero, even though its proper delays are exponential and all fixed induced roof correlations i.i.d.; thus (5) fails already in the diagonal diffusion. Short-return semiclassical branch geometry gives classical commuting roof observables under shifts, not the needed quantum microscopic eigenbasis covariance. A new actual phase-specific estimate is necessary.

Nor can target averaging be silently removed: θ shift δ=aφ/√r corresponds to mean physical target rotation φ/√r, i.e. φ√r unfolded units, not a bounded microscopic target shift. The controlled d297cef6 fixed-target equivalence gives interval error O(|s|σ+s²T/(Na²)) and is insufficient when s≈√r or larger: amplified derivatives are exactly what (3) handles via genuine target smoothing. Stationarity of uniform θ alone does not justify removing that mean rotation at generator scale. This is why the mesoscopic target-transfer premise is explicitly retained above. No actual native stationarity or original J₂ closure is claimed. The concrete gain is actual derivative smallness and an exact zero centered-roof Ward at target-smoothed scale, with a precise microscopic covariance/target criterion exposing the two missing inputs.
