# A genuine soft CP covariance cannot transmit a good pure input to an almost pure output: Stinespring orbit conductance

**Concrete actual rank-one input/output obstruction, not the full traceless gap.** Under the genuine one-copy, shot-noise and projective one-adjoint tests simultaneously included in the actual soft covariance's near-Heisenberg Hellinger law, outside a physical subspace of rank N^o(1) its completely positive map sends every pure state to a density with an eigenvalue deficit at least N^-o(1) from one (with the stated unnormalized physical moment control). This excludes near-perfect rank-one transitions, not only diagonal ones. The proof uses a dimension-free conductance inequality for the Gram graph of a genuine physical state orbit and the equivariance of the canonical covariance Stinespring map. It requires no exact algebra support. It does not exclude higher-rank noiseless sectors or prove their rank o(N).

## 1. Genuine law and covariance hypotheses

Let H=C^N, let V=Herm_0(H) be the real traceless matrix Hilbert space with normalized trace metric, and complexify it when necessary. Let Q≥0 have real operator-space trace1 and define S_Q=E A², A=√Q ξ, Φ_Q(X)=E A X A. Write M=||S_Q||op (in the actual selected bin M≤polylog). The genuine selected soft covariance has

    h=E_g ||u_g*√Q u_g−√Q||_F²<=N^-1+o(1),   u_g=Ad_g,
    ||√S_Q−I||²_{2,N}<=N^-1+o(1).                         (1)

Here the actual common word law g is chosen from the beginning of the log-bin selection to contain, with fixed/subpower-positive weights, the following tests (or their bounded/logarithmic word combinations):
- true high-precision first design with for every physical unit v,
  ||N E_g |gv><gv|−I||op<=δ, δ<=N^-D for a fixed sufficiently large D;
- PRIOR true uniform linear-cut shot noise of `native_linear_cut_readout_entropy_amplification.md` §3 (also the stronger maintained `uniform_tangent_tomography.md` Eq.(1)):
  E_g v_{P_v}(g*P g)>=κ min(tr_N P,1−tr_N P) for every physical cut P and unit v, with κ=N^-o(1);
- genuine phase-uniform projective one-adjoint gap (new micro source `native_projective_traceless_one_adjoint_gap_by_boosted_trace_phase_transport.md`, SHA b42090fa…):
  sup_{|f|<=1} ||E_g f(g) u_g|_{V_C}||op<=1−κ_p, κ_p=N^-o(1).

These may be put in one common law: append an independent sufficiently accurate genuine one-copy design word on one or both sides of each test. The cut shot-noise bound is uniform over both cut and input state, so conditioning on appended words preserves it. A phase-optimized operator-norm bound on a branch is preserved under independent left/right multiplication by actual unitaries: condition on appended labels, including any label-dependent phase, then use norm convexity. Mixing the resulting branches preserves a common strictly positive fraction of both κ and κ_p. The appended design gives the first-design requirement on every branch. The actual covariance selection must include all constituent laws so that (1) holds for the composite law by telescoping squared Hellinger; this is NOT inferred for an arbitrary post hoc change of test law. All gates are actual at the same base. If effective depth polylogarithmic or branch weights subpower, the near-Heisenberg power in (1) is preserved.

The normalized root-marginal estimate in (1) gives

    ||S_Q−I||_F² <= C N(M+1)||√S_Q−I||²_{2,N}=N^o(1).     (2)

The only normalization used in (2) is ordinary physical Frobenius on the left. No op convergence of S_Q on the full physical fiber asserted.

## 2. State-orbit Gram graph has true subpower conductance

Fix any unit v, labels g~ν and y_g=g v. Put M_y=N E |y_g><y_g|, so ||M_y−I||op<=δ. Define symmetric nonnegative weight

    K(g,l)=N |<y_g,y_l>|².

Its degree d_g=∫K(g,l)dν(l)=<y_g,M_y y_g> belongs to [1−δ,1+δ]. It defines a reversible weighted graph with degree measure comparable to ν.

For a measurable set L of labels of ν-mass s<=1/2, M_L=N E_{g∈L}|y_g><y_g| satisfies 0<=M_L<=M_y and tr_N M_L=s. Its exact outgoing flux is

    C(L)=∫_{g∈L,l∉L} K(g,l)dν(g)dν(l)
        =tr_N M_L(M_y−M_L).

