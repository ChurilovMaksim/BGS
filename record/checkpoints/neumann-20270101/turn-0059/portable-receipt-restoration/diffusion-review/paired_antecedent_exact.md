# Widespread paired high-singular-rank failure: actual center translation, quadratic lattice equidistribution, and direct-sum curvature inverse

**Native scope.** In the new exact anti-periodic paired-holonomy trace bridge (`micro_universality/native_anti_periodic_paired_holonomy_full_fiber_signed_trace_bridge.md`, SHA04f42149; rank extension SHAbe939310), it suffices to show o(N) singular values above 1−γ_N of true opposite-fibre traceless-adjoint tensor means, Nγ_N/log²N→∞. We prove that failure at even ONE base of a sufficiently broad polynomial square propagates to a near-fixed extensive genuine paired frame on Haar base mass 1−o(1), after an allowed constant shrink of the probe box and subpower defect loss. This avoids an unsupported uniform-in-base demand on the endogenous inverse: to refute failures it suffices to exclude those near-fixed frames on any fixed positive Haar fraction of bases. We then transfer the paired tangent cap and near-Heisenberg fixed-curvature mixed Lie packet to these frames in the actual direct-sum two-fibre representation. No o(N) rank bound, native Half or J₂ conclusion is claimed; the inverse still lacks a final structural contradiction.

## 1. Singular source-target alignment and exact moved bases

Use raw B=R^-1=[[3,-2],[-4,3]] (ordinary transposed chart is equivalent), true loop H_d(b) on physical E_b and matched H_{-d}(−b). Write U_d(b)=Ad H_d(b)⊗Ad H_{-d}(−b) restricted to traceless-traceless pair E_b^00. Let Q_R={|d|∞≤R}, R=floor(C N^p) for a fixed sufficiently broad constant/exponent. Assume along some subsequence there is a base b=b_N with r≥cN singular values of M_b=E_{d∈Q_R}U_d(b) above 1−γ; here choose γ=N^-1 (logN)^C0, C0>2 (or N^-1+o(1) with Nγ/log²N→∞). All inner probe labels below fit Q_{R/2}; if a particular broad one-copy law requires constant radius R0, start the paired test at R≥2R0. The exact anti-root block proof allows arbitrary such fixed polynomial height; choose the same square there.

Let V,W: C^r→E_b^00 be isometries of top singular source/target vectors, with coherent alignment (including polar phases). Then

    e(d)=(1/r)||U_d(b)V−W||_F²,     E_{Q_R}e(d)≤2γ.            (1)

This is simultaneous column alignment to a common target, not merely an invariant projector. For a center c∈Q_{floor(R/2)}, the genuine same-leaf composition formula at shifted base β_c=b+P_s^B c (mod lattice), used in the actual opposite-fibre projective-gap proof SHAfc91fa…, gives

    U_{c+k}(b)=S_c(pair)^* U_k(β_c) T_c(pair),

with actual stable/unstable unitary inter-fibre transports on both matched signs, for all k. The second base shifts by −P_s^B c, so remains −β_c. Set V_c=T_c(pair)V, W_c=S_c(pair)W. For any k,

    ||U_k(β_c)V_c−W_c||_F²/r=e(c+k),    ||V_c−W_c||_F²/r=e(c),

using k=0 exact identity. Thus for any prescribed base-independent probability law ν of inner labels (all k∈Q_{floor(R/2)}),

    E_{k~ν}||(U_k(β_c)−I)V_c||_F²/r ≤2[e(c)+E_{k~ν}e(c+k)]. (2)

Average over uniform inner c. Because each c or c+k lies in Q_R, and |Q_R|/|Q_{R/2}|≤C,

    E_c RHS(2) ≤ C γ.

This does not use independence of physical opposite-side gates; auxiliary label mixture is merely testing the already paired matrix mean. The law ν may combine raw one-copy design labels, designated rectangle/trace/Bott/digit probes, and marginals of any prescribed bounded/log-length genuine test words, insofar as all constituent labels are inner. Give each needed law fixed positive weight, or share weight N^{-o(1)} among O(polylog N) named labels. Markov with ε_N→0 subpower (e.g. 1/logN) gives good centers of relative fraction 1−O(ε_N) such that (2) ≤C γ/ε_N. At these centers the same rank r sources are genuinely near FIXED for the required paired test law, not just singular source-to-target.

## 2. A sharper quadratic projected-lattice Fourier bound

