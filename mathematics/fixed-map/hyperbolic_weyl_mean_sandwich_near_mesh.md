# A mean trace-norm sandwich: compatible correlation laws down to the grid exponent

**BGS-TRACE-568 (scoped).**

Let T be a fixed hyperbolic integral unimodular frequency map, R=Tᵀ, λ>1 the absolute expanding eigenvalue. Use the actual native equivariant transfer, or the [explicit analytic modular Weyl transfer](hyperbolic_modular_weyl_compatible_fourth_mixing.md), on the N-cover with tensor order s≥1, acting in Fourier weight w(v)=exp(α(|s₀(v)|−|u₀(v)|)). Write H_h for multiplication by h(Nx). For a trigonometric polynomial h on T² of coordinate bandwidth B, integer q≥q₀(T), and real kick exponent β, the following bound is on the **trace norm of the entire sandwich**, not just its individual Fourier modes:

    || L^q H_h L^q ||₁ ≤ C N^(2s−2) exp(C s|β|+C N B λ^(−q)) ||h||_(L¹(T²)).          (1)

Here C is independent of q,N,h,B,s,β. For a general analytic score the fixed α is chosen small enough for its complex strip. The native symbol is entire, so its original fixed α works. In particular with q=max(q₀,ceil(log_λ(2+NB))), the right-hand side is C N^(2s−2) exp(C s|β|) times the mean of a nonnegative test. No B² mode count or per-step Wiener norm penalty remains. This strengthens the [absolute-frequency sandwich](hyperbolic_weyl_sandwiched_twist_frequency.md). The needed spectral rates in the applications below pertain to the stated complementary transfers, not the one pinned return.

## Block kernel in midpoint variables

On the ordinary N-cover the transfer at one step is a product of the analytic fiber multiplier exp(iβ K_s(x)) with a fixed unitary internal map, followed by f(Rx). The Lie multiplier K_s is self-adjoint at real x and the lift at complex x is its holomorphic continuation. For every fixed strip inside the analytic domain,

    ||exp(iβ K_s(x+i y))|| ≤ exp(C s|β| ||y||),                                      (2)

uniformly for x real. Indeed ||K_s(x+i y)−K_s(x)||≤Cs||y|| by the differentiated analytic Fourier sum. For the exponential of any bounded H with H(x) self-adjoint and H=H(x)+E, the norm along the real multiplication parameter β is ≤exp(|β| ||E||): differentiate squared norms along the flow (or use interaction-picture Duhamel with a unitary unperturbed group). This does **not** substitute a complex-conjugated parameter into the adjoint cocycle. In particular (2) costs exactly one when y=0, not exp(Cs|β|) at every real time.

For input base frequency v and output k, the ordinary internal Fourier block before the two weight factors is the integral, up to left/right unitary convention, of

    e((T^q v−T^(−q)k)·y) h(Ny) C_(2q)(R^(−q)y)  dy,                               (3)

where y=R^q x is the midpoint. C_(2q)(R^(−q)y) is the consecutive product of the 2q fiber multipliers on R^j y, −q≤j<q. This follows by composing in the actual order and using det R=1. The equality of base integrals is on the unramified real torus; deck equivariance is retained because h(Nx) commutes with the deck projection.

Identify the linear eigencoordinates u₀,s₀ with their real row functionals and use their transposes as imaginary shift directions. Let Λ be the signed real expanding eigenvalue so u₀(Tz)=Λu₀(z), s₀(Tz)=Λ⁻¹s₀(z). For each pair v,k set

    a=sign(Λ^q u₀(v)),       b=−sign(Λ^q s₀(k)),
    t=(2α/(2π)) λ^(−q) [a u₀ᵀ+b s₀ᵀ],

with sign(0)=0. Translate the integration contour in (3) to y+i t. Each finite matrix entry is holomorphic and periodic; straight contour translation is valid as every intermediate strip point remains in the domain below. The exponential in (3) has modulus at most

    exp(−2α(|u₀(v)|+|s₀(k)|) + 2α λ^(−2q)(|u₀(k)|+|s₀(v)|)).

This sign choice works also for negative expanding eigenvalues. In (2) the relevant imaginary offsets are R^j t. By the dual eigenvector equations and the finite geometric series,

    Σ_(j=−q)^(q−1)||R^j t|| ≤ C_T α

