# A genuine rare-current mixed disturbance bound and vanishing full logical-matrix collision energy

The actual long-winding Ward estimate controls not just the number of cells bearing a signed scalar current. A small quantum list on the complementary physical legs can capture order-one rare charge only if its readout effects have much larger commutator energy under the **two specific true long generators** than the near-horizontal state does. A passive logical register of arbitrary dimension cannot do so, even by a noncommuting family of tests. On an arbitrary genuine rounded rank-r frame, the entire r by r array of outgoing logical current matrices has polynomially vanishing normalized squared Hilbert–Schmidt collision energy, although its sum is close to the logical identity in normalized trace norm. These are native mixed estimates, not an identification of a posterior chain with physical time.

## 1. Physical hypotheses and list test

Use the true reference/all-base two-slot long-winding theorem `geometry/native_long_winding_near_Ward_and_rare_curvature_spread.md` SHA256 `dafa0e15e56b7ab901aec1892975608c2903d95fd6a2ee4cad482f6584685250`, especially (2)–(4) and its spectral/physical distinction. At a=3/8 the area |Δ| is of order N^(-1/4) and the phase grid is M=floor N^(1/16). Denote its actual product sequential four-index POVM by (P_c) on two physical slots, and by J_i=s_i S_i(I+D_R) its *individual* signed current on one of those two, with H≥||J_i||op and H≤C N^η, η=10^-8. E_N and Q_N are the native smooth positive structural selector and its sharp spectral projector from that source. Their order with J_i is fixed. Q_N is not claimed to be a spectral projector of D_R. Write V_N=C N^(-10^-6) for the uniform bound on tr_N(Q_N−E_N)². The collective unitaries R_A,R_B have the source's actual A,B on the first two measured slots, and their genuine collective actions on all other physical slots. Optional passively carried reference factors have identity action. The same true labels are used on all slots. Frames here have the raw turn-0150 squared fixed-label bound d²=N^(-1+o(1)), including both long generators. Put ν(dx)=||Ψ_x||² dx, ψ_x=Ψ_x/||Ψ_x|| as appropriate, with unit total mass. On the active charged slot assume the actual integrated marginal trace distance to I/N is O(d) as follows from the one-design. Formulas use pointwise normalized states then integration against ν; paths/measurements may be chosen at each x.

On the remaining physical slots and/or passive logical register take arbitrary tests 0≤B_c≤I indexed by c, with Σ_c B_c≤m I fiberwise, m≥1. They need not commute with one another, or come from simultaneous measurements. This includes any genuine POVM on the other legs reporting a list of at most m candidate cells. Define the actual squared disturbance

    D_list = ∫ Σ_{G∈{A,B}, c} || [R_G,√B_c] ψ_x ||² dν.                        (1)

Let I_sharp be ∫ Σ_c |⟨ B_c Q_N J_i P_c ⟩_{ψ_x}| dν. The same definition with E_N gives I_smooth. These individual readings can be complex, and are not probabilities. Then

    I_smooth ≤ C m N^(-.12) + N^(3/16+o(1)) sqrt(m D_list),
    I_sharp  ≤ I_smooth + H sqrt(V_N+O(d)).                                      (2)

The sign s_i is retained throughout. For m=o(N^.12) and a true order-one sharp reading I_sharp≥c>0, it follows that

    D_list ≥ c' N^(−3/8−o(1))/m.                                                (3)

For instance any one genuine POVM trying to name the cell with an order-one signed return pays at least N^(-3/8-o(1)) on these two true generators, compared with N^(-1+o(1)) for the original common-horizontal state. There is no assumption that such a POVM exists. Every list on a passive register has D_list=0 exactly. No optical or classical measurement model of the four physical charges has been imposed.

**Proof.** Write L_c=√B_c and consider subnormalized vectors ξ_c=L_cψ, b_c=||ξ_c||²; if zero, omit. Every B_c commutes with the physical operators E_N,J_i,P_c. Let σ_c be the two-measured-slot marginal of |ξ_c⟩⟨ξ_c|. Let ε_c be its maximum trace-norm change under the two actual measured-slot generators. The passive/other slots of each full collective product disappear under this partial trace, so

    ε_c ≤ 2 sqrt(b_c) Σ_G ||(R_G−I)L_c ψ||.
    Σ_c ||(R_G−I)L_c ψ||² ≤ 2m ||(R_G−I)ψ||² + 2Σ_c ||[R_G,L_c]ψ||².

The first line uses |||u⟩⟨u|−|v⟩⟨v|||₁≤(||u||+||v||)||u−v||. For the second, expand by the product rule and use Σ L_c²≤m I on (R_G−I)ψ. Since Σ b_c≤m, Cauchy over c, then over x, gives ∫Σ ε_c≤C(m d+sqrt(m D_list)). In the source's (4), multiply its normalized estimate by b_c. The terms with ε_c are multiplied by C log²(2M)[1/(M|Δ|)+M H]=N^(3/16+o(1)); the remaining terms, including the native selector commutator τ≤C N^(-.308), are ≤ C b_c N^(-.12). This last assertion follows directly from (4) with state defect set to zero there; for example τ/(M|Δ|) ≪ N^(-.1204). Inserting the preceding bound and summing proves the smooth result, including C m d N^(3/16+o(1))=o(mN^(-.12)). The normalization did not demand flatness or uniform near-invariance of the postselected states. For sharp comparison choose arbitrary phases |z_c|≤1. The POVM isometry v↦(√P_c v)_c intertwines the separate register B_c, so ||Σ z_c P_c B_c||op≤1, even for incompatible B_c. Cauchy applied to ⟨(Q_N−E_N)J_i Σ z_c P_cB_c⟩ costs H⟨(Q_N−E_N)²⟩^(1/2), since ||Q_N−E_N||≤1. Integrate and use the actual unconditioned marginal bound. This proves (2)–(3). Maximizing the phases may be done separately at each x for the finite cell list.

