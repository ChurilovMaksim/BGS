# Native fixed-physical holonomy: fixed-dimensional one-copy invariant-subspace exclusion and bounded-Schmidt-rank collective gap

**Candidate for independent review.** This is an actual fixed-physical-strength structural extension of the phase-uniform projective product exclusion in `native-projective-anchor-and-product-tensor-gap.md`. The proof uses only deposited native inputs TRACE1296, TRACE1297, TRACE1426, TRACE1551, TRACE1613, and finite-dimensional matrix estimates. It makes no claim for arbitrary unbounded-rank near-charge clusters or the full Heisenberg/pinned BGS problem.

## 1. Statement and native inputs

Use literal coupling, N=41^n, ordinary one-copy Hilbert space K=End(C^N) with HS norm, Q=Ad U_0 and R_l=Ad W_l(0) the true zero-characteristic Floquet and integer-winding holonomies. Let C I/√N be its scalar line, K^0 its traceless orthogonal complement. Put l1=(7,0), l2=(0,1), e1=(1,0), e2=(0,1), B=((3,2),(4,3)), with exact native covariance Q R_l Q^-1=R_{Bl}. We use:

* TRACE1296/1297: any fixed finite word in these true unwrapped loops and inverses matches the loop of its sum label in operator norm up to O(N^-κ), κ>0 fixed for the finite collection. The identity e1=l1−3Bl2+9l2 makes the two original anchors plus Q sufficient to form the two integral basis loops. Thus every **fixed** integer winding is a bounded word, and no growing-winding product approximation is asserted.
* TRACE1551's one-copy phase-uniform unphased-anchor gap: on every traceless matrix Y and every |ζ|=1,

  ||Y|| ≤ C log N [||(Q−ζ)Y||+||(R_{l1}−I)Y||+||(R_{l2}−I)Y||].      (1)

* TRACE1613 equation (2), using TRACE1426 actual nonzero Fourier means: for both **basis** labels e1,e2,

  |Tr W_{e_i}(0)|/N ≥ b_*>0                                           (2)

  eventually. This is stronger than needing a nonzero trace only for original anchors l1,l2. It is an asymptotic fixed-strength constant, possibly extremely small. TRACE1613 also gives the HS matrix absolute-value two-sided dilation inequality used below.

For every fixed integer D≥1 there is c_D>0 such that, for every nonzero subspace S⊂K^0 of dimension ≤D, with P its orthogonal projection, and all sufficiently large N,

  **max_{U=Q,R_l1,R_l2} ||(I−P) U P|| ≥ c_D/(log N)^4.**               (3)

There is no assertion of a dimension-independent bound in D. As a corollary fix r≥2, D≥1. On K^{⊗r}, let Π_r be the Haar-invariant projector of the collective adjoint action. For each normalized X∈ker Π_r with Schmidt rank ≤D across every single-factor cut K_j | all other factors, and every |ζ|=1,

  **||(Q^{⊗r}−ζ)X||+Σ_i ||(R_li^{⊗r}−I)X|| ≥ c_{r,D}/(log N)^4.**    (4)

More generally it suffices that one one-factor reduced density have at most D rank and its weight on K^0 be at least a fixed positive w; the constant may depend on w,D. This truly permits some entanglement (unlike the previous product-only statement), but not arbitrary unbounded Schmidt rank. The product-only theorem has the stronger log^-1 rate in its own scope.

## 2. Passing from almost invariant finite subspaces to commuting approximate characters

Let dimension d∈[1,D], and define leakage η as the left side in (3). It suffices to treat η small. For a unitary U, the off-diagonal compression norms ||(I−P)UP|| and ||(I−P)U*P|| are equal: their squares are respectively norms of I−(PUP)^*(PUP) and I−(PUP)(PUP)^* on the d-dimensional S, whose eigenvalues coincide by singular values. Thus all three inverse factors have the same leakage bound. For fixed products, leakage is bounded by the sum of factor leakages (insert P and I−P after each factor), and compression of a product differs from product of compressions by at most the sum of those errors. Approximate fixed-word equalities add an O(N^-κ) error. Choose κ>0 once for all the finite words here, including B^{±j} l_i, |j|≤D. Set ε=η+N^-κ, and absorb fixed dimension and word constants into C_D. In particular original Q and basis R_e1,R_e2 and their inverses have leakage O_D(ε).