The stable projector in raw B chart is

    P_s^B = [[1/2, 1/(2√2)], [1/√2, 1/2]].

The transposed ordinary chart interchanges off-diagonal entries, with the same argument. Let μ_T be the distribution of P_s^B c mod Z² under c uniform Q_T, T=floor(R/2). Its exact Fourier coefficient modulus is the product of two normalized Dirichlet kernel moduli

    |μhat_T(k)|=|D_T(k_1/2+k_2/√2)| |D_T(k_1/(2√2)+k_2/2)|,
    |D_T(t)|≤min(1,C/(T dist(t,Z))).

In each fixed parity class of k_1,k_2 the first argument's distance to integers depends only on k_2 and fixed parity(k_1); the second only on k_1 and parity(k_2). For α=1/√2 or 1/(2√2) and β=0 or 1/2, the nonzero distances ||α m+β||_T with |m|≤K have lower bound c/(1+K) and mutual circle separation of the underlying points at least c/(1+K). Both follow by writing the rational approximation with denominator ≤2|m| to the quadratic irrational and using its elementary conjugate norm (or the bounded continued fraction). The β-shift can hit exact integer only for m=0,β=0. Thus the sorted nonzero distances from 0, including both sides of the circle, are ≥c j/(1+K) (up to absolute multiplicity factor), and

    Σ_{|m|≤K, α m+β not integral} min(1,C/(T||αm+β||))
      ≤ C (1+K)log(2+K)/T  =: A_K.

This upper bound is valid also when the right exceeds1; simply use min≤linear reciprocal. In each parity class the sums factor into (possible exact-zero term + remainder ≤A_K) for the two coordinates. Removing k=0 removes the only term with both factors exact zero-distance (unit Dirichlet). Hence for all K≥1,

    Σ_{0<|k|∞≤K}|μhat_T(k)| ≤ C(A_K+A_K²).                    (3)

This improves the crude separate |k|/T bound in precisely the high-frequency sum required for base interpolation; the quadratic parity splitting is essential. There is no uniform Fourier claim for arbitrary irrational slopes without this arithmetic.

Let κ_ρ be a smooth nonnegative normalized periodic bump supported within a real lift radius ρ, with Fourier bound C_s(1+ρ|k|)^−s for each fixed s. Choose ρ=N^-α with

    (p+1/2)/b0−1 < α < p,                                     (4)

where b0 is the maintained native positive base-change exponent close to one (actual nearcritical p=1+10^-62 has ample margin; more generally require p(1−b0)<b0−1/2). Choose fixed κ>0 so α+κ<p and K=floor(N^(α+κ)). Formula (3) gives o(1) sum on that box. Off it the Fourier tail bounded just by |μhat|≤1 has sum O_s(ρ^-s K^{2−s})=O_s(N^(2α+2κ−sκ))=o(1) for fixed sufficiently large s. Therefore

    || μ_T*κ_ρ −1 ||_∞ = o(1).                                (5)

A translation by starting b has the same estimate, independent of the possibly moving b_N. No assumption of exact discrete uniform distribution of the projected labels is used.

## 3. Haar propagation and true base comparisons

Let μ_good be the SUBprobability measure of good inner c centers β_c, keeping the original uniform weights (1/|Q_T|) on retained c. Its total mass≥1−O(ε_N). By positivity and (5), f_good=μ_good*κ_ρ obeys 0≤f_good≤1+o(1), and integrates to that mass. Thus its positive support G_N has Haar mass≥(1−O(ε_N))/(1+o(1))=1−o(1). At each β∈G_N there is a good center β_c in the ρ-ball, chosen measurably (lex first c of the finite list with positive bump at β suffices). Use the actual flat small base comparison at β_c→β, also opposite at −β_c→−β, to transfer the isometry V_c to the paired fiber at β. The maintained true-loop base-shift modulus (raw true anti-root high-angle theorem, explicit fast fixed-base holonomy flatness source) is

    ||R_k(β)−R_k(β_c) in compatible small-lift charts||op
         ≤ C |k| (ρ/N)^b0 polylog N

for the actual paired balanced representation (phase disappears; sum the two individual opposite-fibre bounds). Any changes of deck lifts are handled by the actual flat comparison, not discarded scalar phases or a reset of actual clock. For |k|≤R, this squared error is ≤N^{2p−2b0(1+α)+o(1)}=o(N^-1) by the strict margin (4). Therefore the transferred frame Φ_β satisfies on every β∈G_N

    (1/r) E_{k~ν}||(U_k(β)−I)Φ_β||_F² ≤ Cγ/ε_N + o(N^-1)=N^-1+o(1).  (6)

