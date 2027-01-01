# Independent fixed-fraction radial kernel audit outline (pending final physical source)

This independently verifies the central analytic mechanism announced by relay at 16:29 EKB. It is an outline against the exact antecedent 2919f18e and actual fixed smooth atlas extension, not a certificate of any yet-unfrozen finite-fraction source. Its conclusion is for a canonical weighted open-flight selected family, not the full native law.

## 1. Rescaling actual chart Λ1 and first modulus

Let q,B be positive actual product-chart density and stable leaf scale in the smaller fixed cover, uniformly Λ1 and log-Lipschitz ω(r)=r log(e/r). Smooth anchor λ also uniformly Lipschitz. For fixed physical chart center define normalized functions q_δ(U,S)=q(u_c+δ U,s_c+δ S), B_δ similarly, on a uniformly bounded scaled rectangular domain (with a fixed enlargement). Set L_δ=log(e/δ). Then

    ||q_δ−q_0||_∞ + ||B_δ−B_0||_∞ ≤ C δL_δ,
    ||Δ_h² q_δ||_∞ + ||Δ_h² B_δ||_∞ ≤ Cδ |h|,
    ||Δ_h q_δ||_∞ + ||Δ_h B_δ||_∞ ≤ CδL_δ ω(|h|).

The estimates are uniform even when the pointwise base chart changes across the finite cover. They follow directly by scaling the Λ1 and ω modulus in 2919f18e. Products/positive inverse of finitely many uniformly bounded such functions retain small first and second moduli O(δLδ). A smooth composition preserves the bound by Taylor, since (δLδ ω(h))² ≤ CδLδ h. For composition with a C¹ Lipschitz map g with bounded log-Lip derivative (in particular the phase inverse below), compare g(x±h) with g(x)±Dg(x)h, errors O(hω(h)); applying the small first modulus gives O(δ Lδ ω(hω(h)))=O(δLδ h). Thus the small Λ1 seminorm survives the inverse phase change. No arbitrary max closure of Λ1 claimed.

For fixed unstable tuple U_i, with diameter extrema U_min/U_max fixed, the exact normalized diameter in anchor stable coordinate is D(S)=B_δ(U0,S)^−1 ∫_(U_min)^(U_max) q_δ(r,S)dr (u-coordinate width uniformly bounded). It is constant up to OδLδ, small Λ1 + first modulus uniform in the number of marks. With K0 smooth and λ actual scaled Lipschitz, anchor pulse p(S)=K0(λ(S)D(S))−K0(D(S)) has variation from p0:=p(S0), and scaled Λ1/ω norms, OδLδ. This holds even with tied unstable extrema; their ordering is independent of S. Anchor partition χ is a smooth physical bump at scale δ, composed with actual normalized product chart, hence scaled C^{1,Λ1} uniformly: derivative is product of scaled derivative of the smooth bump and the rescaled C^{1,Λ1} physical chart map. All variations used here are along stable S for fixed unstable tuple.

## 2. Absolute row Schur due to small *scaled* Λ1 remainder

Use smooth nonnegative gates a(U),b(S) supported in the fixed enlarged chart, equal1 throughout a central plateau large enough to hold all protected raw pulse marks and corners for every χ support; actual weights are ≤1 and choice of fixed enlargement makes protected raw coverage unchanged. Let K=Nδ². Gauge away pure unstable/stable terms from Q, use normalized Q=∫∫qδ. For h=U−V≠0, θ(S)=(Q(U,S)−Q(V,S))/h has derivative qbar(S)=∫_0^1qδ(V+th,S)dt positive uniform. Its inverse is C^{1,Λ1+ω} uniformly by prior proof. Stable integral of normalized kernel, times the original K, becomes a Fourier integral at f=K h with amplitude, up to harmless a(U)a(V),

    b(S(θ))² χ(S(θ)) p(S(θ)) · √(qδ(U,S(θ))qδ(V,S(θ)))/qbar(S(θ)).

χ,p omitted on nonanchor rows (equiv both 1). The ratio r differs uniformly from1 by OδLδ and has small first,second scaled moduli by positivity and previous closure (joint Zygmund midpoint/AM–GM gives sharper Oδ|h|, but not necessary here). Split amplitude as principal p0 b²χ composed with phase inverse, plus b²χ[p r−p0]. Both extend by zero in θ without endpoint jumps because b is compactly supported in the interior, with all derivatives at support endpoints zero. Principal uniformly C^{1,Λ1}, so integration by parts once and second difference of its derivative gives Fourier bound C min(1,|f|^-2). Remainder sup and Λ1/ω moduli OδLδ give Fourier bound CδLδ min(1,|f|^-1) by second differences. These bounds are uniform for all anchor unstable tuples. Additional actual row factors differ relatively O(ε_N) from exact classical, giving CK ε_N pointwise error (retained before cycle products). At h=0 use absolute bound CK, compatible below. Thus each true row obeys the common positive envelope

    W_K(h)=C K min(1,(K|h|)^−2)+C δ Lδ min(K,1/|h|)+C K ε_N.

