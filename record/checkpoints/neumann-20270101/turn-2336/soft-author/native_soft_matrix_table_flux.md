# A Heisenberg-scale obstruction to soft matrix multiplication tables on the true physical winding fibres

**Theorem.** Fix 0<γ<1. Use the actual literal N=41ⁿ, common physical base, one-fibre true winding tests and normalized tr_N Hilbert space. For some base-independent fixed mixture ν of true tests and η=η(γ)>0, uniformly for **every** unital complex-linear adjoint-preserving Hilbert-space isometry S:M_d→M_N with N^γ≤d²−1≤N^(2−γ), let

    μ(S)=E_(U,V Haar independent in U(d)) ||S(UV)−S(U)S(V)||²₂,N,
    z_g(S)=Tr[(I−P) Ad_g P Ad_g*]/d²,      P=orthogonal projection onto S(M_d).

At every genuine base and all sufficiently large n,

    μ(S) + E_{g~ν} z_g(S) ≥ N^(−1+η).                              (1)

The normalized Hilbert isometry assumption means tr_N S(X)*S(Y)=tr_d X*Y. It does *not* assume S positive, completely positive, approximately operator-norm multiplicative, or taking unitaries to unitaries. No prior exact physical matrix algebra, no divisibility of N by d, and **no upper bound on the physical operator second moment** are assumed. The chart may be chosen after seeing all the geometry. Haar inputs are auxiliary exact quadrature on the virtual matrix table, not a randomization of either actual winding fibre. In particular (1) is an unconditional obstruction to a genuinely *soft* class of candidate tangent spaces, not just normalizer escape for exact models. The genuine physical gates are only of bounded/logarithmic word length and polynomial label height. A positive fixed-mass tested marginal in the actual coupled pair can use this theorem without making the two fibres independent.

## 1. Whitening by actual adjoint expansion, at squared-error cost

Write K=E_U S(U)S(U)*=E S(U)*S(U) (Haar adjoint symmetry and S preserving adjoints), so tr_N K=1. Put h=||√K−I||²₂,N. In any complex orthonormal Hermitian basis B_i of M_d, K=d^−2 Σ_i S(B_i)S(B_i)*, by Haar matrix covariance I/d². For each physical g compress Ad_g to S(M_d) via S*Ad_g S. Its singular values s_i≤1 have mean deficit 1−s_i² equal to z_g. A polar-unitary extension O_g on this domain gives

    (1/d²)Σ_i ||g S(B_i)g*−S(O_g B_i)||²₂,N ≤ 2z_g.

The positive row-matrix variances of the two systems above are gKg* and K, since O_g is unitary as a map on the complex matrix space. For arbitrary rectangular row operators A,B, ||√(AA*)−√(BB*)||²_F≤2||A−B||²_F: use self-adjoint dilations and that scalar absolute value is 1-Lipschitz in Hilbert–Schmidt norm via the two orthonormal spectral resolutions. Applying this to the rows divided by d gives ||g√K g*−√K||²₂,N≤4z_g. The maintained true one-copy adjoint gap q<1 (all_base_design.md SHA256 8218c52235811d45a98bdce12dd9e6c33b7fd6f2803f9511824b055b3fd4afd1) for the corresponding positive-mass component gives

    h=2(1−tr_N √K) ≤ 2[1−(tr_N √K)²] ≤ C E_ν z_g.                   (2)

The fixed trace-one positive matrix K need not be invertible. No inverse of K is used.

## 2. A flexible finite-dimensional dilation and a bounded inverse on the good singular part

Here is a general finite matrix-table stability statement, independent of physical shape: with μ as above and h arbitrary, there exist an integer k≥0, a space H_D=C^d⊗C^k of dimension D=dk, a maximal-rank partial isometry W:C^N→H_D, and F(X)=W* (X⊗I_k) W such that

    |D−N|/N ≤ C(μ+h),       E_U ||S(U)−F(U)||²₂,N ≤ C(μ+h).          (3)

