# Full joint unitary group support and strong projective gaps do not imply Heisenberg signed mixed mixing: an exact rank-one perturbation model

**Scope.** Extends the dihedral correlated design comparator SHA1e128c8dca25693120c5ca6cf2e8032b0ad13c6adadb9d70d9349324b834445d. This new model has FULL qualitative joint group generation and typical operator-norm escape from the original monomial group, while its signed mixed channel remains extensive at Heisenberg and logarithmic block times. It obeys all marginal/crossed projective and scalar moment tests from that comparator. It is not the literal native winding family, has no exact two-leaf composition and actual Fourier anchors, and does not establish uniform distance from every possible proper compact subgroup. It is a precise warning against substituting qualitative group generation or operator-norm monomial avoidance for a quantitative native paired gap at scale much bigger than 1/N.

## 1. Exact reflection channel

Let (M_1,M_2) be the dihedral paired gates (common sign and opposite shifts, independent diagonal phases). Independently sample v,w Haar unit vectors in C^N and set

    R_v=I−2vv*, R_w=I−2ww*,
    U=M_1 R_v, V=M_2 R_w.

For X∈End H, elementary Haar-vector second and fourth moment identities give E vv*=I/N and E(vv* X vv*)=(X+Tr(X)I)/(N(N+1)). These follow directly from the U(N)-invariant rank-one tensor moment: E vv*⊗vv*=(I+S)/(N(N+1)), verified by symmetric-space invariance and trace. Therefore

    E Ad R_v (X)=X−4X/N+4(X+Tr X I)/(N(N+1))
                = Π(X)+ρ_N (I−Π)(X),  ρ_N=1−4/(N+1).              (1)

Here Π is the normalized scalar projection. On the mixed traceless-traceless pair, independence of v,w and both monomial gates means the new paired average is EXACTLY

    Φ_00=ρ_N² P_00,                                                (2)

where P_00 is the dihedral even-diagonal orbit projection of rank (N−1)/2. No approximation in dimension or subtle operator orientation. For N sufficiently large ρ_N>0. All nonzero singular values on this sector equal ρ_N²=1−8/N+O(N^-2), and every such mode is swap-even. Thus for every integer r≥1,

    Tr(S Φ_00^r)=ρ_N^(2r)(N−1)/2.                                 (3)

For r∼cN the right side is asymptotic to e^(−8c) N/2. For r∼cN/log N it is asymptotic to N/2. The near-unit singular rank criterion at any γ_N≫log²N/N fails: eventually all (N−1)/2 of these modes exceed 1−γ_N. A literal O(N)-clock normalized signed sum of scalar (3) would remain of order one.

## 2. All strong single-gate tests persist under the independent right factors

Marginal first design is exact by conditioning on each R and applying monomial design. For tracer moments, cyclicity moves the unitary R to the terminal contraction R A: condition on R, apply the dihedral adjacent/absolute estimates for every fixed terminal contraction, then integrate numerator and denominator separately. This preserves the real growing relative ladder and the fixed-order N^(r−1) bound, not only an unconditioned cap.

For arbitrary phase-weighted traceless one-adjoint mean, first condition on v; its input is Ad R_v X, still traceless of the same HS norm. The per-label phases may depend on v, but the dihedral phase supremum already allows every choice. Thus the same uniform bound 1/√2 follows by averaging and triangle. The same argument for U⊗V or U⊗conj(V) gives ≤N^-1/2. For the arbitrary equal-rank projection source test, conditioning rotates P by R_v⊗R_w (or crossed) to a new rank-d projection; the exact arbitrary-source/target monomial retention bound d/N then averages unchanged. These arguments use the independence of the *added* rank-one factors from the original common-sign/opposite-shift law, not independence of the full two physical legs.

## 3. Full qualitative joint physical group and quantitative op/HS separation from the old monomial group

The support of M_1,M_2 contains the pair (I,I), with s=0, ε=+1 and both diagonal phase matrices identity (the support statement does not require an atom). Thus the support of the new pair law contains (R_v,R_w) for every pair of unit directions. Holding one w fixed and taking inverses/products gives (R_v R_v',I), and conversely (I,R_w R_w'). Products of two such reflections generate SU(N): each two-dimensional coordinate plane realizes any SU(2) element as a product of two Householder reflections on that plane. To see the latter, use Pauli matrices, so I−2vv* on C² is a Hermitian unitary ±n·σ with unit n; (n·σ)(m·σ)=n·m I+i(n×m)·σ. Every SU(2) rotation is of this form by choosing two unit directions at the desired angle and oriented normal. Embedded SU(2) Givens rotations generate SU(N) by finite unitary elimination. Since diagonal M_i supports have arbitrary independent scalar phases (choose s=0, ε=+1 and fix reflections, then multiply by inverse pair with M_i=I), the generated compact subgroup is all U(N)×U(N). In particular no exact joint connected-group invariant beyond the trivial one survives at fixed N. The mixed near-unit modes in (2) are not exact fixed vectors; their relaxation rate is the small rank-one scale 1/N.

Let G_mon be the full monomial unitary group, not only the dihedral permutation subgroup. Since M_1∈G_mon, dist_op(U,G_mon)=dist_op(R_v,G_mon). For a Haar unit vector, max_i |v_i|²→0 in probability; e.g. the coordinate cap probability P(|v_i|²>a)=(1−a)^(N−1) and union bound with a=3 log N/N. On this high-probability event with μ=max_i |v_i|², each column satisfies ||R_v e_i−e_i||=2|v_i|≤2√μ.

If a monomial C has a nonfixed permutation index i, ||C e_i−e_i||=√2, so ||R_v−C||op≥√2−2√μ. If C is diagonal, then max_i|C_ii−1|≤||C−R_v||op+2μ since (R_v)_ii=1−2|v_i|². The operator norm of C−I is precisely that maximum. As ||R_v−I||op=2, triangle implies 2≤2||R_v−C||op+2μ, or ||R_v−C||op≥1−μ. Hence typically

    dist_op(U,G_mon)≥1−o(1),    ||U−M_1||_(2,N)=2/√N.              (4)

Same V. This is a true positive operator-norm margin against the entire original monomial group simultaneously, coexisting with full exact generated group, and an order N^-1 squared normalized HS deviation. It does NOT prove a similar margin against all arbitrary proper subgroups; it proves that point specifically for the source of the extensive slow sector.

The necessary additional input for the native BGS proof must quantitatively rule out slow near-symmetries at the 1/N rank-one scale (or show signed cancellation among them). Full generated group, all these marginal and phase-sensitive moment gaps, and order-one op escape from a comparator group do not suffice in general. A verified rare-curvature packet with effective signed gap ≫log²N/N would be a genuinely stronger mechanism.
