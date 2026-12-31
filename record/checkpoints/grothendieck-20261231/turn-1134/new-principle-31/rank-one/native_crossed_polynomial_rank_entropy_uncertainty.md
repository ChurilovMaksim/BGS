# Actual polynomial crossed-rank exclusion by Gibbs information and quantum random-access entropy

**Native conditional theorem.** On the literal all-traceless zero-center half-clock near-mode of the actual fixed operator (N=41^n), assume the true paired mixed winding library defects O(polylog N/√N) uniformly on the fixed nearcritical polynomial box, as supplied by the audited static log/boost quasimode. Then for some fixed κ>0 depending on the literal map,
\[
  \lambda_{\max}(\rho_{14})=O(N^{-\kappa}),\qquad
  \|\rho_{14}\|_F=O(N^{-\kappa/2}),
\]
and the same for its complementary opposite-sign crossed marginal ρ_23. This is a genuine polynomial improvement of the previous fixed/log-rank obstruction. It uses actual physical tensor/frame and Gibbs structure, not merely the compressed hyperbolic anchor presentation (which has the separately proved logarithmic-rank comparator). The exponent is allowed to be extremely small, but is fixed before N→∞. This is a norm-obstruction step; the native curvature covariance ratio and the full signed trace/J2 remain open.

## 1. Physical inputs and polynomial low-rank compression

Use physical Hilbert dimension N, four physical endpoints of the paired adjoint vector X, with crossed order (1,4) and (2,3). On (1,4) the true action is F_l=H_l⊗overline(H_-l), where H_l is the actual scalar-free holonomy; all scalar coordinate conventions may be absorbed into the corresponding known phase. Let δ_N=O(polylog N/√N) denote the given full paired projective defect, uniform on the nearcritical box (and on every smaller polynomial box). The crossed reduced density ρ is trace one. Partial trace and the pure-state trace-distance bound give
 ||F_l ρ F_l*−ρ||_1≤2δ_N.
Here a global eigenphase drops out. Same for any random average of those l.

Suppose along a subsequence λ_max(ρ)≥c_N=N^-κ. Choose a threshold in [c_N/4,c_N/2] separated from the spectrum by g≥c_N²/C by taking a midpoint of a longest gap: at most 4/c_N eigenvalues lie in or above that interval. Let P be its upper spectral projection of rank r, with 1≤r≤4N^κ. As in the previous fixed-rank proof, the complement of each column F_l v_j for a normalized eigenvector v_j in P is bounded by 2δ_N/g using the inverse of ρ−λ_j on the complement. Thus uniformly in l,
 ||(I−P)F_l P||+||(I−P)F_l*P|| ≤ η_N=C√r δ_N/g
                        ≤ C polylog(N) N^(-1/2+(5/2)κ).                 (1)
The same calculation applies with both signs of the unitary. Let V_l be the unitary polar compression on P H. Then ||V_l*P−P F_l*|| ≤Cη_N, by the leakage and singular-value bounds. Set σ=P/r. Since the operator difference F_lPF_l*−P has rank ≤2r and norm O(η_N),
 ||F_l σ F_l*−σ||_1≤Cη_N.                              (2)

The actual one-copy broad winding channel, for either sign of l, has normalized-HS (equivalently ordinary-HS) contraction ≤1/2 on trace-free matrices for a sufficiently inflated nearcritical polynomial box (TRACE2122/2124 and SHAfa1f6cbed §3). Taking either physical marginal σ_i of (2) gives ||Φ(σ_i)−σ_i||_1≤Cη_N, where Φ is that one-copy mean. Iterate it k_0=ceil(4 log_2 N) times, use trace-norm contraction, and then its HS gap:
 ||σ_i−I/N||_1 ≤C k_0 η_N+√N 2^-k_0 ||σ_i−I/N||_F
               =O(log N η_N)+O(N^-3).                 (3)
This avoids a dimension loss from a single HS comparison. Fix κ<1/20 initially, so all these errors are polynomially small (up to polylog).

## 2. Coherent-vector ensemble as a random-access code

Use the actual product tight coherent frame on the crossed physical pair, analysis isometry J, vectors ψ_z (unit, with the appropriate conjugate incoming frame) and uniform resolution weight w=N^-2:
 Jv(z)=sqrt(w)<ψ_z,v>,   w sum_z |ψ_z><ψ_z|=I.
