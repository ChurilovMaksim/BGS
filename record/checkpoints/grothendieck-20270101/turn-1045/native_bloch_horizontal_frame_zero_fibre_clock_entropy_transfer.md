# Actual winding-horizontal frame forces a high-entropy approximately invariant zero-fibre state with structural charge constraint

**Scope.** Transfer from the actual high-principal-angle winding-bundle frame (not unconstrained arbitrary four-particle state) to the literal zero-twist tensor clock, permitting TRACE2247 and the structural-stratified entropy theorem to apply. It does not show a second independent structural relation or close Half. All long clock changes occur at section level; no comparison of a huge winding H_b(x) to H_b(0) is used.

## Inputs and notation

Use literal scalar-free Bloch cocycle U(x)=K(Lx)M and its exact deck covariance and stable/unstable relative transports, as in `native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth.md` and `native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md` (main fa83288b). Let C be its exact clock on L² sections (composition by L^{-1} with physical cocycle), and A_s(t),A_u(t) the exact one-parameter real leaf unitary groups (orientation convention may reverse all paths; choose consistently). Their exact covariance scales real displacements by λ^{-1}, λ. Work in a fixed balanced s-slot physical tensor representation π (s=4 for the degree-two survivor), and write Q0=π(U(0)); scalar phases cancel. The public raw `2f75b7c3/turn-0150/native_true_antiroot_product_high_principal_angle_heisenberg_transfer.md` gives, if the actual anti echo is not o(N), orthonormal section columns f_i in an exponentially thin stable band of width a=R^{-1} and partners g_i in the analogous unstable band of width b=R^{-1}, with R=exp((log N)^B), B>3. It gives simultaneous near-identity discrepancies squared at Heisenberg logarithmic rate: ||Σ ξ_i(f_i−g_i)||²≤CδΣ|ξ_i|², δ=N^{-1+o(1)}, and pointwise rounded orthonormal frame F(x) with ∫||F(x)−(f_i(x))_i||F²/r≤Cδ, r≥cN. We use only the stated quantitative high-angle transfer; no asserted extra covariant spectral gap.

For |j|≤T_N=⌊(log N)^2⌋, the clocked columns C^j f_i,C^j g_i are still in stable/unstable spectral bands of widths ≤λ^{|j|}/R≪N^{-D} for every fixed D. Their L² discrepancy is unchanged by unitarity, and the clocked pointwise frame remains orthonormal with the same integrated error because C acts by fibre unitary and base Haar-preserving translation. Define F_j(x) as this exact transported frame and ρ_j(x)=F_j(x)F_j(x)^*/r. Each is a trace-one density on the physical π(V_x), entropy log r; the ordinary bare zero-fibre space dimension is N^s. We deliberately choose T_N many logarithmic clocks but much less than log R, so no semiclassical approximation is run for T_N dates.

## 1. Fixed winding loop Ward after every such long clock

For each fixed integer b write its stable/unstable components s_b,u_b. The true winding loop H_b(x) is the corresponding two-leaf broken transport from x to x+b followed by deck identification (with orientation order as in exact dictionary). On equivariant sections this is exactly a product of the two leaf translation operators at fixed s_b,u_b, acting pointwise in the fibre after base returns to the same point modulo integers. Every clocked stable column has defect ||(A_s(s_b)−I)C^j f_i||≤|s_b| λ^{|j|}/R, and its unstable defect is ≤2||f_i−g_i||+|u_b| λ^{|j|}/R by comparison with C^j g_i. For the appropriate ordering, unitary triangle/telescope on L² gives

    ∫ (1/r) Σ_i ||(π(H_b(x))−I) F_{j,i}(x)||² dx ≤ C_b δ+o(N^{-D}) .      (1)

The rounding error contributes at most four times its original square. This follows for each bounded integer list uniformly in j, including inverses, from exact section leaf identities. Thus ∫||π(H_b(x))ρ_j(x)π(H_b(x))^*−ρ_j(x)||₁≤C_b√δ. No closeness of H_b for rapidly growing b has entered.

## 2. Bounded broken-path gauge and exact clock seam

For x in a bounded lifted square choose R(x) the actual unstable-then-stable broken transport from x to0. For an integer n=s−u, this path is n→s by the unstable leg, then s→0 by the stable leg, precisely the original H_n convention after deck from 0 to n. Use scalar-free ordinary matrix trivialization; deck translation by n∈Z² identified by G_n mapping fibre x→x+n with scalar phase irrelevant for π. Uniformly for bounded x,n, bounded relative stable/unstable comparisons and fixed-factor commutator estimate (10),(13) of the native flatness source imply any two broken paths with the same endpoints and uniformly bounded finitely many segments composed of stable/unstable legs differ in norm O(log² N N^{-b_*}), b_*>.99: replace every segment by its same-displacement transport from0 using (10), reorder stable vs unstable by (13), and combine same-leaf terms by exact composition at shifted base + (10). This argument uses only fixed bounded segments, so no uncontrolled growing coefficient. The exact deck covariance transports each segment at x+n into G_n times the segment at x times G_n*. Comparing the broken path x+n→0 to x+n→n→0 yields

    R(x+n)G_n = H'_n(0) R(x)+O(ε_N),      ε_N=C log²(2N) N^{-b_*},       (2)

