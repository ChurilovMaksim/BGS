# The native third clock: three distinct dephasing scales and the full cubic cycle-type Gram matrix

**BGS-TRACE-513 (scoped).**

**Literal operator.** For odd N let p_j=Tr(U_N(10⁻⁸⁰)^j), unnormalized. Each j below is fixed. On every odd residue progression modulo 28, and on all odd dimensions, the limiting dimension-Cesàro mean satisfies

    |lim avg |p₃|² −145/49| < 10⁻⁶⁸.                                      (1)

In the separate experiment with one common τ_X→0 for every odd N≤X, the all-odd second-moment plateaus as each of X|τ_X|, X|τ_X|² and X|τ_X|³ passes from unresolved to fully dephased are

    55/7  →  316/49  →  352/49  →  145/49.                                (2)

In particular the intermediate averages need not be monotone. These are native *dimension* averages of the actual third return, not time averages or claims about a Heisenberg ramp. Haar U(N) instead gives E|Tr V_N³|²=3 for N≥3. A separate calculation below determines cross interference with every other cycle type of total tensor degree three.

## Exact finite action calculation

Use the [finite-clock stationary formula](physical_native_finite_dimension_action_filtration.md) with the actual half-shifted potential a, t=τ/(2π), s=2πτ. Here L³=[[99,−140],[−70,99]]; (L³−I)/14=[[7,−10],[−5,7]] has determinant −1. Therefore Fix(L³) is exactly the grid z=(i,j)/14, 0≤i,j≤13. It has four fixed repeats and 64 primitive period-three cycles, hence 196 rooted visits and 68 cyclically distinct entries. For each primitive class choose any bare site and iterate the true lifted bare L three times. Its bare action modulo one is

    B(z)=Σ_{k=0}² −(3q_{k+1}²−2q_{k+1}q_k+3q_k²)/8 −(p₃−p₀)q₀ mod 1.

The 68 B's all have denominator dividing 28; the fixed repeats at (i,j)=(0,0),(0,7),(7,0),(7,7) have bare actions 0,1/2,1/4,1/4. The deck half-term is canceled by the exact lattice factor on odd dimensions. Write each actual angular increment A_z(τ) relative to its bare action as

    A_z(τ)=τ Σ_{n≥0} d_{z,n}s^n/(n+1),   dA_z/dτ=Σ_{k=0}² a(z_k(s)).     (3)

In the derivative the three postkick points are the analytically continued closed orbit; motion of the critical positions drops out. The two protected q=0 repeats have exactly A=27τ/10 and the two q=1/2 repeats A=−33τ/10.

All Taylor coefficients in (3) belong to K=Q(ξ), ξ=2cos(π/14), with minimal polynomial ξ⁶−7ξ⁴+14ξ²−7 (Eisenstein at 7). The polynomial vanishes by the ζ₂₈ cyclotomic identity or the Chebyshev recurrence. At bare sites, sin and cos of every harmonic are cosines of integer multiples of π/14; compute twice these cosines by T₀=2,T₁=ξ,T_{k+1}=ξT_k−T_{k−1}. The companion exact recurrence `replay_native_third_clock_local_action_jets.py` uses rational vectors in the basis 1,ξ,…,ξ⁵. Expand each local trigonometric spatial jet by its exact Taylor derivatives. As in the preceding second-clock proof, at order n integrate the lower-order flow along the unit time interval via the n exact cardinal-polynomial integration weights; the integrand's auxiliary-time degree is at most n−1. For kick increments h_i at order n, the orbital displacement u_i is determined by the three equations u_i=L u_{i−1}+h_i, hence exactly

    u_i=K₃(h_i+Lh_{i−1}+L²h_{i−2}),  K₃=(I−L³)⁻¹=[[1/2,5/7],[5/14,1/2]].

Use these displacements to evaluate (3) at both subsequent derivative orders. This is a finite rational algebra computation on the specified native symbol, independent of quantum finite-N sampling.

**Independent check.** `replay_native_third_clock_action_splitting.py` instead represents a as a Laurent Fourier polynomial, at two independent primitive 28th roots modulo 7340033 and 998244353. Use direct derivatives of the Hamiltonian flow, not auxiliary-time interpolation. For X_i=(−a_y,a_x) and u_i the first closed displacement, solve u_i=L u_{i−1}+X_i. The second displacement coefficient v_i solves v_i=L v_{i−1}+DX_i(Lu_{i−1}+X_i/2). Thus d₀=Σa, d₁=Σ∇a·u_i, d₂=Σ(∇a·v_i+u_iᵀD²a u_i/2). Both primes match all 204 individual algebraic values from the first calculation, reducing ξ at the corresponding real-subfield element ζ+ζ⁻¹. The full exact table, not a floating list of frequencies, accompanies this proof.