Each physical center belongs to the N-by-N torus grid. The ensemble associated with σ is
 p(z)=w||Pψ_z||²/r,     v_z=Pψ_z/||Pψ_z||,
where zero probability vectors are omitted. It is an ensemble of pure states in r dimensions with average σ. Each physical marginal of p differs in total variation from the uniform physical grid by at most the corresponding trace-norm error (3), by POVM measurement contraction.

In the actual structural character coordinates let H be the conjugacy from physical centers to the linear character torus, and T=L^T its linear hyperbolic clock, so H_*area=μ. The crossed fundamental symbol is the SUM:
 φ_l(z)=e(l·C(z)),    C(z)=H(z_1)+H(z_4),
because the second action is conjugate of the negative winding. The actual strong coherent-analysis estimate in SHAf6d05485 §2, equation (5), applied to this two-factor product gives
 ||J F_l−M_(φ_l)J|| ≤ C[(1+|l|)N^(1/2−b)+|l|²/N+(1+|l|)N^(−b/2)],
with b>.99 and fixed coordinate normalization. This follows by the same two-factor telescope (including the incoming conjugate); no four-factor or joint moment factorization is assumed.

Choose β>0 sufficiently small once and for all, less than half of min(b−1/2,1/2,b/2) and less than half a fixed Hölder exponent of H. For 0≤j≤J_N=floor(β log_λ N), l=L^j e_i has ε_l=O(N^-a) for some a>0, uniformly j. These labels lie in the supplied actual winding box. Since adjoint coherent analysis gives ||F_l*J*−J*M_(bar φ_l)||≤ε_l, and all operators prefixed by P or V_l*P have rank at most r, we have the exact ensemble bound
\[
  \mathbb E_{p}\|V_l^* v_z-\overline{\phi_l(z)}v_z\|^2
  =r^{-1}\|V_l^* P J^*-P J^*M_{\bar\phi_l}\|_F^2
  \le C(\eta_N+\varepsilon_l)^2.                       (4)
\]
Indeed insert P F_l* J*; each of the two rank≤r differences has HS norm≤√r times its operator norm. This dimension cancellation is essential.

Spectral measurement of the unitary V_l* on the encoded v_z yields a random circle phase whose expected squared chord error from overline φ_l(z) is exactly the left-hand pointwise squared norm in (4). Since l=L^j e_i, this retrieves the i-th circle coordinate of T^j C. Fix a regular circle partition of K sufficiently fine equal arcs (K will be chosen independent of N), with a uniformly translated origin for its boundaries. Two circle points at distance d are assigned different labels with probability at most min(1,Kd) over that shift. Chord distance bounds circle distance by a fixed constant. By Cauchy and (4), for each i,j one may choose a deterministic shift of this partition for which the classical coordinate symbol C_(j,i) of T^j C is recovered by that quantum measurement with mean error at most
 e_N≤ C_K (η_N+ε_l)=o(1)
uniformly over the selected times. Different times/axes may use different boundary shifts. This avoids any assumption about atoms of the center distribution and needs no simultaneous measurements.

We record the exact entropy implication for a classical string of all the selected center symbols, denoted C^M, encoded in v_z (potentially with several z per string). A standard classical-quantum entropy inequality gives
 H(C^M) ≤ log r + ∑_(j,i)[h_2(e_N)+e_N log(K−1)]
        = log r+o(M).                                  (5)
For completeness use the cq state of the string and its r-dimensional encoding. Holevo information I(C^M:Q)=S(average quantum state)−E S(conditional state)≤log r. Strong subadditivity gives H(C^M|Q)≤∑ H(C_(j,i)|Q); by measurement data processing each ≤H(C_(j,i)|decoded symbol), and Fano's elementary entropy inequality bounds the latter by h_2(e)+e log(K−1). This works for arbitrary correlations and nonuniform classical strings. Counting two coordinates costs only the fixed factor two, not a simultaneous quantum decoder. The underlying entropy method is classical quantum random-access coding (A. Nayak, *Optimal lower bounds for quantum automata and random access codes*, arXiv:quant-ph/9904093, author PDF §3) and strong subadditivity (Lieb--Ruskai 1973, DOI 10.1063/1.1666274); the displayed correlated-string inequality follows directly from those standard entropy properties and is not an imported physical hypothesis.

## 3. Uniform information lower bound for structural SUM at one date

