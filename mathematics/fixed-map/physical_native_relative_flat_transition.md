# Native flat and block-flat transitions in the actual relative clock bases

Registered scope: **BGS-TRACE-927**.

Main input: the independently verified relative near-clock theorem at the end of [TRACE-925](physical_native_relative_deck_clock.md). Let N≥7 be odd, t=τ=10^-80, U=U_0(t) the actual pinned one-step, and C=C_r=V_r(t)U^* one of the three exact relative unitaries in the chosen microscopic gauges. The three centre labels d=(S^T−I)r are (1,2), (1,1), (2,3) in the repo ordinary Fourier convention W_vW_u=e^(−πi[v,u]/N)W_(v+u). Let ψ_j be its adjacent eigenbasis, cyclically ordered. The result below concerns transition amplitudes in these bases, not eigenphases of U or the scalar long form factor.

## Statements and normalization

For D=U C U^* put d'=S^T d and for D=U^* C U put d'=L^T d. For the other relative unitary C_{r'} take D=C_{r'} and d'=d_{r'}. Let a be the centred representative modulo N of −[d,d']; here N is odd. For forward U the unwrapped shifts are 4,−2,2 and for U^* their negatives. For distinct relative clocks the shift is ±1. Thus gcd(a,N)=1 for every odd N; the proof actually only uses a≠0 and |a|≤4. Using the centred representative handles N=7 where unwrapped ±4 has shortest representative ∓3. For every eigenstate η of D, in the C basis, every cyclic block I of |a| consecutive labels satisfies
    |Σ_{i∈I}|⟨ψ_i,η⟩|² − |a|/N| ≤ (6×10^34 |τ|) max_i |⟨ψ_i,η⟩|²,
    max_i |⟨ψ_i,η⟩|² ≤ |a|/((1−6×10^34|τ|)N) < 5/N.              (1)
For D=U C U^* take η=Uψ_j, giving column block-flatness and entrywise upper bound for the actual U in the actual C basis. D=U^* C U supplies the same row block-flatness (its |a| agrees). V_r=C_r U has exactly the same squared matrix moduli as U in that C_r basis, since C_r is diagonal. For D=C_{r'}≠C, |a|=1, and both bounds give
    |⟨ψ_i^r,ψ_j^{r'}⟩|²=(1+ε_ij)/N,     |ε_ij|≤10^36 |τ|.
Thus the three actual relative-clock bases are nearly mutually unbiased, uniformly in dimension. This says nothing by itself about high signed correlations of the amplitudes.

## Exact lifted Taylor bounds and twisted fourth commutator

All Fourier labels in this proof are kept lifted; no alias reduction occurs in an estimate. A Weyl W_k always has unit norm, and its exact multiplication phase is used before any descent. Let q=1100|τ|. For C, the exact cover formula C=W_(−r)Ad_(exp(iNτ Op g))W_(S^T r), the sum of absolute Fourier coefficients at Taylor degree h is ≤q^h, and every such label is d plus an offset of ℓ¹ length ≤9h. This is the near-clock proof: |S^Tr|₁≤6, insertion multiplier total ≤324π j at the j-th step, factorial cancels. Its degree-zero coefficient has modulus one. The cover result restricted to H_0 is integral-labelled, still exact with the same absolute majorant.

For forward D=Ad_U C, the initial degree h labels after Ad_M have centre d' and offset length ≤63h since ||S^T||_(1→1)≤7; |d'|₁≤29<35. At extra kick degree j, the product of shifted multiplier sums divided by j! is at most
    binom(7h+3+j,j) q^j,
because |d'+offset|+9ℓ≤9(4+7h+ℓ) at extra stage ℓ and the remaining constant 324π<1100. Summing for n=h+j≥1 gives an absolute degree-n mass ≤(n+1)2^(7n+3)q^n ≤8(256q)^n and offset length ≤63n. For D=Ad_(U^*) C the extra kick precedes Ad_(M^*); the same estimate holds, because the initial pre-kick length ≤5+9h≤9(4+7h), and the final L^T factor costs at most 7 in the offset. The centres d'=L^T d have |d'|₁≤29 (in fact ≤3), and phase changes do not affect total absolute mass. For D=C_{r'} the same majorant is immediate. Degree zero again has modulus one in all cases. These absolutely convergent signed series represent the unchanged matrices (finite operator equality by exponential uniqueness); adding any aliases after the bound cannot increase the operator norm.

Put ω=e^(−2πi[d,d']/N) and ℒ(X)=CX−ω X C. At stage k before the next commutation the current centre is d'+k d. For lifted factors W_(d+b) and W_(d'+k d+c), the two terms in ℒ have identical final label and combined coefficient multiplier of absolute value at most
    (2π/N) (|[d,c]|+|[b,d'+k d]|+|[b,c]|).
Indeed their phase ratio is e^(−2πi[d+b,d'+k d+c]/N), and the central phase [d,d'+k d]=[d,d′] cancels against ω. This inequality is for the exact phase regardless of a possible modular wrap. Along four multiplications using total perturbation degree n across the initial D and the four C factors, all offsets |b|₁,|c|₁≤63n. For 0≤k≤3, |d|₁≤5 and |d'+kd|₁≤44, so the multiplier is <45000 n²/N (n≥1). At n=0 it is exactly zero in the first step, hence in all later terms. The phase ordering is fixed and only individual combined multipliers are majorized; there is no factorization of actual coefficient sums across words.

At total degree n the product of the five absolute input coefficient masses per composition is ≤8^5(256q)^n, and the number of degree compositions is binom(n+4,4)≤625n^4. Thus
    ||ℒ^4(D)||op ≤ (8^5·625·45000^4/N^4) Σ_{n≥1} n^12 (256q)^n < 10^33 |τ|/N^4.
Here n≤2^(n−1) and 256q≪1 imply the sum is ≤2·256q. The displayed constants are generous. The same argument gives O_p(|τ|/N^p) for each fixed p with a p-dependent constant and a finite higher n power; no growing-p estimate is claimed.

In the C eigenbasis ℒ multiplies entry (i,j) by λ_i−ω λ_j. If k=i−j−a mod N in the centred representative and k≠0, the near-clock gaps imply circle distance of θ_i−θ_j−a/N from zero at least [(1−ε)|k|−ε|a|]/N for ε=10^6|τ|. This follows by comparing θ_i with θ_(j+a) via the shorter cyclic label distance (both intervening geometric arcs contain at least |k| spacings), and comparing θ_(j+a)−θ_j with a/N using the exact lifted sum of |a| gaps. Chord distance is at least 4 times circular turn distance, hence |λ_i−ω λ_j|≥2|k|/N. Therefore
    |D_ij| ≤ 10^33 |τ| / |k|^4,   k≠0.                                  (2)
In particular the off-a-shift row and column absolute sums are each ≤3×10^33|τ|. Also
    Σ_(δ≠a) |δ| sup_j |D_(j+δ),j| ≤ 12×10^33 |τ|,
where δ ranges over centred displacements: |δ|≤|k|+|a| and 2ζ(3)+8ζ(4)<12. These separate row, column and weighted statements include wrap and are uniform in N.

## Signed current on the exact cyclic basis

Let Dη=λ η, |λ|=1, and write x_i=⟨ψ_i,η⟩, normalized ordinary vector square sum=1. Put T_ij=Re(λ^(−1) bar x_i D_ij x_j), a real signed edge value from j to i. Both its row and column sums are exactly |x_i|² or |x_j|², respectively: use Dx=λx and x^*D=λx^* for the unitary D. Positivity is neither true nor needed. Route each edge along the shortest signed cyclic displacement from j to i; odd N gives unique centred displacement, and zero displacement contributes no current. The signed sum crossing a cut (k,k+1) is J_k. Its discrete divergence is exactly the difference of row and column masses, hence zero and J_k is constant over all N cuts. This is true on the actual finite circle, without a periodic extension of D whose unitarity would need separate proof.

Put M=max_i |x_i|. For the dominant displacement a, a cut is crossed by exactly |a| such edges, all with sign σ=sgn(a); their endpoints on the receiving side form one |a|-label block I_k. For each such endpoint i, T_(i,i−a)=|x_i|²−Σ_(j≠i−a)T_ij. By the offshift row bound in (2), its error from |x_i|² is ≤(3×10^33|τ|)M². For each other displacement δ, exactly |δ| edges of that displacement cross the cut, so all their absolute contributions together are ≤(12×10^33|τ|)M² by the weighted bound. Therefore
    J_k=σ Σ_(i∈I_k)|x_i|²+E_k,    |E_k|≤ (3×10^34 |τ|) M².
Every site belongs to exactly |a| of these consecutive receiving blocks, so average J=σ|a|/N+E_avg with the same bound on E_avg. Choose a cut whose block contains any site attaining M. Then M²≤|a|/N+2·3×10^34 |τ| M². This gives (1) including the signed current normalization (one eigenstate, not an N-normalized trace), and the same expression bounds the deviation for every block. For |a|=1 each block is a single site, giving the relative mutual-unbiased estimates. No simple spectrum of U is required; the near-clock C ensures the indexing and D may be handled eigenstate by eigenstate even without simplicity.

## Two mixed-basis transitions

In the displayed order of the three centre labels, [d_3,S^T d_1]=[d_3,S^T d_2]=-1. Apply the same fourth-commutator and current argument with C=C_3 and D=U C_i U^* for i=1,2; the centred shift is one. Thus every squared transition amplitude of U from the C_1 or C_2 eigenbasis into the C_3 eigenbasis is (1+O(10^36|τ|))/N, and the respective reverse assertion holds for U^*. These arrows do not form a forward cycle and do not estimate repeated weighted products.

## Scope

These are exact-literal, dimension-uniform statements on physical one-step matrices after an exact native relative basis change. They control moduli and local blocks of transition probabilities, not temporal phase histories; the relative clock has almost uniform separations but does not diagonalize U. The branch, low-coupling common-generator, and Bott results occur in the linked separate note. No comparison to the full canonical fixed-map form factor or to a long echo follows from the flat matrix bounds without an independent signed trajectory estimate.
