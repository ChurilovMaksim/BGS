# The complete one-particle unequal-occupation shell cancels in the original fixed-map form factor

**BGS-TRACE-451 (scoped).**

Take the actual single odd-dimensional quantization U_N=exp(iNτA_N)M_N at the **fixed nonzero** τ=10⁻⁸⁰. For a rooted m-step cycle x in the position grid write A(x)=∏ₐU_(xₐ₊₁,xₐ), n(x) for its site-occupation vector, and T_n=Σ_(x:n(x)=n)A(x). The following is the once-counted **signed** part of the unchanged |Tr(U_N^m)|² with exactly one positive and one negative unit of occupation discrepancy:
~~~
 R₁(m,N) = Σ_(x,y: ||n(x)−n(y)||₁=2) A(x) conjugate(A(y))
         = Σ_(z≠w) Σ_(k: |k|=m−1) T_(k+δ_z) conjugate(T_(k+δ_w)).
~~~
The labels z,w may occur in k, and k may have arbitrary repeats. The expression is real, by exchanging x,y, not necessarily nonnegative. With m→∞,
~~~
 m=o(N^(1/16))   ⇒   R₁(m,N) → 0                  (absolute unnormalized units);
 m=o(N^(1/15))   ⇒   R₁(m,N)/m → 0.                                      (1)
~~~
In particular, through these polynomial clocks the original form factor restricted to the union of charge levels 0 and 1 is m+o(m). This is not a form-factor estimate on all original paths: every discrepancy level ≥2 remains, with no sign restriction. The proof uses a phase-polynomial generating function but (1) is a cancellation at the **unmodified native matrix**, not a torus average or a statement about the magnitude of each individual orbit pair.

### Exact Hardy lowering, ordinary differentiation and repeated-site errors

Introduce formal variables t_z and D_t=diag(t_z). Then p(t)=Tr[(D_t U)^m]=Σ_n T_n t^n. Define
~~~
  b_k=Σ_z T_(k+δ_z),               c_k=Σ_z(k_z+1)T_(k+δ_z),
  J=Σ_(k,z)|T_(k+δ_z)|²,           s(n)=#{z:n_z>0},
  Rpt=Σ_n (∏ n_z!) [Σ_z binom(n_z,2)] |T_n|²,    L_m=Σ_n |T_n|² .
~~~
Direct expansion and (formal) cyclic trace differentiation give, exactly,
~~~
  R₁=||b||₂²−J,    J=Σ_n s(n)|T_n|²,
  c_k=m B_k,        Σ_k B_k t^k=Tr[U(D_t U)^(m−1)] .                       (2)
~~~
In a rooted cycle for B on the M=m−1 retained time slots, one distinguished arc carries V=U² and the other M−1 carry U. It is obtained by summing over the omitted unrestricted position in the product of its neighboring two one-step kernels. There is no trace normalization in (2). Since Σ_z k_z=m−1, weighted Cauchy gives
~~~
  ||b−c||₂² ≤ (m−1)Σ_(k,z) k_z |T_(k+δ_z)|²
            = (m−1)Σ_n (m−s(n)) |T_n|² ≤ m Rpt,
  |J−mL_m| ≤ Rpt.                                                          (3)
~~~
Crucially only already visited labels enter b−c. Replacing the sum of their weights by N would lose the relevant estimate.

We will use the following quantitative forms of the [unmarked ramp](physical_native_equal_occupation_ramp.md) with the [improved 12-color induced matching](physical_native_balanced_trace_moments.md). For all large m with (C m)^12/N≤1/2, some fixed C and 0<ρ<1,
~~~
 |L_m−m| ≤ C m ρ^(m−2) + C (Cm)^13/N,                   Rpt ≤ C (Cm)^7/N. (4)
~~~
Indeed after division by m, the absolute sum over nonmatching time permutations of defect d is ≤Σ_{d≥1}(Cm)^d N^(−ceil(d/12))=O((Cm)^12/N): group d=1,…,12, then successive groups of 12. For an additional repeated pair of retained positions discard the at most four incident first-cycle candidates, gain N⁻¹ on the common substochastic bridge after imposing the equality, and sum the O(m²) choices. Before division by m this costs at most C m³ N⁻¹ Σ_d(Cm)^d N^(−ceil((d−4)_+/12))=O((Cm)^7/N). These bounds include the aligned forward and reverse marked repeat sums, each O(1/N) per repeat and rooted permutation. On the unmarked zero-defect copies trace mixing gives m plus an error C mρ^(m−2), using the native coordinate-chain and broken-reversal gaps. The once-counted vs factorially weighted difference is bounded by Rpt. All large-N thresholds and constants are for this fixed τ, not uniformly as τ tends to zero.

