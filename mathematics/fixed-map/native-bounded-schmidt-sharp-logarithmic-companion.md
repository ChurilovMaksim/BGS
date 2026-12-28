# Sharp logarithmic native finite-dimensional subspace and bounded-Schmidt-rank gap by quadratic compression error

**Companion to BGS-TRACE-1813.** Sharp fixed-dimensional subspace leakage c_D/log N by truly quadratic internal square-compression word defects O(eta²+N^-kappa), polar correction, exact periodic character cycles, and both moduli plus trace test. For fixed r,D, actual Haar-complement vector all single-factor Schmidt ranks≤D (or one such factor with fixed positive traceless weight), actual common joint residual≥c_{r,D}/log N. Optimal order of uniform lower over dimension at most D because rank one competitor TRACE1551. This supersedes log^-4 and log^-2 bounds without changing their proofs; no growing-rank inference.

**Stronger companion; earlier candidates preserved unchanged.** Use the actual literal fixed physical tau, true one-copy Q,R_l, scalar line and fixed native inputs TRACE1296, TRACE1297, TRACE1426, TRACE1551, TRACE1613 (historical locator `native-bounded-schmidt-holonomy-gap.md`, SHA fdb15b3a3cb1d3b86c76ecebda53619a19f55eb7b2d77093f2810e1dfa02c3ac, is absent from the current source tree; the scalar-density step is proved directly in §4 below). We use the exact finite torsion-cycle stabilization of `native-bounded-schmidt-collective-joint-gap.md`, SHA a50e2a310ef3ca7af417a3e3743676887d4c5ee77efd6f9041c6a7b22e208cc6, §§1–2 and the fixed periodic modulus argument of its companion `native-bounded-schmidt-periodic-cycle-companion.md`, SHA 3fcea6cb6c43936e465b21cd687cc5e10e006938b5cfb8342009564a192b9aeb. The new decisive principle is that near-invariant *square compression* has multiplicativity error quadratic in the leakage, even though its actual matrix embedding error is linear. Applying the previously derived square-root finite torsion stabilization to these **quadratic errors** recovers the optimal native logarithmic scale with no additional logarithmic loss. We include the full matrix proof to make the improved error interface self-contained.

## 1. Statement

For each fixed D≥1 there exists c_D>0 such that every nonzero subspace S of the actual one-copy traceless HS space K^0 of dimension≤D has, with P its orthogonal projection,

  **max_{U=Q,R_l1,R_l2} ||(I−P) U P|| ≥ c_D/logN**                   (1)

for all sufficiently large N=41^n. Fixed anchors l1=(7,0),l2=(0,1). This improves the earlier log^-4 fixed-subspace argument. The order is optimal as a uniform lower bound over subspaces of dimension≤D, because D≥1 includes the one-dimensional vectors constructed in TRACE1551 with unphased joint vector defects O(1/logN); leakage is no greater than their vector defect.

For fixed r≥2,D≥1 and normalized X∈K^{⊗r} orthogonal to Haar invariants, if every single-factor cut has Schmidt rank ≤D, then, uniformly every unit ζ,

  **||(Q^{⊗r}−ζ)X||+Σ_i ||(R_li^{⊗r}−I)X||≥c_{r,D}/logN.**         (2)

In fact it suffices to have a single factor with reduced density rank≤D and its traceless weight ≥w_0>0, whether or not X is Haar complementary. Constants may depend on fixed D,w_0,r and actual fixed strength, no growing-rank estimate. Product states are only one special case. We do not infer bounded Schmidt rank of actual near-charge clusters or broad monitored states, and no full higher-degree pin/BGS theorem.

## 2. Quadratic compressed homomorphism errors

Let dimension d∈[1,D], isometric inclusion J:S→K^0, P=JJ*, and η the left side in (1). For a unitary U, define forward leakage a_U=||(I−P)UJ|| and backward leakage b_U=||(I−P)U*J||. Since T_U=J*UJ is a square d×d compression, singular values of T_U*T_U and T_U T_U* coincide, so a_U=b_U exactly (squared norms are norms of I−T_U*T_U and I−T_U T_U* respectively). For any two physical unitaries U,V,

  T_{UV}−T_U T_V=J*U(I−P)VJ,
  ||T_{UV}−T_U T_V||≤b_U a_V=a_U a_V.                              (3)

