# Mixed native traces: protected cycle-type coherence and a boson–fermion return gap

**BGS-TRACE-510 (scoped).**

**Actual operator and observable.** Set p_j=Tr U_N(10⁻⁸⁰)^j (ordinary unnormalized trace of the j-th power). Both powers j=1,2 stay fixed. The native mixed quantity

    Z_N = p₂ · conjugate(p₁)²

is invariant under U_N↦e^{iφ}U_N; its phase is not an arbitrary quantization convention. It detects a cycle-type correlation that the second-clock radial marginal alone cannot see. For N≡r mod 16, r odd, put d_r=(1+i^r)/(2√2), |d_r|=1/2. Then

    |lim avg Z_N−d_r| < 10⁻⁶⁹,        |lim avg_all odd Z_N−1/(2√2)| < 10⁻⁶⁹.   (1)

The convention p₁² conjugate(p₂) gives the complex conjugate of (1). The corresponding mixed Haar mean is zero already for N≥2. More strongly, the entire complex dimension law on each residue has 2D (Euclidean) Wasserstein distance <3·10⁻¹⁸ from the shifted isotropic walk

    D_r = d_r + (1/√8) Σ_{i=1}⁸ V_i + (1/2)V₉,                             (2)

where the V_i on the right are independent uniform unit complex numbers. In the separate varying-coupling regime τ_X→0, X|τ_X|⁷→∞ the limiting complex law is exactly (2). At the literal τ, the complete family of mixed powers exhibits the relative estimate (7) below. All limits are dimension Cesàro at two *fixed* spectral powers. No conclusion concerning m≈N, Sine₂, or all occupation charges follows.

## Exact one- and two-clock phases

The [actual one-step formula](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md), (5.1)–(5.3), uses v=πτ/125 and

    α=(4+39212v)^(−1/2)−(4+39188v)^(−1/2),
    β=(4−48612v)^(−1/2)+(4−49788v)^(−1/2).

It gives p₁=ζ_N[αe^{i9Nτ/10}+β h_r e^{−i11Nτ/10}]+O(N⁻¹), h_r=e^{−iπr/2}. At the literal parameter |α|<τ and 0<β−1<10³τ by the derivative of (4+x)^−1/2 and v<4τ/125. Set θ₀=Nτ/5. Squaring yields p₁²=ζ_N² G_r(θ₀)+O(N⁻¹), where

    G_r= α²e^{9iθ₀}+β²h_r²e^{−11iθ₀}+2αβh_re^{−iθ₀}.                    (3)

The exact second-clock expression from [the orbit calculation](physical_native_second_clock_dimension_dephasing.md) and [the transfer proof](physical_native_second_clock_literal_moment_transfer.md) is p₂=ζ_N² F_r(θ)+O(N⁻¹), θ=NA(τ), where

    F_r(θ)= C_9 e^{9iθ₀} + C_{−11} e^{−11iθ₀}+C_{−1}e^{−iθ₀}
                                        +Σ_{i=1}⁸ C_i e^{iθ_i}.

The eight additional coordinates refer to distinct unprotected continued cycles. Each C sums the actual positive b_n times its specified bare residue phase, with no division by multiplicity and no erased mixed term. The global powers ζ_N² cancel **exactly** in Z_N, not merely after averaging. Thus Z_N=F_r(NA) conjugate(G_r(NA₀))+O(N⁻¹). Through degree 22 in ℓ¹ no unintended Fourier resonance is present by the [pinned finite-jet separation](physical_native_second_clock_literal_quantitative_law.md); the smaller [first-two-jet criterion](physical_native_second_clock_literal_moment_transfer.md) is also sufficient here since (3)'s three exponent vectors are precisely protected exponents in F. In particular

    lim avg Z_N = α² C_9 + β² conjugate(h_r)² C_{−11}
                                    +2αβ conjugate(h_r) C_{−1}.             (4)

At flat amplitudes α₀=0, β₀=1, h_r²=−1 for odd r, G_{flat}=−exp(−11iθ₀). The flat protected coefficients of F are d_r, −d_r and 0 at exponents 9,−11,−1. Their 9 versus −11 signs use exp(2πi r/2)=−1; the ±i from the respective two-cycle enters both groups, hence d_r=(1+i^r)/(2√2). The absolute ℓ¹ change F−F_flat in the Laurent coefficients is at most 32·10⁸τ/(2π)<6·10⁻⁷². Likewise G−G_flat changes by <3·10³τ in coefficient ℓ¹ by (3). These also imply the coefficient ℓ¹ difference between F·conjugate(G) and its flat product is <10⁻⁶⁹. Equation (4) gives (1), including the exact cancellation of the leading imaginary parts when the eight progressions are mixed.

