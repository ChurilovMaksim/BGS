# Uniform projective gap for the true opposite-fiber crossed mixed two-leg holonomies

Use the exact original native odd tower N=41^n, literal tau=10^-80, true dual Bloch bundle, B=S^T, and actual stable/unstable homoclinic loop W_l(b) at each twist b. This is a new opposite-FIBER, opposite-label crossed two-leg assertion; the prior `native_projective_two_positive_holonomy_gap_and_sparse_cluster_library.md` concerns W_l(b) tensor W_l(b) in one fiber. We adapt its finite Fourier mechanism without assuming independence between the opposite labels or any conjugacy of separate fibers. Sources: TRACE1253 exact loop identity and uniform fixed-chart setup, `native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md` (all-base one-copy expander), TRACE1308 fixed-label trace/multiplication limit, TRACE1878 and `native_balanced_holonomy_polynomial_rank_small_set_expansion.md` reflection exclusion. This assertion is NOT the four balanced-leg gap needed to evaluate all of native Half; that obstruction is described at the end.

## 1. Statement

For sufficiently large tower N and all genuine bases b, let

    V_l(b)=W_l(b) tensor conjugate(W_{-l}(-b)),

acting on E_b tensor conjugate(E_{-b}), with ordinary Hilbert norms. For the common broad uniform integer square Q_R (R=floor(b_* N^(1+10^-62))) of the all-base one-adjoint gap, there is a fixed δ>0, independent of N,b, such that

    sup_{|a_l|≤1} || E_{l in Q_R} a_l V_l(b) ||_op ≤ 1−δ.       (1)

The phases may be selected separately for every winding after the entire family is known. In particular this rules out every approximate unitary projective intertwiner between the two opposite-fiber holonomy libraries in this strong singular-vector sense. A fixed finite margin inside the box is immaterial. The theorem does not assert an independent Haar two-fiber distribution.

## 2. Uniform finite-label obstruction to unitary intertwining

Put K=Q_32. Write z(k)=∫e(k·x)dν(x), where ν is the true structural measure, vector convention as in TRACE1308. At any sequence of moving bases c,d (we will use d=-c), the exact prior estimates give uniformly for fixed labels k,k' in K (including their sum when it belongs to K)

    tr_N W_k(c) -> z(k),
    ||W_k(c)W_{k'}(c)−W_{k+k'}(c)||_(2,N) -> 0.             (2)

Suppose there were unitary maps J_N:E_d->E_c and phases u_{k,N} with

    max_{k∈K} || J_N W_{−k}(d) J_N^* − u_{k,N} W_k(c)||_(2,N) ->0.     (3)

Subsequence the finitely many phases, limits u_k. Since the trace is continuous in normalized HS, and z(−k)=conj z(k), (2) gives conj z(k)=u_k z(k). Multiplying (3) at k,k' and using both uniform product comparisons in (2) shows u_{k+k'}=u_k u_{k'} whenever all three labels belong to K; unit normalized HS norm of W_(k+k') makes phase comparison exact in the limit. Also u_0=1. The square K is integer-rectangular, so repeated axis partial sums imply u_k=e(k·t) for one t∈T² over the whole K. Therefore conj z(k)=e(k·t)z(k) on K. This directly contradicts the exact reflection exclusion (TRACE1878; `native_balanced_holonomy_polynomial_rank_small_set_expansion.md`, (3)), equivalently the argument with k=e_2,7e_1,Be_2 and Bk in K: invariance z(Bk)=z(k)≠0 forces (B−I)^T t integral; (B−I) has Smith factors 2,2 and consequently u_e2=±1; both real and imaginary parts of the literal z(e2) are nonzero. No comparison depends on the fibers being the same or their trivializations. Thus (3) is impossible for ANY moving opposite-base pair (indeed arbitrary c,d).

## 3. Uniform full-box singular-vector deficit, with actual crossed composition

If (1) failed, there would exist N→∞, b=b_N, phases |a_l|=1 and unit vectors x,y with

    E_l || a_l V_l(b)x−y ||²=o(1).                           (4)

