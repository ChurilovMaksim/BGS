# Actual Heisenberg balanced determinantal-ratio equivalence to one short-memory scattering matrix

This strengthens d3c's weak-local-point-process equivalence: a full balanced complex microscopic ratio, with its far field, transfers directly to the single physical first-return boundary matrix at one uniform origin. It uses ordinary HS Cayley matching rather than merely Weyl op matching. It is an exact-to-asymptotic spectral reformulation of the actual signed ratio target, not its evaluation. Expectations of unbounded ratios still require UI.

## 1. Strong ordinary HS Cayley matching

Use the exact d3c matrices X=(-i/N)(I+e^{-iΘ}U)(I−e^{-iΘ}U)^−1, Y=(-i/(aN))(I+S)(I−S)^−1, a=tr_N P_eff (for hard aperture a=r/N, exact). Both are selfadjoint off a null set. If S external space has N channels, decoupled −1 give Cayley zero; for hard reduced r×r, pad its Y with N−r zeros. This preserves determinants det(I+bY). Assume actual relative QE error η/a→0 and T=O(log N); the genuine fixed/slow physical aperture construction and c93f prove admissibility, including Uχ feedback as below. Choose R→∞ with a²R→∞, Rη²→0 and RT/N→0. This is possible under η/a→0 in the admitted inverse-iterlog class (choose R growing slowly compared with η^-2 and N/T). For Π_R and X split as in d3c,

    E_Θ ||X_far||HS² ≤ C/R.                                        (1)

Indeed uniform origin integrates the square of cot/N outside distance R/N for each fixed eigenangle; the integral per eigenvalue is ≤C/(NR), from cot≤C/angle. Also ||X||HS is tight in probability: exclude any eigenangle within ε/N with probability cost Cε by exact intensity; the expectation of the cut-out total square is ≤C/ε by the same integral. No local second-count moment enters either fact, since HS² is the sum of individual squared cot eigenvalues.

Exact congruence and ||P_eff||≤1 give ||Y_far||HS≤a^-1||X_far||HS, which is o_P(1) by (1). For near W=L_eff Π_R/sqrt(a), W*W=C_R=Π_R P_eff Π_R/a; actual relative QE gives E||C_R−Π_R||HS²≤C Rη²=o(1). On its good event, polar W=J C_R^1/2 is an isometry on the near space. Then

    ||Y_near−J X_near J*||HS ≤ C ||C_R−Π_R||op ||X_near||HS=o_P(1),

by expanding the two square-root factors and using tightness just proved. Extend J to an arbitrary unitary of the padded whole spaces. Adding far parts gives ordinary HS comparison to J X J*, so the sorted real eigenvalues t_i,s_i satisfy the stronger full-list estimate

    Σ_i |s_i−t_i|²=o_P(1),     (Σ_i |t_i|²)^{1/2}, (Σ_i |s_i|²)^{1/2} tight.   (2)

This is Hoffman–Wielandt, valid with exact multiplicities and no minimum gap. For scalar feedback K=e^{iχ}I supported on c93f's shrinking range |χ|≤L/(aN), the exact shifted identity uses Eχ and Hχ, with correction norm O(χ/(aN)) after Cayley normalization. Its HS norm is ≤C|χ|/(a√N)=o(1), and Eχ norm bounded uniformly, Hχ/a−I relative QE robust uniformly as in c93f. Replace η by that uniform r' and choose R accordingly. Therefore (2) also holds uniformly in χ marginal Θ-probability, comparing Uχ against e^{iχ}S at fixed scale aN. No pathwise simultaneous sup over all χ assumed.

## 2. Balanced ratio and removal of far cot gauge

Fix equal finite lists of complex shifts ζ_1,...,ζ_k and ω_1,...,ω_k with Re ζ_j,Re ω_j≤−c<0, and exact balance Σζ_j=Σω_j. Define for scale M and unitary W with centered eigenangles δ_i,

    R_M(W)= Π_j det(I−e^{ζ_j/M} W) / Π_j det(I−e^{ω_j/M} W).      (3)

For physical W=e^{-iΘ}U use M=N. For scattering W=S(e^{-iΘ}) use M=aN; for scalar feedback use its shifted W=e^{iχ}S and physical W=e^{-iΘ}Uχ. The finite effect of zero-padded Cayley eigenvalues is none in the determinant factors below; the scalar prefactor uses the actual unitary dimension d≤N (for hard reduced scattering d=r). For t=cot(δ_i/2)/M the exact elementary factor is

    (1−e^{ζ/M} e^{iδ_i}) = [−i(1+e^{ζ/M})/(M t−i)] [1−i M tanh(ζ/(2M)) t].

