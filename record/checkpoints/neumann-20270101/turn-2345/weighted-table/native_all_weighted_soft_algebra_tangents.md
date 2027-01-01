# The true winding fibre excludes arbitrary weighted soft finite-dimensional C*-tables, even with no prescribed center or matrix size

Let M_N have its normalized complex Hilbert–Schmidt structure. The physical tower, base-independent true winding library ν, and anchored amplified-flux hypotheses are those in the single-table proof SHA256 7f9bbe89cae0ad12b24e797c6f85f42575af6cf4a63dc6fdd1c2fbce08c423dc, with required clarification b19e71fc6a543f1470e5e162003b1d2e324f79a51fb99ce525a30c56d25f2c0a. Add the positive-mass true all-observable Lie dispersion component (source SHA256 76a0c93fb123ef7d31dfb16a00748545a330b7726877b325a805dca65e8768b0) to its mixture. It has E||[A,gAg*]||²₂,N≥κ_N||A||₂,N⁴ for traceless Hermitian A, with 0<κ_N≤1 and κ_N=N^−o(1); truncate down to 1 if needed. The true one-copy gap q<1 is separate. All conclusions below are at each genuine base.

## 1. Statement for a completely arbitrary virtual table

A=⊕_{j=1}^s M_{d_j}, arbitrary integers d_j≥1, with faithful normalized trace τ=Σ w_j tr_{d_j}, w_j>0, Σw_j=1. Let S:(A,τ)→(M_N,tr_N) be any complex-linear, unital, adjoint-preserving Hilbert isometry, without assumed positivity. For independent product Haar unitaries U,V∈U(A), set

    μ=E||S(UV)−S(U)S(V)||²₂,N,
    Q_A=E |S(U)><S(U)|,                 Tr Q_A=1.
    h_ν(Q)=E_g ||u_g √Q u_g*−√Q||²_F,   u_g=Ad_g on M_N.

Q_A has eigenvalues w_j/d_j² on each orthogonal image S(M_{d_j}) of complex dimension d_j². These follow from the independent Haar blocks, standard matrix coefficient orthogonality, and the τ-Hilbert isometry. A real Hermitian covariance may be complexified in the usual orthonormal Hermitian basis without changing its eigenvalues, trace, or h. The laws U,V are auxiliary, never taken in place of the true g.

**Central concentration.** Write ε=μ+h_ν(Q_A). There is an absolute constant c>0 depending only on the fixed one-copy gap and probe weights such that

    ε ≥ c min(κ_N, 1−max_j w_j).                                      (1)

More specifically if ε<c κ_N, there is a specific virtual component j_* of original trace weight w_*≥1−Cε, and its actual rounded block described below has dimension D_* with |D_*−N|≤C N ε. No lower bound on the smallest weight is used. A diffuse or commutative center with nonconcentrated weights is excluded at a subpower rather than just a near-Heisenberg scale. An exactly scalar table is rightly not excluded.

**Full soft metric table obstruction.** Fix 0<γ<1. Let any positive operator Q on the physical matrix Hilbert space have trace one, ||Q||op≤N^−γ, and Tr(P_K Q)≥1/2 for some K of rank ≤N^(2−γ). Then for an η(γ)>0 and all sufficiently large n,

    μ(S)+h_ν(Q)+||√Q−√Q_A||²_F ≥ N^(−1+η(γ))                        (2)

simultaneously for all such Q,A,S, at every actual base. No plateau, r-th eigenvalue floor, restriction on (s,d_j,w_j), input prime-power dimension, or established physical associative model is assumed. The law ν here only depends on γ. For a regular table w_j=d_j²/n, n=Σd_j², Q_A=P_{S(A)}/n and h_ν(Q_A) is twice the mean Grassmann leakage. If n∈[N^γ,N^(2−γ)], (2) directly gives the same trade-off for *arbitrary-center* regular finite C*-tables.

## 2. Dimension-flexible dilation with weighted covariance, not an inverse weight bound

Put K₀=E S(U)S(U)*=E S(U)*S(U), tr_N K₀=1. For a fixed label u, realize a centered complex Gaussian of covariance Q_A by √Q_A times standard noise on the physical matrix Hilbert space. Its physical row moment E YY* equals K₀ because this moment depends only on complex covariance. Use the same noise with √(uQ_Au*) to couple the two physical fields. Applying the rectangular row square-root bound of the single-table proof to their coefficient matrices gives

    ||g√K₀g*−√K₀||²₂,N ≤ 2||u√Q_Au*−√Q_A||²_F.

