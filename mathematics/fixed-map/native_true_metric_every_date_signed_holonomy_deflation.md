# Exact signed-similarity Lyapunov metric and every-date native holonomy deflation

**Scope.** This is a true positive multiplicative filter inside a similarity of the ACTUAL monitored transfer, not a perturbative insertion or replacement of its signed path weights. It follows from the actual all-horizon holonomy observability and local logarithmic recurrence. It can amplify the observability penalty at Heisenberg clocks to strength N/polylog N in an equivalent Hilbert norm. No o(N) signed trace estimate is claimed: the remaining low-penalty correlated modes, or an appropriate parity mechanism, must still be controlled.

Use exact U₂=Q⊗Q, K=P U₂ P on ran P, tape swap S commuting P and U₂. Existing native sources `native_exact_noncommutative_log_hyperbolic_survival.md`, `native_true_soft_core_signed_flux_and_chiral_index_boundary.md`, TRACE2617–2620 supply the stated signed conventions and holonomy word estimates. All norms below are on the literal finite matrices.

## 1. Strong local log metric on the complete aperture

Let M_i be the two actual mixed holonomy axis gates, SM_iS=M_i^-1. Their real odd smooth logarithmic cutoffs ℓ(M_i), combined along the fixed eigen-directions of the linear clock, give Hermitian A_u,A_s. Rescale both by the same fixed factor so ||A_i||≤1. Then S A_i S=−A_i exactly, and log recurrence orientation

    ||(U₂* A_u U₂−λ A_u)P||+||(U₂* A_s U₂−λ^-1 A_s)P|| ≤ η_N,

where λ∈(5,6), η_N=C τ N^-b0 log² N, b0>.99 (or the certified common exponent from the actual fixed-mark and separator bounds), Nη_N²=o(1).

