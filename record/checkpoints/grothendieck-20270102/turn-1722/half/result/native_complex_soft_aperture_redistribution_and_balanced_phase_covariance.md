# Native complex weak-aperture redistribution and exact balanced bounded phase covariances
An actual evaluated class of bounded physical occupation determinant cross-phases, extending c3d1e08e, cb2b6799 and 9328c78d. Weak complex aperture perturbations may be distributed among arbitrarily prescribed distinct moving balls, including noncommuting ordered factors, and even balanced local gain/loss. Their FULL bounded boundary determinant phases depend asymptotically only on the scalar total complex strength. In the zero-total-real-damping case all signed integer cross-phase moments (at fixed microscopic shifts) are evaluated explicitly, independent of the original unknown spectral law. For positive damping same total and compensated shifts exact cross-coherence follows. This does not evaluate positive-s autocovariance at nontrivial shifts or Sine₂; balanced zero width loses the local phase-jump information.

## 1. General complex microscopic similarity and matching
The Hermitian positive/negative damping hypothesis in c3d1e08e is not necessary for its spectral matching conclusion. Let U unitary N×N, B arbitrary complex matrix with ||B||≤M, b=tr_N B complex, L²M²/N→0 and
    ||L^−1 Σ_{t<L} U^t B U^-t − b I||_{2,N}→0.
For K=e^−B/N U + R, ||R||=o(1/N), the same exact finite coboundary X=−Σ_(t<L)(1−(t+1)/L) U^t B U^-t gives similarity to e^−B_L/N U+o_op(1/N). No Hermitian input enters the products/Taylor of c3d1 §1. To compare to Z=e^−b/N U, scalar commutation or Duhamel gives
    ||e^−B_L/N−e^−b/N I||_HS ≤ C N^−1 ||B_L−bI||_HS=o(N^−1/2).
Thus actual similar S differs in HS from normal Z by o(N^-1/2). Singular values and eigenvalue radii all lie in [1/2,2] and even e^±O(M/N)+o(1/N), since ||B_L||≤M=o(N). Apply singular-value Hoffman–Wielandt, log-majorization and the same exact Schur strictly upper triangle cancellation as c3d1 §2, now centered at Re b (the modulus of e^−b/N is e^−Re b/N). This proves normal-matrix Hoffman–Wielandt matching
    Σ_j |λ_j(K)−e^−b/N e^{iθ_{σ(j)}}|²=o(1/N).                  (1)
The argument does not require either K a contraction or normal, nor positivity of Re B. In particular total chord displacement is o(1).

## 2. Bounded determinant phase comparison ACROSS the unit circle
Extend the Wick phase lemma cb2b6799 to lists λ_j,λ'_j with radii in [1/2,2] (not necessarily <1) and sum of chord displacements o(1). Define
    G_λ(e^{iθ})=overline{∏_j(1−e^{iθ}λ_j)}/∏_j(1−e^{iθ}λ_j)
on the circle off its finitely many exact zeros, arbitrary unit value there. For each fixed finite p,
    ||G_λ−G_λ'||_{L^p(T)}→0.                                    (2)
Proof: summed chord closeness implies summed angle and radius closeness. At fixed radius ρ≠1, the unwrapped argument derivative of 1−ρe^{it} is (1−sign(1−ρ) P_min(ρ,ρ^-1)(t))/2, with L1 bounded by1. Thus angular replacements have summed phase-argument L1=o(1) (choose continuous along each short angular arc; no branch winding matters to the exponent). At ρ=1 one-factor phase is −e^-it off a zero, with the same direct angular Lipschitz bound.

For radial replacement at fixed angle and t≠0 mod2π the continuous-in-ρ argument derivative is 
    ∂_ρ arg(1−ρe^{it})=− sin t/(1−2ρ cos t+ρ²)
                       =−Q_min(ρ,ρ^-1)(t)/(2ρ),
for ρ on either side of one, Q the conjugate Poisson. It holds through crossing ρ=1 at every such t by integration along the real radius (no zero along this segment unless t=0). So the total radial argument difference modulo 2π is Hilbert transform of the signed Poisson integral of these radius differences, with normalized L1 norm ≤CΣ|ρ−ρ'|=o(1). Any measure-zero unit-circle singularities or the integrable point at Poisson parameter1 are removed by approximating the finite radius segments on both sides; alternatively interpret the radius integral in L1 before the bounded Hilbert weak estimate, then use a.e. continuity of phase away from its finite poles. Standard circle Hilbert weak-(1,1) (with proof as cb2b6799) yields convergence in measure of exponentiated phase, hence every finite Lp by unit bound. This argument explicitly does not try to use a single periodic branch of the imaginary LOG across exterior zeros; winding of the phase is allowed and exact exponent comparison suffices. Total boundary winding can differ while phases coincide in measure under this norm, since compensating winding can concentrate in short arcs. This does not contradict derivative/counting invariants.

