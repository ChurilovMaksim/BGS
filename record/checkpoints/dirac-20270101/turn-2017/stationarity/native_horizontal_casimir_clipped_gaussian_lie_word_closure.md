# Clipping the Casimir of an extensive native horizontal frame gives a diffuse, bounded Gaussian approximate Lie algebra

**Status and scope.** This is an inverse theorem on the actual 41-power tower, conditional on the extensive genuine horizontal frame studied in `mathematics/fixed-map/horizontal_frame_additive_tangent_inverse.md` (f6c4f4db78b99329b83af98b99b356954fe1fdbc64c71f626ce6e6d32e6c0ee5, TRACE2670). It requires neither an operator-bounded basis for its tangent space nor a compact or associative model. Its random draws are tests of the native horizontal frame, not random kicks or a substitute spectrum. A genuine diffuse covariance of size between polynomial and order N becomes a Gaussian Lie-word test whose mean Ward error is small up to depth measured by a growing number of independent leaves. There is no assertion that the word norm stays nonzero or that the resulting algebra exceeds dimension O(N). In particular this does not prove signed Half, the canonical scalar deficit, or the unheated Sine2 law.

## 1. Native input, with Ward energy retained in spectral coarea

Use the exact original purification and state-determined positive form T on real traceless Hermitians with normalized tr_N Hilbert norm as in f6c4f4db. Thus T(A)=||J(A)Psi_x||², where J is the fixed physical-plus-conjugate collective derivative. It has ||J(A)||op≤4||A||op and J(i[A,B])=i[J(A),J(B)]. Define the true tangent K_v=1_[0,v](T). Mix the actual broad all-base one-body design with all the other desired true label laws as in that source. This fixed law nu has a uniform strict gap

    E_nu ||g R g*−R||²_(2,N) >= c ||R−tr_N R I||²_(2,N)                (1)

for every Hermitian R and for a fixed c>0. This follows from the one-copy gap in the fixed law mixture; see the square-root step in `native_quadratic_cut_orbit_incompatibility_and_two_share_readout.md` (07db6fd785da6ba16f26976bccc50fa11ec7fb859f6a3633b8281bbc210aa472, §4). The law is on labels, not on zero-base comparison matrices.

The coarea argument of f6c4f4db gives an X_j(x), j<N^(1/3), and on base mass 1−o(1) a positive threshold u with real spectral projection P=P_V, rank d, such that for any fixed tau>0,

    N^(epsilon/2) <= d <= 2 N^(1+tau),
    E_nu ||Ad_g P Ad_g*−P||_F² / d <= C N^(−1/12),
    Tr(T P)/d <= N^(−1/12).                                             (2)

The last inequality is the following small strengthening of the explicitly stated collision-space leakage. The proof of (3) in f6c4f4db, *before* applying the spectral leakage inequality, bounds the squared Ward error of the actual rotated rectangle generators divided by their squared normalized norm, hence bounds integral Tr(T X_j) by N^(−1/3+2 eta+o(1)), with eta=10^−8. No additional assertion about rotated bases is needed. By the layer cake X_j=integral P_u du, the same base/coarea probability dx rank(P_u) du has exactly this mean relative Ward energy. Markov at N^(−1/12) thus removes o(1) additional mass. Intersect the other good coarea sets in the source and use the same measurable selection. Importantly, the threshold is not chosen by the unknown future draws g.

Also on base mass 1−o(1), the sum s_x of squared one-leg Hellinger distances of the actual Psi_x from the maximally mixed densities is ≤N^(−1+1/100), by its integrated N^(−1+o(1)) input in f6c4f4db §1. Intersect the good base sets. At all such bases each one-leg marginal rho_i has

    ||rho_i||op <= (N^(−1/2)+sqrt(s_x))² <= 4 N^(−1+1/100).

Consequently for any traceless Hermitian C, and also for any Hermitian C with the appropriate ordinary or conjugate slot identifications,

    ||J(C)Psi_x||² <= C0 N^(1/100) ||C||²_(2,N).                       (3)