The actual μ has no centrally reflected translate preserving it, and has nonzero Fourier coefficients at a finite list of integer characters generating Z² (TRACE1878 exact literal parity-breaking response). Therefore for ANY coupling (X,Y) with both marginals μ, the sum C=X+Y cannot be independent of X. Indeed independence would imply for every k
 μhat(k)= E e(kY)=ρhat(k) overline(μhat(k)),   ρ=Law(C).
At every nonzero generating anchor, |ρhat(k)|=1, forcing e(k C) to be deterministic. Because the anchors generate the integer lattice, C itself is a deterministic b. The relation then says the reflected translate b−X has law μ, contradiction.

This nonindependence is uniform in the following finite coarse sense. Couplings of μ with μ form a compact weak set. The map taking a coupling to Law(X,C)−μ⊗Law(C) is weakly continuous and never zero. Products of continuous functions separate signed measures on the compact product torus; hence finitely many real continuous product tests f_a(x)g_a(c), bounded by one, and δ>0 exist such that for every coupling at least one absolute correlation defect is ≥δ. To prove finiteness take an open cover by the strict nonzero test defects and a finite subcover. The same lower bound δ/2 holds whenever the two marginals are sufficiently weakly close to μ: otherwise extract a convergent coupling subsequence on the compact product and contradict the exact statement. This does not assume any mixing of the coupling itself.

Choose a fixed sufficiently fine two-sided Markov-cylinder partition A of the actual linear Gibbs code, interpreted as sets on the structural torus up to its μ-null boundary. Its atoms have uniformly small diameter by hyperbolic coding, so all f_a are uniformly approximated on atoms within δ/32 by constants. Choose the fixed circle resolution K used above so the square grid on C approximates all g_a by constants on each cell with error ≤δ/32, **for every translated origin of each coordinate grid**. Therefore the classical atom label X_A and the two coordinate grid labels C_bin have a mutual information bounded below by some fixed γ>0 for all such approximate couplings and every choice of grid shifts. Indeed replacing continuous tests by step tests changes the correlation by at most δ/4, so the joint discrete law minus its product marginal law has L¹ distance at least δ/4. Pinsker gives I≥δ²/32 in natural-log units (any smaller fixed constant γ is sufficient). This is an actual parity-asymmetry information floor, not a positivity claim about arbitrary symmetric maps.

At each sampled date j the two marginal center distributions of T^j H(z_1), T^j H(z_4) under p are uniformly weakly close to μ. To see it quantitatively, first replace each physical grid marginal by uniform grid using (3). Couple a uniform grid point with a uniform physical point by uniform jitter inside its cell of width O(1/N). Their structural coordinates after T^j differ by ≤ C λ^j N^-b_H =O(N^(β−b_H)), where b_H>0 is a fixed Hölder exponent of H and β<b_H/2. The continuous structural law is exactly μ at all dates by area invariance. Thus the finite test defects above apply uniformly j≤J_N for all sufficiently large N. We obtain
 I(X_j;C_j)≥γ                                          (6)
where X_j is the fixed A-atom of T^j H(z_1) and C_j is the pair of the two readout grid labels of T^j C, with the shifts chosen for (5).

## 4. Native Gibbs decoupling upgrades the one-date floor to log N bits

Sample j=0,g,2g,... below J_N, M=floor(J_N/g)+1, with fixed large stride g. The actual two-sided Gibbs code has relative block mixing
 E(UV)≤(1+C e^-cℓ)EU EV
for positive functions on cylinder blocks separated by ℓ, uniformly in the lengths of those blocks (TRACE1296, TRACE1878 §relative block estimate). The fixed partition A depends only on a fixed window of that code. Choose g large enough that the relative factor between successive X_j windows is ≤exp(γ/4). For the true stationary Gibbs source, the probability of every sampled symbol string is consequently ≤exp((M−1)γ/4) times the product of its one-date marginals: apply the positive block inequality successively with the entire previous cylinder block. Equivalently its entropy deficit satisfies
 ∑ H_μ(X_j)−H_μ(X_1,...,X_M)≤(M−1)γ/4,               (7)
by the relative entropy formula to the product measure. This does not use independence of the physical crossed joining.

