# Actual quantum nonpair joining realization with polynomially large operator-Schmidt rank by signed compact routes

**Companion to BGS-TRACE-1812.** Route-color-global deterministic signs preserve all exact unitary completion, actual finite-stage qualitative temporal/Husimi controls and diffuse angle law. Both opposite-sign operator-Schmidt flattenings have variance H/N; self-contained Hermitian dilation, Gaussian IBP moments and Rademacher comparison yield simultaneous sign choice largest reduced eigenvalue O(H log(2N)/N), H tower height can grow arbitrarily slowly under prescribed diverging upper schedule e.g. loglogN. Projected actual four-distinct near-common nonzero charges and separately broad complement inherit rank-k mass ≤C k H log(2N)/N+o(1), exact rank ≥cN/(logN loglogN), entropy liminf/logN≥1, no quantitative maximum eigenvalue rate on projected states, no rate of common residual or full frame/pin/gap. Standard Tropp Thm1.5 credited, all concentration inequalities proved internally (no load-bearing new external leaf).

**Stronger companion to actual nonpair realization, exact original source preserved.** Retain `native-quantum-nonpair-joining-near-charge-realization.md` SHA256 `7ec1ecb221aae7e91ace4aa955be359abb5e6e2688f2463bfd645b243f130cc2` (candidate TRACE1812), in particular the actual product-space TRACE1442 finite compact tower/route construction and the full diffuse Floquet-angle law of its particular atomless conditional same-sum joining. The new mechanism is choosing one deterministic sign per *entire* assigned route color, so physical temporal coherence is unchanged, and using a dimension-controlled matrix-series variance estimate for each operator-Schmidt flattening. The matrix concentration ingredient is proved directly below (standard Gaussian moment argument and sign comparison; see also J. A. Tropp, User-Friendly Tail Bounds for Sums of Random Matrices, Found. Comput. Math. 12 (2012), 389–434, Theorem 1.5, DOI 10.1007/s10208-011-9099-z, author-hosted PDF https://users.cms.caltech.edu/~jtropp/papers/Tro11-User-Friendly-FOCM.pdf for the stronger standard rectangular sub-Gaussian tail; no new load-bearing external theorem needed for our direct proof). This provides actual polynomially delocalized near-common-charge vectors, with **no quantitative rate on the common residual or the fixed holonomies**. It does not show a quantum mode with residual small enough to contradict the desired polylogarithmic broad gap, and does not infer a pinned BGS law.

## 1. Strengthened result

For any prescribed diverging positive upper schedule h_N→∞, the finite-stage choices of TRACE1812 can be made so that its exact auxiliary unitaries V_N on K_N=H_N⊗H_N, H_N=C^N, realize the same distinguished atomless nonpair joining, same genuine fixed-holonomy and common-clock o(1) defects, same exact unitary same-sign marginals, and same full spectral-angle Haar law. In addition, for X_N=N^-1 vec(V_N) and either opposite-sign pairing A|C into two one-copy adjoint operator spaces, its ordinary reduced density ρ_{A,N} obeys

    λ_max(ρ_{A,N}) ≤ C H_N^{stage} log(2N)/N,              (1)

where H_N^{stage} is the integer tower height used at that N, tends to infinity arbitrarily slowly as chosen in the stage construction, and can satisfy H_N^{stage}≤h_N eventually. The constant absolute, independent of actual localization accuracies or route count. For example take h_N=loglog(3N), so largest squared operator-Schmidt coefficient is O(log N loglog N/N) in **both** pairings, while all original limits remain true. Exact Schmidt rank is at least c N/(log N loglog N), and entropy at least log N−O(loglog N). The same strengthened existence holds without the specific angle conclusion for every invariant product-area self-joining realized by TRACE1812's tower construction (fixed-winding near-invariance there requires the equal total condition as before).

For the distinguished joining the four-distinct near-zero nonzero-charge projection Y_N and separately actual broad-complementary projection Z_N from TRACE1812 remain o(1) in vector norm from X_N. Although that o(1) error gives no comparable rate for their individual largest eigenvalues, in either pairing they satisfy, for every orthogonal projection E_N of rank k_N on a one-pair operator space,

    Tr(E_N ρ_{Y_N}) and Tr(E_N ρ_{Z_N})
                        ≤ C k_N H_N^{stage} log(2N)/N + o(1),             (2)

where o(1) is uniform in the chosen projection. Consequently with H_N^{stage}≤loglog(3N), each has asymptotically zero mass in any subspace of rank o(N/(log N loglog N)); exact rank ≥c N/(log N loglog N), and for any fixed ε>0 all but o(1) mass lies beyond its top N^{1−ε} Schmidt coefficients. Thus each one-pair operator-Schmidt entropy has liminf entropy/log N≥1. These are robust spread conclusions for genuine four-distinct near-zero spectral charge vectors and separately genuine zero-centered broad complementary quasimodes, not a phase-dependent artifact of unprojected auxiliary unitary. Both exact near-mode projections retain all qualitative residuals and diffuse angle/Husimi limits as before.

## 2. Route signs preserve the entire finite-stage quantum realization

Use the notation of TRACE1812's detailed extension of TRACE1442, fixed finite stage on M=(T²)^2 with tower height H≥2, losses epsilon,eta and diameter δ. Dimension d=N². Its exact orthogonal quantum level isometries T_{a,i}, partial route transport with persistent source/target basis colors and integer offset d0, and exact unitary completion are already constructed before any sign choice. After assigning path colors, each **single** source color matched to a single target color on one route consists of consecutive dates i∈I_{d0}, 0≤i,i+d0<H. Call it a route block g. It contains at most H assigned orthonormal source vectors w_t=T_{a,i}e_src and corresponding orthonormal target vectors v_t=T_{b,i+d0} e_tgt. Distinct blocks share no actual source/target vector at any date. In the exact unitary completion choose any paired orthonormal bases of the unused domain and range, and regard each unassigned source-target single pair as a one-element block. Therefore we have complete orthonormal families {w_t}_{t=1}^d,{v_t}_{t=1}^d, partitioned into blocks g with |g|≤H, and exact partial isometries

    V_g=∑_{t∈g}|v_t><w_t|.

For any independent choice of signs ε_g∈{−1,+1}, define V(ε)=∑_g ε_g V_g. This is an exact unitary for every sign list (maps complete orthonormal source basis to signed target basis). It has exact same-sign reduced densities I/d and exact endpoint one-leg I/N upon vectorization.

At each nonterminal assigned source vector w_t, the proof of TRACE1812 compares the two products T_N V and V T_N (here T_N=U_N⊗U_N) to the same next target route vector. Multiplying the *whole* route color by one sign preserves that comparison: both next route vectors acquire the same ε_g, and all norm errors unchanged since unitary V acts on the approximately shifted source. The error remains uniform in signs. Terminal or unassigned vector errors at most 2 regardless of signs. Thus the stage limsup squared residual ≤4(eta+2epsilon+2/H) of TRACE1812 holds **uniformly** over all sign lists, even N-dependent ones. No new temporal error between consecutive dates introduced; independent signs at individual dates would not have this property.

Coherent joining tests of TRACE1812 similarly retain their approximation uniformly over signs. In the assigned source basis the product trace is tr_d(A_N(g) V A_N(f) V*). By cyclic trace, each term on a source vector w_t is approximable by f(x_{a,i}) times <V w_t,A_N(g)V w_t>, using its actual localized level vector norm estimate and unitarity, also for complex functions. Sign disappears from that expectation, since V w_t=ε_g v_t. Unassigned contribution bounded by product sup norms times unassigned fraction, independent of its sign. Thus the same mass and diameter errors for all fixed product tests are uniform in signs. This verifies fully that subsequent probabilistic sign selection does not destroy joining, marginals, or near common-commutator properties. No averaging of actual signs in the final statement; we will select one deterministic list at each N. The full fixed-symbol argument linking the distinguished joining to all fixed holonomy defects, and the independent endpoint shift argument linking it to diffuse spectral-angle law, require only those unchanged qualitative limits. Therefore all conclusions of TRACE1812 are preserved.

## 3. Flattening variance in the two operator-Schmidt groupings

Fix either opposite-sign pairing A|C: a selected outgoing physical factor and one selected incoming physical factor on A, with the other outgoing and incoming factor on C. For a normalized vector X=N^-1 vec(V)∈(H_N⊗bar H_N)_A⊗(H_N⊗bar H_N)_C, reshape it into its d×d coefficient matrix M (rows A, columns C, using any orthonormal physical coordinate basis). Then ρ_A=MM*, while ρ_C is transpose of M*M in the chosen basis, and λ_max of either is ||M||_op². For each rank-one summand |v_t><w_t|, let M_t denote its similarly reshaped normalized vector N^-1 v_t⊗bar w_t. Here v_t and w_t are unit vectors in H_N⊗H_N; relative to the A outgoing and A incoming slots write their N×N flattenings as A_t and B_t, respectively, with possible swap of physical factor order for the crossed pairing. Then exactly

    M_t=N^-1 A_t⊗overline{B_t},
    ||A_t||_HS=||B_t||_HS=1.                              (3)

A permutation of fixed row or column indexing is immaterial. In particular

    M_t M_t* = N^-2 ρ_{v_t}^{A,out}⊗overline{ρ_{w_t}^{A,in}},
    M_t* M_t = N^-2 (ρ_{v_t}^{C,out})^T⊗ρ_{w_t}^{C,in},   (4)

with 1-leg physical reduced trace-one densities in the respective local spaces. Formula follows directly from flattening coefficient product in (3); transpose on the complement comes from right-side contraction and preserves positivity/spectrum. Every such reduced density lies between 0 and I. The complete orthonormal bases {v_t}, {w_t} of H_N⊗H_N each have sum of rank-one projections exactly I_{N²}. Partial trace over either physical factor gives sum of the corresponding one-leg densities exactly N I. Thus the positive operator bounds from (4) are

    ∑_t M_t M_t* ≤ N^-2 (∑_t ρ_{v_t}^{A,out})⊗I = N^-1 I_d,
    ∑_t M_t* M_t ≤ N^-2 (∑_t (ρ_{v_t}^{C,out})^T)⊗I = N^-1 I_d.  (5)

They require no independence of v_t,w_t and no internal product assumption on these basis vectors. Both same-sign marginals and actual route counts matter only through the basis completeness. The argument works identically in the crossed grouping since the one-leg density sum holds on each physical factor.

Let M_g=∑_{t∈g} M_t. For arbitrary matrices A_i of a common shape and any vector x, ||∑A_i* x||² ≤m ∑||A_i* x||² by vector Cauchy–Schwarz. Thus in Loewner order M_g M_g*≤|g| ∑_{t∈g} M_t M_t*, and also M_g* M_g≤|g| ∑ M_t* M_t. With |g|≤H and (5), both exact matrix-series variances satisfy

    ||∑_g M_g M_g*|| , ||∑_g M_g* M_g|| ≤ H/N.            (6)

The full flattening of the signed V(ε) is exactly M(ε)=∑_g ε_g M_g, with **independent per-block** signs permissible because each sign is held fixed along the entire route. There is no assumption of independence of physical kick factors or of actual matrix entries.

## 4. Direct finite matrix sign selection bound; no new external black box

For completeness prove the standard elementary estimate needed here, using Gaussian integration by parts and Hermitian dilation. Let fixed matrices B_g be arbitrary complex rectangular with two variance norms ||∑ B_g B_g*||,||∑ B_g*B_g||≤s². Form Hermitian dilation A_g=[[0,B_g],[B_g*,0]], of dimension D equal sum of row/column dimensions. Then ||∑ A_g²||≤s² and ||∑ε_g A_g||=||∑ε_g B_g||. With independent real standard Gaussians γ_g, let Z=∑ γ_g A_g. For any integer p≥1, Gaussian integration by parts gives

    E Tr Z^{2p}=∑_g E γ_g Tr(A_g Z^{2p−1})
      =∑_g ∑_{j=0}^{2p−2} E Tr(A_g Z^j A_g Z^{2p−2−j}).    (7)

All are polynomials with finite Gaussian moments; derivative of matrix power is sum over insertion positions, giving exactly the displayed terms, and scalar integration by parts follows by differentiating Gaussian density. For fixed Z diagonalize it unitarily (Hermitian) and write m=2p−2, λ_i real. For m>0 each trace summand is ∑_{i,k}|(A_g)_{ik}|² λ_k^j λ_i^{m−j}; its upper bound using abs λ and weighted Young inequality is

    ∑ |(A_g)_{ik}|² [ (j/m)|λ_k|^m +(1−j/m)|λ_i|^m ]
                               =Tr(A_g² |Z|^m).

The equality uses Hermitian |A_ik|²=|A_ki|²; m=0 case is precisely Tr A_g². Summing g with ∑ A_g²≤s² I, trace positivity yields

    E Tr Z^{2p} ≤ (2p−1)s² E Tr |Z|^{2p−2}.

Starting from Tr I=D, induction gives E Tr Z^{2p}≤D (2p−1)!! s^{2p}≤D (2p)^p s^{2p}. For independent Rademacher ε_g, standard Gaussian can be written γ_g=ε_g |γ_g| with independent signs/magnitudes; E|γ_g|=m_0=√(2/π). Conditional Jensen for convex norm-to-power (q↦||q||^{2p}) implies

    m_0^{2p} E_ε ||∑ ε_g A_g||^{2p} ≤ E_γ ||Z||^{2p}
                                       ≤ E_γ Tr Z^{2p}.

Markov therefore gives for any t>0

    Pr_ε(||∑ ε_g B_g||>t) ≤ D (π p s²/t²)^p .                (8)

If s=0 all B_g zero, trivial. Choose p=ceil(log(8D)) and t=4√p s. Since π/16<1/4, RHS ≤D 4^-p<1/8 for D≥1. This elementary proof is weaker in the full tail than Tropp's standard sub-Gaussian theorem, but is sufficient for our norm scale and exact deterministic sign existence and requires no new external mathematical contract. We have supplied all needed steps rather than citing a theorem without verifying hypotheses.

Apply (8) with the fixed matrices M_g for each opposite-sign pairing, dimension D=2d=2N², s²=H/N from (6). The same random signs are used for both groupings; probabilities of each bad norm bound are individually <1/8, so the union <1/4, with no assumption that the events are independent. There is at least one sign list simultaneously satisfying both

    ||M(ε)||_op² ≤ 16 p H/N ≤ C H log(2N)/N.                 (9)

Select any such list deterministically at each finite N (existence sufficient, can be searched). The same list ensures all stage errors in §2 by their uniformity in signs. This proves the claimed finite-stage quantitative bound on maximum operator-Schmidt eigenvalue for both pairings. We do not set or randomize the global spectral phases of the original propagator U_N; the freedom is only in auxiliary route-intertwiner unitary V_N used in the realization proof.

## 5. Stage schedules, projection robustness, and polynomial rank conclusion

Choose finite stages as in TRACE1812, H→∞, eta,epsilon,δ→0, matching a growing finite family of coherent tests. For each stage choose N threshold sufficiently large for all actual geometric/rank/commutator errors in the unchanged product realization proof. If h_N is any given diverging upper schedule, enlarge each threshold so h_N≥H at every later N assigned to this stage (possible by divergence). Sign selection (9) holds for every N after the finite route spaces exist, with absolute C independent of stage. This gives on the whole native tower H_N^{stage}≤h_N eventually while H_N^{stage}→∞ and all previous qualitative limits hold. In particular h_N=loglog(3N) gives (1) with C logN loglogN/N. Note that this limits tower heights from above, not a lower growth rate: convergence of commutator and all other proof errors remains qualitative. No assertion H_N grows at least loglogN, or r_N=o(1/logN).

For the true projected X_N→Y_N or X_N→Z_N in TRACE1812, all vectors unit and norm difference o(1) with no rate. Their reduced density trace norm difference in either pair grouping ≤2||Y_N−X_N|| or resp. Z_N by pure-state trace norm inequality and partial trace contraction. Consequently for any (possibly adaptively chosen) rank-k_N projection E_N the expectation is bounded by k_N||ρ_{A,N}||_op+o(1), which is (2), and uniform over all ranks/choices. Thus even if projection enlarges individual top Schmidt coefficient through an o(1) concentration, a fixed small fraction cN/(H log(2N)) ranks can capture at most (say) half mass for c sufficiently small, hence exact Schmidt rank at least that order. For k_N=o(N/(H logN)) their top k_N mass tends zero. Specializing h_N=loglog(3N), for every fixed ε>0 take k_N=floor(N^{1−ε}); top k_N mass tends zero. Each remaining ordered eigenvalue ≤1/k_N since trace one, so von Neumann entropy is at least (1−o(1))log k_N. Let ε↓0 to obtain liminf entropy/logN≥1, separately for both groupings. The unprojected exact-unitary vector already has the stronger max eigenvalue upper (1), hence entropy≥log N−log(H log(2N))−O(1). No absolute error-rate assumption on the actual projection or substitution of a norm-close vector is hidden in these rank and entropy implications.

All angle laws, common stationary orthogonality for Y_N, true hard-mask complement for Z_N, fixed-winding defects and physical joinings follow exactly as in TRACE1812 and are unchanged by this deterministic sign existence. In particular the actual uniform pair-window cost lower companion based on that joining also remains valid. These are actual high operator-Schmidt-rank nonpair qualitative near-modes at fixed literal physical strength, not abstract rank patterns. They are consistent with previous quantitative c/logN bounds on fixed rank and the necessary logarithmic delocalization of inverse-power-residual arbitrary near-modes, but we **do not** give the inverse-power residuals for our construction. Nor do we prove a growing-winding RMS control, strong uniform broad monitored failure, exact simultaneous spectral/mask intersection, full eigenangle law for U_N itself, or BGS universality. The matrix sign estimates apply to the auxiliary intertwiners only, not the physical randomization of U_N.

**Verification targets.** Exact route phase preservation of interior temporal matching and unitary completion; fixed product rank-one flattening in either pairing; basis-completeness partial densities and positive Cauchy variance bound; elementary Gaussian moment/rectangular sign selection and projection-rank estimates. Finite tests cannot replace the actual qualitative semiclassical realization proof or certify a residual rates theorem.
