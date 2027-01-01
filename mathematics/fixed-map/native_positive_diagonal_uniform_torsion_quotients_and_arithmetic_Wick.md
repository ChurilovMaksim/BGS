# Exact native positive diagonal uniformity on polynomial finite quotients, torsion displacement profile and arithmetic Wick contraction

**Companion.** Uses `native_exact_positive_diagonal_finite_group_homoclinic_Fourier_compression.md` SHA a981960c12dac0f3e99fe9a56cf38045999c8a5209f7153e66d2d8b04747f9a9. Keep the same true odd N, literal fixed τ, proportional m∼N, exact full/primitive positive W6 diagonal μ_(N,m), no phase averaging. This proves an additional actual arithmetic consequence: every NONTRIVIAL compatible character of polynomially bounded additive order has superpolynomially small positive diagonal Fourier coefficient, despite the infinite structural Gibbs measure being non-Haar and having nondecaying harmonics on dynamical frequency orbits. Consequently the positive diagonal weights are uniformly distributed on every polynomial-size quotient, with explicit arithmetic echo profile for actual same-geometric displacement, and matched Wick corrections carrying only deterministic finite quotient charges. This does not evaluate the complex unmatched signed interference or the zero-twist eigenvalue law.

## 1. Sparse boosted labels have no nonzero low-order character

Write A=L^T, G_m^≅Z²/(A^m−I)Z², λ=3+2√2. Consider a finite dual character in the sparse orbit-sum library

    k mod (A^m−I)Z²,   k=Σ_(j=1)^r A^(t_j)n_j, 0≤t_j<m, |n_j|∞≤K.

Drop zero vectors and combine the list of occupied dates when choosing a gap (coefficients need not be combined or their height changed). If all vanish, the character is trivial. Otherwise its distinct occupied dates on the m-cycle number ≤r; the largest empty cyclic gap measured between successive occupied dates (including wrap) is ≥m/r. Rotate the cut by an integer amount s so the center of this gap is at the seam (integer rounding costs ≤1). Every occupied date after that rotation, reduced modulo m, lies between g/2−1 and m−g/2+1, with g≥m/r. The same property holds if only one occupied date, with gap m. Repeated original dates cause no additional gap price. For sufficiently large m/r these inequalities imply margin m/(3r). As A^m=I on the finite dual quotient, the rotated character A^s k has the integer representative

    k' = Σ_(j=1)^r A^(u_j)n_j,   m/(3r)≤u_j≤m−m/(3r).

Its additive order is the same as the original (A invertible on the quotient). Suppose there is an integer Q≥1 with Q times this character zero. Then Q k'=(A^m−I)v for an actual integer v∈Z². Stable and unstable projections of A give by real hyperbolicity

    |P_s v| ≤ C Q K r λ^(−m/(3r)),
    |P_u v| ≤ C Q K r λ^(−m/(3r)).                               (1)

Indeed the stable inverse of A^m−I is bounded, so sum the stable λ^(-u_j) factors; the unstable inverse has size O(λ^-m), so sum λ^(u_j−m). We use the crude r factor, no assumed separation of other dates. For any r≥1 with m/r large enough and

    C' Q K r λ^(−m/(3r))<1,                                      (2)

the two fixed-projection bounds imply Euclidean norm |v|<1. Hence v=0, Qk'=0 in Z², k'=0 in Z² and therefore the character is trivial. This exact integer obstruction uses no character approximation or coprimality with N; the relevant condition is additive order, not size of an integer representative (which can be very large).

## 2. Uniform native diagonal on finite quotients

Take any fixed D>0 in the companion Fourier compression, r=C_D log N, K=N^C_D (ceil as needed). For m≥aN and any Q≤N^B with B fixed, (2) holds uniformly for sufficiently large N because m/r≫log N. Therefore every nontrivial compatible character of additive order at most N^B lies OUTSIDE S_(m,r,K), and the exact physical full or primitive diagonal satisfies

    sup_(χ≠1, ord χ≤N^B) |hat μ_(N,m)(χ)| ≤ C_(B,D) N^-D.        (3)

