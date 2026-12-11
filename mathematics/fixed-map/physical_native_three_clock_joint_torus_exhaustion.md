# Complete primitive phase laws of clocks one through three in common coupling windows

**BGS-TRACE-516 (scoped).**

**Regime and rotation convention.** The unitary is the native U_N(τ_X), not a randomized model. Fix an odd residue r modulo 112, take N uniform in that progression up to X, and use the same τ_X→0 at every N in the sample. The spectral powers are 1,2,3 throughout. The following are complete weak limits, not moment matching. In the shorter condition X|τ_X|¹⁶→∞,

    p₃ conjugate(p₁)³  ⇒  1/7 + (3/14)Σ_{j=1}^{64} V_j,
    |p₃|²               ⇒  |(2+3Σ_{j=1}^{64} V_j)/14|²,                  (1)

with independent uniform unit complex V_j. In the common terminal window X|τ_X|²³→∞ the anchored complex pair is independent in the limit:

    (p₂ conjugate(p₁)², p₃ conjugate(p₁)³)
      ⇒ ( d_r + (1/√8)Σ_{j=1}⁸ W_j +(1/2)W₉,   1/7+(3/14)Σ_{j=1}^{64}V_j ), (2)

where d_r=(1+i^r)/(2√2) and the two independent phase pools W,V are mutually independent. The all-odd mixture of the first component is still independent of the second, whose law does not depend on r. Neither independent action phases nor (1),(2) exactly are asserted at the prescribed **fixed** τ=10⁻⁸⁰: the [separate literal second-clock certificates](physical_native_second_clock_literal_quantitative_law.md) and [third-clock moment certificates](physical_native_third_clock_connected_quartet_dephasing.md) have their own scopes. No growing spectral power or microscopic conclusion follows.

## Exact stage dimensions

For the [native third-clock action table](physical_native_third_clock_cubic_splitting_and_cycle_gram.md), let A_i be the 64 primitive period-three angular increments, and θ₀=τ/10 the common basic protected angle. The absolute third-clock vector can use (3θ₀,A_i); the two protected third slopes are 9 and −11 times 3θ₀. Its anchored relative coordinates are A_i+33θ₀. The full joint vector is (θ₀,A_j^(2),A_i^(3)) with the eight native unprotected period-two increments and 64 primitive period-three increments. In the active analytic action filtration, through Taylor order k their torus dimensions are **exactly**

    third absolute: min(k,17)+min(k,16)+4 min(k,8)      (full 65 first at 17);
    third relative: 2 min(k,16)+4 min(k,8)              (full 64 first at 16);
    joint absolute: min(k,23)+min(k,2)+min(k,16)+4 min(k,8) (full 73 first at 23).   (3)

Thus an observable may require fewer angular directions than its unreduced action vector. The quoted thresholds are exact for the respective *phase vectors*; equality of a particular scalar pushforward at some still earlier order is not excluded by dimension alone.

**Upper bounds by actual Galois action.** For third-clock jets in K₃=Q(ζ₂₈+ζ₂₈⁻¹), the six automorphisms have representatives ζ₂₈↦ζ₂₈^u with u=1,5,9,13,17,25, all fixing i. They permute a bare site (i,j)/14 by multiplication by u mod 14. They therefore permute whole primitive cycles since they commute with the linear map. The normalized Hamiltonian spatial jets transform by exactly this action (the trigonometric Fourier coefficients only involve rational numbers and i), and rational time integration, periodic closure and cyclic invariance transfer it to every order. The group is cyclic of order 6. Of the 64 primitive cycles, eight Galois orbits have size two and eight have size six. One may verify by the finite 14-grid enumeration. Alternatively split mod 2 and mod 7: L fixes all four parity classes, and on F₇² it has distinct eigenvalues 2,4. The 12 nonzero points on the two eigenlines in a parity class form four L-cycles, and scalar F₇* links them in two size-two orbits of cycles. The other 36 nonzero points give twelve cycles, making two size-six orbits. This exhausts all four parity classes.