where H'_n(0)=R(n)G_n=H_n(0) EXACTLY: relative deck transport n→s is G_n T(u)^* G_n*, then stable transport S(s) to0. The relative version R_x(x+n)G_n=H_n(x) is the same exact path at arbitrary base x. Comparing R(x+n) with R(x)R_x(x+n) via bounded path flatness and using (2) therefore gives for each bounded integer n

    R(x) H'_n(x) R(x)^*=H'_n(0)+O(ε_N).                  (3)

Here H'_n(x) is the same broken-loop orientation at x. These polygon comparisons can be seen as the difference of two stable/unstable quadrilateral paths after inserting the common deck G_n. No classical structural symbol precision is needed for (2)–(3).

Because L maps the two real eigenlines to themselves, exact stable/unstable clock covariance sends the chosen ordered broken path x→0 to Lx→0, preserving order. Hence on *unreduced* real lifts the exact relation is

    R(Lx) U(x)=U(0) R(x)                                (4)

up to the fixed scalar if transport is defined projectively. Let x'=Lx−n(x) in the chosen fundamental square. The actual one-step cocycle in that square uses deck-reduced map G_{n(x)}^* U(x); n(x) runs over a fixed finite set. By (2),(4),

    Q0 π(R(x)) = π(H'_{n(x)}(0)) π(R(x')) π(G_{n(x)}^*U(x)) +O_s(ε_N).   (5)

Exact signs reverse consistently if the clock convention uses L^{-1}; the finite set of n remains bounded. The density ρ_{j+1} is the exact transported field from ρ_j by this one-step physical map because F_{j+1}=C F_j. In (5) there is one bounded deck loop, not an independence approximation.

## 3. Averaging to the literal zero-fibre clock

Set σ_j=∫ π(R(x))ρ_j(x)π(R(x))^* dx, a trace-one matrix in the actual origin fibre. Each σ_j has op cap 1/r, since every density in the mixture has eigenvalues 1/r on its frame. From (5), Haar preservation of x↦x', (3), and (1) on the finite deck list,

    ||Q0 σ_j Q0^*−σ_{j+1}||₁ ≤ C_s(√δ+ε_N),          (6)

uniformly in j<T_N. For clarity use integral of trace norm and select n(x) among finitely many values: each contribution ≤its full-base integral, so no base-dependent test-label exchange or pointwise uniformity is needed; error from replacing unitary in density by op-close unitary is ≤2 op error. This uses approximate invariance of the *clocked* frame under the bounded deck loops, not arbitrary superpolynomial winding comparability. Average σ=(1/T_N)Σ_{j=0}^{T_N−1}σ_j. Then

    ||Q0 σ Q0^*−σ||₁ ≤ 2/T_N+C_s(√δ+ε_N)=o(1/log N),
    ||σ||op ≤1/r,     S(σ)≥log r.                      (7)

Thus any extensive actual high-angle frame gives a genuine positive approximately invariant density on the **literal zero-twist** balanced physical tensor clock. It is not necessarily a projector and no real horizontal vectors were replaced by independent shores. This also supplies an origin-fibre state even when the frame began as a full Bloch-field object.

## 4. Actual structural sum constraint and entropy consequence