This proves propagation: failure of the rank criterion at one actual base forces these extensive near-fixed paired frames over Haar mass 1−o(1), not just an isolated bad base of unknown measure. It is enough to contradict (6) on a fixed positive Haar fraction of all possible bases (with the given test law) to exclude ALL such singular-rank failures. This statement does not require the *singular mean* at the propagated bases to have the original broad-square threshold: it uses the narrowed probe box and designated law. It is a rigorous implication from broad rank failure to integrated true frame geometry, and the loss of a fixed factor in box size is explicitly allowed. If one later wishes to use Markov on actual finite anti-root roots directly, their rank-exception fraction must still be paid according to the bridge; this argument bypasses that issue only through a contradiction on positive Haar mass.

## 4. Direct-sum actual paired tangent and one-copy design controls

At each β∈G_N purify Φ_β with logical R of dimension r into Ψ_β=Σ_j |j> x_j/√r. Its four physical slots are E_β, conjugate E_β, E_-β, conjugate E_-β, with traceless-traceless pairing. The raw first-design laws on each physical fibre are genuine all-base one-copy laws; simultaneous opposite labels remain coupled, but each marginal law uses the same symmetric square (or its inverse/conjugate). Products of O(logN) independent samples of that **label test law** produce arbitrarily small fixed-power one-leg design error on both fibers, and by the unitary telescope with (6) their joint-vector squared defect stays N^-1+o(1). These are tests of the given common frame; not independent physical opposite-shore histories.

The `schmidt_cap.md` erasure proof applies literally to this independent-fibre four-slot tensor: only the marginal one-leg design and joint vector near-invariance are used. Thus each pair marginal ρ_ij has positive subdensity op≤1/r with trace loss O(N^-1/2+o), so ||ρ_ij||_F≤r^-1/2+N^-1/2+o. For each individual physical marginal ρ_i, the square-root deficit has squared size N^-1+o as well: regard Ψ as a rectangular matrix cut at leg i, apply the Hermitian dilation absolute-value HS inequality to each joint unitary shifted vector, and infer E_g||u_i√ρ_i u_i*−√ρ_i||_F²≤2e². Uniform one-copy adjoint gap on that physical matrix gives √ρ_i close to its scalar component in squared norm O(e²); positive norm-one root then differs from I/√N by squared O(e²). No extra square-root loss from a trace-norm-only estimate is needed.

Now take the actual **direct sum** real traceless matrix Lie space H=Herm_0(E_β)⊕Herm_0(E_-β), sum of normalized physical trace metrics. Its additive derivative J(A,B) applies ad A on the first End tensor and ad B on the second, including both physical/conjugate signs as usual. Let T_β be its positive form ||J(A,B)Ψ||² and K_β=1_[0,1/4](T_β). The independent-tuple extension in `horizontal_frame_additive_tangent_inverse.md` §1 gives

    dim K_β ≤ C[N²/r+N²(η_β²+s_β)] = N^{1+o(1)},             (7)

with η_β²=N^-1+o from erasure and s_β=N^-1+o from one-leg Hellinger. To see the direct-sum use: on each physical leg remove the matrices supported against marginal eigenvalues <1/(2N), paying total real codimension O(N² s_β) as in the original proof. Each coordinate of (A,B) occurs on two physical slots, giving diagonal form ≥||A||²+||B||² on the retained domain. Each cross term is a restriction of the real pair bilinear form with ordinary superoperator HS≤N||ρ_ij||_F. The finitely many restrictions/signs cannot increase this scale; minmax outside the eigenspaces of cross spectral form |value|≥1/2 leaves T≥1/2 I and proves (7). Also I-K≤4T exactly by the cutoff. This uses the genuine opposite-fibre tuple not a false common A at both bases. It holds pointwise on the selected good G_N; averages can be taken over its normalized Haar restriction, with no stationarity assumption on frames.

## 5. The near-critical fixed-seed polynomial-time mixed packet on the opposite pair

