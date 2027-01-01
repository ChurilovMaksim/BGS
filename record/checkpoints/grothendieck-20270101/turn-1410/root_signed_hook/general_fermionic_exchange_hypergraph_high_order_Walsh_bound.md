# A coverage bound for robust fermionic exchange cancellation with overlapping local factors

General supplement to the exact commuting transposition identity b794161a. Unlike a disjoint-factor hypothesis, this permits intersecting dependency sets. It is an abstract finite estimate, not yet native W6 locality.

On an exchange orbit identified with {−1,+1}^r, physical selection sign equals a constant times ∏_{j=1}^r ω_j. Suppose its weight is

    W(ω)=a_0 ∏_{e=1}^m (1+g_e(ω|_{S_e})),       |g_e|≤ε<1,
    S_e⊂[r],    |S_e|≤d,

where the sets S_e may overlap arbitrarily; constant factors are absorbed into a_0, which can vary across exchange orbits. Allow complex g_e. Assume m≤C_0 r, with constants d,C_0 fixed. Then

    |Σ_ω (∏ω_j) W(ω)| / Σ_ω |W(ω)|
       ≤ [Σ_(F⊂[m]:∪_(e∈F)S_e=[r]) ε^{|F|}]/(1−ε)^m
       ≤ (1−ε)^−m ∑_(j≥ceil(r/d)) binom(m,j) ε^j.           (1)

If a_0=0 the orbit contributes zero and the ratio is defined as zero.

Proof. Expand the finite product into F subsets. If the union of their supports omits a coordinate i, the signed average over that coordinate vanishes exactly. Every surviving term has magnitude of its average bounded by ε^{|F|}. To cover r coordinates with support size≤d needs at least ceil(r/d) factors. The denominator satisfies |W(ω)|≥|a_0|(1−ε)^m pointwise, which proves (1).

In particular for 0<ε≤1/2, using binom(m,j)≤2^m via the total number of subsets,

    ratio ≤ [2/(1−ε)]^m ε^{ceil(r/d)}
          ≤ (4^{C_0} ε^{1/d})^r.                             (2)

The coarser estimate is deliberate: fixed-degree local factors with ε=N^-ν yield exp(−(ν/d) r log N+O(r)), enough to overcome exp(O(r)) or modest exponential throughputs. Dependency sets need not be disjoint or have bounded vertex degree, only each factor involve at most d exchanges and their total size count be O(r).

If relative normalization on individual factors is unavailable, an additive version is exact: W(ω)=∏_e (a_e+g_e(ω)), |g_e|≤ε_e b_e, |a_e|≤b_e. Then |signed average|≤∏ b_e Σ_{covering F}∏_{e∈F} ε_e. This handles zeros, with no division by small phase factors. It yields an absolute weighted envelope estimate rather than relative cancellation.

For true native use one must exhibit a complete family closed under the commuting label exchanges, and a decomposition of the **literal** paired W6 weight with uniformly local small deviations. A first-order global relative estimate O(N^-1) does not imply a high-order bound: W(ω)=1+ε∏ω_j has each individual exchange difference at most 2ε but highest signed average exactly ε. Its perturbation touches all r labels, violating bounded d. This adverse example explains why higher-order localization of the scalar action and holonomy factors is essential.