### Closed radicals and a resolved first correction at the literal coupling

No unknown unprotected stationary point occurs in (4). In fact every protected rooted b_n is an explicit square root. At a protected visit z=(q,p), let c(p)=(−3cos(2πp)+4sin(2πp))/5 and w(z)=t a_{qq}(z)=(125v/2) a_{qq}(z)/π². The preceding one-step source gives a_{qq}/π²=−784/5+(2/25)c(p) on q=0 and 984/5+(98/25)c(p) on q=1/2. All other second derivatives vanish on these equilibrium lines, so the exact linearized step at its image is [[1,0],[w,1]] L. For the two visits with w₀,w₁ the product has trace 34−24(w₀+w₁)+16w₀w₁. Thus b_n=(32−24(w₀+w₁)+16w₀w₁)^(−1/2), including repeated fixed points. To see the stationary prefactor directly, write each one-step linearized map from the generating function with mixed derivative J=F_Qq and use dq'/dp=−1/J; eliminating the intermediate position in the two-step Hessian gives det(−Φ'')=J₀J₁(Tr DΨ²−2). Equivalently differentiate the two matching momentum equations, or multiply the two 2×2 generating-function matrices; this identity holds also when both visits are the same. Hence the radical uses the actual physical marked monodromy and the positive principal amplitude, not an equal-amplitude approximation.

For each q=1/2 fixed repeat, its one-step stability trace is 6−k v, k=48612 or 49788. Its two-step weight is ((6−kv)²−4)^(−1/2)=b₀(1+3kv/16+O(v²)), b₀=1/√32. Their sum is 2b₀(1+9225v+O(v²)). The two-cycle on the same pure line visits p=1/4,3/4: c at these points sums to zero, the derivatives of both one-step stability traces sum to −98400; the two-step radical just proved gives each rooted weight b₀(1+3·98400v/32+O(v²)). Consequently C_{−11}=−d_r(1+9225v)+O(v²) for every odd r. Also β=1+6150v+O(v²), α=O(v), C_{−1}(0)=0. Thus the literal answer is not exactly the flat value:

    |d_r^(−1) lim avg Z_N −1−21525v| ≤ 4·10¹³ v².                       (4a)

For the explicit remainder take complex |v|≤10⁻⁶. |w_i|<.013, the two-step radicand stays within .63 of 32, and the one-step radicands within .05 of 4. All selected roots are holomorphic there, of the positive branch at zero. Each rooted b has modulus <.18, both |α|,|β|<1.02, and the eight/four-root protected coefficient sums are each <1.45. Thus (4), continued with the **constant** conjugates of h_r, has modulus <10. Cauchy's geometric tail after the linear term is at most 2·10¹³v² at physical v (twice that after division by d_r). The correction in (4a) has positive real part at τ=10⁻⁸⁰. Conjugate residues have conjugate answers in (4), so the all-odd value is real. Formula (4a) gives it as (1+21525v)/(2√2)+O(2·10¹³v²).

## A complete law and two exchange sectors

Under Haar on nine phases, the flat product is

    d_r(1−e^{20iθ₀}) − (1/√8)e^{11iθ₀} Σ_{i=1}⁸ c_{i,r}e^{iθ_i},

with |c_{i,r}|=1 the fixed bare phases. The eight shifted angles are jointly Haar even conditional on θ₀; hence their sum is independent of e^{20iθ₀}. This proves the shifted-walk identification (2), and also the terminal joint varying-coupling limit by [the seven-stage theorem](physical_native_finite_dimension_action_filtration.md). In particular the planar mean is d_r and E|D_r−d_r|²=5/4. The phase distribution of Z_N, not merely its modulus, retains the bare odd-residue orientation.

For literal τ use the quantitative note's tensor squared-Fejér kernel with K=floor(10²²/18). It preserves equality of the actual and full Haar integrals on its finite support. For F the coefficient sums satisfy A_F=Σ|C|<4 and B_F=Σ|C|·||frequency||₁<14. For (3), A_G<2, B_G<22. For a real 1-Lipschitz test on the complex plane composed with F conjugate(G), the convolution sup error is at most (A_G B_F+A_F B_G)5/K<580/K (telescoping both factors). Twice this plus the true-to-flat pointwise perturbation <10⁻⁶⁹ proves the W₁ margin in (2). No phase independence beyond the proved finite band was used at fixed τ.

