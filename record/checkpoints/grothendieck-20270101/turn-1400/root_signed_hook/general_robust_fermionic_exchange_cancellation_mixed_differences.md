# Robust fermionic exchange cancellation via commuting mixed differences

Finite general theorem for nonconstant pair weights. It extends exact relative-permutation cancellation to approximate or heterogeneous physical connectors **only when the stated local mixed-difference bounds actually hold**. This is a general discrete algebraic mechanism, not a native BGS estimate by itself.

Let σ,τ∈S_k, π=σ^-1τ, and fix selected sets A,B with σ(A)=A and τ(B)=B. Let Ω be the set of allowable σ, with τ=σπ. Define s(σ)=(-1)^{c(σ|A)+c(τ|B)}. Let W(σ,τ) be any complex amplitude; it need not depend only on π. A mask is allowed if invariant under the exchanges below (in particular any function of A,B,π and fixed labeled durations).

Choose r disjoint transpositions q_j of target labels, each contained in A∖B or B∖A, and let T_j(σ,τ)=(q_jσ,q_jτ). They are commuting free involutions of Ω preserving both constraints and π. Every one changes the sign s exactly once. For arbitrary W,

    Σ_(σ∈Ω) s(σ) W(σ,σπ)
      = 2^(-r) Σ_(σ∈Ω) s(σ) [(I−T_1)…(I−T_r)W](σ,σπ).   (1)

Proof: change variables by T_j in the sum; sign reverses, so the sum of s·(I−T_j)W is twice the original. Iterate, using commutation. Equivalently, on each exchange orbit one takes the highest Walsh coefficient of W. No approximation or bound on W is implicit.

Suppose W decomposes into finitely many factors indexed by a dependency set E, W=∏_(e∈E) W_e. Suppose that for each j there is a subset E_j⊂E of factors affected by T_j, and these subsets are pairwise disjoint; all other factors invariant under all T_j. Put G_j=∏_(e∈E_j)W_e, G_0=∏_(e∉∪E_j)W_e. Then

    [(I−T_1)…(I−T_r)W](σ)=G_0(σ) ∏_j (G_j(σ)−G_j(T_jσ)).  (2)

Indeed because each T_j leaves all other factors unchanged, the full difference factorizes without cross terms. Thus if for every j and σ,
 
    |G_j(σ)−G_j(T_jσ)|≤ ε_j [|G_j(σ)|+|G_j(T_jσ)|],

then on each exchange orbit, summing absolute values and dividing by 2^r in (1) gives

    |Σ s W|≤ (∏_j ε_j) Σ |W|.                                 (3)

To check the last normalization, write each orbit's amplitude as G_0∏ G_j(ω_j); its signed sum is exactly ±G_0∏(G_j(0)−G_j(1)), and its absolute mass is |G_0|∏(|G_j(0)|+|G_j(1)|). This remains valid with vanishing factors, no relative division necessary.

If the dependency graph on candidate disjoint exchanges has maximum degree d (edge when their affected factor sets intersect), a greedy independent set contains at least r/(d+1) exchanges. A bound ε≤ε_0<1 then gives suppression ε_0^{ceil(r/(d+1))}; ε_0=N^-ν gives strong exp(−c r log N) damping even when the unsummed signed sector has an exponential absolute mass. The exchanges in the independent set are still disjoint as label maps. If factors cannot be localized, (1) holds without (2)–(3), and an actual uniform mixed-difference estimate is necessary. A first-order approximation |W(Tσ)−W(σ)| small does NOT imply a product of r small factors.

The argument applies without change to any product of permutation groups over colors or charts, exchanging only labels of a common color. Thus exact invariance deletes selected mismatches ≥2 on any one shore within any individual color; approximate local exchange permits a quantified robust version for each color. It does not assert that physical stable/unstable holonomy, exact action, source-recovery or finite W6 weights possess this locality. That is the mathematical problem for a full native application. This general formulation identifies precisely the missing higher-order quantitative invariance, rather than assuming a small scalar relative error controls signed mass.
