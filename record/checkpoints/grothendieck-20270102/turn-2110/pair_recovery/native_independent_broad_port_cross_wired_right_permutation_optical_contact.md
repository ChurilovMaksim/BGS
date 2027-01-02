# Actual independent broad-port cross wiring: sharp matched signed optical contact

Companion to3ba8a13b and91763d23. This extends the shared-port matched right-permutation result to the genuine independently prepared physical between-center cross chords used in two-port and higher-port phase detectors. The distinct right endpoints are retained exactly in their prescribed permutation wiring, not replaced by a single port. The result concerns the complete local matched permutation, not independently singled-out scalar histories.

Fix q independent of N, arbitrary signed physical clocks m_i, and q independent normalized physical Gaussian ports v_i=x_i/||x_i||, with x_i covariance R_i/N, Tr R_i=N, 0<=R_i<=C I. These include the literal broad positive AW apertures and independent center translations conditional on all centers. Let pi be any permutation and form two tensor lists

    X_i=U^(m_i) v_i v_i*,    Y_i=U^(m_i) v_i v_(pi(i))*.

In the actual matrix right-endpoint convention the quantum permutation S_pi maps the X tensor to the Y tensor (replace pi by its inverse if using the opposite permutation indexing, with the same physical T convention). The principal separated terminal synthesis hence gives the exact pointwise relation

    R_pr,pi (prod_i A0 X_i)(X) = prod_i (A0 Y_i)(x_i).             (1)

Here R_pr,pi is precisely the true curved right-permutation gauge and Jacobian of91763d23, with common product endpoint/output cutoffs. This is the actual cross wiring; when ports differ, R_pr F_X is NOT asserted equal to F_X.

## 1. Sharp positive cross-chord contact, all fixed orders

Let B_x denote the actual separated leading rank-one row of A0 as in3ba8. The unnormalized Gaussian Y-row is

    f_(i,x)=N^-1 g_(pi(i))* D_(i,x) g_i,
    D_(i,x)=R_(pi(i))^1/2 B_x* U^(m_i) R_i^1/2.

Here g_i are independent standard complex Gaussians. The bounded matrix transformations preserve the row Bessel and one-leaf Bessel of the actual separated row. A singleton mean can occur only when pi(i)=i; in that case it is Tr D/N as before.

Exact independent Gaussian Wick for the 2q occurrences (q Y-rows and their conjugates) is the same permutation expansion as for a common Gaussian vector, but restricted to pairings of holomorphic and antiholomorphic coordinates of the SAME Gaussian port label. Indeed each row is g_(right)*D g_(left); a Wick contraction of a holomorphic outlet with an antiholomorphic inlet gives zero for different port labels and a Kronecker index equality otherwise. The remaining matrix index summations run around the same permutation cycles and yield the product of matrix traces. Subtracting available means removes exactly the allowed singleton cycles; all other permutations are a subset of the centered derangements of3ba8.

The unique self-pair-per-output permutation is always compatible: each row and its own conjugate use matching left and right Gaussian port labels. Its coefficient is N^-2q prod_i ||D_(i,x_i)||HS². Every other allowed derangement connects distinct output labels, irrespective of how those ports are wired. Choose one participating non-reference label; it has at least one outgoing and one incoming cross transition. The rank-one cycle expansion is bounded by the two cross overlaps, and the actual one-leaf Bessel sum over its Planck neighbor row costs O(sqrt N), not O(N), exactly as in3ba8. Hence all other permutations contribute O(N^(1/2-q)) to the common-contact expectation. This argument uses actual rows at the original output labels; it is not assigning independent covariances to two occurrences of the same g_i.

For completeness the moment/mean/row-error bounds used in3ba8 remain valid for these bilinear rows. When pi(i)≠i, condition on the right Gaussian and apply the complex Gaussian linear moment formula, or embed the bilinear form into a centered quadratic form on the direct sum of the two independent Gaussian spaces (off-diagonal block), whose fixed absolute moments are controlled by the same HS norm. A fixed point is exactly the earlier quadratic case. Means at fixed points have full squared sum O(N^-1), errors O(N^-3), using bounded synthesis. Per-row centered errors gain N^-1 in absolute moment. All original and T_pi-transformed sample-grid product bounds of91763d23 apply componentwise: product cells have bounded multiplicity, a given cell has O(N^(q-1)) allowed neighbors, and finite-color separated sampling controls full cell-mean budgets. This pays the actual A_N-A0 correction at the natural N^(1-q) contact scale.

For normalization of independent ports let S_i=||x_i||². The product of Y-row moduli squared is divided by prod_i S_i S_(pi(i))=prod_i S_i². The X product is divided by the same factor. All S_i are within N^-1/4 of one except on an exponentially small (in sqrt N) probability by the exact norm mgf. Normalized products are uniformly bounded in full HS by the frame norm; unnormalized products have fixed moments by bounded covariance. Thus the good-event relative scaling and bad-event Cauchy preserve o(N^(1-q)) errors.

We have proved, for chi_N in [0,1] supported on common physical Planck contact,

    E sum_X chi_N prod_i |(A_N Y_i)(x_i)|²
       = N^-2q sum_X chi_N prod_i ||D_(i,x_i)||HS²
                       + o(N^(1-q)),                             (2)

uniform all signed clocks, bounded broad covariances and fixed wiring pi. For isotropic R_i=I this yields the same explicit classical coefficient N^(q-1) times mass -> (int chi)(int nu^q) for scaled physical contact; even though the ports are independent, their cross chords carry exactly that leading diagonal.

## 2. Matched signed optical form

Let F_X(X)=prod_i (A_N X_i)(x_i), F_Y similarly. The actual signed matched cross-port contact is

    Z_pi^cross=E sum_X chi_N conjugate(F_Y(X))
                                  r_pr,pi(X) F_X(T_pi X).

Use (1) at principal level, and the same contact-weighted Cauchy plus per-row actual correction estimates on both original and transformed sample grids. As proved above, the correction product squared norms are o(N^(1-q)); the leading norms are O(N^(1-q)). The permitted true bounded feedback correction 1+O(N^-1), when actually supplied by geometry, is negligible at this scale. Therefore

    Z_pi^cross = N^-2q sum_X chi_N prod_i ||D_(i,x_i)||HS²
                                  + o(N^(1-q)).                 (3)

In particular its leading signed value is real and the actual local matched skew is o(N^(1-q)), without assuming equal ports or a reflection-invariant contact profile. The crucial condition is the explicit prescribed source/target cross wiring; an arbitrary pairing of independent source and target port fields is not equivalent to this norm.

This is a genuine physical coherent between-center local optical cancellation at all fixed orders, matching the independent-center cross matrices used in the phase/inclusion-exclusion detector. It shows what the complete native terminal sewing can evaluate with these physical ports. However the detector's scalar highest monomial comes from a selected contraction of full fields; no identity has yet shown that its entire original signed value is exhausted by the matched local form (3) after the necessary single-cycle subtractions and actual chronology. The unmatched unequal phase counts, long nonlocal port returns and independent scalar source/target projections remain. No optical stationarity or BGS/J2 conclusion is made.