(Choose y in the direction of the mean and replace phases by unit-modulus maximizing the matrix element; the squared deficit is exactly2(1−mean aligned overlap).) Identify elements of E_b tensor conjugate(E_{-b}) with operators X:E_{-b}->E_b, ordinary HS norm; V_l X = W_l(b) X W_{−l}(-b)^*. Let X,Y be the matrices for x,y. Set D_X=(XX*)^(1/2), D_Y=(YY*)^(1/2). The rectangular Hermitian dilation absolute-value estimate gives

    E_l ||W_l(b) D_X W_l(b)^* − D_Y||_HS²=o(1).

This estimate follows by Hermitian dilating X,Y into operators on E_b⊕E_{-b}, then using the scalar Lipschitz bound | |a|−|b| |≤|a−b| in the spectral double-sum identity; the output diagonal block contributes no more than the total norm. The right unitary, even though its label is coupled to the first, disappears from the left modulus exactly. Both moduli have HS norm1. The genuine all-base one-copy expander on E_b (traceless norm ≤1/8) implies ||D_X−I/√N||_HS=o(1) from the scalar/traceless decomposition of the averaged left modulus. By the same displayed estimate also ||D_Y−I/√N||_HS=o(1). Polar decomposition, extending partial isometries to unitaries between equal dimensions, gives X=J/√N+o_HS(1), Y=J'/√N+o_HS(1) with J,J':E_{-b}->E_b unitary. Thus (4) gives mean square projective defect o(1):

    E_l inf_{|a|=1} || W_l(b) J W_{−l}(-b)^* − a J' ||_(2,N)²=o(1).    (5)

For the finite set K, choose a center c∈Q_{R−32} such that all c+k, k∈K, have defect o(1). This follows by nonnegative averaging over c at a total cost |K|(1+o(1)) times (5), not by any independence of opposite labels. The actual loop composition formula is

    W_{c+k}(b)=S_c(b)^* W_k(b+b_c) U_c(b),
    W_{−c−k}(-b)=S_{−c}(-b)^* W_{−k}(-b−b_c) U_{−c}(-b),
    b_c=P_s^B c mod1.

Signs and fibers in the second identity follow from b_(−c)=−b_c and using the actual negative labels, not replacing W_{−c} by W_c^*. Move (5) at all these labels to the new opposite-base pair β=b+b_c,−β, by the true two transports, and put

    J_c=U_c(b) J U_{−c}(-b)^*,
    J'_c=S_c(b) J' S_{−c}(-b)^*.

These are unitaries E_{−β}->E_β. Thus W_k(β) J_c W_{−k}(−β)^* is projectively close to J'_c for every k∈K. The k=0 identity makes J_c and J'_c projectively close, so multiplying and absorbing phases yields (3) with J_c (or equivalently its inverse convention for phases). Contradiction. This proves the claimed all-base uniform δ by excluding any sequence of vanishing deficits.

## 4. Correct scope and actual four-leg bottleneck

The actual paired anti-drive half-return cocycle on fibers (b,−b) has holonomies (W_l(b),W_{−l}(−b)). After crossing one leg, (1) gives a genuine projective two-leg contraction even though the same pair with both positive signs is classically close to a difference character. This is opposite-fiber information; in particular a bare Weyl phase convention change cannot create a uniform approximate intertwiner contrary to (3).

For the normalized actual anti-periodic trace mean in §19.5/relay §79.3, the relevant balanced four-leg representation is Ad W_l(b) tensor Ad W_{−l}(−b). After reordering tensor legs it is Ad V_l(b) with V_l as above. Statement (1) only implies that arbitrary source and target rank-one operators cannot retain norm near1 under that balanced channel (apply the phase-uniform absolute matrix-element inequality). It does not imply mixing on its whole scalar-orthogonal End(E_b tensor conjugate(E_{−b})) at width h~N. A 1-copy projective gap can coexist with many high-rank exact invariants in its adjoint representation; for instance a unitary family consisting of two unrelated irreducible Weyl blocks exhibits such an obstruction. The scalar identities, true all-base one-adjoint channel gaps, and relative temporal weighted block contraction therefore do not by themselves establish the required paired four-leg gap. No claim of actual Half, J₂, Sine₂, or native rank-one invariance is made.
