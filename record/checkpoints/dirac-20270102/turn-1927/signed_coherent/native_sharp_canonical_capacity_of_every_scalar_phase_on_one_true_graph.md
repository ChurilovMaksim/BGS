# Sharp full canonical capacity of every bounded scalar phase completion of one actual long classical coherent graph

Use the unchanged fixed FM001 map F in its physical chart, its normalized true grid packets Gₓ extended constant on square cells of area N⁻², and the original tent w from 824cfe0e. W₁v(x)=√N⟨Gₓ,v⟩ is an isometry. Consider the most general single-long-graph scalar bridge of this specified form,

    K_{m,a} = W₁* M_a P_m W₁ = N ∫ a(x) |Gₓ⟩⟨G_{Fᵐx}| dx,     P_m f=f∘Fᵐ,

where a may be ANY measurable complex function, including an independently chosen physical/prequantum phase at each point and each date m, or a phase fitted after observing the true Uᵐ. The graph Fᵐ is always the literal unperturbed-by-noise classical time-m map; no independent endpoint sampling substitutes for it. No requirement of derivative estimates on a. Finite packet phases can be chosen arbitrarily; the following *capacities* and the Gaussian constant are phase-convention invariant. This is a model-class obstruction for that one coherent graph integral. It is not a bound for unprojected path integrals, Fourier integral operators with nonunit half-density amplitudes, or the true quantum canonical scalar itself.

**Actual sharp answer at every late date.** Uniformly for every bounded measurable |a|≤1 and every m≥C_J log N, put

    r_m = sup_a |tr_N K_{m,a}| = ∫ |⟨G_{Fᵐx}, Gₓ⟩| dx = 2/N+O_J(N⁻ᴶ).               (1)

Every J is available by increasing the fixed C_J. The supremum is attained exactly at every date simultaneously by a SINGLE function of two packet cells, independent of the date: a(x)=χ₀(x,Fᵐx), χ₀(x,y)=conj(⟨G_y,Gₓ⟩)/|⟨G_y,Gₓ⟩| (set χ₀=1 at zeros). The same statement, with the same coefficient 2, holds with an arbitrary single physical Weyl translation W_s inserted inside the normalized trace, uniformly over all s and over s chosen separately at each clock. Use its own χ_s, not one alleged common optimizer for all translations.

**Original canonical tent, no selected dates.** In the unchanged weights w(m/N), with a separate bounded phase on each actual Fᵐ graph or using the above single calibrating phase,

    sup_{all |a_m|≤1} Σ_{m≥1} w(m/N) |tr_N K_{m,a_m}|²
          = (32/3+o(1))/N.                                                             (2)

For ANY desired complex traces b_m on the full support, the smallest amplitude budgets s_m=‖a_m‖∞ to realize them are individually EXACTLY |b_m|/r_m (allow unnormalized amplitudes). In particular for the *actual* q_m=tr_N Uᵐ put W_N=Σ_m w(m/N). The minimum over all such unrenormalized one-graph representations of its complete traces is

    min (1/W_N) Σ_m w s_m² = (1+o(1)) (N²/(4 W_N)) V_N,
    V_N=Σ_m w |q_m|²,       W_N/N→8/3.                                                 (3)

This is multiplicative and uniform for arbitrary q_m, including all zeros; no assumed estimate on their size. If the actual canonical V_N tends to 8/3, the minimal weighted root-mean-square ceiling must be (1/2+o(1))√N. The same lower bound holds for approximate reproduction with weighted squared error o(1) by the triangle inequality. If it does not tend there, the exact capacity formula (3) still applies. Thus the absence of the native oscillatory phase from an untwisted model is NOT the only obstruction: adding even the optimal phase, including arbitrary one-date-dependent scalar actions, loses a full factor N in the squared canonical energy unless the amplitude is amplified. This does not evaluate V_N, J₂ or Sine₂.

**Entire quantum map at every actual date, unconditionally.** For any unitary B on the true physical fibre, possibly B=Uᵐ itself, and any |a|≤1,

    |tr_N(B* K_{m,a})| ≤ (1+O_J(N⁻ᴶ))/√N,    m≥C_J log N.                             (4)

Moreover ‖K_{m,a}‖_{2,N}≤C/√N, where the normalized Hilbert–Schmidt norm of every true Uᵐ is one. Hence even if a can inspect its entire spectrum and all matrix elements, its normalized HS distance from Uᵐ is at least 1−C/√N. More generally, to approximate a unitary in normalized HS to error ≤ε with arbitrary scalar amplitude, (4) requires ‖a‖∞≥(1−ε−o(1))√N. These are simultaneous in B, m and all frequency/regularity profiles of a. The conclusion that the whole propagator cannot be obtained without large multiplicative weights requires no conjectural statement about its traces.

### 1. Positive true cell intersection before any phase choice

For each true pair of cells X,Y, let p_m(X,Y)=area(X∩F^{-m}Y). For all J one has, simultaneously in every cell,

    p_m(X,Y)=N⁻⁴[1+O_J(N⁻ᴶ)]     (m≥C_J log N).                                        (5)