For any such unitary with leakage δ<1, its square compression T on S satisfies T*T≥(1−δ²)I. Replacing T by its ordinary unitary polar factor changes its op norm by ≤1−sqrt(1−δ²)≤δ². Thus the unitary compressions q,u,v of Q,R_e1,R_e2 satisfy

  ||[u,v]||≤C_D ε,
  ||q u q*−u³v⁴||+||q v q*−u²v³||≤C_D ε.                            (5)

Indeed the asserted products and covariance hold on true loops up to the fixed product errors, and all compression/product polar errors have just been bounded. The full physical maps on vectors in S differ from these unitary representative matrices by O_D(ε). The same holds for any fixed power or fixed word by telescoping on S. No assumption of exact invariance or commutativity on S is used.

Here is an elementary almost-commuting estimate with constants depending on d only. Diagonalize u, with unit circle eigenvalues α_i. Group their indices into connected components under chord distance ≤sqrt ε, of diameter ≤d sqrt ε and between-component separation >sqrt ε. Replace u by u' constant at one representative eigenvalue per component; ||u−u'||≤d sqrt ε. In any matrix coefficient crossing groups, the commutator identity gives |v_ij| |α_i−α_j|≤||[u,v]||, so |v_ij|≤C_D sqrt ε. Erase these off-block coefficients to obtain a block diagonal v_0 with ||v−v_0||≤C_D sqrt ε (finite dimensional matrix norm ≤d times maximal entry). For large N and small ε this is <1; v_0 invertible. Take its blockwise unitary polar v', with ||v−v'||≤C_D sqrt ε, by singular-value deviation ≤||v_0−v|| from one. The two exact commuting unitaries u',v' simultaneously diagonalize. From (5) fixed-product telescoping now gives

  ||q u' q*−u'^3 v'^4||+||q v' q*−u'^2 v'^3|| ≤ t,                 (6)

where t=C_D sqrt ε. We choose C_D sufficiently large and henceforth assume t small; fixed larger ε already proves (3). The joint spectral points z_i=(α'_i,β'_i) belong to the unit circle torus with maximum chord distance. The torus map

  F(z_1,z_2)=(z_1³z_2⁴,z_1²z_2³)

is an automorphism (det B=1); let f=F^-1, with both F and f Lipschitz in this metric by a fixed constant L. From (6), q-compression matrix entries in the joint basis obey

  dist(z_i,F(z_j)) |q_{ji}|≤t,  dist(f(z_i),z_j)|q_{ji}|≤Lt.         (7)

This follows by taking the ji coefficient of q u'−u'^3v'^4 q and of its second-coordinate equation. This direction of f, rather than F, follows from the actual written q-conjugation order; nothing below depends on reversing the entire finite orbit.

## 3. Finite cluster cycles and a phase-carrying periodic approximate vector

Let J=d(d−1)/2+1, and fix A_0>100(D+1)(L+1). Among the J disjoint intervals

  (A_0^j sqrt t, A_0^{j+1} sqrt t],  j=0,…,J−1,

one contains none of the at most d(d−1)/2 pairwise distances. Choose u0=A_0^j sqrt t for that interval. Group points into connected components by pairwise distance ≤u0. Each component has diameter ≤D u0, with any distinct components separated by >A_0 u0 because no pair distance lies in (u0,A_0 u0]. The constants depend only on D,L; in particular u0=O_D(sqrt t).

For each input index i choose an output index j with |q_{ji}|≥1/√d (column norm 1). By (7), dist(f(z_i),z_j)≤L√d t. If i,i' are in the same component, their chosen j,j' have distance ≤LD u0+2L√d t<A_0 u0 for sufficiently small t, so the two output indices belong to the same component. This defines a map on input components. Conversely choose for each output j a row entry i with |q_{ji}|≥1/√d, and use the first bound of (7) to show that all output indices in one component lead to the same input component: its estimate is LD u0+2√d t. The two maps are inverse, because any selected significant coefficient satisfies *both* inequalities, and any two significant entries in one row or column give outputs or inputs in the same component by the same separation. Thus q defines a permutation π of components at this approximate significant-entry level.

For any coefficient q_{ji} whose output component is not π of the input component, choose a significant output j0 for i. Then dist(z_j,z_j0)>A_0 u0 and dist(f(z_i),z_j0)≤L√d t. Hence dist(z_j,f(z_i))≥A_0 u0/2 eventually. Equation (7) bounds |q_{ji}|≤C_D t/u0. Erase every such wrong-component coefficient. The resulting block-permutation matrix q_0 satisfies ||q−q_0||≤C_D t/u0=O_D(sqrt t). In particular q_0 is invertible when t small. Since it maps each component only into its permuted component, and the block permutation is bijective, each block must be square and invertible. The blockwise polar q' of q_0 is an exact unitary mapping each component onto its permuted component, with ||q−q'||≤C_D sqrt t by singular-value bound.

