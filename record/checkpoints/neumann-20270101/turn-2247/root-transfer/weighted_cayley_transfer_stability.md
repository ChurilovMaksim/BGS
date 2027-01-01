# Conditioning-free energy stability of the canonical raw exterior transfer

**Status: candidate for independent review.** This is an abstract operator theorem for the canonical transfer of the exact native raw exterior, not an actual comparison of the native map with a Sine model. It strengthens the rank-only stability of `positive_raw_exterior_transfer_for_every_contraction_rank_surgery.md` (Dirac 2027-01-01 turn-2105, source pinned in c1d1bac6) by exhibiting a full-rank weighted metric in which microscopic transfer is stable, at the relevant N-normalization, without an inverse-conditioning or native pair-moment hypothesis. It identifies exactly which metric/phase information a native approximation must preserve; it does not produce that approximation or prove cold BGS or J₂.

## 1. Exact coordinates and the positive two-block Gram

Let C be any contraction on a finite-dimensional Hilbert space Q (initially 1 not an eigenvalue), A=I-C, S=A+A*>0 and D=(A-A*)/i. Set

    B=S^{-1/2} D S^{-1/2}=B*,   L=S^{-1/2}A*=(I-iB)S^{1/2}/2,
    H=L*L=A S^{-1}A*,          D0=(I-H)^{1/2}.

The contraction condition implies A*A≤S, hence ||L||≤1. For the canonical transfer of the Dirac theorem and v(b)=−(1+ib)/(1−ib), direct similarity gives

    −(A*)^{-1}A = S^{-1/2}v(B)S^{1/2};
    B_f(C)= f(1)I + L* [f(v(B))−f(1)I] L.

Indeed H=S^{1/2}(I+B²)S^{1/2}/4, and both factors of L commute with f(v(B)) before multiplication by S^{1/2}. This is equivalent to the whitened unitary core formula of the prior theorem; no comparison dilation or simultaneous diagonalization of S,D is needed. If C has a fixed eigenspace F at 1, it reduces C. On F define L=0, B=0, D0=I. On F^⊥ use the formula above. It is the same radial-limit transfer f(1)I_F ⊕ B_f(C|F^⊥). The arbitrary B on F has no effect, and any unitary coordinate change (B,L)→(J B J*, J L) has no effect.

Use the microscopic positive Poisson mask f_c(z)=(1−r)²/|1−cz|² with c=r exp(−iθ), 0<r<1; f_c(1)=s∈(0,1]. For bounded microscopic offsets assume |1−c|≤M(1−r) with fixed M. Define

    P_c(B)=(1+c)I−i(1−c)B,
    K_c(B)=(1−r)(I−iB)P_c(B)^{-1}.

Then f_c(v(B))=K_c(B)*K_c(B), and ||K_c(B)||≤1. For each c the transfer is the Gram of the explicitly positive two-block frame

    Y_c(C)=[ sqrt(s) D0 ; K_c(B)L ],    B_f(C)=Y_c(C)*Y_c(C).       (1)

In particular no cancellation of two O(dim Q) terms is required to evaluate the positive microscopic matrix. The stationary defect frame and the phase frame are separate.

## 2. Uniform resolvent control at microscopic scale, plus an exact stability inequality

For selfadjoint B, the spectral theorem and Re[(1+c)/(1−c)]=(1−r²)/|1−c|² imply

    ||P_c(B)^{-1}|| ≤ |1−c|/(1−r²) ≤ M/(1+r).                    (2)

This bound is independent of the smallest eigenvalue of S, even when S is highly ill-conditioned. For two contractions C,C', choose any common unitary alignment for their auxiliary coordinates and abbreviate E=B'−B. The exact resolvent identity, using

    K_c(B) = (1−r)/(1−c) [I−2c P_c(B)^{-1}],

