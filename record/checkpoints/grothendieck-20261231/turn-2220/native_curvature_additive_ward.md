# Native curvature additive Ward constraints and graph-free witness separation

**Scope.** Exact balanced holonomy invariance on actual peripheral/survival states is the input, not a hypothesis of independent legs. This is a new nonmultiplicative native constraint; it separates the explicit graph-free block-Haar witnesses in the preceding checkpoint. It does not show that every graph-free microlocal realization is excluded. No full Half, J₂ or Sine₂ claim.

Write B_b=G_b⊗bar G_b⊗G_{−b}⊗bar G_{−b}. Relay (22.1) supplies ||(B_b−I)ψ||≤ε uniformly on polynomial |b|≤N^4, with ε=O(N^-1/2 log^{3/2}N) for a normalized peripheral K eigenvector. The §23.2 commutator proof extends all nonzero integer labels since its pair sum is C|b||c|N^-1+η, η=.0001 (or a strictly positive smaller inflation from literal τ if verified), and tail C(|b|+|c|)λ^-p ≤C|b||c|λ^-p by nonzero labels. The actual commutator near identity has integral Bott index fixed by continuous interpolation of τ from zero, hence trace principal log=2πi det(b,c), whenever the bound is o(1) uniformly along interpolation. Simultaneous negation has the same index.

## 1. Elongated commutator as additive marker

Take fixed b=e_j and c=floor(N^.75)e_perp (sign orient det), δ=det(b,c)/N≍N^−.25, U_±=G_{±b}, V_±=G_{±c}, C_±=[U_±,V_±]. Define D^±=(2πiδ)^−1 log C_±. They are selfadjoint, normalized trace one, norm O(N^η). Four tensor logs commute in distinct slots, total eigenangles tend to zero; log of [B_b,B_c] is their exact sum, with signs conjugating 1/i. Consequently

    ||(D⁺_1 − bar D⁺_2 + D⁻_3 − bar D⁻_4)ψ|| ≤ C ε/|δ| = o(1).

For almost commuting U,V with C=UVU*V*=I+E and k>0, VU^{-k}V*=(U^{-1}C)^k. Expand first order in E under trace: all k terms equal tr U^{-k}E by cyclicity, residual O_k(||E||²), trace difference zero. Replace E by log C with quadratic error; positive k by adjoint. Therefore tr(D^+G_b^k)=O_k(δ N^{2η})→0, k≠0, and same for D^- at negative b. By fixed-mark principal coherent symbol (22.5), these are Haar Fourier trace tests against the structural coordinate, while tr G_b→nonzero actual z(Zb) for selected axis. Thus D^+−I has normalized HS norm bounded below by |z|−o(1): a genuinely nonconstant additive marker. It is not justified to claim D^± are quantizations of bounded classical functions solely from these trace moments.

## 2. Concrete separation of graph-free block-Haar witness family

Use the exact PVM rounding and pure max-entangled block-Haar witness construction of `relay_native_frontiers_2131.md`: plus spaces (1,4), minus conjugate (2,3), d=N², vec(V)/√d with V=⊕V_j, block Haar on P_j, r_j=rank P_j. Set T=D⁺⊗I−I⊗bar D⁻ on plus. The exact four-leg additive defect is ||[T,V]||₂,d by vec identities; the minus block is −bar T (not the same sign). Let C₀=G_b⊗I−I⊗bar G_{−b}, principal symbol f(z₁)−f(z₄), f=e(Zb·h). Let Π(T)=Σ_j Tr(P_j T)P_j/r_j be the scalar-block conditional expectation. Trace orthogonality and tr D^±=1 imply

    tr_d(T C₀*) → −2 overline(z(Zb)) ≠0.

By summed trace norm rounding, principal AW symbol comparison, coherent kernel localization and exchange symmetry on each equal-sum cell, Σ_j |tr_d(P_j C₀*)|=O(N^−.01+√D_round+N^-η_h/2): the classical cell integral of bar f(z₁)−bar f(z₄) is exactly zero. Hence tr_d(Π(T) C₀*)→0 even multiplied by ||T||=O(N^η). Thus ||T−Π(T)||₂,d≥|z|−o(1). Haar average

    E ||[T,V]||₂,d²=2(||T||₂,d²−||Π(T)||₂,d²)≥c_τ>0.