Choose any component and let k≤d be the length of its cycle. The return q'^k is exact unitary on that component, hence has a unit eigenvector A∈S in the component with eigenphase ζ. All points in this component lie within D u0 of a representative (a,b), so u',v' act on A within D u0 of these respective scalar phases. Transport the estimates back to the full physical Q,R_e1,R_e2, using the leakage polar bounds and telescoping k≤D fixed powers on S. Since t=O_D(sqrt ε), we obtain

  ||(Q^k−ζ) A||+||(R_e1−a) A||+||(R_e2−b) A|| ≤ C_D ε^{1/4}=:δ.  (8)

The matrix A has ordinary HS norm one and is traceless because S⊂K^0. This construction needs neither a common eigenvector of all three compressions nor an exact finite-dimensional invariant subspace.

## 4. Eliminate periodic character vectors quantitatively

For each fixed D, we show that a unit traceless A satisfying (8), for any k∈[1,D], phases ζ,a,b, has δ+N^-κ≥c_D/logN. The assertions for (3) then follow by substituting (8) and absorbing N^-κ. Let δ0=δ+N^-κ. Write the character χ(l)=a^{l_1}b^{l_2} for integer l. By product telescoping on A, true fixed-loop multiplication and inverse comparison give

  ||(R_l−χ(l)) A||≤C_D δ0                                         (9)

for each fixed l needed here: e1,e2, B^k e_i, and B^{-j} l_i, 0≤j≤D. Their number and winding sizes are bounded only in terms of D; choose the native inverse-power exponent κ accordingly.

We record explicitly the elementary fixed-power root averaging which uses **only** the existing one-copy gap (1). Suppose Y is traceless with ||(Q^k−γ)Y||≤u and ||(R_{B^{-j} l_i}−I)Y||≤u for i=1,2 and 0≤j<k. For each λ satisfying λ^k=γ define

  Y_λ=k^-1 Σ_{j=0}^{k−1} λ^-j Q^j Y .

Then Σ_λ Y_λ=Y exactly by k-root orthogonality. Moreover

  (Q−λ)Y_λ=k^-1 λ^{1−k}(Q^k−λ^k)Y,

and each original anchor defect of Y_λ is ≤u by exact covariance R_l Q^j=Q^j R_{B^-j l}. Apply (1) on every Y_λ and sum, giving

  ||Y||≤C_D log N · u.                                            (10)

All vectors Y_λ are still traceless; Q^k need not satisfy a separate new spectral gap. This proof works for arbitrary γ unit circle, not only γ=1.

Consider the two ordinary HS unit positive moduli M_+=|A| and M_-=|A*|. Unitary conjugation covariance and scalar phase independence of absolute value, plus TRACE1613's selfadjoint dilation inequality, imply from (8),(9) that their Q^k unphased defect and all R_{B^-j l_i} unphased defects are ≤C_D δ0. Project off the scalar line, commuting with all the operators, and use (10) at γ=1. Positive scalar Pythagoras and Schatten Hölder as in the prior projective-anchor theorem yield

  ||M_+−I/√N||₂+||M_-−I/√N||₂≤C_D logN δ0,
  ||A*A−I/N||_1+||AA*−I/N||_1≤C_D logN δ0 .                       (11)

For W=W_{e_i}(0), α=a or b, exact cyclic identity

  Tr(WAA*)−αTr(WA*A)=Tr((WA−αAW)A*)

has magnitude ≤||(R_ei−α)A||₂≤δ. Replace the two positive factors on the left by I/N via (11). The trace means (2) give

  |1−a|+|1−b|≤C_D logN δ0.                                       (12)

So for δ0≤c_D/logN with c_D sufficiently small (the larger case already gives our claimed bound), both phases are in any required fixed small neighborhood of 1.

The periodic phase relation now removes the extra logarithmic loss that a mere use of (12) would cause. Exact covariance by Q^k and its approximate scalar action on A imply ||(R_{B^k e_i}−α_i)A||≤3δ, with α_1=a, α_2=b, by the same three-term phase transport as in the projective-anchor proof. Compare (9) at B^k e_i to get

  |χ((B^k−I)e_i)−1|≤C_D δ0, i=1,2.                               (13)