For each fixed integer b, (1) and (3) imply ||(π(H'_b(0))−I)√σ||F²=o(1), by positivity and trace testing (uniform average over clocked j). Prior native fixed-label ordinary Weyl/Husimi approximation of H_b(0) to calibrated structural character exp(2πi b·Y(x)) gives in each fixed tensor slot the corresponding signed structural character, with o(1) op error. Scalar phases cancel in the balanced representation (or fix the explicitly calibrated signed conventions). Along any positive Husimi limit ν of σ, fixed-symbol expectation converges, so

    ∫ |exp(2πi b·Σ_i ε_i Y(x_i))−1|² dν=0   for b=e1,e2.

Hence ν is supported on the true structural rank-one relation Σ_i ε_i Y(x_i)=0 in T² (with Y the actual nonlinear structural coordinate map), not an ordinary physical linear subtorus. TRACE2247 applies by (7), with entropy exponent s_ent≥1 if r≥cN. The actual structural-stratified entropy theorem in `native_structural_stratified_rank_entropy_cost.md` now applies directly to σ: any further proof of structural rank≥2 on mass greater than ≈3/4 would contradict (2) for the actual k=4 degree-two frame. The single relation alone permits s_ent≤2+tiny, and nonpair invariant self-joinings with one structural additive constraint need not vanish. This is a precise new bridge to actual zero-fibre entropy, not the missing second relation or a native signed trace evaluation.

**Audit boundary.** The exact deck convention H_n=S(s)G_nT(u)^*, n=s−u, was checked in `native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth.md` §§1–2. The relative unstable-then-stable prescription just above gives (2),(3) with the actual H_n exactly at the origin. The zero-fibre clock transformation (4) follows directly from exact cocycle covariance of real leaf transports, not finite-time approximation. The original high-angle band and pointwise rounding provenance are essential. Nothing here assumes a rate of fixed-N compact holonomy unique ergodicity or a smooth quantum structural conjugacy. Half/J₂/Sine2 remain open.

## Upgrade: full actual polynomial winding near-invariance in the origin fibre at the Heisenberg squared rate

Keep the origin-gauged exact pointwise frames V_j(x)=π(R(x))F_j(x). The vector version of (5), using (1) on the finite deck list and (3), gives without passing through trace distance

    (∫ ||Q0 V_j(x)−V_{j+1}(Lx mod Z²)||F²/r dx)^1/2 ≤ C_s(√δ+ε_N).        (8)

Here F_{j+1}(x') is the actual clock-transported ordered frame F_j(x), so there is no internal frame basis choice to realign. The deck H_n almost fixes each column in the averaged squared sense; finite n(x) selection costs at most a fixed sum as before. Telescoping along the base orbit, using Haar preservation to shift each integrated error, yields for every j≥0 in |j|≤T_N,

    ||Q0^j V_0(x)−V_j(L^j x)||_{L²_x(F/r)} ≤ C_s j(√δ+ε_N),

and similarly negative j by reversing the one-step relation. Because the V_j are nearly fixed by each bounded H_d(0) (by (1),(3)), exact all-clock covariance H_{L^j d}(0)=U0^j H_d(0)U0^{-j} implies

    ||(π(H_{L^j d}(0))−I)V_0(x)||_{L²_x(F/r)} ≤ C_d(1+|j|)(√δ+ε_N).      (9)

The same proof works with V_m in place of V0 whenever |m|+|j|≤T_N. This is a new way to transfer large origin labels without applying the bounded-base flatness estimate to those labels.

The exact publication-independent native source `native_one_sided_boosted_digit_library_access.md` (7), main fa83288b, gives for every fixed polynomial box |b|≤N^A a common boost L^J (J=O_A(log N)) and bounded integer digits d_j, j=0,…,M=O_A(log N), such that H_{L^J b}(0) is, up to scalar and op error O_A(log N ε_N), the ordered product H_{d_0}(0)…H_{L^M d_M}(0). Undo the common boost by exact clock covariance: H_b(0) is a product of H_{L^{j−J}d_j}(0) with the same op error. Scalar phases cancel under balanced π. By (9), all these factors separately have integrated norm defect O_A(log N (√δ+ε_N)) on the *same* V0(x); the product telescope needs no intermediate invariant frame. Therefore

    sup_{|b|≤N^A} ∫ ||(π(H_b(0))−I)V_0(x)||F²/r dx
          ≤ C_A (1+log N)^4 (δ+ε_N²)=N^{-1+o(1)}.       (10)

More generally V_m(x) obeys (10) uniformly in an interior clock range |m|≤T_N−C_A log N. A true test word of bounded or logarithmic length incurs only the squared length factor by unitary telescope. The same label law is evaluated at the literal zero fibre in (10), as distinct from the original pointwise Bloch-frame estimates. Given any prescribed finite mixture of test-label laws, integrate the average squared defect in (10); choose at least one x of no worse than twice that expectation for this single mixture. The pointwise frame V0(x) gives an actual origin-fibre orthonormal rank-r frame with the same near-Heisenberg defect against those tests, no label-by-label favourable x selection. This eliminates the need for a broad comparison H_b(x)≈H_b(0) for growing |b|.

For entropy states σ_j, (10) also supplies genuine one-copy first-design marginals: applying any broad origin test law from `all_base_design.md` (and taking a sufficiently high fixed power for q≪N^-D), the full rotated density differs on average in trace norm O(N^{-1/2+o(1)}). Tracing to one physical slot and using the first-design gives marginal I/N+o(1) in trace norm. This property persists under the interior clock average. Consequently the Husimi limit ν in §4 has each physical one-body marginal invariant area, and ∫Φ= s_slots·χ_area exactly (rather than only the uniform lower bound). The entropy deficit in the structural budget is now explicitly area-calibrated. Still only one signed structural relation is directly forced by (10), and the actual four-body coherent obstruction remains.