By inserting P before VJ, a_{UV}≤a_U+a_V. Thus for any fixed length m and unitary factors each having leakage≤η_0, the product has leakage≤mη_0 and its compressed product error obeys

  ||T_{U_1…U_m}−T_{U_1}⋯T_{U_m}||≤[m(m−1)/2]η_0².                 (4)

To see (4), induct on m and apply (3) for U_1…U_{m−1} against U_m, with leakage no greater than (m−1)η_0, then operator norm of the last compression≤1. This is quadratic, unlike the physical inclusion error. Every unitary inverse has the same leakage, as established above.

The square compression T_U has singular values in [sqrt(1−a_U²),1], so its unitary polar \(\widetilde U\) (when a_U<1) satisfies

  ||T_U−\widetilde U||≤1−sqrt(1−a_U²)≤a_U²,
  ||UJ−J\widetilde U||≤a_U+a_U².                                  (5)

The polar of T_U* is \(\widetilde U^*\); this follows from uniqueness of the polar unitary for invertible square matrices. Thus for any fixed word, replacing factor compressions by their unitary polars changes the product by ≤mη_0², in addition to the compression error (4). No equality of physical subspace and approximate invariance is assumed.

Use the exact indexed covariance Q R_l Q^-1=R_{Bl}, B=((3,2),(4,3)), and fixed-loop multiplication/inverse comparisons of TRACE1296/1297. Since e1=l1−3Bl2+9l2, e2=l2, the basis physical R_{e1},R_{e2} approximate fixed words in Q^{±1},R_l1^{±1},R_l2^{±1} up to C N^-κ. Accordingly their forward/backward leakages are ≤C(η+N^-κ). Choose a common κ>0 for all finitely many words and windings required here, including powers under |j|≤D. Define q,u,v as the unitary polars of the *actual* compressions of Q,R_e1,R_e2. By (5) their physical intertwining errors are O(η+N^-κ). But by (3)–(5) the following compressed **internal** relations have errors O(η²+N^-κ):

  ||uv−vu||≤ε,
  ||q u q*−u³v⁴||≤ε,
  ||q v q*−u²v³||≤ε,        ε=C_D(η²+N^-κ).                       (6)

Indeed compare the true fixed products of R_e1,R_e2, which commute up to O(N^-κ), and Q R_ei Q*=R_{Be_i}≈R_e1^{(Be_i)_1}R_e2^{(Be_i)_2} in full op norm up to O(N^-κ). Compressing these native operator errors costs no increase. Each side is a fixed product of physical unitaries of leakage O(η+N^-κ), so (4) and all polar corrections cost O((η+N^-κ)^2), contained in ε. Importantly, do **not** substitute the merely linear physical intertwining error when comparing internal relations. The improved argument uses exact actual product covariance before compression.

## 3. Exact torsion stabilization from the internal error

If ε exceeds a fixed small constant the claimed bound is trivial for large N, so consider ε small. Diagonalize u on S and join eigenvalues within √ε. Each connected cluster diameter≤D√ε, separation between clusters >√ε. Replace u by u' constant on each group; it changes by ≤D√ε. Since ||[u,v]||≤ε, each entry of v across different clusters has modulus≤√ε by writing the commutator in the u eigenbasis. Erase those off-cluster entries (norm error≤d√ε) and take blockwise unitary polar; the resulting v' commutes exactly with u' and changes from v by ≤2D√ε for small ε. In a joint eigenbasis, write the phases z_j=(a_j,b_j)∈T² (circle-unit form). From (6) fixed-degree product telescoping shows

  ||q u'−u'^3v'^4 q||+||q v'−u'^2 v'^3 q||≤C_D√ε.                (7)

Let F(a,b)=(a³b⁴,a²b³), f=F^-1. In additive torus coordinates F acts by B^T, f by L=B^{-T}. Both are fixed automorphisms. For each coefficient q_{ji}, (7) bounds dist(z_i,F(z_j)) |q_{ji}|≤C_D√ε. Since |det q|=1, at least one summand in the determinant has product modulus≥1/d!. All factors in that summand have individual modulus≥1/d!, since all are≤1. Its permutation σ satisfies

  dist(z_{σ(i)},f(z_i))≤C_D√ε.                                   (8)