Indeed expand the square by Hilbert-space Cauchy over the four individual slot actions and use Tr(rho_i C_i²) at each slot; conjugation preserves the physical matrix norms. All the following estimates are uniform over these good bases, and all test constants are independent of N and d.

## 2. A flat physical Casimir from Grassmannian invariance, with no lost exponent

Choose any tr_N-orthonormal real Hermitian basis A_1,...,A_d of V. Put

    S = d^(−1) sum_i A_i² >=0,    tr_N S=1.

It is basis-independent. Complexify the real Hermitian matrix Hilbert space by normalized vectorization v_i=vec(A_i)/sqrt(N). The v_i are ordinary complex orthonormal, and P=sum_i |v_i><v_i| is the orthogonal complex extension of the real projection (Frobenius norms agree). Purify P/d by the ordinary Hilbert-space vector vec(P)/sqrt(d), in the matrix-space tensor its conjugate copy. Its reduced density on the first matrix space is P/d, and the reduced density on the *first physical N-leg within that space* is exactly S/N: the normalized vectorization rank-one marginal of Hermitian A_i is A_i²/N. This uses the two-level purification; it does not purify an arbitrary selection of basis vectors.

Under physical g, write U=Ad_g on the normalized matrix Hilbert space. The purified vector vec(U P U*)/sqrt(d) differs in squared norm by ||UPU*−P||_F²/d and its first physical marginal is gSg*/N. The elementary rectangular square-root estimate used in 07db6fd7 is

    ||sqrt(M M*)−sqrt(L L*)||_F² <= 2 ||M−L||_F².

For clarity, the off-diagonal Hermitian dilations of the rectangular matrices M,L have difference squared Frobenius norm 2||M−L||_F²; absolute value is Frobenius 1-Lipschitz by summing squared overlaps of their Hermitian eigenbases and the scalar inequality ||a|−|b||≤|a−b|. Keeping either diagonal block proves the estimate. Reshape each purification as a matrix with the first physical leg as rows and the combined remaining legs as columns. It follows directly that

    ||g sqrt(S) g*−sqrt(S)||²_(2,N) <= 2 ||UPU*−P||_F²/d.

By (1),(2), 1−(tr_N sqrt(S))²≤ C N^(−1/12). Since tr_N sqrt(S) is in [0,1] and tr_N S=1,

    ||sqrt(S)−I||²_(2,N) = 2(1−tr_N sqrt(S)) <= C N^(−1/12).             (4)

This avoids the worse exponent that would result by first taking a partial trace in trace norm and only then passing to square roots.

## 3. Diffuse Gaussian tangent law with bounded matrix second moment

Let A=d^(−1/2) sum_i z_i A_i where z_i are independent standard real Gaussians. Then E A²=S, E||A||²_(2,N)=1, and its covariance on real traceless Hermitians is P/d. Take Q=1_[0,4](S) and set B=QAQ−tr_N(QAQ) I. For s>4, (sqrt(s)−1)²≥s/4, so (4) gives tr_N S(I−Q)≤C N^(−1/12). The identity A−QAQ=(I−Q)A + QA(I−Q) and cyclic trace yield

    E||A−QAQ||²_(2,N) <= 4 tr_N S(I−Q) <= C N^(−1/12).

The trace centering increases this upper bound by at most a factor four (indeed A is traceless and the centered map is the orthogonal trace projection). Thus

    E||A−B||²_(2,N) <= C N^(−1/12).                                   (5)

Moreover E(QAQ)²<=Q S Q<=4I: insert 0<=Q<=I between the two A's. Centering obeys (X−yI)²<=2X²+2 y² I; E tr_N(QAQ)² as a *scalar trace squared* is at most E||QAQ||²_(2,N)≤1. Therefore

    E B² <= 10 I.                                                     (6)

Here (5) controls Hilbert-space energy even when A originally has unbounded operator norm. The linear map L:A↦QAQ−tr_N(QAQ) I is a contraction in normalized Frobenius norm (composition of two orthogonal projections on the full real Hermitian space), so the genuine clipped Gaussian covariance X_B=L(P/d)L* has ||X_B||op≤1/d and trace 1−o(1), by Minkowski and (5). Furthermore

    || X_B−P/d ||_1 <= E(||A−B||_(2,N) (||A||_(2,N)+||B||_(2,N)))
                    <= C N^(−1/24).                                  (7)

