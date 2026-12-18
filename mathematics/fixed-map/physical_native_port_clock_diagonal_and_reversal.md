# The physical Schur-return diagonal and reverse-coordinate filtering

**BGS-TRACE-849.** Use the original zero-character fixed-strength Weyl
quantization at \(\tau=10^{-80}\), on the tower \(N=41^n\). Let \(U=U_N\)
and let \(V\) be the actual seven-weak-bond cut of
[FM-007](frozen_seven_cut_reduction.md), retaining the same dense
metaplectic matrix. Select the three rounded position strips
\(Q=Q_0+Q_3+Q_5\), or their reflected choice \(Q_1+Q_3+Q_6\), and set
\(P=I-Q\), \(d=\mathrm{rank}(P)\), \(p_N=d/N\to p=4/7\). Throughout, write
\(K=QVQ|_Q\), \(K_U=QUQ|_Q\), and use operator norms on the stated
coordinate spaces, not normalized Frobenius norms unless specified.
The Schur return to \(P\) is
\[
 \Phi(z)=zPVP+z^2PVQ(I-zK)^{-1}QVP
        =\sum_{j\geq1}z^j A_j,\qquad A_j=PV(QV)^{j-1}P.
\]

For the positive physical-clock diagonal obtained by equal port counts
and cyclic rotations of each rooted port coordinate word **after**
summing the hidden histories coherently, the exact normalized ramp is
\[
 {1\over N^2}\sum_m w(m/N)\,D_m^{\rm ret}
     =\int_0^\infty t\,w(t)\,dt+O_w(N^{-1/2})
\]
for each Lipschitz, compactly supported weight on \((0,\infty)\).
In particular the canonical squared tent gives \(4+O(N^{-1/2})\).
The whole distinct reverse-coordinate class, counted up to the exact
rotation multiplicity in this same return expansion, contributes
\(o(1)\) to the band. These are statements on the actual return of
the original fixed-strength operator, not on an independently chosen
port phase. The exact seven-cut estimate transfers the **total**
physical-window comparison from \(V\) to \(U\); it does not identify
the term-by-term orbit expansion of \(U\) with the return-word
expansion of \(V\). For the canonical CUE value \(8/3\), the unevaluated
signed complement would have to tend to \(-4/3\). Neither that
conclusion nor a microscopic spacing law is proved.

The inputs below are the original classical small-perturbation bounds
[FM-001](fixed_model_symmetry_theorem.md), the exact comb and real
contour calculus in [TRACE-756](physical_native_pinned_open_slab_escape.md),
the weak-cut conversion and clock comparison of FM-007, and the
direct position-intensity estimate of [FM-021](position_chain_mixing.md).
The [finite control](../../computations/verification/replay_bgs_native_port_clock_exact.py)
certifies the rational transfer contraction and exact window moments only (only moments zero and one are used in this proof). It does not certify the new analytic argument or run the
native quantum system at large dimension.

## 1. A three-strip projected contour

Use TRACE-756 S2 exact finite half-grid comb (all variables for a cyclic trace) and its one-step branches of \(F_0+G\), \(\hbar=(2\pi N)^{-1}\), \(|C_\hbar|=(8\pi\hbar)^{-1/2}\), exact amplitude bounded by 1.001, and same primitive image/digit counting. For any prescribed labels lift the intervals with centers \(c_j=(j-3)/7+O(1/N)\) and half-width \(1/14+O(1/N)\). Cut ends midway between grid sites. Each coordinate is real or an alias on one of the finite contour pieces from S2. Fix the aliases and use \(g_i=\partial_i S\) at the vector of all real parts \(x\). The raw branch identity and bounds are
\[
g_i=(D_i-6t_i+t_{i-1}+t_{i+1})/4+e_i,\quad |e_i|<10^{-58},\quad |g_i|<.65,\quad
t_i=x_i-c_{j_i}.
\]
\(D_i=d_i-(6c_{j_i}-c_{j_{i-1}}-c_{j_{i+1}})\in[-2,2)\) with integer \(d_i=\ell_i-3\ell_{i+1}-4k_i\). Given all \(d_i\) and \(\ell_1\), successive branch images and aliases are uniquely determined modulo 4 or fail the closing condition. Bound by four starting images. For cyclic trace, \(|C_\hbar|^m\) is the common prefactor; for an entry with two endpoints fixed, \(|C_\hbar|^m/N\). Use the exact periodized four-image sum on the chosen real lifts first. For each fixed image choice, select the integer turns and then apply the finite half-grid contour as in TRACE-756 S2; a single image need not be separately periodic.

Let R be the set of real variables, and \(H_{RR}\) the principal submatrix of the base negative Hessian \(H=1.5I-.25(\mathsf{shift}+\mathsf{shift}^*)\) (cyclic or open path). It satisfies \(I\preceq H_{RR}\preceq2I\). Take the unique
\[
v_R=\arg\min_{\ |v_i|\le h_i(x_i)}\big(\tfrac12 v_R^TH_{RR}v_R-g_R^Tv_R\big),\quad
h_i(x_i)=\min(\operatorname{dist}(x_i,\partial J_i),\delta)
\]
for fixed small strip height \(\delta>0\). This is a fixed point of \(v\mapsto \mathrm{proj}_{[-h,h]}(v+(g-H_{RR}v)/2)\), a \(1/2\) contraction in Euclidean norm for fixed x. The box and g are globally Lipschitz in x; contraction with parameter gives Lipschitz v. Each v_i vanishes on its own two faces. Therefore the Lipschitz graph deformation \(x_R\mapsto x_R+i v_R\) is exact by the Stokes deformation of TRACE-756 S3: the side-face pullback contains \(dz_i=0\) on the face where \(x_i\) is fixed, and piecewise linear triangulation followed by a Lipschitz limit justifies the deformation. Alias denominators are independent of real-deformed variables. The aliases and real parts use the gradient and analyticity estimates of TRACE-756 S3.