independently of q. All individual offsets are in the analytic strip for the chosen weight; the product in (3) costs at most exp(C s|β|), not exp(C s|β|q).

For completeness if h has support in [−B,B]², then for every real t

    ∫_(T²) |h(N(y+i t))|dy ≤ exp(2π NB||t||₁) ||h||₁.                               (4)

In one variable and positive imaginary shift multiply by e(+Bz), obtaining a polynomial in e(z) on the disk. Its circle mean of absolute values after radial contraction is bounded by the boundary mean (Poisson integral or subharmonicity); undoing the factor costs exp(2πB|Im z|). For a negative shift use the corresponding polynomial in e(−z). Apply one coordinate at a time by Fubini, and use that y↦Ny preserves torus Haar measure. This controls the **mean** of the analytic polynomial and has no degree-dependent prefactor other than the displayed exponential. It also covers complex-valued h.

Multiply (3)'s block bound by w(k)/w(v). The exponent involving v,k becomes at most

    −α(|u₀(v)|+|s₀(k)|) − α(1−2λ^(−2q))(|u₀(k)|+|s₀(v)|).

Take q₀ so 2λ^(−2q)≤1/2. Equivalence of eigencoordinate and lattice norms gives a uniform e^(−c_Tα(||v||₁+||k||₁)) factor. Each **equivariant** base fiber has dimension N^(2s−2): in the Weyl basis the sum of s labels is constrained to equal the base frequency modulo N, leaving s−1 free two-dimensional labels. Thus the trace norm of this one block, after restriction, is at most N^(2s−2) times its operator norm. Sum the absolutely convergent trace norms over v,k∈Z² to prove (1). Working first with finite Fourier cutoffs gives the same block sum in the limit. The factor N^(2s) from the unconstrained full tensor need not be paid.

## Near-grid conditional fourth at inverse-dimension coupling