### A marked opposite-sign saddle with no assumed analytic branch for U²

Let E_m=Σ_k |B_k|². Its auxiliary Wick majorant is G_V=Σ_k(∏k_z!)|B_k|², a sum over all bijections of the M retained slots. Each bijection compares two simple time cycles; each carries **one** distinguished V arc, not necessarily on the same unoriented edge or with the same orientation. Marked repeat estimates are required to pass back to E_m. Let d count positive undirected coarse edges absent in the negative order. If d≠0 then d≥2: removing just one edge and adding a different edge cannot preserve degree two at every vertex of simple cycles. Use large m so both M,m≥14.

Form the conflict graph on the d *positive* exclusive edges as in the joint theorem; it is 12-colorable. Remove the positive distinguished edge if it is a candidate (at most one). There is an induced matching of ν≥ceil((d−1)/12) **ordinary** exclusive U edges, or ν≥ceil((d−5)_+/12) when additionally avoiding both positions in one prescribed repeat. These pairs are induced in the whole coarse union, which includes both distinguished arcs. For any selected pair the seven incident coarse one-step factors, some replaced by V factors, are disjoint from those for all other selected pairs.

Keep the endpoints of the selected pair free with all other retained labels provisionally fixed. For each incident V or conjugate(V) factor reopen it into its exact two one-step factors with its own free intermediate coordinate. Let t∈{0,1,2} be the number reopened. No reopened arc joins the two selected endpoints: the positive edge joining them was chosen ordinary and exclusive, and the negative coarse union has no such edge. Nor can a reopened arc join endpoints of different selected pairs, since those pairs are induced in the full coarse graph. The two omitted intermediate variables are independent even if their grid values happen to coincide.

Use the literal full-image grid lift in [the identified native kernel](physical_native_identified_path_kernel.md) on all 2+t free variables, then expand its finite analytic images and Poisson-sum with the Gaussian windows of that proof. For the bare signed quadratic phase the block on the two coarse endpoints has zero diagonal (two positive and two negative incidences) and off-diagonal ±1/4. Each intermediate hole variable touches just one of these endpoints, with mixed coefficient ±1/4, and its own diagonal Hessian is ±3/2, since its two native edges have the same sign. There is no hole-hole edge. In the Schur complement eliminating the diagonal holes, the off-diagonal ±1/4 is unchanged and a touched endpoint incurs one signed diagonal correction of magnitude (1/4)²/(3/2)=1/24 per hole. The Schur diagonal has norm ≤2/24<1/4. Consequently the full real symmetric bare Hessian is invertible, with a uniform inverse bound (only finitely many 2–4 dimensional sign/incidence choices). This explicitly handles a selected pair touching one or both distinguished propagators without assuming an unproved global complex branch formula for U².

The genuine physical phase differs from this quadratic plus real linear form by a bounded analytic function with uniformly tiny strip Hessian, from at most nine native step factors. The unique real stationary center at each Poisson frequency follows by contraction with the inverse bare Hessian. Orthogonally diagonalize that Hessian and shift each centered real variable in the imaginary direction sign(λ_j)ψ(t_j) by the same small odd saturation as in the [two-site signed contour](physical_native_equal_occupation_ramp.md). Shrink its height by a fixed factor for dimension ≤4. The signed quadratic contributes Σ|λ_j|t_jψ(t_j); the small perturbation is absorbed since mixed products of magnitudes are bounded by the sum of diagonal ones. The rotated Gaussian window gives summable center decay and O(N^(-(2+t)/2)) per integral; the bounded Hessian counts O(1) integer frequencies per unit center cube. Periodicity was used for the **entire native product before expansion**; it was not assumed of a lone analytic branch. After Poisson's N^(2+t) and the 7+t genuine native prefactors N^(-(7+t)/2), the selected pair costs O(N^(-5/2)), exactly the same as before opening the holes.