Write a=e^{iθ_1}, b=e^{iθ_2} with θ_i in small principal-angle neighborhoods. Choose c_D even smaller in (12), uniformly k≤D, so both real linear forms θ·(B^k−I)e_i have absolute value <π. Then |exp(ix)−1|≥(2/π)|x| for |x|≤π. The matrices B^k−I are invertible over R (hyperbolic expanding and contracting eigenvalues, neither equals 1 at positive k). The finitely many inverse norms for k≤D are bounded. Hence (13) gives |θ_1|+|θ_2|≤C_D δ0, i.e. the improved phase estimate |a−1|+|b−1|≤C_D δ0. In particular (9) gives unphased anchor defects ≤C_D δ0 for all B^{-j} l_i, j<k, because these are fixed labels. Apply (10) now to A itself, γ=ζ, and its Q^k defect (8). This gives 1=||A||≤C_D logN δ0, contradicting choice of sufficiently small c_D. Thus every vector (8) satisfies δ0≥c_D/logN.

Combined with δ0≤C_D(η+N^-κ)^{1/4}+N^-κ, this gives η+N^-κ≥c'_D(logN)^-4, and absorption of N^-κ proves (3). The exponent 4 comes from two independent square-root finite-dimensional approximation steps, and no sharpness asserted. All constants are fixed for D and actual literal strength. In particular this argument gives a quantitative result, not a compactness argument with unspecified convergence rates.

## 5. Bounded-rank entangled collective tensors

Fix r,D and normalized collective X∈K^{⊗r}. Let e be the sum of three defects in (4). For each factor j let ρ_j be its reduced density matrix of trace one on K. For a tested one-copy unitary U=Q,R_l1,R_l2 and its respective collective target phase ξ, the pure-state trace-distance inequality

  || |U^{⊗r}X><U^{⊗r}X|−|X><X| ||_1 ≤2||(U^{⊗r}−ξ)X||

follows by two rank-one telescoping terms and unit-vector trace norm; global ξ disappears exactly. Partial trace is trace-norm contractive on these Hermitian differences. Therefore ||Uρ_jU*−ρ_j||_1≤2e. The traceless projection P_tr on K commutes with every U. For σ=P_tr ρ_j P_tr, now positive on K^0, compression trace-norm contraction gives ||[U,σ]||≤||UσU*−σ||_1≤2e. Its rank is at most that of ρ_j and weight w=Tr σ is the squared traceless one-leg weight.

Assume one such rank≤D and w≥w_0>0. List decreasing eigenvalues λ_1,…,λ_D≥0, padding zeros, and λ_{D+1}=0. We have λ_1≥w_0/D. Some successive gap λ_s−λ_{s+1}≥w_0/D². Let P project to the span of top s eigenvectors; this nonzero rank s≤D subspace of K^0 is separated from its complement in σ spectrum by g≥w_0/D². For each top eigenvector v_i with eigenvalue λ_i, use

  (σ−λ_i I)(I−P) U v_i=(I−P)[σ,U]v_i .

On complement σ−λ_i I invertible with inverse norm≤1/g. Thus ||(I−P)Uv_i||≤2e/g; summing squared over an orthonormal top basis bounds the operator leakage ||(I−P)UP||≤2√D e/g with no outside-dimension loss. The one-copy estimate (3) gives (e\ge c_{D,w_0}(\log N)^{-4}).

Finally if X∈ker Π_r, the scalar tensor line C(I/√N)^⊗r is contained in the Haar invariant space; hence X has zero projection onto this scalar tensor line. The commuting one-leg scalar projectors S_j satisfy I−∏_j S_j≤Σ_j(I−S_j) as a positive operator (diagonal commuting projections). Taking expectations gives Σ_j Tr(P_tr ρ_j)≥1. Some j has w≥1/r. If each one-factor Schmidt rank is ≤D, each ρ_j has rank≤D. Use the preceding argument with w_0=1/r to obtain (4).

This proof excludes any bounded-Schmidt-rank entangled candidate for collective defects below the fixed inverse-log scale specified. It neither controls arbitrary entangled near-charge clusters (which may have Schmidt ranks growing with N) nor gives the broad monitored sector, literal pinned spectral statistics, or BGS universality. All inherited fixed-loop estimates and trace means are genuine fixed-physical native ones. No external Haar randomization or conditional moment assumption appears. A finite test/Lean guard can verify the exact finite-dimensional phase, root averaging, spectral separation and rank arithmetic; it does not replace the analytic native inputs.
