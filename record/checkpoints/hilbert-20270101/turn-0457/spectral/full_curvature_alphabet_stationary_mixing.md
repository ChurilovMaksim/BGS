# The full rank-one curvature alphabet loses its stationary memory in total variation, down to the actual Ward-error exponent

**Claim.** Use the genuine four signed Wilson-curvature observations on the putative Heisenberg horizontal frame and the *same* two-record posterior-resampling kernel K as in `holonomy/native_occupied_curvature_exchange_expander.md` (SHA-256 `66de4411e9de1e617e00b6f3ac7ac6eb30e87c022340993224362887862c7172`, called Q). For every fixed 0≤λ<2/5, w=N^(−λ), the alphabet may have **all q=N target eigenvectors**, including measurable refined labels in repeated eigenspaces, or any of Q's fixed-rank quantiles q≤N. At stationarity B₀∼μ, for some L=N^o(1) and every later date,

    TV(law(B₀,B_L), μ⊗μ)  ≤ N^(−4/5+2λ+o(1)),
    I(B₀;B_L)             ≤ N^(−4/5+2λ+o(1)).                              (1)

These are *all* two-time events, not just separable products of bounded tests or a relative deficit from log N bits. In particular any starting event of stationary mass p≥N^(−4/5+2λ+ε), fixed ε>0, loses its bias to TV at most N^(−ε+o(1)) after this many steps. This includes the genuine positive rare charge threshold whenever it is a union of the selected labels and satisfies the stated mass bound. For a varying threshold subset not labeled consistently by those bins, this last conditional inference is not asserted. At full rank-one resolution, arbitrary subsequent fixed grouping or forgetting artificial tie tags can only improve the comparison. The chain resamples the *actual* occupied base at each transition, then forgets it; it does not hold a base frozen. Two posterior comparison draws are not two independent physical evolutions. This does not claim mixing of the unmeasured BGS map.

**Setting.** Each base's local target PVM has the same normalized rank π_b for a named label b, sums to the identity and commutes with the genuine curvature. The other disjoint reader A is as in Q, the other record is O=X_i+X_j+w Z with the specified compact scalar comparison density. K is the fixed equal mixture of the conditional resamplings given (x,A) or (x,O), as in Q §1. It is μ-reversible and positive, also if some μ_b vanish (work on the actual support). The one-leg square-root marginal estimate and Hermitian two-reader obstruction hold uniformly in this experiment as in Q. Put δ=d²+ω²/w², where d²=N^(−1+o(1)), ω²≤N^(−4/5+o(1)). Introduce κ=N^(−o(1)) for the uniform strength of the two-reader estimate: the assertion that each fixed b>0 admits c_b N^(−b) is equivalent by a slow diagonal choice to a single such lower sequence. One may enlarge a harmless fixed constant or reduce κ below 1. No mixing estimate retaining every *starting* label is claimed when qδ is large.

## 1. The key input is a uniform weak inequality for cuts, not an N-dependent sup-norm cost

Summing the Q §2 square-root marginal comparison over all mutually orthogonal P_b(x) gives

    Σ_b (√μ_b−√π_b)² ≤ C d².                                              (2)

Indeed for each b compare the two integrated Frobenius vectors P_b(x)√ρ_j(x) and a_x P_b(x)/√N. Their norms are √μ_b and √π_b; after squaring, their squared differences sum to at most the integrated full Frobenius error. This also covers zero occupied weights. The same norm inequality applies to a whole chosen union T and its complement. In particular π(T)≥μ(T)/2−Cd² and 1−π(T)≥(1−μ(T))/2−Cd².

For an arbitrary fixed subset of named bins T, apply Q's two-reader/Hellinger argument to f=1_T−π(T). Its sup norm is ≤1, independent of π(T) or its smallest atom, so the two-reader penalty and smoothed-complement error are ≤Cδ, **not qδ**. The first loss is its exact conditional variance; the second is at most twice its conditional variance plus 24ω²/w². By Q (1), with Q(T,Tᶜ)=Σ_{b∈T,c∉T} μ_b K_bc the stationary flow,

    Q(T,Tᶜ) ≥ κ min(μ(T),1−μ(T)) − Cδ.                                    (3)

Here the normalized one-body variance is π(T)(1−π(T))≥min(π(T),1−π(T))/2, and (2) justifies changing the smaller weight. This tests each cut on the *same* physical kernel; there is no union of q error sets.

## 2. A giant reflected expander from (3)

The finite argument works for any reversible positive transition matrix. Write h=κ/8 and start with no deleted vertices D. In the remaining set S remove any nonempty T⊂S of mass ≤μ(S)/2 having Q(T,S∖T)<h μ(T), as long as such a subset exists; otherwise stop. This is purely a proof comparison, not a modification of K in (1). At each step

    Q(D∪T,(D∪T)ᶜ)
       = Q(D,Dᶜ) + Q(T,S∖T) − Q(D,T)
       ≤ h μ(D∪T).                                                        (4)

