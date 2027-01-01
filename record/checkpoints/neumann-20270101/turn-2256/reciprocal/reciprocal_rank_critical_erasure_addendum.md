# No trace-moment assumption for bounded reciprocal Gram transfer; actual rank-critical stationary-defect erasure

**Status: author addendum, independent review requested.** This strengthens the frozen 72e1e984 proof specifically at the level of the complete bounded weak-law sensors. The benchmark trace hypothesis remains genuinely necessary for its raw trace-norm conclusion (independent addendum ff698eaf). It is NOT necessary for the reciprocal sensor conclusion. Moreover the actual native positive no-contact exterior possesses a geometry-determined critical stationary-defect subspace of rank ≤N; its nonstationary phase frame can be erased at this rank without any native pair UI or count-moment bound. This is an actual operator deletion, not evaluation of the remaining joint positive traces or an unweighted W6 signed deletion.

## 1. Universal inverse-Gram stability in the one-shore dimension, not the pair dimension

Let A,B be arbitrary linear maps out of an n-dimensional Hilbert space into the same (arbitrary finite-dimensional) Hilbert space, and R_A=(I+a A*A)^(-1), R_B=(I+a B*B)^(-1) for a>0. They are positive contractions. Write E=B−A. The exact ordered difference is

    R_A−R_B = a R_A (E* B + A* E) R_B.

The singular value functional calculus gives ||B R_B||op, ||R_A A*||op≤1/(2√a), since sup_{s≥0} s/(1+a s²)=1/(2√a). Both maps have rank at most n, hence their HS norms are at most √n/(2√a). Schatten Cauchy–Schwarz, ||R_A||,||R_B||≤1, then proves

    ||R_A−R_B||_1 ≤ √(a n) ||A−B||_HS.                          (1)

There is no bound on either Gram trace. In particular at the exact one-shore dimension n=N, Hilbert–Schmidt changes o(√N) suffice for normalized trace-norm stability of the bounded reciprocal, even if the Gram difference in raw trace norm is of order N or greater. For a pair frame Y on H1⊗H2 (or zero-extended from an exterior), define the stacked map A:x↦⊕_{j=1}^N Y(x⊗e_j); then A*A=Tr_2(Y*Y) and ||A−B||HS=||Y−Y'||HS, exactly. Thus (1) applies to the actual sensor. It also applies when Y has a separate stationary and nonstationary block in its output. Telescoping any fixed product of reciprocal contractions upgrades this to the complete mixed one-height hierarchy, with no operator commutativity needed.

For the absolute sufficient assumptions (6) in the frozen 72e1e984 proof, the phase estimate (3) and ||L||HS≤N give e_c=o(√N) independently of a benchmark trace. Applying (1) to the positive two-block frame proves normalized sensor stability. This explicitly does not strengthen the *raw* trace-norm statement (5).

There is also a relative version without any benchmark trace. For E=B'−B in the Cayley coordinates of the frozen proof, the exact resolvent identity yields

    K_c(B')−K_c(B) = M_c K_c(B),
    ||M_c||op ≤ (2r M/(1+r)) ||E(I−iB)^(-1)||op,

where M_c is the signed scalar multiple of P_c(B')^(-1) E (I−iB)^(-1) obtained by cancelling the common factor 1−r. (Here B,B' are the selfadjoint coordinate matrices, not the preceding stacked maps.) For clarity the exact scalar is −2ic: the frozen K representation gives K'-K=−2ic(1−r)P_c(B')^(-1) E P_c(B)^(-1). Thus K'_c L=(I+M_c)K_c L. If ||M_c||op≤δ<1, the phase Gram is squeezed between (1−δ)² and (1+δ)² times its previous self, in positive order. The stationary block is unchanged, so the total two-block Gram, and its partial trace by positivity, satisfy the same multiplicative squeeze. Applying operator monotonicity of the inverse, the two reciprocal matrices have operator-norm difference O(δ) (e.g. scalar inequality |1/(1+a t q)−1/(1+a t)|≤|q−1|/min(1,q), t≥0, gives this via the order sandwich). Their normalized trace-norm difference is therefore O(δ). Now separately change the stationary frame D0 and L by HS o(√N), keeping B' fixed; K_c(B') has norm≤1, and (1) handles this second change. This proves complete positive sensor stability if the relative Cayley error tends to zero, with NO comparator trace assumption. It remains a conditional comparison topology; existence of an actual Sine-compatible comparator in it is not shown.

## 2. A genuine physical rank-N defect that can be removed from the nonstationary transfer

Use the exact original fixed-strength W_N=U_N⊗overline U_N, with simple spectrum and actual intensity transversality as in Dirac's pinned `native_full_weak_law_from_one_raw_exterior_and_supercritical_positive_aperture_erasure.md` (source abe71f74, §3). P is the rank-N physical coincidence projection, Q=I−P, E_stat is the rank-N genuinely stationary spectral projection spanned by the diagonal spectral tensors. On Q the recovered metric obeys H=Q(I−E_stat)Q|_Q, so I−H=Q E_stat Q|_Q. Let F=1_(0,∞)(I−H) on Q, defined solely from the raw C through H. Its rank is ≤N. Since F commutes with H,

    Tr(F H) = rank(F)−Tr(I−H)
            ≤N−Tr(Q E_stat Q)=Tr(P E_stat).

For the centered positive microscopic mask B_{0,N} on the full physical W_N, E_stat≤B_{0,N}. The true short-time position-entry bound and global positive Fejér majorant of abe71f74 §1 give Tr(P B_{0,N})=O(N/log N). Therefore

    Tr(F H) = O(N/log N).                                       (2)

All statement here is unconditional once those exact maintained raw antecedents are granted on the literal native map; no eigenvector randomization or count UI is imported. In the exact positive shifted Gram of 72e1e984 write Y_non=K_c(B)L. Because ||K_c(B)||≤1, Y_non*Y_non≤H. Thus deleting the F columns gives

    ||Y_non−Y_non(I−F)||HS² = Tr(F Y_non*Y_non F)≤Tr(F H)=O(N/log N).

**Keep** the stationary block sqrt(f_c(1))D0; do not delete all of B_f. Extend the resulting two-block frame by zero to the original pair space. By (1), replacing the complete exterior sensor by this new rank-N-deleted nonstationary sensor causes normalized trace-norm error O_a((log N)^(-1/2)), uniformly at each prescribed offset. This is a genuine pre-phase-frame column deletion on the raw geometry-derived defect space F, not a rank-o(N) edit to C. It is not a claim that the *raw contraction itself* may be compressed on rank N without reconstructing the true canonical frame, nor that the unbounded trace or signed W6 sum is stable under it.

In addition the stationary block can be replaced on the reduced one-shore operator by the scalar f_c(1)I_N with o(N) trace-norm error. Indeed Tr_2 E_stat=I_N exactly because the eigenbasis is orthonormal. The same dual proof of abe71f74 §2 (replace B_φ there by E_stat, which is dominated by B_{0,N}, including after each first-shore contraction) gives ||Tr_2(E_stat−Q E_stat Q)||_1=O(N/log N). Multiply by f_c(1)≤1. This preserves all normalized reciprocal tests by the prior resolvent inequality. Equations (1)–(2) therefore isolate a scalar stationary anchor and allow deletion of the entire critical defect subspace in the positive nonstationary phase frame at vanishing weak-law cost. The unmeasured remaining positive microscopic mixed traces, actual cold Sine₂, and J₂ remain open.
