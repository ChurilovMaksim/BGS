# Unweighted flatness of actual large symmetric cot-level reflection mixtures forces the same-density Sine₂ mixture, without a hidden-gauge hypothesis

**General theorem, using the maintained full arbitrary-density weak Lévy semigroup.** Let U_N be deterministic (or random independent of the auxiliary marks/origins) circular unitary spectra, one common uniform origin, with a weak subsequential unweighted point law P of finite mean intensity ≤1. For a sequence of arbitrarily large but each FIXED symmetric cot-level windows [−L_j,L_j], suppose the true one-step Haar rank-one reflection averaged uniformly over that window has the SAME unweighted common-root weak law P. No marked tests, invariant-tag conditioning, component density assertion or phase-by-phase independence of the output is assumed. Then P is a mixture of Sine₂ processes at its own component density Λ, including vacuum. In particular unweighted flatness for all fixed interior phases (or all fixed phases except a null set) implies this theorem by bounded phase averaging. One bounded strictly decreasing strictly convex positive ratio detector at its Sine₂ reference then pins Λ=1 a.s., giving full weak Sine₂. The native actual level-mixture or phase-flatness hypotheses are NOT evaluated here.

This is a distinct, weaker unweighted route than conditional mark renewal at one phase or across an arc. It uses exact commutation and realization-independence of the full auxiliary flow to establish actual SEMIGROUP stationarity of P, not merely a generator-core inference.

## 1. Finite central kernels and the precise prior uniform truncation

Write T_h^N for the actual one-step Haar rank-one reflection at real cot level h, and

    K_L^N=(2L)^−1 ∫_(−L)^L T_h^N dh,
    J_N^L=2L(K_L^N−I).

Let P_t^{N,L} be the finite bounded compound-Poisson flow of rate 2L, and P_t^N the full finite central cot-level Lévy flow of the maintained source `full_fixed_time_levy_weak_semigroup_with_density_tag.md`. All are central convolution kernels on U(N), hence commute, including K_L^N with P_t^N. The full finite flow is the uniform continuous-function limit of its truncated flows at fixed N,t. The maintained uniform truncation comparison for every bounded positive product-ratio root observable F_N is

    ||(J_N−J_N^L)F_N||_∞≤ε_f(L)=C_f log(2+L)/sqrt(L),         (1)

and the same comparison between J_N^Z and J_N^L for Z≥L after enlarging C if necessary. This is the exact physical-level truncation from the cited source Eq2 (and its proof of Eq3): it is spectrum-, N- and origin-independent, not an unproved integrability of an arbitrary complex real-field derivative. The positive product-ratio observables include one common origin and are bounded by one; f indexes a determining fixed probe family. No unbounded count test appears.

An integrated identity avoids any generator core issue. For Z≥L the bounded finite-generator semigroup identity gives exactly

    P_t^{N,Z} F_N−F_N = ∫_0^t P_s^{N,Z} J_N^Z F_N ds.

Replace J_N^Z by J_N^L inside with sup error≤t ε_f(L), by (1) and contraction. Now Z→∞ at fixed N,t. The integrand P_s^{N,Z} J_N^L F_N converges to P_s^N J_N^L F_N for each s because J_N^L F_N is a bounded continuous finite class test (averaging continuous finite reflection maps on compact levels); it is uniformly bounded by 4L. Dominated integration gives

    || P_t^N F_N−F_N − ∫_0^t P_s^N J_N^L F_N ds ||_∞ ≤ t ε_f(L).      (2)

No claim about extension of J to an infinite-dimensional generator domain has been used.

## 2. Propagate the actual unweighted one-step equality through the full weak flow

The full fixed-microscopic-time weak theorem of the cited source asserts for ANY realizing weak law P (possibly lost intensity, arbitrary density components and hidden real gauge) that P_t^N applied to its realizing finite arrays has a unique unweighted rooted weak law L_tP, independently of the realization. It applies also to random initial finite arrays independent of the next auxiliary reflections and the common origin. Its formula is the density disintegration (1) there, and large dimension-first time relaxation is exactly to the Sine₂ mixture with the invariant component-density law of P. These are maintained inputs; neither a uniform fixed-level continuity at arbitrary density nor a hidden-tag-free single fixed-phase transition is assumed in this proof.