Distinguished arcs not touching a selected pair remain V=U², with |V_xy|≤C/√N by [true fixed-power flatness](fixed_power_plane_comb_flatness.md). Remaining common-edge absolute kernels can be P, P^T or their reverse analogues, or mixed weights |V_xy U_xy|, |V_xy U_yx|, or a common pair of V entries, with orientation transposes allowed. Every one is doubly substochastic by row/column Cauchy and unitarity of U,V, with entries ≤C/N. Any positive-length product shares that entry bound. Thus all the [common-corridor estimates](physical_native_equal_occupation_ramp.md) remain valid without a factor exponential in m: constants occur on defects, the two marks, or the selected pairs. Each bijection of defect d has absolute marked sum ≤C^(1+d)N^(-ν). If it is evaluated with a prescribed equality x_a=x_b at distinct retained slots left outside the matching, it gains an additional N⁻¹ by the two-bridge/same-root proof, also for d=0. Zero-length bridges are never used between distinct retained time slots.

The same elementary bound C M (2M)^d for rooted rearrangements now gives
~~~
    Σ_(π:d>0) |S_π^V| ≤ C (Cm)^14/N,
    0≤G_V−E_m ≤ Σ_k (∏k_z!) [Σ_z binom(k_z,2)]|B_k|² ≤ C (Cm)^8/N.        (5)
~~~
For the first group d from 2 through 13 (ν≥1), then 14 through 25, etc.; the d-th power in arrangements includes one extra factor M for rooting. For the second bound multiply C m³/N by Σ_{d≥0}(Cm)^d N^(−ceil((d−5)_+/12)): the first group d≤5 costs C(Cm)^5, and every subsequent full group has ratio bounded by (Cm)^12/N. No sign of a single arrangement was assumed. The repeat majorant in (5) uses only the M retained slots of the single distinguished-V trace.

### Evaluating every zero-defect marked arrangement at the needed accuracy

Set P_xy=|U_xy|², B_xy=U_xy conjugate(U_yx), Q_xy=|V_xy|² and C_xy=V_xy conjugate(U_xy), where V=U². Matrices P,Q are doubly stochastic; B has the fixed native operator gap. All of P,Q,B,C and the necessary reversed mixed-edge matrices have Hilbert–Schmidt norm O(1), by flatness. Their operator norms are ≤1 by row and column bounds on their absolute kernels.

One of the M forward rotations aligns the marked arcs. Its value is Tr(QP^(M−1))=1+O(ρ^(M−2)) by P=J₀+(P−J₀), J₀=|u⟩⟨u|, u=N^(-1/2)(1,…,1), the P-gap and the uniform Hilbert–Schmidt bounds. For the M−1 nonalignments the exact product has the form Tr(CP^a conjugate(C)P^b), a+b=M−2. By cyclicity take the longer intervening P block last (interchanging the roles of C and conjugate(C) if necessary). Every row and column sum of C is U_xx at the corresponding coordinate: these identities follow from V=U² and U*U=UU*=I. Therefore ||Cu||,||C* u||,||conjugate(C)u||,||conjugate(C)*u||≤C/√N. Inserting J₀ in the long block leaves O(1/N). Its error is O(ρ^((M−2)/2)) by two Hilbert–Schmidt bounds and the operator gap. In the M reverse rotations each product has at most two mixed or double-marked arcs with bounded Hilbert–Schmidt norms and at least M−2 factors of B. This costs O(ρ_B^(M−3)) per rotation (for a single double-mark use one additional Hilbert–Schmidt B). One may enlarge the number ρ<1 to include the eventual reverse gap. Combining the rotations and (5),
~~~
 |E_m−1| ≤ C[m/N + m ρ^((m−5)/2) + (Cm)^14/N].                         (6)
~~~
It matters here that the forward and reverse terms are the signed products, not absolute products along the whole cycle.

### Exact first-shell conclusion

Under (Cm)^12/N≤1/2 and (Cm)^14/N=O(1), (6) gives ||c||₂=m√E_m=O(m). Then (3),(4) give ||b−c||₂≤C m⁴/√N. In the windows of (1) its square is negligible in the following bound. Substitute (4),(6) into (2) rather than subtracting uncontrolled asymptotic approximations:
~~~
 |R₁(m,N)| ≤ C [ (Cm)^16/N + m⁵/√N + m³ ρ^((m−5)/2) ].                  (7)
~~~
In particular (7) tends to zero before normalization if m=o(N^(1/16)); after division by m it tends to zero if m=o(N^(1/15)). Constants can be chosen fixed throughout these growing sequences, without assuming m≫log N. The second statement also gives the normalized conclusion in intermediate slowly growing clocks. Neither the torus-polynomial coefficient identity nor the real cancellation in (7) asserts that the original full form factor is close to m.