Thus the scalar prefactor of (3) is [Π_j(1+e^{ζ_j/M})/(1+e^{ω_j/M})]^d=exp(O(d/M²))→1, using balance and a=log^-o(1)N (so d/M²≤N/(aN)²→0). Replace the exact factor coefficient −i M tanh(ζ/(2M)) by −iζ/2. For every real t the continuous logarithm of 1+b t from value0 at t=0 has uniformly bounded derivative in b for b close to these fixed shifts (|t/(1+b t)|≤1/|Im b|, bounded since Re ζ≤−c). The coefficient difference is O(M^-2); summed over d≤N factors gives o(1) uniformly in spectrum. Define

    g(t)=Σ_j log(1−i ζ_j t/2)−Σ_j log(1−i ω_j t/2),

with logs continued along the real t axis from t=0. Equal number of factors cancels the real logarithmic growth and gives bounded g globally; balance gives g(0)=g'(0)=0. Its first derivative is bounded everywhere, O(t) near0, and O(t^-2) at infinity by equal factor counts. In particular |g'(t)|≤C|t| for every real t. The exact ratios are therefore exp(Σ_i g(t_i)+o(1)), with uniform deterministic o(1) error. By (2),

    |Σ_i g(s_i)−Σ_i g(t_i)| ≤ C ||s−t||_2 (||s||_2+||t||_2)=o_P(1). (4)

Also |Σ_i g(t_i)|≤C Σ_i t_i² is tight; hence ratios themselves are tight and their actual difference is o_P(1). This is a joint statement for any fixed finite family of balanced ratios. In particular any bounded ratio expectations transfer; otherwise it is distributional equivalence only (no hidden UI inference). The balance removes the linear far cot gauge, a genuinely necessary part of this elementary proof. Unbalanced lists are not asserted here.

## 3. Narrow center averaging of the balanced ratio itself

The c93f scalar feedback transport gives after deterministic shift aχ, (1/N)Σ_i N|θ_i(χ)−θ_i(0)−aχ|=o(1) uniformly on its narrow range. The log ratio test h_N(x)=g(cot(x/(2N))/N) on the scaled circle has bounded total variation uniformly N: cot maps each side of its pole monotonically to the corresponding signed half-real axis, g' is integrable by the preceding bounds, and the possible jump at the pole is uniformly bounded (indeed equal counts cancel the common phase increment). This is valid for complex g by integrating its derivative magnitude. For any label displacement d in physical radians and uniform origin, the averaged translated h_N difference costs ≤C|d| by the periodic bounded-variation translation inequality (equivalently scaled displacement N|d| divided by circle length 2πN). Summing labels yields o(1) for the log ratio difference between Uχ and U after shifting the origin by aχ. Uniform origin absorbs that deterministic shift. Tightness from (2) converts log difference to ratio difference in probability. Combine with uniform marginal comparison (4): for any independent boundary center distribution χ supported in c93f's shrinking interval spanning L_N mean boundary spacings, the balanced microscopic ratio law of this single physical scattering matrix at scale aN is asymptotically identical to the literal closed ratio law. This is stronger than transferring compact local point tests alone.

## 4. Alternative original complex-frequency ratio through finite return words

For the actual hard aperture on the necessary tower, c404db63 proves Σ|Tr A_Q^m|/N→0, uniformly total delay. Exact Schur determinant gives det(I−zU)=det(I−zA_Q) det(I−V(z)). For any fixed finite equal lists of interior micro shifts (balance not needed for this subclaim), z_j=e^{-iΘ}exp(ζ_j/N), z'_j=e^{-iΘ}exp(ω_j/N), the open log-ratio is uniformly o(1): for each pair the difference of the absolute trace log series costs ≤C|ζ−ω|/N Σ|Tr A_Q^m|, since both shifts inside disk and the line segment in the exponent stays there. The exact hard first-return V(z) has z factor and is contractive analytic, ||V(z)||≤|z| by Schwarz/inner transfer. Its genuine polynomial truncation at ell=O(log^5 N) has arbitrary-power small op error on the disk by the hard gap. At fixed interior micro shifts, inverse norm ||(I−V(z))^-1||≤(1−|z|)^-1=O(N). Thus perturbing by the polynomial error changes each log determinant by at most C r N δ_N=o(1), using convergent matrix log of I plus the relative error. The resulting original complex-frequency determinant ratio is exactly reproduced, up to multiplicative exp(o(1)), by finite actual return words. This is a second, complementary boundary representation retaining z_j dependence rather than reducing to the one real-origin boundary matrix. It needs no gap or spectral count assumption, and applies directly to the genuine interior determinant-ratio observable. Neither representation evaluates the signed ratio law of the actual boundary matrix.