Here or below use chord or ordinary torus angular distance, which are uniformly equivalent; fixed d! and Lipschitz constants absorbed in C_D. Now on a permutation cycle of length k≤D, (8) iterated boundedly gives dist((L^k−I)x_i,0)≤C_D√ε in additive torus coordinates. For a real lift x_i choose an integer vector m nearest to (L^k−I)x_i. The inverse real matrix (L^k−I)^-1 exists since the actual linear map is hyperbolic, and has bounded norm for the finitely many k≤D. Put y_i=(L^k−I)^-1 m (mod Z²); then L^k y_i=y_i, and dist(y_i,x_i)≤C_D√ε. Along the cycle define y_{σ^j(i)}=L^j y_i. By bounded iteration (8), every assigned point stays within C_D√ε of its original. The assignments are exact across the cycle, including the wrap. All belong to the finite union E_D=⋃_{k=1}^D Fix(L^k), a finite L-invariant torus subset (each L^k−I invertible integer). Distinct members have fixed positive chord separation and nonzero members fixed positive distance from zero, constants may depend severely on D.

Replace u',v' by diagonal basis character matrices U_y,V_y of these exact y_i. They change by ≤C_D√ε, so (7) still holds with that bound. If a matrix coefficient q_{ji} does not satisfy y_j=L y_i, one of the two differences in (7) on exact characters is separated from zero by a fixed positive quantity (because F permutes E_D). Thus the modulus of that coefficient≤C_D√ε. Delete all such coefficients, retaining a block matrix mapping each character subspace S_y to S_{Ly}. Dimensions are equal on each cycle by permutation σ, or invertibility of the resulting small op-norm perturbation of q. Each block is square and invertible for sufficiently small ε; polar-normalize to obtain exact unitary q' mapping S_y onto S_{Ly}, with ||q−q'||≤C_D√ε. Together with (5),(6), the **physical** intertwiners are consequently

  ||QJ−Jq'||+||R_e1 J−J U_y||+||R_e2 J−J V_y||
                                   ≤ C_D(η+N^-κ/2)=:δ.            (9)

This is linear in η, not √η, due to the quadratic error at §2. Exact character cycles in finite approximate stabilizations need no growing winding or time.

## 4. Gap from exact finite character cycles

Select any nonempty S_y and a unit eigenvector v∈S_y of q'^k restricted to it, where k≤D is the period of y (possibly k=1); let its unit eigenphase be ζ. Put F_j=J q'^j v. They are unit, traceless, F_{j+k}=ζ F_j exactly, and by (9) their one-step physical Q error and phased R_ei errors are ≤δ. This holds uniformly all j because (9) is an actual operator bound on the same J, and q' cycles exactly. Using fixed words, for original anchors l1,l2 the phased residuals are ≤C_D(δ+N^-κ) with phases e(l·L^j y).

If y=0, q' preserves S_0, k=1, so F_0 has Floquet unit-phase error and both original unphased anchor errors ≤C_D(δ+N^-κ). TRACE1551 immediately gives δ+N^-κ≥c_D/logN.

If y≠0, both sequences of positive moduli M_j=|F_j|, M'_j=|F_j*| are **exactly k-periodic** (scalar ζ disappears) and HS norm one. The TRACE1613 selfadjoint dilation inequality and unitary covariance imply

  ||Q M_j−M_{j+1}||+||Q M'_j−M'_{j+1}||≤C_D δ,
  ||(R_l−I)M_j||+||(R_l−I)M'_j||≤C_D(δ+N^-κ), l=l1,l2.            (10)

Project off the scalar line, preserving every inequality. For each kth root λ of one, use the periodic Fourier vector \(Y_\lambda=k^{-1}\sum_{j=0}^{k-1}\lambda^{-j}Y_j\) of the traceless first modulus, and analogously for the second. Exact cyclic index shift gives (Q−λ)Y_λ=k^-1 Σ_j λ^-j (QY_j−Y_{j+1}), and original unphased anchor residuals are averaged similarly. Apply TRACE1551 to each traceless Fourier vector and invert the finite transform at j=0, obtaining

  ||(I−P_sc)M_0||₂+||(I−P_sc)M'_0||₂≤C_D logN (δ+N^-κ).          (11)