Grouping the 68 entries by equal d_0, then (d_0,d_1), then (d_0,d_1,d_2) gives, respectively,

    33 groups, 35 groups, 66 groups.

Of the 2278 unordered pairs, exactly 2222 first separate at order one in A, 8 at order two, 46 at order three; the two remaining pairs are exactly the protected repeats above with identical increments at every order. On the physical real embedding the smallest nonzero |Δd_j| among pairs first separated there exceeds respectively 0.0003422, 0.0007256 and 0.0000460. The replay bisects the unique root of the displayed polynomial in [1.9,2] 110 times, then encloses each degree-five rational polynomial by interval Horner arithmetic; each pair is checked directly. The root is in this interval by the standard elementary cosine bound and π<22/7; positivity of the polynomial derivative on [1.9,2] certifies uniqueness.

For literal nonresonance, the holomorphic disk |s|≤10⁻⁴ and |a|≤6, ||X||∞<50, ||DX||∞<500 on angular strip .1 in [the quantitative orbit argument](physical_native_second_clock_literal_quantitative_law.md) apply here too. The sup norms of K₃,K₃L,K₃L² sum to at most 23/14 (the last two norm 3/14 each). On the paired radius .01 the resulting three-site closure map sends it into itself and has Lipschitz constant ≤(23/14)7(exp(.05)−1)<.6. Thus each analytic derivative in (3) is bounded by 18 on this disk. After dividing a two-branch remainder by |τs^j|, its absolute bound is ≤37 |s| (10⁻⁴)^(−j−1) at the literal coupling for j=0,1,2. This is many powers smaller than the distinguished coefficient |Δd_j|/(j+1). The small increments also prevent a nonzero multiple of 2π from appearing after any stated residue modulus (at most 112).

## True amplitudes, means and crossover

The stationary weight of a rooted orbit is b_z=1/sqrt(Tr DΨ³(z)−2). For a direct check, with one-edge F_{qq}=a_i,F_{Qq}=J_i,F_{QQ}=c_i, the linearized map is [[−a_i/J_i,−1/J_i],[J_i−a_ic_i/J_i,−c_i/J_i]]. The cyclic 3×3 action Hessian has diagonal c_{i−1}+a_i and off-diagonal J_i to the next vertex; direct multiplication/determinant gives det(−H)=(ΠJ_i)(Tr DΨ³−2). This identity is independently verified symbolically in the replay. At τ=0 the denominator is sqrt(196)=14. At τ=10⁻⁸⁰ each individual T_i=Dφ_s L satisfies ||T_i−L||∞≤7(exp(500s)−1)≤7·501s and ||T_i||∞<8; telescoping the three factors gives |Tr(DΨ³−L³)|<10⁷τ. Square-root differentiation implies the safe per-root bound |b_z−1/14|<10⁷τ. Cyclic rotations give equal phases, not arbitrary independently sampled terms.

On an odd residue r mod 28, two distinct increments in A dephase by the exact geometric progression. At flat weights all 64 primitive orbit amplitudes are 3/14. For the q=0 fixed pair the bare factors cancel; at q=1/2 they coincide and add to 2i^r/14. Hence the flat mean after the cubic scale is (64·9+4)/196=145/49. Perturbing all 196 rooted coefficients by the preceding bound changes the mean of the squared leading polynomial by at most (2·15)(196·10⁷τ)<10⁻⁶⁸. The stationary O(N⁻¹) is harmless upon averaging. This proves (1); the two almost-canceling fixed amplitudes were not discarded in the actual finite-coefficient identity.

More generally suppose k∈{1,2,3}, τ_X→0, X|τ_X|^{k−1}→∞ for k>1, and Xτ_X^k→λ finite. For orbit representatives α with periods m_α∈{1,3}, the limit of the all-odd mean is

    (1/196) Σ_{α,β} m_αm_β ε_{αβ} sinc[λ(2π)^{k−1}(d_{α,k−1}−d_{β,k−1})/k],