Use the actual calibrated near-critical rectangles from `native_polynomial_time_fixed_curvature_mixed_Lie_packet.md` §5, now at β with labels b,c and at −β with BOTH labels reversed. The exact real rectangle extraction uses the same paired bounded winding word on both actual fibres; determinant orientation is unchanged by both labels reversed. The principal log at both sides is on the strict cut-free op branch (ℓ=N^.4999, Δ=N^-.0002, η_curv=10^-8). The previously verified trace Fourier and nuclear graph-coarea arguments apply to equally reflected sides: integer commutator signed count still det(b,c), stable/unstable unwanted sides still bounded, actual smooth graph estimate independent of orientation, Gibbs rare selector calibration to the same constant-trace marker. Hence both true trace-zero Hermitian D_+,D_- (with corresponding actual rectangle sign) obey uniformly

    ||D_i||op≤C N^η_curv,  tr_N|D_i|≤C logN,  t_i=tr_N D_i²≥c N^ε*.

All required winding labels of both rectangles are in the declared test law (shared sign and opposite side; no independent rank-one pulses). In the actual paired balanced representation the two near-identity rectangle generators act on different End slots, so their logarithm on the combined branch is exactly the additive J(D_+,D_-) times 2πiΔ; scalar phases cancel in adjoints. Equation (6) and true bounded word telescope, followed by scalar |z|≤C|exp(iz)−1| on that near-zero generator spectrum, yield actual squared Ward ≤N^(-.9996+o). Rotate this tuple by the same true paired broad one-design word h (independent as a mathematical test). The rotation cost from (6) is ≤N^(-1+2η_curv+o), negligible versus -.9996. Normalize by t_tot=t_++t_- and define the real covariance

    X_0= E_h |(h_+D_+h_+*,h_-D_-h_-*)><...| /t_tot.

It has direct-sum trace one. Each physical coordinate moment ≤(1+o)I, by one-copy positive design separately on that fibre. For any tuple (A,B) of sum normalized HS norm1, weighted trace Cauchy (rare_rank.md) and |a+b|²≤2|a|²+2|b|² imply

    <(A,B),X_0(A,B)> ≤ 2(1+Nq)(L_+²||A||₂²+L_-²||B||₂²)/t_tot
                         ≤N^-ε*+o(1).

Its actual Ward θ0=Tr(T_β X_0)≤N^(-.9996+o). Thus the fixed-generator polynomial-time linear diffusion theorem in the companion applies **verbatim with componentwise matrix Lie bracket**, on the direct-sum real space and actual simultaneous physical representation (u_g=Ad g_+⊕Ad g_-). The column/row square bracket bounds use the two separate physical coordinate moments; the collective J Casimir is still bounded by a fixed constant from four physical slots. Ambient dimension is now 2(N²−1), so entropy cap≤2logN+log2. The time-independent Brownian and true paired winding Poisson generator mean on the actual collective tensor is still exp(−tC) with positive C; every covariance transport remains the SAME physical simultaneous word across the opposite pair. The fixed-seed drift and entropy selection use no one-fibre-specific algebraic identity. Replace I-K≤T by I-K≤4T in the dimension step; constants unaffected.

For admissible σ_N↓0, choose intrinsic t=N^.9995 and external speed M=N^(.0005−σ_N), as in that source. On Haar base mass 1−o (relative to G_N, hence absolute), there is one actual paired direct-sum real subspace V of dimension d∈[N^{ε*−o},N^{1+β+o}] and soft covariance Q of trace one supported there, with genuine additive Ward decaying faster than inverse powers logN, bounded subpower physical coordinate second moments, and simultaneous

    E_{A~X_0} ||[B_A,√Q]||_F² ≤ N^(-.9995+o),
    E_g ||u_g √Q u_g*−√Q||_F² ≤ N^(-1+o),
    E_{A~X_0,B~Q} ||(I-P_V)[A,B]_Lie||² ≤ N^(-.49975+o).

This strengthens the integrated horizontal inverse precisely for the new paired rank threshold and no longer requires starting from a superpolynomial-width high-angle construction. It is only fixed-seed mixed Lie leakage, not Q-Q intrinsic closure. The presence of the direct-sum coordinate structure is substantive: actual pair gates act on both fibers and the desired comparison group is product, possibly with approximate diagonal graph, not a single physical one-copy stabilizer. Existing exact opposite-fibre product-group theorem excludes exact graphs via trace/Bott but supplies no dimension-uniform rounding from this covariance. Thus the conclusion remains a necessary condition of high paired singular-rank failure, not its contradiction. No actual Half/J₂/Sine2 result follows without that final step.