Put \(u_R=g_R-H_{RR}v_R\). KKT gives u_i=0 at free dates and \(u_i v_i=|u_i||v_i|\) at active dates, ignoring faces of measure zero. The imaginary part of the quadratic action is exactly the real gradient dotted with all imaginary displacements; perturbative errors are at most \(10^{-50}\sum v_i^2\) by the edgewise Taylor estimate of TRACE-756 S3. Alias denominators supply damping \(e^{-|v_i|/\hbar}\), so retain \(2e^{-.34|v_i|/\hbar}\) there. On the real group the modulus is bounded using
\[
g_R\cdot v_R=v_R^TH_{RR}v_R+\sum_{\mathrm{act}} |u_i||v_i|.
\]
Reserve \(10^{-8}\) of the real quadratic form for bad dates and harmless Taylor error, leaving factor \(1-2\cdot10^{-8}\) for the main Gaussian integrations. Fix the active signs/edge-or-saturation branches and condition on their x coordinates. Let F denote the free dates. Then \(v_F=H_{FF}^{-1}(g_F-H_{FA}v_A)\). The map \(x_F\mapsto g_F\) is injective by strict negative definiteness on the rectangle; \(D_{x_F}v_F=-I+O(10^{-56})\) in op norm. The graph Jacobian is block triangular with active diagonal moduli at most \(\sqrt2\) (each active \(v_i\) equals signed distance or signed constant) and free block determinant bounded by \((\sqrt2+O(10^{-56}))^{|F|}\). The change \(x_F\mapsto v_F\) costs at most \((1-O(10^{-56}))^{-|F|}\). These assertions hold a.e.; justify on a fixed active pattern by its explicit smooth formula at density/differentiability points, covering by finitely many patterns for fixed m.

Complete the free Gaussian square with Hessian \(H_{FF}\). The residual Schur Hessian on active v is \(\succeq I\) since \(H_{RR}\succeq I\) and minimizing over free v leaves at least \(\|v_A\|^2\). The determinant of a free path block of length p is \(r_+^p(1-q^{2p+2})/(1-q^2)\ge r_+^p\), \(r_+=(3+\sqrt8)/4\), \(q=3-\sqrt8\); full cyclic free determinant is \(r_+^m(1-q^m)^2\) and incurs a single absolute constant. Thus each good free variable costs below
\[
1.001\,(4r_+)^{-1/2}(1+O(10^{-8}))<.41465.
\]
An active date at a specified end costs at most \(1.001\sqrt2|C_\hbar|\int_0^\infty e^{-(1-2\cdot10^{-8})v^2/\hbar}dv<.251\). The Gaussian and active factors are obtained by integrating the selected subregion bounded by product majorants, enlarging the free v-domain first. No independence of active-set classifications is assumed.

Declare bad: an alias, any real date with \(|v_i|>\eta=10^{-10}\), or any active real date with \(|u_i|>\eta\). The alias integration costs \(O(\hbar)\) before its \(|C_\hbar|\). For \(|v_i|>\eta\) use the reserved quadratic fraction to gain \(e^{-c\eta^2/\hbar}\) per such date; saturation branches are in this category for \(\delta>\eta\) and their bounded real lengths are harmless. At remaining active bad dates \(|u_i|>\eta\), the linear factor integrates \(O(\hbar)\) along a distance branch. Include two ends, sign choices and at most four digit choices into absolute constants. Each actual bad date therefore costs \(C/\sqrt N\) per date after normalization. A nonbad date affected by nearby bad dates can always be charged an absolute O(1) bound with both edges allowed.

## 2. A Green test for all clean histories

For a fixed bad set mark every date at cyclic (or path) distance at most 4 from a bad date as dirty. A target i not in this halo has \(|g_{i+k}|\le3\eta\) for \(|k|\le3\) from KKT and the row-sum 2 of H, since the seven-date window and its neighbors have no bad dates. Each clean-tested \(D_{i+k}\) thus equals \(y_{i+k}/7+O(1/N)\) with \(y\in\{-4,\ldots,4\}\) and
\[
 y_{i+k}+2-j_{i+k-1}-j_{i+k}-j_{i+k+1}\equiv0\pmod7.
\]
Here \(6\equiv-1\pmod 7\), \(c_j=(j-3)/7+O(1/N)\), and \(|D|\le8(1/14+10^{-8})+12\eta+O(10^{-56})<.581\). Test the center via the exact Green sequence \(G_k=q^{|k|}/\sqrt{32}\). Multiplying \(6t_j-t_{j-1}-t_{j+1}=D_j-4g_j+4e_j\) by \(G_{j-i}\) for \(|j-i|\le3\) telescopes, up to \(G_4(t_{i-3}+t_{i+3})-G_3(t_{i-4}+t_{i+4})\). Thus the truncation error from the four exterior terms is \(\le 2(.072)(G_3+G_4)<.030q^3\). For the numerical test use the rational value
\[
 \widehat t_i=\frac{176776695}{7\cdot10^9}\sum_{|k|\le3}\left(\frac{171572875}{10^9}\right)^{|k|}y_{i+k}
\]
and error \(E=10^{-8}+.030(171573/10^6)^3\). This error exceeds Green truncation, rational rounding (both scalar errors less than \(3\cdot10^{-10}\), the total effect less than \(2\cdot10^{-9}\)), gradient error (\(\sum 4G_k\le1\), so ≤\(3\eta\)), and center rounding for large N. If \(|\widehat t_i|-E>1/14+10^{-8}\) there is no contribution. A good active boundary is possible only if \(|\widehat t_i|+E\ge1/14-10^{-8}-10^{-10}\). If active, the end sign is uniquely determined by the sign of \(D_i\): \(6|t_i|-|t_{i-1}|-|t_{i+1}|-4|g_i|-O(10^{-56})>.28\). This is a one-face boost, not two. The finite control implements these inclusive tests with the stated rational upper errors.