where only pairs with all lower jets equal are retained; ε=+1 when B_α−B_β=0 mod 1, −1 for 1/2 mod 1, and zero otherwise. The signed residue selection is the average over the 14 odd classes mod 28. The formula follows by the [finite-stage dephasing theorem](physical_native_finite_dimension_action_filtration.md), or directly geometric summation for faster phases and Riemann sums for the single slow phase. If all three scales dephase, use the *exact* nonzero cubic differences instead of Taylor-truncating a large accumulated phase. At each plateau use the equivalence classes through that order. The exact all-odd integer signed sums before division by 196 are 1540,1264,1408,580; per-residue phases are also included in the replay. The first 55/7 is consistent with the arithmetic unperturbed |Tr M_N³|²=49 if 7|N and 1 otherwise. These are mathematically distinct X scales: a generic feasible dense calculation cannot resolve the last scale X of order τ⁻³≈10²⁴⁰.

## Genuine cubic cycle-type relations and all exchange channels

On any odd residue r modulo 112 let (P₀,P₁,P₂)=(p₁³,p₁p₂,p₃). All total spectral degrees are three, so the global factor ζ_N³ drops out of their pairwise products. The limiting 3×3 Gram matrix with entry avg P_i conjugate(P_j) equals, entry by entry up to absolute error <10⁻⁶⁶,

    v v* + diag(0,5/4,144/49),       v=(1,d_r,1/7),    d_r=(1+i^r)/(2√2).  (4)

The same real diagonal and appropriately mixed off-diagonals follow after averaging residues; do **not** substitute the vector of mean phases inside a quadratic expression. For the independent check on the off-diagonal entries, let α,β,h_r and the original p₁ expansion be as in [the mixed second-clock theorem](physical_native_protected_mixed_trace_cycle_type_coherence.md). At flat weights p₁=ζ_N h_r e^{−11iτN/10}, |p₁|=1; replacing the one-step leading coefficients by these flat values costs <2·10³τ uniformly. Therefore E[P₁ conjugate(P₀)] equals d_r within the above margin by the mixed second-clock result; the first two diagonal entries are 1 and 3/2 within the margin.

For the remaining mixed entries, a primitive third-clock slope cannot equal any potential first-clock triple slope from {27/10,7/10,−13/10,−33/10}: the exact table and interval check give every primitive a distance >10⁻⁷ from these four. Every first-plus-second unprotected second-clock slope differs from every primitive third-clock slope as well: for even i the three q's stay even, and each summand in a is in [.86,.94]; for odd i each lies in [−1.1,−.66]. Thus primitive third slopes are in [2.58,2.82] or [−3.3,−1.98], whereas adding 9/10 or −11/10 to an unprotected second-clock slope puts it in [−1.14,.94]. The listed first-order gaps persist for the literal parameter by the analytic disks, including unprotected second-clock branches. All nonmatched products average to zero on every such progression. At flat amplitudes only the q=1/2 fixed pair of p₃ survives among potential matches, with coefficient i^r/7 and slope −33/10. The matching p₁³ coefficient is h_r³=i^r, and the p₁p₂ coefficient is h_r(−d_r). Consequently E[P₂ conjugate(P₀)]=1/7 and E[P₂ conjugate(P₁)]=conjugate(d_r)/7 up to the stated amplitude errors, proving (4). The q=0 fixed groups which cancel at flat amplitudes are bounded, not assumed exactly zero in the physical map. The above amplitude bounds and the finite numbers of rooted terms make the 10⁻⁶⁶ entrywise margin conservative.

The symmetric, alternating and (2,1) Schur-functor characters at U_N are respectively (P₀+3P₁+2P₂)/6, (P₀−3P₁+2P₂)/6, (P₀−P₂)/3. These follow from the three S₃ character rows; the expression for partition (2,1) denotes **one** Schur-functor character, not the trace on its double isotypic multiplicity in the entire tensor product. Applying (4) gives the physical mean squared character magnitudes on each residue and on all odd N, each within 10⁻⁶⁶ of

    symmetric cube 293/392+3/(28√2),
    alternating cube 293/392−3/(28√2),
    Schur (2,1) 20/49.                                                       (5)

Haar gives 1 for each irreducible character once N≥3, and its distinct power-sum cycle types are orthogonal. See [Diaconis–Shahshahani (1994)](https://doi.org/10.1017/S0021900200106989). Eq. (4) distinguishes the shared phase of repeated fixed orbits from the surviving nonprotected terms; it does not assert independent action phases for higher products or prove local spectral nonuniversality.
