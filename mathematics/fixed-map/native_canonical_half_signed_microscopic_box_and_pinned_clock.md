# A signed microscopic resonance box forced by a positive Heisenberg-time signal

## Statement and actual application

This is a microlocal Tauberian inverse theorem, not an estimate of the native signal. In particular no unmarked Half, J₂ or Sine₂ closure follows. The useful point is that one **signed integer discrepancy**, not the total number of near-Haar or even near-unit modes, has to survive at the genuine clock phase +1. It applies to the actual nonsmooth weight, including its central corner.

Let N tend to infinity. Let K₊,K₋ be any finite complex contractions of total dimension ≤ N^D (fixed D), with eigenvalues counted algebraically, and set t_h=Tr K₊^h−Tr K₋^h. Assume Re t_h≥−C on every fixed positive compact band h/N, uniformly in N (constants may depend on the band). Write x(z)=−N log |z| and y(z)=N |Arg z|∈[0,πN] for z≠0; angles in radians and the endpoints are included. Define the signed counting function
$$
B_N(A,B)=\#\{z\in\sigma(K₊):x(z)\le A,\ y(z)\le B\}
       -\#\{z\in\sigma(K₋):x(z)\le A,\ y(z)\le B\}.
$$
For every bounded deterministic nonnegative weight W_N(h), bounded by a fixed constant and supported on a fixed compact band 0<a≤h/N≤b, there are fixed constants C₀,C₁ (depending only on a,b,D and the weight bound) with
$$
-o(1)\le N^{-2}\sum_h W_N(h)\Re t_h
 \le C₁ N^{-1}\sup_{0\le A,B\le C₀\log N}|B_N(A,B)|+o(1).
\tag{1}
$$
The o(1) is uniform over these weights and contractions with a common positivity constant on a slightly enlarged band. In particular failure produces, on a subsequence, **one polar rectangle at +1** with both side lengths O(log N/N) in unscaled radial-log and angle variables and unbalanced multiplicity ≥cN. This is stronger than an absolute count at arbitrary near-unit phases and allows arbitrarily many balanced resonances. No symmetry of either spectrum under conjugation is needed: taking real parts gives the absolute-angle folded kernel.

Take N=41ⁿ, τ=10⁻⁸⁰, Q=Ad U_N, P the actual sharp 4096τN two-tape difference aperture, K=P(Q⊗Q)P, S its commuting adjoint-tape swap. Use the all-traceless pair sectors K₊,K₋. TRACE1972 and TRACE1974, Eqs. (5)–(9) of the latter, give on every fixed positive compact band that t_h equals the proper distinct-geometric nonzero period-h-displacement interference at m=2h up to exponentially small error, and **1+t_h** equals the nonnegative compatible-twist square average up to exponentially small error. Indeed the full subgroup autocorrelation is a nonnegative character-average square; the zero displacement is 1+O(exp(−ch)); the two mixed scalar/traceless flags have zero swap trace and I⊗I contributes exactly one. Thus the positivity required here is an actual structural input, not a positivity assumption about an arbitrary signed orbit sum. D=4 suffices. For W_N(h)=16(1−4|2h/N−3/2|)₊² the left side in (1) is precisely the canonical signed proper-Half subtotal up to o(1). The theorem controls this kinked test (and even arbitrary rough nonnegative masks on the band); it does not silently apply arbitrary differences to the tent itself. The earlier exact-Schur near-peripheral count O(N^{2−c*}) and smooth-weight fixed-power cut are compatible but not needed. This is a sufficient signed local discrepancy criterion, not its converse for one fixed weight; a discrepancy may have cancelling Laplace–Fourier readings.

## Positive plateau with an exponentially thin angular transition

Fix 0<δ<a/8, a smooth real 0≤φ≤1 supported in [a−3δ,b+2δ], equal to one on [a−2δ,b+δ]. Put k=ceil(c log N) (for instance c=1 suffices on enlarging C₀), L=floor(δ N/k), take N large so L≥1, and take independent uniform integers J_i in {0,…,L−1}. Define
$$
 g_h=\mathbb E\,\varphi((h-\sum_i J_i)/N).