We must transfer (7) for a GROWING word, not just fixed-time weak convergence. The first marginal p from (3) differs from uniform physical grid by TV O(polylog N N^-1/2+(5/2)κ). Under the uniform jitter coupling of the grid with actual area, the two structural orbits remain within δ_N'=C N^(β−b_H) at every sampled date. The boundary of A is a finite union of preimages of Markov sides under finitely many linear dates, i.e. finite stable/unstable segments. Their physical images under H^-1 are finite smooth Anosov stable/unstable compact arcs. Hölder continuity of H^-1 with exponent b_inv>0 implies the μ-mass of the structural δ-neighborhood of those boundaries is O(δ^b_inv): its physical preimage lies in the Cδ^b_inv-tubular neighborhood of finitely many compact smooth arcs, of area O(δ^b_inv). Invariance of μ and a union bound over M=O(log N) therefore show that the full sampled A-name of the jittered grid point equals the actual continuous Gibbs name except on probability O(M (δ_N')^b_inv)=o(1). Together with (3), the entire sampled X-name under p has TV distance o(1) from the true Gibbs sampled-name law. Cylinder boundary assignments on the zero-disagreement event are immaterial.

The elementary finite alphabet entropy-continuity bound |H(P)-H(Q)|≤h_2(tv)+tv log(D−1) for alphabet size D (couple the variables and use classical Fano), here D=|A|^M, transfers (7) with O(M tv)+o(M)=o(M) additional error, including the sum of single-letter entropies. Thus under the actual coherent ensemble p,
 ∑ H_p(X_j)−H_p(X_1,...,X_M)≤Mγ/4+o(M).                (8)

By the classical chain rule and conditioning reducing entropy,
\[
 I_p(X^M;C^M)\ge \sum_j I_p(X_j;C_j)
                  -[\sum_j H_p(X_j)-H_p(X^M)]
               \ge 3γ M/4-o(M).
\]
In particular H_p(C^M)≥γ M/2 eventually. Combining with (5) gives
 log r ≥ γ M/2-o(M) ≥ (γ β/(3g log λ)) log N
for all sufficiently large N (enlarge the onset to absorb floors and errors). But r≤4N^κ from the hypothesized large crossed eigenvalue. Choose once and for all
 0<κ<min(1/20, γ β/(4g log λ)).
This is a contradiction. Hence the claimed crossed largest-eigenvalue power bound. Complementary crossed pair has the same nonzero spectrum by Schmidt decomposition of pure X. Finally ||ρ||_F²≤λ_max(ρ)trρ=λ_max(ρ), giving its Frobenius bound.

**Why the abstract Sol comparator is irrelevant.** It has exact commuting anchors and Planck-scale mixing junctions but has no physical coherent-vector realization with flattened Gibbs marginals and the actual nonreflection response. The present argument uses all of those: low-rank encoding dimension r limits accessible classical entropy, while the actual physical product frame realizes a fixed positive information rate in the crossed structural sum even for an arbitrary coupling. No shadowing of center pseudoorbits or uniform approximate joint diagonalization is needed.

**Consequences and boundary:** in the curvature covariance criterion, the two crossed marginal Frobenius norms are now polynomially small, along with whatever independent quantitative control exists on the same-sign marginals. A native gap-to-covariance ratio exceeding these errors would suffice to exclude the full half-clock norm survivor. This proof itself supplies no actual curvature covariance upper bound or one-adjoint gap, and no removal of signed trace prefactors or full BGS/J2 conclusion. It does not infer a maximal entropy for four-endpoint joinings (the actual low-entropy nonpair joining obstructions remain compatible); only a strictly positive information rate for the CROSSED sum is used.

**Exact native dependencies:** physical strong coherent analysis SHAf6d0548502c2cee4d76df7591e910c24192c6a8f3a6a4b81637a09706c9712da §2 (TRACE1293 growing-holonomy comparison); literal no-reflection and nonzero generating anchors, relative Gibbs product SHA dfc5cb979f88f2bd73e23e1b5fd2e97c97efce241edc01a854a49f7354bc0c1c (TRACE1878, TRACE1296); actual all-base one-copy channel HS gap and signed crossed family SHAfa1f6cbed5987ad593e6b5b3ac8f32788e9c7cee4fa6d2b574e86d8a493a1744 and TRACE2122/2124; actual static log/boost quasimode SHA1faef8b0 and SHA74d30afc. Classical Pinsker, Fano, Holevo and strong subadditivity used only in the finite entropy inequalities explicitly displayed above.