The companion also permits any fixed 0<ξ<1/2 with r~N^ξ,K=exp(C N^ξ) and outside error exp(−cN^ξ). Then (2) holds for Q≤exp(c_1 N^(1−ξ)) with sufficiently small c_1 depending on proportional corridor and r's chosen constant, giving the same stretched-exponential cap on all such nontrivial finite-order characters. This larger-order statement concerns INDIVIDUAL Fourier coefficients; for total variation on an entire quotient one must also account for the quotient's size.

For any surjective homomorphism π:G_m→H with |H|≤N^B, every nontrivial H-character pulled back has additive order ≤|H| and remains nontrivial. Thus by finite Fourier inversion and (3), for the probability ν=π_*μ,

    sup_(z∈H) ||H| ν(z)−1| ≤(|H|−1) C_(B,D) N^-D.

Choosing D arbitrarily large yields relative sup uniformity to any inverse power, hence the same total-variation statement. For a nonsurjective map apply it on its image subgroup. Nothing depends on the shape, height, conductor or explicit basis of π. On quotients of size exp(o(N^ξ)) the stretched-exponential version above gives exp-small relative error. The precise consequence here is that actual positive W6 diagonal weights, which are non-Haar as measures on the bare torus, nevertheless push forward nearly uniformly to ALL polynomial-size finite quotient groups. This distinction between continuous geometric frequencies and low-order torsion characters is essential.

## 3. Exact primitive geometric diagonal displacement on every such quotient

Use the actual primitive normalized diagonal μ=μ_pr and Z_m=Σ_(P_m)|β|²=1+O(e^-cm). A genuine opposite-sign same-primitive pair has roots x,L^j x, j=0,…,m−1 uniquely. Its signed product is exactly |β(x)|², not a phase-averaged weight. The complete same-primitive displacement law normalized by mZ_m is therefore

    𝒟_m = (1/m)Σ_(j=0)^(m−1) (L^j−I)_* μ.                       (4)

This is the positive law of main `native_primitive_diagonal_displacement_fourier_profile.md` (including zero lag); that source gives geometric convolution limit and Fourier at ordinary representatives of controlled height. Here for ANY π:G_m→H of size polynomial, its pushforward under each map π∘(L^j−I) is uniform on the ACTUAL image subgroup, by §2 uniformly j, even though F_j may have large coefficients and π need not commute with the clock. Thus in relative total variation (ordinary TV is sufficient),

    π_*𝒟_m = (1/m)Σ_(j=0)^(m−1) Unif(im[π∘(L^j−I)]) + O_D(N^-D).    (5)

These mixture components need not be the same subgroup. Their probabilities and image subgroups are exact arithmetic, not universal Haar on H in general. For any fixed bounded test on H (even adaptively chosen), (5) gives the actual diagonal statistic with arbitrary inverse-power error. For any H-character χ the right Fourier value is the exact fraction of dates j for which χ is trivial on that image, up to arbitrary inverse-power error. This is a true arbitrary-height compatible-character diagonal profile, distinct from the existing continuous representative estimate and exact arithmetic graph count without physical weights.

For the natural quotient Q_m=G_m/N G_m, N=41^n, write L=[[3,-4],[-2,3]] (or transpose/inverse, same arithmetic). Identifying G_m with Z²/(L^m−I)Z² by x=(L^m−I)^−1 b gives Q_m≅Z²/[(L^m−I)Z²+N Z²], clock action b↦Lb. The mod41 eigenvalues of L are 37 and 10 (sqrt2=17), each of order 5. Thus if 5∤m, L^m−I is invertible mod 41 and the quotient is trivial. If 5|m, the exact base identity for M^T=[[3,2],[4,3]] is

    (M^T)^5−I = 41 [[82,58],[116,82]],