Choose δ=(log N)^−2, ε_N=C(J/N²+δ^β/N+N^-2 logN+e^-cJ), J≪N. Then Kε_N=o(1), absolute Schur ∫ W_K(h) dh≤C[1+δ Lδ log K+Kε_N]≤C. For h≥c/q, pointwise W_K(h)≤Cq because both min terms bounded 1/|h| up to constants and error O1. This is the critical improvement over earlier unscaled Λ1 O(log K) Schur; no unsupported general rough FIO theorem is invoked.

For a relative cycle, diameter support imposes at least one adjacent edge |h|≥c/q. Sum q choices, delete marked edge using Cq, integrate remaining path with common W_K envelope; chart-color sum Oδ^-2. Thus all q physically admissible satisfy |Z_q| ≤ C^q q² δ^-2, including q growing. The bound also applies to the positive integrated cycle majorant for the abstract polymer theorem: no hidden operator signs and no need to change the stable-row support of defects.

## 3. Small off-diagonal HS tail for low q by smooth cutoff

For a nonanchor row, F_K(U,S)=√K a(U)b(S)√qδ exp(iKQ) with exact actual local scalar/density factors near1. Its Gram F_KF_K^* kernel is the actual row. Use even smooth mollifier radius ε=K^-α, 3/4<α<1, in the enlarged scaled chart, Q_ε=Q*ρ, q_ε=∂USQ_ε. Q is C^{1,logLip} uniformly; even mollifier yields ||Q−Q_ε||∞≤Cε² log(e/ε), q error ≤Cε log(e/ε), q_ε positive. Therefore

    ||F_K−F_{K,ε}||_HS ≤C[K^{3/2−2α}logK+K^{1/2−α}logK + K^{1/2}ε_N]
       ≤K^{-γ0}

for some fixed γ0>0, after decreasing exponent. True operator norm O(1) from absolute Schur just proved; smooth approximate op norm ≤O(1)+HS error. Thus their Gram kernels differ in L2(U,V)=HS by O(K^-γ0). For gap |U−V|≥c/q, smooth stable cutoff eliminates all boundary terms, derivative phase ≥c|U−V|, derivatives up to fixed m controlled by ε^-m. m integrations by parts give |(F_εF_ε^*)(U,V)|≤C_m K (K|U−V|ε)^−m. For q≤K^ν, 0<ν<1−α, choose a fixed sufficiently large m; then the off-diagonal smooth Gram HS is O(K^-γ0) uniformly q. Hence actual nonanchor row long-edge HS ≤C K^-γ0.

Cycle diameter forces two **distinct directed** edges at least c/q (walk min→max each way), at most one anchor. Select a nonanchor long edge for HS and another for pointwise delete (W≤Cq), sum q² choices. After deleting latter, path contains the HS edge; integrate free path endpoints toward it using W's uniform Schur, then bound L1 of its two-variable long-edge kernel by bounded-volume HS. Anchor row may depend on all unstable positions, but the common W envelope applies pointwise, so no independence or operator-product assertion needed. q=2 parallel opposite directed edges are distinct, one nonanchor. Result |Z_q|≤C^q q³ δ^-2 K^-γ0 for q≤K^ν, arbitrary fixed tuple, exact true scalar corrections included.

## 4. Fixed small η at the level of analytic pressure (not full density)

For t=p/N≤η sufficiently small fixed, use physical finite H exponent Σ_{q≥2} Z_q z^q/q and |u|,|v|≤Ct actual Beta probes, auxiliary |z|≤2. Low q≤K^ν contribution dominated by δ^-2 K^-γ0 Σ_{q≥2}q²(Cη)^q=o1; high q exponential tail of δ^-2 Σ_{q>K^ν}q(Cη)^q=o1. Thus log H-ratio=o1 uniformly up to p≤ηN. Cauchy on a larger disk yields weighted H ratio−1 and positive source-count/Euler coefficients o1. The physical exact direct Beta transform for **nonempty proper class only** must then give o(bp) per clock and normalized sum o(1) (unlike earlier gross O(bp) at shrinking t). This last finite transform requires exact no-constant verification in the frozen source, plus true light positive clock summation. Choose η<1/2 to stay direct (no reflection). Physical k≤p/d, d=√Nlog^a,J=√Nlog^b, a>b,a+b>1 ensures klogN/J=o1. Product chart gate plateau ensures original buffered raw pulse coverage exact; larger min d means raw divergence witness sqrt(N)log^β with β>1+a. Full fixed-fraction selected family is plausible with this analytic step. Unrelated primitive profiles, all-order unmatched complement, native density and Sine2 remain unproved. Await the relay's exact final source and independent physical/Beta/atlas audit before asserting complete selected theorem.
