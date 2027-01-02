# Literal W6 local source corrections and robust fermionic exchange on balanced return-free charts

**Scope.** The maintained native fixed kick, all sufficiently large odd N; same balanced physical source library and exact arbitrary-permutation primitive reconstruction as previous 4c3a8f05. This removes its global O(N^-1) corrected-to-literal amplitude error by retaining actual h-dependent local potential and positive, common duration-independent finite-cylinder source factors. The exact local fermionic exchange kills a high numerator-mask mismatch sector even in polynomial-dimensional mesocharts. It does NOT prove the full canonical unmatched residual, nor the absolute residual of the low-mismatch sector.

## 1. Exact local amplitude representation with all quantum corrections

Use TRACE1249 Eq.(2), TRACE625 W6, the physical-base regularity in `physical_dense_guarded_core_20261202.md` §2 and `native_w6_exact_scalar_pressure_matched_factorization.md` §1. At h=(2πN)^−1, actual rooted W6 ground factor on period d is, uniformly relatively to O(e^−cd),

    ζ_N^d exp(2πiN S_wind) exp S_d(p_h/2+iθ_h),
    p_h=−log λ+2 Re log γ_h, θ_h=Im log γ_h.

Here all physical winding phases are retained, and only the scalar per-step clock calibration cancels at equal total clocks. θ_h and p_h have bounded uniform physical Hölder norms by the actual graph Hölder estimates. Moreover ||p_h−p_0||∞≤C N^-2 and ||θ_h||∞≤C/N by the imaginary first jet and even graph scalar. Periodic p_0 sums equal those of −φ, the actual unstable-log potential; the admitted Hölder Livšic identification gives p_0=−φ+B∘F−B for a fixed Hölder B. Let Δp=p_h−p_0. In closed periodic sums we may **exactly** replace p_h by −φ+Δp, without altering the literal ground amplitudes; no approximate cohomology and no orbit-global residual.

For Hölder f let T_f be the exact equality of the stable/backward telescopes in TRACE1486 §2:

    T_f(u,s)=Σ_(t<0)[f(F^tΨ(u,s))−f(F^tΨ(0,s))]
             +Σ_(t≥0)[f(F^tΨ(u,s))−f(F^tΨ(u,0))].

All f=−φ, Δp, θ_h have uniform exponential term/tail estimates by their common fixed positive Hölder exponent. Taking the minimum of the sup-norm bounds and geometric term bound gives

    ||T_Δp||∞ ≤ C N^-2 log N,   ||T_θh||∞ ≤ C N^-1 log N.         (1)

The T_f have uniform (possibly lower) positive Hölder norm by the standard splitting at half the logarithmic separation (as in TRACE1486), so polynomial-frequency integrands made from them have at most polynomial Hölder loss for each variable. This is stronger than simply replacing b∞ by its first jet and incurring a global clock error.

For each target cycle, apply the exact isolated-seam telescope to f=−φ+Δp and θ_h, separately. True finite-shadow vs isolated comparison is exponentially small in min d_i, with at most polynomial N,k total prefactor, by geometric convergence and actual physical winding action gauge (same TRACE1486/768 as in 4c3a8f05). Since each rooted source occurs once per shore, all source phases cancel. Its positive squared source amplitude is EXACTLY exp S_(d_i)(−φ+Δp) up to the exponentially small target trace correction already estimated. The complete integrand, before positive source transfer, contains the product of those source weights and the following seam factors:

    Π_i exp{ [T_(−φ+Δp)(u_σi,s_i)+T_(−φ+Δp)(u_τi,s_i)
                  −2T_(−φ+Δp)(u_i,s_i)]/2 }
        × exp{i[T_θh(u_σi,s_i)−T_θh(u_τi,s_i)]}
        × exp{−2πiεN[Q(u_σi,s_i)−Q(u_τi,s_i)]}.               (2)