Changing only V_j changes the real statistic by ≤C||T||²r_j/d, by rank bound. From structural Hölder Frostman and Naimark rounding, max r_j/d=O(N^−.0099), so McDiarmid variance proxy O(N^{4η} max r_j/d)→0 polynomially. Thus with exponentially high probability the SAME pure witnesses with exact side-flat marginals, uniform graph avoidance, actual logarithmic-time survival and vanishing angular return have constant curvature additive defect and fail the necessary peripheral Ward condition. This is a concrete quantum discriminator absent earlier purely multiplicative/local tests. It does not exclude arbitrary quantizations of the classical joining J, since microscopic operator correlations can be hidden from fixed Husimi probes.

## 3. Collinear functional calculus and full structural Haar marker

At fixed α let H(α,t)=exp(itNA(α))exp(−itNA₀), with right generator B_α(t)=Ad(exp(itNA₀)) N(A(α)−A₀). Finite Fourier support and semiclassical seminorm yield |B|_L=O(|α|), ||[B(s),B(t)]||≤C|α|²/N. Thus ||[H(α,t),B_α(t)]||≤C|α|²/N. Right generator of H(α)^k is sum_{j=0}^{k−1}H^{-j}B H^j, differing from kB by Ck²|α|²/N; B_{kα}−kB_α has same bound by finite coefficient Taylor remainder. Duhamel gives ||H(kα)−H(α)^k||≤Ck²|α|²/N. Transport factors of exact holonomy, sum α_t² geometrically, central J_{kb}=J_b^k. Reorder powers with cost ≤k(k−1)/2 Σ pairs of factor commutators, bounded in §23.2 by C|b|² N^-1+η. Tails at p=3logN negligible. Hence

    ||G_{kb}−G_b^k|| ≤ C k²|b|² N^-1+η,
    ||G_{−b}−G_b*|| ≤ C |b|² N^-1+η.

For fixed U=G_e1,V=G_e2, D0=N/(2πi) log[U,V], tr D0=1. For any fixed nonzero powers a,b in U^a V^b, conjugate by V if a≠0 (or U otherwise) and expand first order under trace, giving tr D0 U^a V^b=O_{a,b}(N^-1+2η). Fixed trace Haar for all structural characters follows via (22.5) and fixed product calculus.

Take ℓ=floor(N^.35), b=ℓe1,c=ℓe2, δ=ℓ²/N≍N^−.3. Actual Dℓ from log commutator of G_b,G_c has additive norm Ward bound O(ε/δ)=o(1). Compare Dℓ to D_power from U^ℓ,V^ℓ. Collinear bridge errors are O(δ N^η), comparable to commutator itself; however their trace against *fixed* word F cancels at first order: replacing X by EX (E=I+K) changes commutator to E [X,Y] Y E*Y*. With ||K||,||[X,Y]−I||=O(δN^η), difference K−Y K Y*+O(δ²N^{2η}), and tr F of leading term ≤||F−Y*FY|| ||K|| ≤C_F ℓ N^-1+η · δ N^η. Replacing Y similarly. Log vs linear and division by δ cost o(1). Exact product commutator identity for powers and log linearization give

    D_power=ℓ^-2 Σ_{i,j=0}^{ℓ−1} Ad(U^i V^j)D0 + O(δ N^{2η})

up to product ordering of the conjugate factors, irrelevant at the controlled quadratic remainder. Test transport of fixed F costs O(ℓ N^-1+2η). Consequently actual norm-Ward Dℓ^± have trace1 and FULL fixed structural Haar trace marker. This strengthens the fixed-axis result while keeping a genuine norm constraint. Still no claim of positivity, bounded trace norm, or classical scalar microlocal limit.

## 4. Stable weighted form markers and remaining quantitative issue

Alternative ℓ=N^.25, δ=N^−.5, approximate balanced powers by actual labels, error ε+δN^η. The expectation of a balanced four-unitary commutator on a vector near invariant under the two gates is quadratic in their defects: expand inverse-paired first-order contributions A+A*−2I=−(A−I)*(A−I), cross terms products of defects. For fixed structural probe F also Fψ is near invariant with additional O_F(ℓN^-1+η), hence the bilinear additive log Ward form with F has error O(ε²/δ+δ N^{2η})→0. By averaging D_power over symmetric |n|,|m|≤L=N^.4 conjugates of U^n V^m, positive and negative markers can be aligned (inverse shifts of size ℓ; boundary cost ℓN^η/L, reordering Lℓ N^-1+2η); common selfadjoint marker trace1, norm≤CN^η with approximate commutation with fixed generators O(N^η/L+L N^-1+2η). Weighted Ward survives because transformed vectors retain approximate ℓ-gate invariance by their commutator bound, squared form error /δ adds O(L²N^-1+2η). Fixed-character trace Haar persists. This weighted near-classical commutation statement alone still does not determine the marker's microscopic operator correlations.