Fix any realizing subsequence U_N with rooted law P satisfying the present mixture-flatness hypothesis. For each j, the randomized finite array obtained by the independent actual mixture reflection K_(L_j)^N U_N also realizes P by hypothesis. Thus applying the full finite flow P_s^N to either of these actual array sequences yields unweighted rooted law L_sP for each fixed s≥0. By central commutation,

    K_(L_j)^N P_s^N = P_s^N K_(L_j)^N,

so when evaluated on U_N and rooted test F_N, both sides of the comparison between K_(L_j)^N P_s^N F_N and P_s^N F_N have the same limit, namely the positive probe expectation of L_sP. More explicitly the Markov operators act on finite class functions (conditional expectation from U); commutation permits the mixed-order composition to be interpreted as the full flow starting from the actual independently reflected array. The common origin can always be sampled independently of this random array; no tag-dependent choices or phase-space coordinates are introduced. Therefore

    (P_s^N J_N^(L_j) F_N)(U_N) → 0       for every fixed s≥0,j.        (3)

The formula is immediate from J_N^(L_j)=2L_j(K_(L_j)^N−I), and works for random original arrays after expectation. Crucially we did NOT iterate the unweighted weak K_L transition on arbitrary-density laws: that might depend on an escaped Hilbert gauge. Instead we applied the true finite commuting full flow whose weak limit is known independent of realization. This is what removes the tagged premise.

## 3. Semigroup invariance, density mixture and bounded detector

Evaluate (2) at the realizing U_N, with any fixed t and L_j. For fixed j its integrand is uniformly bounded by 4L_j. Equation (3) and dominated integration over s∈[0,t] show the integral tends to zero as N→∞. The left finite values P_t^N F_N and F_N converge respectively to the positive probe expectations of L_tP and P. Thus

    |E_(L_tP) f−E_P f|≤ t ε_f(L_j).

Let j→∞ (each L_j was FIXED during all dimension/time limits). This proves equality for every positive product ratio test of the determining family, hence L_tP=P for every t≥0. No uncertain generator-domain uniqueness step is involved, by (2). The maintained full weak flow's large fixed-microscopic-time relaxation now forces P itself to equal the mixture of Sine₂ processes of density distributed as its own component count density Λ; the mean EΛ≤1 by finite first intensity and weak Fatou. This mixture is exact; it can include vacuum or densities above and below one at this stage.

For density pinning it suffices to add the actual bounded detector at any one fixed positive aligned ratio Z_(a,b), 0<a<b, with limsup finite expectation ≤ its Sine₂ reference. The exact Sine density-d expectation is

    Z(d)=[b² e^(−2ad)−a² e^(−2bd)]/(b²−a²) , d≥0.

This function is strictly decreasing and strictly convex (second derivative positive on d>0, endpoint strict convexity follows on every interior interval). Positive ratio weak-law continuity passes the actual detector into E Z(Λ)≤Z(1). Since EΛ≤1, Jensen gives E Z(Λ)≥Z(EΛ)≥Z(1). Equality forces Λ=1. Thus the original law P equals ordinary Sine₂. Repeating on every original subsequence yields full weak Sine₂ under the stated actual level-mixture and detector hypotheses. Mere first-intensity matching EΛ=1 does NOT alone pin a general sine mixture, unlike the first-mark renewal theorem's positive-density pin; the one strictly convex detector is sufficient here. Pair-square UI and canonical J₂ remain separate, not implied by this weak-law theorem.

## 4. Direct relation to the phase Fourier target

Every real finite cot level corresponds to one interior phase, h=cot(φ/2). If the genuine reflected unmarked positive ratio product means become phase-flat across all fixed φ (including identity as reference), then for each fixed L_j their bounded means integrated over h∈[−L_j,L_j] converge to the input means by dominated convergence. The determining ratio algebra and unit prelimit first intensity give weak mixture equality K_(L_j)^N U_N⇒P, exactly the present hypothesis. It is not necessary to know the density-one canonical weak reflection law at a fixed h for this implication: the **actual finite mixture** is the input. The open-compression phase Fourier coefficients of `general_phase_fourier_coefficients_from_true_open_compression_and_schur.md` provide one concrete way to prove phase-flatness (every fixed nonzero phase Fourier mode of the actual expected complete positive hierarchy tends to zero). The present theorem removes any need for a tagged stationary residual if one follows that full phase-flatness route. It still leaves exactly the actual signed coefficient cancellation or even weaker broad-level mixture equality estimate for the literal BGS pin, and one bounded density detector. None is proved here.