In particular the correction involving the original sources is real and local. After exact positive-area transfer below, use e^(T_φ)=A(u,0)B(0,s)/q from TRACE1486 Eq.(1). The factors of A,B cancel under the two bijections; the original exp(−T_Δp(u_i,s_i)) does not disappear. Define the corrected **exact** connector

    K_h(u,s)=√q(u,s) exp(T_Δp(u,s)/2+iT_θh(u,s))
                      exp(−2πi εN Q(u,s)).                     (3)

Thus the final local connector has the actual quantum potential, not merely its first-jet approximation.

## 2. Positive finite-cylinder density, retaining all source quantum weights

Use the fixed mixing physical Markov coding of `weighted_periodic_equidistribution.md` §§3–5. Let J=ceil√N times a fixed small positive constant (not the geometric source goodness threshold), choose all admissible centered [-J,J] symbolic cylinders C, area μ_C=ν_0(C)>0. Diameter projected C ≤C_0 ρ^J. Outside area-null Markov boundaries, their projected atoms partition the physical torus. By TRACE1249, the actual pressure P(p_h)=0 exactly, and the same fixed complex Hölder ball about p_0 permits the marked estimate (3.4) uniformly at p_h. Indeed apply the same Cauchy derivative proof to E_d(p_h+zA), with unchanged fixed radius, and pressure derivative ν_h(A) since P(p_h)=0. Thus for EVERY admissible centered cylinder C we have

    Z_h(d,C):=Σ_(σ^d y=y,y∈C) exp S_d[p_h∘π](y)
                 =ν_h(C)+O(exp(−c d+CJ)).