Put B=M_L/(1+δ), a positive contraction, and f=tr_N B(I−B). Since M_y>=I−δ I,

    C(L)>=(1+δ)² f−2δ s.                                 (3)

Let P=1_{B>=1/2}, rank fraction p. The pointwise scalar inequality |B−P|<=2 B(I−B) in B's eigenbasis yields |p−s/(1+δ)|<=2f. Expected classification error for label membership L by the physical cut P on orbit y_g is

    ∫_L <y_g,(I−P)y_g>dν+∫_{L^c}<y_g,P y_g>dν
       =tr_N[(I−P)M_L+P(M_y−M_L)]
       <=2(1+δ) f.

The last inequality follows by replacing M_y≤(1+δ)I in the second term and combining: (1+δ)tr_N |B−P|. The variance v_{P_v}(g* P g) is at most this pointwise binary classification error, irrespective of label membership. Genuine shot noise therefore gives κ min(p,1−p)<=2(1+δ) f.

If f>=s/16, the flux bound is already a fixed fraction of s for tiny δ. Otherwise, when s>0, p is comparable to s and 1−p is bounded below (s<=1/2, |p−s/(1+δ)|<s/8). Then f>=cκ s. In both cases for δ=o(κ),

    C(L)>=c κ min(s,1−s).                                (4)

The same follows for s>1/2 by complement. This includes tiny s: no assumption that the inferred cut has macroscopic rank; if it is zero, the case f>=s/16 applies. Thus the usual symmetric counting-measure/degree-comparable Cheeger argument gives, for every Hilbert-valued square-integrable function F_g,

    E_{g,l} ||F_g−F_l||²
        <= C κ^-2 E_{g,l} K(g,l)||F_g−F_l||².             (5)

For completeness prove the scalar inequality by subtracting a ν-median, applying layer cake to positive and negative parts of the squared function, (4) on their level cuts, and Cauchy with row degree<=1+δ. This gives Dirichlet energy >=c κ² variance. Apply it in each real coordinate of a finite-dimensional Hilbert-valued F and sum. Infinite label measures cause no difficulty; the actual tests may also be finite. No higher matrix moment assumed by (4). The arbitrary-Hermitian shot-noise rederivation SHAae752c14 is not a new claim (its stronger complex version is already in main); this graph argument uses only the cited prior native cut version.

## 3. Equivariant Stinespring map and weighted agreement on the orbit graph

Choose a real orthonormal basis e_i of V. The canonical covariance Stinespring map W:H→H⊗V_C is

    W x = Σ_i (√Q e_i) x tensor e_i.

Then W*W=S_Q and Tr_environment W P_x W*=Φ_Q(P_x). Since u_g is real orthogonal in e_i, direct reindexing gives the exact covariance

    W_Q g = (g tensor u_g) W_{u_g* Q u_g}.                (6)

Define the physical positive error moment

    T=E_g Σ_i [(u_g*√Q u_g−√Q)e_i]².

Then Tr T=N h=N^o(1), and E_g ||(W_{u_g*Qu_g}−W_Q)x||²=<x,T x>. Fix a small threshold θ>0 specified below and discard the physical eigenvectors of T above θ; their rank <=Nh/θ. Also discard S_Q physical root eigenvectors for which |√λ−1|>θ; rank <=N^{o(1)}/θ² by (1). The intersection G of the retained ranges has combined codimension N^o(1) for subpower θ. For each unit u∈G,

    <u,T u><=θ,    |<u,S_Q u>−1|<=3θ                     (7)

for θ small.

Suppose Φ_Q(P_u) has a near-pure transition to a unit v, i.e.

    <v,Φ_Q(P_u)v>>=1−ε.

The environment component a_0=(<v| tensor I) W u has squared norm exactly that transition probability and belongs to V_C. Choose unit a=a_0/||a_0|| (if 1−ε>0). By (7) and the orthogonal product projection,

    ||W u−v tensor a||² =<u,S_Q u>+1−2||a_0||
                         <=3θ+2ε.

For g put x_g=g u, y_g=g v, a_g=u_g a and z_g=y_g tensor a_g. Equation (6) and (7) imply

    η=E_g ||W x_g−z_g||²<=8θ+4ε.                         (8)