When applying this result μ+h is small so k≥1 and D/N→1; for larger error the estimates still allow Q=0. F(U) is a contraction for each unitary U, rather than a replacement claimed unitary on all N. In particular D can exceed N.

In L²(U(d);C^N) set Tξ(x)=S(x)*ξ. Its range lies in the finite span of the matrix coefficient functions conjugate(x_ij) times physical coordinate vectors. The left translations π(U)f(x)=f(U⁻¹x) act on this finite space as the *defining* representation tensored with a multiplicity space: on the orthogonal coefficients, conjugate(x_ij) maps to Σ_l U_li conjugate(x_lj). Write ||·||_{F/N}²=Tr(·*·)/N for rectangular maps with either orientation; no dimension D replaced the physical N in this definition. Then T*T=K and

    E_U ||π(U)T−T S(U)||²_{F/N}=μ,

by applying the independent Haar multiplication error to U⁻¹,x and taking adjoints. Let T=J√K with J:C^N→this finite coefficient space an isometric polar extension (ambient dimension d²N≥N even when K has kernel). One has ||T−J||²_{F/N}=h. Set P₀=JJ*. Since (I−P₀)T=0, we get

    E_U ||(I−P₀)π(U)J||²_{F/N} ≤ 2(μ+h).                          (4)

Directly replacing T by J inside the product T S(U) would cost a fourth moment; that replacement is neither assumed nor needed here.

Let E₀ be Haar conjugation onto the commutant of π. With A=E₀P₀, Tr A=N and 0≤A≤1, Tr(A−A²)/N equals the left side of (4). The invariant spectral projection Q=1_[1/2,1](A) obeys

    α=||P₀−Q||²_{F/N}=Tr(A+Q−2AQ)/N ≤ 2Tr(A−A²)/N≤4(μ+h).

In particular |rank Q−N|/N≤α. The exact action on ran Q is X↦ρ(X)=X⊗I_k in a fixed unitary chart, so D=dk, with no arithmetic assumption. The polar extension of QJ to a maximum-rank partial isometry W:C^N→ran Q (view it also as a map into the coefficient space) has ||J−W||²_{F/N}≤2α: subtracting QJ first pays Tr[(I−Q)P₀]/N, and the polar correction in ran Q pays Σ(1−s_i)²/N≤Σ(1−s_i²)/N on min(N,D) singular values, bounded by the same trace. W*W=I when D≥N, while WW*=I_D when D≤N.

For the comparison in (3) avoid an unbounded whitening inverse or poorly controlled products. Set L=[max(√K,I/2)]⁻¹ J*. Then ||L||op≤2 and ||L−J*||²_{F/N}≤4h by scalar functional calculus. LT has eigenvalues min(1,2√λ) at K-eigenvalue λ. Therefore

    E_U ||(I−LT) S(U)||²₂,N = tr_N[(I−LT)² K] ≤ h.

Indeed LT differs from I only where λ<1/4 and there λ≤(1−√λ)². Insert, in order, LT S(U), Lπ(U)T, Lπ(U)J, J*π(U)J. The four averaged squared costs are bounded by h,4μ,4h,4h. For the last one J is an isometry and π(U) unitary, so no weight K appears. Thus E||S(U)−J*π(U)J||²≤C(μ+h). Both J,W are contractions, so replacing J by W on the two sides costs at most 4||J−W||²_{F/N}; W*π(U)W=F(U). This proves (3). Also

    E_U ||ρ(U)−W S(U) W*||²_{F/N} ≤ C(μ+h).                        (5)

To see this, compare first W S(U) W* with WW*ρ(U)WW*, using (3). The remaining projection loss is bounded by 4(D−N)_+/N since ρ(U) has physical operator norm one. The same estimate (5) holds with any C=O(U) for a Hilbert-space linear contraction O on M_d, in place of U on both sides: the difference is a *linear map*, and the covariance of O(U) is bounded by I/d² in positive order. This does not claim each individual contracted input has bounded operator norm.