Here all symbolic periodic points, including boundary duplicates and proper repeats, are retained. The Gibbs lower bound at p_0 gives μ_C≥exp(−C'J). Define the **duration-independent** density

    r_N(C)=ν_h(C)/ν_0(C).                                     (4)

Its uniform deviation from one is much smaller than the direct O(d/N²) weight estimate at a physical long period! Choose an AUXILIARY integer d0=ceil(A J), with fixed A large enough that cA exceeds all mark and lower-bound exponents by a fixed margin. Compare the positive weights at p_h and p_0 on this SAME d0-period symbolic set; all ratios in [exp(−C d0/N²),exp(C d0/N²)]. Both symbolic marked estimates give their equilibrium atom mass up to O(exp(−c d0+CJ)). Divide by μ_C and use its Gibbs lower bound. This proves

    0<r_N(C)=1+O(J/N²+exp(−c'J))=1+O(N^−3/2),                (5)

uniformly on EVERY nonempty admissible cylinder, since J∼√N. For any actual period d≥d_*≫J, its normalized marked mass then differs from r_N(C) by O(exp(−cd+C''J)). No differentiability or product structure of the true p_h equilibrium is needed. The fixed area atoms carry a **common** duration-independent correction, because exact zero pressure has eliminated the Gibbs normalization drift.

Define r_N(x) as that atom constant on the full-measure partition, arbitrary in [1/2,2] at boundaries. Integrating a marker against μ(dx)r_N(x) gives its actual positive p_h-weighted periodic sum up to the following controlled errors: replace each marker value on an atom by any representative; its oscillation is bounded by its Hölder norm times exp(−cJ). The symbolic positive weights sum O(1), and the sum of absolute atom mass discrepancies is O(exp(−cd+C_2 J)) (there are at most exp(CJ) atoms). The boundary periodic mass of §§4–5 is O(e^−cd) at p_0 and remains so at p_h by sup difference; hence symbolic-to-geometric comparison, including improper lifts, costs O(e^−cd) times sup marker. Proper periodic repetitions and non-good source self/cross events have the same exponential costs as in the actual return-free source proof: their joint p_h weights are bounded by exp(C Σ_i d_i/N²)=1+O(1/N) times inverse-unstable weights. This multiplier is used ONLY for an unsigned bad-event bound, never a signed coherent sum.

For hard kept fine intervals whose widths/gaps are inverse powers of N, one may replace boundaries by collars of width exp(−c'J) for this comparison only. An atom intersecting a hard boundary is contained in the exponentially small physical area collar by its diameter, and (5) keeps its density bounded; a union of polynomially many such boundaries costs polynomial times exp(−c'J). The original physical subset is unchanged. For products of k source markers and corrected connector factors, uniform norm plus a single-variable Hölder bound costs exp(C k log N) at worst. When k log N=o(√N), all transfers and multi-seam shadow errors summed over label schedules, clocks and masks are exp(−c''√N). This proves the balanced local formula with no O(1/N) global signed error:

    ∫ Π_i K_h(u_σi,s_i) conj K_h(u_τi,s_i)
                      × R_N(u_i,s_i) du_i ds_i,           (6)
    R_N(u,s)=r_N(Ψ(u,s)) exp(−T_Δp(u,s)),
    ||R_N−1||∞≤C N^−3/2.                                       (7)

All permitted proper endpoint-cell constraints are retained in the integral. The formula is for each fixed source-duration vector and pair of permutations. The residual corrections are positive, duration-independent single-source factors, with a uniform small pointwise relative error; no unjustified stationarity or independence of the quantum amplitudes has been inserted.

## 3. Exact finite local sign compensation despite non-exchangeable duration corrections

Fix relative π=σ^-1τ, use the same label-permutation convention as previous 4c3a8f05 (equivalently relabel u by its upper successor index). After changing the u integration variables, both connector product (3) and all summed proper endpoint-cell constraints depend only on π. The original source factors become

    W_σ(u,s;d)=Π_i R_N(u'_(σ^-1 i),s_i),                (8)

where durations and s coordinates remain fixed. If a contrary convention writes π on the codomain instead of domain, replace it by the corresponding inverse/conjugate; the bijection argument below is unchanged. It is crucial that R is a single-source factor, NOT a global O(1/N) error; (8) is now independent of durations, and only one coordinate is matched to each source.

Fix numerator-selected label subsets A (upper) and B (lower). The determinant signs are (−1)^|A| sgn(σ|A) and (−1)^|B| sgn(τ|B). Admissible σ satisfy σ(A)=A and σπ(B)=B. They biject four domain atoms of (A,π(B)) onto corresponding codomain atoms of (A,B). In the codomain block A\B choose disjoint transpositions, and similarly B\A. The total number r is floor(|A\B|/2)+floor(|B\A|/2). Each transposition composed on the left with σ and τ preserves all constraints and π but flips exactly one selected cycle sign. All these transpositions commute and act freely in a 2^r orbit (σ bijective). In (8), a given transposition exchanging i,j changes **only** the two local factors of labels i,j, independent of all other disjoint transpositions. Thus summing over each signed orbit factors into r simple differences of two products; (7) gives |R_i R_j−R'_i R'_j|≤C_1 N^−3/2, while untouched R≤1+C N^−3/2. For normalized average within the orbit,

    |E_ω sign(ω) W_(ωσ)| ≤ (C_1 N^−3/2)^r (1+C N^−3/2)^k.                (9)

Equivalently this follows from the overlapping-local-support highest Walsh bound, but here the support is exactly disjoint. Sign compensation occurs **before integrating** even with the true unequal duration corrections and actual h-dependent connector. Numerator degree mask is Σ_(i∈A)d_i and Σ_(i∈B)d_i, fixed throughout this exchange, so ANY triangular/output-clock mask remains fixed; all coefficients can be selected or convoluted with common matched spectators without damaging this identity. The physical coefficient degree signs are unaltered. This does not claim zero for a finite nonzero mismatch, only its explicit power suppression.

## 4. Polynomial-dimensional charts and actual high-mismatch deletion

Use Δ=N^−1/2+δ, fine cell width b=N^−1/2−δ/2 and trimmed fraction η=N^−δ/2, with a sufficiently small fixed δ>0. Minimum gap η b=N^−1/2−δ, and seam recovery horizon T=C_0 log(Δ/(ηb))+O(1)=(2C_0δ+o(1))logN. The geometric return-free packing proof of c3cdd88a is quantitative: bad-center area ≤C T λ^T[(Δ(1+Lip^T))]^(2β²). At δ=0 the exponent has negative margin −β²; all extra exponents are linear in δ. Thus for δ sufficiently small this is o(1). Greedy removal of ≥c Δ^-2 candidates by conflict degree C T(1+Lip^T)² leaves ≥N^(1−Cδ) mutually return-free chart balls, and at most C N. The chart coordinate regularity and actual shadow errors are uniform. The original source-goodness at J0=ceil√N excludes all false comparisons, while T=O(logN)=o(J0) and d_*≥N^(2/3)/4≫J0. The whole intrinsic cut recovery, including both pseudo-orbit collections, exactly the same k! labels, all cell constraints, and mutual chart disjointness follows by the quantitative proof of 4c3a8f05 §1 and c3cdd88a §2: their inequalities require only d_*≫J0≫T, max seam scale CΔ→0 and exp shadow error o(ηb). In particular no new assumption of comparable axis spacings is used. The charts have effective dimension D=N q(c)Δ²∼N^(2δ). The flat Fourier approximation is in operator norm o(1) when δ smaller still: √D[Δ^γ+NΔ^(2+γ)+N^-1 logN]→0 by fixed γ>0, though we need only bounded modulus for high-mismatch deletion.

Let 3≤k≤N^(1/3), all compositions with total m0≤2N and min d_i≥N^(2/3)/4. A single labeled continuum integral with the signed exchange performed is bounded in absolute value by

    (C Δ²)^k (C N^−3/2)^r (1+C N^−3/2)^k,                              (10)

since all 2k connector moduli are uniformly bounded, all domains have area ≤Δ^(2k), and (9) holds pointwise after relabeling u with the exact proper cell predicates. Summing all σ at each fixed π costs k!, canceled by the exact physical label quotient. Then sum ≤k! relative permutations and ≤4^k masks, and all compositions ≤binom(m0−1,k−1). Their combined combinatorial count ≤4^k k (2N)^(k−1); there is no extra cell-label entropy because all cell predicates are in the single integrated domain. Input and output clocks each cost O(N), chart count ≤CN, and the triangular derivative multiplier normalized by N² is uniformly bounded per monomial (only a constant number of terms in TRACE1210, individual degrees ≤O(N)). Hence the total **actual signed coefficient contribution** from a sector selected by any duration/clock/mask predicate invariant on the exchange orbits, with r≥a k for a fixed a>0, is bounded by

    N^C Σ_k (C N^(2δ−3a/2))^k + O(exp(−c√N)).                   (11)

The polynomial prefactor C can be taken fixed independently of k,N; it absorbs all k and chart/clock factors above. Choose δ<a/4 and the prior geometry smallness. For k≥ceil(logN), (11) is exp(−c' (logN)²). The exact physical errors after the full schedule entropy remain exp(−c√N), because k logN=o(√N); no uncontrolled global O(1/N) error is multiplied by an exponential unsigned mass. In particular any fixed positive-fraction numerator symmetric difference of a polynomial-order balanced library is deleted in the literal signed triangular representation, including unequal durations and the exact fixed kick. Low-mismatch masks (including A=B) are not deleted by this theorem, and the full spectral limit remains open.

The original trace/ratio representation still requires the complete unmarked primitive determinant for a self-inversion identity; this selected class is not made self-inverse by the present proof. The result is a local sign-exchange statement for the actual monomials of the complete representation, not an equality of arbitrary marked determinants.

**Absolute small-chart corollary.** For the prior slow R=loglog N mesocharts and k≤A R², full coefficient absolute throughput per chart is N^o(1) by the exact permutation/composition factorial and chart area. Replacing Π_i R_N by 1 costs O(k N^−3/2) termwise. Across all ≤CN charts this is N^−1/2+o(1)=o(1), even for the full selected unsigned derivative norm. Thus in these slow chart families the continuum hook representation with the exact quantum kernel (3) is valid with absolute o(1) error globally, not only relative to the superlinear direct family. This upgrade relies decisively on exact pressure zero and the auxiliary length A√N comparison, not on treating the literal p_h equilibrium as area. If one completes with matched spectators, a positive-shell or duration argument is still needed before the exceptional triangular shell multiplier O(N) can be used; this corollary alone is for the raw triangular coefficients (bounded normalized monomial response).