Let η=cβ²/log¹²(2N) in the true native window 0<|β=Nt|≤10⁻³², with c sufficiently small. The [forced complementary resolvent bound](hyperbolic_weyl_sandwiched_twist_frequency.md) gives ||(L'_2)^p||≤Cη⁻¹exp(−ηp). The same holds for the modular family in its own stated window. At the single tested clock m≥2q use exact trace-class cyclicity:

    Tr(H_h P L^m) = Tr(P L^q H_h L^q L^(m−2q)),

where P is any commuting balanced tensor permutation. The invariant contribution is (∫h) times the exact Haar trace product, including multiplicities. Apply (1) on the complementary diagonal and the power norm (not a mere eigenvalue bound). Therefore the error for each tested product at s=2 is at most

    C ||h||₁ N² η⁻¹ exp(C|β|−η(m−2q)),       q≥q₀,  N B λ^(−q)≤1.                    (5)

Fix any 0<κ<(log λ)/2, choose κ<κ'<(log λ)/2, and take bandwidth B=floor(exp(κ' m)), q=max(q₀,ceil(log_λ(2+NB))). If β is fixed in the indicated window and m/log¹³(2N)→∞, then m≫log N, and m−2q≥c_(κ')m for all sufficiently large N. Thus (5) tends to zero **relative to ||h||₁**, while B is below the first nonzero compatible-grid alias. Indeed q_T((T^m−I)n)=det(T^m−I)q_T(n) for q_T(n)=det(n,Tn)≠0, so that alias has modulus at least c_Tλ^(m/2). Counting averages of such polynomials are exactly their Haar means.

For every axis-parallel rectangle I of side lengths at least exp(−κm), use a positive two-dimensional powered-Fejér kernel of power S=ceil(C₀m), coordinate bandwidth B and trim Δ=O(S/B). Its total mass outside the Δ-square is O(exp(−4S)), as in the actual [sharp-box proof](physical_native_bloch_near_grid_energy.md). Use the nonnegative convolutions h_−,h_+ of **the entire trimmed/enlarged rectangles** with this product kernel; then h_−−tail≤1_I≤h_+/(1−tail). This is not a product of signed minorants. Both L¹ means are (1+o(1))|I| uniformly, Δ=o(exp(−κm)), and the tail is o(exp(−2κm)) on choosing C₀ large. Since the unconditional positive fourth moment stays bounded, these inequalities and (5) give

    E_(uniform θ∈Θ_m∩I) |Tr V_(θ,m)|⁴ → 2

uniformly over all such rectangles. The count probability is (1+o(1))|I| and the corresponding first energy tends to 1 by the degree-one argument of the preceding note. Thus the conditional variance of |Tr V|² tends to 1. This includes m∼uN for any u>0 at **inverse-dimension coupling** t=β/N. It is not a literal t fixed all-N theorem in this clock regime. In a box of the limiting size the number of compatible twists is still exponentially large, at least exp((log λ−2κ+o(1))m). Nothing here identifies an individual θ-atom, even if the rectangle is centered on zero.

## Full microscopic law at its separately verified clocks

For the auxiliary changing-coupling law put β_N=Nt_N≠0 with N|β_N|→0 and require

    N log(2N)+|log|β_N|| = o(m_N β_N²/N¹⁴).                                         (6)

For every fixed κ<(log λ)/2 the [conditional Sine₂, factorial and density-one conclusions](physical_native_conditional_microscopy_exponential_twists.md) now hold for **all** rectangles of sides ≥exp(−κm_N). In particular this covers w_N=exp(−κN²⁰) at t_N=N⁻³,m_N=N²⁰, not just an N-only polynomial window. The independent random spectral origin remains essential.

To see this use the existing actual degree-uniform forced bounds ||(L'_s)^p||≤Cη_s⁻¹exp(−η_s p), η_s≥c_B β_N²/N¹⁴ for s≤BN with fixed B, and (1) at q above. The tested mixed-product error is

    ≤ C ||h||₁ N^(2s−2) exp(C s|β_N|) η_s⁻¹ exp(−η_s(m_N−2q)).

Uniformly for s≤BN this is ||h||₁ times a quantity smaller than any fixed inverse power of N under (6), and this remains so after summing the polynomially many microscopic frequencies needed for each fixed factorial test. The cutoffs h_−,h_+ still have means (1+o(1))|I|, and their boundary tails cost o(|I|) times the bounded unconditional positive microscopic test expectation. The relative mean estimate means there is no exponentially growing sum over **base** modes in this argument. Exact counting, positive test envelopes, CUE factorial comparison and stationary ergodic extremality then apply verbatim as in the [original conditional microscopy proof](physical_native_bloch_near_pin_auxiliary_sine2.md). This result does not move that full Sine₂ law to Heisenberg times.

Finally fix the literal t=10⁻⁸⁰. At every **fixed** odd N the [literal projective Haar theorem](physical_native_bloch_algebraic_literal_haar.md) gives exponential complementary power decay in each fixed tensor component; constants may depend arbitrarily on N,s,t. Equation (1) at q∼κ'm/log λ with κ'<(log λ)/2 still leaves a positive fraction of the clock. The same positive approximation therefore proves convergence to projective Haar class law inside all these rectangles uniformly at fixed N. Approximate a continuous class test uniformly by finite characters; a fixed character's sharp-smoothing error can use its bounded absolute value times counting tails / boundary differences, or positivity after adding a constant to its real/imaginary parts. No simultaneous spectral gap in all representations is required.

For N→∞ and any fixed computable κ<(log λ)/2, the [literal finite norm-certificate search](physical_native_bloch_literal_late_clock_sine2.md) at degrees 1≤s≤N² supplies positive computable decay exponents and finite prefactors for every such degree. Select a computable κ' strictly between κ and the threshold. In (1) the factor N^(2s−2)exp(CsN|t|) is finite and effectively upper-bounded in this finite cap. Enlarge a computable integer B_N(κ) until m−2q≥c_(κ')m, the relative mixed-product errors are ≤2^(−N²) for every degree in the cap at every m≥B_N, the boundary trim is ≤exp(−κm)/N, and the kernels' tails are ≤2^(−N²)exp(−2κm). These are finite certified exponential-over-constant or exponential-over-polynomial comparisons with explicitly positive slopes for fixed N; the norm search is the same terminating one as in the literal theorem. The rank cap eventually covers every fixed bandlimited local test's O(N) total degree. Thus at **all** m_N≥B_N(κ), the true literal conditional microscopic laws and density-one result hold uniformly for side widths ≥exp(−κm_N), with a rate exponent κ independent of N. There is still no uniform useful bound for B_N(κ) and no literal Heisenberg-time conclusion. One may simultaneously choose the known exceptionally late clocks for which U_N(t)^m_N has empty local limit at the pin; many twists in its exp(−κm_N)-square nevertheless have the sine limit at those same clocks. The mesh exponent, not one actual fiber, has been approached.