By the true one-copy gap, h₀=||√K₀−I||²₂,N≤C h_ν(Q_A). In this weighted statement no common lower bound for K₀ or Q_A was presumed; the bounded inverse used below is at most 2 regardless of either spectrum.

Take Tξ(x)=S(x)*ξ on the finite span of the matrix coefficients of x∈U(A) times physical coordinate vectors. Left translation π is the direct sum of defining representations of the different U(d_j) with multiplicities. These are pairwise inequivalent, including the independent U(1) characters when d_j=1, because the center of each individual unitary group can be rotated independently. The coefficient space has dimension N Σd_j²≥N. Now T*T=K₀ and E_U||π(U)T−T S(U)||²_{F/N}=μ by exactly the same change U⁻¹x as before. The single-table proof §2 uses no simplicity of the representation until naming the Haar-commutant spectral projection. Applying its dimension-independent calculation verbatim gives a common maximal-rank partial isometry W:C^N→C^D, D=Σ d_j k_j, and exact representation ρ(X)=⊕_j (X_j⊗I_{k_j}), some k_j possibly zero, such that

    |D−N|/N ≤ Cε,
    E||S(U)−W*ρ(U)W||²₂,N + E||ρ(U)−W S(U)W*||²_{F/N} ≤ Cε.       (3)

Here ||·||²_{F/N}=Tr(·*·)/N for rectangular or D-square matrices; true g lives on the original N. Specifically J is the isometric polar extension of T; the leakage bound for JJ* uses (I−JJ*)T=0. Haar averaging and cutoff at 1/2 round to an exact invariant space; the bounded left inverse (max(√K₀,I/2))⁻¹ J* avoids all fourth-weight losses. The commutant decomposition gives precisely the multiplicities k_j above, since the block representations are genuinely distinct.

For an arbitrary fixed g set Q₀=Q_A and u=Ad_g. Define L_u on ran Q₀ by √Q₀ u Q₀^{†/2}. Its ordinary norm need not be bounded, but neither a test nor an error will use that norm. The following are exact in the originally weighted positive order:

    L_u Q₀ L_u* = √Q₀ u P_{ran Q₀} u* √Q₀ ≤ Q₀,
    ||(u−L_u)√Q₀||²_F = ||(u√Q₀−√Q₀u)P_{ran Q₀}||²_F
                       ≤ ||u√Q₀−√Q₀u||²_F=:h_g.                    (4)

Thus C=S*L_u S(U) lies in A, its covariance is ≤Cov(U) by the isometry, and E||g S(U)g*−S(C)||²₂,N≤h_g. This replaces the invalid assertion that an arbitrary ordinary Hilbert contraction would preserve a highly nonuniform weighted covariance. By linearity, the reverse inequality estimate for ρ(U)−W S(U)W* in (3) remains valid at C by this covariance ordering. This is not a bound for unweighted pseudoinverse entries.

As in the single-table proof, if D≥N put g'=WgW*+(I_D−WW*) (actual identity padding); if D<N replace g by a unitary g₀ preserving im W* at squared normalized distance O((N−D)/N), and use its restriction g'=Wg₀W*. In the latter transfer the comparison map W*ρ(U)W is a physical contraction at every U, so no high-variance S(U) problem occurs. Repeating the four-term chain with C from (4) gives, for the genuine virtual algebra B=ρ(A)⊂M_D,

    f_g=E_U dist²₂,D(g'ρ(U)g'*,B)≤C(ε+h_g).

The analogous inverse estimate holds with g'^* for the same g, since h_(g⁻¹)=h_g, and the block polar for g⁻¹ may be chosen as g₀*. This does not require the inverse law separately in the mixture. Product Haar on U(A) pushes to full Haar on U(B) after dropping zero multiplicities. We assume ε is small in these normalized-D equations, so D/N≈1; all claimed lower bounds are automatic at fixed large ε.

## 3. From averaged unitary leakage to every central cut

The trace-preserving Hilbert projection E_B onto a unital finite-dimensional *-subalgebra is its blockwise partial trace and is operator-norm contractive. For any X∈U(B), factor X=(XY)Y* using Haar Y∈U(B). Both factors have Haar marginals; independence is not needed. Project their conjugates separately by E_B; both projected factors have operator norm ≤1, as do the exact factors. Their product in B witnesses, after the two-term triangle,

    sup_(X∈U(B)) dist²₂,D(g'Xg'*,B)≤4 f_g,                          (5)