Indeed smooth each indicator on width N^{-K} with a positive bump, L¹ error O(N^{-K}) uniformly and polynomial C¹ norms. The area-preserving F and uniform sup≤1 bound the approximation error even when the other indicator is composed with Fᵐ. Use exponential correlation for the fixed genuine area Gibbs map, with K>J+6 and fixed enlarged C_J. No actual phase is smoothed and no derivatives of Fᵐ, characteristic arithmetization, or unphysical cell Markov iteration is used. At finite m the p_m need not be exactly products. Equation (5) transfers ALL positive independent-cell functionals with relative error O_J(N^-J), regardless of support, tests, or adapting to the full U. For normalized individual tests the inequality in (4) is immediate by Cauchy: in the product cell measure E|⟨G_y,B*Gₓ⟩|²=Tr(BB*)/N²=1/N by the two true tight frames. Equality in the scalar phase optimization follows by the phase choice in (1). When b_m≠0, use its scalar phase and amplitude |b_m|/r_m times χ₀; b_m=0 needs amplitude zero.

For the stated HS bound, expand Tr K*K in two copies of the genuine x argument and remove the two factors a in absolute value. With phase-independent overlap O(x,y)=|⟨Gₓ,G_y⟩|,

    N⁻¹Tr K*K ≤ N Σ_{X,Y,X′,Y′} p_m(X,Y) p_m(X′,Y′) O(X,X′) O(Y,Y′).

Apply (5) termwise. This is ≤(1+o(1)) N (E_{ind} O)²=O(1/N) by the Gaussian average below. No independence of x and Fᵐx was used inside a phase-sensitive quantity. Prequantum or violently oscillatory choices of a cannot invalidate this absolute bound.

### 2. Absolute Gaussian normalization and torus aliases

In independent uniform cells Weyl covariance of the coherent rays, regardless of attached phases, gives E O=N⁻² Σ_{k∈(Z/N)²}|⟨G₀,W_k G₀⟩|. The same formula holds with a single W_s inserted by permutation of the cells. For (G_0(j)=c_N\sum_{\ell\in\mathbb Z}\exp[-\pi(j+\ell N)^2/N]), choose centered integer representatives |k_i|≤N/2. Completing the square and Poisson summation in the first position index, as in TRACE1388/2218 and `native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md` §2, express the overlap up to its arbitrary unit scalar as the sum of terms with absolute values

    (1+O(e^(−cN))) exp[−π((k₁+ℓN)²+(k₂−rN)²)/(2N)],    ℓ,r integers.

The central term is positive in ordinary midpoint convention. For |k|∞≤N/4 all other terms cost O(e^(−cN)). If N/4<|k|∞≤N/2, every term costs O(e^(−cN)) after summation of its periodized tails (in at least one coordinate the nearest representative is ≥N/4); no indexing alias beyond N/2 is inserted. Summing the central Gaussian over Z² gives 2N(1+O(e^(−c′N))) by Poisson summation, and its exterior tails are exponentially small. Thus

    E O=2/N+O(e^(−c″N)).                                                                (6)

Equations (5),(6) give (1). The positive-weight support of the tent is within [5N/4,7N/4], hence all its dates satisfy (5) for any prescribed J eventually. Then Σ w r_m²=(4/N²)(1+o(1))W_N, proving (2),(3). Arbitrary sums of graph branches on the SAME Fᵐ may be combined, bounding s_m by their total absolute amplitude budget; a bounded number with bounded ceilings still gives only O(1/N) complete canonical energy.

### 3. Sharp scale to realize every matrix exactly at a late single date

For completeness the exact phase-realization body can be read from the true joint cells. Nonatomic volume on each X∩F^{-m}Y permits a unit-modulus phase whose average on that set is ANY preassigned unit-disk number (split into two measurable pieces of suitable masses). Thus, even allowing only phases of modulus exactly one, the body at date m is exactly the complex zonotope

    {N Σ_{X,Y}p_m(X,Y) c_XY |G_X⟩⟨G_Y| : |c_XY|≤1}.

This identity conditions on actual true joint cells; continuum measurability is enough and choice of c_XY for one m need not work at other dates. For any physical operator B with ‖B‖≤1, letting α=min_{X,Y}(N⁴ p_m(X,Y)), take c_XY=α ⟨G_X,B G_Y⟩/(N⁴p_m(X,Y)) for nonzero cells. Then |c|≤1, and tight synthesis gives exactly K=(α/N)B. By (5), α=1+O_J(N⁻ᴶ). Conversely (1) shows that the largest scalar r for which every rB in the operator-norm unit ball is realizable is ≤2/N+O_J(N⁻ᴶ), since B=I is one of its members. Consequently its universal inradius is Θ(1/N), not zero or order N⁻¹ᐟ². The precise factor between one and two for the full-body inradius is *not* determined here. This distinguishes arbitrary discontinuous phase realization of a tiny operator from any actual claim on the smooth fixed quantum action.