For either positive modulus M in {M_0,M′_0}, ||M||_2=1 in ordinary HS norm. Put s=Tr(M)/√N∈[0,1]. Then ||M−I/√N||_2²=2(1−s)≤2(1−s²)=2||(I−P_sc)M||_2². Since M²−I/N=(M−I/√N)M+(I/√N)(M−I/√N), Schatten Hölder gives ||M²−I/N||_1≤2||M−I/√N||_2. Apply (11) to both moduli to obtain

  ||F_0*F_0−I/N||_1+||F_0F_0*−I/N||_1≤C_D logN (δ+N^-κ).         (12)

The finite nonzero y in E_D has a primitive coordinate phase α=e(e_i·y) with |α−1|≥b_D>0. The native actual basis normalized trace bound TRACE1613(2) gives |Tr W_ei|/N≥b_*>0. Exact cyclic identity of the two density products and phased residual, as in the earlier audited anchor proof, yields

  |Tr(W_ei F_0 F_0*)−α Tr(W_ei F_0* F_0)|≤δ.

Insert (12), then |1−α| |Tr W_ei|/N≤δ+C_D logN (δ+N^-κ). Thus δ+N^-κ≥c_D/logN also for nonzero cycles. From definition (9), η+N^-κ/2≥c'_D/logN, and absorption of inverse powers proves (1). The previously shown TRACE1551 matching upper bound over one-dimensional competitors gives the asserted sharp scale (not a sharp constant).

## 5. Arbitrary fixed collective rank consequence

For normalized X and tested U=Q,R_l1,R_l2, let e be the sum of collective vector defects in (2), allowing its specified respective scalar phase. The trace norm difference of rank-one densities is at most twice the vector defect, by rank-one telescope after removing scalar phase. Partial trace gives ||Uρ_j U*−ρ_j||_1≤2e for each one-factor reduced density. On K the scalar and traceless projectors commute with all U. For any factor with reduced density rank≤D and traceless weight w≥w_0, put σ=P_tr ρ_j P_tr. It is positive rank≤D, trace≥w_0, and ||[σ,U]||≤2e. List top D eigenvalues (zero padded) and λ_{D+1}=0; λ_1≥w_0/D and some consecutive gap g≥w_0/D². The projection P onto that top spectral subspace has rank in [1,D]. For each top unit eigenvector v_i, with eigenvalue λ_i, use exact

  (σ−λ_i I)(I−P)U v_i=(I−P)[σ,U]v_i

to bound its leakage ≤2e/g, since the complementary inverse has norm≤1/g. Square-summing over at most D columns yields ||(I−P)UP||≤2√D e/g. Apply (1) to P to get e≥c_{D,w_0}/logN. No dimension factor from the complementary ambient space.

If X is Haar-complementary, its scalar tensor-line projection is zero. For the commuting local scalar projections S_j, I−∏ S_j≤Σ(I−S_j). Taking the X expectation gives Σ_j Tr(P_tr ρ_j)≥1, so at least one factor has w≥1/r. All one-factor Schmidt ranks≤D ensure this factor has rank≤D. The preceding estimate proves (2). The reduced-density argument also applies without Haar-complementarity whenever the stated positive traceless weight and bound hold. This is a true fixed-r extension of the r=2 bounded-Schmidt argument, but no control as D grows. Neither the finite dimensional approximation nor the exact native gap estimates assert entropy reduction or a rank bound for unknown broad near-peripheral survivors.

**Audit boundary.** New critical step is the exact compression product identity (3) and quadratic fixed-word error (4), with polars preserving quadratic errors, so internal relations (6) improve from linear to quadratic while physical intertwining remains linear. Every character stabilization and fixed periodic modulus step included with exact native inputs. Finite controls should test quadratic scaling on actual subspace-compressed unitary products and inverse leakage equality, torsion permutations, cyclic DFT, rank-projector gap arithmetic. No full analytic Lean proof or general pinned BGS conclusion claimed.
