# Fixed-support inverse rigidity from four complete one-step conditional moments, at the literal native coupling

**Registry:** BGS-TRACE-1770. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope.** Exact one-step (m=1,h=0) data, not Heisenberg-time moment estimates. With a fixed finite Weyl score table, exact first four balanced moments of the common-cover one-step law determine the score modulo the unavoidable four half-lattice translates. Two fixed parity-basis Fourier coefficient calibrations select the actual pin. The exact result works at the literal nonzero algebraic value β=N·10^-80 even when β is very large. An independent dimension-free quantitative inverse result holds in projective unitary operator norm at arbitrary β; inversion to scores and stable calibration require a small-β logarithm bound. No claim follows that the native pin is Sine₂, or that high accuracy of long-time conditional moments determines these one-step data.

## 1. Objects and exact theorem

Use the actual native torus automorphism \(R=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(T=R^t\), ordinary integral Weyls W_v on odd N, and the same bare metaplectic unitary M_N in both families. Work in the same preassigned Weyl cover gauge. Let S⊂Z²\{0} be any fixed finite support containing all actual and alternative nonconstant carriers. For all sufficiently large odd N (in particular native S, every N=41^n≥41), distinct v∈S remain distinct and nonzero modulo N. Consider centered Hermitian scores
\[
        A(x)=\sum_{v\in S}g_v e(v\cdot x)W_v,
        \qquad A'(x)=\sum_{v\in S}g'_v e(v\cdot x)W_v,
\]
with algebraic complex coefficients (zero coefficients permitted; the Hermiticity conditions are imposed). Define \(B(x)=e^{i\beta A(x)}M_N\), \(B'(x)=e^{i\beta A'(x)}M_N\). Traces of both scores vanish by the nonzero distinct Weyl carrier assumption. A constant score, if included, is invisible projectively and must be removed before the exact conclusion. The coupling β is a common nonzero real algebraic number; it need not be small.

