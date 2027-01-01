# Full finite Schur-projected matched hierarchy for every physical rational return, with exponential-depth Fourier localization

**Literal and selected scope.** Main fa83288b; actual original odd N, fixed τ. Use db9271eb exact d-return primitive germ, all-clock positive diagonal normalization and trace-class bounds. Extend the existing zero-character selected Schur matching TRACE2423 (all-odd extension TRACE2464) to every physical compatible return at arbitrary d. This gives the entire finite CUE selected reference uniformly and an explicit all-compatible-twist charge Fourier profile. The physical *unmatched* contribution remains unknown, and no independence of actual phase marks is asserted.

## Uniform quantitative return-matched evaluation

Use the same fixed multishift interior determinant-ratio test and source as TRACE2423, scaling at the N-dimensional RETURN spectrum: A_i=e^{−(b+a)/N}e(s_i/N), C_i=e^{−(b−a)/N}e(s_i/N), fixed b>a>0 and fixed list of l shifts. For each d-return, use all true primitive return-map monodromies B_γ' from db9271eb Eq.(2),(3), formal independent unique marker per return primitive. The actual physical trace power germ and finite Schur projection are exactly as TRACE2423, with periods measured in return units. Write M_(N,d) for the selected matched interior positive-ratio expectation, including the same e^{−2al} scalar, and M_N^CUE for the exact finite reference. Both matching coefficient support and phase cancellation are exact: a unit multiplier on B_γ' multiplies each coefficient in its marker degree by the same power; the squared matched norm is invariant by rotation of the formal marker, so M_(N,d) is independent of returned physical θ at fixed d.

The native quantitative inputs of TRACE2423 §1 become strictly stronger with physical time d times each return clock j. From db9271eb Eq.(6), normalized first-lap variance σ_j²=1+O(e^−c d j), no pressure drift. Each individual first-lap squared coefficient ≤C j exp(−c d j), using trace class (4). The proper RETURN-repeat Y_j has variance ≤C e^−c d j: its exact marker variance is (1/j)Σ_(e|j,e<j)e² Σ_(γ':period=e)|Tr B_γ'^(j/e)|². Factor count ≤C λ^(d e)/e and (4) gives ≤CΣ_(e≤j/2) (e/j)exp[H d e−(H−κ)d j], absorbing the factor j in the exponential. There is no need to identify these repeats with physical repeats of least original period; they are true return primitives. Haar-marker Khintchine gives ||Y_j||_p≤C√p e^−c' d j uniformly, by TRACE2423 §1. First laps of distinct return periods independent only within this formal matching, circular, and the collision estimate of that section remains exact.

All geometric-independent source Hall estimates in TRACE2423 §§2–3, including finite leg-boundary (10), annihilator bound (7), factorial weighted identity (11) and radial tail, remain unchanged because return count dimension is N and sources unchanged. The stronger σ_j²≤1+Ce^−c d j gives every one of that proof's evaluation estimates (15),(16),(19) uniformly d with NO exp(C degree/N²) factor: the same derivative tilt uses Σ_j e^−c d j≤constant. Explicitly for arbitrary finite bounded-Frobenius-rank u of degree≤D',

    ||u(X)||_2≤C_l||u||_Hall, ||u(X)||_4≤C_l(2+D')^{C_l}||u||_Hall,
    ||u(X+Y)||_2≤C_l(2+D')^{C_l}||u||_Hall.                     (1)

The last inequality is the exact correlated-repeat Taylor series and Hölder as in TRACE2423 (17),(19), with convergent scalar series from Σ_j e^−c d j≤C; it does not assert independence from X. Thus the original proof with degree D=N^{3/2}, low cutoff L=C0 logN, goes through uniformly for ALL d≥1. For example the high monomial comparison error≤C D² L e^−c L can be made arbitrary inverse power by C0, the weighted low occupation bound (12) is O((log N)^{C_l}/N), the repeat error (18) is O(N^-1/4) after fixing near-2 interpolation, and the radial degree tail is superpolynomial. Hence, after decreasing a fixed ν>0 if necessary,

    |M_(N,d)−M_N^CUE|≤C N^-ν, all d≥1.                       (2)

For d≥C0' logN a sharper bound follows without the low occupation step. Truncate degree at D=N d (ceil); all first laps uniformly Gaussian on ALL support, including j=1. The variance product differs from 1 by ≤C D e^−c d and the collision total is ≤C D²Σ_j j e^−c d j≤C D² e^−c d; for d≥C0' logN these are O(e^−c' d), absorbing polynomial N,d. For repeat Taylor, choose p0=q0=4 (Holder in each derivative product). Exact rank preservation and (1) give for kth Taylor order summed over all repeat multiindices a bound

    C(2+D)^{C_l}||g||_Hall (C√k)^k (Σ_j e^−c d j)^k/k!.

Since the scalar series with k≥1 is O(e^−c d) uniformly d large, the polynomial factor again absorbs into e^−c' d. This is the entire correlated repeat correction, not just its individual variance. The radial Hall tail over degree blocks [2^jD,2^(j+1)D] uses the original fixed δ/N radial scaling and (1), hence Σ_j C(2+2^(j+1)D)^{C_l} exp(−δ 2^jD/N)≤C exp(−c'' d) for sufficiently large C0'. All constants independent d,N even d≫N (polynomial d factors absorbed by its exponential). Combining proves

    |M_(N,d)−M_N^CUE|≤C exp(−c_* d), d≥C_* log N.             (3)

The infinite matched series is thus well-defined by homogeneous L² coefficients, as in TRACE2423, and these quantitative bounds are at the finite Schur projection, not an unjustified application of a close-offset germ to a high-degree cutoff. Actual return determinant, phase and true repeat powers are exact by db9271eb §1.

## Full exponential compatible group Fourier localization

Fix a physical outer clock m in a positive compact Heisenberg band, and for each θ∈Θ_m use its own least return d(θ)|m, with same chosen RETURN-micro test at that actual physical return matrix. Let M_m(θ)=M_(N,d(θ)). This is the selected matched part of the actual positive ratio moment at that specific return (for θ=0 it is the original pinned positive ratio hierarchy). It is not the fixed-clock m return of every θ; this distinction is deliberate. By exact common-period indicator Möbius inversion db9271eb Eq.(17), normalized inverse character Fourier on G_m satisfies

    ||F^{-1}(M_m)−M_N^CUE δ_0||_1 ≤ Σ_(d|m) τ(d) |M_(N,d)−M_N^CUE|. (4)

For d≤C0' logN the contribution is O(N^-ν polylog N) using τ(d)≤d and (2). For larger d use (3) and τ(d)≤d; sum even over all integers d>C0' logN gives O((log N) N^-c C0')=o(1). Thus (4) is o(1) uniform on the physical band despite |Θ_m| exponential; no exponentially many Fourier error terms are accumulated. In particular every fixed-probe selected full Schur matched moment is concentrated on ZERO winding charge in total variation at this true family of least-period rational returns, in contrast to the uniform signed plateau compensation of the two-trace statistic in db9271eb. The exact finite CUE expectation survives every bounded adaptive charge test. This statement concerns the selected part only; the true complete matched+unmatched positive ratio is not shown to be θ-independent, nor does the averaged full compatible-grid Haar result at another clock imply it. No actual pin ratio or BGS universality follows without the actual unmatched term.