and similarly for g'^*. For a central projection P of B take 2P−I∈U(B). This puts g'Pg'* within O(ε+h_g) squared of B. Also for every Y∈U(B), the norm of [g'Pg'*,Y] equals that of [P,g'^*Yg'], bounded by twice its distance to B since P is central. Averaging over Haar Y bounds the squared distance to B' by O(ε+h_g), since twice that distance is the average conjugation displacement. In the block chart B=⊕M_dj⊗I_kj, the trace projections onto B and B' commute and compose to projection onto Z(B) (both remove off-diagonal blocks, then take independent partial traces on each). Hence the squared distance to the center is bounded by the sum of the two squared distances. Rounding Z=E_{Z(B)}(g'Pg'*) at 1/2 supplies a central projection C_g, with

    ||g'Pg'*−C_g||²₂,D ≤ 2 tr_D(Z−Z²) ≤ C(ε+h_g).                  (6)

Indeed for this projection distance the trace equals tr_D(Z+C_g−2ZC_g), and the rounded scalar summands are ≤2Z(1−Z). No assumption is made that exact central permutations of equal physical multiplicities can already be chosen.

We detail the link to *true* N-dimensional cut probes. For each fixed virtual projection P, if D<N use the physical projection E=W*PW. Then g₀E g₀*=W*g'Pg'*W and replacing g₀ by g in bounded projection tests costs O(|D−N|/N) squared. If D≥N use B₀=W*PW, 0≤B₀≤I. Its trace tr defect Tr(B₀−B₀²)≤D−N. Rounding B₀ at 1/2 to a projection E gives ||P−WEW*||²_F≤C(D−N): the part of P inside ran W pays at most that trace defect, while off-diagonal and complementary blocks cost O(D−N) by their ranks and norm one. The rank difference is bounded by this squared error, and g' is exactly g on ran W and identity on its complement. Therefore a fixed P and its physical E have normalized rank fractions within O(ε); bounds on ||[P,g'Pg'*]||² or ||g'Pg'*−P||² transfer as upper bounds for the corresponding E tests after a fixed multiplicative constant and an O(ε) error. This uses operator-norm-one projections, not an arbitrary unbounded tangent observable.

If all virtual central minimal blocks have rank ≤3D/4, pick a central union P in the interval [D/4,3D/4] by the usual greedy construction. Its commutator with g'Pg'* is O(ε+h_g) squared by (6), because P commutes with C_g. The corresponding physical E has normalized rank bounded away from 0,1. The actual Lie dispersion on E−tr_N(E)I gives a lower bound cκ_N, contradicting ε<c'κ_N for small enough c'. Thus, below that threshold, a unique virtual block P_* has rank D_*>3D/4.

For this P_*, if C_g does not contain it, rank(C_g)<D/4 and the rank gap in (6) already forces ε+h_g≥c. If C_g contains P_*, then ||C_g−P_*||²₂,D=(rank C_g−rank P_*)/D≤||g'P_*g'*−C_g||²₂,D. Either way

    ||g'P_*g'*−P_*||²₂,D ≤ C(ε+h_g).

Transfer this bound to its true physical E. The actual one-copy gap then gives 2(1−q)p(1−p)≤Cε for p=tr_N E>0.7. Thus 1−p≤Cε and (D−D_*)/N≤Cε. In particular |N−D_*|≤C Nε.

It remains to identify the giant's *abstract* weight, rather than confusing representation multiplicity with trace dimension. For any set of blocks J, let U_J be U on J, zero on its complement. In (3) the error for U splits orthogonally in mean square across any such partition, since U_j are independent with zero means and the maps are linear. For J the complement of the giant, tr_N norm of W*ρ(U_J)W is at most √((D−D_*)/N), and E||S(U_J)||²₂,N=Σ_{j∈J} w_j. Their mean-square difference is ≤Cε, so Σ_{j∈J}w_j≤Cε, proving (1). In particular extremely low-weight virtual high-dimensional blocks cannot masquerade as the giant; inactive k_j=0 components are counted in this estimate.

## 4. Arbitrary soft covariance as the input; rank and padded physical flux