$$
It lies in [0,1], equals 1 on [aN,bN], and has compact positive support [a−3δ,b+3δ]N. Hence ∑W_N Re t_h ≤||W_N||∞∑g_h Re t_h + O(N) by adding a constant pedestal on this band; this single order inequality is where positivity is used. It is not a two-sided replacement of the tent by g if the signal is large.

Let H(x,y)=N⁻¹∑g_h exp[(−x+iy)h/N], x≥0, real y. It is a product H₀(x,y)V(x,y)^k, where H₀ uses φ(h/N) and V=L⁻¹∑_{j=0}^{L−1} exp[(−x+iy)j/N]. Work on 0≤y≤Y=πN. Two bounds, including the first mixed derivative, are needed:

(a) Uniform integrability. For i,j∈{0,1} and any fixed m,
$$
 |\partial_x^i\partial_y^j H(x,y)| \le C_m e^{-c_0 x}(1+y)^{-m}.
\tag{2}
$$
Indeed g_h is the restriction of ψ_N(s)=E φ(s−ΣJ_i/N), with a fixed compact positive support and every fixed derivative uniformly bounded. Differentiating H multiplies by a fixed power of h/N. The smooth function s↦s^{i+j}ψ_N(s)e^{-xs} has mth derivative bounded by C_m(1+x)^m exp[−(a−3δ)x] on its support. Discrete summation by parts m times bounds N⁻¹∑|Δ^m f(h/N)| by C_m N^{-m}(1+x)^m exp[−(a−3δ)x]; use |1−exp(iy/N)|≥2y/(πN) on this half-circle, and the zeroth difference for y≤1. Absorb the x-polynomial into exponential decay. This gives a dimension-independent bound on the total mixed variation and on boundary variation. It would not follow from a bare unsmoothed rectangle majorant.

(b) Arbitrarily small total error outside a log-square. For any prescribed M, enlarge C₀ so for X=C₀ log N and N sufficiently large, on 0≤x≤X, X≤y≤Y, $|\partial_x^i\partial_y^j H|≤ C_M N^{-M}$ for i,j∈{0,1}. Here |1−exp[(−x+iy)/N]|≥2 exp[−x/(2N)] sin(y/(2N))≥c y/N; hence |V|≤min(1,C k/(δ y)). Also its derivatives of order 1,2 are bounded by (L/N) and (L/N)² by direct finite sum. Product differentiation through V^k costs only a polynomial in k, and leaves at least k−2 small factors. On y≥C₀ log N these give N^{-M−2} by taking C₀ sufficiently large. On x≥X, (2) itself integrates to O(N^{-M}) even including boundaries by enlarging C₀ again. Consequently the integrated mixed variation over x>X *or* y>X, for 0≤x<∞ and y≤Y, and the top-edge variation ∫|∂ₓ H(x,Y)|dx, are O(N^{-M+2}), with M arbitrarily prescribed at the outset. The possible factor Y=O(N) and X=O(log N) is included in this allowance.

## Recover the signed count, not the unsigned rank

Use the real kernel f=Re H. Since f and all first derivatives vanish at x=∞, for every 0≤u≤Y, s≥0 the exact integral identity is
$$
 f(s,u)=\int_s^\infty\int_u^Y f_{xy}(x,y)\,dy\,dx
                -\int_s^\infty f_x(x,Y)\,dx.
$$
Multiply by the ± algebraic multiplicities, sum, and interchange finite sums and absolutely convergent integrals. The rectangular coefficients are exactly B_N(x,y) and B_N(x,Y); the identity works also for atoms at angle zero, π and unit-modulus atoms. The atom z=0 contributes zero since g_h is supported on h>0. Thus
$$
 N^{-2}\sum_h g_h\Re t_h=N^{-1}\!\left[
    \int_0^\infty\int_0^Y B_N(x,y) f_{xy}(x,y)\,dy\,dx
     -\int_0^\infty B_N(x,Y) f_x(x,Y)\,dx\right].
