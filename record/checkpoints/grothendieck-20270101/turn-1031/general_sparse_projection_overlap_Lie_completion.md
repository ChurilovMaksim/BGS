# Sparse-projection low-overlap Lie gain and exact fusion-frame scalar-holonomy completion

**Scope.** These are two rigorous alternatives *conditional* on an accessible family of sparse projection generators. The first is a quantitative rank gain with no isoclinic assumption. The second completes the exact scalar-isoclinic fusion-frame model. Neither establishes that the actual rare Wilson marker yields such a projection, or the quantitative near-fusion dichotomy.

## 1. Conditional low-overlap covariance exceeds N

Let μ be an exact first-design ensemble of rank-r projections: E P=(r/N)I, normalized generators A_P=√(N/r)P (ignore trace scalar in balanced action). For a true collective degree-s derivative J as in the ray theorem and any unit Ψ put e=E||J(A_P)Ψ||². Draw P,Q independently as test labels, and write a=Tr(PQ)=||QP||F²≥0. For scalar 0<δ<1, take

    B(P,Q)=1_{a≤δ} i(N/r)[P,Q].

This Hermitian traceless Lie marker involves scalar classical clipping of the *test pair*, not individual spectral clipping on physical legs. Its total normalized HS energy is

    t=E tr_N B²=(2N/r²) E 1_{a≤δ}(Tr PQ−Tr(PQP)²)
      ≥ 2(1−δ) f,   f=(N/r²) E[a 1_{a≤δ}], ∈[0,1].       (1)

Since PQP≥0 on ran P, ||PQP||≤a and Tr(PQP)=a; trace formula follows cyclically. For ordinary Frobenius X with tr_N X²=1,

    |Tr X[P,Q]|² ≤ 4|Tr P Q X|² ≤ 4a Tr(P X Q X P).

The first uses Hermitian X, the second is HS Cauchy between QP and QXP. Independence of the two test draws and first-design give E Tr(P X Q X P)=(r/N)^2 Tr X²=r²/N. Thus the covariance Ξ of B in normalized trace metric has

    ||Ξ||op ≤ 4δ/N,    d_eff(Ξ)=t²/Tr Ξ² ≥ t/||Ξ||op ≥ (1−δ)N f/(2δ).       (2)

The bound is independent of r. Hence if f/δ→∞, with t not too small for the Ward budget, d_eff≫N. The conditional large-overlap alternative is exactly that most weighted intersection trace is carried by rare higher-overlap pairs, not just ordinary probability: E a=r²/N and Pr(a>δ)≤r²/(Nδ). Low rank r<√N permits such a probability to vanish for δ→0 slowly, but does NOT by itself force f≳1. Tensor/isoclinic comparators make this distinction necessary.

