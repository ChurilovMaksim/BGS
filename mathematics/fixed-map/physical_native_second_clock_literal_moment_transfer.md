# Actual fixed coupling: finite moments of the second-clock dimension law

**BGS-TRACE-508 (scoped).**

**No irrationality conjecture.** Here τ is exactly 10⁻⁸⁰, not a dimension-dependent τ_X. Set Y_N=|Tr U_N(τ)^2|² for the *unchanged* map. On each odd residue r modulo 16 its dimension-Cesàro distribution exists; it is a scalar pushforward of the actual cyclic subgroup, possibly a proper one. Its first ten moments agree **exactly** with those of the nine-angle Laurent-polynomial model below using the true amplitudes at this same τ. Consequently

    |lim avg Y_N−3/2|<10⁻⁶⁸,   |lim avg Y_N²−17/4|<10⁻⁶⁵,
    |lim avg (Y_N−lim avg Y_N)²−2|<10⁻⁶⁵.                               (1)

The same bounds hold for all odd N together. This strengthens the two-line variance lower bound without granting complete phase independence at fixed τ. See [the full action filtration](physical_native_finite_dimension_action_filtration.md) for all definitions, the [two-clock stationary formula](physical_native_second_clock_dimension_dephasing.md) for the actual odd sectors, and its amplitude/Cauchy bounds.

## Exact finite character check

In the notation of the filtration write A(τ) for the nine angular increments. On residue r the true leading trace, up to its known unit scalar, is F_r(NA;τ), where

    F_r(θ;τ)= C_{9,r} e^{9iθ₀}+C_{−11,r}e^{−11iθ₀}+C_{−1,r}e^{−iθ₀}
                         +Σ_{i=1}⁸ C_{i,r}e^{iθ_i}.

Each C is the sum of b_n(τ/(2π)) exp(2πi r B_n(0)) from *exactly* those sectors in the second-clock table. In particular keep C_{−1,r}, which cancels at τ=0 but is not assumed to vanish identically. The protected exponents are exactly related by 9−11=2(−1). Let T_d consist of all formal sums of d of the eleven exponent vectors 9e₀,−11e₀,−e₀,e₁,…,e₈, duplicate vectors counted just once; T_0={0}. Fourier differences in |F_r|^{2d} have form ℓ=u−v with u,v∈T_d. A zero formal vector is treated as a true identity. Nonzero formal vectors would contribute to the fixed-t Haar comparison only if exp(i16 ℓ·A(τ))=1.

The first two derivative rows d_j in the action convention A(τ)=τ Σ d_j(2πτ)^j/(j+1) are exactly

    500 d_0 = (100,0,0,8,−8,10−3√2,10+3√2,−10−3√2,−10+3√2),
    10⁶ d_1 = (0,38472736,38442016,39250460,37663260,
                74913111−587520√2,74913111+587520√2,
                78881111−602880√2,78881111+602880√2).

For d=1,…,10, the map u↦(u·d_0,u·d_1) has, respectively,

    11, 65, 275, 935, 2717, 7007, 16445, 35750, 72930, 140998

distinct values, exactly |T_d| in each case. The finite proof is exhaustive, non-probabilistic integer arithmetic, with independent analytic generation of the two rows. Start with T_0, add all eleven vectors per step in a dictionary keyed by the integer exponent, record the corresponding four integral coordinates for the two Q(√2) derivatives after clearing each denominator, and count the distinct four-tuples. `replay_native_two_clock_exact_action_filtration.py` implements this, with per-degree content hashes in `native_two_clock_exact_action_filtration.json`. For an independent check on the coverage, if u unprotected factors are used then their distinct multisets number binom(u+7,7), while the other d−u protected exponents range over −(d−u)+10j for every −(d−u)≤j≤d−u. Thus |T_d|=Σ_{u=0}^d binom(u+7,7)(2(d−u)+1).

**Actual nonresonance, not just formal noncoincidence.** For these differences ||ℓ||₁≤22d≤220. For a nonzero real image x=ℓ·d_j in Q(√2), |x|≥1/(D_j²|x'|) by the nonzero integer algebraic norm of D_jx (x' the conjugate, D_0=500,D_1=10⁶). The displayed rows imply |x'|≤220·81, hence |x|>10⁻¹⁷ for either nonzero jet. At t=τ/(2π) the second-clock disk |t|≤10⁻¹⁴ from the stationary note gives for an action angular coordinate A_i the Taylor remainder after order k at most 4π(|t|/10⁻¹⁴)^{k+1}; protected A₀ is linear. Compared with the scalar term τ(2πτ)^j x/(j+1), the sum of all higher terms for ||ℓ||₁≤220 is less than half its modulus at τ=10⁻⁸⁰, j=0,1. For example the worst order j=1 has an unscaled tail <220·4π·10⁴² |t|³ versus a leading lower bound πτ²10⁻¹⁷. The complete increments are <1 in magnitude after multiplication by 16, so cannot wrap onto any nonzero 2π alias. Thus every distinct u,v gives a vanishing progression average. Consequently the moment is precisely

    lim avg_{N≡r mod 16} Y_N^d = ∫_{T⁹} |F_r(θ;τ)|^{2d} dθ.              (2)

The fixed-clock stationary error O(1/N) does not affect a fixed-degree moment, since the finite leading polynomial is uniformly bounded. This is a finite moment identity with physical amplitudes, not a statement that the full fixed-τ cyclic group equals T⁹.

**Comparison with the explicit walk W of the filtration.** On each odd residue, the sup-norm difference of the true and flat trace polynomials is ≤32·10⁸|t|, since each rooted orbit b_n changes by at most 10⁸|t|. Both polynomials have sup-norm <6 (there are 32 roots of amplitude near 1/√32). Consequently | |F_r|²−|F_{r,flat}|² |<10⁻⁶⁹. Their p-th powers differ by ≤p36^{p−1}10⁻⁶⁹; in particular this is <10⁻⁵³ for p≤10 and <10⁻⁶⁶ for p=2. The Haar pushforward of the flat polynomial is W, with mean 3/2 and second moment 17/4. The sharper first-moment margin in the preceding fixed-clock calculation and the separate second-moment margin imply (1), including after mixing the eight odd residues. There is no claim that these finite moments exactly equal those of W at nonzero τ; the exact equality is (2), and the controlled difference is from the actual stationary amplitudes.