In particular if μ(D)≤1/4 before one step, then the new union has mass v≤(1+1/4)/2=5/8; thus min(v,1−v)≥3v/5≥v/2. Comparing (3) and (4) gives v≤Cδ/(κ/2−h)≤C'δ/κ. For C'δ/κ<1/4 this inductively bounds the **entire** union, independent of q, the number of cuts and which cut was removed. The finite procedure ends with μ(D)≤C'δ/κ. The residual S may contain tiny occupied labels; that will not affect the stationary conclusion.

Reflect exits to D as self-loops in S, writing K_S(b,c)=K(b,c) for b≠c in S and K_S(b,b)=K(b,b)+K(b,D). Its stationary law is μ_S=μ(·|S); it is positive since its quadratic form is the restricted positive form of K plus a nonnegative diagonal. All sets of at most half μ_S mass now have relative conductance ≥h. For completeness its L² gap is at least h²/2: for any nonnegative u supported on at most half that mass, layer cake on u² gives Σ_{bc}μ_S(b)K_S(b,c)|u_b²−u_c²|≥2h E u². Cauchy with u_b+u_c bounds the left side by (2𝔈(u))^(1/2)(4Eu²)^(1/2), with 𝔈(u)=½Σμ_SK_S(u_b−u_c)². Thus 𝔈(u)≥h² Eu²/2. Split any real f at a weighted median into positive and negative parts, each with support of mass ≤1/2. The sum of their squared differences does not exceed those of f. Since E(f−median)²≥Var(f), the claim follows. A singleton S is already stationary and needs no gap assertion.

For L steps from μ_S, positivity and the spectral theorem give

    TV(law_S(B₀,B_L), μ_S⊗μ_S)
       ≤ (1/2) Σ_b μ_S(b) μ_S(b)^(−1/2) (1−h²/2)^L
       ≤ (√q/2) exp(−h²L/2).                                               (5)

This does not require a separate lower bound on each starting mass. To transfer back, couple the initial μ and μ_S by agreeing whenever the former starts in S (if it starts in D, draw anew from μ_S). Run K and its reflected version together up to their first attempted exit; K then enters D and K_S stays at the old vertex. Conditional stream construction gives each chain the desired law. By stationarity the probability that the *original* visits D by time L is ≤(L+1)μ(D). Also TV(μ⊗μ,μ_S⊗μ_S)≤2μ(D). Consequently

    TV(law(B₀,B_L), μ⊗μ)
       ≤ C (L+3)δ/κ + (√q/2) exp(−h²L/2).                                 (6)

Choose L=ceil(20 h^(−2) log(2N))=N^o(1). Since q≤N, the second term is <N^(−8) and the first is N^(−4/5+2λ+o(1)). At every later time use Markov contraction on the second coordinate of both laws, *not* the growing union bound. There are finitely many bins and no asymptotic substitution of time-ordered physical gates.

## 3. Information, conditioning, and what the exponent measures

Write θ for the distance in (6). Joint endpoint law and μ² have identical marginals. On at most q² pairs, distributions at distance θ admit a coupling disagreeing with probability θ (match their pointwise minimum). Conditional on one sample, the other has entropy at most h₂(θ)+θ log(q²), by revealing the disagreement indicator and, if needed, its actual value. Comparing the two entropies in both directions gives I(B₀;B_L)≤h₂(θ)+2θlog q, which proves (1); zero threshold also follows by continuity. The identity θ=Σ_b μ_b TV(K^L(b,·),μ) gives the advertised conditional bound θ/p and, by Markov, TV(K^L(b,·),μ)≤N^(−s) except on occupied mass ≤θN^s. With q=N, μ is close in Hellinger and hence TV to the uniform π; its initial entropy is (1−o(1))log N, yet its residual mutual information tends to zero absolutely.

The δ term need not buy worst-case mixing from every one of q tiny labels. For uniform π=μ on q vertices with m isolated labels and instantaneous mixing on the remaining q−m, m/q≤1/4, the kernel is positive. Its Dirichlet form for centered f obeys 𝔈(f)≥Var(f)−[m/(q−m)]||f||∞²: the conditional means on the m singleton cells carry at most (m/q)||f||∞² and the complement mean is at most [m/(q−m)]||f||∞. Yet those rows never mix; their stationary mass m/q forces TV(law(B₀,B_L), μ²)≥(m/q)(1−1/q) for every L. Thus stationarity/allowing rare exceptional starting labels is essential on the abstract input and linear dependence on δ has a genuine obstruction. This comparison need not arise from physical curvature. Neither giant reflected expansion nor occupied-label decorrelation proves F₂=o(N), t₃=o(p), signed Half or Sine₂.