shows

    ||[K_c(B')−K_c(B)]L||_2
      ≤ 2r(1−r)||P_c(B')^{-1}|| ||E P_c(B)^{-1}L||_2            (3)
      ≤ a_M (1−r)||E||_op ||L||_2,

where a_M=2r M²/(1+r)²≤M²/2. Here and below ||·||_2 denotes the Hilbert–Schmidt norm. Using P_c(B)^{-1}L=(1−r)^{-1}(I−iB)^{-1}K_c(B)L gives the alternative, relative-error bound

    ||[K_c(B')−K_c(B)]L||_2
      ≤ [2r M/(1+r)] ||E(I−iB)^{-1}||_op ||K_c(B)L||_2.        (4)

Both (3) and (4) hold for arbitrary E; no small spectral gap or S^{-1} operator bound enters. The exact sign in the difference is immaterial for the norm: P'_c−P_c=−i(1−c)E, and A'^{-1}−A^{-1}=−A'^{-1}(A'−A)A^{-1}.

Define

    e_c = sqrt(s)||D0'−D0||_2 + ||L'−L||_2
          + 2r(1−r)||P_c(B')^{-1}|| ||E P_c(B)^{-1} L||_2.

From (1), ||Y'_c−Y_c||_2≤e_c. Gram subtraction and Schatten Cauchy–Schwarz yield the exact dimension-free inequality

    ||B_f(C')−B_f(C)||_1 ≤ (2 sqrt(Tr B_f(C)) + e_c) e_c.       (5)

This follows from Y'^*Y'−Y*Y=Y'^*(Y'−Y)+(Y'^*−Y*)Y. The analogous bound with C' as benchmark follows by swapping the roles. The size of the trace in (5) need only be known for the benchmark, not for the actual native sequence.

## 3. Application to the complete one-height weak-law sensor: non-rank topology

Consider dim Q_N≤N², and fixed microscopic masks c_{u,N}, with 1−r_N=O(1/N) and |1−c_{u,N}|≤M_u(1−r_N) at each fixed offset u. Suppose a comparator contraction (benchmark C_N) has Tr B_{f_{u,N}}(C_N)=O_u(N), and, after a single common unitary alignment of auxiliary coordinates,

    ||D0'_N−D0_N||_2 + ||L'_N−L_N||_2 = o(sqrt N),
    ||B'_N−B_N||_op = o(sqrt N).                                 (6)

Then (3), ||L||_2≤N, and (5) give ||B_{f_{u,N}}(C'_N)−B_{f_{u,N}}(C_N)||_1=o(N) for every fixed offset u. The last condition in (6) can be replaced by ||(B'_N−B_N)(I−iB_N)^{-1}||_op=o(1) by (4) and the benchmark trace bound. More generally one needs only the weighted quantity in (3) to be o(sqrt N), with no E-operator bound at all. These are full-rank sufficient conditions, not rank-o(N) ones, and can be combined with the earlier rank surgery prior to applying the metric. Arbitrary coordinate changes on F reduce to the same formula; one must find a common alignment when using the metric, not compare unaligned phases.

After embedding the exterior back into the original common physical pair Hilbert space, partial trace is trace-norm contractive on Hermitian differences. For any positive M,M', ||(I+aM)^{-1}−(I+aM')^{-1}||_1≤a||M−M'||_1 by the resolvent identity. Telescoping products of bounded positive reciprocal sensors, with any finite fixed number of factors at fixed u offsets, bounds normalized sensor differences by o(1). Thus a comparator satisfying the explicit Sine₂ reciprocal target hierarchy transfers this weak-law hierarchy to the actual raw exterior under (6) or its weighted replacement. This combines with the already established one-height full weak-law criterion and its no-contact removal error. It does NOT prove that (6) or the benchmark trace assumption holds for actual native QW_NQ; it supplies a different and quantitatively broad comparison topology. This is not a claim of native pair uniform integrability: only the comparator trace was bounded to derive stability.

## 4. Centered mask has a direct positive parallel-sum variational formula

For c=r real, s=1 and |1−r v(b)|²=[(1−r)²(1+b²)+4r]/(1+b²). Therefore, setting α=(1−r)²/r,

    I−B_f(C) = (H^{-1}+α S^{-1})^{-1} = H : (S/α).              (7)

This is the positive parallel sum, with the exact quadratic minimization

    <x,(I−B_f)x> = min_{y+z=x} [<y,H y> + <z,(S/α)z>].

The variational identity follows by completing the positive quadratic (H+S/α), or solving the stationarity condition, then yields standard parallel-sum form. Extend to singular fixed C via the orthogonal reducing decomposition (both H and S vanish on F). Consequently B_f is Loewner decreasing under simultaneous increase of H and S, a conditioning-free exact order statement in the centered mask. This does not allow bounding shifted mixed operators by a scalar centered test; the shifted formula (1) is required for full tomography.

## 5. Scale checks / limitations

The factor 1−r in (3) is optimal as a uniform scalar operator Lipschitz scale: take θ=0, b=(1+r)/(1−r), where K_c(b)=(1−r)(1−ib)/[(1+r)−i(1−r)b]. Its derivative has modulus 2r(1−r)/[(1+r)²+(1−r)²b²]=r(1−r)/(1+r)². Hence no o(1−r) universal bound on the K factor is possible. This is a fixed-coordinate phase diagnostic, not a sharpness theorem for the entire weak-law condition. Naive raw norm convergence is still insufficient by the prior congruence counterexample; preserving the two Gram frames matters. In particular full-rank perturbations need not be admissible solely by rank or raw norm. All conclusions are finite exact identities or explicitly conditional transfer bounds.