For clarity why the recurrence holds on the FULL ran P and not only its soft core: actual aperture radius 4096τ and the ordinary axis phases are inside the 10^-6 chord, with H−G≤400τ and fixed commutators controlled by the prior near-inverse-dimension estimates. The spectral separation cutoff with radii 10^-6,2·10^-6,3·10^-6 gives bad tails for the original M_i on P bounded by the fixed inverse-power error. For auxiliary q(M_i) real logarithm divided by 2π on chord≤3·10^-6, supported through 4·10^-6, norm≤10^-6, transformed M_i'=U₂* M_i U₂ is actual-op close to M_1^a M_2^c, |a|+|c|≤7. Signed-power telescope and BCH yield ||(M_i'−G')P||≤Cη and ||[M_i',G']||≤Cη for G'=exp(2πi(aq(M1)+c q(M2))), whose entire chord ≤2π·7·10^-6<.001. Smooth cutoff zero on chord≤.001 and one on chord≥.005, expanded in fixed Fourier powers, has ||χ(M_i')P||≤Cη by commuting G'^j through the difference and using each power telescope. Apply the maintained noncommutative log recurrence to P with these original and transformed tails. This establishes the uniform claimed recurrence. Constants concern the literal fixed tiny coupling, not a limit τ→0.

Let F=A_s²−A_u², ||F||≤1, θ=1/2000 and G_P=P(I+θF)P as operator on ran P. Then (1−θ)I≤G_P≤(1+θ)I and exact [S,G_P]=0. For v∈ran P put w=U₂v, y=Kv=P w, g=(I−P)w, E=||A_u v||²+||A_s v||². The op recurrence, square expansion and Young give

    <Fv,v>−<Fw,w> ≥ E/3−6η_N²||v||²,
    ||Fw|| ≤7 sqrt(E)+2η_N||v||.

The projection energy difference for ambient I+θF is

    ||g||²+θ[2 Re<Fw,g>−<Fg,g>]
      ≥ (1/2−θ)||g||²−196θ² E−16θ²η_N²||v||²,

by two separate Young bounds with ||g||²/4 each. Consequently the exact one-step inequality on P is

    G_P−K* G_P K ≥ (θ/6) C_log +(1/3)D−7θ η_N² I,
    C_log=P(A_u²+A_s²)P, D=P U₂*(I−P)U₂ P.

Take T=G_P^{1/2}, K̃=TKT^-1, C'=T^-1 C_log T^-1. With ε=7θη_N²/(1−θ), drop D to get K̃*K̃≤(1+ε)I−θ C'/6. In particular W=(I−θ C'/(6(1+ε)))^{1/2} is invertible, V=(1+ε)^-1/2 K̃W^-1 an actual contraction. Since T commutes S,

    Tr(S K^h) = Tr(S K̃^h) = (1+ε)^{h/2} Tr(S(VW)^h).

The factor is exact, tends to 1 at h∼N. Do not convert this multiplicatively tiny scalar into an additive o(N) error without a prior O(N) signed trace bound. This is every-date strong local log filtering of the actual transfer.

## 2. General discounted observability-to-metric lemma

Let K be any finite contraction and S a commuting symmetry. Let 0≤C≤I commute with S and assume for EVERY integer H≥1 the observability estimate

    Σ_{0≤t<H} (K*)^t C K^t ≤ L(1+H δ) I,

L≥1, 0<δ<1. Set r=1−δ, B_r=Σ_{t≥0} r^t (K*)^t C K^t. Absolute operator convergence follows by contraction. Abel summation and the all-H bound give

    B_r=(1−r)Σ_{H≥1} r^{H−1}Σ_{t<H} K*^t C K^t ≤2L I.

Exact r K* B_r K=B_r−C. Thus G=I+B_r/(2L), I≤G≤2I, [S,G]=0 and

    G−K* G K ≥ I−K*K+C/(2rL)−δ/r I.

Equivalently, with T=G^{1/2}, C'=T^-1 C T^-1, K̃=TKT^-1,

    K̃*K̃≤r^-1 (I−C'/(2L)).

Set R=(I−C'/(2L))^{1/2}, V=√r K̃ R^-1 contraction. Then exact Tr(S K^h)=r^-h/2 Tr(S(VR)^h). If L=polylog N, Nδ=o(1), the scalar is 1+o1 and every true date has positive penality factor of strength 1/polylog N. This is an elementary finite discounted Gramian identity; not claimed to be a new abstract control-theory discovery by itself. Its useful new application is the actual native broad holonomy penalty with an all-H estimate, not the invention of a Gramian.

## 3. Actual all-H broad penalty input

Use C=P C_B P for the genuine positive broad mixed holonomy defect walk (0≤C≤I, S-commuting), as controlled by the exact prior trajectory estimate and bounded-digit boost. The earlier finite-horizon proof extends to ALL H: the noncommutative two-sided log Green bound (source (2)) holds for arbitrary H≥2J, J=C log N fixed to make λ^-2J≤N^-2b0; normalize arbitrary initial x and choose static central gauge. Fixed-digit defect costs C(D+Hδ)||x||² by finite word products and fixed mark multiplicativity. The boosted-word squared telescoping (source (11)) uses J_boost,M=O(log N) fixed by the polynomial label box, not by H. Sum each loss at most its lag times, with the Cauchy length factor. Undo the boost by comparing U₂^J X_t to X_{t+J}; extra norm ≤2√(J Σ_{s=t}^{t+J−1}||g_s||²), sum squared ≤4J² D. Include common margins J+M+J_boost+2 on both ends; excluded O(log N) dates cost at most O(log N)||x||² because C≤I and K contraction. Shorter H are trivially bounded by that same margin. Thus

    Σ_{t<H}<C K^t x,K^t x>≤L_N(1+H δ_N)||x||²
    δ_N=λ^-2J+η_N²+N^-2b, L_N=polylog(N), Nδ_N=o(1),

with the fixed already certified exponents. The independent all-H audit checked the margins and boost loss; no estimates at H∼N alone are substituted into an infinite sum. The exact metric from §2 therefore gives a broad positive filter on every actual date with diverging integrated strength N/polylog(N). This does not reassign the actual relative phases or replace K by U₂ with a sharp mask.

## 4. Bilateral exact factor and heat trace majorization

For a penalty satisfying §2, replace C with C+K*C K and adjust constants L (or divide by two first to retain ≤I). Its all-H sum is bounded by the original bounds for H and H+1. The Gramian gives for some a≥c/L, ε=O(δ), after the corresponding similarity,

    K̃*(I+a C')K̃ ≤ (1+ε)I−a C'.

Both sides yield the exact bilateral representation

    K̃=(1+ε)^{1/2}(I+a C')^-1/2 V (I−a C'/(1+ε))^{1/2},

V a contraction, all factors commute with S where the original inputs do. This adds a simultaneous output penalty, no reverse clock assumption. One may analogously choose finitely many shifted penalties. The local G_log and broad Gramian can be averaged into a single uniformly equivalent S-commuting metric with both penalties and true aperture loss.

By exterior powers, for every k the product of the leading k singular values of K̃^h is bounded by (1+ε)^{hk/2} times the product over increasing eigenvalues c'_j of C' of [(1−a c'_j/(1+ε))/(1+a c'_j)]^{h/2}. Log weak majorization then yields for fixed p>0

    ||K̃^h||_p^p ≤ (1+ε)^{hp/2} Tr exp(−c p a h C').

The uniform equivalence G≤2I (or fixed factor for the combined metric) gives c'_j≥c_j(C)/2 by min-max. In particular |Tr(S K^h)|≤||K̃^h||_1 satisfies a true normalized-metric heat-trace upper at h∼N, rate a≥c/polylog N. This is materially stronger filtering time than a small external insertion, but an unsigned heat trace cannot itself evaluate the tape-swap sign. In particular replacing this upper bound by heat *supertrace* is invalid for arbitrary contractions V (e.g. V=S, odd h converts canceled ± signs to positive). Remaining task: actual o(N) heat trace or a sign-sensitive pairing/transport using additional native structure.

Independent reconciliation analytic PASS on full-aperture log operator recurrence with cutoff constants, projection Young and exact parity, all-H boosted broad defect estimate, Abel Gramian and exact factorization. No native Half, J₂, Sine₂ closure.

## 5. Removal of the normalized curvature insertion obstruction

This is a particularly useful consequence for the actual mixed commutator marker. Let B_b,B_c be genuine mixed four-leg holonomies and take a scale δ=N^-α, η<α<1/2, in the established principal-log near-identity commutator range with marker norm O(N^η). Define

    W=(2π i δ)^-1 log[B_b,B_c],

Hermitian (the scalar convention is the actual curvature source). Exact word telescoping on any fixed vector gives

    ||([B_b,B_c]−I)x||≤2(||(B_b−I)x||+||(B_c−I)x||).

The principal logarithm is bounded pointwise by C times chord on the controlled arc, so ||W x||²≤Cδ^-2(sum of squared defects). The actual all-H uniform polynomial label bound from §3 then gives

    Σ_{t<H}||W K^t x||²≤L_curv(1+H δ_err)||x||²,
    L_curv=C δ^-2 L_N, N δ_err=o(1).

The lemma §2 applies also to positive C=W² not initially ≤I: H=1 bounds its operator norm by (1+δ_err)L_curv; the Abel bound remains B_r≤2L_curv, and increase L_curv by a fixed factor if needed for strict positive inverse. If C does not commute S exactly use C_sym=(C+S C S)/2, whose all-H bound is unchanged because K commutes S; C≤2 C_sym. Thus actual every-date W² penalty has coefficient cδ²/L_N, with cumulative Heisenberg strength Nδ²/L_N→∞ whenever α<1/2. This removes the earlier requirement α<c*/2 (where c* was the very tiny mixed Frobenius defect exponent) imposed by an externally inserted weak filter. No assumption of the curvature marker being positive is needed; its square is positive.

Moreover for true broad mixed gates E_l and any x,

    ||W E_l x||²≤2||W x||²+2||W||²||(E_l−I)x||².

Hence the positive average C_W=E_l [E_l* W² E_l], symmetrized by S if needed, obeys the same all-H estimate at cost L_N(δ^-2+N^{2η})=O(δ^-2 L_N) since α>η. The exact metric-bilateral factor therefore enforces the entire broad mixed conjugate curvature family at this diverging cumulative strength. A fixed finite list is handled by adding penalties and costs. Word conjugates can be treated by telescoping their defects (length-squared cost for deterministic words), within the stated budget; no uncontrolled number of constraints is inferred.

In particular the prior amplification bottleneck is genuinely removed by a true equivalent metric on K, rather than a heuristic filter or discarded signed term. The remaining problem is actual low-spectrum multiplicity of these collective curvature penalties, or their parity-sensitive transport. A finite singular marker alone can fail, and the complete broad orbit need not expand from one-copy design alone; actual native collective gap must enter. The abstract product/tensor adverse families discussed in the previous checkpoint do not satisfy the literal native geometry. Independent reconciliation analytic PASS on log normalization, unnormalized Gramian, symmetrization and broad conjugate estimate.

Independent finite controls for §1–4 reported by reconciliation: 194 parity-preserving hyperbolic/perturbed chains with true masks (all PSD defects and factor, signed trace error≤2.8e−17), 200 nonnormal parity block Gramian cases (Stein solves, max signed trace error≤4.83e−15). Exact scalar prefactor is retained.

## 6. Near-identity metric variant

Scale the normalized Gramian coefficient by ξ_N ∈(0,1], e.g. G=I+ξ_N B_r/(2L_c) instead of I+B_r/(2L_c). The same exact computation gives G−K*GK≥D+c ξ_N C/L_c−O(ξ_N δ_err)I. All bilateral and exterior bounds scale a by ξ_N and scalar loss by ξ_N; moreover ||T−I||op=O(ξ_N), and using the explicit factor formulas the normalized contraction V differs from K in op by O(ξ_N) (because a||C'||=O(ξ_N)). For curvature take η<α<1/4 and 1/2<ρ<1−2α, ξ_N=N^-ρ. Then the metric and its normalized factors are o(N^-1/2)-close to the original at one step, while cumulative h a∼N^{1−ρ−2α}/polylog→∞. This variant can preserve suitably robust short-window geometric estimates; it does not license spectral comparison of long powers by triangle inequality. Fundamental worker finite independent 500 local chain and 500 nonnormal unnormalized PSD Gramian controls passed; reconciliation additional 200 random parity-symmetric commutator/curvature-averaged bilateral/heat cases and exact signed trace checks passed. The half-clock target remains open.