The additive Ward defect of B obeys E||J(B)Ψ||²≤4 s² e, with no factor N/r: for U=J(A_P), V=J(A_Q), E U²≤s²I by first-design, so averaged ||[U,V]Ψ||²≤4s² e by independent-label conditioning. The scalar cut decreases that positive form. If t≥N^{-c'} with c' smaller than the fixed power decay of e, the relative Ward e/t→0. If one needs one-slot isotropy, re-average covariance by independent genuine high-accuracy first-design gates. Covariance cap and trace persist under conjugate averaging. To propagate Ward from an approximately invariant actual frame, one-body second moment of B≤C I: by (X−Y)*(X−Y)≤2(X*X+Y*Y) for X=A_P A_Q,Y=A_Q A_P, average Q then P to get E B²≤4 I. The cut only reduces that positive moment. Consequently mean squared J(B) on arbitrary test vectors ≤4s²||vector||², and an independent true gate h rotating B costs O(actual frame gate squared error), not ||B||op². With t sufficiently larger than raw gate defect, this gives isotropy and small relative energy simultaneously. Then the actual one-leg-erasure criterion TRACE2636 contradicts any extensive r_frame if d_eff≫N. Approximate first-design with error q≪N^{-D} changes constants negligibly if ratios have fixed polynomial margins.

## 2. Exact isoclinic fusion frames with scalar cycle holonomy

Assume all pair overlaps P_u P_v P_u=a_{uv} P_u exactly with a_{uv}∈[0,1], and all cycle holonomies (unitary products of the polar maps between equal-rank ranges along positive-overlap edges) are scalar. Let T_v:C^r→H be isometries onto ran P_v. Along edges T_u* T_v=√a_{uv} U_{uv}. Connected components of the positive-overlap graph have mutually orthogonal physical spans; each component's T_v can be gauged so that every cross Gram T_u* T_v is scalar, by choosing a root and a path to each v and using the scalar cycle condition. If μ has the universal ray uncertainty of §1 of the ray-Markov theorem for *every* ray inside each fixed rank-r projection's actual broad orbit, its overlap kernel K(v,dw)=(N/r) a_{uv} μ(dw) has gap κ: indeed E_v P_v=(r/N)I and for traceless X,

    E_v |Tr(P_v X)/r|² ≤ E_{z uniform in ran P_0} E_g |z* g* X g z|² ≤ (1−κ) tr_N X*X,

which follows by Jensen inside the range and the actual uniform tangent bound. Equivalently, on ordinary HS define S=(N/r²) E|P_v)(P_v|; S fixes I/√N, its traceless restriction is ≤(1−κ)I by the displayed inequality, and its nonzero spectrum agrees with K. The Markov operator is finite rank≤N². Its gap implies that all positive-mass components agree a.e.; the following argument uses one connected almost-everywhere component with full μ support, or finite support with exact connectedness. A direct justification when support is compact continuous: each P_v has a neighborhood with positive overlaps; connected components of the graph are open in the support, hence any nonempty component has positive measure (by defining support), and an indicator of a component is K-invariant. Thus there is exactly one.

With these gauges, the span of all T_v z is canonically isometric to K_0⊗C^r: define K_0 as completion of the formal vectors |v> with scalar Gram α_{uv} from T_u*T_v=α_{uv}I, then extend span map |v>⊗z↦T_v z. Inner products are exactly preserved, μ first-design makes the physical span all H. Therefore d=dim K_0=N/r and P_v=|v><v|⊗I_r. The scalar phase path choices affect only ray phases. The μ rays on K_0 form a first-design there (partial trace) and their Markov overlap kernel is the same K with gap κ.

Now normalized B_{uv}=√(N/r)|u><v|⊗I_r for K-transitions has average Ward O(e) by exactly the proof of ray-Markov §2: the P_uP_v identity uses P_uP_vP_u=a P_u, and E J(P_u)^2≤s² r/N. The edge likelihood N/r and matrix normalization N/r exactly cancel (r/N)^2. Path bracket composition correction equals scalar P_midpoint, as in ray theorem, so balanced path length m=O(κ^-1 log N) gives independent endpoint additive covariance on the physical algebra End(K_0)⊗I_r with mean Ward ≤poly(m)e+N^{-D}. This covariance is exactly isotropic there, d_eff=d²=(N/r)^2, one-body second moment scalar (take Hermitian real/imag of endpoint labels). If r=o(√N), d_eff≫N and TRACE2636 excludes every extensive actual frame. Thus in this exact isoclinic scalar-holonomy case small rank r is enough; rank-one is not indispensable.

If the whole genuine gate group preserves the complete orbit of P, then it normalizes the generated algebra End(K_0)⊗I_r: by positive-overlap connectedness, products and adjoints of rank-one base projections generate every |u><v| (products along paths), hence span End(K_0). Every normalizing unitary is exactly product up to scalar: automorphism on End(K_0) is inner (e.g. align rank-one matrix units), remove that factor, and the remaining unitary commutes with the algebra. For 1<r<N on N=41^n, the actual two-anchor Bott obstruction excludes this exact model even without r=o(√N). It does not exclude approximate scalar-holonomy without quantitative normalizer control.

## 3. Quantitative boundary

The low-overlap branch in §1 is fully quantitative but its premise f≫δ remains unproved for accessible native projections. The scalar-cycle branch in §2 is exact. In a near-isoclinic model one must control weighted polar gauge alignment along many paths, cycle errors, approximate tensor identification and normalized-HS distance to actual product gates at the actual Bott-sensitive power; none follows from pairwise nearly equal singular values alone. Non-scalar cycle holonomies represent genuine internal rank-r observables only after a Lie-extraction theorem preserving the correct Ward. The rank-r variance and low-overlap formulas must not be interpreted as independent physical shores.