Since \(R-I=2\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)\), with the latter integral matrix unimodular, the affine fibre for (m,h)=(1,0) is exactly
\[
                 H=\{(a/2,b/2) : a,b\in\{0,1\}\}\subset\mathbb T^2 .     \tag{1}
\]
The closing Weyl W_0 is identity. Put \(\rho_1(U)=\mathrm{Ad}(U)\) on \(\mathcal K=\operatorname{End}(\mathbb C^N)\) using normalized Hilbert--Schmidt norm; \(\rho_s(U)=\rho_1(U)^{\otimes s}\) on its normalized tensor HS space. The actual one-step conditional moment is
\[
          \mathcal M^{(s)}_{0,1}(A)=\frac14\sum_{y\in H}\rho_s(B(y)).      \tag{2}
\]
Define the same object for A′. If
\[
              \mathcal M^{(s)}_{0,1}(A')=\mathcal M^{(s)}_{0,1}(A)
                                 \quad(s=1,2,3,4),                       \tag{3}
\]
then there exists y₀∈H such that
\[
                      A'(x)=A(x+y_0)\quad\text{for all }x .                \tag{4}
\]
Conversely each such translate gives equality not only in (3) but in every compatible conditional physical matrix-distribution for all m≥1 and all h, with the original right closing Weyl. Thus (4) is the **exact complete ambiguity** of this fixed-support inverse problem, already at four balanced moments of the one-step conditional law.

If additionally g_v and g_w are specified and nonzero, and the parity reductions of v,w span \(\mathbb F_2^2\), and the alternative satisfies \(g'_v=g_v,g'_w=g_w\), then necessarily y₀=0. In particular the actual native axis coefficients at v=(1,0), w=(0,1) are nonzero and have the independent parity classes (1,0),(0,1), verified directly from the native table (the horizontal real coefficient at (1,0) is 1/20; the vertical hopping real coefficient is −3/1000). Fixing those two actual complex coefficients calibrates the pin. This shows precisely how additional fixed-symbol structure excludes both the translation ambiguity and the earlier N-dependent high-Fourier-degree surgery. It does not impose a new moment property on the actual native law at long clocks.

## 2. First four complete moments determine an unordered four-atom law

The Hermitian matrices form a real Hilbert space \(\mathcal K_{\mathbb R}\) with inner product \(N^{-1}\operatorname{Tr}(XY)\), whose complexification is \(\mathcal K\). Each Ad(U) preserves this real subspace, where it is represented in an orthonormal Hermitian basis by a real orthogonal matrix. Thus let \(Y_j=\mathrm{Ad}(B(y_j))\) and \(Z_j=\mathrm{Ad}(B'(y_j))\) be four real matrices each, counting multiplicity. On their real ambient matrix vector space choose a single real linear functional \(\ell\) separating all distinct elements of the finite union of the two multisets: the excluded functionals lie in finitely many proper hyperplanes. Tensor evaluation \(\ell^{\otimes s}\) of (3) gives
\[
                   \sum_{j=1}^4\ell(Y_j)^s=\sum_{j=1}^4\ell(Z_j)^s,
                            \qquad s=1,2,3,4.                           \tag{5}
\]
The power sums of four scalars through degree four determine their four elementary symmetric functions by Newton's identities, so the unordered scalar root multisets agree. Because the functional was injective on the distinct matrix atoms, this proves equality of the unordered four Ad-unitary multiset, including all multiplicities. There is no assumption of distinct spectral eigenvalues or simple atoms, and no reconstruction of infinite-dimensional laws from finite-degree moments is being asserted. The dimension-four *number of compatible points* is the reason for the moment cutoff, not the physical matrix dimension. This step uses the full operator-valued moments in (2), not only their scalar characters.

## 3. Exact algebraic projective exponentiation is injective on centered scores

In particular the candidate atom at x=0 equals an original atom at some y₀∈H, so
\[
              \mathrm{Ad}(B'(0))=\mathrm{Ad}(B(y_0)).                     \tag{6}
\]
Equality of adjoint actions on the full matrix algebra is equivalent to equality up to a scalar unitary: the quotient commutes with every matrix unit and thus is scalar. Cancel the common right M_N to get
\[
                      e^{i\beta A'(0)}=c\,e^{i\beta A(y_0)},\quad |c|=1.   \tag{7}
\]
For every algebraic-entry Hermitian matrix H, its eigenvalues are real algebraic, by its algebraic characteristic polynomial. If two distinct algebraic eigenvalues a,b had equal exponentials at fixed nonzero algebraic β, then β(a−b)=2πk for an integer k. For nonzero k this contradicts the transcendence of π; k=0 contradicts a≠b. This is the elementary Lindemann consequence required here, not a simultaneous quantitative Diophantine assertion. The actual score entries at H are algebraic: the ordinary Weyl entries are algebraic roots of unity and the E-Fourier values e(v·y) are signs. Therefore both sides of (7) have exactly their underlying Hermitian eigenspace partitions. Equality up to a scalar identifies the partitions with the same projective eigenspaces, permitting each underlying Hermitian matrix to act by a single scalar on each shared eigenspace, even with repeated eigenvalues.

Write (a'_j,a_j) for the corresponding algebraic eigenvalue pair on any such common eigenspace. Then \(e^{i\beta(a'_j-a_j)}=c\) for all j. Applying the same algebraic injectivity argument to the differences shows that every a′−a is the same real scalar d. Hence A′(0)=A(y₀)+d I. Both scores have trace zero, so d=0. This proves equality at zero, with no smallness assumption on β, no use of approximate logarithms and no presumed algebraicity of c. The original beta is \(N10^{-80}\), a positive rational at every finite dimension, so this exact argument includes all literal native levels, regardless of the growing β.

Finally distinct ordinary Weyl carriers in S are HS orthogonal, \(N^{-1}\operatorname{Tr}W_v^*W_w=\mathbf1_{v=w}\) (scalar conventions do not alter this assertion). Extract coefficients from A′(0)=A(y₀): \(g'_v=g_v e(v\cdot y_0)\) for every v∈S. Then (4) holds identically on the torus. Conversely y₀∈H is an R-fixed point, so B′_m(x)=B_m(x+y₀) and translation x→x+y₀ is a bijection of every affine fibre \((R^m-I)x=h/N\); the right endpoint Weyl W_{Jh} is unchanged. This gives exact equality of all operator-valued compatible moments at all clocks, even equality of the full physical matrix-distribution. Calibration on two parity-basis coefficients gives e(v·y₀)=e(w·y₀)=1, and both characters are ±1 and jointly faithful on H. Thus y₀=0 for the calibrated class. This is a true inverse rigidity theorem, not mere generic identifiability.

## 4. Dimension-free approximate four-atom reconstruction

For real β arbitrary, drop algebraicity for this quantitative part. Suppose
\[
    \max_{1\le s\le4}\|\mathcal M^{(s)}_{0,1}(A')-\mathcal M^{(s)}_{0,1}(A)\|_{2\to2}
                      \le\epsilon .                                    \tag{8}
\]
In the real Hermitian representation above, each Y_j,Z_j has operator norm one. The real operator norm of their real differences equals the complexified op norm (same singular values). We prove for any candidate atom Z=Z_i, with \(d=\min_j\|Z-Y_j\|_{2\to2}\), the explicit bound
\[
                  d\le 32(147\epsilon)^{1/4}.                            \tag{9}
\]
If d=0 there is nothing to prove. Otherwise for each j choose real unit domain/range vectors u_j,v_j with \(|\langle u_j,(Z-Y_j)v_j\rangle|\ge d\) (attainment of the finite-dimensional singular vector bound). Let \(\ell_j(M)=\langle u_j,Mv_j\rangle\) and \(\ell=(1/4)\sum_{j=1}^4t_j\ell_j\) with t_j independently uniform in [−1,1]. For any fixed j, condition on the other three coefficients. The value \(\ell(Z-Y_j)\) is uniform on an interval of length \(\frac12|\ell_j(Z-Y_j)|\ge d/2\), up to a translation. The chance its modulus is ≤d/32 is at most (d/16)/(d/2)=1/8. By the union bound there is a choice of coefficients for which all four absolute differences are >d/32. This functional has coefficient absolute sum \(\le1\). Its evaluation on any norm-one matrix is in [−1,1]. More importantly, evaluation of its tensor power on any degree-s operator has absolute value at most that operator's norm: expand \(\ell^{\otimes s}\) into rank-one tensor matrix-coefficient evaluations, each on unit tensor vectors, with total absolute weights at most \((\sum_j|t_j|/4)^s\le1\). Hence (8) implies the scalar power sums of the Y and Z four-atom lists under this particular chosen \(\ell\) differ by at most 4ε, for all s=1,2,3,4. No ambient-dimension penalty occurs and the functional may depend on the two table families.

Write \(P_Y(z)=\prod_{j=1}^4(z-\ell(Y_j))\) and similarly P_Z. For their kth elementary coefficients write \(e_k(Y),e_k(Z)\), e₀=1. Each \(|e_k|\le\binom4k\) because the scalar atom values are in [−1,1]. The power sums p_i have modulus ≤4. Newton's identity
\[
 k e_k=\sum_{i=1}^{k}(-1)^{i-1}e_{k-i}p_i
\]
applied to the difference gives a bound for \(d_k=|e_k(Y)-e_k(Z)|\) by
\[
             k d_k\le4\sum_{i=1}^k d_{k-i}
                       +4\epsilon\sum_{i=1}^k\binom4{k-i},\qquad d_0=0.
\]
Thus d₁≤4ε, d₂≤18ε, d₃≤44ε, d₄≤81ε, and the sum ≤147ε. At the candidate root z=ℓ(Z), \(|z|\le1\), P_Z(z)=0 so \(|P_Y(z)|\le147\epsilon\). But by construction \(|P_Y(z)|=\prod_j|\ell(Z)-\ell(Y_j)|>(d/32)^4\). This proves (9). Swapping the two lists gives the reverse containment as well: their op-norm Hausdorff distance as sets satisfies the same bound. In general this is a Hausdorff (not labelled-bijection or multiplicity-stability) claim. If all four original atoms are distinct with minimal separation greater than twice this radius, each original neighborhood contains a candidate atom by reverse containment, and disjointness and the four-atom count give a unique matching of the two lists. If collisions are present, that stronger conclusion is not claimed.

For arbitrary β, (9) gives an explicit physical projective pin comparison. For any two physical unitaries U,V, put \(Q=U^*V\) with eigenvalues λ_i. The operator norm of \(\mathrm{Ad}(U)-\mathrm{Ad}(V)\) is \(\|I-\mathrm{Ad}(Q)\|=\max_{i,j}|1-\lambda_i\bar\lambda_j|\). Fix any j₀ and c=λ_{j₀}. Then \(\|V-cU\|=\|Q-cI\|\le\max_{i,j}|1-\lambda_i\bar\lambda_j|\). Therefore the candidate pin B′(0) is within \(32(147\epsilon)^{1/4}\) in physical op norm of a scalar phase times some original B(y₀). This approximates **one of four** original pins, with no guarantee of selecting the calibrated y₀ at large β unless one has a quantitative exponential inverse condition. The exact algebraic result above still selects it when ε=0.

## 5. Stable score inversion and calibration in a small-kick window

For a fixed uniform score norm bound \(\sup_x(\|A(x)\|,\|A'(x)\|)\le C_A\), assume \(|\beta|\,2C_A\le1/4\) and β≠0. Use the y₀ selected by (9) for candidate at zero. Cancel Ad(M_N) on the right, a unitary, to get an op-norm bound \(\delta=32(147\epsilon)^{1/4}\) on
\[
                     e^{i\beta C_{A'(0)}}-e^{i\beta C_{A(y_0)}},\qquad
                 C_H(X)=[H,X].
\]
For Hermitian H the selfadjoint commutator C_H has op norm equal to max difference of its eigenvalues (spectral diameter of H), and hence ≤2\|H\|. The exponentials differ from I in op norm by at most \(2|\beta| C_A\le1/4\). The principal power-series logarithm converges in this ball and equals iβ C_H by scalar spectral calculus (all eigenvalues lie in the principal range). For any X,Y with distance from I at most 1/4, telescoping powers of X−I,Y−I yields
\[
 \|\log X-\log Y\|\le\sum_{k=1}^\infty(1/4)^{k-1}\|X-Y\|=\tfrac43\|X-Y\|.
\]
Consequently \(\|C_{A'(0)-A(y_0)}\|\le (4/3)\delta/|\beta|\). A centered Hermitian matrix has all eigenvalues centered at zero in the mean, so its op norm is at most its spectral diameter. Therefore
\[
                   \|A'(0)-A(y_0)\|\le\tfrac43\delta/|\beta|,
 \qquad |g'_v-e(v\cdot y_0)g_v|\le\tfrac43\delta/|\beta|\quad(v\in S).   \tag{10}
\]
The second inequality follows by normalized Weyl extraction and normalized HS ≤ op norm for matrices. If the two parity-basis calibrations hold with exactly specified coefficients g_v,g_w, a nonzero y₀ flips at least one of them, producing coefficient difference at least \(2\min(|g_v|,|g_w|)>0\). Thus once the bound in (10) is below that positive threshold one necessarily has y₀=0. In an asymptotic weak-kick sequence with uniform score norm and nonvanishing fixed calibration magnitudes, this holds if \(\epsilon=o(|\beta|^4)\). For approximate calibration, subtract the specified calibration errors by triangle inequality. These are explicit finite constants, no N dependence. With fixed support, (10) also gives uniform real-axis score difference \(\sup_x\|A'(x)-A(x+y_0)\|\le|S|(4/3)\delta/|\beta|\). At exact data β large the projective algebraicity injection replaces this small-log argument; neither algebraicity alone nor π transcendence quantifies how near wrapped phases can collide at growing N.

## 6. Scope, source and verification

The native cover, exact right endpoint and Weyl orthogonality are those of TRACE-522/1613; the actual fixed coefficient table of TRACE-1609 supplies the calibration on the independent parity basis (verified in half-character-deck-rigidity.md). All scores are centered and the support must be injective modulo N; a hypothetical score with extra carriers aliased modulo N, high N-dependent Fourier degree or unknown bare map is outside this exact conclusion. This theorem uses exact conditional data at (h,m)=(0,1); the previously established strong raw conditional Haar/scaled growing-genus theorems are at m≈N and are not estimates of these four one-step moments. No conditional semigroup or extrapolation from long-clock averages is assumed. The coefficient calibration cures the exact translation obstruction but does not estimate actual local spectral statistics, native mesoscopic density, or Gibbs resampling residual. The exact original pin remains constrained at fixed physical τ but proving its limiting process requires further dynamics.

There is no full Lean proof asserted. Suggested independent guards: exact Newton-identity recovery of four-atom multisets with duplicates, tensor functional scalarization norm bound, concrete small-ball selection for four matrix atoms, projective-adjoint distance identity, native support/parity coefficient check, and narrow Lean finite Newton error arithmetic. The only transcendental ingredient of exact projective log injection is the standard transcendence of π; it supplies exact injectivity, not a quantitative approximation guarantee.