## 3. Transferring the true physical tests without changing their index

Write δ=μ+E_ν z_g, b=|D−N|. The previous section gives b/N≤Cδ and averaged table errors ≤Cδ. For D≥N let g₀=g and let g'=WgW*+(I_D−WW*) on the virtual space: this is literally the same physical g with an identity padding after a fixed common chart. For D<N, let g₀ be a block unitary for the decomposition im(W*) and ker W, obtained by taking a unitary polar on each diagonal block of g. The discarded off-diagonal blocks have squared Frobenius sum at most 2b; a closest block polar is within twice this discarded norm of g by the full unitary minimization. Therefore ||g₀−g||²₂,N≤8b/N. Set g'=Wg₀W* on D. In either case g'W=Wg₀, and

    E_U ||g₀ S(U)g₀*−g S(U)g*||²₂,N ≤ Cδ.                         (6)

For the nontrivial case D<N, compare both terms through the same F(U). Its averaged difference from S(U) is O(δ) squared, and each F(U) is a contraction, permitting the O(b/N) unitary replacement even if S(U) has arbitrarily large operator norm.

For a fixed physical g put C=O_g(U)=S* Ad_g S(U) using the actual Hilbert *compression*, not its polar; this linear map is a contraction. Then E||gS(U)g*−S(C)||²₂,N=z_g. In the fixed virtual chart use the following chain:
g'ρ(U)g'* is close to W g₀ S(U)g₀* W* by (5); next to W g S(U)g* W* by (6); next to W S(C)W* by the projection estimate; finally to ρ(C) by the contracted form of (5). As ρ(C) belongs to the exact full first factor,

    f_g=E_U dist²₂,D(g'ρ(U)g'*, M_d⊗I_k) ≤ C(δ+z_g)                (7)

whenever D/N→1. For a physical unitary on C^d⊗C^k, f_g=1−Σ s_i⁴ with s_i its normalized operator Schmidt coefficients: project g'(U⊗I)g'* by the partial trace, yielding Σs_i² A_i U A_i*, then use Haar conjugation orthogonality of the local basis A_i. The nearest one-term Schmidt tensor has squared error 1−s₁²≤f_g; product polar decomposition gives a product *unitary* at squared normalized distance ≤4 f_g. This calculation holds for arbitrary d,k; no operator-norm conversion on an N-dimensional space is required.

Consequently, when D≥N the **actual g padded by the identity** is close to a product U_d⊗U_k on D at squared normalized error C(δ+z_g). When D<N the **original g** is close at the same squared error to a product on the common D-block plus an arbitrary unitary on b original dimensions. All virtual charts and W are common to the entire law, not selected anew for each physical label. Only closest product representatives may vary with g.

## 4. Balanced amplified flux in a virtual dimension on either side of N

For completeness the true physical obstruction is stated explicitly on both sides. Use the actual anchor A=H_(e₂) and clock B_m=H_(me₁), m uniform integers in [N^β,2N^β], in the fixed mixture with the one-copy law. Choose β<min(γ/20,.01), 0<σ<β/20, and 0<η<σ/3. If δ≤N^(−1+η), then b=O(N^η). By (7) the common anchor and all but an O(N^(η−σ)) fraction of clocks satisfy squared error at most a fixed constant times N^(−1+σ). We recall why this cannot happen, rather than silently applying a theorem at a nonexistent physical dimension D.

