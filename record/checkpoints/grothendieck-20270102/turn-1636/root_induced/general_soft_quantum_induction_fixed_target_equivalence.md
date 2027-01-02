# Soft quantum induction: exact Schur return and microscopic boundary equivalence

## General statement
Let U_N be unitary and C_N a positive contraction (not necessarily a projection). Put a=Tr(C)/N and r=Na (not necessarily integral). Assume r→∞, the finite contraction A=(I−C)U has spectral radius <1, and for some T=T_N,
    σ² = a^−2 || T^−1 Σ_{t=0}^{T−1} U^−t C U^t − a I ||²_{2,N},
    σ²/a→0,       T/r→0.
The slightly stronger relative Hilbert–Schmidt condition here is accessible for native smooth moving balls. Define the N-dimensional **soft Schur return**
    S(z)=z C^(1/2) U [I−z(I−C)U]^−1 C^(1/2).
It may be nonnormal and its boundary values need not be unitary. Let Θ be ONE uniform circle angle and z=e^−iΘ. Let ξ_j be eigenvalues of S(z), algebraic multiplicity. Define the complex point process of
    ζ_j = r(ξ_j−1)/(2π i)
in any fixed compact of C. Then, viewed as point processes on C with the original microscopic eigenangle process embedded on R, this process and original U process Xi_N are asymptotically identical in probability under the SAME Θ for vague topology. This is a fixed-target boundary law; no extra root or twisting, no phase average on S itself, and no assertion about the bulk of its complex spectrum.

## 1. Exact soft Schur algebra and contractivity
The block matrix
    M = [[(I−C)U, C^(1/2)], [C^(1/2)U, 0]]
is a contraction: before right multiplication by diag(U,I), it is a direct sum over C eigenvalues c of real symmetric 2×2 matrices [[1−c,√c],[√c,0]], eigenvalues 1 and −c. For |z|=1, solving x=z(Ax+C^(1/2)y) gives output z C^(1/2)Ux=S(z)y. Contractivity of diag(z,z) M then implies ||S(z)y||≤||y||; for |z|<1 the same norm argument proves contraction. Analyticity on closed unit disk follows from ρ(A)<1.

Exactly, for every complex w and all |z|≤1,
    det(I−z[(I−C)+wC]U)=det(I−zA)det(I−w S(z)).              (1)
Woodbury gives, away from U eigenangles (a null set of Θ),
    (I−S(z))^−1 = I + z C^(1/2) U (I−zU)^−1 C^(1/2),
    (I+S(z))(I−S(z))^−1 =
         I−C + C^(1/2)(I+zU)(I−zU)^−1 C^(1/2).             (2)
In particular the return eigenvalues ξ≠1 correspond by rational Cayley spectral mapping, with algebraic multiplicity, to eigenvalues κ=(1+ξ)/(1−ξ) of
    K_C(Θ)=I−C+i H_C(Θ),
    H_C=C^(1/2) [Σ_j cot((θ_j−Θ)/2) ψ_j ψ_j*] C^(1/2)
Hermitian H_C. This ordered identity, including I−C, is exact for positive nonprojective C; omitting it would incorrectly give a unitary return.

## 2. Relative local Gram estimate
Choose R=R_N→∞ slowly such that R σ²/a→0 and RT/r→0. Split the exact H_C/r into original phases |θ_j−Θ|≤2πR/r and its complement, using principal angular differences. Far summand has operator norm O(1/R): the scalar cotangents there are bounded by C r/R and Σ C^(1/2)ψ_jψ_j*C^(1/2)=C≤I.
For near eigenangles let G=(a^-1 ⟨ψ_j,Cψ_k⟩) be their Gram. In the U eigenbasis the time-average K_T multiplies each C_jk by F_T(θ_k−θ_j)=T^-1 Σ_{t<T} e^{it(θ_k−θ_j)}. On the near index set |θ_k−θ_j|≤4πR/r, F_T=1+o(1) uniformly by RT/r→0. Thus
    Σ_{pairs of original phase distance ≤4πR/r} |C_jk−a δ_jk|²
      ≤ 2 N a² σ².
Both endpoints are in the near set for a Θ-measurable arc of normalized length ≤2R/r. Consequently
    E_Θ ||G−I||²_HS ≤ 4 (R/a) σ²→0.                      (3)