$$
In [0,X]² use (2), and elsewhere |B_N|≤N^D and (b) with M>D+4. This proves (1); the lower bound is the assumed pedestal times O(N)/N². No normality, phase separation or spectral projections of K are invoked.

## Genuine pinned-clock obstruction on the literal map

If the canonical Half fails, a parity has r≥cN Schur vectors from one box as above. In that parity choose an ordered unitary Schur basis with those eigenvalues first and let E be their span (inside ran P). The positive form T=I−Re[(Q⊗Q)|compressed to E] has trace ∑(1−Re z) over these r diagonal entries. It is ≤Cr log N/N since x,y≤C₀ log N and 1−Re z≤x/N+(y/N)²/2. By discarding at most r/2 high form eigenvalues we obtain **one** parity-homogeneous subspace W⊂E of dimension ≥r/2 on which, uniformly over *all* vectors,
$$
 \|(Q\otimes Q-I)v\|\le C\sqrt{\log N/N}\,\|v\|.
\tag{3}
$$
Indeed its squared norm is exactly 2⟨Tv,v⟩. This is the true uncompressed clock with a single fixed phase **+1**, not a list of Schur vectors with arbitrary unimodular phases. The selected W need not be invariant under K. The sign-count discrepancy applies to the polar spectral box before trimming; (3) does not claim both post-trim parity counts preserve that discrepancy.

The fixed-mark/digit argument of the predecessor's `native_static_half_clock_spectral_minimum_and_rank_bound.md` §§2–3 uses only v∈ran P and its true-unitary clock quasimode estimate. Apply it separately to every unit v∈W, now with phase +1 in (3). For any prescribed polynomial winding exponent B one gets
$$
 \sup_{|l|\le N^B}\|(E_l-I)|_W\|_{op}
      \le C_B (1+\log N)^2\left(\sqrt{\log N/N}+\epsilon_N+N^{-b}\right),
\tag{4}
$$
with the same actual E_l=Ad H_l⊗Ad H_{−l}, chart, fixed-axis separation b and ε_N as that antecedent. The exact-log Green bound uses O(log N) true forward/backward unitary dates and summable |j|λ^{−|j|} losses; the signed digit telescope is a bound on **every** input satisfying (3), not a basis-dependent statistical estimate. Arbitrary products of L prescribed such marks and physical clock powers with sum of absolute exponents T have restriction-of-(word−I) norm at most L times (4) plus T times (3) by unitary telescoping. This gives a single order-N common approximate fixed space for extensive word families with the true unmarked physical clock; neither the existence of this obstruction nor the genuine signed order-N discrepancy has been established. Showing their impossibility would suffice for the native Half contribution only, not the other proper/full signed sectors.

## Exact references and scope

- ChurilovMaksim/BGS, main 93a887efd5f107cd0821a77f5b110bd7ad9651b8: `mathematics/fixed-map/native_proper_period_displacement_exact_cyclic_difference_fold.md`, `mathematics/fixed-map/native_prime_power_unique_center_and_signed_static_difference_seam.md`.
- Predecessor checkpoint e524edb622a31b956619eaf2207b55a9a2722c2e: `record/checkpoints/grothendieck-20261231/turn-1058/geometry-31/half-clock-spectral-count/native_static_half_clock_spectral_minimum_and_rank_bound.md`; `record/checkpoints/grothendieck-20261231/turn-2350/native_half_antiperiodic_echo_rms_scattering_and_cross_kraus_purity.md` (anti-compatible positive average).
- PR #719 isolates different marked sectors and does not prove (or violate) the missing signed box estimate. There is no claim of novelty over general summability theory or proof of the complete BGS conjecture.