whose quotient determinant is −4, a unit mod41. Transposition/inversion preserves invertibility of the scaled difference: B^-j−I=−B^-j(B^j−I). By binomial induction, for 5|j>0, L^j−I=41^(1+v_41(j)) times a matrix invertible mod41. Indeed raising I+41^u C, with C invertible mod41 and u≥1, to the 41st power gives I+41^(u+1)(C+41C') since all intermediate binomial terms have extra 41 and degree≥2; raising to exponent coprime to41 preserves u. Hence put a=min(n,1+v_41(m))≥1; then Q_m≅(Z/41^a)^2, and im(L^j−I) is all Q_m for 5∤j, and 41^min(a,1+v_41(j)) Q_m otherwise, with j=0 image {0}. The exact order of L modulo 41^a is d=5·41^(a−1), dividing m. Average over one d-cycle of j in (5). The actual positive primitive diagonal displacement pushed to Q_m is therefore, up to O_D(N^-D) in total variation,

    (4/5) Unif(Q_m)
      + Σ_(b=1)^(a−1) [40/(5·41^b)] Unif(41^b Q_m)
      + [1/(5·41^(a−1))] δ_0.                                  (6)

For a=1 the sum is empty. The fractions follow from one fifth of dates divisible by5 and their exact geometric 41-adic valuations, with the final residue j=0 mod d. They sum to one. In particular every nontrivial Q_m character of exact additive order 41^c (1≤c≤a) has normalized same-primitive diagonal Fourier value

    1/(5·41^(c−1)) + O_D(N^-D),                                 (7)

since it is trivial on 41^b Q_m iff b≥c, and the sum of those weights telescopes. At high c this can be tiny, at c=1 it is 1/5, not a uniformly vanishing geometric frequency nor Haar. The original unnormalized same-primitive contribution has factor m Z_m. This is a concrete quantitative arithmetic echo in the actual positive diagonal that any signed residual cancellation must respect.

## 4. Polynomial-charge marked Wick contraction with actual independent UNIFORM arithmetic factors only on collapsed pairs

Use the exact literal marked Wick contraction of SHA1d7a02a34cf865c7ce4d41f7dcfe1412f3cc7326a2006737b769eea1dcf831fb for primitive affine networks of nonzero integer columns, any fixed signs/clocks and offsets. Keep the affine vertex/root constraint and external full characters. Suppose a further test is a bounded function J(c) of a homomorphic charge c=Σ_i Q_i(x_i) into any fixed or growing finite group C with |C|≤N^B, and no extra nontrivial deck test outside this polynomial-order quotient (or keep such external tests explicitly inside pair factors, as below). Expand J on C by normalized finite Fourier; its Wiener norm ≤sqrt|C|·||J||∞. For a retained collapsed opposite-sign pair (i,j), x_i=x_j=y, m_i=m_j, c_i+c_j=0, the pair's contribution to the charge is (Q_i+Q_j)(y) in C, and its exact diagonal amplitude mass Z_m^pr, independent of all remaining affine singletons. Since the pushforward of μ_pr by this pair charge map is uniform on its image H_(ij) by §2, replace this pair by its mass Z_m^pr times an independent uniform ARITHMETIC charge c_(ij)∈H_(ij), with arbitrary inverse-power error. The other physical root labels, signs, clocks and affine constraint of the singleton score are all retained exactly.

Equivalently in each Fourier coefficient of J use the pair factor Z_m^pr if that character is trivial on H_(ij), and zero otherwise (up to superpoly). Summing those coefficients gives precisely the bounded mask averaged over a sum of independent uniform charges for the retained paired blocks, now as an actual deterministic arithmetic factor in the Wick contraction. The Möbius sign (−1)^#pairs is unchanged; every previously discarded same-sign/noncollapsed/higher collision remains exponentially small by the marked harmonic/network theorem. Remaining singleton factors have only polynomial Fourier sup bounds, since each genuine one-leg signed rooted Fourier sum has cap N+C and the affine constraint is resolved by probability-normalized character average, hence the inverse-power error may be chosen large enough to absorb all such factors and fixed-order clock counts. Crucially this is uniform arbitrary bounded ADAPTIVE masks of the polynomial-size charge, not only one chosen character.

If additional external deck characters are present, the pair factor is Z_m^pr·hat μ_pr at the combined external character times the extra polynomial-charge pullback. Uniform quotient replacement still applies if the combined pair characters all have polynomial additive order (not if fixed external characters have arbitrary high order); otherwise retain the exact D_m(χ) and its Fourier compression bound. We introduce no independent physical orbit or eigenphase randomness: the auxiliary uniform arithmetic factors express the actual positive diagonal pushforward on these exact finite quotients. The surviving unmatched signed primitive singleton affine scores are not determined. No actual Half, J₂ or Sine₂ closure follows from the positive quotient law alone.