Both x_g and y_g have first moment covariance (I+op O(δ))/N. Hence the covariance of W x_g has operator norm <=(1+δ)M/N; and that of z_g is <=(1+δ)I/N since |a_g><a_g|<=I. For independent labels g,l define Δ_{gl}=<x_g,x_l>−<z_g,z_l>. Use W*W=S_Q to split it:

    Δ=<x_g,(I−S_Q)x_l> + <W x_g−z_g,W x_l>
                               + <z_g,W x_l−z_l>.

The first squared mean is <=(1+δ)²||S_Q−I||_F²/N². Each other squared mean is <=(1+δ) max(M,1)η/N by conditioning on the label of the error vector and using the other independent label's covariance op cap. Squared triangle yields

    E|Δ|² <= C[N^-2+o(1)+(M+1)η/N].                       (9)

This is the crucial gain 1/N from actual one-copy isotropy on INDEPENDENT mathematical test labels. It does not sample the physical slots independently in a true orbit.

Let F_g=|a_g><a_g|, a rank-one projector on the complex traceless adjoint environment. Then

    E_{g,l} K(g,l)||F_g−F_l||_F²
      =2N E_{g,l} [|<y_g,y_l>|²−|<z_g,z_l>|²].

By the first design, E|<x_g,x_l>|² and E|<y_g,y_l>|² both equal (1+O(δ²))/N (their marginal trace is exactly one and op discrepancy traceless). Also |<z_g,z_l>|<=|<y_g,y_l>|. The difference of squared moduli of the x and z inner products is bounded by |Δ| times their sum of moduli. Thus (9), Cauchy and degree normalization prove

    E K(g,l)||F_g−F_l||²
       <= C[δ²+N^-1/2+o(1)+sqrt((M+1)η)].                (10)

Apply (5). Since every F_g is a rank-one projector, putting Fbar=E F_g gives

    1−Tr Fbar²
       <= C κ^-2[δ²+N^-1/2+o(1)+sqrt((M+1)η)].           (11)

The largest eigenvalue of trace-one Fbar is at least Tr Fbar². Choose a unit leading eigenvector a_* in V_C. Then

    E_g |<a_*,u_g a>|² >=1− RHS(11).

On the other hand the phase-uniform actual projective one-adjoint bound gives

    E_g |<a_*,u_g a>|² <= E_g |<a_*,u_g a>|
                        <=1−κ_p,                        (12)

choosing the measurable scalar phases of the individual matrix coefficients (zero coefficients arbitrary). This is why a plain mean one-adjoint gap, with no phase optimization, would not suffice in this step.

Choose θ=c κ^4 κ_p²/(M+1) with a sufficiently small fixed numerical c (including the constants in (8)–(11)). If ε<=θ, then the RHS error in (11) is <κ_p/2 for all sufficiently large N, since all κ,κ_p,1/(M+1) are subpower and δ polynomial. This contradicts (12).

Consequently for every unit u in the single common good physical range G of codimension N^o(1),

    ||Φ_Q(P_u)||op <=1−c κ^4 κ_p²/(M+1).                 (13)

The output trace is <u,S_Q u>=1+O(θ). Making the retained S_Q root threshold a fixed smaller multiple of θ if desired, the normalized physical density Φ_Q(P_u)/Tr Φ_Q(P_u) has the same order deficit from one. The maximum over v is already included: the same good range G works for every target v; no choice of v entered (7). No op-small unidentified group approximants are required.

## 4. Limits

This is stronger than the diagonal rank-one variance test: it rules out transition to ANY almost-pure target, even one orthogonal to the input. It applies to the actual SAME near-Heisenberg soft covariance and the genuine actual word library. The physical exceptional rank depends only on the indicated positive error moment and S1 root spectrum.

It does not prove a spectral gap on all traceless matrices of Φ_Q. For the exact uniform traceless covariance on M_a⊗I_b, a≥2, the output on a pure input is a/(a²−1) times I_a tensor its spectator marginal minus the original pure projection divided by a²−1. Its largest eigenvalue is <=a/(a²−1)<1, while the high-rank matrix commutant I_a⊗M_b gives exact eigenvalue1. This counterstructure satisfies a pure-output deficit and illustrates why the reverse inference is false. Nor does (13) give a rank exponent for output states beyond ruling out near purity. A higher-rank generalization of the orbit argument would have vector z_0 of Schmidt rank r instead of rank-one a⊗v; the scalar weighted graph energy (10) would no longer follow from overlap comparison. Near-unit higher-rank modes and the actual extensive paired frame remain open.