Let S_N=Tr[(U_N⊗U_N)|Sym²] and A_N^−=Tr[(U_N⊗U_N)|Λ²], which are the original symmetric and antisymmetric two-particle return amplitudes. Exchange projection is (I±swap)/2, giving S_N=(p₁²+p₂)/2 and A_N^−=(p₁²−p₂)/2. Therefore

    |S_N|²−|A_N^−|² = Re Z_N       pointwise at every N.                   (5)

Also the pinned limit of |p₁|⁴ is α⁴+β⁴+4α²β² by (3), differing from 1 by <10⁴τ. The pinned mean of |p₂|² differs from 3/2 by <10⁻⁶⁸. Combining both with (4), on each odd residue and on all odd N,

    lim avg |S_N|² = 5/8 + 1/(4√2) + error,     |error|<10⁻⁶⁸,
    lim avg |A_N^−|² = 5/8 − 1/(4√2) + error,   |error|<10⁻⁶⁸.            (6)

The corresponding normalized Haar character energies are both exactly 1 for N≥2 by orthogonality of the two inequivalent irreducible characters (traces themselves remain unnormalized). As an explicit bounded differentiating test one can take Re(p₂ conjugate(p₁)²) multiplied by min(1,4/|p₁|²)min(1,5/|p₂|), divided by 20, defining the clipping factors as 1 at zero. In the native limiting law both factors are identically 1; for asymptotic Haar the independent centered complex Gaussian phases of p₁,p₂ give zero, whereas native tends to within 10⁻⁶⁹ of 1/(40√2).

## Nonzero tower of mixed tensor cycle types at the literal coupling

For every integer 1≤q≤floor(10²²/22), q fixed as N→∞, the spectral-power exponents in Z_N^q are still just 1 and 2. In tensor notation its expectation is the cross inner product between the permutation traces with cycle types (2^q) and (1^{2q}) in U_N^{⊗2q}; this is *tensor degree*, not a single growing trace clock. The exact limiting mixed moment at fixed τ is the constant term of a Laurent polynomial in one variable:

    lim avg Z_N^q = CT_w B_r(w)^q,
    B_r(w) = (C_9 z^9+C_{−11}z^{−11}+C_{−1}z^{−1})
                         ·(α²z^{−9}+β² conjugate(h_r)²z^{11}
                                           +2αβconjugate(h_r)z),   w=z^10.

Indeed the full product to the q-th power has angular Fourier support ||h||₁≤22q. By the previously proved fixed-τ frequency exclusion its progression mean equals the full Haar zero mode with *exact* physical coefficients. Every occurrence of an unprotected variable in this holomorphic mixed power has strictly positive exponent in its own coordinate; it makes no contribution to the zero mode. The protected product only has w exponents −2,−1,0,1,2, as displayed. Its coefficient ℓ¹ difference from d_r(1−w²) is <10⁻⁶⁹ by the preceding bounds. This small perturbation must be controlled *relatively* to d_r^q, rather than by a bound growing as 2^q.

Integrate the constant term on radius |w|=10⁻¹⁷, valid also for Laurent polynomials. On that circle

    |B_r(w)/d_r−1| ≤ 10⁻³⁴+2·10⁻⁶⁹·10³⁴ ≤ 1.2·10⁻³⁴.

For q≤floor(10²²/22), q times this bound is <5.46·10⁻¹⁴. By |(1+e)^q−1|≤q|e|exp(q|e|), integration gives the uniform bound

    | d_r^(−q) lim avg_{N≡r(16)} Z_N^q −1 | < 6·10⁻¹⁴.                  (7)

All these mixed returns on every odd residue progression are nonzero even though their leading magnitude 2^{−q} can be extremely small. Mixing all odd residues replaces the leading coefficient by 2^{−q}cos(qπ/4) with absolute error <6·10⁻¹⁴ 2^{−q}; this proves nonvanishing except when q≡2 mod 4, for which the leading orientation cancels and no global nonvanishing is asserted. For Haar in dimension N≥2q the two cycle types have zero cross moment exactly: in the power-sum/Schur expansion all partitions of 2q are allowed, and symmetric-group character-table column orthogonality gives zero between distinct cycle types. See [Diaconis–Shahshahani (1994)](https://doi.org/10.1017/S0021900200106989). This distinguishes a coherent, explicitly selected family of native cycle-type products; it does not estimate the single-map Heisenberg-time form factor or general high-clock pair correlations.