## 3. Exact certificate, halo and weak cut

Use labels (0,3,5) and state consisting of eight consecutive labels and the six corresponding centered digits (compatible by the congruence). Appending one label and compatible digit gives the seven-digit window, checks the central clean date, then shifts by one. Retaining edges carry weight 41465/100000, or 66565/100000 if the good active one-face branch is possible. There are 36,864 states, 88,868 edges retained, 468 of the latter type. Starting with vector \(10^9\mathbf1\), multiply by \(T\), rounding each component up to an integer at every step. Exact integer arithmetic gives max of 969,025,289 at step 400. Thus \(\|T^{400}\|_\infty\le.969025289<1\), and \(\|T^L\|_\infty\le C_0\beta^L\) with \(\beta=(.969025289)^{1/400}<1\).

For full bad-set accounting, embed T by zero extension in a finite history alphabet permitting all possible digits \(y\in[-15,15]\cap\mathbb Z\) at dirty dates. A clean edge includes only y in [-4,4] in its window as shown; its state is a genuine T state. With dirty sites allow arbitrary compatible states/moves at O(1) cost and a factor \(C/\sqrt N\) at each actual bad date. Group consecutive clean runs; there are at most \(|D|+1\) with \(D\) the dirty set, and total upper bound for fixed bad set \(B\) is \(C_1 C_2^{|D|}\beta^{m-|D|}(C/\sqrt N)^{|B|}\). Cyclic closes cost a fixed state-space constant (trace of a product of nonnegative finite matrices), not an exponential in m. Since \(|D|\le9|B|\), summing all bad sets costs \(C_1[\beta(1+C_3/\sqrt N)]^m\), bounded by \(C_1\rho^m\) for any fixed \(\rho\in(\beta,1)\) and large N. Fixed endpoints may force the first/last \(O(1)\) internal dates dirty; elsewhere exact same T. Include bounded m separately by absolute fixed-date analytic contour. Reflection \(j\mapsto6-j\) flips all \(y_i\) signs and preserves the absolute Green test; these labels map to (1,3,6). Keep only literal U analytic estimates; the weak-cut comparison is made directly in §2 below.


For cyclic chains the bound is \(|\mathrm{Tr}\,K_U^m|\leq C\rho^m\).
For a fixed-end chain the same calculation, with the endpoint halo
described below, yields entry bounds \(C N^{-1/2}\rho^m\).
The latter give \(\|K_U^m\|\leq C\sqrt N\,\rho^m\).
All constants may depend on the fixed strength, not on chain length
or \(N\). No estimate for a four-strip hidden aperture is used.

## 2. Arbitrary endpoints and a return-intensity gap

### Endpoint-safe contour and microscopic memory cutoff

Apply the projected contour of §1 to the open chain of j steps with j−1 interior Q masks and both endpoints fixed in P. For clarity on endpoint freedom, the underlying exact TRACE-756 S2 finite comb allows arbitrary lifted endpoints. Give each endpoint its nominal rounded slab label among all seven and center c_0,c_j, so endpoint |t_0|,|t_j|≤.072, just like internal real parts. This does not impose a new quantum endpoint projection. The alias-turn integers can still be chosen uniquely to make each conditioned D_i∈[−2,2) (each endpoint label merely changes the real b_i=6c_i−c_{i-1}−c_{i+1}); the raw gradient bound is still (2+8·.072)/4+tiny<.65 including the adjacent internal dates. Thus the same alias damping and projected-saddle Gaussian bounds apply. Mark the first/last four to five internal dates dirty (constant cost) to ensure a clean Green test sees only Q slab labels. The transfer pressure is the same, j−1 integrations remove j−1 factors of \(|C_\hbar|\) from the exact entry prefactor \(|C_\hbar|^j/N\), so the remaining factor is O(N^-1/2). Bounded j are covered by the same finite-date contour estimates. Conclude
  max_{xy}|[P U(QU)^(j−1)P]_{xy}| ≤ C N^-1/2 ρ^j, j≥1, ρ<1.        (2)
Consequently each row and column of these return matrices has ℓ² norm ≤Cρ^j.

For V replace U by the FM007 weak cut. For j≤m0+2 with m0=C0 logN, the op-norm telescope costs Cτ j/N (also bounds each entry and row/column ℓ² error). Choose C0 so ||(QUQ)^m0||≤N^-2. Then ||K_V^m0||≤N^-2+Cτ m0/N=ν_N, and ||K_V^m||≤ν_N^floor(m/m0). Thus summing j>m0+2 costs O(m0 ν_N) in op norm. It follows simultaneously that
  sup_θ max_xy |Φ(e^{iθ})_{xy}|≤C N^-1/2,
  limsup_N sup_θ max_{row or col} || Σ_{j>J} e^{ijθ} A_j ||_{ℓ²(row/col)}≤Cρ^J.  (3)
In the first inequality compare the sum through m0+2 entrywise to (2), and note the total telescope/tail O(log²N/N)=o(N^-1/2). Pushing out to j>3m0+2 gives sum of op norms O(m0 ν_N^3)=o(N^-1), and hence a true boundary microscopic polynomial approximation (polar correct if wanting an exactly unitary boundary matrix). The sharper angle-wise intensity proof below does not depend on the polar correction.