For one analytic trajectory vector, rank through order k is the dimension of the span of the Galois orbits of its first k normalized derivative vectors. Indeed at each order the common real scalar (2π)^{j−1}/j does not affect rational constraints; use real algebraic vectors whose entries are the onsite derivatives d_{j−1}. An integer relation on them is equivalent to vanishing on all their algebraic conjugate rows. A separable embedding matrix, or expansion in a rational basis of the number field, identifies this rank with the rational annihilator codimension. Over C the cyclic order-six permutation action diagonalizes into its six characters. A vector at one order contributes at most one dimension to each fixed character space: applying group elements just rescales that component. Eight regular orbits and eight two-point orbits give multiplicities 16 each for the trivial and sign characters, and 8 for each of the other four. Adding the single protected absolute angle increases just the trivial multiplicity to 17. Replacing A_i by A_i+33θ₀ in the anchored vector preserves the Galois permutation rule without the extra coordinate. These give the first two upper bounds in (3).

For the eight period-two primitive coordinates, the nontrivial automorphism of K₂=Q(√2) fixes four coordinates and swaps two pairs, so the trivial and sign multiplicities are six and two. The two real fields intersect only in Q: Q(ζ₈) and Q(ζ₂₈) contain Q(i), their compositum is Q(ζ₅₆), and the degrees 4,12,24 show their intersection has degree two; take the real parts. Thus the product of the two indicated Galois groups acts independently on the two lists. In the joint spectrum the nontrivial third-clock multiplicities are unchanged, the separate quadratic sign has multiplicity two, and the total trivial multiplicity is 16+6+1=23. There are no characters nontrivial on both factors because the coordinates are a direct sum of these permutation actions and a protected line. This proves the joint upper bound.

## Two independently implemented finite-field closed Hamilton flows

The matching lower bounds are finite exact certificates, not ranks estimated in real floating point. Normalize s=2πτ; a derivative coefficient d_n is the s^n coefficient of the sum of the actual potential a at all postkick orbit points. We give enough details to reproduce nonvanishing minors from the specified one-step map. Over split primes p=7340033 and 998244353 choose primitive roots of unity of orders 8 and 28 from a primitive multiplicative generator. Inputs have denominator 500 in the real potential, and the Fourier convention is the unshifted angular-coordinate form of the *ordinary-half native symbol* as in the two preceding physical clock notes. No finite-N approximating quantizer is involved.

At a fixed periodic bare site z_i, evolve its deviation δ_i(u,s) during a kick of normalized auxiliary time 0≤u≤1. For a harmonic h of the potential let E_h(u,s)=exp(ih·(z_i+δ_i(u,s))). At s=0 its value is the exact root of unity; it obeys formally

    [s^n]E_h=(1/n)Σ_{j=1}^n j (ih·δ_{i,j})([s^{n−j}]E_h).

The order-n kick increment is ∫₀ᵘ [s^{n−1}] X(z_i+δ_i(v,s))dv, where X=(−a_y,a_x) and its Fourier coefficients are obtained by exact differentiation. Add the still-unknown incoming displacement L times the preceding postkick displacement of that same order. Solve the m-site closure u_i=L u_{i−1}+h_i by applying (I−L^m)⁻¹ to Σ_{k=0}^{m−1}L^k h_{i−k}; the m=2,3 inverses have denominators 8,14 respectively. Update the harmonic at the new order, and read the energy derivative at u=1. The proof of the recurrence is the ODE power series with its initial phase and the periodic linear algebra, not an interpolation of N-dependent spectra.

The Python implementation `replay_native_joint_action_collocation.py` stores values at integer auxiliary times and integrates the degree-≤n−1 right side by exact cardinal-polynomial integration on 0,…,n−1. Independently `native_joint_action_bivariate_flow.cpp` works directly in coefficients of the bivariate series in s,u; integration of the u^{k−1} coefficient simply divides it by k. In this implementation δ_{i,n}(u) and [s^n]E_h(u,s) are polynomials of degree ≤n in u. There is no auxiliary node interpolation and the determinant calculation is not embedded in either integrator. Through n=22 all denominators of the rational recurrence are units at both primes. The verifier compares every one of the 72×23 resulting coefficients at each prime, as well as all already available real-field second-clock and third-clock low-order values. It constructs Galois-conjugate rows by the exactly enumerated site permutations and performs elimination, recording the selected row labels and a content hash of the minor. The following nonzero full-square determinants result:

| prime | third absolute (65) | third relative (64) | joint (73) |
|---:|---:|---:|---:|
| 7340033 | 1373463 | 4991203 | 2210185 |
| 998244353 | 93600519 | 618026871 | 163764957 |

Every prefix rank in the receipt matches the corresponding displayed upper bound. These split-prime reductions of actual coefficients prove lower bounds in characteristic zero (a nonzero reduced determinant cannot come from the zero determinant). Together with the symmetry bounds this proves (3). The full verifier uses standard C++17 and Python/SymPy and writes its build to a temporary directory.

## The weak laws and their scope

Apply [the finite-stage angular dephasing theorem](physical_native_finite_dimension_action_filtration.md) on any fixed odd progression modulo 112. For primitive vectors at terminal order J, and τ_X→0 with X|τ_X|^J→∞, every fixed nonzero integer character dephases by the exact geometric-progression estimate at its first nonzero scalar jet. There is no truncation of rapidly accumulated terms and no claim that any fixed nonzero τ generates the full torus. Uniform fixed-dimensional stationary phase controls all three quantum traces by their finite principal-orbit polynomials; the principal amplitudes tend to their flat values.

To see (2) directly let Z=e^{iNτ_X/10} approach a uniform unit phase simultaneously with the eight primitive second and 64 primitive third circles, all independent in the stated 73-angle limit. In native bare-residue notation h_r=e^{−iπr/2}, ζ_r=e^{2πi(3r−1)/8}. After absorbing fixed bare phases into the independent uniform variables, the joint raw trace limit is

    p₁ = ζ_r h_r Z^(−11),
    p₂ = ζ_r² [d_r(Z^18−Z^(−22)) + (1/√8) Σ₁⁸ W_j],
    p₃ = ζ_r³ [(i^r/7) Z^(−33) + (3/14) Σ₁⁶⁴ V_j].                      (4)

In particular the raw traces should **not** be described as three independent Gaussian phases or Gaussians. The q=0 protected third-clock fixed pair cancels at flat amplitudes, and the q=1/2 fixed pair adds with the factor i^r/7. In p₂ conjugate(p₁)² the protected part is d_r(1−Z^40); the eighth-step sum is rotated by a fixed sign and a power of Z. In p₃ conjugate(p₁)³ the protected part is the constant 1/7 since h_r³=i^r, and the 64-step sum is rotated by another common phase. Conditional on Z, both rotated collections consist of independent uniform phases in their separate pools, jointly independent of Z. Replacing −d_r Z^40 by the independent-radius (1/2)W₉ inside the first observable proves (2). For (1) alone these same anchored third phases require only the 64 differences A_i+33θ₀; (3) and the terminal angular argument with J=16 give their exact full Haar limit. Since |p₁|→1 uniformly as N grows and τ_X→0 (from the genuine fixed-clock expansion), the third energy follows, with the deterministic 2-step length in (1) equivalently replaced by an independent uniform 2V₆₅ for a radial statistic. The O(N⁻¹) stationary error is uniform after discarding finitely many small dimensions of asymptotically zero weight.

For the *absolute* raw third-angle vector, J=17 suffices. For the 73-dimensional joint limit, the [effective cyclotomic estimate](physical_native_effective_cyclotomic_dimension_dephasing.md) supplies a common finite-X weak rate with field degree d=12; for third relative phases alone d=6. Its constants depend on the exact family, so without an additional explicit small-character estimate it is not a numerical certificate of proximity of the full fixed-τ third-clock law to these walks. The explicit named-τ conclusions of the preceding notes therefore remain genuinely separate.