The first inequality is the rank-one difference factorization in matrix-Hilbert space and triangle; use Cauchy and E||B||²≤1. Thus the original diffuse rank and spectral weight are not destroyed by clipping.

The original pre-clipping test has E||J(A)Psi_x||²=Tr(TP)/d≤N^(−1/12). With (3),(5) this gives

    E||J(B)Psi_x||² <= C (N^(−1/12)+N^(1/100−1/12)) <= N^(−1/16)       (8)

for all sufficiently large N. Neither a bounded basis of V nor approximation of the gates by model normalizer elements has been assumed.

## 4. An elementary Gaussian matrix moment bound

Write B=sum_i z_i B_i with deterministic Hermitian coefficients B_i (depending on the base but not z). Then sum_i B_i²=E B²<=10 I. For p>=1 Gaussian integration by parts on the polynomial entries gives

    E Tr B^(2p) = sum_i sum_(l=0)^(2p−2) E Tr(B_i B^l B_i B^(2p−2−l)).

For m=2p−2>0, diagonalize the realized B with real eigenvalues lambda_a. Each absolute trace summand is bounded by sum_ab |(B_i)_ab|² |lambda_b|^l |lambda_a|^(m−l). The weighted arithmetic-geometric mean bounds the product by (l/m)|lambda_b|^m+(1−l/m)|lambda_a|^m. Symmetry of the squared Hermitian entries gives the same sum Tr(B_i² |B|^m), independent of l. When m=0 this assertion simply reads Tr B_i². Summing and taking expectation yields

    E Tr B^(2p) <= (2p−1)10 E Tr B^(2p−2) <= N 10^p (2p−1)!!.

Using E||B||op² <= (E Tr B^(2p))^(1/p) and p=ceil(log N) proves

    E||B||op² <= C log N.                                              (9)

This does not require independent coordinates of the entries or a matrix concentration theorem.

## 5. All binary bracket trees with independently sampled leaves

Take L independent B copies as above. A bracket tree W of L leaves uses each copy exactly once, with operation i[C,D]. Define op norm products over empty sets as one. Iterating ||i[C,D]||op<=2||C||op||D||op and the Lie identity yields

    ||W||op <= 2^(L−1) prod_i ||B_i||op,
    ||J(W)Psi_x|| <= C1^L sum_(j=1)^L ||J(B_j)Psi_x|| prod_(i!=j)||B_i||op.

For the latter bound, use ||J(i[C,D])Psi|| <=4||C||op||J(D)Psi||+4||D||op||J(C)Psi|| and induct on the tree; no balanced-tree restriction is needed. Squaring, using the elementary sum-of-squares bound and independence of the leaves (important even if the native frame vector is fixed but unknown) gives by (8),(9)

    E||J(W)Psi_x||² <= L² C1^(2L) (C log N)^(L−1) N^(−1/16).

For 1<=L<= (1/64)log N/log log N, uniformly over all such trees, this is at most N^(−1/32) eventually. Indeed logarithms of all prefactors besides (log N)^(L−1) are o(log N), and the main prefactor is at most N^(1/64). Use the spectral inequality from the definition of the positive form T to deduce

    E ||(I−K_(N^(−1/64))) W||²_(2,N) <= N^(−1/64).                   (10)

The estimate is per arbitrary tree, uniform, not a simultaneous high-probability union over the superexponentially many ordered trees. The covariance of each word has all but at most N^(−1/64) of its *absolute* trace energy within the one actual narrow Ward tangent. This is already a growing-length approximate Lie closure with genuine input and no operator-bounded basis assumption. It does not bound the same-leaf repeated-word moments by factorization, force the norm of every bracket to be positive, or prove that V itself or K_v is exactly closed. In particular approximate invariance with this stronger clipped property does not by itself establish the physical normalizer proximity required by the Bott obstructions.