Use the original actual finite full-N hypotheses in the Dirac amplified flux proof SHA256 1ba5e9b4839daf81fede69b73d8655ff3d50a6ea40ec26ed7f2a539ab09c2ede §§1–3, peer receipt fadec03c449e662b671ae9b7314d05a97fa65591523938ecb8c65cecfb050171: the actual anchor has |tr_N A|≥a₀>0, the true group commutator [A,B_m] has unwrapped index t_m=±m and is op-O(m N^(−1+.0001)) close to I along its literal homotopy. The tracial rank-repair comparison between products of two unitaries uses only the ambient matrix dimension, squared normalized approximation error and the actual cut-free commutator path; it is not a dynamical theorem at D. For D<N the original proof applies on N with a b-dimensional arbitrary model remainder, so costs O(b) additional turns. For D>N apply exactly the same finite rank-repair comparison on D to A⊕I_b, B_m⊕I_b and their approximants in the one fixed W chart. The commutator is [A,B_m]⊕I_b throughout the actual path, hence its index is *still exactly* t_m, not mD/N and not the index of a new winding problem. Its op distance to identity is unchanged; the padded anchor retains |tr_D(A⊕I_b)|≥a₀/2 by b=o(N). Both normalized tracial errors have the same order since D/N→1.

Specifically, with ρ_N=N^(−1/2+σ/2+o(1)), the number of singular directions removed in repair is O((N+b)ρ_N²). Common small-op cutoff homotopy and rank interlacing of commutator phases cost O((N+b)ρ_N²) turns, as in the pinned finite comparison. The model product anchor has trace bounded below on both factors, since its product trace is bounded below (the exceptional or padding dimension costs o(1)). For the two factor commutators C₁,C₂, ||C₁⊗C₂−I||₂≤Cρ_N, so each normalized factor trace has modulus 1−O(ρ_N²); the exact nonzero anchor trace and C_j⁻¹ A_j=B_j A_j B_j* force its trace phase to lie O(ρ_N) from 1. Consequently ||C_j−I||₂≤Cρ_N. Each determinant is 1, so the two principal angle sums in turns are integers k₁,k₂ with |k₁|≤C dρ_N, |k₂|≤C kρ_N. At most O(Dρ_N²) angle pairs are outside the no-wrap region (at least one modulus >π/3). Thus, on either side of N,

    |±m−(k k₁+d k₂)| ≤ C(b+(N+b)ρ_N²) ≤ N^(σ+o(1)).                 (8)

Here d and k=D/d are both ≥N^(2β) since d²−1 is in the stated intermediate window. They are the same fixed integers for all successful clocks. If either integer k_j vanishes, a nonzero other would give at least N^(2β), and both zero would miss m≥N^β. Hence both are nonzero. There are at most C d k ρ_N²≤N^(σ+o(1)) nonzero integer pairs (floor of each bound, with no +1 for a zero integer). Each pair covers at most N^(σ+o(1)) values of m in (8). Thus at most N^(2σ+o(1)) successful clocks exist out of Θ(N^β), contradicting the preceding positive fraction. This proves (1).

In particular the Grassmann distance to an *exact* matrix algebra cannot be assumed as an input to (1): the theorem constructs a dimension-flexible virtual copy from an uncertified table, including cases with D>N for which no comparable algebra in the original N exists. Equivalently, on any real Hermitian traceless (d²−1)-plane V, adjoining I and choosing the best real-linear isometry from Herm₀(d) into V gives the same lower bound for its optimal matrix-table defect plus its actual Grassmann motion (the dimension normalization differs by (d²−1)/d²). This defect can be evaluated from the full two-input trace product tensor: it includes both the Lie and the Jordan multiplication errors into physical matrices. Arbitrary soft Lie closure, independent bracket variance and tiny Ward leakage alone do not presently furnish this table or its Jordan defect. Thus (1) is an obstruction at the genuinely soft multiplicative level, not proof of the complete mixed four-leg rank cap, signed terminal covariance, native Half or cold BGS. The finite controls check the exact projection/rounding mechanisms and both dimensional signs, not these large-N conclusions. The dilation route is related to compact group stability ideas of Gowers–Hatami (https://arxiv.org/abs/1510.04085); the unital linear tables, true winding tests and two-sided physical flux comparison here are distinguished.
