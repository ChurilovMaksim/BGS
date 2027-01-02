# Actual opposite-band conditional microscopic matrix flattening at mesoscopic width larger than the physical aperture fraction

**Native candidate (independent review required).** Keep the literal native odd map, actual generic fixed-center inverse-iterated-log physical aperture C=AW(g_N), 0≤C≤I, a=tr_N C→0 as in 2aaf71fc/286ebfe0, or exact hard aperture P with trace fraction a via the same thin-margin approximation. Let s=s_N→0 with s/a→∞, s≥a (hence s^-1=log^{o1}N). Let f,g be fixed smooth compactly supported nonnegative real profiles, I_g=∫g>0, using the periodic spectral multipliers E_{θ,f}^{(δ)} of 09c3b8bb. Define M_θ=E_{θ,f}^{(1/N)} (one actual microscopic window), B_θ=E_{θ+π,g}^{(s)}−s I_g/(2π) I. Then

    E_Θ || M_Θ^{1/2} C B_Θ C M_Θ^{1/2} ||_1 = o(a s).                  (1)

For hard P this says the actual opposite mesoscopic spectral compression P E_{Θ+π,g}^{(s)} P is asymptotically (s I_g/(2π))P **on the microscopic spectral subspace**, in root-averaged trace norm after the stated a s normalization. In particular every additional arbitrary bounded operator test depending on Θ and the actual microscopic field can be inserted in (1), including the scalar positive determinant-ratio test F(U,Θ). This is a genuine conditional matrix flattening, stronger than the unweighted opposite cross scalar of 09c3b8bb. It does not evaluate higher rank-one phase statistics or prove reflection stationarity: s≫a is a broader selected resonance strip, and the unknown local spectrum can still be arbitrary. The proof uses exact common-origin Fourier orthogonality (no unaveraged nonzero-net short supertrace is needed, hence valid all odd wherever the maintained actual GK/Egorov and generic recurrence inputs hold). All traces below ordinary unless tr_N stated.

## 1. Quantitative generic small-ball recurrence and separated triple visits

For actual generic center and support radius O(ρ_N), a≈ρ_N². We use the polynomial-strength version of the short recurrence bound in 2aaf71fc: for each fixed C_L, L=C_L log(1/a),

    Σ_(1≤|d|≤2L) ∫ g_N(x) g_N(F^d x) dx ≤ C a^{1+η}                 (2)