Long weak filtering may insert any constant-length unitary commutator word penalty at o(N) signed cost via the dissipative trace theorem and original quadratic holonomy energy. To impose the **unnormalized O(1)** additive log marker requires avoiding amplification δ^-2 versus the tiny native c_*; no certified exponent relation c_*>η. Possible input: normalized trace norm or local energy control of commutator logs via actual nonlinear structural Jacobian; not proven. The full marked trace or current normalized operator bounds cannot justify it.

Independent reconciliation reviewer passed the elongated marker trace/sign identities, graph-free witness Haar comparison, Naimark conditional error and McDiarmid bound; source extension for full structural marker and weighted averaging requires its own separate audit. This note preserves the strongest candidate without treating the remaining microlocal/Heisenberg gap as solved.

## 5. Improved norm Ward by two-scale vector smoothing and marker alignment

Put A=B_e1, B=B_e2 on the four-leg space. Their op commutator is κ≤CN^-1+η. Let ε=CN^-1/2 polylog(N) be the original uniform label defect. For K=floor(N^.25−η), the collinear bridge of §3 bounds each ||(A^k−I)ψ|| and ||(B^k−I)ψ||, 0≤k≤K, by e=ε+CK²N^-1+η=O(ε). Set F_A=K^-1 Σ_{k=0}^{K−1} A^k and analogously F_B, y=F_A F_B ψ. Both are contractions and ||y−ψ||≤2e. The exact telescoping identity

    (A−I)F_A F_B = F_B(A^K−I)/K + [(A^K−I)/K,F_B]

with power commutator telescoping gives the bound e/K+(K−1)κ/2 on its vector defect; commuting B through F_A gives the same. Therefore e'=max(||(A−I)y||,||(B−I)y||)≤CN^-3/4+η polylog(N). This is a finite-dimensional rectangular averaging argument, not an operator spectral gap.

Choose L=floor(N^.35), and define plus/minus D_power as N/(2π i L²) times the group commutator principal logarithm of G_±e1^L,G_±e2^L. Each trace_N D=1 (Bott interpolation) and op≤CN^η. The mixed four-leg power commutator log is the exact sum of slot logs, since angles small. With power defects ≤Le', its additive mixed norm on y is ≤CN e'/L=O(N^-.10+η polylog). Replacing y by ψ costs O(e N^η). Each D_power differs from rectangular conjugation average of D0 by O(L² N^-1+2η), so fixed Haar structural trace moments follow as in §3.

Next average the mixed marker by conjugation with A^p B^q over symmetric |p|,|q|≤P=floor(N^.45). Although the original defects of ψ are only ε, use closeness to y and its e' to bound

    max ||(A^p B^q−I)ψ||≤2||y−ψ||+2P e'.

Thus averaged mixed marker preserves norm Ward up to O(N^η(P e'+e)). For exact inverse generator powers the identity [U^-L,V^-L]=Ad(U^-L V^-L)[U^L,V^L] holds. Actual negative generators differ from inverse positive ones by O(N^-1+η), hence after L powers and division by δ=L²/N the negative marker differs from this conjugate by O(N^η/L). Negative-side averaging conjugators can similarly be replaced by inverse positive powers at cost O(P N^-1+2η); symmetric indices relabel to positives. Reordering the extra U^-L,V^-L through the averaging operators costs O(PL N^-1+2η). Shifting averaging windows by L costs O((L/P)N^η). Consequently both averaged one-copy markers agree in op up to o(1). The common Hermitian D_N has trace_N D_N=1, norm O(N^η), full fixed structural Haar trace marker, and

    ||[D_N,G_ei]||≤C(N^η/P+P N^-1+2η)
    ||(D_1−bar D_2+D_3−bar D_4)ψ||=O(N^-.10+O(η) polylog(N)).

The exponents use the already controlled η small enough (e.g. .0001), not a newly assumed entropy/τ relation. The same applies to fixed rotated generator anchors by covariance. Long additional averaging may preserve individual norm Ward but need not preserve common alignment if reordering costs are not controlled. 140 random finite checks reported by the Ward worker. This construction still does not demonstrate positivity or the genuinely signed long-filter amplification needed for Heisenberg-time trace.