## 3. Native weak complex soft aperture patterns
Fix finitely many physical moving ball cutoffs g_j of the same admitted radius (possibly different fixed multiples and centers, even overlapping/prescribed centers depending on N), C_j=AW(g_j), a_j=tr_N C_j∼δ². Let b_j∈ℂ fixed and set
    L_N=[Π_{j=k}^1 exp(−b_j C_j/(N a_j))] U_N
for an arbitrary fixed order. Equivalently replace each exponential by the exact linear occupation operator I+(e^−b_j/(N a_j)−1) C_j, with O(N^−2 min a_j^−2) operator difference, negligible. If some Re b_j<0 this is genuinely a gain factor (no contraction is claimed); if all Re b_j≥0 it is weak physical absorption/twist. The fixed finite product equals e^−B_N/N U_N+o_op(1/N), B_N=Σ b_j C_j/a_j, by bounded-order expansion, since min a_j inverse iterated-log. Relative native smooth aperture time-average of every C_j from 62959c7c via original U satisfies ||B_{N,L}−(Σ b_j)I||_{2,N}=o(1), L=c logN and M=O(min a_j^-1), so L²M²/N→0. Thus the general complex matching (1) applies to actual L_N, uniformly over aperture centers and fixed orderings. Write b=Σ b_j=s+iτ, with τ here a phase-strength variable, not the physical kick coupling.

By (2) its full physical determinant phase G_L is Lp-close to the scalar weak damping/twist phase
    H_{s,τ}(z)=overline{det(I−e^−(s+iτ)/N z U_N)}/det(I−e^−(s+iτ)/N z U_N).
For s>0 this is the same bounded physical scalar phase as cb2b6799 evaluated at shifted angle θ−τ/N. For arbitrary s real (including negative), this conclusion remains valid as bounded phase on circle, although the analytic inner probability criterion only uses s>0. For two distinct aperture patterns with the same total complex strength, their physical phase ratio tends to1 in every finite Lp. If total real strengths equal and imaginary strengths differ, compensate in the microscopic angular shift τ difference; their cross phase mean then tends to1. This is an evaluated actual covariance of different physical localized occupation patterns, not independence of them and not an autocovariance value for unequal compensated shifts.

## 4. Explicit balanced phase moments
If total real strength s=0, scalar comparator e^−iτ/N U is exactly unitary. Reciprocal determinant identity gives
    H_{0,τ}(e^{iθ}) = (−1)^N e^{iτ} overline{det U_N} e^−iNθ
off finitely many roots. Thus for any such balanced weak aperture pattern, its full phase G_L is Lp-close to this exact monomial. In particular for every fixed microscopic shift t,
    E_θ G_L(e^{i(θ+t/N)}) overline{G_L(e^{iθ})} → e^−it.
For finitely many balanced patterns L_j with imaginary totals τ_j, fixed shifts t_j, and integer signed powers d_j, bounded telescoping gives
    E_θ Π_j G_{L_j}(e^{i(θ+t_j/N)})^{d_j}
       → 1_(Σd_j=0) · exp(i Σ_j d_j(τ_j−t_j)).
No unknown original eigenphase statistic is needed for these **zero-total-real-damping** bounded covariance values. For unbalanced total positive s the nontrivial original scalar phase autocorrelations (and cross-width correlations) remain exactly the unresolved target under the transfer; the balanced values cannot be analytically continued to determine them. At zero radial width the exponentiated boundary phase is monomial for every finite unitary spectrum, losing all information in its lifted argument jumps. Also G is conjugate-dependent in the damping parameter, so a holomorphic uniqueness argument based solely on the balanced imaginary axis is invalid.

This theorem is an exact physical weak aperture phase-redistribution law, including noncommuting multiple local strengths and local gains matched by losses. It evaluates a bounded class of native cross-phase tests but does not establish a positive-width universal autocovariance, rank-one stationarity, Sine₂ or J₂.