Let Δ denote the left side in (2). The Hilbert triangle gives h_ν(Q_A)≤2h_ν(Q)+8||√Q−√Q_A||²_F, so ε≤CΔ. Trace-one roots give ||Q−Q_A||₁≤2||√Q−√Q_A||_F by factoring their difference as √Q(√Q−√Q_A)+(√Q−√Q_A)√Q_A. Suppose Δ≤N^(−1+η) for η small. We are below the subpower threshold, so the fixed giant component j has w≥1−Cε and original dimensions d=d_j, k=k_j. On the true (not virtual) matrix Hilbert space its S-image support P_j has rank d². Tr(P_j Q)≥w−o(1) and ||Q||op≤N^−γ imply d²≥(1−o(1))N^γ. Conversely,

    1/2−o(1) ≤ Tr(P_K Q_A) ≤ (w/d²) rank(P_K) + (1−w),

which gives d²≤3N^(2−γ). We thus obtain d²∈[N^(γ/2),N^(2−γ/2)] and k=D_*/d with D_*/N→1. Both d,k are ≥N^(2β) for a sufficiently small fixed β<γ/60. These bounds used neither preidentified block degrees nor an r-th covariance eigenvalue. No factor sizes are inferred merely from the abstract total dimension of A.

Compress each g' to the giant and its complementary virtual block via unitary diagonal polars; squared normalized difference is O((D−D_*)/D)=O(ε) for every g. Call its giant restriction g_*. For each giant factor unitary X⊗I_k, extend it by identities on the virtual leftover; (5) plus the polar change implies dist²₂,D_*(g_*(X⊗I_k)g_*^*,M_d⊗I_k)≤C(ε+h_g). The denominator D_* is comparable to D. Haar average on U(d) and the exact Schmidt purity/polar argument of the single-table proof put g_* within squared normalized C(ε+h_g) of an exact d×k product unitary. This proof allows all original factor multiplicities and does not assume actual labels preserve their central decomposition.

Work in the **one common ambient chart of dimension L=max(N,D)**. The actual labels there are g with L−N identity dimensions. For D≥N they equal g'; for D<N they are O(ε) squared from the block extension of g' by the complementary block of g₀. All model labels are, in that same fixed ambient chart, products on D_* plus arbitrary unitaries on L−D_*. Both L−N and L−D_* are O(Nε). For sufficiently small fixed 0<σ<β/20 and η<σ/3, the actual unpowered anchor and a 1−o(1) fraction of actual integer clocks m∈[N^β,2N^β] have squared normalized comparison error N^(−1+σ+o(1)), by Markov on their fixed mixture components and the above individual bounds. The padded true commutator is [A,B_m]⊕I_(L−N) through the whole true path: its index is *exactly* ±m. A nonzero normalized anchor trace remains on the D_*-block. The finite full-dimension phase/rank repair of the single-table proof §4, now charging the L−D_* arbitrary model remainder, gives integers n₁,n₂ with

    |±m−(k n₁+d n₂)|≤C(L−D_*+Lρ²),    |n₁|≤C dρ, |n₂|≤C kρ,
    ρ=N^(−1/2+σ/2+o(1)).

One can equivalently keep the additional harmless O(L−N) in the turn budget. This uses the named primitive native full-N flux inputs, not a new physical dynamics at L,D,D_*. Both n₁,n₂ must be nonzero since k,d≥N^(2β); at most O(dkρ²)=N^(σ+o(1)) such pairs occur; each fits N^(σ+o(1)) clocks. This contradicts the preceding positive fraction and proves (2).

**Physical reading.** In an extensive paired-rank failure, a normalized one-fibre marginal of a geometry-only soft covariance can be used if it meets the h(Q) tolerance: choose a coordinate of weight ≥1/2, compress, then normalize. The square-root coupling bound controls its h by the joint h (up to fixed factors); its operator cap survives and concentrating on any K implies concentration on the projected coordinate image of K, of no larger rank. This does not promote the coarse h=O(N^−.0003+o(1)) of a short restart to Heisenberg accuracy; that coarse tolerance *can* already rule out diffuse center weight at subpower scale via (1). A direct one-body use of (2) for the actual Heisenberg budget still requires a genuine sufficiently stationary covariance plus a good table with both matching covariance and small associative defect. Independent same-covariance Lie brackets, a Ward cap, or an exact Lie support do not by themselves establish this. In particular arbitrary unknown nearly multiplicatively closed subspaces without a table identification remain a separate problem; the theorem is not a cold BGS or full terminal signed-law solution.