### Fixed-length direct–long interference

For fixed j≥2,
  ||A_1∘overline{A_j}||_op→0,
  max_x |Σ_y (A_1∘overline{A_j})_{xy}| + max_y |Σ_x (A_1∘overline{A_j})_{xy}|→0.       (4)
Here ∘ means entrywise product, and the sums inside moduli are complex. FM007 weak-cut error vanishes in (4) by row/col Cauchy and Schur (all finite-word factors contractions), so work with U. First replace each interior Q by a smooth real 0≤χ_ε(q)≤1 equal to Q away from ε seam strips and endpoints for large N. Leave P on external row and column. The corresponding j-step plane propagator with smooth position multipliers is the same exact composition as in [the fixed-power comb calculation](fixed_power_plane_comb_flatness.md), §§1–3, with ∏χ_ε(u_i) in the amplitude. It still intertwines integer Weyl translations by L^j because the extra multipliers commute with all integer translations. Thus the exact comb periodization has the finitely many b_j image starts, where L^j=[a_j,−b_j;−c_j,a_j]. At fixed j and ε, stationary phase yields finitely many WKB terms of prefactor N^-1/2 and entry error O_{j,ε}(N^-3/2), the endpoint actions being the critical values of j-step real chains of
  F(Q,q)=−(3Q²−2Qq+3q²)/8+G(Q,q).
This is uniform in physical endpoints on the compact grid. The real chain has a coercive negative Hessian \(\mathcal H\) in the j−1 internal variables, diagonal −1.5+O(10^-58), off-diagonal .25+O(10^-58), bounded away from zero. The smooth multipliers do not change the phase. The fixed-dimensional oscillatory integrals at infinity are cut off by repeated nonstationary integration by parts as in the regulator version of that calculation: outside a fixed neighborhood of the unique critical point, |\nabla S|≥c|x−x_*|; all amplitude derivatives are uniformly bounded for fixed ε and other fixed data. The usual finite-dimensional leading amplitude involves only the product of bounded mask values and exact one-step amplitudes at the saddle, and the inverse square-root of the Hessian determinant. Thus, for fixed j, the limsup of √N times the sup norm of every smooth-prefix entry is bounded independently of ε; derivative constants and the remainder may depend on ε. The exact one-step amplitudes and their derivative bounds on a real substrip are uniform in \(\hbar\) by the maintained analytic amplitude bound.

Write c_i=F_{Qq} on each edge. They lie in [.24999,.25001]. For each image action S_j at the nondegenerate saddle, implicit differentiation and the tridiagonal end-to-end cofactor give
  (S_j)_{Qq} = c_1 c_j [(-\mathcal H)^(-1)]_{1,j-1}
             = (∏_{i=1}^j c_i)/det(-\mathcal H) ∈ (0,.064), j≥2.
Indeed -\mathcal H≽(1−10^-4)I. In contrast each direct image has F_{Qq} near .25. For the pure endpoint derivatives,
  (S_j)_{qq}=F_{qq}+c_1² [(-\mathcal H)^(-1)]_{11},
  (S_j)_{QQ}=F_{QQ}+c_j² [(-\mathcal H)^(-1)]_{j-1,j-1}.
The diagonal inverse terms are at least 1/(1.5001) by Cauchy–Schwarz for a positive Hermitian matrix and at most 1/(1−10^-4). Thus subtracting the pure derivative of any direct image leaves a positive quantity in [.039,.067], at either endpoint. All bounds permit arbitrarily different integer starts of the two branches. No assumption of cancellation between images is made: the following estimates are on each fixed pair of images separately.