for some fixed η>0 (decrease it as needed). This follows from the actual source Chazottes–Collet arXiv:1007.0171v2 Proposition 4.1 (printed p15, R2 as in the proof there, https://arxiv.org/pdf/1007.0171), already used in 2aaf71fc: for p=O(log(1/ρ)), its relative error consists of positive powers of ρ, fixed logarithmic factors, and Ω at c log(1/ρ) or log²(1/ρ) multiplied by fixed polynomial factors. The actual exponential tower makes these terms O(ρ^η0) after reducing η0, and the exceptional center measure has the same positive-power bound. The a.e.-center Borel–Cantelli sequence ρ_j=e^-√j and nested-ball monotonicity extend the nonnegative intersection sum uniformly to the actual radii (allow enlarged fixed support radius and fixed lag constant). The heat-majority support tail is superpolynomial and harmless as in 2aaf71fc. Thus (2) is not merely the o(a) long covariance statement; it uses the positive-power rate in that authenticated primary theorem. Negative lags use invariance and symmetry.

We also need a quantitative area Gibbs separation for at most three physical visits: for three dates with two successive gaps at least L, their product mean is (∫g_N)^3+O(a^M); if exactly one gap is at least L, the mean is (∫g_N) times the pair mean of the other close dates plus O(a^M). Fix arbitrarily large constant M and choose C_L accordingly. Here and below a coincident date is allowed in the close pair. Proof uses the same relative Gibbs cylinder mixing as native94aed8d9, with bounded local approximation. The genuine radial layer-cake profile approximation of 2aaf71fc permits approximating g_N by a function on symbolic windows [−d0,d0], d0=C_M log1/a, taking representative physical values per cylinder, with L1 error O(a^M) and sup≤1: diameter exponential, and for each radius layer only the physical annulus of that diameter contributes; integrate layers. Uniform choose d0 across N.

For clarity the relative separated cylinder estimate with no dependence on cluster span is seen directly from the maintained normalized future Ruelle potential. For a fixed admissible prefix cylinder A of length n, the conditional backward branch weight p_A=ℒ^n 1_A has Hölder norm ≤C μ(A) uniformly n: Gibbs bounded distortion on a compatible follower first symbol gives a uniformly bounded ratio and Hölder difference of weights by summable potential variations; the compatible first-symbol probabilities have a fixed positive lower bound. If a follower is incompatible the branch weight is zero, handled by the fixed scale part of Hölder norm. Extend to nonnegative prefix functions by summing cylinder values. The Ruelle spectral gap applied to p_A then bounds correlations with a future bounded event/function B separated by k by C μ(A) μ(B) q^k. For two close observations the combined cluster is a single prefix function with bounded values, regardless of its span; for three separated observations split successive blocks, and telescope. Choose L>2d0+C log1/a. This yields the stated O(a^M) triple/pair factorization uniformly in arbitrarily large date gaps after the cylinder approximation. This is exactly the relative-cylinder method of 94aed8d9 rather than an invalid direct use of a physical product's Hölder norm over a long cluster.

## 2. Short zero-net trace expansion with two mesoscopic factors and one truly microscopic factor

For hard P (the soft case treated below), set D_θ=P B_θ P, with B_θ centered by its exact zero Fourier coefficient, and seek the positive second moment

    H_N:=E_Θ Tr(M_Θ D_Θ²).

Use the spectral Fourier expansions from 09c3b8bb. The mesoscopic B has only nonzero d with β_d=s ghat(s d)/(2π), sup≤C s, ℓ¹ sum O(1), and arbitrary power tail outside D0=ceil(a^-A) for fixed A>1 since s≥a. The microscopic M coefficients α_q=fhat(q/N)/(2πN), sup≤C/N; do not truncate its clocks. Exact common-origin integration gives q+d+e=0, so both nonzero d,e selected from the mesoscopic sums force the formerly microscopic q also to be short. The signed expansion is

    H_N=Σ_(d,e≠0) α_(-d−e) β_d β_e exp(−iπ(d+e))
              Tr(U^{-d-e} P U^d P U^e P).                           (3)

All factors are actual unitary words. Since Tr of such a word is bounded by N, the Schwartz tail restriction |d|,|e|≤D0 costs O(Σβtail)=o(a s²), choose fixed tail power large. The hard P trace-norm approximation by actual smooth AW C at the generic center is η_N=||P−C||_1/N, smaller than any designated fixed inverse polylog power by its thin margin. Replace its three occurrences in each word after angular orthogonality, error ≤C N η_N; multiplying α≤C/N and bounded β ℓ¹ gives O(η_N)=o(a s²). This insertion of the hard approximation is made only after the net-clock identity, not a false pointwise angular bound.

For the remaining words all dates are ≤2D0=log^{o1}N. Exact reorder

    U^{-d-e} C U^d C U^e C = (U^{-d-e} C U^{d+e})(U^{-e} C U^e)C.

Actual short Egorov and AW/Weyl calculus with finite derivatives N^o1 give ordinary trace = N times the classical triple integral at dates 0,e,d+e (one common sign convention), plus N^o1 (normalized error N^-1+o1). Summing errors in (3) after α≤C/N gives N^-1+o1=o(a s²). The classical integral is nonnegative, so to upper-bound H_N (itself positive) take absolute coefficients, bounded by C/N and C|β_d β_e|. We obtain

    H_N≤C Σ_(d,e≠0) |β_d β_e| ∫ g_N(x) g_N(F^e x) g_N(F^{d+e}x) dx + o(a s²),              (4)

restricted to short range, but the following upper bound doesn't need the restriction. For soft C instead define D=C B C; use the positive quantity H_N=E Tr(M C B C B C), equal to E||C^{1/2} B C M^{1/2}||_HS². The same three-C expansion gives (4) directly without hard approximation.

## 3. Cluster sum on actual classical triple visits

Sort the three dates 0,e,d+e; adjacent gaps are nonnegative, and d,e≠0. The differences among the three are e,d,d+e (up to signs). If both successive gaps are ≥L, use the separated triple estimate of §1, giving O(a³) after bounded total ℓ¹ coefficient sum (and O(a^M) remainder).

If exactly one successive gap is <L, its pair difference k is one of d,e,d+e, possibly zero in the latter case, and the distant third date factors by Gibbs separation. Bound the mean by C a R_g(k)+O(a^M), R_g(k)=∫g g∘F^k. For fixed k with |k|<L, the sum of |β_d β_e| over any of d=k, e=k, or d+e=k is O(s): for the first two use sup |β| times ℓ¹ sum, for the last use the same convolution bound. Therefore this cluster total is at most

    C s a Σ_(|k|<L) R_g(k)+O(a^M) = O(s a²)+O(a^M),

using R_g(0)≤a+negligible and (2) (no d/e zero is reinserted except in the pair difference k). If both successive gaps are <L, all |d|,|e|,|d+e|≤2L. Bound the triple by the nonzero pair with date e, and for each e at most O(L) choices of d have product coefficient ≤C s². Thus by (2) this remaining cluster costs ≤C s² L a^{1+η}=o(a s²). Coincident dates 0=d+e are included using the nonzero e. Choose M large, so overall

    H_N≤ C(a³+s a²+s² L a^{1+η})+o(a s²)=o(a s²),                    (5)

because s/a→∞, L=O(log1/a). Every term uses the actual generic-ball return structure and Gibbs separation; phases of long orbit weights are not assigned independently. Notice the mesoscopic offset phase ±π was not needed for this particular positive upper bound: any fixed angular separation gives the same estimate, since we used exact net-zero average and took absolute Fourier coefficients. The exact centered subtraction d,e≠0 is essential.

## 4. Conditional trace-norm flattening and legitimate local covariance use

For hard P, D=PDP and for each Θ,

    ||M^{1/2} D M^{1/2}||_1 ≤ ||M^{1/2}P||_2 ||D M^{1/2}||_2.

The first squared mean is E Tr(P M P)=a I_f/(2π) exactly because E_Θ M=(I_f/(2πN)) I. The second squared mean is H_N=o(a s²) from (5). Cauchy in Θ proves (1). For soft C factor instead M^{1/2} C^{1/2} times C^{1/2} B C M^{1/2}; the first squared mean E Tr(C M)=a I_f/(2π), the second is the soft H_N version just proved. This establishes the full stated trace-norm result, not only an unweighted scalar average.

In particular take sharp local microscopic interval M=P_{Θ,I} by positive smooth upper comparison for the factorization (the second bound is still a positive trace in M), and an antipodal sharp mesoscopic interval for E by the same smooth upper/lower squeezing plus positive trace-norm estimate on the difference. More explicitly approximate interval g from above/below by smooth profiles whose integral difference is arbitrarily small. For the positive difference P(E_+−E_−)P, its expected local compressed trace is a s times that integral difference times I_f/(4π²) plus o(a s), by the already proved one-micro/one-meso estimate 09c3b8bb extended to s≥a (same proof with sup β=Cs; d≠0 GK covariance error o(a s/N)). Thus the trace-norm limit extends to sharp opposite strips, in iterated approximation. Any further bounded local multiplier (possibly a Θ-dependent signed matrix with op≤1) is admissible by trace-norm duality; no Fourier restriction on it is needed after (1).

For actual relative QE at the iterated-log hard P, the local Gram a^-1(〈e_i,P e_j〉) in any fixed microscopic window tends to identity in probability, as in 758071db. Then (1) shows that the **local covariance matrix** of the projected actual opposite window eigenstates, normalized by a s I_g/(2π), also tends to identity in expected trace norm relative to the old local Gram; the latter Gram converges in probability on tight counts. This genuinely controls how the antipodal selected spectral population couples to the actual local eigenvectors, not just its unweighted total trace. For example a Gaussian sum of these projected antipodal eigenvectors has these asymptotic local covariance matrices; no claim is made that an individual eigenvector has Gaussian marks.

This width s≫a can be used as the separate small majority-reflection weight ε=s while retaining the same physical aperture fraction a in the 77f805ca coupling (its truncated cot difference/removal and discrepancy estimates only become easier when divided by s≥a). However this conditional covariance does not evaluate the nonlinear local Haar reflection generator and does not prove invariance of the actual mixed probe. At the original width s=a, the close-pair/duplicate contribution s a² is on scale a s² and this proof does not give flattening. Thus no stationarity or Sine₂/J₂ claim, but a new native conditioned two-shore phase control rather than an unweighted macro splitting alone.