## 5. Stronger result: no shift-sum balance needed for the exact hard aperture

The potential missing linear cot gauge is in fact removable by a signed exact Cauchy identity, without moments. Let λ_j=e^{iθ_j}, w_j≥0 arbitrary deterministic, W=Σ w_j, and define F(z)=Σ w_j (1+z λ_j)/(1−z λ_j) on disk. Re F≥0, F(0)=W. For p≥0, exp(−pF(z)) is bounded analytic, and its circle mean at radius r<1 equals exp(−pW) by Cauchy integral. Radial dominated convergence, excluding the finitely many poles, gives characteristic function exp(−pW) of −Σ w_j cot((θ_j−Θ)/2) under uniform Θ; conjugation gives both signs of p. Thus the positive weighted cot has exactly centered Cauchy law of scale W (or zero if W=0), with no gap or spectral randomness. For real signed weights split into positive and negative parts: they need not be independent, but union and the Cauchy tail bound give P(|signed cot|>ε)≤C Σ|w_j|/ε.

For X,Y above, the linear trace difference is exact:

    Tr(Y−X)=Tr[(P_eff/a−I) X]
           = Σ_i (<v_i,P_eff v_i>/a−1) cot((θ_i−Θ)/2)/N.           (5)

The diagonal signed coefficients in ANY eigenbasis satisfy average absolute ≤η by the actual short-time QE (diagonal unchanged by time averaging, Cauchy–Schwarz in normalized HS). Therefore (5) tends to zero in probability by the exact signed Cauchy tail estimate, although no L1 cot moment exists. Also Tr X has exact Cauchy law of scale one and is tight. For shifted χ, replace P_eff by Hχ and use uniform relative QE r'; the additive boundary Cayley correction costs O(|χ|/a) in ordinary trace, still o(1). This sign argument controls the previously omitted far linear gauge.

Now drop Σζ=Σω but keep equal numbers of interior factors. The exact g above is still bounded, with integrable g' because equal number cancels its O(1/t) at infinity, and g(0)=0. Write g_lin=g'(0)t and g_rem=g−g_lin. Then g_rem(0)=g_rem'(0)=0 and |g_rem'(t)|≤C|t| globally; in particular |g_rem(t)|≤Ct². Applying the full ordinary HS matching to g_rem exactly as (4) and restoring g_lin by (5) gives Σ_i g(s_i)−Σ_i g(t_i)=o_P(1). Tightness of each sum follows from the Cauchy trace tightness and ordinary HS² tightness; no absolute cot moment needed.

For the exact hard aperture reduced V of dimension r, set a=r/N (not the asymptotically equal classical a_g), so M=r exactly. The scalar prefactor of (3) tends exp((Σζ−Σω)/2) BOTH on the physical and on the induced side, as each has dimension equal to its unfolding scale. Thus it cancels in comparison even without balance. This proves full equal-factor interior microscopic ratio equivalence for literal hard-aperture scattering and the original physical operator, and for every finite joint family. No deterministic phase renormalization is needed in this hard realization. For a smooth full external d=N aperture the ratio must instead be divided by the explicit deterministic prefactor exp((d/M−1)(Σζ−Σω)/2) when comparing to d=M=N physical ratio; the exact finite prefactor may be used. The balanced result above was the special case where this issue disappears. Unequal NUMBER of factors remains outside this assertion.

The narrow feedback center scalar transport proof in §3 uses only integrability of g' and bounded pole jump, not balance, hence applies unchanged. Constant scalar prefactors are independent of Θ,χ. Therefore every equal-factor interior ratio law of the actual hard reduced scattering matrix at a single randomly shifted boundary level in c93f's shrinking range is asymptotically equal to the original closed ratio law. In particular for bounded ratio observables (or bounded continuous tests of them) the expectations transfer. This is a more complete reduction of the original all-ratio question, removing the far linear cot gauge by exact signed harmonic analysis instead of a uniform-integrability assumption. It does not evaluate these ratio laws or the canonical J₂.