For a pair of leading WKB terms the cross matrix has size 1/N times a smooth amplitude and phase e^{2π i N φ(x,y)}, with .18≤|φ_xy|≤.26 and constant sign. Row differences of the phase have y-derivative of fixed sign in [c|x−x'|, C|x−x'|] in magnitude, and bounded rescaled variation in y on the compact domain. Discrete first-derivative summation by parts gives summed kernels ≤C min(N,1/|x−x'|): subtract successive values using their increments modulo 1, bounded away from any nonzero alias and at distance ≥c|x−x'| from zero. The derivative of the slowly varying denominator costs O(1/|x−x'|) after summing via its total variation; amplitudes and seams of the P column support cost a bounded variation factor. Hence the TT* norm gives O_j,ε(sqrt(log N/N)) for the cross op norm. For individual row sums use the positive (up to overall sign) pure yy derivative difference in [.039,.067]. As a function of the integer index yN, the phase in turns has monotone first derivative and second derivative between .039/N and .067/N. Remove O(√N) sites where the first derivative lies within N^-1/2 of an integer (bounded number of such intervals). First-derivative summation by parts on the remaining intervals and on each physical P component gives O(√N) unnormalized; smooth amplitudes contribute bounded variation. Likewise column sums using the pure xx derivative. The O(N^-3/2) single-matrix entry remainders cause o(1) cross op norm by Schur, and o(1) row/col sum error. This proves (4) at fixed smooth χ_ε.

Pass back to hard masks in row and column ℓ² norm, not merely global normalized HS. When applying the telescoping expansion to a row, choose each product's smoothed masks on the side adjacent to that row. The row prefix up to the mask error then has smooth-prefix entries of size ≤(C_j+o_{j,ε}(1))N^-1/2, by the preceding smooth stationary phase. The current mask error is supported on O(ε N+1) sites, and the suffix is a contraction. This costs limsup C_j√ε per term in row ℓ². Reverse the telescope for columns. For cross intensity and its sums, Cauchy in each real row and each real column gives absolute sum difference ≤C_j√ε, because all matrices are contractions and one factor is the row/col-small error. Then ε→0 proves (4) for the actual hard return coefficients. Ties in real stationary phases, other branches and return routing do not affect the Hessian difference argument.

### Uniform in angle and explicit gap

Write T_θ=∑_{j≥2}e^{ijθ}A_j and C_θ=e^{iθ}A∘overline{T_θ}. Equation (4) controls each fixed summand in C_θ uniformly in θ since its coefficient is a scalar of modulus one. The tail row/column estimate (3) and contraction of A give by Cauchy an absolute row-sum and absolute column-sum bound O(ρ^J)+o_N(1) for the tail entrywise product. By the Schur test this bounds its op norm as well. Let J→∞ after N. Thus
  sup_θ (||C_θ||_op + max|row sums C_θ| + max|column sums C_θ|) →0.          (5)

The matrix |A|²= P |V|² P in the physical coordinate basis (notation | | entrywise). The one-step FM021 position mixing plus the FM007 weak-cut norm error give
  limsup_N || |A|²−p_N J_d ||_op ≤10^-64, p_N=d/N.              (6)
For V vs U one can use the tensor isometry e_x↦e_x⊗e_x; compressing W⊗\overline W gives |W|², so the intensity norm difference is at most 2||V−U||. Also the row and column sums of |A|² are uniformly p+O(τ)+o_N(1), not just an L² bound. For U sandwich the sharp q mask P between nonnegative smooth q masks with integrals p±O(ε); one-step operator Egorov (FM007 (10)) and its inverse compare their diagonal matrix elements after U conjugation with \(\int a(q_T(x,y))dy\), for T=F or F^-1. For a fixed smooth symbol the position-basis diagonal is this p integral up to uniform o_N(1), because all p Fourier coefficients at nonzero multiples of N have summable tails. At fixed x the map y↦q_T(x,y) has degree ±4 and derivative of constant sign and absolute size 4+O(τ) by FM001 C¹ closeness of F or F^-1 to its linear cat. Thus the integral is between (1±Cτ)\(\int a\), uniformly x. Let ε→0. FM001's displayed derivative bounds allow generous constant 10^7 here; hence the O(τ) bound is smaller than the spare 10^-63 in (1). V follows by the same op-norm comparison before taking diagonals of VPV* or V*PV.

Finally M_θ=|A|²+|T_θ|²+2 Re C_θ is bistochastic by exact unitarity of Φ. The nonnegative matrix |T_θ|² has maximum row and column sums ≤1−p+O(τ)+o_N(1) by (5) and the uniform direct mass just proved. Its op norm has that same upper bound by Schur. Constants are a reducing subspace for M_θ; use (6) on the mean-zero subspace and (5) for the last term. It follows that, with \(J_d=d^{-1}\mathbf1\mathbf1^*\),
\[
 \limsup_N\sup_\theta\|M_\theta-J_d\|
 \leq 3/7+10^{-63}<1/2 .
 \tag{1}
\]
The bound on square-sum rows and columns, and flatness of the entries
of \(\Phi\), hold uniformly in the angle by (3).


### Trace of the delay operator

Write \(q=N-d\). A Schur determinant of the block matrix with first
row \((zPVP,zPVQ)\) and second row \((-zQVP,I-zK)\), followed by changing
the sign of the latter block row, gives the exact identity
\[
 \det\Phi(z)=(-1)^q z^d\det V\,
       {\det(zI_q-K^*)\over\det(I_q-zK)}.
\]
At \(|z|=1\), \(\Phi\) is unitary by the block-unitary realization, and
\(\Gamma(z)=\Phi(z)^*z\Phi'(z)\) is Hermitian. Its trace is
\[
 \mathrm{Tr}\,\Gamma(z)
    =N+2\Re\sum_{m\geq1}z^m\mathrm{Tr}\,K^m
    =N+O(1).
\]
For \(m\leq 2m_0\) nuclear telescoping by FM-007 bounds
\(\left|\mathrm{Tr}(K^m-K_U^m)\right|\) by \(C m\tau/N\).
After \(2m_0\), the block ratio \(\nu_N\) gives
\(\sum_{m>2m_0}|\mathrm{Tr}\,K^m|=O(Nm_0\nu_N^2)=o(1)\).
Together with \(\left|\mathrm{Tr}\,K_U^m\right|\leq C\rho^m\),
these estimates justify the absolutely convergent trace identity and
the uniform error. They also justify bounded fixed angular derivatives
of the correction, by inserting \(m^a\) for any fixed \(a\).

## 3. Physical-clock diagonal

### Exact positive clock measure

This addendum uses (1) and the exponentially short physical return memory, not a phase-averaged completion. It controls one positive diagonal part only, not interference of distinct coordinate cycles or distinct port-visit counts.

For an ordered rooted port coordinate cycle C=(x_1,...,x_k,x_1), write f_C(w)=∏_i Φ(w)_{x_i,x_{i+1}}. Let
  p_{m,k}=Σ_C |[w^m] f_C(w)|²,
  B_{θ,N}(s)=Φ(e^{i(θ+s)}) ∘ overline{Φ(e^{iθ})}.
Exact Fourier orthogonality and the trace expansion give
  Σ_m p_{m,k}e^{ism} = ∫ Tr B_{θ,N}(s)^k dθ/(2π).                 (7)
The total nonnegative mass tends to 1 uniformly for k comparable to d by (1). Proper-period coordinate cycles have exponentially small total positive mass, by applying the same max-entry and shorter-word stochastic trace bound as in FM021 at s=0 before the θ integral. Thus adding exact cyclic-rotation multiplicities gives k times this positive mass up to exponentially small error for k≍d. Formula (7) only sums squares *within labelled cycles*, after coherent Fourier coefficient extraction; it is not the squared sum of the coefficients over cycles.

The analytic perturbation s↦B_{θ,N}(s) has uniformly bounded first three derivatives on a small complex disc, for all θ and N sufficiently large. To verify the disc, pick r>1 close enough that rρ<1 and r^{m0}≤N^{1/4} for m0=C0 logN in §1. The entry contour estimates amplified by r^j are summable for U; the cut/tail bounds in §1 still give weighted error O(N^-3/4 log²N) at j≤m0+2 and in the remaining blocks because r^{m0}ν_N=O(N^-3/4 logN). Thus the matrix Φ(z) has entries bounded by C/√N uniformly |z|≤r; restrict a smaller disc and apply Cauchy, then Schur to the entrywise product with Φ(e^{iθ}). By (1), at s=0 the constant line is isolated with eigenvalue 1 and the mean-zero op norm is below 1/2 for all large N. Resolvent perturbation on fixed circles separates a simple λ_{θ,N}(s) near 1 from all other eigenvalues of modulus ≤.75 throughout a smaller fixed disc, uniformly θ. The latter spectral trace contribution is bounded by d(.75)^k even if nonnormal, and the same exponential bound with fixed derivative constants holds near zero. The ordinary first-derivative formula is
  λ'_{θ,N}(0)=i Tr Γ(e^{iθ})/d=i(N/d+O(d^-1)),                  (8)
uniformly by the exact open-delay trace and the compressed trace estimate in the preceding paragraph. Consequently for k≍d, the normalized clock distribution \(m/k\) converges to \(1/p=7/4\) by setting s=u/k in (7), with variance O(1/k). Equivalently it has first moment kN/d+O(1) and variance O(k) in the original integer clock m. These assertions already need no computation of the second-order coefficient beyond uniform derivative bounds.

### Diagonal in the original physical clock

This result follows already from (7)–(8) and the O(k) variance, without invoking a central limit theorem. The exact Schur/log expansion is
  Tr V^m − Tr K^m = Σ_{1≤k≤m} (m/k) Σ_C a_C(m),      a_C(m)=[w^m] f_C(w).
Define the physical return-diagonal part of the squared amplitude by selecting equal k and cyclic rotations of each rooted port coordinate cycle:
  D_m^ret= Σ_{k≤m} (m/k)^2 Σ_C d(C)|a_C(m)|²,
where d(C)≤k is its least cyclic period, also the number of distinct rooted rotations. This is a true positive subcollection of the squared Schur-return expansion; intermediate Q histories have already been summed coherently before the coefficients a_C are squared. In contrast the usual closed-coordinate diagonal rotates the entire resolved history, including Q. They are not defined by the same individual summands.

For any compactly supported Lipschitz weight w on (0,∞),
  (1/N²) Σ_m w(m/N) D_m^ret = ∫_0^∞ t w(t) dt + O_w(N^-1/2).            (10)
Indeed on k∈[cN,bN] all proper-period coordinate cycles contribute total exponentially small mass, uniformly k, by the (7) s=0 argument, and otherwise d(C)=k. Under the normalized positive p_{m,k} law, (8) and the variance bound imply E|m/k−1/p_N|≤C/√k for k in this range. The uniformly Lipschitz bounded function \(u^2 w((k/N)u)\) therefore replaces \((m²/k) w(m/N)\) under that measure by \(k/p_N²\, w(k/(p_N N))\) with expected error O_w(√k). Its mass is 1+O(d (1/2)^k). For k below cN, let [a,b]⊂(0,∞) contain the weight support and use the fixed r>1 justified above:
  Σ_m r^(2m) p_{m,k} = ∫ Tr [ |Φ(r e^(iθ))|² ]^k dθ/(2π) ≤ d C^k,
where | | is entrywise and Schur applies to the bounded row/col masses of that entrywise nonnegative matrix. Choosing c>0 sufficiently small, m≥aN has exponentially small mass for k≤cN. Values k>bN contribute zero because each return has clock length at least 1. Summing the O_w(√k) errors and taking the Riemann sum gives (10), including the exact rounded density p_N=d/N. On the canonical squared tent this positive actual Schur-diagonal part is 4+O(N^-1/2), so a CUE plateau for the full band would require its still-unevaluated signed remainder to converge to −4/3. No sign estimate of that remainder is made.

Finally,
\(\mathrm{Tr}\,K^m=o(N^{-D})\) for all fixed \(D>0\) and \(m\asymp N\)
by the block bound. Thus the squared-band contribution of \(K\)
and its cross term with the complete trace are \(o(1)\).
The fixed-BV Heisenberg-window comparison of FM-007, Eq. (15),
transfers the full canonical energy between \(V\) and \(U\) with
error \(O(\tau/\log N)\); the subtracted constant background cancels
in this comparison. Since the tent integrates to \(8/3\) and has
center \(3/2\), the diagonal first moment is \(4\). Subtracting this
proved component from a putative CUE value \(8/3\) gives the necessary,
not established, signed remainder \(-4/3\).

## 4. Reverse-coordinate filtering

### Periodicity of forward and reversed action corrections


For completeness, the filtering is an assertion on the entire return
with the hidden histories summed first. Uniformly for real
\(\theta,\phi\), we show
\[
 \|\Phi(e^{i\theta})\circ\overline{\Phi(e^{i\phi})^{\mathsf T}}\|
   +\|\Phi(e^{i\theta})\circ\Phi(e^{i\phi})^{\mathsf T}\|
 \longrightarrow 0.
\]
Here \(\circ\) denotes entrywise multiplication.


Use t=τ/(2π), L=S^-1, \(\Lambda=3+2\sqrt2\); use s locally for a backward date, distinct from the Bloch variable of §3. The phase \(F_t=F_0+G_t\) on the real cover is the exact one-step phase of the maintained four-image parametrix; \(F_0(Q,q)=-(3Q²-2Qq+3q²)/8\), \(\partial_t G_t|_{0}=g(Q,(q-3Q)/4)\) by the exact Hamilton–Jacobi equation. The toral invariance relation
  \(G_t(Q+(L n)_q,q+n_q)=G_t(Q,q)\) for \(n\in\mathbb Z²\)
is exact: the bare phase difference is affine and its \(Q\)-derivative shifts by the integer \((Ln)_p\), so HJ uniqueness and periodicity of g preserve it. This is the integer-translation form of the phase relations in [the maintained four-branch phase](four_branch_parametrix.md), §§2,4. The correction \(G_t\) has C³ norm bounded by \(10^{16}|t|\) from the exact amplitude proof (4),(5); the C¹ Taylor remainder from \(t g(Q,(q-3Q)/4)\) is ≤\(10^{52}t^2\) by the maintained fixed-time estimates, with spare constants. These bounds hold on the entire real endpoint space.

For j physical steps let \(L^j=[a_j,-b_j;-c_j,a_j]\), \(b_j>0\). Compose j plane phase edges and eliminate the j−1 interior position coordinates at their unique real concave saddle. The bare action is \(F_j^0(Q,q)=-(a_j Q²-2Qq+a_j q²)/(2b_j)\) up to an irrelevant constant. Write the actual action as
 \(F_j^0(Q,q)+G_j^{\rm f}(X)\), \(X=(Q,(q-a_j Q)/b_j)\).
The bare orbit positions are the q-components of \(S^s X\), \(s=0,\ldots,j\), in backward order. Translating X by any integer shifts the entire stationary chain by the corresponding bare integer orbit; every \(G_t\) edge is invariant and the displaced stationarity equation is unchanged. Hence the correction \(G_j^{\rm f}\) is periodic on the ordinary phase-space torus X. Formally, write the action at the stationary correction by expanding about the bare extremum as a fixed bare quadratic correction plus \(\sum G_t\) on the shifted chain; both terms are invariant under these integer orbit shifts. This avoids inferring individual branch periodicity on endpoint q coordinates with period one: X is the variable which is toral. For input image q+u, its correction is \(G_j^{\rm f}(X+(0,u/b_j))\) exactly.

At first order in t the stationary correction contributes no linear term, so
  \(\partial_t G_j^{\rm f}(0,X)=\sum_{s=0}^{j-1}g(S^s X).\)
For the reversed action \(F_j(q,Q+u')\), with the original endpoints now exchanged, the bare terminal phase point is
  \(X_{\rm rev}=R S^j X+(0,u'/b_j)\), \(R(q,p)=(q,-p)\).
Extra forward integer image shifts merely add constant affine translations to both descriptions. Since \(S^sR=RS^{-s}\), the reversed first-order corrections as functions of X have Fourier support in \(\{S^{r{\mathsf T}} R v:1≤r≤j,v\in\operatorname{supp}\hat g\}\), with harmless constant phases. This excludes the forward terminal date r=0.

### A Fourier coefficient separating all fixed-length reverse branches

Let \(\ell_*=(7,1)\). The coefficient of \(g\) there has modulus
\(1/400\). The forward terminal summand in the first variation gives
this coefficient; no other date can give it. Indeed for \(n\ge1\)
the second coordinate of \(L^{n\mathsf T}\ell_*\) has modulus \(>1\).
At \(n=1\) the vector is \((19,-25)\); after sign change in the second
coordinate the positive recurrence has matrix
\(\left[\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right]\).
The Fourier support of \(g\) has second coordinate of modulus at most
one, and \(R\) preserves that modulus. This excludes every term of
the reverse first variation at \(\ell_*\) as well.

The nonlinear remainder at this coefficient is uniform in \(j\);
a global bound on the \(j\)-step action is not needed. Expand the
real chain stationary point about its bare positions. The vector
\(\delta\) of interior displacements has zero endpoint values and
satisfies
\[
 H_0\delta=\nabla G_{\rm sum}(\text{bare}+\delta),\qquad
 H_0={3\over2}I-\tfrac14(\mathsf{shift}+\mathsf{shift}^*).
\]
The inverse has \(\ell^\infty\) norm at most one by the convergent
nearest-neighbor Neumann expansion. Each coordinate sees two edges.
The maintained \(C^3\) and Taylor bounds, with the scaled parameter
\(t=\tau/(2\pi)\), therefore give
\(\|\delta\|_\infty\le 2\cdot10^{16}|t|\) and
\[
 \|\delta-t\delta_1\|_\infty
    \le (8\cdot10^{32}+2\cdot10^{52})t^2,\qquad
 \delta_1=H_0^{-1}\nabla \sum_s g(\text{bare phase point at }s).
\]
The derivative in the terminal position of the critical value is
the derivative of its last edge, since the interior derivatives
vanish. The bare mixed coefficient is \(1/4\). The displacement in
that edge's argument contributes precisely the bare coefficient
times the last displacement; the remaining position variation of the
one-step \(G_t\) costs \(O(10^{16}|t|\|\delta\|_\infty)\).
Thus, subtracting its first-order term, the terminal derivative of
the full correction has sup bound \(10^{53}t^2\) independent of
length. The same holds for the initial derivative, by reversing
which endpoint is held fixed.

For \(X=(Q,(q-a_jQ)/b_j)\) the derivative at fixed \(q\) is
\(\partial_{X_q}-(a_j/b_j)\partial_{X_p}\). On the Fourier mode
\(\ell_*\) its multiplier has modulus
\(2\pi(7-a_j/b_j)>12\pi\). This gives a uniform \(O(10^{53}t^2)\)
coefficient remainder for the forward and, using the other endpoint
derivative, the transposed branch. The integer orbit shifts in §4
ensure periodic integration by parts on \(X\) without a boundary
error. The actual forward coefficient is therefore
\(t\widehat g(\ell_*)+O(10^{53}t^2)\), up to a unit translation phase;
on the reverse side the linear coefficient is zero. At the literal
\(t\) they differ. For two distinct input images at the same length,
the exact coefficient difference instead factors as the complete
forward coefficient times
\(\exp(2\pi i u/b_j)-\exp(2\pi i u'/b_j)\); no lower bound for this
possibly small difference is needed. The endpoint mode has both
frequencies nonzero, \((7-a_j/b_j,1/b_j)\). Hence the mixed derivative
of the branch difference is not identically zero.

For two different lengths the mixed derivative has exact mean
\(1/b_j\) over a \(Q\)-period \(b_j\), because the action correction
is periodic under the endpoint deck change. The same is true
in \(q\) for the transposed branch. Integrating over a common period
excludes equality for different \(j\). For the in-phase transpose
product the mixed derivatives add and are strictly positive.

### Discrete estimates for the full reverse tensors

For each fixed j,m smooth interior masks first and use the exact finite FIO branch/comb stationary phase and uniform-amplitude prefix telescope proved in §2. Each off-diagonal intensity or reverse branch product is a matrix of size \(N^{-1}\) times a smooth amplitude and the indicated phase. Analyticity and the just-proved nonidentity of its mixed derivative imply that its zero set has Lebesgue area zero. Off a small neighborhood of that set, use bounded smooth rectangular localization and alias-safe discrete TT*: on a small rectangle the mixed derivative has one sign with positive lower bound and row-difference phase increments stay below 1/2 in turns. The removed part costs \(O(\sqrt{\text{area}})\) in unnormalized Frobenius norm. This is the argument of the maintained four-branch phase, §§5–6; no uniform lower bound over j,m is required since these lengths are fixed independently of N before truncation is lifted. The hard mask error has uniformly small row and column ℓ² via smooth-prefix telescoping, so its entrywise products cost \(O_{j,m}(\sqrt\epsilon)\) in op norm. The cut error disappears for fixed lengths by FM007. Finally the open-channel contour supplies uniform row and column ℓ² geometric tail bounds, so all pair sums can be truncated and the remaining cross tails vanish by row/col Cauchy and Schur. This proves both asserted full return tensor norm limits uniformly in their independent angles.

### Exact physical reverse-coordinate contribution

For a rooted port coordinate word x of k visits, let x^R be its reverse cyclic word and \(f_x(w)=\prod \Phi(w)_{x_i,x_{i+1}}\). Exact physical-clock Fourier orthogonality gives
\[
 \sum_m e^{ism}\sum_x [w^m]f_x(w)\overline{[w^m]f_{x^R}(w)}
 =\int \operatorname{Tr}\big(\Phi(e^{i(\theta+s)})\circ\overline{\Phi(e^{i\theta})^{\mathsf T}}\big)^k\,d\theta/(2π).
\]
The right hand side is bounded by \(d\,\varepsilon_N^k\) for every real s, \(\varepsilon_N\to0\). Thus each coefficient, and any bounded compact band of m, is exponentially negligible for k comparable to N. The reverse orientations up to rotation are made once-counted by using the exact cyclic period multiplicity. For proper-period words Cauchy gives exponential error after Fourier integral because their positive angular mass is bounded by the usual flat-Markov \(Ck^2 d(C/d)^{k/2}\) (this does not require the reverse op cancellation to survive a guard). In the small-k region physical clocks m≥aN are exponentially damped by the analytic annulus diagonal tail from §3, again using Cauchy and polynomial mark multiplicity. Thus this is a genuine removed nonrotation Schur family, with the hidden Q histories fully coherent. It is not a guard saying any arbitrarily subsetted reversed words have small signed magnitude, and not an assertion about all classical geometric reversors.

### Disjointness from rotations and local coefficient normalization

The ordered reverse-copy union has \(d(x)\) distinct partners for a word of least rotation period \(d(x)\), not a root count k when the word is periodic. Replacing \(d(x)\) by k only for estimates incurs exponential positive mass at k≍d: for a period j≤k/2 the Markov all-dates squared weight at any angle is at most \(d(C/d)^{k-j}\) by entry flatness and stochasticity, and the number of periods with multiplicity is polynomial in k. Cauchy and angular Parseval transfer this to the total absolute physical coefficient error when the two words are reversed. To make the reverse-copy sector disjoint from the previously proved ordinary cyclic rotation sector, discard words admitting a cyclic reflection \(x_i=x_{a-i}\). At a given reflection there are at most \((k+2)/2\) free coordinate dates, so summing \(|f_x(e^{iθ})|²\le(C/d)^k\) over all such words and reflection shifts gives \(O(k d(C/\sqrt d)^k)\), uniformly θ, also summable over m by Parseval. The smaller k, large physical m tail is suppressed exactly as in the analytic-annulus clock tail of §3. This gives a genuinely disjoint reverse-coordinate **nonrotation** term of negligible full canonical size. A freely varying additional Boolean guard is not claimed to preserve the coherent two-angle op-norm cancellation.