This is unnormalized HS on that random local list, so operator norm tends to zero in probability. On the good event, the near projected columns M: e_j↦a^-1/2 C^(1/2)ψ_j have Gram G close to I. Their polar isometry J=M G^-1/2 then exists and ||M−J||=o_P(1).

On the event no original point within microscopic distance ε>0 of Θ (failure probability ≤2ε by exact uniform original intensity), all near coefficients
    d_j = (1/N) cot((θ_j−Θ)/2)
are uniformly O(1/ε); indeed a/r=1/N. The near H_C/r is M diag(d_j) M*, hence its op distance to the normal operator J diag(d_j) J* is o_P(1) at fixed ε. Combining with far norm O(1/R), the exact full Hermitian H_C/r has spectrum, by norm-stable Weyl eigenvalue ordering, matching this real diagonal list plus zeros to vanishing op error in probability. The nonzero d_j are asymptotic to 1/(π x_j), where x_j=N(θ_j−Θ)/(2π), uniformly on bounded x_j away from zero. At bounded |d_j|≥δ>0 their count is O_P(1) since the original point process has intensity one. In particular compact reciprocal windows bounded away from 0 have uniformly tight eigenvalue counts.

## 3. Nonnormal perturbation and microscopic complex eigenvalues
The actual K_C/r differs from normal iH_C/r by the bounded perturbation (I−C)/r, of op norm≤1/r. All its eigenvalues lie within 1/r of the spectrum of iH_C/r by the elementary normal resolvent bound. For matching multiplicities, fix a compact portion of the imaginary axis separated from zero. With probability arbitrarily close to one (by the tight count above), at most K_0 eigenvalues of iH_C/r lie in a slightly larger region. Form the union of closed discs of radius 2/r about them, extending to any neighboring normal eigenvalues connected by overlapping discs. On the event all candidates in the larger region number≤K_0, any such connected component within the smaller region has diameter ≤4K_0/r. Its boundary is ≥2/r from all centers after an arbitrarily small radius perturbation, and no other normal eigenvalues enter it. The resolvent on this boundary is ≤r/2, so the homotopy iH_C/r+t(I−C)/r preserves the algebraic eigenvalue count inside each component by Riesz projections (or argument principle). Hence in the reciprocal window the complex eigenvalues of K_C/r match those of iH_C/r with errors O(K_0/r), counting algebraic multiplicities. More generally one may use fixed small contours through gaps in the finite cluster list then let their diameters shrink; no normality of K_C is assumed.

For s=κ/r bounded away from zero and bounded, its corresponding microscopic return coordinate is exactly
    ζ = r(ξ−1)/(2π i) = −r/[π i(κ+1)] = i/[π(s+1/r)].
Since s≈ i d≈i/(π x), this tends to x on R. For |ζ| bounded, |s| is bounded below; near ζ=0 (large |s|), the previous ε-exclusion event bounds |s| by C/ε, so these points can be handled by first excluding the O(ε) probability and then letting ε→0. Eigenvalues ξ far from 1 cannot enter a fixed compact ζ window. Thus every continuous compactly supported test on C has original and return integrals differing by o_P(1): first restrict to a good origin and bounded counts, use the matching and uniform continuity, and then let exceptional probabilities vanish. This proves the claimed coupling. Only first-intensity tightness, not second-moment UI, was used.

## 4. Bridge to signed occupation generating traces
Expanding the logarithm in (1) at z=0 yields exactly for k≥1,m≥k
    [z^m] Tr S(z)^k = (k/m) [w^k] Tr ([(I−C)+wC]U)^m.       (4)
Unlike a hard aperture, the matrix [(I−C)+wC]U is precisely the **soft complex categorical** perturbation, and for |w|=1 its loss is
    I−([(I−C)+wC])^*[(I−C)+wC] = 2(1−Re w) C(I−C).
If C=AW(g) with g a true smooth moving ball and a buffered 1/2 plateau in its transition, this loss admits actual phase-overlap contraction estimates. Thus the fixed-target microscopic spectral problem can be represented by an exactly linked nonnormal soft return whose entire analytic power traces are the physical occupation coefficients, NOT just by an unrelated hard projection. The determinant identity makes no claim that near-common bounds suffice to evaluate these traces. In particular phase localization, absorption away from w=1, and relative QE alone do not prove Sine₂ or J₂; genuine signed occupation coefficients at their central physical scale are still required.