## 2. Actual logical collision coercivity on all off-diagonal coherences

Let F_x:C^r→four physical slots be a pointwise isometry of a genuine putative Heisenberg horizontal frame, with its uniform mixtures satisfying the fixed-label hypotheses above. Use its Choi vector (1/√r)Σ_a F_x e_a ⊗e_a with passive r-dimensional logical reference; its one-slot marginal has the stated near-uniform estimate. For a smooth operator O=E_N J_i or a sharp O=Q_N J_i form the genuine logical transition matrices

    T_c(O)=F_x* O P_c F_x.

Write ||T||_{2,r}²=Tr(T*T)/r, ||T||_{1,r}=Tr|T|/r. Conditional upon x, logical effects in Choi notation correspond to the ordinary transposes of their matrices. Uniformly in r, including r≳N,

    ∫ Σ_c ||T_c(E_N J_i)||_{2,r}² dν ≤ C H N^(-.12),
    ∫ Σ_c ||T_c(Q_N J_i)||_{2,r}² dν ≤ C[H N^(-.12)+H²(V_N+O(d))].             (4)

In particular the first bound is O(N^(-.12+η)) and the second is O(N^(-10^-6+2η)). These bounds include every off-diagonal logical matrix entry, not simply Σ_c|Tr T_c/r|². They also give the same bounds for the mean squared normalized logical current of a random independent sign mask on the cell labels, by exact sign orthogonality; such a mask is an analytical test only.

To prove the first line take O=E_NJ_i and, separately at phase θ=0,π/2, choose the two logical POVM subfamilies

    B_c^± = (1/4)F_x* (I±e^(iθ)O/H) P_c (I±e^(iθ)O/H)*F_x.

Both are positive and Σ_c B_c^±≤I because the total is the corresponding compressed square divided by four; ||O/H||≤1. The difference B_c^+−B_c^− equals Re(e^(iθ)T_c)/H exactly. These are legitimate passive tests after the ordinary transpose on the Choi reference. Applying the smooth list bound (2) at m=1, D_list=0 to each family gives

    (1/H) ∫ Σ_c tr_r[Re(e^(iθ)T_c)]² dν ≤ 2 C N^(-.12),

where the expression denotes tr_r of the square of the Hermitian matrix, not its scalar trace squared. Indeed tr_r B Re(e^(iθ)T)=Re tr_r B e^(iθ)T. Adding both phases recovers tr_r T*T. Bounds do not assume normal cells or normal O.

For the sharp difference put V=Q_N−E_N. Dropping the middle projection F_x F_x*≤I in T_c(VJ_i)T_c(VJ_i)* and using Σ_c P_c²≤I gives the **operator** bound

    Σ_c T_c(VJ_i) T_c(VJ_i)* ≤ H² F_x* V² F_x.

Thus its integrated normalized trace is ≤H²(V_N+O(d)) on the actual unconditioned state, without either a square root or a count of cells. Apply the squared triangle inequality to obtain (4).

The smooth and sharp ranges are not purely traceless noise on the logical system. In fact

    ∫ || Σ_c T_c(E_N J_i) − s_i I_r ||_{1,r} dν = o(1),
    ∫ || Σ_c T_c(Q_N J_i) − s_i I_r ||_{1,r} dν = o(1).                         (5)

Here the sum is exactly F_x* O F_x. To check the scalar calibration with a logical observer, use the actual all-base diamond one-design of `spectral/single_winding_design.md` (95669af0…) or a bounded convolution of the uniform polynomial HS gap at a sufficiently large exponent. The j-slot plus logical Choi marginal σ_{jR}(x) satisfies

    ∫ ||σ_{jR}(x)−(I/N)⊗(I_r/r)||₁ dν ≤ C d + O(N^-3).

Indeed partial trace after a full collective h acts just by h_j⊗I on these two slots; averaging the rank-two vector comparison first costs ≤2√(∫E_h||(R_h−I)ψ||²) and the diamond design handles every passive register size. Pairing this trace-norm estimate with O times an arbitrary contraction on the logical reference gives ∫||F_x*OF_x−tr_N(O)I_r||_{1,r}dν≤H(Cd+O(N^-3)); the logical test can vary measurably in x by finite-dimensional polar decomposition. Geometry's physical calibration gives tr_N(E_NJ_i)=s_i+o(1) uniformly; the sharp trace differs by ≤H√V_N=o(1). This proves (5). Coherent conditional logical states, not only a fixed diagonal choice of frame, are thus tested by (2),(4),(5).

**Rank frontier.** These inequalities are on actual r-dimensional logical emissions of a proposed near-horizontal frame, and are unaffected by any choice of frame basis. They imply a physical inverse requirement: excluding all r≳N this way would follow from an independently derived native lower collision for this same family exceeding (4), or from a true low-disturbance small-list decoder with the response in (3). Neither follows from large r alone. For example the purely algebraic matrices T_c=I_r/K on K cells have total I_r and collision 1/K at *every* r; this is a check on the inference, not a purported native example. The signed charge is not a probability, the posterior comparison is not physical chronology, and no r=o(N), F₂, Half or Sine₂ closure is inferred here.
